# ideia
## A palavra "dono" carrega três ideias, e só uma serve aqui
Diga "dona do dado" em uma sala com uma advogada, uma engenheira e uma gestora. As três concordam com a cabeça e entendem coisas diferentes. Boa parte da confusão entre os papéis nasce aí, antes de qualquer organograma.

- **Propriedade.** Dona é quem pode vender, emprestar, destruir e impedir os outros. É a ideia da advogada, e ela logo pergunta: propriedade de quê, se o dado continua com quem o copiou?
- **Controle.** Dona é quem tem a chave. É a ideia da engenheira: quem dá e tira acesso no sistema.
- **Responsabilidade.** Dona é quem responde quando alguém pergunta por que aquele uso foi permitido. É a ideia da gestora, e é a desta aula.

```svg alt="Três faixas com os sentidos de dona: propriedade, controle e responsabilidade; a terceira está destacada" legenda="As três pessoas da sala dizem a mesma palavra. A aula usa a faixa de baixo."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="14" y="14" width="372" height="68" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="28" y="42" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">propriedade</text><text x="28" y="66" font-size="15" text-anchor="start" fill="#e6edf3">posso vender, emprestar, destruir</text><rect x="14" y="96" width="372" height="68" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="28" y="124" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">controle</text><text x="28" y="148" font-size="15" text-anchor="start" fill="#e6edf3">tenho a chave do sistema</text><rect x="14" y="178" width="372" height="68" rx="10" fill="#173a30" stroke="#34d399" stroke-width="3.5"/><text x="28" y="206" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">responsabilidade</text><text x="28" y="230" font-size="15" text-anchor="start" fill="#e6edf3">respondo por que o uso foi permitido</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M368 60V204"/></circle><text x="200" y="284" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Aqui, dona é quem responde.</text></svg>
```

::: definicao Dona do dado, nesta aula
A pessoa que, dentro de uma organização, **responde pelo uso** de um conjunto de dados: decide quem pode usá-lo, para quê, por quanto tempo, e consegue explicar a decisão depois. Ela não é proprietária do dado, e pode nem ter a chave do sistema.
:::

O governo britânico publicou em abril de 2026 um modelo de responsabilidade por dados para os seus órgãos, e a primeira coisa que o texto faz é afastar a ideia de posse. Trata-se de formalizar os papéis de quem responde pelos dados ao longo da vida deles [@gds2026, seção 2]. A cartilha brasileira de governança de dados do Poder Executivo federal, de junho de 2026, vai mais longe e dá nome ao defeito: **pseudopropriedade**, quando a pessoa encarregada de cuidar age como se fosse dona e segura o que deveria circular [@cartilha2026, p. 16]. Os dois documentos usam palavras parecidas para o papel e concordam no essencial. Cuidar é um encargo.

## O associado também diz "meu dado", e com outro sentido
Falta uma pessoa na lista. Quando um associado da cooperativa diz "a renda é minha", ele não reclama uma propriedade nem uma chave. Ele diz que aquilo fala dele.

Patrik Hummel, Matthias Braun e Peter Dabrock leram a literatura sobre propriedade de dados e propõem uma leitura generosa dessas falas: quem reclama a posse dos seus dados está pedindo participação nos ganhos e reconhecimento como pessoa. Por isso, responder "juridicamente não existe propriedade de dado" acerta na lei e erra a conversa [@hummel2020].

A lei brasileira resolve o vocabulário de outro jeito. Ela não fala em dono. Fala em **titular**, a pessoa a quem os dados se referem, e em **controlador**, a quem competem as decisões sobre o tratamento. Na cooperativa, controladora é a cooperativa, e não Rute. Rute exerce, por dentro, uma parte da responsabilidade que a lei põe na organização. A primeira passada já disse isso. A consequência que faltou: **nenhum papel interno transfere essa responsabilidade para fora da cooperativa**. Se algo der errado, a associada reclama com a cooperativa, e a cooperativa não responde "fale com a Rute".

## Por que alguém precisa ser dona: a explicação que veio da economia
Nos anos 1990, muitas empresas tentaram juntar todos os seus dados em um banco só e fracassaram. Marshall Van Alstyne, Erik Brynjolfsson e Stuart Madnick, do MIT, procuraram o motivo fora da tecnologia. As áreas não tinham incentivo para participar, ou perdiam autonomia ao entregar o que mantinham. Eles trataram a propriedade dos dados com a ferramenta dos **contratos incompletos** [@vanalstyne1995].

A ideia central dessa teoria cabe em um parágrafo. Nenhum combinado prevê tudo. Quando aparece um caso que ninguém escreveu, alguém precisa ter o direito de decidir. Quem tem esse direito cuida melhor da coisa, porque sabe que não será surpreendido. E quem não tem investe menos.

Traga para a cooperativa. O contrato da tabela de renda diz quem usa hoje. A cobrança aparece com um uso que o contrato não previu. "Dona do dado" é o nome que se dá a quem decide **no caso não escrito**. Por isso o papel não some quando a documentação melhora: ele existe para a sobra.

A teoria também avisa que a distribuição tem custo dos dois lados. Se Rute decide tudo, Davi investe menos na tabela, porque nunca sabe o que será vetado. Se Davi decide tudo, quem fornece a informação passa a fornecer menos, ou pior. A saída da primeira passada, com três perguntas e respostas separadas, é um jeito de dar a cada um o direito sobre a sobra que lhe interessa.

## A pesquisa achou três donos onde se procurava um
Martin Fadler e Christine Legner, da Universidade de Lausanne, voltaram ao assunto quando os dados passaram a morar em repositórios grandes e a servir para usos que ninguém conhecia de antemão. Com estudos de caso em empresas experientes, distinguiram três tipos de responsabilidade: pelo **dado**, pela **plataforma** e pelo **produto de dados** [@fadler2020; @fadler2021].

A terceira categoria explica por que Rute e Davi existem. Enquanto a tabela servia a um só sistema, quem cuidava do sistema cuidava de tudo. Quando a mesma renda alimenta cobrança, crédito e um painel, aparece uma pergunta nova, sobre o que foi construído em cima. O dado tem a sua dona. O que se construiu com ele tem outra.

| Se a pergunta é sobre | Quem responde | Na cooperativa |
|---|---|---|
| O dado de origem: uso, finalidade, guarda | Dona do dado | Rute |
| O que foi construído com ele: existe, muda, acaba | Gerente do produto | Davi |
| O que entra no trabalho agora | Product owner | Davi, com outro chapéu |
| Onde tudo roda: acesso técnico, registro, custo | Dono da plataforma | o time de infraestrutura |

A quarta linha fica para [aula:plataformatime]. Ela está aqui porque muita organização entrega a chave a esse time e conclui, sem dizer, que a decisão foi junto.

## Gerente de produto e product owner: um papel do mercado e um do Scrum
A sobreposição entre os dois tem origem conhecida. Product owner é uma responsabilidade definida no guia do Scrum. Gerente de produto vem de outra tradição, a da gestão de produtos, e o guia nem o menciona. Uma empresa que adota o Scrum e já tinha gerente de produto fica com dois nomes para um território parcialmente comum.

Anastasiia Tkalich, Rasmus Ulfsnes e Nils Brede Moe ouviram onze gerentes de produto, em 17 entrevistas, em quatro empresas que trabalham de forma ágil. Notam que os dois papéis convivem nas empresas maiores e às vezes **competem**, e que a pesquisa em métodos ágeis deu pouca atenção ao gerente de produto. O que essas pessoas faziam ia da experimentação contínua ao apoio aos times [@tkalich2022]. Quem afirma que "um cuida da estratégia e o outro da entrega" descreve um arranjo possível, e não uma regra.

Isso dá razão ao método da primeira passada. Se o nome não informa o conteúdo, pergunte pelo conteúdo. "Você decide se este produto continua existindo?" separa melhor que qualquer cargo. O estudo mais amplo dos papéis de um time está em [aula:papeis].

## Três maneiras de repartir o papel de dona, e o que cada uma aposta
Organizações que levam o assunto a sério chegam a desenhos diferentes. Conhecê-los evita discutir como se só houvesse um.

**Uma dona central.** Um comitê ou uma diretoria de dados decide os usos de todas as áreas. Aposta em coerência. Paga com distância: quem decide não conhece a cobrança, e a fila cresce com a organização.

**Donas nas áreas.** Cada domínio responde pelos dados que produz, como na proposta do *data mesh*, citada na primeira passada, em que os donos dos produtos combinam entre si as regras comuns. Aposta em proximidade. Paga com desigualdade: a área de crédito tem gente para isso, e a de eventos não.

**Donas de cargo alto, com apoio.** O modelo britânico pede alguém da liderança, com autoridade para decidir e sem necessidade de conhecer os detalhes, apoiado por curadoras que conhecem [@gds2026, seção 6]. Aposta em autoridade. Paga com o risco que Aghion e Tirole descrevem na próxima parte: quem decide depende de quem prepara a decisão.

A cooperativa usa uma mistura: Rute está perto do assunto e tem autoridade delegada pela diretoria. Em um time de cinco, os três desenhos se confundem. Em uma organização de cinco mil, a escolha muda a vida de todo mundo, e é melhor fazê-la de propósito.

## Vizinhos que se confundem com estes três
| Papel | O que decide | O que não decide |
|---|---|---|
| Dona do dado | Uso, finalidade, tempo de guarda | A ordem do trabalho |
| Curadora ou *steward* | Definições, correções do dia a dia, dentro do que a dona aprovou | Um uso novo |
| Custodiante | Como guardar e proteger no sistema | Quem merece acesso |
| Encarregada (LGPD) | Orienta, recebe titulares e a ANPD | No papel típico, não autoriza o uso |
| Controlador | Pela lei, as decisões sobre o tratamento; é a organização | Não é uma funcionária |
| Titular | Exerce direitos sobre o que fala dele | Não administra a tabela |

O modelo britânico usa os três primeiros com clareza: a dona **responde**, a curadora **executa** e quem custodia **implementa** a política de acesso que a dona especificou [@gds2026, seção 6]. Os nomes de quem responde por cada dado de uma organização inteira são assunto de [aula:donos].

# imagine
## O museu acerta na divisão e esconde o retratado
**Onde acerta.** Quem emprestou o quadro não precisa entender de iluminação, e a produtora não precisa conhecer o contrato de seguro. Cada uma decide com a informação que tem. E a confusão da história é a verdadeira: a sala pronta cria pressa, e a pressa autoriza no lugar de quem deveria.

