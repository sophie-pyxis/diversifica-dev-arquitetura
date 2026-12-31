# ideia
## Uma família é uma pergunta com lugar marcado
Na primeira passada, Yara leu quatro títulos em voz alta e dois ficaram sem resposta. Vale entender que tipo de coisa são esses títulos. "Técnica", "dados", "pessoas" e "fornecedor" parecem gavetas onde se guardam riscos já encontrados. Naquela tarde, elas fizeram outro trabalho: **mandaram olhar**. A gaveta cheia guarda. A gaveta vazia pergunta.

São duas funções diferentes, e uma lista de famílias boa para uma pode ser ruim para a outra.

| | Para guardar | Para procurar |
|---|---|---|
| Quando se usa | Depois de achar | Antes de achar |
| O que se cobra | Cada risco em um só lugar | Nenhum lugar importante esquecido |
| Risco que cabe em duas | Defeito da lista | Boa notícia: dois caminhos levam até ele |
| O que uma linha vazia diz | Não há nada a arquivar | Falta uma pergunta, ou falta alguém |

Este curso já trata do que vem depois do achado. Escrever causa, evento e consequência é assunto de [aula:risco]; dono e prazo, de [aula:registrorisco]. Aqui fica o momento anterior: **como um risco de arquitetura chega a ser visto**.

::: definicao Família de riscos, nesta aula
Um conjunto de perguntas sobre um mesmo tipo de lugar onde o desenho pode falhar, respondido por um mesmo tipo de pessoa. **Risco de arquitetura** é a possibilidade de que uma escolha de desenho, feita ou deixada de fazer, impeça um objetivo de quem usa ou mantém o sistema.
:::

A segunda metade da primeira frase é a que mais trabalha. "Dados" merece ser família separada porque quem responde é Cida, e não Bruno. Se a mesma pessoa soubesse tudo, uma família só daria conta.

A segunda frase tem um detalhe fácil de passar por alto: a escolha **deixada de fazer**. Ele vem de um estudo que a próxima seção conta.

## O que ninguém decidiu pesa mais que a decisão ruim
Em 2006, Len Bass e três colegas do Software Engineering Institute, da Universidade Carnegie Mellon, reuniram os relatórios finais de 18 avaliações de arquitetura feitas entre 2000 e 2005. Delas tiraram 99 temas de risco e perguntaram, de cada um: isto nasceu de algo que a equipe fez ou de algo que ela não fez?

O resultado foi 25 temas de ação, 57 de omissão e 17 que não cabiam em nenhum dos dois. Duas pessoas classificaram em separado e concordaram bastante, com kappa de 0,82 [@bass2006, p. 21-22]. A Boeing repetiu a classificação em avaliações próprias e achou 16 de omissão, 11 de ação e 1 de nenhum tipo [@bass2006, p. 22].

Um exemplo ajuda. "Escolhemos um banco de dados que não aguenta o volume" é ação: há uma decisão para discutir. "Ninguém perguntou qual será o volume" é omissão. A primeira aparece quando se revisa o desenho. A segunda não aparece, porque o desenho não tem um quadrado chamado "pergunta que não fizemos".

É por isso que a vistoria da livraria leu os títulos, e não os riscos. Revisar o que está escrito encontra decisões ruins. Só uma lista que vem **de fora** do desenho encontra decisões ausentes.

::: limite De onde vieram esses 18 casos
Doze sistemas eram do Departamento de Defesa dos Estados Unidos, dois de outro órgão público e quatro de empresas [@bass2006, p. 1]. Os autores avisam que não é uma amostra ao acaso: só passa por essa avaliação quem é grande, complexo ou está preocupado o bastante para pagar por ela [@bass2006, p. 13]. A proporção de dois para um é um bom motivo para procurar omissões. Não é uma constante da natureza.
:::

O método usado naquelas avaliações já trazia a semente dessa ideia. Rick Kazman, Mark Klein e Paul Clements, que o publicaram em 2000, definem risco de dois jeitos na mesma frase: uma decisão importante que **ainda não foi tomada**, ou uma decisão tomada cujas consequências ninguém entende por inteiro [@kazman2000, p. 3]. A definição desta aula vem daí. Ela pede ainda um terceiro registro, o **não risco**: uma decisão boa que se apoia em suposições. Se a suposição muda, o não risco precisa ser justificado de novo [@kazman2000, p. 21-22]. É o verde que se pode assinar, com o motivo escrito ao lado.

## A norma brasileira manda procurar e deixa as gavetas por sua conta
Quem trabalha em órgão federal ligado ao sistema de administração de tecnologia, o SISP, não escolhe se vai fazer essa busca. A Instrução Normativa SGD/ME 94, de 2022, que rege as contratações de tecnologia, exige um Mapa de Gerenciamento de Riscos feito no planejamento, atualizado na escolha do fornecedor e revisto durante o contrato [@in94, art. 38]. A mesma norma define a identificação de riscos e admite nela dados históricos, análises, parecer de especialistas e **as necessidades das partes interessadas** [@in94, art. 2, XII].

Repare no que o texto pede e no que ele deixa em aberto. Ele diz quando procurar, quem assina e quais fases cobrir. O artigo não lista que tipos de risco examinar. Um mapa pode cumprir a regra com vinte linhas sobre prazo de licitação e nenhuma sobre dados. A menção às partes interessadas é a brecha boa: ela autoriza a chamar Cida. Para o texto da norma e a sua situação, quem responde é a área jurídica do órgão.

## Cada época desenhou as suas famílias, e dados quase nunca estava lá
As quatro famílias desta aula são uma escolha didática. Outras pessoas escolheram diferente, e a comparação mostra o que cada divisão deixa ver.

| Quem | Famílias | O que fica na sombra |
|---|---|---|
| SEI, 1993 | Engenharia do produto; ambiente de desenvolvimento; restrições do programa | Dados: não há item com esse nome |
| SEI, 2006 | Arquitetura; processo; organização | Fornecedor e dados aparecem espalhados |
| SEI, 2014 | Ações de pessoas; falhas de sistemas; processos internos; eventos externos | O dado é o que se protege, e não um lugar onde o risco nasce |
| Esta aula | Técnica; dados; pessoas; fornecedor | Processo, dinheiro, lei, segurança física |

A primeira linha é a mais influente. Marvin Carr e colegas organizaram o risco de software em três classes, divididas em elementos e atributos, com um questionário de perguntas neutras para cada atributo [@carr1993, p. 8-11]. A lista completa tem requisitos, projeto, testes, contrato, equipe, moral, política. Procure a palavra "dados" nela, como tema, e você não encontra [@carr1993, p. A-2]. Em 1993, o programa era o produto. A pergunta "a loja e o site contam a mesma coisa?" não tinha casa.

A segunda foi construída ao contrário, de baixo para cima. O grupo de Bass escreveu os 99 temas em cartões e os agrupou por semelhança, sem gavetas prévias. Saíram 15 categorias em três grupos, e um mesmo tema podia ficar em duas: aconteceu com 21 deles, e um ficou em três [@bass2006, p. 3-5]. Os autores defendem essa sobreposição, porque ninguém precisa brigar para decidir onde guardar [@bass2006, p. 4]. É a coluna "para procurar" da nossa tabela.

A terceira vem da segurança e copia a divisão usada pelos bancos para o risco operacional [@cebula2014, p. 1-3]. Esse outro uso é assunto de [aula:riscooper].

Uma conclusão modesta sai daí: **a divisão envelhece**. Quando um tipo de falha vira comum, alguém percebe que ela não tem gaveta. Se a sua organização usa uma lista de riscos escrita há dez anos, procure nela a palavra "dados", a palavra "nuvem" e a palavra "modelo".

## O nome da gaveta dirige os olhos de quem procura
Escolher famílias é escolher para onde a atenção vai. Kalle Lyytinen, Lars Mathiassen e Janne Ropponen levaram essa ideia a sério em 1998. Eles trataram o risco de software como um desencontro entre quatro componentes de uma organização: tarefa, estrutura, tecnologia e atores. Com essa régua, examinaram quatro métodos clássicos e mostraram que eles diferem bastante no papel que dão a quem dirige e nas ações que tornam possíveis. A recomendação é conhecer o limite de cada um e combiná-los [@lyytinen1998].

Lemos esse artigo só pelo resumo, e ele já permite uma diferença importante. Na leitura do trio, o risco mora no **desencontro entre** componentes. Em uma lista de quatro famílias, o risco parece morar **dentro** de cada uma. A parte "Linha a linha" volta a isso, porque os piores casos costumam ficar no meio.

Susan Sherer e Steven Alter fizeram a pergunta incômoda seguinte, em 2004: os riscos que chamamos de "riscos de sistemas de informação" são mesmo sobre sistemas de informação? Depois de organizar centenas de fatores publicados, concluíram que mais da metade valia para qualquer sistema de trabalho, com ou sem computador [@sherer2004]. Vale lembrar disso quando alguém disser que pessoas e contratos "não são arquitetura". Boa parte do que derruba um sistema derrubaria também uma cozinha.

## O mesmo risco tem família e tem endereço
A família diz **quem responde**. Falta dizer **onde dói**. São duas perguntas, e a segunda é a que uma diretora faz primeiro.

Na prática da autora, cada risco ganha um endereço no caminho do trabalho: o trecho em que alguém sente o estrago pela primeira vez. Na livraria, o caminho é o de um livro vendido: contar, vender, entregar. E há um quarto trecho, que não aparece para quem compra: mudar o sistema depois.

As duas regras de estoque são da família dos dados. Nasceram em uma reunião que não houve, e mordem no balcão, com uma pessoa esperando o livro. Quem só vê a família chama Cida. Quem vê também o endereço avisa o balcão.

::: definicao Onde um risco morde, nesta aula
O primeiro ponto do caminho em que alguém de fora da equipe perceberia o problema. O lugar em que ele **nasce** costuma ser outro, e é lá que se conserta.
:::

O endereço não substitui a conta de chance e efeito, que tem os seus próprios defeitos em [aula:matrizrisco]. Aquela diz o tamanho. Este diz o lugar.

**Em uma frase:** família serve para achar quem sabe; endereço, para achar quem sofre.

## Quatro vizinhos que parecem a mesma coisa
- **Requisito de qualidade** diz o que o sistema precisa aguentar, com número. É o assunto de [aula:atributos]. A família técnica pergunta quais desses números ninguém escreveu.
- **Suposição** é o que o plano dá como certo sem conferir, em [aula:raid]. "O estoque da loja e o do site contam a mesma coisa" era uma suposição. Virou risco quando alguém percebeu que ninguém tinha olhado.
- **Risco de prazo e escopo** fala do programa de trabalho, e não do desenho. Mora em [aula:riscoprograma].
- **Dívida técnica** é um risco que alguém já aceitou carregar, em geral sem escrever; ela tem aula em [aula:divida].

# imagine
## A vistoria acerta no telhado e erra na conta de luz
**Onde acerta.** Quem faz vistoria leva a lista de casa. Ela foi escrita antes de ver aquele imóvel, por gente que viu muitos outros. É essa distância que permite notar a ausência: a lista tem "telhado" mesmo quando ninguém na visita olhou para cima.

**Onde engana.** Em uma casa, telhado e fiação são peças separadas, e cada uma tem o seu defeito. Em um sistema, as famílias se misturam. A água do telhado que pinga na fiação é o caso comum, e não a exceção.

**O que esconde.** A vistoria tem um vendedor, que sabe do vazamento e tem motivo para não contar. Na livraria ninguém escondeu nada. Em outros lugares, a pessoa que sabe pesa o que pode acontecer com ela se falar. A lista não resolve isso, e a parte sobre o que dá errado mostra o que ajuda.

# preveja
## O que não está desenhado some até para quem entende do assunto
A pergunta da primeira passada parece fácil depois de respondida. Antes, quase ninguém nota a falta. Existe um experimento famoso sobre isso, feito por Baruch Fischhoff, Paul Slovic e Sarah Lichtenstein em 1978 e contado pelos próprios autores dois anos depois.

Eles mostraram a três grupos um desenho com as causas de um carro não ligar: bateria, combustível, ignição, partida e outras, mais um ramo chamado "todos os outros problemas". Um grupo viu o desenho completo. Os outros viram versões podadas, sem três dos ramos. Cada pessoa dizia que parte das falhas cabia a cada ramo.

Quem viu o desenho podado deveria jogar em "outros" tudo o que faltava. Em uma das versões, esse ramo precisava subir de 7,8% para 46,8%. Ele chegou a 14,0%, menos do que o dobro. O resto foi distribuído entre as causas que continuavam no papel, que passaram a parecer mais importantes do que eram [@slovic1980, p. 8-9, 36].

```svg alt="Três barras: 7,8 por cento no desenho completo, 46,8 por cento que seria o certo no desenho podado e 14 por cento que as pessoas responderam" legenda="Quanto cabe em outros problemas. A barra do meio é a resposta de quem percebesse a falta. A da direita é a que as pessoas deram, menos do que o dobro da primeira. Dados contados por Slovic e colegas (1980); desenho da aula."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">parte das falhas em “outros problemas”</text><path d="M20 206H380" stroke="#94a3b8" stroke-width="2"/><rect x="36" y="181.04" width="68" height="24.96" rx="4" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="70" y="173.04" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">7,8%</text><text x="70" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">desenho</text><text x="70" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">completo</text><rect x="166" y="56.24000000000001" width="68" height="149.76" rx="4" fill="#34d399" stroke="none" stroke-width="2"/><text x="200" y="48.24000000000001" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">46,8%</text><text x="200" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">podado:</text><text x="200" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">o certo</text><rect x="296" y="161.2" width="68" height="44.800000000000004" rx="4" fill="#fb8b8b" stroke="none" stroke-width="2"/><text x="330" y="153.2" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">14%</text><text x="330" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">podado:</text><text x="330" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">o respondido</text><path d="M302 156V60H364V156" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/></svg>
```

Mecânicos profissionais não foram muito melhor que o público comum no teste [@slovic1980, p. 43]. Conhecer o assunto ajuda pouco a notar um buraco no desenho do assunto. É o que aconteceu com a equipe da livraria: gente competente, lendo uma lista parcial, achou que ela estava boa.

Os números exatos vêm de grupos pequenos, com 93, 29 e 26 pessoas, estudantes em uma tarefa de papel [@slovic1980, p. 36]. A direção do efeito é o que interessa aqui: **o rótulo "outros" não protege ninguém**. Uma lista com quatro famílias e uma linha "demais riscos" vai receber quase nada nessa última linha.

## Dividir uma família em duas aumenta o susto
O mesmo grupo testou o contrário. Um conjunto de problemas apresentado em dois ramos recebeu cerca de 30% mais falhas do que quando vinha em um só [@slovic1980, p. 15].

Leia isso pensando em quem monta a lista. Se a técnica tem cinco títulos ("desempenho", "segurança", "testes", "filas", "código") e pessoas tem um, a técnica vai parecer cinco vezes mais arriscada antes de qualquer conversa. Quem escolhe quantas gavetas cada assunto ganha já escolheu parte do resultado. Dar **um título para cada família**, como Yara fez, é uma tentativa de não decidir isso sem querer.

## O setor não diz onde estão os riscos
Outra previsão natural: sistemas parecidos têm riscos parecidos, então dá para copiar a lista do vizinho. O grupo de Bass foi conferir. Comparou avaliações do mesmo setor, como três de aviônica e quatro de comando e controle, e não achou semelhança acima do acaso. Também não achou relação entre declarar desempenho como objetivo e ter risco de desempenho [@bass2006, p. 17-20].

Com 18 casos, ausência de relação é evidência fraca, e os autores dizem que faltam dados. Mesmo assim, a prudência vai para o mesmo lado: a lista do vizinho serve como fonte de **perguntas**. As respostas dele não servem para você.

## Quem conduz a vistoria também tem uma sala dentro da cabeça
Chamar alguém de fora para conduzir parece resolver o viés da equipe. Resolve um e traz outro. Desempenho foi um dos quatro tipos de risco presentes em mais da metade das 18 avaliações, e os autores oferecem três explicações. A terceira é sobre eles mesmos: o grupo que avaliava costumava ter especialistas em desempenho, que tendiam a procurar problemas na própria área [@bass2006, p. 13].

A segurança dá o exemplo contrário. Todos os temas de segurança encontrados eram de omissão. Os autores arriscam que o assunto seja difícil e que as equipes tenham deixado algo de lado, e dizem que não têm prova disso [@bass2006, p. 23].

As duas observações pedem o mesmo cuidado. Antes de confiar em uma lista, pergunte de que é feita a experiência de quem a conduziu. Se foi alguém de redes, a falta de riscos de rede é uma boa notícia, e a falta de riscos de dados ainda não diz nada. Vale também para esta aula: quem a escreveu escolheu quatro famílias, e a sua escolha pode ser melhor para o seu caso.

A memória da casa também escolhe para onde se olha. Mark Richards e Neal Ford contam o caso de uma organização que perdeu, uma vez, o contato com as lojas da Itália. Anos depois, os arquitetos dela ainda recebiam cada desenho novo com a mesma pergunta: e se perdermos a Itália? A chance de repetição era muito pequena [@richardsford2020, p. 30]. Em outra página, o mesmo caso aparece com outra cara: ali, resistir àquela falha é exigência do cliente, e a equipe a trata como requisito [@richardsford2020, p. 60]. É a lembrança de uma colega de um dos autores, e não um estudo. As duas versões juntas ensinam mais do que cada uma: um susto pode virar requisito, desde que alguém decida isso de olhos abertos.

Toda equipe tem uma Itália. Imagine que a da livraria seja uma véspera de Natal em que o site caiu. Yara faria duas listas: os riscos que alguém mediu e os que a equipe só lembra. O que está só na segunda não é apagado. Ganha duas perguntas: quantas vezes aconteceu, e o que mudou desde então?

## "Se fosse grave, alguém teria dito"
É a previsão mais cara. O método de 1993 parte da suposição oposta: os riscos costumam ser conhecidos pela equipe técnica e mal comunicados a quem decide [@carr1993, p. 7]. Os autores descrevem o risco não dito como uma sensação de desconforto, uma dúvida que a pessoa guarda [@carr1993, p. 3].

O silêncio tem causas estudadas. James Detert e Amy Edmondson entrevistaram pessoas dentro de uma grande empresa e encontraram regras que ninguém escreveu e muita gente segue, sobre quando falar com quem manda é perigoso. Em estudos seguintes, com outras pessoas, essas crenças ajudaram a explicar o silêncio no trabalho além do que outros fatores já explicavam [@detert2011]. Conhecemos esse artigo pelo resumo. A consequência para a vistoria é direta: o convite para falar precisa vir com alguma proteção, e não só com um campo no formulário.

# rodar
## O silêncio só vale quando a pergunta podia ser respondida
Yara escreveu "perguntar" no lugar de um risco. O gesto parece modesto e tem uma razão que se pode demonstrar. Quando uma família fica sem nenhum risco, há duas explicações: não há risco, ou a pergunta não tinha como encontrá-lo. A conta abaixo separa as duas.

Chame de $p$ a chance, antes da reunião, de existir um risco sério em uma família. Chame de $s$ a chance de a reunião encontrá-lo, **se ele existir**. Esse $s$ depende de quem está na sala e do que foi perguntado.

::: teorema O que se aprende com "ninguém citou nada"
Se a reunião não aponta riscos que não existem, a chance de haver um risco depois de uma reunião silenciosa é

$$ \Pr[\text{risco} \mid \text{silêncio}] = \frac{p\,(1-s)}{1-p\,s} $$

Quando $s = 0$, o resultado é $p$: o silêncio não muda nada.
:::

::: demonstracao
O silêncio acontece de dois modos. Ou o risco existe e não foi achado, com chance $p(1-s)$; ou não existe, com chance $1-p$. A soma é $p - ps + 1 - p = 1 - ps$. A parte em que o risco existe, dividida pelo total, dá a fórmula. Com $s = 0$, o numerador é $p$ e o denominador é 1.
:::

Ponha números inventados. Antes da conversa, Yara daria 40% de chance de haver um problema sério nos dados.

| Quem respondeu | $s$ | Chance de haver risco depois do silêncio |
|---|---|---|
| Só a equipe de programas | 0 | 40% |
| A equipe, com a pergunta certa em voz alta | 0,2 | 35% |
| Uma pessoa que usa o estoque às vezes | 0,5 | 25% |
| Cida, com uma amostra na mão | 0,9 | 6% |

A primeira linha é o verde do painel da direção. A última é um verde que se pode assinar. Os dois teriam a mesma cor.

```svg alt="Quatro barras que diminuem: 40, 35, 25 e 6 por cento, conforme aumenta a chance de a pergunta achar o risco" legenda="Chance de ainda haver um risco sério depois de ninguém citar nada. A primeira barra é igual à opinião de antes da reunião: o silêncio de quem não podia ver não informa. Números inventados, conta da aula."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M20 206H380" stroke="#94a3b8" stroke-width="2"/><path d="M20 46H380" stroke="#c084fc" stroke-width="2" stroke-dasharray="7 5"/><text x="376" y="36" font-size="15" fill="#c084fc" text-anchor="end" font-weight="700">antes: 40%</text><rect x="32" y="46" width="56" height="160" rx="4" fill="#fb8b8b" stroke="none" stroke-width="2"/><text x="60" y="68" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">40%</text><text x="60" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">só a</text><text x="60" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">equipe</text><rect x="125" y="66" width="56" height="140" rx="4" fill="#facc15" stroke="none" stroke-width="2"/><text x="153" y="88" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">35%</text><text x="153" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">equipe e</text><text x="153" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">pergunta</text><rect x="218" y="106" width="56" height="100" rx="4" fill="#facc15" stroke="none" stroke-width="2"/><text x="246" y="128" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">25%</text><text x="246" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">usa às</text><text x="246" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">vezes</text><rect x="312" y="182" width="56" height="24" rx="4" fill="#34d399" stroke="none" stroke-width="2"/><text x="340" y="174" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">6%</text><text x="340" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">Cida e</text><text x="340" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">amostra</text></svg>
```

O modelo tem uma simplificação honesta de declarar: supõe que a reunião nunca inventa risco. Na prática ela inventa, e um risco falso custa horas. Para decidir se o silêncio tranquiliza, o que manda continua sendo $s$.

## Repetir a mesma reunião não encontra o que a sala não vê
Uma reação comum ao painel cinza é marcar outra reunião com a mesma equipe. Há um limite para o que isso consegue.

::: teorema Mais rodadas com a mesma sala
Suponha que cada pessoa da sala só possa citar riscos que o trabalho dela deixa ver. Um risco que ninguém da sala vê tem chance zero de ser citado, seja qual for o número de reuniões.
:::

::: demonstracao
Seja $q_i$ a chance de a pessoa $i$ citar o risco em uma rodada. A chance de ele escapar de uma rodada é o produto dos $(1-q_i)$, supondo que cada uma fale por si. Se ninguém o vê, todo $q_i$ é zero e o produto vale 1. Em $n$ rodadas, a chance de escapar é $1^n = 1$.
:::

A hipótese é forte: supõe que perguntar não muda o que a pessoa enxerga. Às vezes muda. Bruno ouviu a pergunta sobre o estoque e percebeu que nunca tinha conferido. Uma boa pergunta transforma $q = 0$ em um $q$ pequeno, porque revela a dúvida. Ela não transforma a dúvida em resposta. Para isso foi preciso telefonar para a loja do centro.

O estudo de Soares Netto, na Universidade de Brasília, mostra esse efeito da pergunta. Ele voltou a uma contratação de tecnologia já feita em um órgão federal, cuja lista tinha seis riscos, um deles repetido. Entregou à mesma equipe, de duas pessoas, um roteiro com dezenas de itens. Elas marcaram mais 17, entre eles sobrecarga de trabalho, treinamento insuficiente e perda do domínio do conhecimento do negócio [@soares2013, p. 117-121]. As mesmas duas pessoas passaram a ver mais.

Leia com cuidado antes de comemorar. Marcar um item em uma lista custa um segundo, e o estudo não verificou quais dos 17 eram riscos de verdade. É um caso só, avaliado por quem criou o roteiro. Ele sustenta "a pergunta puxa memória". Não sustenta "a lista melhora a contratação".

## Quem convidar quando só cabem dois
A hora de cinco agendas é cara. Suponha que Yara possa chamar só duas pessoas de fora. Ela lista as perguntas que a sala não responde e marca quem responde cada uma. O caso é inventado.

| Pergunta | Cida, estoque | Nilo, contratos | Rute, coordena as lojas |
|---|---|---|---|
| A loja e o site contam igual? | sim | | sim |
| Quem corrige um número errado? | sim | | |
| Quem mais conserta a cobrança? | | sim | sim |
| Quem está com trabalho demais? | sim | | sim |
| E se o frete parar? | | sim | sim |
| Quando o contrato acaba? | | sim | |

O instinto é chamar primeiro quem responde mais: Rute, com quatro. Depois dela, Cida acrescenta uma pergunta nova, e Nilo também. O total é cinco de seis. A dupla Cida e Nilo responde às seis, e nenhuma das duas pessoas parecia a melhor escolha sozinha.

O método de chamar sempre quem acrescenta mais se chama **guloso**. Ele erra, e o erro tem tamanho limitado.

::: teorema Garantia do método guloso
Com $k$ convites, seja $M$ o maior número de perguntas que uma escolha perfeita cobre. O método guloso cobre pelo menos $\left(1 - (1 - 1/k)^k\right) M$. Para $k = 2$, isso dá 75%; para $k = 3$, 70%; e nunca menos que 63%.
:::

::: demonstracao
Seja $c_j$ o número de perguntas cobertas depois de $j$ convites. Faltam $M - c_j$ para alcançar a escolha perfeita. As $k$ pessoas dela cobrem, juntas, pelo menos $M - c_j$ perguntas que ainda não foram cobertas. Logo uma delas cobre pelo menos $(M - c_j)/k$ perguntas novas, e o guloso escolhe alguém que acrescenta isso ou mais. Então $M - c_{j+1} \le (1 - 1/k)(M - c_j)$. Aplicando $k$ vezes a partir de $c_0 = 0$, sobra $M - c_k \le (1-1/k)^k M$. Como $(1-1/k)^k$ cresce até $1/e \approx 0{,}37$, a cobertura fica sempre acima de 63%.
:::

O problema geral, para funções em que cada acréscimo rende menos que o anterior, foi estudado por Nemhauser, Wolsey e Fisher [@nemhauser1978]. A demonstração acima é da aula, para o caso de contar perguntas.

Yara não precisa de fórmula na segunda-feira. Precisa da tabela. Ela troca "quem é importante?" por "que pergunta ficaria sem resposta sem esta pessoa?". Repare no que acontece com Rute: pelo cargo, seria a primeira convidada, e tudo o que ela responde Cida ou Nilo também respondem. E repare que a tabela tem um furo que nenhuma conta percebe. Ela só tem as seis perguntas em que Yara pensou.

## Quem conduz, e quem recebe a lista
Duas perguntas ficam fora de quase todo roteiro de reunião, e o relatório de 1993 responde às duas.

**Quem conduz precisa ser especialista?** Nos testes, não. Pessoas treinadas conduziram bem sem conhecer a fundo o projeto, desde que tivessem prática em facilitar conversas e tivessem visto alguém experiente fazer [@carr1993, p. 20]. O que faz falta é postura: perguntar sem avaliar. Uma sobrancelha levantada na terceira resposta encerra a quarta. A mesma fonte recomenda grupos de até cinco pessoas e, para ouvir mais gente, mais conversas em vez de grupos maiores [@carr1993, p. 19].

**Quem recebe a lista?** Nos testes, uma única cópia ficava com quem gerenciava o projeto, sem dizer quem tinha falado o quê. A justificativa é desconfortável e honesta: em muitas organizações, um projeto com lista de riscos é visto como projeto em apuros [@carr1993, p. 16].