**Onde engana.** O quadro é um só. Se ele viaja, sai da parede. O dado viaja e fica. Quem emprestou o quadro percebe quando ele não volta; Rute não percebe uma cópia. Por isso a autorização de um dado precisa de prazo e de registro, que no museu são úteis e aqui são o próprio controle.

**O que esconde.** Imagine que o quadro seja um retrato, e que a pessoa retratada esteja viva. Ela não emprestou nada, não organiza a exposição e não monta a sala. Mesmo assim, é o rosto dela na parede. No museu da cooperativa, todos os quadros são retratos. A história com três personagens deixou de fora a quarta.

# preveja
## Prevemos que o acesso segue a regra, e ele segue o prazo
A maioria das pessoas aposta que uma organização erra por dar acesso demais **ou** de menos. A pesquisa de campo encontra os dois no mesmo lugar. Sara Sinclair passou o doutorado, em Dartmouth, ouvindo 52 pessoas em quatro empresas de finanças, software e saúde. A conclusão da tese é dura: na prática, o controle de acesso funciona mal, e isso vem de premissas erradas sobre como o trabalho acontece [@sinclair2014].

A premissa mais comum é que o pedido chega completo, a dona tem tempo e a resposta vem antes da necessidade. Davi, na primeira passada, quase diz sim no corredor porque o trabalho leva uma hora. A previsão correta para o corredor é "sim, com intenção de regularizar depois".

## Prevemos que quem decide é quem está no papel
Philippe Aghion e Jean Tirole separaram a **autoridade formal**, o direito de decidir, da **autoridade real**, o controle efetivo sobre a decisão. Quem tem o direito e não tem tempo para se informar acaba carimbando a proposta de quem trouxe a informação. Entre as causas, eles listam a sobrecarga e a urgência [@aghion1997, p. 1-3].

Leia o desafio da primeira passada com essa lente. Rute leva 11 dias na mediana. Duas coisas podem acontecer. Ou os pedidos esperam, ou ela passa a dizer sim sem ler para a fila andar. No segundo caso, o organograma continua igual, e quem decide é Célio. O número de dias melhora, e o controle acabou. **Uma resposta rápida pode ser boa notícia ou o fim do papel**, e o prazo sozinho não diz qual das duas. A discussão geral de autoridade está em [aula:quemdecide].

## Prevemos que cinco respostas dizem alguma coisa, e dizem pouco
Os cinco prazos de Rute eram 12, 9, 15, 2 e 11 dias. Quatro acima do combinado parecem prova. Suponha que o valor do meio verdadeiro, em todos os pedidos dela, fosse exatamente 3 dias. Cada resposta teria chance de metade de passar de 3. Quatro ou mais em cinco aconteceria assim:

$$ \Pr[X \ge 4] = \frac{\binom{5}{4} + \binom{5}{5}}{2^5} = \frac{6}{32} \approx 0{,}19 $$

Quase uma vez em cinco, por acaso. O que os dados sustentam com mais firmeza é o intervalo entre a menor e a maior resposta: a mediana verdadeira está entre 2 e 15 dias com confiança de cerca de 94%, porque só ficaria fora se as cinco caíssem do mesmo lado, o que tem chance de $2/32$. É um intervalo largo.

A primeira passada acertou ao dizer que cinco casos dão um sinal. A pergunta a Rute sobre horas reservadas vale por isso: ela custa uma conversa e não acusa ninguém com base em cinco números.

## Prevemos que o registro vai contar a história, e ele conta a versão arrumada
Volte ao registro das férias. "Tudo parece em ordem", diz a primeira passada, e quem lê meses depois precisa notar que os três nomes são o mesmo. Muita gente prevê que uma auditoria pegaria isso na hora. Pegaria, se alguém procurasse nomes iguais. Quem confere costuma procurar **campos vazios**, e não havia nenhum.

Faça o teste antes de confiar no seu registro: apague a coluna de situação e peça a uma colega que diga, só com o resto, quais autorizações ela daria. Onde ela não conseguir decidir, o registro guardou a decisão e perdeu a razão. É por isso que o formulário desta aula tem o campo "por que sim".

## Prevemos que separar funções é desconfiar de pessoas
Quando a cooperativa diz que Davi não pode autorizar o próprio pedido, muita gente ouve "não confiamos em Davi". A próxima parte mostra uma conta em que Davi é honesto, competente e bem-intencionado, e erra mesmo assim, em uma direção previsível. A regra corrige uma posição, e não um caráter.

# rodar
## Um pedido é uma lista de perguntas, e cada pergunta tem um endereço
A manhã dos três pedidos segue um procedimento que dá para escrever. Chame de $Q$ o conjunto de perguntas da aula: quem usa e para quê ($q_1$), até quando existe ($q_2$), o que entra agora ($q_3$). Cada pedido $p$ abre um subconjunto $Q(p)$. Uma tabela $d$ diz quem responde a cada pergunta. O pedido está pronto quando todas as perguntas abertas têm resposta, e $q_3$ fica por último.

A ordem importa. Se Davi põe a tarefa na semana antes da resposta de Rute, o trabalho feito vira argumento: "já está pronto, é só liberar". Por isso $q_1$ vem antes de $q_3$ sempre que estiver aberta.

O teste que abre $q_1$ cabe em uma frase: **muda quem vê, o que vê, para quê ou por quanto tempo?** Se qualquer um dos quatro muda, a pergunta é de Rute. A coluna de bairro da primeira passada passou porque os quatro ficaram iguais. Com um detalhe a conferir: bairro somado a renda e idade pode apontar para uma pessoa. "As mesmas áreas" cobre quem vê. "O que vê" mudou. Davi fez bem em mandar a mensagem.

## Davi honesto ainda erra, e sempre para o mesmo lado
Aqui está o modelo prometido. Todo pedido tem um **valor** $v$ para a cooperativa e um **dano esperado** $h$ para as pessoas do outro lado do dado. O certo seria aprovar quando $v > h$.

Davi sente o valor por inteiro: a entrega é dele, o elogio também. O dano ele sente em parte, porque cai sobre associados que não conhece e aparece meses depois. Escreva $\alpha h$, com $\alpha$ entre 0 e 1. Rute está na posição inversa. Sente o dano por inteiro, porque é ela que será chamada a explicar, e o valor em parte, $\beta v$.

::: teorema Cada posição tem o seu erro
Davi, decidindo sozinho, só erra aprovando o que deveria recusar, nos casos em que $\alpha h < v < h$. Rute, decidindo sozinha, só erra recusando o que deveria aprovar, nos casos em que $h < v < h/\beta$.
:::
::: demonstracao
Davi aprova quando $v > \alpha h$. Se o certo é aprovar, $v > h \ge \alpha h$, e ele aprova: não erra. Se o certo é recusar, $v \le h$, ele erra quando ainda assim $v > \alpha h$. Rute aprova quando $\beta v > h$, isto é, $v > h/\beta$. Se o certo é recusar, $v \le h \le h/\beta$, e ela recusa: não erra. Se o certo é aprovar, $v > h$, ela erra quando $v \le h/\beta$.
:::

Ninguém mentiu, ninguém foi preguiçoso. A posição entorta a balança.

A consequência honesta incomoda os dois lados. **Separar funções não elimina o erro. Troca um tipo pelo outro.** Com $v$ e $h$ sorteados entre 0 e 1 e $\alpha = \beta = 0{,}25$, Davi sozinho aprova errado em 37,5% dos pedidos, e Rute sozinha recusa errado em 37,5%. A simetria é perfeita. Quem vende a separação como ganho puro esconde a segunda metade.

Então por que separar? Por dois motivos que não são simétricos. O primeiro é quem paga: o erro de Davi cai sobre associados que não estão na sala, e o de Rute cai sobre Célio, que está ali e pode insistir. O segundo é a volta: uma recusa errada se corrige na semana seguinte; uma exposição, não.

E o que reduz o erro de Rute? Aumentar $\beta$, isto é, fazer com que ela **enxergue o valor**. Com $\beta$ em 0,5, as recusas erradas caem para 25%. É o que acontece na conversa da primeira passada. "Para quê?" informa Rute sobre $v$. "Precisa do valor exato?" diminui $h$, porque a faixa de renda expõe menos. As duas perguntas valem mais que a regra.

```svg alt="Quadrado com dano na horizontal e valor na vertical; a diagonal é a linha do certo; acima dela, uma faixa azul onde Rute recusa o que era bom; abaixo, uma faixa vermelha onde Davi aprova o que fere" legenda="Acima da diagonal, o certo é aprovar. Abaixo, recusar. As faixas coloridas são os erros de cada posição, com pesos de 0,25."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="70" y="40" width="210" height="210" fill="#17202c"/><path d="M70 250L280 40L280 197.5z" fill="#fb8b8b" fill-opacity=".75"/><path d="M70 250L280 40L122.5 40z" fill="#6aaeff" fill-opacity=".75"/><path d="M70 250L280 40" stroke="#facc15" stroke-width="3"/><path d="M70 40V250H280" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="175.0" y="272" font-size="15" text-anchor="middle" fill="#a9b7c6">dano para as pessoas</text><text x="54" y="145.0" font-size="15" text-anchor="middle" fill="#a9b7c6" transform="rotate(-90 54 145.0)">valor para a cooperativa</text><text x="183" y="62" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">Rute recusa</text><text x="183" y="79" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">o que era bom</text><text x="225" y="162" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">Davi aprova</text><text x="225" y="179" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">o que fere</text><text x="290" y="58" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">linha do</text><text x="290" y="77" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">certo</text><text x="290" y="238" font-size="15" text-anchor="start" fill="#a9b7c6">v = h</text><text x="200" y="304" font-size="15" text-anchor="middle" fill="#e6edf3">Cada posição erra para um lado.</text></svg>
```

::: limite O que o modelo deixa de fora
Valor e dano não são números que alguém possa ler, e os sorteios uniformes são uma escolha de conveniência. O modelo prova uma direção, e não uma porcentagem para a sua organização. Ele também supõe que Rute responde pelo dano. Se ninguém nunca lhe pergunta nada, $\alpha$ e $\beta$ mudam de lugar, e a dona do dado passa a errar como Davi.
:::

## Quantas pessoas a regra exige
"Quem pede não autoriza" tem um custo de pessoal que dá para calcular antes das férias.