::: debate A lista deve circular?
**A favor de restringir.** Quem fala com proteção fala mais. Uma lista crua, lida por quem não estava lá, vira acusação ou manchete interna.

**A favor de abrir.** Quem não recebe a lista não pode ajudar. E a restrição dá a uma só pessoa o poder de esquecer a linha que a incomoda.

**Uma saída, proposta da aula.** As linhas circulam para quem participou, sem nomes, e quem gerencia tem uma semana para responder a cada uma: vou tratar, aceito, discordo e por quê. O nome de quem falou fica com quem conduziu, e só sai com autorização. O silêncio de quem gerencia também passa a aparecer.
:::

## Uma hora de reunião se paga com pouca chance de achar
Cinco agendas por uma hora parecem caras. Dá para comparar esse preço com o que ele compra. Chame de $E$ o custo de tratar o risco agora, de $L$ o custo de tratá-lo depois do desenho fechado e de $h$ o custo da vistoria. O ganho esperado é

$$ V = p\,s\,(L - E) - h $$

A leitura é direta. A vistoria só rende quando o risco existe, quando ela o encontra e quando tratar cedo custa menos.

Com números inventados, em dias de trabalho somados de todas as pessoas: tratar a regra do estoque agora custa 6; depois, com dois sistemas escritos e dados para corrigir, 40; a vistoria inteira custa 1. Com $p = 0{,}4$ e $s = 0{,}9$, o ganho é $0{,}36 \times 34 - 1 \approx 11$ dias. Sem Cida na conversa, $s$ é zero, e o ganho é $-1$: a reunião vira custo puro.

A pergunta útil é outra: a partir de que chance a hora se paga? Igualando $V$ a zero, $p = h / (s(L-E)) = 1/(0{,}9 \times 34) \approx 3\%$. Uma chance de três em cem já paga a vistoria, **se** a pessoa certa estiver nela. Quando $L$ e $E$ são parecidos, porque o sistema se refaz em uma semana, a conta vira e dez minutos dão conta. É a condição que a decisão da primeira passada deixou escrita.

O elo fraco é $L$. Ninguém sabe quanto custará depois, e quem defende a vistoria tende a exagerar. Faça a conta com metade do seu $L$. Se a decisão não mudar, pare de discutir o número.

## Cinco dos oito riscos mordem antes de o livro sair
Yara junta tudo o que a vistoria e os cruzamentos trouxeram. São oito riscos. Em lista, parecem oito problemas do mesmo tamanho. Ela os espalha pelo caminho de uma venda.

```svg alt="Um caminho de quatro paradas, de cima para baixo. Contar tem dois riscos, vender tem três, entregar tem dois e mudar tem um" legenda="Desça pelo caminho da venda. Cada número é um risco, no trecho em que alguém o sente primeiro. A linha rosa marca a saída do livro: cinco dos oito ficam acima dela. Caso fictício."
<svg viewBox="0 0 400 440" font-family="system-ui"><rect x="0" y="0" width="400" height="440" rx="0" fill="#0f1419" stroke="none" stroke-width="2"/><path d="M34 86.0V400.5" fill="none" stroke="#475569" stroke-width="4"/><text x="16" y="28" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">o caminho de um livro vendido</text><rect x="66" y="44" width="322" height="84" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="80" y="68" font-size="17" fill="#34d399" text-anchor="start" font-weight="700">Contar</text><circle cx="92" cy="85" r="11" fill="#34d399"/><text x="92" y="90" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">1</text><text x="110" y="90" font-size="15" fill="#e6edf3" text-anchor="start">duas regras de estoque</text><circle cx="92" cy="110" r="11" fill="#34d399"/><text x="92" y="115" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">2</text><text x="110" y="115" font-size="15" fill="#e6edf3" text-anchor="start">reserva corrigida à mão</text><rect x="66" y="138" width="322" height="109" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="80" y="162" font-size="17" fill="#6aaeff" text-anchor="start" font-weight="700">Vender</text><circle cx="92" cy="179" r="11" fill="#6aaeff"/><text x="92" y="184" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><text x="110" y="184" font-size="15" fill="#e6edf3" text-anchor="start">fila sem limite</text><circle cx="92" cy="204" r="11" fill="#6aaeff"/><text x="92" y="209" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">4</text><text x="110" y="209" font-size="15" fill="#e6edf3" text-anchor="start">cobrança sem teste</text><circle cx="92" cy="229" r="11" fill="#6aaeff"/><text x="92" y="234" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">5</text><text x="110" y="234" font-size="15" fill="#e6edf3" text-anchor="start">cobrança com uma pessoa só</text><rect x="66" y="277" width="322" height="84" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="80" y="301" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">Entregar</text><circle cx="92" cy="318" r="11" fill="#facc15"/><text x="92" y="323" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">6</text><text x="110" y="323" font-size="15" fill="#e6edf3" text-anchor="start">uma empresa de frete</text><circle cx="92" cy="343" r="11" fill="#facc15"/><text x="92" y="348" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">7</text><text x="110" y="348" font-size="15" fill="#e6edf3" text-anchor="start">endereços nessa empresa</text><rect x="66" y="371" width="322" height="59" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="80" y="395" font-size="17" fill="#c084fc" text-anchor="start" font-weight="700">Mudar</text><circle cx="92" cy="412" r="11" fill="#c084fc"/><text x="92" y="417" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">8</text><text x="110" y="417" font-size="15" fill="#e6edf3" text-anchor="start">estoque e venda só juntos</text><circle cx="34" cy="86.0" r="20" fill="#0f1419" stroke="#34d399" stroke-width="2"/><g transform="translate(22 74.0) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6a8 3 0 1 0 16 0a8 3 0 1 0 -16 0" /><path d="M4 6v6a8 3 0 0 0 16 0v-6" /><path d="M4 12v6a8 3 0 0 0 16 0v-6" /></g><circle cx="34" cy="192.5" r="20" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><g transform="translate(22 180.5) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -8" /><path d="M3 10l18 0" /><path d="M7 15l.01 0" /><path d="M11 15l2 0" /></g><circle cx="34" cy="319.0" r="20" fill="#0f1419" stroke="#facc15" stroke-width="2"/><g transform="translate(22 307.0) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><circle cx="34" cy="400.5" r="20" fill="#0f1419" stroke="#c084fc" stroke-width="2"/><g transform="translate(22 388.5) scale(1.0)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><path d="M66 262H388" fill="none" stroke="#f472b6" stroke-width="2" stroke-dasharray="7 5"/><rect x="104" y="251" width="246" height="22" rx="4" fill="#0f1419" stroke="none" stroke-width="2"/><text x="227" y="267" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">aqui o livro sai: 5 já morderam</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M56 86.0V400.5"/></circle></svg>
```

| Trecho | Riscos | Quem percebe primeiro |
|---|---|---|
| Contar | 1. Duas regras de estoque. 2. Cida corrige as reservas à mão | Quem atende no balcão |
| Vender | 3. Fila de pedidos sem limite. 4. Cobrança sem teste. 5. Cobrança com uma pessoa só | Quem está pagando |
| Entregar | 6. Uma única empresa de frete. 7. Endereços de clientes nessa empresa | Quem espera em casa |
| Mudar | 8. Estoque e venda só entram no ar juntos | A equipe de Bruno |

Dois mais três são cinco. O título da figura já conta a notícia, e é de propósito: na prática da autora, o título de uma seção ou de um desenho é o achado, com o número dentro. "Riscos do projeto" é um assunto. "Cinco dos oito mordem antes de o livro sair" é algo que se discute.

**Por que funciona.** Um trecho cheio mostra onde uma proteção só pode cobrir vários riscos. Um trecho vazio devolve a pergunta desta aula: não há nada ali, ou ninguém olhou? A coluna da direita dá nome a quem devia ter sido convidado.

**O que custa.** Uma hora para chegar a um acordo sobre os trechos, e o número do título envelhece junto com a tabela. Se um risco sai, os dois mudam no mesmo dia.

**Quando não usar.** Com três ou quatro riscos, a lista resolve. E quando o estrago não tem lugar, como uma multa que chega um ano depois, o caminho da venda esconde o problema em vez de mostrá-lo. Dê a ele um trecho próprio: "depois".

É prática da autora. Não encontramos, nesta busca, um estudo que compare a lista com o mapa por trechos.

## Sete perguntas da diretora diante de um desenho
No dia 10 de março, o desenho sobe. Gerusa dirige a rede de livrarias. Ela não programa, e o nome dela vai embaixo da aprovação. O que uma pessoa nessa cadeira pode perguntar que ajude, e não atrapalhe?

A prática da autora reúne sete perguntas. Nenhuma é sobre tecnologia. Cada uma aponta para um lugar da folha.

```svg alt="Um desenho com loja, site, estoque, cobrança e frete. Sete marcas numeradas mostram onde cai cada pergunta; a cobrança e a loja pequena estão tracejadas" legenda="Siga os números na ordem da tabela. Borda tracejada: ainda é promessa, ou ninguém foi ouvido. A marca 3 está em uma seta, e não em uma caixa. Caso fictício."
<svg viewBox="0 0 400 400" font-family="system-ui"><rect x="0" y="0" width="400" height="400" rx="0" fill="#0f1419" stroke="none" stroke-width="2"/><rect x="14" y="24" width="92" height="58" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(48.0 30) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M9 8l1 0" /><path d="M9 12l1 0" /><path d="M9 16l1 0" /><path d="M14 8l1 0" /><path d="M14 12l1 0" /><path d="M14 16l1 0" /><path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16" /></g><text x="60.0" y="73" font-size="15" fill="#e6edf3" text-anchor="middle">loja</text><rect x="14" y="122" width="92" height="58" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(48.0 128) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-6a1 1 0 0 1 1 -1" /><path d="M5 16h4a1 1 0 0 1 1 1v2a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-2a1 1 0 0 1 1 -1" /><path d="M15 12h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-6a1 1 0 0 1 1 -1" /><path d="M15 4h4a1 1 0 0 1 1 1v2a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-2a1 1 0 0 1 1 -1" /></g><text x="60.0" y="171" font-size="15" fill="#e6edf3" text-anchor="middle">site</text><rect x="154" y="73" width="92" height="58" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(188.0 79) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6a8 3 0 1 0 16 0a8 3 0 1 0 -16 0" /><path d="M4 6v6a8 3 0 0 0 16 0v-6" /><path d="M4 12v6a8 3 0 0 0 16 0v-6" /></g><text x="200.0" y="122" font-size="15" fill="#e6edf3" text-anchor="middle">estoque</text><rect x="294" y="73" width="92" height="58" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><g transform="translate(328.0 79) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><text x="340.0" y="122" font-size="15" fill="#e6edf3" text-anchor="middle">frete</text><rect x="154" y="171" width="92" height="58" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(188.0 177) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -8" /><path d="M3 10l18 0" /><path d="M7 15l.01 0" /><path d="M11 15l2 0" /></g><text x="200.0" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">cobrança</text><rect x="14" y="220" width="92" height="58" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 5"/><g transform="translate(48.0 226) scale(1.0)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M9 8l1 0" /><path d="M9 12l1 0" /><path d="M9 16l1 0" /><path d="M14 8l1 0" /><path d="M14 12l1 0" /><path d="M14 16l1 0" /><path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16" /></g><text x="60.0" y="269" font-size="15" fill="#e6edf3" text-anchor="middle">pequena?</text><path d="M108 53H130V92H142" fill="none" stroke="#94a3b8" stroke-width="3"/><path d="M153 92l-11 -6v12z" fill="#94a3b8"/><path d="M108 151H130V112H142" fill="none" stroke="#94a3b8" stroke-width="3"/><path d="M153 112l-11 -6v12z" fill="#94a3b8"/><path d="M248 102H282" fill="none" stroke="#94a3b8" stroke-width="3"/><path d="M293 102l-11 -6v12z" fill="#94a3b8"/><path d="M200 133V159" fill="none" stroke="#94a3b8" stroke-width="3"/><path d="M200 170l-6 -11h12z" fill="#94a3b8"/><rect x="294" y="171" width="92" height="58" rx="8" fill="#2a2438" stroke="#c084fc" stroke-width="2"/><g transform="translate(328 177) scale(1.0)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="340" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">assinar</text><circle cx="106" cy="24" r="11" fill="#f472b6"/><text x="106" y="29" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">1</text><circle cx="246" cy="171" r="11" fill="#f472b6"/><text x="246" y="176" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">2</text><circle cx="268" cy="88" r="11" fill="#f472b6"/><text x="268" y="93" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><circle cx="154" cy="73" r="11" fill="#f472b6"/><text x="154" y="78" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">4</text><circle cx="246" cy="73" r="11" fill="#f472b6"/><text x="246" y="78" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">5</text><circle cx="106" cy="220" r="11" fill="#f472b6"/><text x="106" y="225" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">6</text><circle cx="386" cy="171" r="11" fill="#f472b6"/><text x="386" y="176" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">7</text><g class="move"><circle cx="106" cy="24" r="16" fill="none" stroke="#facc15" stroke-width="3"><animate attributeName="cx" calcMode="discrete" values="106;246;268;154;246;106;386" dur="14s" repeatCount="indefinite"/><animate attributeName="cy" calcMode="discrete" values="24;171;88;73;73;220;171" dur="14s" repeatCount="indefinite"/></circle></g><circle cx="26" cy="306" r="11" fill="#f472b6"/><text x="26" y="311" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">1</text><text x="43" y="311" font-size="15" fill="#e6edf3" text-anchor="start">o que fica igual</text><circle cx="26" cy="332" r="11" fill="#f472b6"/><text x="26" y="337" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">2</text><text x="43" y="337" font-size="15" fill="#e6edf3" text-anchor="start">existe ou promessa</text><circle cx="26" cy="358" r="11" fill="#f472b6"/><text x="26" y="363" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><text x="43" y="363" font-size="15" fill="#e6edf3" text-anchor="start">o que viaja</text><circle cx="26" cy="384" r="11" fill="#f472b6"/><text x="26" y="389" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">4</text><text x="43" y="389" font-size="15" fill="#e6edf3" text-anchor="start">onde morde</text><circle cx="214" cy="306" r="11" fill="#f472b6"/><text x="214" y="311" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">5</text><text x="231" y="311" font-size="15" fill="#e6edf3" text-anchor="start">o que não volta</text><circle cx="214" cy="332" r="11" fill="#f472b6"/><text x="214" y="337" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">6</text><text x="231" y="337" font-size="15" fill="#e6edf3" text-anchor="start">quem faltou ouvir</text><circle cx="214" cy="358" r="11" fill="#f472b6"/><text x="214" y="363" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">7</text><text x="231" y="363" font-size="15" fill="#e6edf3" text-anchor="start">o que quer de mim</text></svg>
```

| Pergunta | Uma resposta que preocupa | Uma resposta que serve |
|---|---|---|
| 1. O que continua igual para quem compra e para quem atende? | "Vai melhorar tudo" | "O balcão continua reservando por telefone. Muda a hora em que a reserva vence" |
| 2. O que nesta folha já existe, e o que é promessa? | "Está quase pronto" | "Estas três caixas funcionam hoje. Esta existe em teste. Esta não existe" |
| 3. O que viaja nesta seta, e quem autorizou? | "É a integração com o frete" | "Nome, endereço e telefone de quem comprou. O contrato permite usar só para entregar" |
| 4. Onde morde primeiro, e quem vai sentir? | "Os riscos estão mapeados" | "No balcão da loja do centro, no primeiro sábado" |
| 5. O que não terá volta, e em que dia essa porta se fecha? | "Dá para mudar depois" | "A regra de estoque entra em dois sistemas quando o desenho fechar, no dia 14" |
| 6. O que vocês não olharam? | "Cobrimos tudo" | "Não ouvimos nenhuma loja pequena. A do centro pode ser exceção" |
| 7. O que você precisa de mim hoje? | "Só queríamos apresentar" | "Três assinaturas e uma conversa com o frete" |

A segunda pergunta merece ser feita com o dedo na folha. Um desenho mostra o que existe e o que se imagina com o mesmo traço, e a sala sai achando que comprou algo pronto. A terceira costuma achar erro de verdade: a mesma seta serve para "o dado passa por aqui" e para "esta empresa tem licença de abrir esta gaveta". São coisas diferentes, e pedem traços diferentes.

A sétima protege a agenda de todo mundo. Na prática da autora, a página diz de quem precisa de algo **e a quem nada se pede**. Se Gerusa não tem nada a decidir, ela precisa saber na primeira linha, e não no fim da reunião.

::: exemplo Três perguntas que ela deixa de fora
**"Por que não usamos aquela ferramenta que vi na feira?"** A sala vai gastar uma semana respondendo, porque a pergunta veio dela.

**"Quem esqueceu disso?"** Ela ganha um nome e perde os próximos dez avisos.

**"Em quanto isso reduz o risco, em porcentagem?"** Alguém vai inventar um número, e ele aparecerá em outra apresentação sem a palavra "chute".
:::

Revisar desenho antes de construir também serve a quem decide de cima. Joseph Maranzano e cinco colegas escreveram sobre a experiência deles com revisões de arquitetura, e dão dois usos: achar problemas do projeto antes que fiquem caros, e levar informação a tempo à alta direção, para que ela decida melhor [@maranzano2005]. Lemos o resumo. É relato de quem conduzia as revisões, e não comparação com quem não as fazia.

## A reunião de 10 de março, do pedido ao papel
**O pedido.** Aurino é o gerente da equipe da loja e do site. Ele escreve a Gerusa: "o desenho está pronto. Preciso do seu sim até o dia 14". Yara acrescenta uma linha: "e de três decisões que não são nossas".

**Na sala.** Quarenta minutos, com Yara, Aurino, Bruno, Nilo e Cida. Gerusa olha o mapa antes do desenho.

- Gerusa: "Oito é muito?"
- Yara: "Depende de onde. Cinco mordem antes de o livro sair."
- Gerusa aponta a seta do frete: "o que vai aqui dentro?"
- Bruno: "O pedido." Ele para. "O pedido inteiro. Com o histórico de compras."
- Nilo: "O contrato fala em entrega. Não fala em histórico."
- Aurino: "Se mexermos nisso, perdemos o dia 14."
- Gerusa: "E o que perco se não mexermos?"

Ninguém tinha a resposta pronta, e é aí que a reunião valeu. O histórico viajava porque era mais rápido mandar tudo. Ninguém decidiu mandar. Era uma omissão, do tipo que os 18 relatórios do começo desta aula mostraram ser o mais comum.

**A decisão.** Gerusa não aprova nem recusa o pacote. Dá uma posição a cada risco, que é outra prática da autora: um "aprovado" sobre oito coisas esconde quais foram discutidas.

```svg alt="Oito riscos se dividem em três grupos: três para tratar antes de fechar, três aceitos com dono e data, dois que o time resolve" legenda="Leia da esquerda para a direita. A largura de cada faixa é a quantidade de riscos. Só a faixa amarela, com o ponto, espera a assinatura da diretora. Caso fictício."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect x="0" y="0" width="400" height="296" rx="0" fill="#0f1419" stroke="none" stroke-width="2"/><rect x="14" y="56" width="74" height="184" rx="8" fill="#17202c" stroke="#b9c5d2" stroke-width="2"/><text x="51" y="146" font-size="30" fill="#e6edf3" text-anchor="middle" font-weight="700">8</text><text x="51" y="170" font-size="15" fill="#e6edf3" text-anchor="middle">riscos</text><path d="M88 56C150 56 140 24 206 24V107C140 107 150 125 88 125Z" fill="#fb8b8b" opacity="0.3"/><rect x="206" y="24" width="182" height="83" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="226" y="74.5" font-size="26" fill="#fb8b8b" text-anchor="middle" font-weight="700">3</text><g transform="translate(244 53.5) scale(1.0)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="274" y="62.5" font-size="15" fill="#e6edf3" text-anchor="start">tratar antes</text><text x="274" y="82.5" font-size="15" fill="#e6edf3" text-anchor="start">de fechar</text><path d="M88 125C150 125 140 119 206 119V202C140 202 150 194 88 194Z" fill="#facc15" opacity="0.3"/><rect x="206" y="119" width="182" height="83" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="226" y="169.5" font-size="26" fill="#facc15" text-anchor="middle" font-weight="700">3</text><g transform="translate(244 148.5) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="274" y="157.5" font-size="15" fill="#e6edf3" text-anchor="start">aceito, com</text><text x="274" y="177.5" font-size="15" fill="#e6edf3" text-anchor="start">dono e data</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M88 159.5C150 159.5 140 160.5 206 160.5"/></circle><path d="M88 194C150 194 140 214 206 214V274C140 274 150 240 88 240Z" fill="#34d399" opacity="0.3"/><rect x="206" y="214" width="182" height="60" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="226" y="253.0" font-size="26" fill="#34d399" text-anchor="middle" font-weight="700">2</text><g transform="translate(244 232.0) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="274" y="241.0" font-size="15" fill="#e6edf3" text-anchor="start">o time resolve</text><text x="274" y="261.0" font-size="15" fill="#e6edf3" text-anchor="start">e me conta</text></svg>
```

| Posição | Riscos | O que fica escrito |
|---|---|---|
| Tratar antes de fechar | 1, 2 e 7 | Uma regra de estoque. A correção à mão acaba com ela. O frete recebe só nome, endereço e telefone |
| Aceito, com dono e data | 4, 5 e 6 | Segunda pessoa e testes na cobrança até 30 de junho, com Aurino. Frete único até 30 de setembro: Nilo renova por seis meses e procura uma segunda empresa |
| O time resolve, e me conta | 3 e 8 | Bruno limita a fila. A separação de estoque e venda entra no plano do segundo semestre |

São três, três e dois. A primeira linha pesa menos do que parece: o risco 2 some junto com o 1, e o 7 se resolve tirando, e não construindo. A linha do meio é a única que precisa da assinatura dela: aceitar um risco em nome da rede não cabe a Yara. Quem pode aceitar o quê está em [aula:alcada].

**Quem ganha.** Quem compra, que deixa de ter o histórico em uma empresa de entrega. Cida, que para de ajustar reservas todo dia de manhã. Nair, com uma data para não ser a única.

**Quem perde.** Aurino, que tinha prometido o dia 14: o desenho fecha no dia 17. Nilo, que esperava renovar o contrato do frete com uma assinatura e ganhou uma negociação. E o balcão, que segurava livro reservado sem prazo e agora tem dois dias.

**O que ninguém previu.** Em abril, a loja do centro recebeu onze reclamações em duas semanas. A reserva de dois dias não alcançava quem só podia buscar no sábado. Rute, que coordena as lojas, trouxe o caso, e a regra passou a contar três dias úteis. A pergunta 6 tinha avisado: ninguém tinha ouvido as lojas sobre o fim de semana.

**O papel que ficou.** Seis linhas, no mesmo dia: o que foi decidido, por quem, com que motivo, o que se perdeu, quem fica com cada data e o que faria reabrir. A última linha dizia "reabrimos se as reclamações de reserva passarem de cinco por semana". Foi essa linha, e não a memória de alguém, que trouxe a regra de volta à mesa em abril.

## Os dois riscos novos correm em relógios diferentes
Yara saiu da vistoria com duas novidades e tempo para uma. A pergunta da primeira passada era qual delas fica mais cara depois que o desenho fechar. Vale pôr os relógios lado a lado.

| Risco | O que custa agora | O que muda quando o desenho fecha | Quando ele cobra de verdade |
|---|---|---|---|
| Duas regras de estoque | Três dias de conversa | A regra entra em dois sistemas e nos dados; mudar vira obra | No primeiro dia de venda junta |
| Cobrança com uma pessoa | Duas tardes por semana | Quase nada: ensinar custa o mesmo | Em julho |

```svg alt="Duas linhas do tempo cortadas pelo dia em que o desenho fecha. A regra do estoque custa 3 dias antes e vira obra depois. Ensinar a cobrança custa o mesmo antes e depois, até julho" legenda="Verde é barato, vermelho é caro. Só o preço da regra do estoque muda quando o desenho fecha; o da cobrança muda em julho. Caso fictício."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><path d="M170 34V218" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><text x="170" y="24" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">o desenho fecha</text><text x="16" y="62" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">regra do estoque</text><rect x="16" y="74" width="148" height="38" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="90" y="98" font-size="15" fill="#e6edf3" text-anchor="middle">3 dias agora</text><rect x="176" y="74" width="208" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="280" y="98" font-size="15" fill="#e6edf3" text-anchor="middle">vira obra</text><text x="16" y="148" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">cobrança</text><rect x="16" y="160" width="148" height="38" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="90" y="184" font-size="15" fill="#e6edf3" text-anchor="middle">2 tardes/semana</text><rect x="176" y="160" width="132" height="38" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="242" y="184" font-size="15" fill="#e6edf3" text-anchor="middle">mesmo preço</text><path d="M320 134V218" stroke="#fb8b8b" stroke-width="3"/><text x="330" y="184" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">julho</text></svg>
```

O fechamento do desenho é uma porta que se fecha para o primeiro risco e continua aberta para o segundo. Por isso começar pela regra do estoque é defensável, mesmo que a ausência de Nair pareça mais grave. A gravidade diz quanto dói. O relógio diz quando deixa de haver escolha.

O raciocínio tem um abuso conhecido, que é usar "não é urgente" para nunca tratar o segundo. A proteção é uma data: a primeira tarde com Nair entra na agenda no mesmo dia em que se decide deixá-la para depois. Escolher entre portas que fecham e portas que ficam abertas é o assunto de [aula:decisao].

## Uma vistoria de uma hora, com o que cada passo evita
O roteiro abaixo cabe em uma hora com o grupo, mais duas conversas curtas. Os tempos são sugestão da aula. O que tem estudo por trás está citado.

1. **Antes: a folha e os convites.** Quatro títulos e a tabela de perguntas. Cada pessoa recebe os títulos na véspera e escreve sozinha o que lhe ocorre. Assim ninguém começa pela lista de quem fala primeiro.
2. **Antes: a conversa sobre pessoas, em separado.** O método de 1993 é firme em um ponto: ninguém fica no mesmo grupo que a própria chefia. Mesmo em lugares que se achavam abertos, a presença de quem manda sempre inibiu os demais [@carr1993, p. 19]. A família das pessoas pede essa conversa com cada uma, e não uma pergunta na frente de todos.
3. **Dez minutos por família, a começar pela vazia.** O tempo igual evita que a técnica ocupe a hora inteira.
4. **Em cada título, três perguntas:** o que ninguém decidiu ainda? Quem perceberia primeiro se desse errado? O que esta família faz com as outras três?
5. **Nenhuma solução na sala.** O grupo de 1993 também observou que as pessoas escorregam para resolver, e que quem conduz precisa trazer a conversa de volta [@carr1993, p. 19].
6. **Quatro estados no fim, e não duas cores.** Achado; examinado sem achado, com nome e data; perguntado sem resposta; não examinado.
7. **Uma linha de fechamento:** quem não estava aqui e fez falta?

O segundo passo corrige um detalhe da história de Yara. Ela perguntou "quem sabe consertar a cobrança?" com a equipe toda olhando, e Nair riu. Poderia não ter rido. A pergunta certa, na frente dos outros, põe uma pessoa no lugar do problema.

Sobre o primeiro passo, uma metanálise ajuda. Jessica Mesmer-Magnus e Leslie DeChurch juntaram 72 estudos sobre equipes que precisam somar o que cada um sabe. Dividir informação que **só uma pessoa tinha** acompanhou o desempenho com correlação de 0,50. Conversar muito e abertamente, sem olhar para isso, ficou em 0,32 [@mesmer2009, p. 539]. E há um paradoxo: quanto menos as pessoas têm em comum, menos elas dividem [@mesmer2009, p. 535]. A sala com mais a ganhar é a que mais precisa de roteiro. São correlações, e boa parte dos estudos é de laboratório.