::: teorema O tamanho mínimo da lista de quem autoriza
Seja $A$ a lista de pessoas que podem autorizar, e suponha que qualquer uma delas também possa fazer pedidos. Para que todo pedido tenha quem o autorize mesmo com $s$ pessoas da lista ausentes, é necessário e suficiente que $A$ tenha pelo menos $s + 2$ pessoas. Se quem está na lista nunca pede, são necessárias e suficientes $s + 1$.
:::
::: demonstracao
**Suficiência.** Com $s + 2$ pessoas e $s$ ausentes, sobram pelo menos duas. Quem pede é, no máximo, uma delas. Resta alguém. **Necessidade.** Com $s + 1$ pessoas, escolha uma, $x$, e suponha ausentes as outras $s$. Se $x$ pede, ninguém pode autorizar. No segundo caso, quem pede está fora da lista: com $s+1$ e $s$ ausentes sobra uma, e com $s$ pessoas todas podem faltar.
:::

Aplique às férias de Rute. Quer-se aguentar uma ausência, $s = 1$, e Davi, que está na lista, também pede. São precisas três pessoas: Rute, Davi e Lia. Com Rute fora, Davi pede e Lia autoriza. Foi o que o conserto da primeira passada montou. Se nesse mesmo período Lia ficar doente, são duas ausências, o mínimo passa a quatro, e o pedido de Davi para. **Parar é o comportamento certo**: a regra prefere a espera à autoaprovação.

Existe um segundo desenho, mais barato. Se Davi sair da lista, bastam duas pessoas, Rute e Lia, para aguentar uma ausência. Em um time de cinco, tirar Davi da lista costuma ser melhor que procurar uma quarta autorizadora.

Ninghui Li, Qihua Wang e Mahesh Tripunitara deram nome a essa preocupação: **políticas de resiliência**, que exigem que o trabalho ainda possa ser feito quando algumas pessoas faltam. Eles notaram que a pesquisa em controle de acesso tinha olhado quase só para quem **não** deve entrar, e quase nada para quem precisa conseguir entrar [@li2009, p. 2]. Mostraram também que, com muitas permissões e regras cruzadas, verificar se uma organização aguenta as ausências é um problema computacionalmente difícil [@li2009, p. 3]. A cooperativa escapa disso por ter uma permissão só. Um banco com milhares, não.

```svg alt="Em cima, lista com Rute de férias e Davi pedindo: o pedido para. Embaixo, lista com Rute, Davi e Lia: Davi pede e Lia autoriza" legenda="Para aguentar uma ausência quando quem autoriza também pede, a lista precisa de três nomes: s + 2, com s = 1."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="12" y="12" width="376" height="146" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="26" y="36" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Lista com duas pessoas</text><circle cx="80" cy="58" r="12" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="4 4"/><path d="M61 102q0-28 19-28t19 28z" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="4 4"/><text x="80" y="122" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">Rute</text><text x="80" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">de férias</text><circle cx="200" cy="58" r="12" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><path d="M181 102q0-28 19-28t19 28z" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="122" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Davi</text><text x="200" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">pede</text><text x="318" y="78" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">para</text><text x="318" y="100" font-size="15" text-anchor="middle" fill="#e6edf3">ninguém autoriza</text><rect x="12" y="170" width="376" height="146" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="26" y="194" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Lista com três pessoas</text><circle cx="70" cy="216" r="12" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="4 4"/><path d="M51 260q0-28 19-28t19 28z" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="4 4"/><text x="70" y="280" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">Rute</text><text x="70" y="300" font-size="15" text-anchor="middle" fill="#a9b7c6">de férias</text><circle cx="200" cy="216" r="12" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><path d="M181 260q0-28 19-28t19 28z" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="280" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Davi</text><text x="200" y="300" font-size="15" text-anchor="middle" fill="#a9b7c6">pede</text><circle cx="330" cy="216" r="12" fill="#facc15" stroke="#facc15" stroke-width="2.5"/><path d="M311 260q0-28 19-28t19 28z" fill="#facc15" stroke="#facc15" stroke-width="2.5"/><text x="330" y="280" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">Lia</text><text x="330" y="300" font-size="15" text-anchor="middle" fill="#a9b7c6">autoriza</text><path d="M226 232H296" stroke="#94a3b8" stroke-width="2.5"/><path d="M304 232l-11 -6v12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M226 232H298"/></circle></svg>
```

## Três dias de prazo pedem folga, e a folga some de repente
Falta entender os 11 dias. Suponha que cada resposta de Rute consuma, em média, uma hora, e que ela reserve cinco horas por semana. Os pedidos chegam sem hora marcada. A teoria das filas dá o tempo médio até a resposta quando a demanda $\lambda$ se aproxima da capacidade $\mu$, com chegadas e durações variáveis do modo mais simples:

$$ T = \frac{1}{\mu - \lambda} $$

| Pedidos por semana | Ocupação das horas reservadas | Tempo médio | Respondidos em até 3 dias |
|---|---|---|---|
| 2,5 | 50% | 2 dias úteis | 78% |
| 4 | 80% | 5 dias úteis | 45% |
| 4,5 | 90% | 10 dias úteis | 26% |
| 4,5, com Lia reservando outras 5 horas | 45% de cada uma | 1,3 dia útil | 92% |

```svg alt="Quatro barras: 2 dias com 2,5 pedidos por semana, 5 com 4, 10 com 4,5 e 1,3 com 4,5 pedidos e duas pessoas; uma linha marca 3 dias" legenda="De 4 para 4,5 pedidos a espera dobra. A segunda pessoa, na última barra, derruba a espera para menos da metade do combinado. Números inventados."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">tempo médio até a resposta, em dias úteis</text><text x="14" y="53" font-size="15" text-anchor="start" fill="#e6edf3">2,5 pedidos por semana</text><rect x="14" y="59" width="48" height="20" rx="4" fill="#34d399"/><text x="70" y="75" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">2</text><text x="14" y="107" font-size="15" text-anchor="start" fill="#e6edf3">4 pedidos por semana</text><rect x="14" y="113" width="120" height="20" rx="4" fill="#facc15"/><text x="142" y="129" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">5</text><text x="14" y="161" font-size="15" text-anchor="start" fill="#e6edf3">4,5 pedidos por semana</text><rect x="14" y="167" width="240" height="20" rx="4" fill="#fb8b8b"/><text x="262" y="183" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">10</text><text x="14" y="215" font-size="15" text-anchor="start" fill="#e6edf3">4,5 pedidos, com Lia toda semana</text><rect x="14" y="221" width="31" height="20" rx="4" fill="#34d399"/><text x="53.2" y="237" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">1,3</text><path d="M86 55v28" stroke="#e6edf3" stroke-width="2.5"/><path d="M86 109v28" stroke="#e6edf3" stroke-width="2.5"/><path d="M86 163v28" stroke="#e6edf3" stroke-width="2.5"/><path d="M86 217v28" stroke="#e6edf3" stroke-width="2.5"/><path d="M86 256v8" stroke="#e6edf3" stroke-width="2.5"/><text x="92" y="276" font-size="15" text-anchor="start" fill="#e6edf3">combinado: 3 dias</text></svg>
```

Rute não ficou mais lenta entre a primeira e a terceira linha. Ela trabalha igual. O que mudou foi a folga. De 4 para 4,5 pedidos, um aumento de 12%, a espera dobra.

A última linha é o argumento mais forte a favor da substituta permanente, e não só nas férias. A segunda pessoa não divide a espera por dois: divide por oito. E, quando Lia atende toda semana, ela chega às férias de Rute sabendo dizer não com segurança, que era o risco apontado na primeira passada.

Os números são inventados e o modelo é o mais simples que existe. Ele supõe que ninguém fura a fila e que Rute trabalha nela no mesmo ritmo todos os dias. A relação entre fila, chegada e tempo, sem essas suposições, está em [aula:littleproc].

## Uma leitora de fora com dez casos sorteados
Quem confere Rute? Ler todas as autorizações custa tempo que a cooperativa não tem. Sortear algumas custa pouco, e dá para saber o que o sorteio pega.

Suponha 40 autorizações no trimestre, das quais 4 têm finalidade vaga ou quem pediu igual a quem autorizou. Uma leitora sorteia $n$ sem repetição. A chance de encontrar pelo menos uma das quatro é:

$$ 1 - \frac{\binom{36}{n}}{\binom{40}{n}} $$

| Autorizações lidas | Chance de achar ao menos uma, se há 4 com defeito | Se há só 1 |
|---|---|---|
| 5 | 43% | 13% |
| 10 | 70% | 25% |
| 15 | 86% | 38% |

Dez leituras de cinco minutos pegam um hábito ruim em 70% dos trimestres, e quase nunca pegam um caso isolado. É o uso certo da amostra: descobrir **padrões**. O caso isolado e grave precisa da outra defesa, o formulário que impede.

A leitora não pode ser Rute, nem Lia, nem Davi. Serve alguém da auditoria interna ou da agência vizinha. E o sorteio precisa ser sorteio: se Rute escolher os dez, a conta não vale.

::: experimento Faça com os seus últimos vinte pedidos de acesso
Anote, para cada um: data do pedido, data da resposta, quem pediu, quem autorizou, a finalidade escrita e se o que foi dado é menor que o que foi pedido. Quatro contas: a mediana de dias; em quantos quem pediu e quem autorizou são a mesma pessoa; em quantos a finalidade cabe em uma frase que um titular entenderia; e a proporção em que a resposta diminuiu o pedido. A última é o melhor sinal de que alguém está lendo.
:::

# linhas
## Doze pedidos e a pergunta que cada um abre
O procedimento da parte anterior fica concreto com casos. Todos são da cooperativa fictícia. A coluna do meio é a que costuma ser pulada.

| Pedido | O que muda | Quem responde primeiro |
|---|---|---|
| Cobrança quer a renda para rever parcelas | Quem vê e para quê | Rute |
| Crédito, que já usa a renda, quer usá-la para vender seguro | Para quê | Rute |
| Crédito quer manter o acesso por mais um ano | Por quanto tempo | Rute |
| Mesmo uso, agora com a data de nascimento | O que vê | Rute |
| Corrigir rendas digitadas com um zero a mais | Nada no uso; o valor fica certo | A curadora; a ordem é de Davi |
| Atualizar a tabela de hora em hora | Nada no uso | Davi, como product owner |
| Criar um produto novo com a renda média por bairro | O que existe, e talvez o uso | Davi, como gerente; depois Rute |
| Aposentar a versão 1 | Até quando | Davi, como gerente |
| Copiar a tabela para testar um sistema | Quem vê e para quê | Rute; a primeira opção é dado fictício |
| Uma associada pede a própria renda corrigida | É direito da titular | A encarregada recebe; Rute garante a resposta |
| A auditoria interna quer ver tudo por um mês | Quem vê, com base em outra regra | Rute confere a base e registra; não julga o mérito |
| Um juiz pede os dados de uma pessoa | Obrigação legal | O jurídico; Rute é informada |