# linhas
## Família técnica: o que só quem constrói consegue ver
A equipe de Bruno encontrou três riscos técnicos em um minuto. A família é a mais fácil de preencher e, por isso, a mais perigosa: ela dá a sensação de trabalho feito.

Odd Petter Slyngstad e colegas entrevistaram 16 profissionais de empresas norueguesas sobre riscos que apareceram enquanto sistemas prontos mudavam. O segundo mais frequente foi técnico: funções mal agrupadas, que prejudicavam o desempenho. O primeiro não foi: era a falta de conversa com as pessoas interessadas, que atrapalhava mudanças pedidas à arquitetura [@slyngstad2008, p. 11]. Nenhuma das 16 citou a avaliação formal de arquitetura como modo de reduzir risco [@slyngstad2008, p. 3]. A amostra é de conveniência, e as entrevistas duravam cerca de 30 minutos [@slyngstad2008, p. 7].

O peso das decisões de arquitetura aparece também em um levantamento maior. Neil Ernst e colegas ouviram pessoas de três organizações grandes, com 1.831 participantes, e sete entrevistas de acompanhamento. As decisões de arquitetura foram apontadas como a fonte mais importante de dívida técnica [@ernst2015]. Lemos esse estudo pelo resumo.

Perguntas que abrem a família:
- Que duas partes nunca foram publicadas separadas? O desafio da primeira passada mostra a conta, e a medida do acoplamento está em [aula:coesao].
- Que número de volume, tempo ou queda ninguém escreveu?
- Que parte todos evitam mexer?
- O que só existe porque era o jeito de fazer em outra época?

## Família dos dados: o erro mora longe de onde dói
O risco de dados tem uma forma própria. Ele nasce onde o dado é criado e aparece onde é usado, às vezes meses depois, na frente de outra pessoa. No caso da livraria, Cida segue a regra dela e está certa. O site segue a dele e também está. O erro não está em nenhum dos dois programas.

Nithya Sambasivan e colegas entrevistaram 53 pessoas que constroem sistemas de aprendizado de máquina na Índia, em países da África Oriental e Ocidental e nos Estados Unidos, em áreas como saúde e conservação. Elas chamaram de **cascata de dados** o efeito que se acumula a partir de um problema na origem. Dos entrevistados, 92% tinham vivido ao menos uma, e 45,3%, duas ou mais no mesmo projeto. As cascatas eram difíceis de diagnosticar, demoradas e, em grande parte, evitáveis [@sambasivan2021, p. 1-2].

Uma das causas tinha pouco de técnica: em 43,4% dos casos faltava conhecimento da área em que o sistema seria usado [@sambasivan2021, p. 7]. É a cadeira vazia de Cida. O grupo é de aprendizado de máquina, em áreas sensíveis, e escolhido de propósito; os percentuais não valem para qualquer sistema.

Perguntas que abrem a família:
- A mesma palavra conta a mesma coisa em todos os lugares?
- Quem percebe primeiro um número errado, e a quem essa pessoa avisa?
- Que dado existe em mais de uma cópia, e quem sabe quantas são?
- Este dado foi colhido para isto? Se for sobre pessoas, a conversa continua em [aula:lgpd].

O acordo entre quem produz e quem usa tem ferramenta própria, em [aula:contrato].

## Família das pessoas: o que o desenho pede de quem cuida
Esta é a família que mais se presta a mal-entendido. As listas antigas ajudam a errar. Uma delas tem uma classe chamada "ações de pessoas", com engano, fraude, sabotagem e falta de habilidade [@cebula2014, p. 3-4]. Escrita assim, a pessoa é a origem do defeito.

Aqui, a pergunta tem outra direção: **o que este desenho exige das pessoas, e isso é razoável?** Um sistema que só uma pessoa conserta exige que ela nunca adoeça. Uma troca de turno sem registro exige memória perfeita. O risco está na exigência. A tabela mostra a diferença na escrita.

| Escrito sobre a pessoa | Escrito sobre o desenho |
|---|---|
| "Só a Nair sabe a cobrança" | "A cobrança não tem teste nem segunda pessoa treinada" |
| "A equipe da loja erra o cadastro" | "O cadastro aceita duas regras de reserva" |
| "Falta gente boa" | "O plano pede dois anos de experiência em algo que ninguém ensinou" |
| "O time resiste à mudança" | "Quem vai usar não foi ouvido até agora" |

A coluna da direita tem uma vantagem prática além do respeito: ela aponta o que dá para mudar. Medir e reduzir a concentração de conhecimento é a próxima aula, [aula:pessoachave].

Perguntas que abrem a família:
- Que parte para se uma pessoa tirar férias de verdade?
- Que tarefa depende de alguém lembrar?
- De quem este plano pede mais horas do que existem?
- Quem vai operar isto, e o que essa pessoa disse?

## Família dos fornecedores: a parte do sistema que muda sem pedir licença
Um fornecedor é uma parte da arquitetura que tem outro dono. Ele muda preço, regra, versão e prazo por motivos dele. A família não fala só de quem recebe pagamento: entram o serviço de nuvem, a biblioteca aberta mantida por voluntários e o órgão público que publica uma tabela.

Perguntas que abrem a família:
- O que acontece no dia seguinte se ele parar?
- Que acesso ele tem ao que é nosso?
- Quando o contrato acaba, e quem aqui sabe disso?
- O que só dá para fazer do jeito dele?

A medida do aprisionamento está em [aula:lockin], e a prova de que dá para sair, em [aula:saida].

## Três cadeiras diante da cobrança de uma pessoa só
Um risco, três cargos. O caso é o de Nair. Yara faz o trabalho que o mercado chama de **principal**: responde pela direção técnica de várias equipes sem mandar em nenhuma.

| | Yara, principal | Aurino, gerente | Gerusa, diretora |
|---|---|---|---|
| O que vê | Que parte do sistema só uma pessoa entende | Quem está cansado e quem poderia aprender | Quanto a rede perde em um dia sem cobrar |
| O que faz | Escreve o que a segunda pessoa precisa saber fazer, e como se prova | Tira trabalho de Bruno para abrir duas tardes por semana | Aceita o risco até 30 de junho, assina e paga as horas |
| O que pergunta | "Se Nair sair amanhã, o que ninguém consegue refazer?" | "Bruno, isso cabe na sua semana? O que sai?" | "O que acontece no dia 1º de julho se não estiver feito?" |
| O que **não** faz pela outra | Não escolhe quem vai aprender | Não assina o risco em silêncio para não incomodar | Não manda Bruno aprender na frente de todos |

A última linha é a que mais se quebra. Quando Yara escolhe a pessoa, Aurino descobre depois que o plano de férias mudou. Quando Aurino aceita o risco sozinho, Gerusa fica sabendo em julho. Quando Gerusa aponta alguém na sala, ninguém diz não a uma diretora, e o "sim" de Bruno não vale nada.

**Em uma frase:** a principal diz o que precisa ser verdade, o gerente arruma quem e quando, a diretora responde pelo que ficou em risco enquanto isso.

## A química aprendeu a perguntar com palavras, seta por seta
Quatro títulos deixam uma dúvida prática: dentro de "dados", por onde começar? A engenharia química enfrentou isso muito antes da nossa. O método HAZOP percorre o desenho de uma fábrica e, em cada ponto, combina o que deveria acontecer com uma **palavra-guia**. Cada combinação força a imaginar um desvio [@rushton1994, p. 342].

Dá para emprestar a técnica. Escolha uma seta do desenho e leia as palavras em voz alta. Na livraria, a seta é "a venda no site baixa o estoque da loja". As palavras e o quadro são adaptação da aula.

| Palavra | Desvio | Família que responde |
|---|---|---|
| Não | A venda acontece, e o estoque não baixa | Técnica |
| Mais | Baixa duas vezes, porque a mensagem foi repetida | Técnica |
| Menos | Baixa um, e a pessoa comprou três | Dados |
| Antes | Baixa na reserva, e a pessoa desiste | Dados |
| Depois | Baixa à noite, e o livro já saiu pela porta | Pessoas |
| Outro | Baixa o livro errado, de outra edição | Dados |
| Quem | Só uma pessoa sabe desfazer | Pessoas |
| Se mudar | O frete passa a exigir outro código | Fornecedor |

As duas últimas linhas foram acrescentadas porque um sistema de livraria depende de gente e de contrato de um modo que um cano não depende.

Os limites também vêm da química. Alan Rushton e colegas perguntaram a dez empresas de petróleo no mar como usavam o HAZOP e encontraram práticas bem diferentes sob o mesmo nome. Eles avisam que a promessa de cobrir tudo depende muito da habilidade de quem conduz e da equipe ao interpretar as palavras. E que a repetição, que dá uma segunda chance de achar o mesmo problema, também traz tédio e queda de interesse [@rushton1994, p. 341-342]. Por isso a sugestão é usar as palavras em **duas ou três setas**, as que levam dinheiro, dado pessoal ou promessa a alguém. Em todas, a sala desiste antes do fim.

## Onde a pesquisa colocou o peso, e o que ela não contou
Júlio Menezes, em tese na Universidade Federal de Pernambuco, juntou 41 estudos sobre fatores de risco em projetos de software e os encaixou nas classes de 1993. Foram 1.414 menções, reduzidas a 148 fatores diferentes [@menezes2019, p. 61-63].

| Classe de 1993 | Menções | Parte do total |
|---|---|---|
| Restrições do programa | 515 | 36% |
| Engenharia do produto | 483 | 34% |
| Ambiente de desenvolvimento | 416 | 29% |

O fator mais citado de todos foi sobre gente: equipe sem as habilidades necessárias, com 55 menções. A classe com contratos inteira somou 23, menos de 2% do total [@menezes2019, p. 62-63]. As porcentagens da última coluna são conta desta aula.

Duas leituras são possíveis para esse 23. Contratos causam poucos problemas, ou quem respondeu às pesquisas não cuidava de contratos. O número sozinho não decide. É a mesma dúvida do zero no painel, agora em uma revisão inteira da literatura. E lembre que a régua de 1993 não tem gaveta para dados: se eles apareceram, foram contados em outro lugar.

Contar menções também não mede dano. Um fator citado por todos pode ser o mais comum e o menos grave. Ordenar por gravidade é outra conversa, a de [aula:matrizrisco].

## Os piores casos moram entre duas famílias
Quatro famílias formam seis pares. Vale percorrê-los em voz alta depois da lista, porque um risco que parece aceitável em uma família muda de tamanho quando encosta em outra.

| Par | Pergunta de cruzamento | Na livraria |
|---|---|---|
| Técnica e dados | Que falha técnica corrompe dado sem fazer barulho? | A fila sem limite perde um pedido, e o estoque fica errado |
| Técnica e pessoas | Que conserto só uma pessoa faz? | Cobrança sem teste, e uma pessoa que a entende |
| Técnica e fornecedor | O que para junto com ele? | O frete fora do ar trava a venda |
| Dados e pessoas | Quem corrige à mão, todo dia, sem ninguém saber? | Cida ajusta as reservas antes de abrir |
| Dados e fornecedor | Que dado nosso está com ele? | Endereços de clientes na empresa de frete |
| Pessoas e fornecedor | Quem aqui sabe conversar com ele? | Nilo, e o contrato vence em março |

A ideia de que riscos disparam uns aos outros aparece até nas listas que os separam [@cebula2014, p. 2]. A tabela é da aula. Se a hora acabar antes dela, vale mais cortar uma pergunta de cada família do que cortar os pares.

Há uma escola que vai mais longe e abandona a lista de peças. A análise STPA parte do que o sistema precisa **impedir** e procura, em cada comando e em cada resposta, como o controle pode falhar. Asim Abdulkhaleq e Stefan Wagner compararam essa análise com duas mais antigas, em 21 estudantes de Stuttgart, divididos em três grupos. A mediana de cobertura dos requisitos de segurança foi de 70% com a STPA, 60% com a FMEA, que vai peça por peça, e 30% com a árvore de falhas. A STPA também levou mais tempo: 116 minutos em média, contra 94 e 88 [@abdulkhaleq2015, p. 8-9].

São estudantes, com três exercícios pequenos, e o que se mediu foi segurança física em programas embarcados. O estudo não diz nada sobre quatro famílias. Ele dá uma razão para desconfiar de qualquer método que só olhe peças: **o jeito de procurar muda o que se encontra**, e o que acha mais cobra mais tempo.

# quebre
## Uma biblioteca nacional caiu pelas quatro famílias ao mesmo tempo
Na manhã de 28 de outubro de 2023, um sábado, uma pessoa da equipe de tecnologia da Biblioteca Britânica não conseguiu entrar na rede. Uma quadrilha tinha copiado cerca de 600 gigabytes de arquivos, com dados de funcionários e leitores, cifrado sistemas e destruído servidores [@bl2024, p. 2, 4]. Em março de 2024 a biblioteca publicou um relatório de 18 páginas sobre o que aconteceu. É raro uma instituição contar tanto, e por isso o caso serve aqui.

Leia as quatro famílias dentro dele.

**Técnica.** O formato antigo da rede deixou os invasores alcançarem mais do que alcançariam em um desenho atual. Vários sistemas não puderam voltar, porque o fabricante já não os mantinha ou porque não rodavam em servidores modernos [@bl2024, p. 14]. O relatório chama a dependência de sistemas antigos de principal causa da demora na recuperação.

**Dados.** Os programas mais velhos passavam informação de um para outro por processos manuais. Isso multiplicou as cópias de dados de clientes e funcionários na rede [@bl2024, p. 3, 14]. Ninguém decidiu "vamos ter muitas cópias de passaportes". Foi o efeito de uma ligação que faltava.

**Fornecedores.** O primeiro acesso não autorizado foi visto em um servidor instalado em 2020 para parceiros externos e para a própria administração de tecnologia. O relatório diz que o ponto exato de entrada não pode ser provado, e considera provável o uso da senha de alguém com privilégios. Um grupo interno já tinha apontado, no fim de 2022, o risco de tantos terceiros com acesso, e a revisão estava marcada para 2024 [@bl2024, p. 6].

**Pessoas.** O departamento de tecnologia estava sobrecarregado antes do ataque e com falta de pessoal, que começava a ser resolvida [@bl2024, p. 16]. O uso crescente de terceiros veio, em parte, dessa falta de gente [@bl2024, p. 6].

```svg alt="Quatro caixas ligadas em círculo: pessoas sobrecarregadas levam a mais terceiros; terceiros entram por um servidor sem segundo fator; a rede antiga deixa ir longe; as cópias manuais aumentam o que se leva" legenda="Como um risco de cada família empurrou o seguinte. Leia a partir de Pessoas, no alto à esquerda. A sequência é leitura da aula sobre o relatório da própria biblioteca (2024)."
<svg viewBox="0 0 400 324" font-family="system-ui"><rect width="400" height="324" fill="#0f1419"/><rect x="12" y="14" width="152" height="88" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="88" y="42" font-size="17" fill="#c084fc" text-anchor="middle" font-weight="700">Pessoas</text><text x="88" y="66" font-size="15" fill="#e6edf3" text-anchor="middle">equipe com</text><text x="88" y="86" font-size="15" fill="#e6edf3" text-anchor="middle">falta de gente</text><rect x="236" y="14" width="152" height="88" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="312" y="42" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">Fornecedores</text><text x="312" y="66" font-size="15" fill="#e6edf3" text-anchor="middle">mais terceiros</text><text x="312" y="86" font-size="15" fill="#e6edf3" text-anchor="middle">com acesso</text><rect x="236" y="146" width="152" height="88" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="312" y="174" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">Técnica</text><text x="312" y="198" font-size="15" fill="#e6edf3" text-anchor="middle">sem 2º fator,</text><text x="312" y="218" font-size="15" fill="#e6edf3" text-anchor="middle">rede antiga</text><rect x="12" y="146" width="152" height="88" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="88" y="174" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">Dados</text><text x="88" y="198" font-size="15" fill="#e6edf3" text-anchor="middle">muitas cópias</text><text x="88" y="218" font-size="15" fill="#e6edf3" text-anchor="middle">feitas à mão</text><path d="M166 58H224" stroke="#94a3b8" stroke-width="3" fill="none"/><path d="M234 58l-11 -6v12z" fill="#94a3b8"/><path d="M312 104V134" stroke="#94a3b8" stroke-width="3" fill="none"/><path d="M312 144l-6 -11h12z" fill="#94a3b8"/><path d="M234 190H176" stroke="#94a3b8" stroke-width="3" fill="none"/><path d="M166 190l11 -6v12z" fill="#94a3b8"/><path d="M88 236V258" stroke="#94a3b8" stroke-width="3" fill="none"/><path d="M88 268l-6 -11h12z" fill="#94a3b8"/><rect x="12" y="270" width="152" height="40" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="88" y="296" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">600 GB levados</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M166 58H234M312 104V144M234 190H166M88 236V268"/></circle></svg>
```

Agora ponha as caixas em ordem. Falta de gente leva a mais terceiros. Mais terceiros pedem um acesso remoto. O acesso não tinha segundo fator de autenticação. A rede antiga deixou ir longe. As cópias manuais aumentaram o que havia para levar. **Nenhuma família, sozinha, conta a história.** Essa sequência é a leitura desta aula: o relatório apresenta os fatores e não os encadeia assim.

## O risco estava escrito, e pequeno
O detalhe que mais ensina é o do segundo fator. Em 2020, a biblioteca o adotou para os serviços na nuvem e deixou de fora o acesso aos servidores próprios, por praticidade, custo e impacto em outros programas. A falta foi registrada como risco naquele momento. O relatório admite que as consequências possíveis talvez tenham sido subestimadas [@bl2024, p. 6].

Uma vistoria com quatro famílias teria encontrado esse risco. Ele **foi** encontrado. O que faltou foi vê-lo ao lado dos outros três. A própria biblioteca chega perto disso na lição 7: os riscos acima do limite subiam como deviam, mas o conjunto de muitos riscos pequenos, somados, era mal enxergado [@bl2024, p. 17-18].

Daí sai uma regra para a livraria de Yara. Quando um risco for aceito por ser pequeno, escreva de que outras três famílias essa conclusão depende. "Aceitável **enquanto** só a equipe interna usar este servidor" é uma aceitação que avisa quando vence. Quem pode assinar essa frase é assunto de [aula:alcada].

::: limite O que esse relato não prova
A biblioteca escreve sobre si mesma, com conselho e reguladores como leitores. O texto usa "provável" onde não tem prova, e isso conta a favor dele. Mesmo assim, é um caso, contado depois do fim. Quem lê já sabe quais riscos importavam. Em 2022, os mesmos quatro estavam no meio de dezenas de outros.
:::

## Em Brasília, a auditoria encontrou três famílias na mesma plataforma
Em abril de 2026, o Tribunal de Contas da União publicou o resultado do acompanhamento do Gestão Presente, sistema do Ministério da Educação que reúne dados de estudantes da educação básica de todo o país. A notícia oficial do tribunal lista fragilidades de tipos diferentes [@tcu2026].

- **Dados.** A validação do cadastro era inadequada, e estudantes inexistentes podiam entrar na base. Alterações chegavam por planilha, sem registro que permitisse rastrear quem mudou o quê.
- **Fornecedor.** O sistema usava serviços próprios de uma única nuvem, sem avaliação adequada de alternativas e do custo total.
- **Governo do dado entre União, estados e municípios.** Faltava um modelo formal, o que podia levar cada um a agir por conta.

O tribunal recomendou regras automáticas de validação, cruzamento com outras bases e um plano de portabilidade que comece pelas partes mais dependentes [@tcu2026].

Repare no terceiro item. Ele não cabe direito em nenhuma das quatro famílias. É sobre **quem decide** quando há milhares de redes de ensino e nenhuma manda na outra. A lista da livraria não teria título para isso, e quem levasse as quatro famílias a Brasília precisaria criar uma quinta. Lemos a notícia do tribunal, e não o acórdão completo; o contraponto do ministério não aparece nela.

## A lista que salva vidas em oito hospitais e não salva em cento e um
Quem defende listas costuma citar a cirurgia. Em 2009, um estudo em oito hospitais de oito cidades, de Seattle a Ifakara, mediu os resultados antes e depois de uma lista de 19 itens. As mortes caíram de 1,5% para 0,8%, e as complicações, de 11% para 7% [@haynes2009].

Em 2014 veio o segundo capítulo. A província de Ontário, no Canadá, tornou a lista política de todos os hospitais. Uma equipe comparou três meses antes e três meses depois em 101 deles, com mais de 200 mil procedimentos. As mortes foram de 0,71% para 0,65%, com razão de chances de 0,91 e intervalo de 95% entre 0,80 e 1,03. A diferença não foi significativa, e a das complicações também não [@urbach2014].

As duas leituras apressadas estão erradas. "Listas não funcionam" ignora que o intervalo de Ontário admite uma redução de até 20%. "Listas funcionam" ignora que o primeiro estudo escolheu hospitais, treinou equipes e acompanhou de perto. Os dois compararam antes e depois, e outras coisas mudam junto.

O que se pode levar para a arquitetura, por analogia e com cuidado, é a diferença entre **ter a lista** e **parar para conversar com ela na mão**. Uma vistoria que virou formulário, preenchido por uma pessoa na véspera da aprovação, tem os quatro títulos e nenhum dos telefonemas. Conhecemos os dois estudos pelo resumo.

## Duas equipes competentes, duas listas diferentes
Existe um teste cruel para qualquer método de achar perigos: dar o mesmo sistema a duas equipes e comparar. O Ministério da Defesa britânico pôde fazer isso por acaso, porque pagou dois fornecedores para analisar o mesmo equipamento, com a mesma norma e esforço parecido.

Na metade do trabalho, uma equipe tinha 45 perigos e a outra, 33. Só 22 estavam nas duas listas, de um total de 56. Uma tinha esquecido vibração excessiva. A outra, ventilação insuficiente [@caseley2006, p. 2-4]. No fim, com as listas maduras, eram 40 e 41, com 35 em comum [@caseley2006, p. 4]. Mesmo nos perigos que as duas acharam, a gravidade dada foi igual em 65,7% dos casos [@caseley2006, p. 5].

É um caso, com julgamento humano na hora de decidir se dois textos diziam a mesma coisa. Mesmo sozinho, ele derruba uma ilusão: a de que uma lista bem feita é **a** lista. Duas listas independentes dizem mais que uma, e o que sobra em cada lado ajuda a estimar o que ninguém viu. A conta está em [aula:registrorisco].

Papéis diferentes ajudam a produzir essa diferença de propósito. Victor Basili e colegas pediram a profissionais ligados à NASA que lessem requisitos como se fossem outra pessoa: quem projeta, quem testa, quem usa. Na segunda rodada do experimento, equipes montadas com os três papéis cobriram melhor os defeitos do que equipes que leram do jeito de sempre [@basili1996, p. 33]. Há dois avisos. As equipes foram simuladas, juntando no papel o que cada pessoa achou sozinha. E, nos documentos da própria casa, os papéis encontraram quase as mesmas coisas, porque era tentador voltar ao hábito [@basili1996, p. 33-34].

Traduzindo: dar o chapéu de "pessoa do estoque" a Bruno ajuda um pouco. Chamar Cida ajuda mais. A segunda frase é inferência da aula; o experimento só mediu chapéus.

## A máquina que nunca fica sem resposta
É tentador entregar o desenho a um assistente de IA e pedir a lista das quatro famílias. Rafael Capilla e colegas, da Espanha e da Argentina, começaram a medir. Em sete grupos de estudantes, um assistente comercial apontou riscos nos mesmos cenários que os estudantes tinham analisado e em outros que eles deixaram passar [@capilla2025, p. 5]. Pela nossa contagem da tabela publicada, foram 58 cenários com risco contra 47. Em um dos grupos, ele também deixou de fora dois que os estudantes tinham marcado.

Um estudo seguinte incluiu arquitetas e arquitetos experientes e achou a saída da máquina, na maioria das vezes, melhor que a dos estudantes, com muito menos esforço. Os autores fazem o próprio alerta: o assistente dá informação em abundância e ainda não julga o que importa como uma pessoa experiente [@capilla2026, p. 1, 9]. São turmas pequenas, um produto só, exercícios de curso.

Para a vistoria, a posição da máquina fica clara quando se volta ao $s$ da fórmula. Ela conhece o que costuma dar errado em livrarias. Não sabe que, **nesta**, livro reservado conta como vendido. Use-a para gerar perguntas antes da reunião. Não a conte como presença, e nunca deixe que o texto dela pinte uma família de verde.

## Antes de confiar na lista da máquina, estrague o desenho
A autora trabalha com assistentes de IA o dia inteiro, e a prática dela para uma vistoria tem quatro passos. O resultado chega antes da reunião e nunca no lugar dela.

1. **A máquina pergunta, e não responde.** Ela recebe o desenho sem nomes de pessoas nem de clientes e devolve vinte perguntas, cinco por família. Pedir riscos traz frases prontas. Pedir perguntas traz trabalho para a sala.
2. **Uma segunda opinião às cegas.** Outra sessão recebe só o problema, sem o desenho da equipe, e diz o que perguntaria. O que aparece nas duas listas entra na folha. O que aparece em uma só é conversa para Yara. Dois modelos parecidos também erram juntos, e por isso concordância não é prova.
3. **O teste da cópia estragada.** Yara faz uma cópia do desenho e apaga a empresa de frete. Pede a lista outra vez. Se a máquina não notar que o livro sai da loja e chega em casa sem ninguém no meio, a lista dela sobre o desenho certo também não garante nada.
4. **A marca de origem.** Cada linha sai com "a máquina sugeriu" até uma pessoa confirmar, com nome e data. Só então vira risco. A máquina nunca pinta uma família de verde.

```svg alt="À esquerda, o desenho com loja, frete e casa. À direita, a cópia sem o frete, que vai para a máquina. Se ela nota o buraco, vale ler a lista; se não nota, a lista não vale" legenda="Só a cópia estragada vai para a máquina. A resposta sobre ela diz quanto confiar na lista feita com o desenho certo. Notar o buraco ainda não prova que a lista esteja completa."
<svg viewBox="0 0 400 328" font-family="system-ui"><rect x="0" y="0" width="400" height="328" rx="0" fill="#0f1419" stroke="none" stroke-width="2"/><rect x="10" y="40" width="184" height="96" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="102" y="28" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">desenho certo</text><g transform="translate(24 62) scale(1.3)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M9 8l1 0" /><path d="M9 12l1 0" /><path d="M9 16l1 0" /><path d="M14 8l1 0" /><path d="M14 12l1 0" /><path d="M14 16l1 0" /><path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16" /></g><g transform="translate(150 62) scale(1.3)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="40" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">loja</text><text x="166" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">casa</text><path d="M60 78H76" fill="none" stroke="#94a3b8" stroke-width="3"/><g transform="translate(87 62) scale(1.3)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><text x="102" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">frete</text><path d="M126 78H144" fill="none" stroke="#94a3b8" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M58 98H146"/></circle><rect x="206" y="40" width="184" height="96" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="298" y="28" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">cópia estragada</text><g transform="translate(220 62) scale(1.3)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M9 8l1 0" /><path d="M9 12l1 0" /><path d="M9 16l1 0" /><path d="M14 8l1 0" /><path d="M14 12l1 0" /><path d="M14 16l1 0" /><path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16" /></g><g transform="translate(346 62) scale(1.3)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="236" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">loja</text><text x="362" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">casa</text><rect x="276" y="56" width="44" height="44" rx="8" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 5"/><text x="298" y="86" font-size="24" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><path d="M298 138V160" fill="none" stroke="#94a3b8" stroke-width="3"/><path d="M298 171l-6 -11h12z" fill="#94a3b8"/><rect x="92" y="172" width="296" height="44" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(104 182) scale(1.0)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2l0 -4" /><path d="M12 2v2" /><path d="M9 12v9" /><path d="M15 12v9" /><path d="M5 16l4 -2" /><path d="M15 14l4 2" /><path d="M9 18h6" /><path d="M10 8v.01" /><path d="M14 8v.01" /></g><text x="138" y="200" font-size="15" fill="#e6edf3" text-anchor="start">“o que você perguntaria?”</text><path d="M170 218V240" fill="none" stroke="#94a3b8" stroke-width="3"/><path d="M170 251l-6 -11h12z" fill="#94a3b8"/><path d="M320 218V240" fill="none" stroke="#94a3b8" stroke-width="3"/><path d="M320 251l-6 -11h12z" fill="#94a3b8"/><rect x="76" y="252" width="152" height="64" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="152" y="279" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">notou o buraco</text><text x="152" y="301" font-size="15" fill="#e6edf3" text-anchor="middle">leia a lista dela</text><rect x="238" y="252" width="152" height="64" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="314" y="279" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">não notou</text><text x="314" y="301" font-size="15" fill="#e6edf3" text-anchor="middle">não vale nada</text></svg>
```