Três linhas ensinam mais que as outras. A segunda mostra que o mesmo time, com o mesmo acesso, precisa de resposta nova quando a finalidade muda. A nona é a mais esquecida: cópia para teste é uso. E as duas últimas mostram que existem pedidos em que Rute não tem o poder de recusar. Um papel bem descrito diz também isso.

## O "para quê?" tem cinco campos
A autorização de Rute, na primeira passada, saiu com faixa de renda, finalidade, prazo e motivo. Escrita por inteiro, cabe em cinco campos, e cada um impede um desvio conhecido.

| Campo | Exemplo preenchido | Desvio que impede |
|---|---|---|
| Quem | Equipe de cobrança, cinco pessoas nomeadas | "O setor inteiro" que cresce sozinho |
| O quê | Faixa de renda, em cinco faixas | Valor exato por comodidade |
| Para quê | Oferecer parcelas menores a quem perdeu renda | "Uso da área", que serve para tudo |
| Até quando | 90 dias, com aviso no dia 75 | O acesso que ninguém lembra de tirar |
| Por que sim | A faixa é suficiente; o uso favorece o associado | O carimbo sem leitura |

Dois campos merecem uma nota. **Para quê** precisa ser estreito a ponto de alguém poder dizer "isto não está coberto". A finalidade como princípio da lei, com a exigência de ser legítima, específica e informada à pessoa, está em [aula:lgpd]. **Por que sim** parece burocracia e é a parte que forma a substituta: Lia aprende a decidir lendo os motivos de Rute.

::: exemplo A resposta de Rute a Célio, por inteiro
"Célio, autorizei a **faixa de renda** dos associados com parcelas em aberto, para as cinco pessoas da sua equipe que revisam acordos. Serve para oferecer parcelas menores a quem perdeu renda, e para nada mais: usar a faixa para decidir quem cobrar primeiro é outra pergunta, e eu gostaria de ouvi-la antes. Vale por 90 dias. No dia 75, me conte quantos acordos mudaram. Se a faixa não servir em algum caso, me ligue; não peça a planilha a outra pessoa. A data em que o Davi abre o acesso é com ele."

O texto faz três coisas que um "aprovado" não faz. Diz o que **não** está coberto, com um exemplo próximo da tentação. Pede notícia do resultado, o que dá a Rute informação sobre valor. E deixa a ordem do trabalho com Davi.
:::

Falta um campo que quase nenhum formulário tem: **o que foi recusado ou reduzido**. "Pediram o valor exato; foi dada a faixa." Sem isso, a próxima equipe pede o valor exato de novo, e ninguém sabe que já houve uma conversa.

## Sete perguntas de Rute, na ordem em que ajudam
A boa entrevista de um pedido começa pelo problema e chega ao dado por último. A ordem é proposta da aula.

1. **Que decisão muda com este dado?** Se nenhuma, o pedido ainda não está pronto.
2. **O que vocês fazem hoje sem ele?** Mostra o tamanho do ganho e, às vezes, uma cópia que já existe.
3. **Qual é a menor versão que serve?** Faixa, contagem, sim ou não, amostra.
4. **De quem são estes dados, e o que essa pessoa esperaria?** Uma associada que informou a renda para pedir crédito imagina que ela será usada para quê?
5. **Quem exatamente vai abrir?** Nomes ou um grupo com dono, e não "a área".
6. **O que acontece no dia em que isto vazar?** Quem é avisado, e quem sofre.
7. **Quando podemos desligar?** Uma data, ou o acontecimento que encerra o uso.

A segunda pergunta merece paciência. É comum descobrir ali que a área já usa o dado há meses, por um arquivo antigo. Punir quem contou garante que ninguém mais conte. Rute ganha mais regularizando o uso e fechando a cópia.

A quarta é a única em que a titular entra na conversa. Se a resposta for "ela se surpreenderia", pare. Pode haver base legal e ainda assim ser má ideia. Uma cooperativa vive da confiança de quem é dona dela, no sentido societário da palavra.

## Quatro normas que já fizeram esta separação
A regra de que quem decide o uso não deve ser quem confere o uso não nasceu nas equipes de dados. Quatro textos, de lugares diferentes, a escrevem com palavras próprias. Vale ler o que cada um exige, porque as diferenças ajudam a desenhar o seu caso.

**O regulamento brasileiro da encarregada.** A Resolução 18 da ANPD, de julho de 2024, trata de um papel diferente do de Rute, e resolve os mesmos problemas. Nas ausências, a função é exercida por substituto **formalmente designado**, e a falta da titular do papel não pode virar obstáculo para as pessoas [@anpd18, art. 4º]. A organização deve dar os meios necessários, inclusive gente [@anpd18, art. 10]. A encarregada pode acumular funções se der conta de todas e se não houver conflito de interesse [@anpd18, art. 19]. E o conflito pode aparecer justamente quando ela acumula a tarefa com decisões estratégicas sobre o tratamento dos dados [@anpd18, art. 19, § 1º]. Troque os nomes e está ali o quadro das férias: substituto, tempo reservado, acúmulo permitido com limite.

**O tribunal europeu.** Em fevereiro de 2023, o Tribunal de Justiça da União Europeia examinou o caso de um encarregado que também presidia o conselho de trabalhadores da empresa. A resposta: existe conflito quando a outra função o leva a determinar os objetivos e os meios do tratamento, porque caberia a ele próprio, com independência, rever essas escolhas. Se há conflito em um caso concreto, decide-se olhando a estrutura da organização [@xfab2023, parágrafos 44 a 46]. O tribunal não proibiu acumular. Proibiu acumular a decisão com a revisão dela.

**A guardiã nos serviços de saúde ingleses.** Desde os anos 1990, organizações de saúde na Inglaterra nomeiam uma pessoa que zela pelo uso de informação confidencial de pacientes. A orientação oficial de 2021 contava mais de 22 mil. Ela recomenda considerar uma substituta e, onde isso não couber, alguém experiente que cubra as férias [@ndg2021, p. 9]. Recomenda tempo dedicado e registro escrito das razões [@ndg2021, p. 13]. E diz que, em geral, a guardiã não deveria ser a mesma pessoa que responde pelo risco de informação, por causa do possível conflito [@ndg2021, p. 11]. Há um traço que falta nos modelos corporativos: a sétima diretriz do papel afirma que o dever de compartilhar, quando isso ajuda a cuidar da pessoa, é tão importante quanto o de proteger [@ndg2021, p. 10]. A guardiã pode errar por dizer não.

**O regulador bancário brasileiro.** A cooperativa de crédito é instituição autorizada pelo Banco Central, e as normas de controle interno valem para ela. A Resolução 4.968 do Conselho Monetário Nacional pede que os controles tratem da segregação das funções, de forma a evitar conflito de interesses, e da identificação e monitoramento independentes das áreas em que o conflito é possível [@cmn4968, art. 5º, III]. Some-se o dever de sigilo sobre operações e serviços, que a Lei Complementar 105 estende expressamente às cooperativas de crédito [@lc105, art. 1º]. Se a renda da tabela está coberta por esse sigilo, e em que usos internos, é pergunta para o jurídico da cooperativa. O ponto para Davi é outro: na instituição dele, separar pedido e autorização pode ser exigência, e não só boa ideia.

| | Encarregada (Brasil) | Encarregado (União Europeia) | Guardiã (Inglaterra) | Controle interno (CMN) |
|---|---|---|---|---|
| Pode acumular? | Sim, sem conflito | Sim, sem conflito | Sim, com cuidado | Funções segregadas |
| Substituto | Obrigatório e formal | Não é o tema do caso | Recomendado | Não é o tema do artigo |
| Decide ou aconselha? | Orienta | Fiscaliza e orienta | Aconselha; na prática, às vezes decide | Exige que alguém separado confira |
| O que ela não faz | Não responde pela conformidade no lugar da organização | Não define os fins | Não substitui o encarregado | Não diz o nome dos cargos |

Nenhum dos quatro usa a expressão "dona do dado". Rute é um papel de gestão, desenhado pela cooperativa. As normas servem de fonte de projeto e de limite, e não de definição.

## Quem pode acumular o quê
A primeira passada deixou Davi com dois papéis e tirou dele o terceiro. O raciocínio geral cabe em um quadro. Leia cada cruzamento perguntando se uma função **confere** a outra.

| Acumular | Problema | Pode? |
|---|---|---|
| Gerente de produto e product owner | O longo prazo perde para a semana | Sim, dizendo o chapéu em voz alta |
| Dona do dado e curadora | Quem define também corrige | Sim, em time pequeno, com histórico das mudanças |
| Dona do dado e gerente do produto | Autoriza o uso que faz o produto crescer | Só se nunca autorizar pedido próprio ou do seu produto |
| Dona do dado e quem dá a chave no sistema | Decide e executa sem deixar rastro | Só com registro que outra pessoa lê |
| Dona do dado e encarregada | A orientação vira autorização | Evite; peça análise jurídica do caso |
| Quem pede e quem autoriza | Ninguém pergunta "para quê?" | Não |
| Quem autoriza e quem audita as autorizações | Confere o próprio trabalho | Não |

Repare que o problema da primeira linha é de atenção, e o da sexta, de controle. São defeitos diferentes. O primeiro se resolve com agenda. O segundo não se resolve com boa vontade.

## Onde a regra mora: no formulário, no registro e no calendário
Em 1987, David Clark e David Wilson trouxeram a **separação de funções** da contabilidade para a computação. O exemplo clássico é uma compra: uma pessoa pede, outra emite a ordem, outra recebe a mercadoria e outra autoriza o pagamento. Para fraudar, seria preciso combinar com alguém. Um encontro técnico discutiu a proposta no mesmo ano, e o relatório, publicado pelo instituto de padrões dos Estados Unidos, tem uma escala útil [@nist1989]. A forma mais fraca de separação é duas pessoas fazerem a mesma coisa. A mais forte dá as partes a pessoas com motivos e habilidades bem diferentes [@nist1989]. A dupla Rute e Davi é forte por esse critério: ela responde pelo uso, ele pela entrega. Duas pessoas do time de Davi, uma pedindo e outra autorizando, seria fraca, mesmo cumprindo a regra no papel.

Três lugares seguram a regra quando a semana aperta:

1. **O formulário** tira da lista de autorizadoras o nome de quem preencheu e o de quem se beneficia. A segunda parte é a que falta. Davi pediu "em nome da cobrança"; se Célio autorizasse, o formulário ingênuo aceitaria.
2. **O registro** guarda os cinco campos e não deixa editar o passado. Uma correção é uma linha nova.
3. **O calendário** acaba com o acesso no dia combinado, sem depender de alguém lembrar. Prazo que precisa de memória é intenção.