O terceiro passo é o que mais ensina, e custa cinco minutos. Ele repete, com a máquina, o experimento da árvore podada: quem recebe um desenho incompleto tende a achar que ele está completo. Uma resposta fluente sobre uma folha com um buraco mostra o tamanho da confiança que ela merece.

| A máquina | A pessoa |
|---|---|
| Rascunha perguntas e agrupa repetidas | Escolhe as oito que cabem em uma hora |
| Compara o desenho com o contrato, frase por frase | Lê no contrato as duas frases que pesam |
| Aponta seta sem dono e caixa sem nome | Telefona para Cida |
| Escreve a primeira versão do papel | Decide a posição de cada risco e assina |

**Quando não usar.** Se o desenho não pode sair da casa e não há ferramenta aprovada para ele, faça à mão. E nunca cole a conversa sobre Nair: assunto de pessoa não entra em ferramenta. As regras que uma diretora assina para isso estão em [aula:semanadiretoria].

## Uma vistoria feita uma vez envelhece sem avisar
O método de 1993 já recomendava repetir a identificação, porque o risco de ontem pode ser o problema de hoje e riscos novos aparecem [@carr1993, p. 21]. Repetir toda semana, porém, cansa e ensina a responder "nada mudou". Uma saída é ligar cada família ao acontecimento que a deixa velha.

| Família | Refaça quando | Sinal que chega antes |
|---|---|---|
| Técnica | Uma parte nova entra, ou o volume dobra | Duas partes que passaram a ser publicadas juntas |
| Dados | Alguém começa a usar o dado para outra coisa | Uma planilha paralela que "só ajusta" |
| Pessoas | Alguém entra, sai, muda de função ou volta de licença | Férias remarcadas pela segunda vez |
| Fornecedor | O contrato, o dono ou o preço muda | Resposta do suporte cada vez mais lenta |

A biblioteca mostra o que acontece sem isso. O servidor de acesso remoto nasceu em 2020 para um uso, e a pandemia ampliou muito esse uso [@bl2024, p. 6]. A pergunta feita na instalação continuou respondida. O mundo em volta dela mudou. A tabela é proposta da aula, e nenhum dos sinais prova problema: cada um vale um telefonema.

## Quem a gaveta apaga
Geoffrey Bowker e Susan Leigh Star estudaram como categorias funcionam em hospitais, governos e laboratórios. Uma frase deles resume o assunto: toda categoria valoriza um ponto de vista e silencia outro. Eles acrescentam que isso não é ruim em si, é inevitável, e por isso mesmo é uma escolha moral [@bowker1999, introdução].

Aplique às quatro famílias. Quem compra na livraria não está em nenhuma. "O cliente com pouca visão não consegue usar o novo aplicativo" é risco de arquitetura, e a equipe só lembraria dele se alguém estivesse na sala para dizer. Quem trabalha para o fornecedor também não está: "se ele parar" fala da nossa perda, e não das pessoas que dirigem os caminhões.

Há ainda o poder de quem escreve. Um risco anotado como "resistência da loja" manda treinar a loja. O mesmo fato anotado como "o desenho dobrou o trabalho do balcão" manda mudar o desenho. As duas frases cabem na família das pessoas. A segunda só aparece se alguém do balcão tiver a caneta.

Três cuidados, que são proposta da aula:

- Acrescente uma pergunta fora das famílias: **quem vai viver com o resultado e não foi ouvido?**
- Leia cada linha para a pessoa de quem ela fala, antes de mandar para cima.
- Quem trouxe a má notícia sai com o nome ligado à descoberta, e nunca ao problema.

## Quando a vistoria faz mais mal que bem
- **O desenho já está fechado e assinado.** Procurar risco sem poder mudar nada produz medo e papel. Troque a pergunta: o que ainda dá para mudar?
- **A lista vai ser usada para avaliar a equipe.** A partir da segunda vez, ninguém acha nada.
- **O sistema é pequeno e fácil de refazer.** Dez minutos com quatro títulos dão conta. O custo de errar é menor que o da reunião.
- **O perigo é físico ou regulado.** Remédio, avião, barragem e prontuário têm métodos e responsáveis exigidos por norma. As quatro famílias podem ajudar a conversa e não os substituem.
- **Há um incêndio acontecendo.** Primeiro se apaga.

# agora
## Exercícios, da gaveta ao caso

::: exercicio 1. Em que família?
Classifique e diga quem responderia: (a) o relatório de vendas e o do caixa nunca batem; (b) a biblioteca aberta que gera os boletos tem um mantenedor voluntário; (c) a senha do banco de dados está em um caderno na mesa de quem está de licença; (d) dois serviços gravam na mesma tabela.
:::

::: solucao
(a) Dados; responde quem fecha o caixa e quem montou o relatório, juntas. (b) Fornecedor, mesmo sem contrato nem pagamento: alguém de fora decide o futuro daquela parte. (c) Pessoas e técnica ao mesmo tempo. A família das pessoas pergunta quem mais abre; a técnica pergunta por que a senha mora em um caderno. (d) Técnica, com efeito em dados: se as duas gravações discordarem, qual vale?

Quem ficou em dúvida em (c) e (d) acertou. Duas famílias levando ao mesmo risco é sinal de que a lista procura bem.
:::

::: exercicio 2. Omissão ou ação?
Diga de que tipo é cada risco e que pergunta o encontraria: (a) escolhemos gravar tudo em um só servidor; (b) ninguém sabe quantas pessoas usarão o aplicativo no Natal; (c) o contrato permite reajuste sem limite, e assinamos assim; (d) não combinamos quem apaga dados de quem pede para sair.
:::

::: solucao
(a) Ação: "o que acontece se ele parar?". (b) Omissão: "que número ninguém escreveu?". (c) Ação, se alguém leu e aceitou; omissão, se ninguém leu. Vale perguntar antes de classificar. (d) Omissão: "que decisão todos acham que outra pessoa tomou?".

Conte: duas omissões certas em quatro, e uma que depende. Uma revisão do desenho acharia (a). As outras três só aparecem com perguntas de fora.
:::

::: exercicio 3. Quanto vale o silêncio?
Antes da conversa, você dá 30% de chance de haver um risco sério com o fornecedor. Calcule a chance depois do silêncio (i) da equipe de programas, com $s = 0{,}1$; (ii) de quem cuida dos contratos, com $s = 0{,}8$. Qual das duas respostas pode ir ao painel como "examinado"?
:::

::: solucao
(i) $0{,}3 \times 0{,}9 / (1 - 0{,}03) = 0{,}27/0{,}97 \approx 0{,}28$. (ii) $0{,}3 \times 0{,}2/(1 - 0{,}24) = 0{,}06/0{,}76 \approx 0{,}08$.

A primeira mal saiu do lugar: fica cinza. A segunda pode ir, com o nome de quem respondeu e a data. Atenção ao que o número esconde: $s$ foi chutado. O valor está em obrigar alguém a escrever por que acha que aquela pessoa encontraria o problema.
:::

::: exercicio 4. Oito livros em cinquenta
Yara conferiu 50 livros e 8 tinham quantidades diferentes. (i) Que faixa é razoável para o acervo todo? (ii) Se nenhum tivesse diferença, ela poderia escrever "sem risco"?
:::

::: solucao
(i) A proporção na amostra é 16%. Um intervalo de 95% pelo método de Wilson vai de 8% a 29%, se os livros foram sorteados. Se ela pegou os 50 da estante mais perto, nenhuma conta salva.

(ii) Não. Com zero em 50, vale a regra prática dos três: o limite superior de 95% fica perto de $3/n$, ou 6% [@eypasch1995]. Zero achados em 50 é compatível com um livro errado a cada 17. A frase honesta é "conferimos 50, sem diferença; pode haver até 6%". Se isso for pouco para a decisão, ela escreve verde. Se não for, confere mais.
:::

::: exercicio 5. Os convidados
Há seis perguntas sem resposta, de A até F. Quatro pessoas podem ser chamadas: Ana responde A, B, C e D; Beto responde A, B e E; Caio responde C, D e F; Dora responde E e F. Você tem dois convites. (i) O que o método guloso escolhe? (ii) Existe dupla melhor? (iii) E se E for a pergunta que decide o projeto?
:::

::: solucao
(i) Ana primeiro, com quatro. Depois dela, Beto acrescenta E, Caio acrescenta F, e Dora acrescenta E e F. O guloso chama Dora e cobre as seis. (ii) Beto e Caio também cobrem as seis. Aqui o guloso acertou. (iii) Contar perguntas trata todas como iguais. Se E decide, garanta E com quem a conhece melhor, e talvez com duas pessoas, já que resposta única também falha. O modelo ajuda a não esquecer. O peso é seu.
:::

::: exercicio 6. Reescreva sem culpar
Transforme em risco do desenho: (a) "o Tadeu não documenta nada"; (b) "as lojas do interior não seguem o processo"; (c) "o fornecedor é ruim".
:::

::: solucao
(a) "As regras da entrega só existem no código e na memória de uma pessoa; ninguém reservou horas para passá-las adiante." (b) "O processo supõe internet estável; três lojas ficam sem conexão e anotam em papel." (c) "Não há número combinado de disponibilidade nem saída prevista, e ficamos fora do ar duas vezes no trimestre."

Os fatos em (b) e (c) são inventados para o exercício. No trabalho, você teria de perguntar. É esse o ganho: a frase nova obriga a descobrir a causa, e a antiga dispensa.
:::

::: exercicio 7. Os pares
Um posto de saúde vai trocar o sistema de agendamento. Riscos achados: o novo sistema fica em um servidor só (técnica); 12% dos telefones estão desatualizados (dados); a recepção trabalha com uma pessoa a menos (pessoas); o suporte do fabricante responde em dois dias (fornecedor). Percorra os seis pares e diga qual cruzamento preocupa mais.
:::

::: solucao
Técnica e fornecedor: se o servidor cair, a espera é de até dois dias. Técnica e pessoas: nesses dias, a recepção agenda em papel com menos gente. Dados e pessoas: corrigir telefones cabe à recepção, que já não dá conta. Técnica e dados: o que foi anotado em papel precisa entrar depois, com chance de erro. Dados e fornecedor: quem importa os telefones, e com que regra? Pessoas e fornecedor: quem fala com o suporte, no meio da fila?

O trio técnica, fornecedor e pessoas é o pior: dois dias de papel com equipe reduzida. Cada peça parecia suportável. A saída mais barata talvez seja uma cópia diária da agenda em papel, antes de discutir um segundo servidor. Outra resposta é boa se mostrar o encadeamento.
:::

::: exercicio 8. Uma seta, cinco palavras
Um coral guarda as presenças em um aplicativo, que toda sexta-feira manda ao teatro o número de cadeiras. Leia a seta "o aplicativo informa as cadeiras" com as palavras não, mais, antes, depois e quem. Escreva um desvio para cada uma e escolha o que você trataria primeiro.
:::

::: solucao
Não: a mensagem falha, e o teatro monta o número da semana passada. Mais: quem confirmou duas vezes conta como duas pessoas. Antes: o número sai na sexta de manhã, e metade confirma à tarde. Depois: chega quando a equipe do teatro já foi embora. Quem: só uma pessoa recebe a mensagem, e ela está de férias.

"Antes" é o melhor candidato, porque acontece **toda** semana sem que nada quebre, e ninguém chamaria isso de falha. Trata-se mudando a hora do envio, de graça. "Não" é mais assustador e mais raro. Quem escolheu "quem" também tem razão, se confirmar que não há segunda pessoa. O que a resposta precisa ter é o motivo da ordem.
:::

## Um caso de qualificação: a cooperativa e o aplicativo da colheita
::: exercicio 9. O caso
Uma cooperativa fictícia com 640 famílias agricultoras vai lançar um aplicativo que registra a colheita e calcula o pagamento. O desenho fecha em 15 dias. A direção recebeu dois documentos.

**O da equipe de tecnologia:** 14 riscos técnicos, 2 de fornecedor, nenhum de dados, nenhum de pessoas. Todos com dono. Nota geral: verde.

**O da Júlia, técnica agrícola que visita as famílias:** uma carta de uma página. Diz que "saca" tem 60 quilos para uns e 50 para outros; que em 9 das 12 comunidades que ela visita o celular não pega na roça; que quem pesa a colheita é, muitas vezes, uma filha ou um neto, que não tem cadastro; e que o último aplicativo foi abandonado em dois meses.

Fatos adicionais. A equipe de tecnologia tem três pessoas e está em uma cidade a 200 quilômetros. A empresa que faz o cálculo do pagamento pertence ao cunhado de um diretor, e todo mundo sabe. O orçamento permite 40 horas de trabalho antes do fechamento. A direção quer uma página: podemos fechar o desenho?

Escreva a resposta. Trate de: (1) o que o verde significa; (2) o que a carta de Júlia prova e o que não prova; (3) o risco que ninguém escreveu; (4) como gastar as 40 horas; (5) o que você recomenda, e o que mudaria a recomendação.
:::

::: solucao Uma resposta defensável, comentada
**(1) O verde.** Mostra que a equipe examinou bem o que conhece. Em dados e pessoas ela tem $s$ perto de zero, então o silêncio não informa. A nota geral juntou "examinado" com "não examinado". Devo separar os quatro estados e dizer isso sem diminuir o trabalho dela: 14 riscos técnicos com dono são uma boa entrega.

**(2) A carta.** Prova que existem duas medidas de saca e que há lugares sem sinal. Não prova quantas famílias usam cada medida, nem que as 12 comunidades representam as outras. Júlia escolheu ou foi escolhida para essas visitas. O abandono do aplicativo anterior é um fato com muitas causas possíveis. Mesmo assim, a primeira afirmação já decide uma coisa: o cálculo do pagamento multiplica sacas por preço, e 50 contra 60 quilos é uma diferença de 17% no peso.

**(3) O que ninguém escreveu.** A empresa do cálculo e o parentesco com o diretor. É da família dos fornecedores, e a equipe a deixou de fora, provavelmente por medo. Não acuso ninguém: não há prova de irregularidade. Escrevo o risco pelo desenho: "o cálculo do pagamento é feito por uma só empresa, sem conferência independente, e há relação de parentesco com a direção; precisa de declaração e de alguém de fora que confira". Trato com quem preside o conselho, em particular, antes da reunião. Se houver dúvida legal, chamo a pessoa habilitada.

**(4) As 40 horas.** Oito para Júlia e uma pessoa da tecnologia ligarem para 60 famílias sorteadas da lista inteira, com três perguntas: medida da saca, sinal na roça, quem registra. Doze para uma regra única de medida, em quilos, com duas pessoas da cooperativa e duas agricultoras. Doze para testar o registro sem sinal em duas comunidades. Quatro para conferir à mão dez pagamentos da empresa do cálculo. Quatro de reserva. O risco técnico número 9 espera.

**(5) Recomendação.** Fechar o desenho com três condições: medida em quilos, registro que funcione sem sinal e mais de uma pessoa autorizada por família. O preço provável é adiar o lançamento em algumas semanas, e digo isso na primeira linha. Mudo de ideia se o sorteio mostrar que quase todas usam 60 quilos e têm sinal: aí as condições viram melhoria, e não trava.

**Critérios de correção.** Excelente: separa os quatro estados, trata o parentesco com cuidado e por escrito, calcula alguma consequência em dinheiro ou peso, usa as horas para aprender e não só para construir, e diz o que mudaria a conclusão. Bom: traz Júlia para o desenho e corrige o verde. Insuficiente: aceita o verde porque "tem 14 riscos com dono"; ou aceita a carta como prova completa porque ela é comovente; ou acusa o diretor. Respostas que recomendam parar tudo também são defensáveis, se mostrarem que o custo do adiamento cabe.
:::

## Uma folha para levar na segunda-feira
| Campo | Exemplo preenchido, caso fictício |
|---|---|
| Desenho e prazo | Loja e site juntos; fecha em 14 de março |
| Família | Dados |
| Estado | Perguntado sem resposta (os outros: achado; examinado sem achado; não examinado) |
| Quem respondeu, e em que dia | Cida, estoque do Centro, 3 de março |
| Pergunta que abriu | "Livro reservado conta como vendido?" |
| O que ninguém decidiu | Qual das duas regras vale quando a loja e o site discordam |
| Encosta em que família | Pessoas: Cida corrige as reservas à mão, todo dia |
| Quem mais precisa ser ouvido | Uma loja pequena; a do Centro pode ser exceção |
| Próximo passo, com dono e data | Bruno e Cida conferem 50 títulos sorteados até 7 de março |

O campo mais esquecido é "encosta em que família". O mais valioso é "o que ninguém decidiu".

## A folha de decisão, preenchida e em branco
A folha anterior serve a quem procura. Esta serve a quem decide. Uma linha por risco, e nenhuma linha sem posição.

| Campo | Preenchida, caso fictício |
|---|---|
| Risco, em uma frase sem culpar ninguém | A cobrança não tem teste nem segunda pessoa treinada |
| Família, e quem confirmou | Pessoas e técnica. Nair e Bruno, 6 de março |
| Onde morde, e quem sente primeiro | Vender. Quem está pagando |
| O que muda se nada for feito, e quando | Em julho, um defeito na cobrança espera Nair voltar |
| Posição | Aceito, com data |
| Dono e data | Aurino, 30 de junho |
| Como saberemos que acabou | Bruno conserta um defeito de ensaio sem telefonar para Nair |
| O que se perde com esta escolha | Duas tardes por semana de Bruno |
| O que não foi olhado | As cobranças feitas por telefone |
| Quem assina | Gerusa, 10 de março |

E a mesma, para copiar:

| Campo | Escreva |
|---|---|
| Risco, em uma frase sem culpar ninguém | |
| Família, e quem confirmou | |
| Onde morde, e quem sente primeiro | |
| O que muda se nada for feito, e quando | |
| Posição: tratar agora, aceito com data, o time resolve, é de outra mesa | |
| Dono e data | |
| Como saberemos que acabou | |
| O que se perde com esta escolha | |
| O que não foi olhado | |
| Quem assina | |

A quarta posição, "é de outra mesa", não apareceu na livraria. Ela serve para o risco que vale para a empresa toda, como a escolha de um único fornecedor de nuvem. Decidir isso dentro de um projeto parece ágil e tira a voz de quem não está na sala.

::: exercicio 10. Uma posição para cada linha
Uma rede de piscinas públicas vai pôr a inscrição das aulas em um aplicativo. O desenho traz cinco riscos: (a) a lista de espera é guardada em dois lugares; (b) a ficha de saúde das crianças iria junto para a empresa que envia mensagens; (c) só uma pessoa sabe desfazer uma matrícula errada, e ela sai de licença em quatro meses; (d) o botão de inscrição fica pequeno em telefone antigo; (e) a prefeitura discute trocar o fornecedor de nuvem de todas as secretarias. A porta fecha em dez dias. Diga onde cada um morde e que posição você daria como diretora.
:::

::: solucao
(b) morde longe da piscina, na casa de uma família, e não tem volta: tratar agora. O caminho mais curto é não mandar. (a) morde na secretaria, no dia da inscrição: tratar agora, porque a regra entra em dois sistemas quando o desenho fechar. (c) morde quando alguém pede para sair: aceito, com dono e data antes do quarto mês. (d) morde no telefone de quem tem menos dinheiro: o time resolve e conta, e você pergunta quem testou em um aparelho antigo. (e) é de outra mesa: anote o que muda no projeto se a troca vier e siga.

**Correção, de 0 a 5.** Trata (b) antes de tudo e propõe não enviar o dado (1). Usa a porta de dez dias para separar (a) de (c) (1). Dá dono e data a (c) (1). Devolve (d) ao time sem ignorar quem sofre com ele (1). Não decide (e) sozinha (1). Quem marcou os cinco como "tratar agora" não decidiu nada: devolveu a lista.
:::

## A semana seguinte, em minutos
Um roteiro para quem recebe um desenho para aprovar. Os tempos são sugestão da aula, e somam 150 minutos.

| Dia | O quê | Minutos |
|---|---|---|
| Segunda | Pedir a folha e o mapa por trechos, com dois dias de antecedência | 10 |
| Terça | Ler com o lápis: marcar o que existe e o que é promessa | 25 |
| Quarta | Ligar para uma pessoa que vai usar e não foi convidada | 20 |
| Quinta | A reunião: as sete perguntas, uma posição por risco | 60 |
| Quinta, até uma hora depois | O papel de seis linhas, enviado a quem estava e a quem faltou | 20 |
| Sexta | Pôr na agenda a data de cada risco aceito, com quem responde | 15 |

O telefonema de quarta é o primeiro a ser cortado em uma semana cheia. Se tiver de cortar algo, corte a leitura de terça pela metade e mantenha a ligação: o desenho estará na mesa na quinta, e aquela pessoa não.

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Ler quatro famílias em voz alta faz uma equipe encontrar riscos que não encontraria, ou só faz escrever mais linhas?

**Método.** Doze equipes de três a cinco pessoas, da mesma formação, com o mesmo desenho fictício de duas páginas. Um grupo de docentes e profissionais planta nele oito riscos, dois por família, dos quais metade são omissões. As equipes são sorteadas em três condições: conversa livre; quatro famílias; quatro famílias mais uma ficha com o que "a pessoa do estoque" sabe. Trinta minutos para todas.

**Medida.** Quantos dos oito aparecem, quantos de cada tipo e quantas linhas falsas surgem. Duas pessoas que não sabem a condição fazem a contagem, em separado.

**Ameaças.** Doze equipes dão pouca força estatística; trate o resultado como estimativa para um estudo maior. Os riscos plantados podem favorecer as quatro famílias, já que quem planta pensa nelas: peça a outra pessoa que plante. Estudantes não têm medo de chefia, e o silêncio do trabalho real não aparece.

**O que seria uma surpresa.** Se a terceira condição ganhar muito da segunda, e a segunda empatar com a primeira, o efeito está na informação de quem falta, e não na lista. Seria um bom motivo para trocar formulários por convites.

# lembrar
## O que está firme, o que é razoável e o que falta medir
- **Firme, dentro do modelo:** o silêncio de quem não podia ver não muda a opinião de ninguém. É consequência de uma conta.
- **Medido, com amostras limitadas:** omissões superam ações em duas coleções de avaliações; quem lê uma lista podada não percebe o que falta; equipes parecidas fazem listas diferentes.
- **Razoável, por analogia:** papéis diferentes acham coisas diferentes; conversar com a lista na mão vale mais do que preenchê-la.
- **Inferência desta aula:** quatro famílias, com título igual para cada uma, são uma boa divisão para começar; o pior mora nos pares.
- **Não medido, até onde procuramos:** se vistorias assim reduzem falhas em sistemas de verdade. Não encontramos, nesta busca, um estudo que compare estas quatro famílias com outra divisão.

## O debate de fundo: lista curta ou método completo?
**A favor do método completo.** Quem projeta trens não improvisa. Métodos com passos e registro encontram mais, podem ser auditados e não dependem de haver uma Yara na equipe.

**A favor da lista curta.** Método caro só é usado por quem pode pagar, e a maioria dos desenhos não recebe avaliação nenhuma. As 16 pessoas entrevistadas na Noruega resolviam os problemas conforme apareciam. Entre uma hora e nada, a comparação justa é com o nada.

**Onde cada lado tem razão.** Se o erro machuca alguém ou não tem volta, use o completo. Se o desenho pode ser corrigido em semanas, comece pela lista e suba quando ela encontrar algo grande. A decisão da primeira passada foi essa, com a condição escrita.

## Um degrau acima: o que a própria direção pôs na lista
A leitura fácil do dia 10 é que Gerusa fez boas perguntas. Quem preside o conselho da rede faria outra: por que o histórico de compras ia para o frete? Porque o prazo era o dia 14 e mandar tudo era mais rápido. Quem marcou o dia 14? Ela.

Riscos de arquitetura também nascem de um calendário. A diretora que cobra a data em toda reunião e pergunta pelo risco uma vez por ano já disse à equipe qual dos dois importa. Antes de perguntar "o que vocês não olharam?", vale completar a frase: "e o que a minha pressa impediu vocês de olhar?".

## Três perguntas abertas
::: aberto Como saber que uma lista de famílias está completa?
Bass e colegas compararam as suas categorias com as da Boeing e com uma lista de causas de fracasso, e tiraram da semelhança algum conforto [@bass2006, p. 9-10]. Semelhança entre listas da mesma época não prova que não falte nada. **Pergunta:** que riscos reais, depois do fato, não cabiam na lista usada antes? **Método:** pegar relatórios públicos de incidentes e tentar classificá-los em três divisões diferentes, com duas pessoas em separado. **Dado:** relatórios como o da Biblioteca Britânica. **Ameaça:** só vira relatório público o que deu muito errado.
:::

::: aberto Assistentes de IA aumentam ou estreitam o que se procura?
Os estudos disponíveis contam quantos riscos a máquina acha. Os autores deixam para depois a pergunta sobre a gravidade e a exatidão deles [@capilla2025, p. 7-8]. **Pergunta:** equipes que leem a lista da máquina **antes** de pensar encontram mais riscos próprios, ou menos? **Método:** sortear a ordem, máquina antes ou depois. **Ameaça:** o experimento da árvore podada sugere que a lista da máquina pode virar o novo desenho incompleto, e o que ela não cita some.
:::

::: aberto O que faz alguém contar o risco que conhece?
As crenças sobre falar com quem manda ajudam a explicar o silêncio [@detert2011], e o método de 1993 responde com grupos sem chefia. **Pergunta:** a conversa em separado revela riscos que mudam o desenho, ou só desabafos? **Método:** comparar as duas formas na mesma organização, com as linhas sem nome e uma banca que julga quais mudariam a decisão. **Ameaça ética:** ninguém pode ser prejudicado pelo que contou, e quem pesquisa responde por isso.
:::

## O que faria esta aula mudar de conselho
- Um estudo com sistemas reais mostrando que equipes com lista de famílias deixam passar tanto quanto as outras.
- Evidência de que o tempo igual por família rouba atenção da que mais importa naquele setor.
- Um jeito barato de medir $s$, a chance de a pergunta encontrar o que existe. Com ele, o painel deixaria de ter cores e passaria a ter números.

## Para a segunda-feira
1. Pegue a última lista de riscos da sua equipe e escreva ao lado de cada linha quem a trouxe. Que trabalho não aparece?
2. Troque todo verde sem nome e sem data por cinza.
3. Escolha uma pessoa que ninguém convidou e faça uma pergunta só: "o que neste plano vai dar trabalho para você?".
4. Leia os seis pares em voz alta. Dá menos de dez minutos.
5. Escreva uma decisão que todos acham que outra pessoa tomou. Costuma haver uma.