## O dado que nasce de outro dado
Davi cria a "renda média por bairro". Quem é a dona? As respostas rápidas erram nos dois sentidos. "É da Rute, porque veio da renda" dá a ela um poder sobre tudo o que um dia tocou a tabela. "É do Davi, porque ele construiu" lava o dado: somar uma coluna já serviria para escapar da pergunta.

O modelo britânico propõe um caminho. Quando dados de origens diferentes se juntam ou passam por uma plataforma, a dona da origem concorda com as **condições**: se transfere ou mantém a responsabilidade, como o acesso será administrado e que decisões os outros podem tomar por ela [@gds2026, seção 7]. Na cooperativa, isso vira uma cláusula por produto:

- Rute aceita a média por bairro, para planejar agências, com pelo menos 30 pessoas em cada bairro.
- Abaixo de 30, a linha não sai. Em um bairro com dois associados, a média revela um ao outro.
- Dentro dessas condições, Davi decide sozinho quem usa.
- Fora delas, a pergunta volta para Rute.

O número 30 é um exemplo, e não um limiar seguro. A escolha pede alguém que conheça a técnica. O que a cláusula ensina é a forma: a dona não aprova cada uso do derivado, aprova o **espaço** em que os outros decidem. É o jeito de o papel crescer sem virar fila.

## O tamanho do freio depende do que está na pista
Pedir a Rute a mesma atenção para uma lista de feriados e para a renda dos associados gasta o tempo dela onde não faz falta. A separação pode ter três intensidades, combinadas uma vez e escritas ao lado de cada tabela.

| Se um erro | Exemplo | Quem decide um uso novo | Prazo |
|---|---|---|---|
| Não machuca ninguém | Feriados, endereços de agências | O gerente do produto, sozinho | Na hora |
| Machuca pouco e tem volta | Contagens por bairro, dentro das condições | O gerente, e Rute lê uma amostra | Um dia |
| Machuca e não tem volta | Renda, dívidas, saúde | Rute ou Lia, antes do acesso | Três dias úteis |

A classificação precisa olhar a **combinação**. Bairro, idade e profissão, separados, ficam na segunda linha. Juntos, em um bairro pequeno, descrevem uma pessoa só, e o conjunto sobe para a terceira.

**O caminho rápido** cuida da urgência sem abrir a porta. Ele vale quando esperar causa dano a alguém, como a associada que perde o prazo de um acordo. Quem está de plantão libera o mínimo, por um dia, e escreve por quê. No dia útil seguinte, Rute ou Lia confirma ou desliga. Todo uso do caminho rápido aparece no relatório do trimestre.

Dois sinais dizem se o desenho está saudável. Se o caminho rápido nunca é usado, talvez ninguém saiba que existe. Se passa de um em cada dez pedidos, o prazo normal está longo demais para o trabalho real, e a exceção virou a regra. O limite de um em dez é proposta da aula.

## Quando Rute diz não e Davi discorda
O papel de dona só existe se o "não" valer, e só é legítimo se puder ser revisto. Um caminho de quatro degraus, com prazo em cada um:

1. **Reduzir.** Menos colunas, faixa em vez de valor, menos gente, menos tempo. Resolve a maior parte.
2. **Experimentar.** Trinta dias, com um relato no fim sobre o que o dado mudou.
3. **Escrever a discordância.** Davi registra o que a cooperativa perde com a recusa. Rute registra o dano que quer evitar. Uma página, os dois lados.
4. **Subir.** Uma pessoa acima dos dois decide em cinco dias, com a página na mão. A encarregada opina quando há dado pessoal. A decisão e o nome ficam no registro.

O quarto degrau precisa de uma regra que protege Rute: **quem decide por cima passa a responder pelo uso**. Se a diretoria libera o que Rute recusou, a diretoria assina. Sem isso, a escada vira um modo de usar o nome dela.

E uma que protege Célio: o silêncio não é resposta. Passados três dias úteis, o pedido vai para Lia. Aprovar por falta de resposta seria absurdo. Deixar parado sem aviso também é uma decisão, sem ninguém que a assine.

## Meio dia de passagem, bem usado
A primeira passada recomendou Lia, com três pedidos antigos. Este é o roteiro da manhã.

| Tempo | Conteúdo | Por que |
|---|---|---|
| 40 min | Três pedidos resolvidos: um sim, um não, um "sim, menor" | Ensina o critério, e não a regra |
| 40 min | Lia decide dois pedidos antigos sem saber a resposta; comparam | Mostra onde as duas divergem |
| 20 min | O que Lia não decide sozinha, e para quem liga | Tira o medo que faz negar tudo |
| 20 min | Pedidos a caminho: quem pede, qual a pressão | Evita a primeira surpresa |
| 10 min | Onde ficam o formulário, o registro e os prazos que vencem | O trivial que para uma semana |

O segundo bloco é o mais valioso. Se as duas divergem em um de dois casos, o critério de Rute mora na cabeça dela, e a cooperativa acabou de descobrir. Quando Rute voltar, as duas leem juntas o que Lia decidiu. O que Lia fez diferente pode ser um erro. Pode também ser melhor.

## Noventa dias para sair do nome ao costume
Uma organização que nunca teve dona do dado não precisa de um programa. Precisa de um dado e de três meses. O roteiro é proposta da aula, e começa pelo que dói.

**Semanas 1 e 2: um dado.** Escolha o conjunto em que um erro machucaria mais alguém. Liste quem tem acesso hoje, tirado do sistema, e não da memória. A lista costuma ser maior que a esperada, e a surpresa faz mais pelo projeto que qualquer apresentação.

**Semanas 3 e 4: um nome, com horas.** A diretoria nomeia a dona e a substituta por escrito, com o tempo reservado na agenda e o direito de recusar. Sem as três coisas, pare aqui.

**Semanas 5 a 8: pedidos novos pelo caminho novo.** Só os novos. Cinco campos, três dias, registro aberto às áreas. A dona conversa com cada pessoa que pede. Mexer nos acessos antigos ao mesmo tempo afoga o papel na primeira semana.

**Semanas 9 a 11: os antigos, em lotes.** Cada área diz para que usa o que tem. O que ninguém defende é desligado com aviso de dez dias e religado no mesmo dia, se fizer falta. A possibilidade de religar tira o medo de responder.

**Semana 12: prestar contas.** Uma página para a diretoria e para as áreas: pedidos, mediana de dias, quantos foram reduzidos, quantos acessos antigos caíram, um caso em que o dado ajudou alguém e um em que a resposta foi não. Decidam juntos se o próximo dado entra.

O erro mais comum é começar pela política de dez páginas. O segundo é começar por todos os dados. Os dois adiam o dia em que alguém precisa dizer não pela primeira vez, e é nesse dia que o papel começa a existir.

## Uma carta para os três papéis
Tudo isto cabe em uma folha, que se lê em dois minutos e se revê uma vez por ano.

| | Dona do dado | Gerente de produto | Product owner |
|---|---|---|---|
| Pessoa e substituta | Rute; Lia | Davi; Elisa | Davi; Tomé |
| Decide | Uso, finalidade, guarda, condições dos derivados | O que existe, muda e acaba | A ordem do trabalho |
| Não decide | Prioridade do time | Uso novo de dado pessoal | Uso novo; fim do produto |
| Prazo de resposta | 3 dias úteis | 5 dias úteis | No próximo planejamento |
| Tempo reservado | 5 horas por semana | 4 horas por semana | Metade da semana |
| Consulta sempre | Encarregada, em uso novo de dado pessoal | Quem usa o produto | O time |
| Presta contas a | Diretoria, por trimestre | Diretoria, por trimestre | Áreas usuárias |
| Deixa de valer se | Mais de 5 pedidos por semana | Mais de 6 produtos | Dois times |

As duas últimas linhas são as que faltam em quase toda carta de papel. A penúltima diz a quem a dona responde: um papel que cobra de todos e não presta contas a ninguém é outra forma de pseudopropriedade. A última diz quando a folha caduca, para que a mudança não dependa de alguém reclamar.

# quebre
## Barings: a mesma pessoa negociava e registrava
O caso mais citado de funções juntas aconteceu em um banco inglês de mais de 230 anos, em 1995. Na subsidiária de Singapura, a mesma pessoa chefiava a mesa que negociava e o setor que registrava e liquidava as operações. Ela fez negócios sem autorização, escondeu as perdas em uma conta e adulterou registros. O banco quebrou [@rba1995].

O detalhe que serve a Rute e Davi está um ano antes. Em 1994, a auditoria interna recomendou tirar dessa pessoa a responsabilidade pelos registros. O ministro das Finanças disse ao Parlamento que o banco não cumpriu a recomendação [@hansard1995]. A comissão de supervisão concluiu que a causa não foi a complexidade dos produtos, e resumiu em uma lição: separar funções é fundamental em qualquer sistema de controle [@rba1995].

Três paralelos, com medida. **Alguém avisou**, e o aviso custava dinheiro e um conflito. **O lucro parecia ótimo**, e ninguém pergunta demais quando o resultado agrada. **A supervisão era ambígua**: a pessoa respondia a chefias diferentes, e nenhuma se via como responsável. Troque lucro por "entrega rápida" e o quadro cabe em qualquer time de dados.

::: limite Onde o paralelo acaba
No banco houve ocultação deliberada. No registro das férias de Rute, ninguém agiu de má-fé. A separação de funções nasceu contra a fraude, e na vida de um time de dados ela serve muito mais contra a distração e a pressa. Tratar Davi como suspeito seria aprender a lição errada.
:::

## Royal Free e DeepMind: a finalidade dita não era a finalidade em curso
Em 2015, um hospital público de Londres começou a passar dados identificáveis de pacientes a uma empresa de tecnologia, para desenvolver um aplicativo de alerta de lesão nos rins. O hospital internava cerca de 1,6 milhão de pacientes por ano, e o histórico enviado voltava até 2010, segundo o estudo de Julia Powles e Hal Hodson [@powles2017].

Havia um acordo assinado. Havia pessoa responsável pela governança da informação, que o assinou pelo hospital. Havia avaliação de segurança. No formulário de Rute, quase todos os campos estariam preenchidos. O que falhou foi o **para quê**. O hospital declarou que o uso era cuidado direto das pessoas. A guardiã nacional de dados respondeu que o aplicativo ainda estava em teste e não era usado para cuidar de ninguém; portanto, aquela base não servia. Apontou também que os pacientes não tinham sido informados e que a avaliação de impacto deveria ter vindo no começo [@ndg2016]. Em julho de 2017, a autoridade de proteção de dados concluiu a investigação, e a guardiã reafirmou a posição [@ndg2017].

O caso separa duas coisas que a pressa junta: a finalidade **futura** do produto e a finalidade **atual** do uso. O aplicativo queria cuidar de pessoas. Naquele mês, os dados serviam para testar software. A pergunta de Rute tem de ser feita no presente: para que este dado será usado **na semana que vem**?

Ela traz ainda uma lição sobre quantidade. O alerta interessava a quem tinha risco nos rins. Os dados eram de muito mais gente. "Precisa do valor exato?" tem uma irmã: "precisa de todo mundo?".

::: limite Como ler esta fonte
Powles e Hodson são críticos do acordo, e parte da apuração saiu antes na revista em que Hodson trabalhava. A empresa contestou o artigo na mesma publicação científica, e os dois responderam. As afirmações sobre a base legal, aqui, vêm da carta e da nota da guardiã nacional.
:::

## O acúmulo que acontece ao longo do tempo
Juntar funções não exige dois cargos no mesmo dia. Lujo Bauer e colegas lembram um banco francês que relatou, em 2008, uma perda de 7,2 bilhões de dólares: a pessoa tinha passado da área que controlava as operações para a mesa que as fazia, e os acessos antigos não foram retirados [@bauer2009, p. 899]. Ninguém autorizou a combinação. Ela se formou sozinha.

Em times de dados, isso é rotina. A analista que cuidava dos cadastros vai para a cobrança e continua vendo os cadastros. A regra "quem pede não autoriza" olha o pedido, e aqui não houve pedido. O controle que pega esse caso é outro: **toda mudança de função reabre os acessos da pessoa**, e a dona de cada dado confirma ou retira. Não é preciso esperar uma revisão anual.

O mesmo grupo entrevistou treze pessoas que administram acesso a prédios e arquivos em cinco organizações. Dois achados falam com a cooperativa. Quem define a política e quem a aplica no sistema são, em geral, pessoas diferentes, e o maior problema de quem aplica é saber o que deve mudar e quando [@bauer2009, p. 901-902]. E as quatro pessoas que comentaram a ideia de dois grupos independentes mandarem no mesmo recurso acharam a ideia ruim: ninguém quer ser culpado por uma mudança que não fez [@bauer2009, p. 902]. Isso é um argumento contra dar o mesmo poder a Rute **e** a Lia ao mesmo tempo sem regra. A substituta funciona quando as duas partilham o registro e um critério, e quando se sabe quem respondeu a cada pedido.

::: limite Quem foi ouvido
São treze pessoas, em universidades e organizações sem fins lucrativos, e a maior parte cuidava de portas e cartões. As autorias avisam que empresas grandes podem ter outros problemas [@bauer2009, p. 901].
:::

## O papel que diz não para se proteger
O modelo da parte anterior previu que Rute, sozinha, erra por recusar. A cartilha federal descreve esse erro no serviço público: o dado fica indisponível porque quem cuida dele age como proprietário, tem visão curta sobre a utilidade fora da sua área ou não ganha nada ao compartilhar [@cartilha2026, p. 16].

As três causas pedem remédios diferentes. Quem age como proprietária precisa prestar contas. Quem não vê a utilidade precisa ouvir quem usa. Quem não ganha nada ao dizer sim está respondendo a um incentivo: se um vazamento custa o cargo e uma recusa não custa nada, recusar é a escolha sensata para a pessoa e ruim para a organização. Conte as duas coisas no relatório do trimestre: usos permitidos que deram resultado e danos evitados.

Um sinal de alerta aparece cedo. Quando as áreas começam a pedir o dado "por fora", a planilha enviada por mensagem, a cópia antiga, a pessoa que "tem acesso", a dona perdeu o controle e ainda acha que o tem. A primeira passada chamou atenção para isso ao falar do pedido parado. Uma recusa sem alternativa produz o mesmo efeito.

## Nomear donos não cria cuidado
Muitas iniciativas começam e terminam em uma lista de nomes. Saumya Munasingha, Heidi Hietala e Nada Elgendy acompanharam uma fabricante finlandesa de cerca de 300 pessoas que fazia o caminho. O ponto de partida era conhecido: gastava-se um tempo considerável para descobrir quem era responsável por um dado e pedir acesso, e áreas diferentes publicavam números diferentes sobre o mesmo assunto [@munasingha2024, p. 3-5]. O projeto ligou cada conjunto de dados a uma pessoa e pôs o fluxo de pedidos em uma ferramenta. É um estudo de uma empresa, feito com ela, durante cinco meses. Ele mostra que o arranjo é possível, e não mede se durou.

Nirian Santos comparou, em dissertação na Universidade Católica de Brasília, como duas empresas brasileiras com programas de governança repartem as decisões sobre dados. Os arranjos eram bem diferentes entre si, com o mesmo nome de programa [@santos2016, p. 61]. É pouco para generalizar, e suficiente para desconfiar de modelo pronto. Copiar o quadro de papéis de outra organização traz os títulos e deixa as horas, a substituta e o direito de dizer não.

Três perguntas separam papel de enfeite: quando foi a última vez que esta pessoa disse não? Quantas horas da semana dela são para isto? Quem atendeu quando ela faltou?

## Quatorze segundos de silêncio
"E quem é a dona do dado de assistência especial?", pergunta Ravena, principal de dados de uma companhia aérea fictícia. É o cadastro de quem precisa de cadeira de rodas, de acompanhante, de um lugar para o cão-guia. Seis pessoas na sala. Quatorze segundos.

"Eu só uso", diz Gilson, que chefia os aeroportos.
"Nós guardamos", diz Plínio, da infraestrutura.
"O jurídico não pode ser?", pergunta alguém.
"Põe o Plínio por enquanto", diz Teodora, a diretora de clientes, olhando o relógio.

Ninguém ali é preguiçoso. O último dono de um dado parecido na empresa foi um coordenador chamado Everaldo. Quando uma lista vazou, descobriu-se que ele tinha pedido, por escrito e duas vezes, que se cortassem acessos. Mesmo assim, foi ele quem depôs, sozinho, na investigação. Todos na sala conhecem a história, e ninguém a menciona.

Recusar, então, é uma leitura correta do lugar. Zhang, Nahrgang, Ashford e DeRue deram nome ao que segura as pessoas antes de assumir uma liderança que o cargo não exige: o risco nas **relações**, o risco para a **imagem** e o risco **prático**, de sair prejudicada. Acompanharam 454 pessoas em 89 equipes de consultoria de um curso de administração. Quando a percepção de risco de alguém diminuía com o tempo, a contribuição como liderança aumentava, embora não do mesmo modo para os três riscos. Em equipes com mais conflito pessoal, dois deles, o das relações e o da imagem, diminuíam menos [@zhang2020]. Lemos o resumo. São estudantes em equipes temporárias, e a dona de um dado é nomeada, e não voluntária. O estudo serve aqui como lista de perguntas.

Ravena fez as três a Gilson, no dia seguinte, tomando café longe da sala.

*"Com quem você briga se aceitar?"* Com os gerentes de seis aeroportos, que hoje mandam a lista por mensagem a quem empurra as cadeiras. "Vou ser o chato que tirou a lista deles."

*"O que vão pensar de você se algo der errado?"* "Que eu não entendo de dado. E não entendo mesmo."

*"O que você perde?"* "O emprego, se vazar. Olha o Everaldo."

Havia uma quarta coisa, que ele disse na porta. Em maio, uma passageira ficou 50 minutos em uma cadeira, em um corredor, porque a lista tinha a data errada. "Dessa eu lembro toda semana." Gilson já se sentia dono da consequência. O que ele recusava era a assinatura sem os meios.

**Três propostas chegaram a Teodora.** A primeira era a dela: Plínio, por enquanto. Fecha a pauta hoje e entrega o "para quê?" a quem nunca viu uma passageira. E "por enquanto", sem data, é um dos nomes de sempre. A segunda era nomear Gilson por portaria: ele é a pessoa certa, e aceitaria, com a cara de quem recebe uma multa. A terceira veio do próprio Gilson, em meia página, e Ravena só corrigiu a ordem:

- Quatro horas por semana, e ele sai do comitê de uniformes.
- Uma substituta com nome, Anastácia, do aeroporto de maior movimento.
- Direito de cortar um acesso no mesmo dia, sem pedir licença.
- Se ele recomendar um cuidado e a empresa decidir não pagar, **quem decidiu assina o risco**.
- Seis meses, e depois a pergunta volta: serve, e serve com ele?

A quarta linha ficou três dias na mesa de Teodora. Ela teria de assinar, com o próprio nome, os cuidados que não pagasse. Assinou. A primeira assinatura veio logo: a troca dos rádios que transmitiam nomes em voz alta ficou para o ano seguinte, e a folha diz por quem. Ninguém gostou de a ler. O projeto que esperava uma dona atrasou duas semanas, e a comissão de uniformes escolheu um tecido que Gilson detesta.

::: exercicio As condições de quem vai aceitar
Pedem que você seja a dona ou o dono de um dado que você usa muito e controla pouco. Escreva: (a) o que você teme, um item para cada risco (relações, imagem, prática); (b) até cinco condições, cada uma ligada a um temor; (c) a frase que diria se só três fossem aceitas. Diga qual das cinco você não negocia, e por quê.
:::
::: solucao
Um exemplo: temo brigar com as filiais, então peço que a diretora anuncie a mudança, e não eu. Temo parecer que não entendo, então peço uma pessoa técnica duas horas por semana. Temo responder pelo que não pude evitar, então peço que o risco recusado seja assinado por quem o recusou. A frase: "com estas três, aceito por 90 dias e só para os acessos novos; para os antigos, continua a responder quem os abriu". A última condição não se negocia, porque sem ela o papel serve para escolher um culpado antes do acidente.

**Correção, de 0 a 5.** Nomeia temores verdadeiros, sem se diminuir nem acusar (1). Liga cada condição a um temor (1). Pede meios, como horas, substituta e direito de recusar, e não só apoio (1). A contraproposta reduz o alcance em vez de aceitar tudo ou nada (1). Justifica a condição inegociável pelo efeito sobre quem está no dado, e não só pela própria proteção (1).
:::

**Um degrau acima.** Quem é principal ouve o silêncio como dado sobre o cargo, e não sobre as pessoas, e não o preenche com o time de tecnologia, que diria sim por educação. Uma diretora faz uma pergunta que ninguém lhe fará: o que aconteceu com a última pessoa que aceitou? Teodora não vazou lista nenhuma. Ela leu os dois avisos de Everaldo, respondeu "vamos ver" e o deixou depor sozinho. Os quatorze segundos começaram ali. Uma conversa pública sobre o que a empresa devia a ele faria mais pelos próximos donos do que qualquer política nova.

## Em 382 órgãos federais, os papéis foram o começo da conversa
O Tribunal de Contas da União avaliou, em 2022, como 382 organizações públicas federais se adaptavam à LGPD. O método foi a autoavaliação: um questionário de 60 perguntas, respondido pela própria gestão. A maior parte, 58,9%, estava no início do caminho [@tcu2022resumo].

As recomendações do acórdão falam a língua desta aula. O tribunal pediu que os contratos com quem trata dados em nome do órgão digam com clareza os papéis e as responsabilidades, e que se definam os de cada parte quando mais de uma organização decide. Pediu também à ANPD orientação sobre responsabilidades, perfis e **lugar no organograma** do encarregado [@tcu2022, itens 9.1.2, 9.1.3 e 9.4.1]. Dois anos depois veio a Resolução 18, com substituto, meios e conflito de interesse.

Há um pedido que costuma ser esquecido. O mesmo acórdão recomenda procedimentos internos **mais céleres** e controles simplificados para o uso compartilhado entre órgãos da administração direta [@tcu2022, item 9.1.9]. Quem controla também reclamou da lentidão. O tribunal não viu contradição entre separar papéis e responder depressa, e a cooperativa pode aprender com isso: o caminho rápido, com regras, faz parte do controle.

::: limite O que a autoavaliação mede
Quem respondeu avaliou a própria casa, em 2022, e o quadro pode ter mudado. O número diz como as organizações se viam. Não diz quantas pessoas liam os pedidos.
:::

## O custo de separar em um time de cinco
A crítica mais séria à regra vem de quem tem pouca gente. Uma pessoa a mais em cada decisão é tempo de verdade, e o caso da cooperativa mostra: três dias úteis de espera por uso novo.

Quando o dado não é pessoal, nem sigiloso, nem capaz de causar dano, junte tudo em uma pessoa e escreva isso. Uma tabela de feriados não precisa de Rute. Reserve a separação para onde o erro cai sobre alguém que não está na sala.

Quando o dado pede separação e não há gente, há três saídas honestas antes de desistir: a substituta de outra área, como Lia; a conferência **depois**, com alguém de fora lendo todas as autorizações do mês; e o acordo com uma organização parecida, em que cada uma confere a outra. A orientação inglesa prevê esse arranjo, com uma guardiã partilhada entre instituições pequenas, desde que se pergunte por tempo, acesso à informação e conflito [@ndg2021, p. 8-9]. A terceira saída tem um cuidado óbvio com sigilo, e pede o jurídico.

## Dizer o chapéu em voz alta ajuda, e não desfaz o interesse
A primeira passada mostrou Davi anunciando: "como gerente de produto, digo isto; como product owner, digo aquilo". É um bom hábito. Ele evita que uma decisão de semana pareça uma decisão de ano, e permite que alguém responda à pergunta certa.

O hábito tem um limite que vale conhecer. Anunciar o chapéu informa quem ouve. Não muda o que Davi enxerga. Se os dois papéis puxam para o mesmo lado, como entregar rápido, trocar de chapéu não traz nenhum ponto de vista novo para a sala. O modelo dos dois erros explica: o $\alpha$ de Davi é o mesmo com qualquer chapéu.

Use a regra prática: **chapéu em voz alta resolve confusão; pessoa diferente resolve conflito**. Gerente e product owner se confundem. Quem pede e quem autoriza estão em conflito. Aplicar o remédio de um ao outro produz as duas falhas conhecidas: gente demais para decidir uma coluna, ou gente de menos para autorizar a renda.

## Duas pessoas também combinam
A separação de funções tem um limite conhecido desde que foi escrita: ela impede uma pessoa de agir sozinha, e não duas de agir juntas. Em time pequeno, a combinação raramente é má-fé. É gentileza. Rute aprova o pedido de Davi porque ele a ajudou na semana passada. Davi não insiste porque os dois almoçam juntos.

O relatório do encontro sobre a proposta de Clark e Wilson sugere trocar as pessoas de posição de tempos em tempos [@nist1989]. Em uma cooperativa, isso já acontece se Lia atende parte dos pedidos o ano inteiro. E uma leitora de fora, uma vez por trimestre, com dez autorizações sorteadas, vê o que as duas deixaram de ver.

## Quem perde com esta divisão
**A titular.** Os três papéis cuidam de dados sobre ela, e nenhum a representa. Rute responde pelo uso diante da diretoria. Se a pergunta "o que diria a associada se lesse esta autorização?" não estiver no formulário, ninguém a faz.

**Rute.** O papel dá a responsabilidade primeiro e o tempo depois, quando dá. Quando algo vaza, há um nome na folha. Uma dona sem horas, sem substituta e sem direito de recusar é um para-choque.

**Quem não tem o nome certo.** Célio conhece Davi e pergunta no corredor. A agente da agência do interior não conhece ninguém. O formulário a protege mais que a Célio. É um bom argumento para tirar as decisões do corredor, inclusive as que dariam certo ali.

**Quem precisa com urgência.** Uma associada em dificuldade espera três dias pela revisão da parcela porque o acesso da cobrança está em análise. O prazo é curto para a cooperativa e longo para ela. Preveja um caminho rápido, com conferência no dia seguinte, e conte quantas vezes foi usado.

# agora
## Exercícios, do endereço da pergunta ao caso inteiro
::: exercicio 1. Que pergunta é esta?
Diga que papel responde primeiro e por quê: (a) o marketing quer mandar um cartão de aniversário usando a data de nascimento do cadastro; (b) a tabela passa a ser atualizada duas vezes por dia; (c) o time quer parar de manter um relatório que duas pessoas abrem; (d) a equipe que já usa a renda contrata uma consultoria, que também vai usá-la.
:::
::: solucao
(a) Dona do dado. A data foi informada para identificar a pessoa; o cartão é outra finalidade, por simpática que seja. (b) Product owner: nada muda no uso. (c) Gerente de produto: é o fim de um produto, e a revisão tem método próprio em [aula:revisaodados]. (d) Dona do dado. A finalidade é a mesma e **quem vê** mudou, para fora da organização. Entram também o contrato com a consultoria e o jurídico.

Quem erra a (d) costuma pensar em "a mesma equipe". Conte pessoas, e não áreas.
:::

::: exercicio 2. A lista das férias
Um hospital tem duas pessoas que podem autorizar uso novo de dados, e as duas também fazem pedidos. (a) O que acontece quando uma sai de férias e a outra precisa pedir? (b) Quantas pessoas a lista precisa ter para aguentar duas ausências ao mesmo tempo? (c) Há uma saída sem contratar nem nomear ninguém?
:::
::: solucao
(a) O pedido para: a única autorizadora presente é quem pede. (b) Pelo teorema, $s + 2 = 4$. (c) Sim: decidir que quem está na lista não faz pedidos, e que outra pessoa pede por essas áreas. Com quem autoriza fora dos pedidos, seriam três para duas ausências, e duas para uma. O custo é achar quem peça, e essa pessoa precisa ser de verdade a interessada. Se ela assinar por encomenda, a regra é cumprida no papel e burlada no fato.
:::

::: exercicio 3. A fila de Rute
Rute reserva 5 horas por semana, e cada resposta leva cerca de uma hora. Chegam 4,5 pedidos por semana. A diretoria propõe três remédios: (a) cobrar de Rute respostas mais rápidas; (b) dobrar as horas dela; (c) dar a Davi os pedidos de dados que não são pessoais, um terço do total. Use $T = 1/(\mu - \lambda)$ em semanas, com cinco dias úteis, e recomende.
:::
::: solucao
Hoje: $1/(5 - 4{,}5) = 2$ semanas, ou 10 dias úteis.

(a) Não muda $\lambda$ nem $\mu$. O que pode mudar é a leitura: respostas em meia hora viram carimbo. (b) $\mu = 10$: $1/(10 - 4{,}5) \approx 0{,}18$ semana, menos de um dia útil. (c) $\lambda = 3$: $1/(5-3) = 0{,}5$ semana, 2,5 dias úteis.

**Recomendação:** (c) primeiro. Cumpre os três dias na média sem custo novo e tira de Rute perguntas que não pediam separação. A média esconde os casos demorados: com $\mu - \lambda = 2$, cerca de 30% dos pedidos ainda passariam de três dias, porque $e^{-2 \times 0{,}6} \approx 0{,}30$. Se o prazo é um compromisso, some algumas horas de Lia. A opção (a) é a única que piora o controle fingindo melhorar o prazo.
:::

::: exercicio 4. O erro de cada posição
No modelo da aula, com $\alpha = \beta = 0{,}25$, um pedido tem valor 6 e dano 4. (a) O que decidem Davi sozinho e Rute sozinha? (b) E se a conversa trocar o valor exato pela faixa, com valor 5 e dano 1? (c) O que isso diz sobre a melhor maneira de reduzir recusas erradas?
:::
::: solucao
(a) O certo é aprovar, porque $6 > 4$. Davi compara 6 com $0{,}25 \times 4 = 1$ e aprova. Rute compara $0{,}25 \times 6 = 1{,}5$ com 4 e recusa: erro. (b) O certo continua sendo aprovar, $5 > 1$. Rute compara $1{,}25$ com 1 e aprova. (c) O pedido menor foi aprovado por Rute **sem** que ela mudasse de critério. Reduzir o dano por desenho converte uma recusa errada em um acordo. O valor total caiu de 6 para 5, e o ganho líquido subiu de 2 para 4.
:::

::: exercicio 5. Prove ou derrube
"Se todo pedido tiver autorização de uma pessoa diferente de quem pediu, então ninguém consegue usar um dado sem que outra pessoa tenha concordado com a finalidade." A frase é verdadeira?
:::
::: solucao
Falsa. Três contraexemplos. **Acesso antigo:** a pessoa mudou de área e manteve a permissão; não houve pedido. **Finalidade nova:** a pessoa tem acesso autorizado para uma coisa e usa para outra; o sistema não percebe. **Autorização sem leitura:** houve outra pessoa, e ela não concordou com nada, carimbou.

A regra garante uma coisa menor: nenhuma **autorização** tem quem pediu e quem autorizou no mesmo nome. Para chegar perto da frase original, faltam três peças: reabrir os acessos quando alguém muda de função, prazo que vence sozinho e leitura por amostra. Mesmo com as três, o uso para outra finalidade depende de combinado, treino e auditoria. Regra de sistema alcança o acesso, e não a intenção.
:::

## Um caso de qualificação: a dona que virou gargalo
::: exercicio 6. A cooperativa Serra Clara
A Serra Clara é uma cooperativa de crédito fictícia com 90 mil associados. Há seis meses, nomeou Iracema dona dos dados cadastrais e de renda. Ela é também gerente de controles internos. Fatos:

1. Em seis meses, 62 pedidos de uso novo. A mediana da resposta é de 9 dias úteis; o combinado são 3.
2. Dos 62, Iracema aprovou 60. Em 41, o campo "para quê" diz "atividades da área".
3. O gerente de produto, Tarcísio, propõe assumir o papel de dono "para dar agilidade". Os produtos dele estão atrasados, em parte à espera de acesso.
4. A auditoria externa pediu o registro das autorizações e elogiou "a existência do controle".
5. Uma associada reclamou: recebeu oferta de empréstimo logo depois de atualizar a renda por causa de um benefício.
6. A substituta de Iracema foi nomeada em um e-mail e nunca respondeu a um pedido.

A diretoria quer decidir em uma semana. Escreva até uma página: o que os números dizem e não dizem; o que você acha da proposta de Tarcísio; quem deve responder à associada, e o quê; o novo arranjo, com preço e condição de revisão.
:::
::: solucao Uma resposta defensável, comentada
**Os números.** Nove dias dizem que há fila. Sessenta aprovações em 62 podem querer dizer que os pedidos são bons, ou que ninguém lê. O campo "atividades da área" em 41 deles decide a dúvida a favor da segunda leitura: não dá para concordar com uma finalidade que não foi escrita. A cooperativa tem o pior dos dois mundos, a espera **e** o carimbo. O elogio da auditoria mostra que o controle existe, e não que funciona.

**Tarcísio.** O diagnóstico dele é justo, e o remédio é o errado. Ele autorizaria os usos que destravam os próprios produtos. O argumento contra não é o caráter de Tarcísio, e sim a posição. Aproveite o que há de certo na proposta: ele pode decidir sozinho dentro de **condições** aprovadas por Iracema, para dados que não identificam pessoas.

**Iracema.** O acúmulo com controles internos precisa ser visto. Se a área dela confere as autorizações que ela assina, ninguém confere. Ou outra área lê a amostra do trimestre, ou o papel de dona muda de mãos.

**A associada.** Quem responde é a cooperativa, pela encarregada, com a informação que Iracema levantar. Dizer que "houve autorização" não responde a ela. É preciso saber que uso leu a renda nova, com que finalidade, e se ela foi informada disso. Se o uso foi um dos 41, a cooperativa não saberá responder, e essa é a melhor prova do problema. O jurídico avalia a base e o dever de sigilo.

**Arranjo.** Os 41 pedidos vagos são reescritos em 30 dias; o que ninguém reescrever perde o acesso. Dados não pessoais saem da fila. A substituta passa a atender um terço dos pedidos toda semana, com horas reservadas. Formulário com cinco campos e sem "atividades da área". Dez autorizações sorteadas por trimestre, lidas pela auditoria interna. **Preço:** um mês pior antes de melhorar, e áreas que descobrirão que não sabem por que têm acesso. **Revisão:** em 90 dias, com três medidas: mediana de dias, proporção de respostas que reduziram o pedido, e finalidades que um associado entenderia.

**Outra resposta que se sustenta:** dividir o papel por domínio, com uma dona para cadastro e outra para renda, próximas das áreas. Resolve a fila e melhora a leitura, e custa duas pessoas preparadas e regras comuns entre elas. É preferível se os pedidos dos dois domínios forem mesmo diferentes, o que os 62 casos permitem verificar.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Números | "Está lento" | Liga a fila à falta de horas | Vê espera e carimbo ao mesmo tempo, com a prova dos 41 |
| Tarcísio | Aceita ou acusa | Recusa pelo conflito | Aproveita a parte boa com condições |
| Iracema | Não comenta o acúmulo | Nota o acúmulo | Separa conferir de autorizar |
| Associada | "Estava autorizado" | Responde com cuidado | Reconhece o que a cooperativa não sabe |
| Decisão | Lista de boas práticas | Arranjo com prazos | Preço, revisão com medida e alternativa |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Perguntar "para quê?" em campo aberto e estreito, no lugar de uma lista de opções, diminui o que é pedido?

**Método.** Em uma organização com formulário de acesso, alternar por sorteio, a cada pedido, duas versões: finalidade escolhida em uma lista ou escrita em uma frase, com a pergunta "qual é a menor versão que serve?". Registrar o plano antes.

**Dado.** Número de colunas pedidas e concedidas; presença de versão reduzida; dias até a resposta; e a nota de duas leitoras, sem saber a versão, sobre a clareza da finalidade. Medir a concordância entre as duas.

**Ameaças.** A mesma pessoa pode receber as duas versões e aprender. Sorteie por área, se houver áreas suficientes, ou analise só o primeiro pedido de cada pessoa. Quem sabe que participa escreve melhor. E pedido menor não é, por si, melhor: confira três meses depois se foi preciso pedir o resto.

**Ética.** Os registros falam de colegas. Remova nomes antes da análise, peça autorização da organização e combine que o resultado não será usado para avaliar ninguém.

# lembrar
## O que está firme e o que é escolha
| Afirmação | Tipo |
|---|---|
| A lista precisa de $s + 2$ pessoas se quem autoriza também pede | Provado aqui |
| Davi, sozinho, erra por aprovar; Rute, sozinha, por recusar | Provado dentro do modelo, com as suas suposições |
| A espera cresce depressa quando a folga acaba | Resultado clássico de filas; os números são inventados |
| Funções juntas permitiram as perdas do Barings | Conclusão de uma comissão oficial sobre um caso |
| O controle de acesso funciona mal na prática | 52 pessoas em quatro empresas; qualitativo |
| A encarregada precisa de substituto formal | Norma brasileira vigente, lida em 28/12/2026 |
| A dona do dado deve ter substituta | Boa prática, por analogia com a norma |
| Três dias úteis | Escolha da cooperativa |

## Debates que continuam
::: debate Precisa mesmo haver uma dona?
**A favor.** Sem um nome, o caso não escrito fica sem resposta, e quem precisa do dado procura um atalho. O modelo britânico e a pesquisa de Fadler e Legner partem daí.

**Contra.** O nome atrai pseudopropriedade e cria um gargalo. Regras automáticas, por tipo de dado e finalidade, responderiam na hora à maior parte dos pedidos.

**Onde cada lado tem razão.** Regra automática serve ao caso repetido, e alguém precisa escrevê-la, revê-la e responder pelo que ela permitiu. A pessoa serve ao caso novo. Conforme os casos se repetem, o trabalho de Rute deveria migrar de responder pedidos para escrever condições. Se depois de um ano ela responde às mesmas perguntas, o papel não amadureceu.
:::

::: debate E quando quem pede é um programa?
Um agente de inteligência artificial pede acesso à renda para montar uma proposta. Quem é "quem pede"? Se a resposta for o agente, a separação de funções perde o sentido: outro agente poderia autorizar em milissegundos, e nenhuma pessoa teria concordado com nada.

A posição desta aula: um programa não ocupa nenhum dos três papéis. Ele age em nome de alguém, com nome, e o pedido é dessa pessoa. A finalidade, o prazo e o limite são os dela. Se a pessoa não sabe dizer o que o agente fará com a renda, falta o "para quê", e a resposta é a mesma que Rute daria a Célio. Não encontramos, nesta busca, estudo de campo que compare arranjos para esse caso.
:::

## Perguntas em aberto
::: aberto Separar os papéis melhora o uso dos dados, ou só o registro?
**Por que está aberta.** A revisão citada na primeira passada pede mais evidência sobre efeitos da governança, e os estudos lidos aqui descrevem arranjos de poucas empresas.
**Como investigar.** Comparar áreas da mesma organização que adotaram o arranjo em datas diferentes. Medir usos com resultado conhecido, incidentes e cópias paralelas.
**Ameaça.** As áreas mais organizadas adotam primeiro.
**O que mudaria a conclusão desta aula.** Se as cópias paralelas crescerem depois da separação, o arranjo está empurrando o risco para onde ninguém vê.
:::

::: aberto Como saber se uma autorização foi lida?
**Por que está aberta.** O tempo de resposta não distingue leitura de carimbo, e a proporção de recusas também não: pedidos podem ser todos bons.
**Como investigar.** Inserir, com conhecimento da direção, alguns pedidos com defeito visível, como finalidade que contradiz as colunas. Medir quantos voltam com pergunta.
**Ameaça.** Teste surpresa quebra confiança se for usado para punir. Avise que existe e devolva o resultado à dona, e não à chefia.
**O que mudaria a conclusão.** Se quem tem muitas horas também deixa passar, o problema é o formulário, e não a carga.
:::

::: aberto Que lugar a titular pode ter na decisão?
**Por que está aberta.** Hummel e colegas leem a reivindicação de posse como pedido de participação e reconhecimento [@hummel2020]. Os papéis internos descritos nesta aula não oferecem nem uma coisa nem outra.
**Como investigar.** Em uma cooperativa, sortear associadas e associados para ler, por trimestre, finalidades autorizadas, sem dados de ninguém, e dizer quais os surpreendem. Comparar com a opinião das donas.
**Ameaça.** Quem aceita participar costuma se interessar mais pelo tema do que os outros.
**O que mudaria a conclusão.** Se as surpresas forem muitas, a pergunta 4 de Rute está sendo respondida por adivinhação.
:::

## Para a segunda-feira
Escolha o dado mais sensível do seu time e responda, por escrito, em quinze minutos:

1. Quem decide se um uso novo é permitido? Escreva um nome.
2. Quem responde quando essa pessoa falta? Ela já respondeu a algum pedido?
3. Quantas horas por semana são reservadas para isso?
4. No último acesso concedido, quem pediu e quem autorizou são pessoas diferentes?
5. A finalidade desse acesso cabe em uma frase que o titular entenderia?
6. Que acesso vence neste mês, e quem vai desligá-lo?

Se a primeira resposta demorar mais de um minuto, comece por ela.

**Quando não usar os três papéis.** Se o dado não fala de pessoas, não é sigiloso e não pode ferir ninguém, uma pessoa responde às três perguntas e o time segue. Se há uma emergência com gente em risco, use, registre e justifique depois. E, se a organização quer os nomes no quadro sem dar horas, substituta e direito de recusar, não aceite o papel em silêncio. Escreva o que falta. Um título sem esses três é um convite para levar a culpa.
