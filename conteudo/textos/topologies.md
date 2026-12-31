# ideia
## Quatro nomes para uma pergunta: quem precisa saber o quê
O Team Topologies descreve quatro tipos de time. A página oficial os define pelo papel que cumprem em relação a quem entrega ao público [@ttconceitos].

::: definicao Os quatro tipos, segundo os autores
**Alinhado ao fluxo:** segue uma parte do negócio, do pedido ao uso. **Habilitador:** ajuda um time alinhado a vencer um obstáculo e percebe o que lhe falta. **Subsistema complicado:** existe onde há matemática, cálculo ou técnica muito especializada. **Plataforma:** oferece um produto interno que acelera os alinhados [@ttconceitos].
:::

Os quatro não estão no mesmo plano. O primeiro existe por causa do público. Os outros três existem por causa do primeiro, cada um com uma resposta diferente para o mesmo problema: um time que atende o público precisa saber coisas demais. O habilitador **ensina** e passa ao time seguinte: no livro, o que dura semanas ou meses é a ajuda, e o time habilitador continua existindo [@skelton2019, cap. 5]. A plataforma **esconde** o que é comum. O subsistema complicado **separa** o que é raro. Martin Fowler aponta aí a contribuição do modelo: dividir uma empresa entre times de negócio e times de apoio é antigo; tratar a carga de quem atende o público como a razão da divisão é a ideia nova [@fowlertt].

A escolha do critério muda decisões. Uma plataforma pensada para padronizar ou cortar custo toma rumos diferentes de uma pensada para aliviar carga, observa o mesmo autor [@fowlertt]. A primeira tende a impor. A segunda precisa perguntar o que atrapalha. As duas podem ter o mesmo nome no organograma e as mesmas pessoas.

O nome merece um aviso. Em matemática, topologia estuda propriedades de formas e continuidade. Dois matemáticos e dois praticantes de métodos ágeis que estudaram a lei de Conway a partir do livro notam que a palavra ali tem um sentido solto, de desenho de ligações, diferente do conceito rigoroso [@matsutani2023, p. 2]. Nada do que o modelo recomenda depende da matemática do nome.

## O modelo diz como deveria ser, e a pesquisa descreve como é
Antes do livro de 2019, os mesmos autores mantinham um catálogo de arranjos entre desenvolvimento e operação, os *DevOps Topologies*, de 2013. Leonardo Leite comparou os dois com o que encontrou em campo, em sua tese de doutorado na Universidade de São Paulo. O livro sugere que os tipos vieram de observação, e lhe **falta um método científico**, diz a tese [@leitetese, p. 63]. O livro confirma a origem: as ideias vieram de consultoria, de treinamento e do retorno de clientes, e os autores avisam que não oferecem uma fórmula universal [@skelton2019, prefácio]. Boa parte dos casos é contada por quem participou deles.

A diferença de propósito importa mais do que a crítica. O livro apresenta como as coisas devem ser. A tese resume como elas são. Um arranjo comum, em que desenvolvimento e infraestrutura são departamentos separados que colaboram, fica fora dos quatro tipos porque os autores o desaconselham, diz a tese [@leitetese, p. 63]. O livro é menos duro do que isso: aceita times separados por especialidade em organizações de pouca maturidade técnica, contanto que colaborem de perto, enquanto elas aprendem [@skelton2019, cap. 4]. Quem usa o Team Topologies para **descrever** a própria empresa vai achar que boa parte dela está errada, quando talvez só não caiba no vocabulário.

| O que se observa | Nome no Team Topologies | Diferença que os estudos registram |
|---|---|---|
| Time que cuida de um produto de ponta a ponta | Alinhado ao fluxo | Pouca: a tese o chama de time de produto [@leitetese, p. 63] |
| Time que aconselha e fornece ferramentas, sem ser dono de serviço | Habilitador | O livro pede prazo para a ajuda; em campo, o prazo não apareceu [@leitetese, p. 63] |
| Time que oferece infraestrutura pronta para uso | Plataforma | No livro, o termo cobre mais serviços do que na tese [@leitetese, p. 63] |
| Time horizontal que empresta pessoas por um tempo | Não tem nome único | Visto em empresas multinacionais, ao lado de plataformas [@lopez2022, p. 6] |
| Departamentos separados que colaboram | Aceito só como passagem [@skelton2019, cap. 4] | Comum: 10 das 28 organizações sem transição [@leite2021, p. 10] |

Um detalhe dá força às duas palavras mais usadas. Segundo a tese, "time de plataforma" e "time habilitador" surgiram na fala das pessoas entrevistadas, sem influência do livro [@leitetese, p. 63]. A prática já existia. O livro lhe deu nome e recomendação.

## A palavra "carga" atravessa três pontes até chegar ao time
A justificativa do modelo é a **carga cognitiva**: um time só dá conta de certa quantidade de complexidade. A frase parece dispensar prova, e vem de uma teoria que falava de outra coisa.

A teoria da carga cognitiva nasceu do estudo de pessoas **aprendendo** a resolver problemas [@sweller1988; @helgesson2021, p. 9]. Ela parte de um limite da memória de trabalho, a parte da mente que segura informação por instantes. A **carga intrínseca** vem da própria tarefa. A **carga extrínseca** vem do ambiente ou do modo como a tarefa é apresentada. Uma terceira, chamada pertinente (*germane*), é o esforço que constrói conhecimento novo [@helgesson2021, p. 9].

Para sair dali e chegar a "o time de Exames domina cinco assuntos", o raciocínio atravessa três pontes.

```svg alt="Quatro caixas em escada: uma pessoa aprendendo, uma pessoa trabalhando, um time trabalhando e uma lista de assuntos. Três setas tracejadas ligam cada caixa à seguinte" legenda="Desça a escada. A evidência é forte em cima e rareia a cada degrau. As setas tracejadas são suposições que o modelo faz sem avisar."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><rect x="14" y="12" width="300" height="48" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="28" y="33" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Uma pessoa aprendendo</text><text x="28" y="51" fill="#a9b7c6" font-size="15" text-anchor="start">teoria testada em estudos</text><rect x="36" y="82" width="300" height="48" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="50" y="103" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Uma pessoa trabalhando</text><text x="50" y="121" fill="#a9b7c6" font-size="15" text-anchor="start">estudos no software, com sensores</text><rect x="58" y="152" width="300" height="48" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="72" y="173" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Um time trabalhando</text><text x="72" y="191" fill="#a9b7c6" font-size="15" text-anchor="start">teoria nova, medida em disputa</text><rect x="80" y="222" width="300" height="48" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="94" y="243" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Uma lista de assuntos</text><text x="94" y="261" fill="#a9b7c6" font-size="15" text-anchor="start">o que a aula conta</text><path d="M40 60V72" stroke="#a9b7c6" stroke-width="3" stroke-dasharray="4 3"/><path d="M34 72h12l-6 9z" fill="#a9b7c6"/><text x="56" y="76" fill="#facc15" font-size="15" text-anchor="start">do aprender ao trabalhar</text><path d="M62 130V142" stroke="#a9b7c6" stroke-width="3" stroke-dasharray="4 3"/><path d="M56 142h12l-6 9z" fill="#a9b7c6"/><text x="78" y="146" fill="#facc15" font-size="15" text-anchor="start">da pessoa ao time</text><path d="M84 200V212" stroke="#a9b7c6" stroke-width="3" stroke-dasharray="4 3"/><path d="M78 212h12l-6 9z" fill="#a9b7c6"/><text x="100" y="216" fill="#facc15" font-size="15" text-anchor="start">do esforço à contagem</text></svg>
```

**Do aprender ao trabalhar.** No ensino, o alívio da carga serve para a pessoa aprender. No trabalho, o objetivo é entregar. Tirar um assunto do time alivia hoje e pode impedir que ele aprenda o que precisaria amanhã.

**Da pessoa ao time.** Um time não tem uma memória de trabalho. Kirschner, Sweller e colegas trataram desse salto em 2018. Eles propõem que pessoas trabalhando juntas formam uma memória de trabalho **coletiva**, maior do que a de cada uma. Formá-la exige comunicação e coordenação, e isso tem preço. A colaboração compensa quando a tarefa é complexa o bastante para pagar o tempo e o esforço extras [@kirschner2018, tabela 2].

**Do esforço à contagem.** Contar assuntos supõe que todos pesam igual. Laudo e imagem pesam muito mais do que o horário da recepção, e a mesma tarefa pesa diferente para quem a faz há dez anos. O livro sabe disso. Ele separa os assuntos por dificuldade, recomenda que o mais difícil ocupe um time sozinho e manda acreditar na sensação do time quando houver dúvida. Admite também que não existe fórmula, e não apresenta estudo para os limites que sugere [@skelton2019, cap. 3].

A segunda ponte traz uma consequência que a versão popular do modelo costuma perder. O próprio livro a perde: nele, a capacidade do time é a soma das capacidades das pessoas [@skelton2019, cap. 1]. Se o time é uma memória maior com custo de conversa, então a carga depende também de **como** o time trabalha. Na proposta dos autores, papéis claros e experiência de trabalho em comum diminuem o custo; mais gente e conhecimentos muito desiguais o aumentam [@kirschner2018, tabela 2]. Dois times com a mesma lista de assuntos podem estar em situações opostas.

::: debate A teoria aguenta esse peso?
Mesmo na educação, ela é discutida. De Jong reuniu, em 2009, problemas de conceito, de método e de aplicação da teoria [@dejong2009]. Daniel Helgesson, que a levou para a engenharia de software em sua tese na Universidade de Lund, relata que os tipos de carga se sobrepõem e são difíceis de separar [@helgesson2021, p. 18]. Fora da compreensão de programas, ele achou pouca reflexão sobre carga cognitiva nessa área [@helgesson2021, p. 18].

A posição desta aula: a carga é uma **metáfora útil com uma teoria séria por perto**. Serve para fazer perguntas e perceber sobrecarga. Não serve para dizer que um time está em 87% da capacidade.
:::

## Uma mina de carvão já tinha feito a pergunta
Setenta anos antes do livro, a mesma questão apareceu debaixo da terra. Fábio de Biazzi Jr. conta a história em um artigo de 1994 na *Revista de Administração de Empresas*. No norte da Inglaterra, o carvão era tirado por duplas que se escolhiam, faziam o ciclo inteiro e conheciam bem a mina. A mecanização acabou com isso. Quarenta homens passaram a trabalhar em sete grupos especializados, distribuídos em três turnos, com salários diferentes para cada tarefa. A produtividade esperada não veio, e as faltas, as saídas e o adoecimento aumentaram [@biazzi1994, p. 30-31]. Foi esse caso que Eric Trist e Kenneth Bamforth analisaram em 1951 [@trist1951].

Pouco depois, os pesquisadores encontraram outra aldeia, com **as mesmas máquinas** e outra organização. Os quarenta homens se dividiam em subgrupos que faziam todas as tarefas, um turno começava de onde o anterior parou, todos ganhavam igual, e a supervisão era mínima. Quem tinha desenhado aquele arranjo eram os próprios mineiros [@biazzi1994, p. 31-32].

Daí saiu a ideia de **escolha organizacional**: a tecnologia não determina a divisão do trabalho. Ela convive com várias, com resultados humanos e econômicos diferentes. O time alinhado ao fluxo é parente direto do segundo grupo de mineiros: responde pelo ciclo inteiro, em vez de por uma etapa.

A comparação também mostra o que se perdeu no caminho. A escola que nasceu ali, chamada de sociotécnica, defendia que o arranjo fosse concebido **com** quem trabalha, e Trist falava em democracia no local de trabalho [@biazzi1994, p. 32 e 37]. O Team Topologies herdou o desenho do time e deu a caneta a outras mãos. O livro defende que lideranças técnicas participem da decisão [@skelton2019, cap. 2], que se pergunte ao time se a carga cabe [@skelton2019, cap. 3] e que os motivos sejam explicados a todos. Entre os passos para começar, não está o time desenhar a própria fronteira [@skelton2019, conclusão]. Se os quatro tipos chegam prontos da diretoria, a forma lembra a segunda aldeia, e o método lembra a primeira.

## Uma tradição vizinha pergunta pelo sistema de times
Enquanto a prática de software discutia tipos de time, a psicologia das organizações estudava **sistemas de vários times**: grupos com objetivos próprios que dependem uns dos outros para um objetivo maior. Luciano, DeChurch e Mathieu propuseram descrevê-los por dois traços. **Diferenciação** é o quanto os times são distintos e separados. **Dinamismo** é o quanto o sistema muda com o tempo. Os dois geram forças que reforçam as fronteiras entre times e atrapalham o conjunto, e pedem mecanismos de coordenação que compensem [@luciano2015].

Ponha as duas ideias lado a lado. O Team Topologies reduz a carga **aumentando** a diferenciação: cada tipo tem um papel, e os times se especializam. A teoria dos sistemas de times avisa o preço dessa escolha, que é fronteira mais forte. Uma empresa pode aliviar todos os times, um por um, e criar um conjunto em que ninguém se entende. O modelo responde a isso com os modos de interação, e por isso os autores insistem que usar só os tipos rende pouco [@ttconceitos].

## O que fica com as aulas vizinhas
- Por que a divisão das pessoas aparece no sistema é o assunto de [aula:conway].
- Colaborar, servir e facilitar, e quando cada relação acaba, estão em [aula:interacao].
- Como saber se uma plataforma já funciona, pela autonomia de quem usa, está em [aula:plataformatime].
- Onde passa a fronteira de um domínio é uma decisão sobre linguagem, em [aula:contexto2].

Aqui a pergunta é anterior a todas: **que assuntos este time carrega, e quem deveria carregá-los?**

# imagine
## A feira acerta na divisão e esconde quem manda na tomada
A imagem funciona porque cada pessoa da feira ajuda quem cozinha de um jeito. A organização deixa luz e água prontas. A nutricionista ensina e vai embora. A caldeira fica com quem sabe operá-la. São os três alívios: esconder, ensinar e separar.

Três coisas ficam de fora do desenho.

- **A organização também decide.** Quem controla o ponto de luz escolhe onde fica cada barraca, que aparelho pode ser ligado e quem entra na feira. Uma plataforma é um serviço e é também um poder.
- **A tomada pode não servir.** Uma barraca de sorvete precisa de mais energia do que a de pastel. Quando a tomada comum não atende, a barraca puxa um fio por conta própria, e com razão.
- **Quem nunca viu um fio fica dependente.** No dia em que a luz cai, ninguém nas barracas sabe por onde começar.

As três voltam adiante com nome e evidência.

# preveja
## O assunto que entra é o que ninguém conta
A pergunta da primeira passada pega muita gente em um ponto específico: a conta de 5 menos 3 dá 2, e a resposta é 3. O uso da plataforma é um assunto novo. Ele tem nome, documentação, mensagens de erro e um dia em que não funciona.

Existe um segundo esquecimento, maior. O time que constrói a plataforma também carrega assuntos, e entre eles estão os **três times que atende**. Refaça a conta da clínica com todo mundo dentro.

```svg alt="Quadrados por time. Hoje são 4, 5 e 4, total 13. Com a plataforma são 2, 3 e 2, e o time de plataforma tem 6: três de infraestrutura e três clientes internos. O total continua 13" legenda="Cada quadrado é um assunto. Compare os totais. Os times que atendem o público caem de 13 para 7. O time de plataforma nasce com 6, porque também precisa entender os três times que atende. A carga mudou de lugar."
<svg viewBox="0 0 400 362" font-family="system-ui"><rect width="400" height="362" fill="#0f1419"/><text x="14" y="24" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Hoje: 13 assuntos</text><text x="14" y="52" fill="#a9b7c6" font-size="15" text-anchor="start">Agenda</text><rect x="132" y="34" width="23" height="26" rx="4" fill="#6aaeff"/><rect x="160" y="34" width="23" height="26" rx="4" fill="#94a3b8"/><rect x="188" y="34" width="23" height="26" rx="4" fill="#94a3b8"/><rect x="216" y="34" width="23" height="26" rx="4" fill="#94a3b8"/><text x="14" y="84" fill="#a9b7c6" font-size="15" text-anchor="start">Exames</text><rect x="132" y="66" width="23" height="26" rx="4" fill="#6aaeff"/><rect x="160" y="66" width="23" height="26" rx="4" fill="#6aaeff"/><rect x="188" y="66" width="23" height="26" rx="4" fill="#94a3b8"/><rect x="216" y="66" width="23" height="26" rx="4" fill="#94a3b8"/><rect x="244" y="66" width="23" height="26" rx="4" fill="#94a3b8"/><text x="14" y="116" fill="#a9b7c6" font-size="15" text-anchor="start">Cobrança</text><rect x="132" y="98" width="23" height="26" rx="4" fill="#6aaeff"/><rect x="160" y="98" width="23" height="26" rx="4" fill="#94a3b8"/><rect x="188" y="98" width="23" height="26" rx="4" fill="#94a3b8"/><rect x="216" y="98" width="23" height="26" rx="4" fill="#94a3b8"/><path d="M14 138H386" stroke="#3b4652" stroke-width="2"/><text x="14" y="164" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Com plataforma: 7 + 6 = 13</text><text x="14" y="192" fill="#a9b7c6" font-size="15" text-anchor="start">Agenda</text><rect x="132" y="174" width="23" height="26" rx="4" fill="#6aaeff"/><rect x="160" y="174" width="23" height="26" rx="4" fill="#34d399"/><text x="14" y="224" fill="#a9b7c6" font-size="15" text-anchor="start">Exames</text><rect x="132" y="206" width="23" height="26" rx="4" fill="#6aaeff"/><rect x="160" y="206" width="23" height="26" rx="4" fill="#6aaeff"/><rect x="188" y="206" width="23" height="26" rx="4" fill="#34d399"/><text x="14" y="256" fill="#a9b7c6" font-size="15" text-anchor="start">Cobrança</text><rect x="132" y="238" width="23" height="26" rx="4" fill="#6aaeff"/><rect x="160" y="238" width="23" height="26" rx="4" fill="#34d399"/><text x="14" y="288" fill="#a9b7c6" font-size="15" text-anchor="start">Plataforma</text><rect x="132" y="270" width="23" height="26" rx="4" fill="#94a3b8"/><rect x="160" y="270" width="23" height="26" rx="4" fill="#94a3b8"/><rect x="188" y="270" width="23" height="26" rx="4" fill="#94a3b8"/><rect x="216" y="270" width="23" height="26" rx="4" fill="#c084fc"/><rect x="244" y="270" width="23" height="26" rx="4" fill="#c084fc"/><rect x="272" y="270" width="23" height="26" rx="4" fill="#c084fc"/><rect x="14" y="312" width="16" height="16" rx="3" fill="#6aaeff"/><text x="36" y="325" fill="#a9b7c6" font-size="15" text-anchor="start">do serviço</text><rect x="204" y="312" width="16" height="16" rx="3" fill="#94a3b8"/><text x="226" y="325" fill="#a9b7c6" font-size="15" text-anchor="start">infraestrutura</text><rect x="14" y="336" width="16" height="16" rx="3" fill="#34d399"/><text x="36" y="349" fill="#a9b7c6" font-size="15" text-anchor="start">usar a plataforma</text><rect x="204" y="336" width="16" height="16" rx="3" fill="#c084fc"/><text x="226" y="349" fill="#a9b7c6" font-size="15" text-anchor="start">cliente interno</text></svg>
```

O total não caiu. Nesta contagem grosseira, a Vale Azul troca 13 assuntos por 13. O ganho é outro: os times que atendem o público ficam com 7, e o que era repetido passa a ser feito uma vez. Pode valer muito a pena. Só não é a eliminação de trabalho que a apresentação costuma prometer.

## Mais gente parece resolver, e o preço cresce sem que ninguém note
Uma alternativa à plataforma é aumentar os times. Quem decide isso tende a errar para o mesmo lado.

Staats, Milkman e Fox pediram a times de duas e de quatro pessoas que montassem o mesmo modelo de blocos. Os times de quatro gastaram **54% mais** minutos de trabalho, somando o tempo de todas as pessoas. Outras pessoas, pagas para participar, estimaram o esforço de cada tamanho. Em 84% dos casos, o aumento estimado ficou abaixo do real [@staats2012, p. 135-136]. Quem montou os blocos também tinha feito a sua estimativa antes, e 75% erraram para o mesmo lado [@staats2012, p. 137].

Fora do laboratório, em 1.118 projetos de uma empresa de software, times maiores vieram com mais otimismo na estimativa: um desvio padrão a mais no tamanho correspondeu a 3,5% a mais de otimismo [@staats2012, p. 138-139]. É um efeito pequeno e persistente. Os autores o chamam de falácia do aumento do time. A explicação que propõem é reconhecível: ao imaginar um time maior, pensamos nas mãos a mais e damos pouco peso à conversa a mais.

## "Com plataforma, as entregas aceleram"
Esta previsão é a mais cara de errar. A pesquisa anual DORA de 2024 comparou pessoas que usam uma plataforma interna com pessoas que não usam. As que usam relataram produtividade individual 8% maior e times com desempenho 10% melhor. No mesmo levantamento, a vazão de entregas foi 8% **menor**, e a estabilidade das mudanças, 14% **menor** [@dora2024, p. 49].

Os próprios autores se disseram surpresos. Vamos abrir esse resultado mais adiante. Por enquanto, guarde a forma do erro: sentir-se melhor, entregar mais e entregar sem falhas são três coisas, e uma plataforma pode mexer em cada uma para um lado.

# rodar
## Quando a conta da plataforma fecha
Contar assuntos dá uma primeira ideia. Para decidir, troque assunto por hora. Suponha, com números inventados, que cada time da clínica gaste 200 horas por mês com servidor, segurança e publicação. Usar a plataforma custa 40 horas por mês a cada time. Manter a plataforma custa 450 horas, perto de três pessoas. Cada time que usa economiza $200 - 40 = 160$ horas. O saldo é essa economia, somada em todos os times, menos as 450.

| Times que usam | Conta | Sobra por mês |
|---|---|---|
| 1 | $160 - 450$ | menos 290 horas |
| 2 | $320 - 450$ | menos 130 horas |
| 3 | $480 - 450$ | mais 30 horas |
| 4 | $640 - 450$ | mais 190 horas |
| 5 | $800 - 450$ | mais 350 horas |
| 6 | $960 - 450$ | mais 510 horas |

Com um ou dois times, a clínica perde horas. Com três, ganha uma folga pequena. Daí em diante, cada time novo soma 160 horas. A regra de bolso da primeira passada, "três times ou mais", vale enquanto os números se parecerem com estes.

Falta ver o que mais pesa. Refaça a conta mudando só o custo de aprender e usar.

| Aprender e usar, por time | Economia de cada time | Times para a conta fechar no positivo |
|---|---|---|
| 25 horas | 175 horas | 3 |
| 40 horas | 160 horas | 3 |
| 80 horas | 120 horas | 4 |
| 160 horas | 40 horas | 12 |

Se aprender e usar a plataforma custar 80 horas em vez de 40, são precisos quatro times. Se custar 160, são precisos doze. A plataforma pode ser excelente por dentro e fracassar porque é difícil de usar. Uma hora poupada **a cada time** vale mais do que uma hora poupada na manutenção, e a diferença cresce com o número de times.

Falta a pergunta que a diretoria vai fazer: quando o investimento volta? Suponha que três pessoas construam a plataforma por seis meses, a 150 horas por mês cada uma. São $3 \cdot 150 \cdot 6 = 2{.}700$ horas antes da primeira publicação sem ajuda. Divida pela folga mensal da tabela.

| Times que usam | Folga por mês | Meses para recuperar as 2.700 horas |
|---|---|---|
| 3 | 30 horas | 90 |
| 4 | 190 horas | 14 |
| 5 | 350 horas | 8 |
| 6 | 510 horas | 5 |

Com três times, a conta fecha no papel e volta em sete anos e meio, prazo em que a tecnologia já mudou. A diferença entre três e quatro times é a diferença entre um mau investimento e um razoável. Há duas saídas para a clínica: construir **menos**, começando por um item que se entrega em semanas, ou comprar pronto. A decisão da primeira passada, de começar por publicação e segurança com três pessoas, só se sustenta se o primeiro uso chegar bem antes dos seis meses, ou se o objetivo declarado for aliviar quem atende, e não economizar horas.

::: teorema Na contagem de assuntos, quando o total cai de verdade
Suponha $n$ times que repetem $k$ assuntos comuns. Uma plataforma tira esses assuntos de cada um e lhes acrescenta um, o uso da plataforma. O time de plataforma carrega os $k$ assuntos e mais um por time atendido. O total da organização diminui se, e somente se, $(n-1)(k-2) > 2$.
:::

::: demonstracao Contando antes e depois
Antes, os assuntos comuns somam $nk$. Depois, somam $n$ (o uso, em cada time) mais $k$ (na plataforma) mais $n$ (um por cliente interno), isto é, $2n + k$. O total diminui quando $nk > 2n + k$.

Como $(n-1)(k-2) = nk - 2n - k + 2$, a condição $nk - 2n - k > 0$ é o mesmo que $(n-1)(k-2) > 2$.
:::

Leia o resultado com exemplos. Com dois assuntos em comum, o lado esquerdo é zero, e não há número de times que faça o **total** cair. Com três assuntos, são precisos quatro times, porque com três o lado esquerdo vale exatamente 2, o empate da clínica. Com cinco assuntos, dois times já bastam. A conta favorece plataformas que escondem **muita** coisa de uma vez, e desconfia das que embrulham uma ferramenta só.

::: limite Total menor não é o único motivo
Uma empresa pode aceitar o empate, ou até um total maior, para que o time que atende o público pense no público. A clínica fez isso. A decisão é boa se for dita assim. Vira problema quando o plano promete economizar três pessoas.
:::

## A fila explica por que um time central decepciona, e por que às vezes surpreende
A primeira passada recusou "um time central que publica para todos", porque cada mudança esperaria na mesma fila. A teoria das filas tem algo a acrescentar, e parte dela vai contra a intuição.

Suponha 4,8 pedidos por dia ao todo, e que uma pessoa resolva 2 por dia, em média. Chegadas e durações variam ao acaso. Queremos o tempo médio até o pedido ficar pronto, contando a espera.

Com uma pessoa atendendo, a conta cabe em uma linha: divida 1 pela folga, que é o que ela consegue resolver menos o que chega. Se chegam 1,6 pedidos por dia a quem resolve 2, a folga é 0,4, e o tempo é $1/0{,}4 = 2{,}5$ dias. Com várias pessoas na mesma fila, a conta é mais longa e usa a fórmula de Erlang. Os resultados estão prontos nas tabelas.

| Arranjo | Pedidos por dia para cada grupo | Tempo até ficar pronto |
|---|---|---|
| Uma pessoa especialista em cada time | 1,6 para uma pessoa | 2,50 dias |
| As três juntas em um time central | 4,8 para três pessoas | 1,04 dia |

Agora suponha que a plataforma comece a existir, e que uma parte dos pedidos se resolva sem ajuda. O resto continua indo para quem ficou atendendo.

| Resolvidos sem ajuda | Pedidos que sobram por dia | Uma pessoa atende | Duas pessoas atendem |
|---|---|---|---|
| 40% | 2,88 | a fila cresce sem limite | 1,04 dia |
| 60% | 1,92 | 12,50 dias | 0,65 dia |
| 70% | 1,44 | 1,79 dia | 0,57 dia |
| 80% | 0,96 | 0,96 dia | 0,53 dia |

Compare as duas linhas da primeira tabela. Com uma pessoa especialista **dentro** de cada time, o pedido leva 2,5 dias. Com as três juntas, leva perto de 1 dia. Mesmo trabalho, mesmas pessoas. Juntas, ninguém fica parado enquanto há fila ao lado. Quem recusa todo time central "porque vira fila" está ignorando a vantagem de juntar capacidade, a mesma que [aula:little] ajuda a medir.

Então por que tanta gente se queixa do time central? O modelo supõe que as três pessoas são intercambiáveis, que o pedido chega completo e que ninguém fura a fila. Na prática, o pedido volta com perguntas, porque quem publica não conhece o serviço. Um dia e meio de idas e vindas apaga a vantagem inteira.

Agora leia a segunda tabela, que mostra a plataforma sendo construída. Alguém precisa parar de atender para construir. Com 40% dos pedidos resolvidos sem ajuda, deixar **uma** pessoa atendendo faz a fila crescer sem limite, porque chegam 2,88 pedidos por dia a quem resolve 2. Com 60%, a folga é de 0,08 pedido por dia, e o tempo é de $1/0{,}08 = 12{,}5$ dias, doze vezes o do time central. Só a partir de 70% a operação respira.

É o vale que uma plataforma atravessa, muitas vezes sem ter avisado ninguém. Duas saídas aparecem na conta: manter duas pessoas atendendo até a parte sem ajuda passar de 70%, ou começar pelo pedido mais frequente, que leva a essa parte mais depressa. A segunda combina com o que os autores chamam de **plataforma mínima viável**, a que oferece só o necessário, sem complexidade sobrando [@ttconceitos].

::: limite O que a fila não vê
O modelo usa chegadas e durações aleatórias de um tipo específico, sem horário de pico e sem pedidos urgentes. Ele serve para comparar arranjos e achar o ponto perigoso. Os 12,5 dias não são uma previsão para a sua empresa.
:::

# linhas
## O texto oficial, lido devagar
A página de conceitos do modelo traz nove princípios e seis padrões, e foi lida para esta aula em 26 de dezembro de 2026 [@ttconceitos]. Quatro trechos merecem atenção, porque é neles que as adoções tropeçam.

**"Não é um método para fazer organograma."** Os autores dizem que quem quer desenhar o organograma deve procurar outros métodos. O modelo serviria para enxergar onde o trabalho emperra e, com isso, desenhar o conjunto de times. Quem começa pelo quadro com quatro cores inverte a ordem. O texto pede que se comece pelo emperro.

**"Só há quatro tipos."** O texto recomenda não inventar outros e diz que híbridos acabam em desastre. Não traz dado para isso. A frase é a experiência de consultores, e deve ser lida como tal.

**"Os times ficam juntos."** Estabilidade é um princípio. Ao mesmo tempo, as fronteiras são flexíveis e mudam sempre. As duas coisas cabem juntas quando se mantém o **grupo de pessoas** e se troca o **assunto** que ele cuida. Muita reorganização faz o oposto: mantém os nomes dos assuntos e embaralha as pessoas.

**"Usar só uma parte rende pouco."** Os tipos sem os modos de interação, por exemplo. A frase protege o modelo de uma crítica, porque todo fracasso pode ser atribuído a uma adoção incompleta. Guarde-a, e pergunte sempre o que contaria como fracasso de uma adoção completa.

Vale dizer também quem fala. O mesmo site vende cursos, oficinas e certificação do modelo [@ttconceitos]. Isso não torna o conteúdo falso. Torna mais necessário procurar quem o testou sem vendê-lo. Do livro, lemos a primeira edição, de 2019; a segunda saiu em setembro de 2025, e a página oficial diz que ela trata a plataforma como um **agrupamento** de times [@skelton2019].

## Três perguntas de sim ou não produzem oito respostas
O desafio da primeira passada classifica com três perguntas: ensina por um prazo? Oferece produto interno? Tem saber raro? Três perguntas de sim ou não têm $2^3 = 8$ combinações, e o modelo tem quatro nomes.

| Quantos "sim" | Combinações | O que fazer |
|---|---|---|
| Nenhum | 1 | Alinhado ao fluxo |
| Um | 3 | Habilitador, plataforma ou subsistema complicado |
| Dois | 3 | Conversar: pode haver dois trabalhos em um time |
| Três | 1 | Quase certamente um time que faz o que ninguém mais quis |

Metade das combinações não tem nome. A ordem das perguntas resolve o empate no papel, e o resolve por decreto: a mesma equipe muda de tipo se você inverter a ordem. Por isso o valor do exercício está nas linhas de baixo da tabela. Um time de segurança que oferece uma ferramenta **e** ensina outros times **e** tem saber raro existe em muita empresa. Classificá-lo como "plataforma" não o alivia. Perguntar qual dos três trabalhos ele largaria alivia.

## Todo time tem uma porta, escrita ou não
Entre os conceitos do livro há um pouco citado que resolve muita coisa sem mexer em estrutura: a **interface do time** (*team API*). O nome vem da programação e cobre tudo o que os outros precisam saber para lidar com aquele time, como nível de serviço, tolerância a erro e documentação [@alves2023, p. 5].

Um time sem essa ficha tem uma interface do mesmo jeito. Ela mora na cabeça de quem o conhece há anos, e é desigual: quem é amigo do Raul consegue em uma hora o que outra pessoa espera uma semana. Escrever a porta é também uma medida de justiça.

::: exemplo A ficha do time de Publicação e segurança
**Cuidamos de:** publicar mudanças e guardar senhas de sistema. **Não cuidamos de:** testes do seu serviço. **Como usar sem falar conosco:** página "Publicar", com três exemplos. **Quando falar conosco:** a publicação falhou duas vezes, ou envolve dado de saúde. **Onde:** canal aberto, com resposta no mesmo turno. **O que vamos mudar neste mês:** o modelo de aprovação. **Quem usa hoje:** Agenda, Exames e Cobrança.
:::

O campo "não cuidamos de" é o mais valioso, porque é nele que os assuntos órfãos aparecem. Se três fichas dizem "não cuidamos dos testes" e nenhuma diz "cuidamos", a clínica achou um buraco antes que uma pessoa atendida o achasse. A ideia conversa com a pesquisa de campo citada em [aula:conway], em que quem usava uma interface não sabia com quem falar quando ela falhava.

## O que 37 entrevistas mostram sobre plataformas
O estudo mais citável sobre times de plataforma é brasileiro. Leite, Pinto, Kon e Meirelles entrevistaram 37 profissionais, 21 deles em times no Brasil, e classificaram a estrutura de cada caso [@leite2021, p. 4]. Para cada um, perguntaram com que frequência a organização publicava, quanto tempo uma mudança levava e em quanto tempo se recuperava de uma falha.

```svg alt="Círculos por estrutura. Departamentos separados, 0 de 7. DevOps clássico, 3 de 10. Time multifuncional, 1 de 7. Time de plataforma, 4 de 4" legenda="Cada círculo é uma entrevista, fora as nove organizações em transição. A última linha está toda cheia, e tem quatro círculos. É um padrão que chama atenção e uma amostra pequena demais para fechar a questão. Dados de Leite e colegas."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><text x="14" y="24" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Quantas tinham entrega de alto desempenho?</text><text x="14" y="52" fill="#e6edf3" font-size="15" text-anchor="start">Departamentos separados</text><circle cx="26" cy="72" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="54" cy="72" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="82" cy="72" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="110" cy="72" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="138" cy="72" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="166" cy="72" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="194" cy="72" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="386" y="78" fill="#e6edf3" font-size="15" text-anchor="end" font-weight="700">0/7</text><text x="14" y="108" fill="#e6edf3" font-size="15" text-anchor="start">DevOps clássico</text><circle cx="26" cy="128" r="10" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="54" cy="128" r="10" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="82" cy="128" r="10" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="110" cy="128" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="138" cy="128" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="166" cy="128" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="194" cy="128" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="222" cy="128" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="250" cy="128" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="278" cy="128" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="386" y="134" fill="#e6edf3" font-size="15" text-anchor="end" font-weight="700">3/10</text><text x="14" y="164" fill="#e6edf3" font-size="15" text-anchor="start">Time multifuncional</text><circle cx="26" cy="184" r="10" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="54" cy="184" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="82" cy="184" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="110" cy="184" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="138" cy="184" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="166" cy="184" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="194" cy="184" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="386" y="190" fill="#e6edf3" font-size="15" text-anchor="end" font-weight="700">1/7</text><text x="14" y="220" fill="#e6edf3" font-size="15" text-anchor="start">Time de plataforma</text><circle cx="26" cy="240" r="10" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="54" cy="240" r="10" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="82" cy="240" r="10" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="110" cy="240" r="10" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><text x="386" y="246" fill="#e6edf3" font-size="15" text-anchor="end" font-weight="700">4/4</text><circle cx="26" cy="284" r="8" fill="#34d399"/><text x="42" y="289" fill="#a9b7c6" font-size="15" text-anchor="start">alto desempenho</text><circle cx="206" cy="284" r="8" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="222" y="289" fill="#a9b7c6" font-size="15" text-anchor="start">outros</text></svg>
```

O desenho separa as 28 organizações sem transição em curso [@leite2021, p. 10]. As quatro que tinham adotado por inteiro o time de plataforma eram de alto desempenho. Nenhuma outra estrutura chegou perto.

Quanto isso prova? Dá para fazer uma conta e dá para recusá-la. A conta: se cada organização com plataforma tivesse chance $p$ de ir bem, ver quatro acertos em quatro ainda é compatível, com 95% de confiança, com qualquer $p$ acima de 40%. Quatro casos perfeitos não garantem nem cara ou coroa. A recusa é dos próprios autores: as entrevistas não foram sorteadas, o objetivo era construir uma classificação, e discutir a amostra em termos estatísticos seria impróprio [@leite2021, p. 16].

Há também uma explicação concorrente que está nos dados. Nenhuma das organizações com time de plataforma tinha menos de 200 pessoas [@leite2021, p. 12]. Quem consegue dedicar um time a isso já tem dinheiro, gente e escala. A plataforma pode ser causa do bom desempenho, sinal dele, ou as duas coisas.

Um grupo espanhol chegou a uma foto parecida por outro ângulo. Em 31 empresas multinacionais, López-Fernández e colegas ordenaram as estruturas de times da menos à mais integrada. Quanto mais integrada, menor o tempo entre decidir uma mudança e publicá-la, com correlação de $-0{,}505$. A relação com a frequência de publicação não passou do teste estatístico [@lopez2022, p. 13]. O autor da correlação foi quem classificou os patamares, e empresas maduras costumam ser maduras em várias coisas ao mesmo tempo.

## A segunda rodada achou o preço
A tese de Leite continuou a pesquisa até 68 entrevistas, agora perguntando **por que** cada empresa escolhia uma estrutura e o que vinha depois. É a parte mais útil para quem vai decidir, e a menos citada. Sobre o arranjo com plataforma, que a tese passou a chamar de departamentos mediados por interface, várias pessoas relataram as mesmas coisas [@leitetese, p. 78].

| Relato recorrente | Em quantas entrevistas |
|---|---|
| Surgiu porque a infraestrutura era o gargalo das entregas | 8 |
| Só em empresa média ou grande | 8 |
| Pede investimento antes de dar retorno | 4 |
| Permite crescer em times sem crescer igual em infraestrutura | 4 |
| Manter a plataforma custa caro, mesmo com software livre | 3 |
| Quem desenvolve deixa de aprender a base de infraestrutura | 3 |
| Vira mágica: as pessoas confiam demais, e culpam a plataforma por erro da própria aplicação | 3 |

As três últimas linhas são o reverso da carga aliviada. O que o time deixou de carregar, deixou também de entender. A tese comenta que a perda de conhecimento pode não prejudicar a empresa, e prejudica a **carreira** de quem trabalha nela [@leitetese, p. 80]. Um dos poucos remédios que apareceu mais de uma vez foi decidir, de propósito, quanto do interior da plataforma fica à vista [@leitetese, p. 78].

::: limite Contagem de relatos não é frequência
"Em 3 entrevistas" quer dizer que três pessoas tocaram no assunto por conta própria. Não quer dizer que ele acontece em 3 de 68 empresas. Numa pesquisa desse tipo, o número indica que o relato se repetiu, e não o tamanho do problema.
:::

## As alternativas também têm preço, e ele foi anotado
Comparar a plataforma só com o ideal seria injusto. A mesma tese registrou o que as pessoas contaram dos outros três arranjos, e a tabela serve de lista de verificação para quem está em cada um [@leitetese, p. 76-77].

| Arranjo | Quando aparece | O que cobra |
|---|---|---|
| Departamentos separados | É o ponto de partida mais comum das mudanças [@leite2021, p. 13] | Quem desenvolve depende da operação (5 relatos), com filas e atrasos (4) e troca de culpas (3) |
| Departamentos que colaboram | Empresa menor, com gente de infraestrutura suficiente para acompanhar os times (5) | Operação sobrecarregada (5), papéis borrados que geram desconforto (4), e a fila às vezes continua (3) |
| Um departamento só | Empresa nova e pequena, com nuvem (10) | Falta de padrão entre times, com esforço repetido (9), custo de pessoal mais alto (3), dificuldade de aplicar regras da casa (4) |

A segunda linha explica por que tantas empresas pulam da colaboração para a plataforma. Colaborar pede uma proporção de pessoas de infraestrutura que cresce junto com os times. Quando a empresa dobra e a infraestrutura não, a colaboração vira sobrecarga. A plataforma é, entre outras coisas, um jeito de crescer com **poucas** pessoas de infraestrutura. Dito assim, fica claro para quem ela é um alívio e para quem é mais uma cobrança.

A pesquisa voltou aos participantes para saber se se reconheciam nos achados. Responderam 39 das 75 pessoas procuradas. Das opiniões dadas sobre cada relato, 65% foram favoráveis e 15% contrárias [@leitetese, p. 79]. É concordância razoável entre quem falou, e não uma medida de quantas empresas são assim.

## Tamanho do time: quatro estudos, quatro respostas
O modelo pede times pequenos e duradouros. A pesquisa sobre tamanho é antiga e discordante, e vale ver o porquê.

| Estudo | Amostra | Resultado |
|---|---|---|
| Wheelan, 2009 | 329 grupos de trabalho nos Estados Unidos | De 3 a 8 pessoas, mais produtivos que os de 9 ou mais [@wheelan2009] |
| Stewart, 2006 | Metanálise com 93 estudos | Times de projeto e de gestão vão um pouco **melhor** com mais gente [@stewart2006] |
| Mao e colegas, 2016 | 47 times de 1 a 32 pessoas, em laboratório na internet | Times maiores produziram mais no total, com menos esforço por pessoa [@mao2016, p. 12-14] |
| Staats e colegas, 2012 | Experimentos com blocos e 1.118 projetos de software | Times maiores gastam mais horas, e quem planeja subestima isso [@staats2012] |

O estudo de Mao ajuda a desfazer o nó. As pessoas nos maiores times se esforçaram cerca de 30% menos do que as que trabalhavam sozinhas. Mesmo assim, os times de 16 ou mais superaram, em qualidade, a soma do mesmo número de pessoas isoladas, porque corrigiam os erros umas das outras [@mao2016, p. 14 e 17]. A tarefa era marcar em um mapa informações de um desastre, o que se divide bem, e durou uma hora.

As respostas mudam com a tarefa e com a pergunta. "Quem produz mais por pessoa?" favorece os pequenos. "Quem produz mais no total?" favorece os grandes, até a conversa custar mais do que rende. Não há número mágico nesses quatro estudos. Há uma pergunta melhor do que "quantos?": **as pessoas deste time ainda sabem o que as outras estão fazendo?**

## Manter o time junto é o conselho mais bem apoiado
Entre os princípios do modelo, "mantenha os times juntos" tem o melhor lastro. Robert Huckman, Bradley Staats e David Upton examinaram 1.004 projetos de uma empresa de software na Índia, com 11.376 pessoas. Mediram quantas vezes cada par do time já tinha trabalhado junto nos três anos anteriores. Um aumento de 50% nessa familiaridade veio acompanhado de 19% menos defeitos e 30% menos desvio de orçamento. A familiaridade previu melhor do que a experiência individual [@huckman2013, p. 28].

Faraj e Sproull tinham encontrado uma peça desse mecanismo em 69 times de software: ter especialistas no time ajuda pouco se as pessoas não sabem **quem sabe o quê** e quando chamar cada uma. A coordenação do conhecimento se relacionou fortemente ao desempenho, para além da presença dele [@faraj2000]. Isso se constrói com tempo, e uma reorganização o apaga.

Os dois estudos são correlacionais, e uma empresa pode manter juntos justamente os times que vão bem. Ainda assim, os números põem um preço em algo que as planilhas de reorganização tratam como grátis. Antes de mover alguém para montar os quatro tipos, conte quantas duplas experientes serão desfeitas.

## Quando não dá para manter o time, o andaime ajuda
O conselho de manter as pessoas juntas tem um rival sério, vindo da medicina. Um pronto-socorro funciona dia e noite, com turnos que se cruzam. Ali, o time estável é impossível.

Melissa Valentine e Amy Edmondson estudaram a reforma de um pronto-socorro nos Estados Unidos. Antes, qualquer pessoa da enfermagem podia trabalhar com qualquer pessoa da medicina, e ninguém respondia pelo andamento de cada paciente. Depois, o espaço foi dividido em quatro postos. Cada posto tinha um conjunto fixo de **papéis**: uma pessoa médica responsável, uma ou duas em residência e três da enfermagem. As pessoas eram sorteadas para um posto no início do turno, e o posto respondia pela sua própria fila [@valentine2015; @hbsandaime].

As autoras chamam isso de **andaime de time**: a estrutura fica, e as pessoas passam por ela. O tempo de permanência das pessoas atendidas caiu 40% [@hbsandaime]. Em cinco horas, um posto podia trocar de gente por inteiro e continuar funcionando como time.

Os cuidados com o número vêm da própria pesquisadora. O hospital ia pior do que os semelhantes antes da reforma, então tinha mais a ganhar. Em outros quatro hospitais, o resultado foi menor, e um deles tinha criado os postos **sem** lhes dar a responsabilidade pela fila. Surgiu também um efeito novo: a rivalidade entre postos, em que ninguém ajudava o vizinho atolado [@hbsandaime].

Junte com a familiaridade medida na empresa indiana e aparece uma regra mais fina do que "mantenha os times". Se puder manter as pessoas, mantenha. Se não puder, por turno, contrato ou saída frequente, mantenha **papéis, fronteira e responsabilidade**. O que não funciona é trocar as pessoas e a responsabilidade ao mesmo tempo, e esse é o risco de uma reorganização decidida só no organograma.

Existe até um argumento contra a estabilidade longa. Biazzi observa que um grupo mantido por muito tempo tende a cristalizar as suas relações, às custas da tarefa e da adaptação [@biazzi1994, p. 33]. Nenhum dos estudos citados aqui diz qual é o tempo certo.

## Autonomia ajuda, com um "depende" em cada estudo
A promessa do time alinhado é decidir sozinho. A metanálise de Stewart associa mais autonomia a melhor desempenho, com efeito que varia conforme o tipo de trabalho [@stewart2006]. Uma revisão sistemática sobre times que se gerem sozinhos, de Magpili e Pazos, registra resultados inconsistentes e procura as condições em que funcionam [@magpili2017].

Vale olhar de perto o que "autônomo" quer dizer em uma empresa grande. Moe, Šmite, Paasivaara e Lassenius examinaram dois projetos de software de telecomunicações, usando a classificação de Richard Hackman, que separa quem executa, quem acompanha, quem desenha o time e quem define a direção. Os times eram autônomos **em parte**. Nos dois casos, a necessidade de alinhamento limitava as escolhas. Em um deles, chefias definiam processos obrigatórios, listas de verificação e reuniões. No outro, uma comunidade com todos os times e especialistas, sem chefias, tomava as decisões comuns [@moe2021, resumo e seção 4].

O grupo espanhol encontrou o mesmo limite por outro lado. Entre as 31 empresas, poucas tinham times capazes de publicar sem pedir licença a ninguém. O comum era o time cuidar de quase tudo e depender de uma aprovação de fora, da área de negócio, de qualidade ou de segurança, para entrar em produção [@lopez2022, p. 7]. "Alinhado ao fluxo" descreve um destino. O ponto de partida costuma ser um time que faz 90% do caminho e espera na porta.

Entre os dois projetos de telecomunicações, a diferença não estava em quanto cada time podia decidir sozinho, e sim em **quem participava** das decisões que ninguém pode tomar sozinho. O Team Topologies trata muito da primeira questão. A segunda fica para o fórum de decisões, em [aula:board].

Um dado brasileiro mostra como a medida muda a conclusão. Ingrid Lagatta, na Universidade de Brasília, ouviu 220 pessoas de times em quatro organizações, três delas públicas. Procurou o que previa o desempenho do time, na avaliação das próprias pessoas. A qualidade da **comunicação** respondeu por 13,4% da variação, e o desenho do trabalho, por 6,6%. A autonomia, medida sozinha, não teve relação significativa. O apoio dos colegas e o retorno sobre o trabalho tiveram [@lagatta2020, p. x e 74].

O estudo é de um momento só, com respostas dadas pelas mesmas pessoas às duas perguntas, e nem todas trabalham com software. Mesmo assim, ele cabe como aviso na porta da sala onde se desenha a autonomia: tirar dependências de um time sem lhe dar apoio e retorno pode deixá-lo **sozinho**, que é outra coisa.

## Medir a carga sem inventar um termômetro
Se a carga justifica o desenho, como medi-la? Funke e colegas revisaram as medidas de carga de trabalho de **times** e encontraram o problema de sempre: na maioria das vezes, usa-se um questionário individual e tira-se a média, supondo que ele vale para o grupo. A pesquisa sugere que esse atalho perde o que pesa no time como time [@funke2011].

::: exemplo A média esconde a pessoa
Dois times de quatro pessoas respondem, de 0 a 10, quanto o trabalho exige. Time A: 6, 6, 6, 6. Time B: 2, 3, 9, 10. A média é 6 nos dois. No time B, duas pessoas estão perto do limite, e uma delas é a única que sabe publicar. Nenhum dos dois números, 6 e 6, avisa. Os dados são inventados.
:::

Helgesson oferece uma alternativa mais modesta e mais útil: em vez de um número, uma lista de **lugares** de onde a carga vem. A partir de três estudos com desenvolvedores, ele propõe oito [@helgesson2021, p. 18]: a tarefa em si, o ambiente, a informação, a ferramenta, a comunicação, a estrutura, as interrupções e o tempo, isto é, reconstruir o que aconteceu antes.

Sobre as interrupções há um experimento curioso. Gloria Mark e colegas puseram 48 pessoas para responder mensagens em um escritório simulado, com e sem interrupções. As interrompidas terminaram a tarefa **mais depressa**, descontado o tempo da interrupção, e sem mais erros. O preço apareceu em outro lugar: mais estresse, frustração, esforço e pressão de tempo [@mark2008, p. 1 e 3]. Era uma tarefa de cerca de vinte minutos, com estudantes, em laboratório.

Pense no que isso faz com os seus indicadores. Um time muito interrompido pode **entregar no prazo** e se desgastar. A vazão não avisa. Quem quiser saber da carga precisa perguntar por ela.

Repare que só o primeiro é o "assunto" que a clínica contou. Uma plataforma atua sobre ferramenta e informação. Se a carga de Exames vem de interrupções da recepção, a plataforma pode ser perfeita e o time seguirá esgotado. A lista muda a primeira pergunta de "quantos assuntos vocês têm?" para "**de onde vem o peso?**".

# quebre
## O paradoxo de 2024: pessoas mais produtivas, entregas mais lentas
O relatório DORA de 2024 é a maior fonte recente sobre plataformas internas, e o seu capítulo sobre o tema é honesto com o que não entendeu [@dora2024, p. 49-55].

```svg alt="Barras a partir de uma linha central. Para a direita: produtividade da pessoa, mais 8 por cento; desempenho do time, mais 10; desempenho da empresa, mais 6. Para a esquerda: vazão, menos 8; estabilidade, menos 14" legenda="Para a direita, o que as pessoas relataram melhor. Para a esquerda, o que piorou. As pessoas se sentem mais produtivas e as entregas saem em menor quantidade e com mais falhas. Dados do relatório DORA de 2024, que é uma pesquisa de opinião."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="14" y="24" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Com plataforma, comparado a sem</text><path d="M258 38V252" stroke="#a9b7c6" stroke-width="2"/><rect x="258.0" y="46" width="57.6" height="28" rx="4" fill="#34d399"/><text x="323.6" y="66" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">+8%</text><text x="14" y="66" fill="#a9b7c6" font-size="15" text-anchor="start">produtividade da pessoa</text><rect x="258.0" y="88" width="72.0" height="28" rx="4" fill="#34d399"/><text x="338.0" y="108" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">+10%</text><text x="14" y="108" fill="#a9b7c6" font-size="15" text-anchor="start">desempenho do time</text><rect x="258.0" y="130" width="43.2" height="28" rx="4" fill="#34d399"/><text x="309.2" y="150" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">+6%</text><text x="14" y="150" fill="#a9b7c6" font-size="15" text-anchor="start">desempenho da empresa</text><rect x="200.4" y="172" width="57.6" height="28" rx="4" fill="#fb8b8b"/><text x="192.4" y="192" fill="#e6edf3" font-size="15" text-anchor="end" font-weight="700">−8%</text><text x="268" y="192" fill="#a9b7c6" font-size="15" text-anchor="start">vazão de entrega</text><rect x="157.2" y="214" width="100.8" height="28" rx="4" fill="#fb8b8b"/><text x="149.2" y="234" fill="#e6edf3" font-size="15" text-anchor="end" font-weight="700">−14%</text><text x="268" y="234" fill="#a9b7c6" font-size="15" text-anchor="start">estabilidade</text></svg>
```

O que mais ele diz, e quase não se cita:

- **89%** das pessoas disseram usar uma plataforma interna, com uma definição que o relatório chama de bem ampla. Comparam-se 89% com os 11% restantes, que podem ser diferentes em muita coisa [@dora2024, p. 50].
- Quem consegue fazer o trabalho **sem depender de um time de apoio** relatou 5% a mais de produtividade [@dora2024, p. 51].
- Um time dedicado à plataforma quase não mexeu na produtividade da pessoa, e veio com 6% a mais na do time [@dora2024, p. 52].
- Ser **obrigado** a usar só a plataforma, do começo ao fim, veio com 6% a menos de vazão [@dora2024, p. 53].
- O ganho de desempenho aparece no início, cai e se recupera com os anos [@dora2024, p. 51].

O relatório levanta três hipóteses para a queda de estabilidade. A plataforma dá segurança para arriscar mais. A plataforma não garante a qualidade do que passa por ela. Ou a ordem é inversa: times que já sofriam com instabilidade e esgotamento constroem plataformas para tentar sair disso [@dora2024, p. 54]. A terceira é a mais incômoda, porque nela a plataforma é sintoma.

::: limite Que tipo de prova é essa
É uma pesquisa por questionário, respondida por quem quis participar. "Produtividade" é a percepção da pessoa. As autorias usam técnicas para raciocinar sobre causa, e nenhuma delas transforma uma foto em experimento. Use os números como sinal de que **melhor sensação e melhor entrega podem se separar**, e meça as duas.
:::

## Quando o autor do modelo é a testemunha
Um grupo da Universidade de São Paulo e da Politécnica de Madri fez algo raro: transformou uma teoria sobre estruturas de times em hipóteses testáveis. Eram 34. Testou 14, e relata 11 plenamente apoiadas e 3 em parte [@alves2023, p. 1 e 20-22].

Olhe de onde vieram os dados do teste. Foram quatro capítulos do livro *Team Topologies* e uma entrevista com um de seus autores, Manuel Pais, que também assina o artigo [@alves2023, p. 1 e 13-14]. A hipótese "plataformas reduzem a carga cognitiva de quem as usa" foi dada como plenamente apoiada porque o livro afirma isso [@alves2023, p. 17].

Houve cuidado: quem preparou a entrevista não conhecia as hipóteses [@alves2023, p. 20]. O que o estudo mostra, ainda assim, é que duas teorias **concordam** entre si. É um resultado legítimo, e as limitações estão escritas. Ele não mostra que a afirmação descreve o mundo. Se alguém citar "validado por pesquisadores da USP", peça a seção de método. Não encontramos, nesta busca, um estudo que comparasse empresas que adotaram o modelo com empresas parecidas que não o fizeram.

## Um caso brasileiro contado por quem o conduziu
A fintech brasileira Creditas aparece no site do modelo como caso de sucesso, em relato de duas lideranças que conduziram a mudança [@ttcreditas]. É propaganda e é informação ao mesmo tempo. Lido com cuidado, ele ensina mais do que promete.

No começo, uma área com vários times passou um ano sem pôr um produto novo em uso. As conversas e um questionário curto apontaram duas fontes de peso: propósito que mudava o tempo todo e times que precisavam se acertar a cada passo, por causa de sistemas muito ligados.

Três decisões chamam a atenção.

1. **Mediram a carga da liderança antes de mexer nos times.** Descobriram que a confusão descia de cima. Isso afastou soluções como reorganizar tudo ou demitir.
2. **Ao dar autonomia aos times, a carga subiu.** Papéis pouco claros e tarefas novas pesaram. Criaram dois times habilitadores, um para o modo de planejar e outro para ensinar desenvolvimento móvel, começando pelos times mais abertos à mudança.
3. **A plataforma veio por último.** Só quando os times começaram a entregar é que apareceu o gargalo de verdade: serviços antigos que todos alteravam e ninguém cuidava. E a plataforma, no início, também **aumentou** a carga.

O texto relata produto lançado em um trimestre, queda de problemas para clientes dois meses depois da plataforma e entregas semanais. Não traz os números, nem o que mais mudou no período, nem o que não deu certo. Quem conta liderou a mudança, e quem publica vende o modelo.

O ensinamento que sobrevive a esses descontos vai contra o interesse de quem conta: **aliviar um time pesa mais antes de pesar menos**. Reserve folga para o meio do caminho.

## O produto principal engole a plataforma
Yaser Ghanam e colegas passaram um tempo dentro de uma empresa escandinava de porte médio que decidira construir plataformas de software para vários produtos. Fizeram 16 entrevistas em oito times, três deles de plataforma [@ghanam2012, p. 1]. O artigo é de 2012, antes da moda, e lista o que hoje se redescobre.

A plataforma cria dependências que não existiam sem ela: entre os times que a constroem, entre eles e os de produto, e entre as áreas da empresa [@ghanam2012, p. 5]. Como não havia tempo para construir primeiro e usar depois, ela nasceu junto com um produto, o que mais faturava. As prioridades passaram a ser as dele. Os outros produtos ficaram sem atenção, e alguns times começaram a fazer os próprios componentes [@ghanam2012, p. 5].

As razões para não usar a plataforma eram sensatas, vistas de cada área: metas próprias, prazo próprio, receio de expor o plano para a empresa toda. Um órgão central de decisão não resolveu, porque as áreas tratavam o assunto como interno [@ghanam2012, p. 6-7]. E havia o custo humano de encerrar o que já existia. Uma pessoa resumiu a dificuldade de avisar um grupo de que o sistema construído por cinco anos seria descontinuado [@ghanam2012, p. 6].

Traga isso para a clínica. Se Agenda gera a receita, a plataforma vai servir Agenda. Exames, o time mais carregado, será o último atendido. A defesa é uma regra escrita antes: que parte do tempo da plataforma vai para quem não é o maior cliente, e quem pode mudar isso.

## Uma plataforma obrigatória é um monopólio
A economia tem um nome para o fornecedor que o cliente não pode trocar. O monopolista não precisa ser mal-intencionado para piorar: falta-lhe o sinal que a perda de um cliente daria. A adoção de 100% da primeira passada é isso. Quem mede a própria qualidade por um uso obrigatório nunca recebe más notícias.

Existe a saída oposta. A tese de Leite registra uma empresa muito grande que deixou os times escolherem as próprias soluções, um "mercado livre" interno, e tratava isso como estratégia de inovação [@leitetese, p. 80]. O preço aparece em outras entrevistas da mesma pesquisa: esforço repetido e manutenção cara [@leitetese, p. 77].

Entre as duas há arranjos intermediários, que esta aula propõe como hipóteses de trabalho.

- **Caminho padrão com saída.** Usar é o mais cômodo, sair é permitido, e quem sai assume o suporte. O relatório DORA recomenda algo parecido, e admite que isso acrescenta complexidade [@dora2024, p. 55].
- **Obrigação só onde há risco comum.** Identidade, registro de acesso e tratamento de dados pessoais podem ser obrigatórios. A ferramenta de testes, não.
- **Motivo de saída registrado.** Cada saída vira informação para a plataforma, e não infração.

## Comprar também é um tipo de time
Antes de criar uma plataforma, uma empresa tem três caminhos: cada time faz, um time faz para todos, ou alguém de fora faz. A economia estuda essa escolha há décadas com a ideia de **custo de transação**, o preço de combinar, conferir e corrigir um acordo. Carliss Baldwin a aproximou da engenharia: esse custo é baixo na fronteira de um módulo bem definido e alto no meio dele [@colfer2016, p. 12].

Traduza para a clínica. Hospedar um servidor tem fronteira clara: pede-se, recebe-se, mede-se. Comprar fora custa pouco em conversa. Publicar mudanças mexe com testes, horários e regras da casa, e cada caso pede acerto. Aí um time de dentro leva vantagem. Segurança se parte em dois: a ferramenta se compra, e a decisão sobre o que é aceitável fica.

Isso oferece um teste para cada item da plataforma: **dá para escrever em uma página o que se pede e como se confere?** Se dá, peça preço no mercado. Se não dá, a fronteira ainda não está madura, e comprar vai transformar cada dúvida em aditivo de contrato. Repare que a mesma pergunta decide se o item já pode ser oferecido **sem ajuda** aos times. Uma plataforma interna é um fornecedor, e obedece à mesma regra.

O custo de sair também entra na conta. Leite registra que várias pessoas citaram o gasto alto com nuvem pública entre as consequências do arranjo com plataforma [@leitetese, p. 78]. Quando a plataforma embrulha um único fornecedor, ela pode esconder dos times a conta e a dependência. A comparação completa de custos é assunto de [aula:tco].

## O time que virou "habilitador" em uma terça-feira
Há onze anos, a porta da sala diz *Qualidade*. São quatro pessoas, chefiadas por Ondina. Nada vai ao ar na clínica Vale Azul sem a assinatura delas. Em 2019, elas seguraram uma versão que trocava o lado do corpo no laudo.

Na terça, um quadro com quatro cores apareceu no canal geral. Qualidade está em amarelo: *time habilitador, com data de saída*. Vai ensinar os três times a testar e deixar de aprovar. Ninguém perdeu o emprego nem o salário. Ondina escreveu uma linha a Helena, a diretora: "Li pelo canal que agora eu ensino".

O desenho é bom. A aprovação segurava 60 versões por mês para barrar uma ou duas, e os times nunca aprendiam a achar o próprio erro. **O quadro acertou a função e tratou um rebaixamento como se fosse uma legenda.** Quem assinava e deixa de assinar perdeu algo, mesmo que o crachá diga o mesmo.

### Dois estudos sobre o que se perde e o que se escolhe
Jennifer Carson Marr e Stefan Thau perguntaram quem piora mais depois de perder posição. Em jogadores profissionais de beisebol, o desempenho caiu entre os que tinham **status alto** antes da perda, e não entre os de status baixo. Um experimento em grupo achou o mesmo. Em outro, quando as pessoas de status alto puderam reafirmar algo que valorizavam em si, a qualidade voltou [@marr2014]. A leitura dos autores é que a perda ameaça a ideia que a pessoa tem de si.

Adam Grant, Justin Berg e Daniel Cable estudaram nomes de cargo. Em um sistema de saúde, quem **criou o próprio título**, um que dissesse o que a pessoa traz de seu, relatou menos esgotamento emocional cinco semanas depois. Nos dois grupos de comparação, isso não aconteceu [@grant2014].

Lemos os resumos. Beisebol não é sala de testes, e um título não paga a perda de um poder. Os dois trabalhos apontam para um cuidado que o quadro de quatro cores não tem: o nome de um time é uma ferramenta para quem desenha, e uma parte de si para quem está dentro.

### O que cada pessoa defende
Helena precisa das versões mais rápidas até setembro, e tem medo de que consultar vire vetar. Omar, de Exames, gosta de Ondina e está cansado de esperar por ela. Jussara, da Agenda, lembra de 2019 e dorme melhor com a assinatura. Raul, da plataforma, acha que teste automático resolve quase tudo, e o "quase" é de Ondina. Ela própria sabe que carimba coisas sem ler às sextas, e nunca contou isso a ninguém.

Você, no lugar de quem é principal, tem uma conversa marcada com ela às 16h. Três maneiras de entrar na sala:

**Convencer.** Explicar a carga cognitiva e o gargalo. Ondina concordará com tudo e fará o mínimo.

**Recuar.** Devolver a aprovação "por enquanto". Exames continua esperando, e o próximo desenho nascerá sem ninguém acreditar nele.

**Conversar sobre o que fica.** Foi a escolhida, e começou por um pedido de desculpas: "Você deveria ter ouvido de mim, na segunda. A aprovação geral acaba, e isso não está em discussão. Quero discutir três coisas: o que só vocês conseguem ver, o que continua sendo decisão de vocês e como vocês querem ser chamadas".

Saíram três respostas. Fica com o time a decisão sobre versões que mudam o que aparece em um laudo, cerca de quatro por mês. O ensino começa por Exames, com data. E o nome não será "habilitador". Elas escolheram *Segundo Olhar*.

**O preço.** As versões de laudo continuam com fila, e Omar reclamou na mesma tarde. O nome novo não cabe nos quatro tipos, e quem conhece o livro vai corrigir. Uma das quatro pessoas pediu para ir para a plataforma, porque gosta de testar e não de ensinar. Helena precisou defender a exceção diante dos outros times, que também queriam uma.

::: exercicio Contar a alguém que o papel mudou
Um time que aprovava passa a aconselhar. Escreva a abertura da conversa com quem o chefia, em até seis frases. Diga o que acaba, o que fica e o que está em aberto. Depois, escreva o anúncio de duas linhas para os outros times.
:::
::: solucao
Abertura: "Vim antes do anúncio porque ele muda o seu trabalho. A partir de maio, os contratos abaixo de 50 mil não passam mais pela assinatura de vocês. Isso está decidido, e é uma perda, eu sei. Continua de vocês a palavra final em contrato com dado de paciente. Está em aberto como vocês querem ensinar os outros times e com que nome. O que eu não estou vendo?". Anúncio: "Contratos abaixo de 50 mil passam a ser decididos em cada time. O grupo de Tereza, que barrou o contrato irregular de 2022, ensina como ler cláusulas e decide os que envolvem dado de paciente".

**Correção, de 0 a 5.** A pessoa ouve antes do grupo (1). O que acaba é dito sem enfeite e sem fingir que está aberto (1). A perda é reconhecida como perda (1). Fica com o time ao menos uma decisão de verdade (1). O anúncio diz o que o grupo sabe fazer, com um fato (1).
:::

**Um degrau acima.** Quem é principal procura, em todo desenho de times, a coluna que falta: que poder cada pessoa tinha na segunda e não terá na terça. Helena, como diretora, precisa lembrar de uma história que é dela. Depois de 2019, foi ela quem mandou que tudo passasse por Ondina, e a elogiou por oito anos a cada versão barrada. O gargalo que o quadro corrigiu foi construído com esses elogios. Dizer isso em voz alta, na reunião em que a regra muda, custa um minuto e devolve a Ondina a parte da história que não é falha dela.

## Quem perde a cadeira
Os desenhos mostram times. Uma mudança de times mexe também com chefias. Na tese de Leite, uma das razões para preferir a plataforma a espalhar especialistas pelos times é que ela **não ameaça** quem chefia a infraestrutura: o departamento continua de pé. Espalhar as pessoas faria alguém perder a posição, e isso apareceu como freio a mudanças mais radicais [@leitetese, p. 78 e 80-81].

Leia isso sem cinismo. O motivo pode ser político e a escolha pode ser boa. O problema é não dizer. Se a plataforma foi escolhida porque era a mudança possível, registre assim, e a empresa saberá rever a decisão quando o impedimento sumir. Se for apresentada como a única opção técnica, ninguém voltará a perguntar.

O estudo das 37 entrevistas também pegou organizações no meio do caminho. Nove estavam mudando de estrutura, a maior parte saindo de departamentos separados, e nenhuma estava **saindo** do time de plataforma [@leite2021, p. 13]. Pode ser sinal de que o arranjo satisfaz. Pode ser cedo: as plataformas eram novas, e um arranjo que dá muito trabalho para montar demora a ser desmontado. Uma pessoa contou que o mundo antigo ainda convivia com o novo, e que havia gente contrária dos dois lados: na operação, quem não queria dar poder a quem desenvolve; no desenvolvimento, quem não queria recebê-lo [@leite2021, p. 13].

## Quando os outros dois tipos envelhecem mal
Os riscos da plataforma são conhecidos. Os dos vizinhos são menos comentados, e a lista a seguir é observação desta aula, apoiada em um dado: em campo, os times habilitadores não vinham com prazo [@leitetese, p. 63].

**O habilitador que não sai.** Ensinar dá prestígio, e sair dá trabalho. Em pouco tempo ele revisa tudo, e o time ensinado espera pela aprovação. Virou um portão. O sinal é a agenda: se o mesmo time aparece nela há seis meses, o ensino terminou ou nunca começou. O livro traz um caso vizinho, o de uma transição que se alongou: uma empresa de dados financeiros previa doze meses para dois times de transição virarem um habilitador, e a passagem levou três anos a mais [@skelton2019, cap. 8].

**O subsistema complicado que se protege.** Alguns assuntos são raros de verdade, como a dose de radiação. Outros foram feitos raros por falta de documentação. O nome dá uma justificativa elegante para nunca explicar nada. O teste é perguntar o que outra pessoa precisaria estudar, e por quanto tempo. "Dois anos de física médica" convence. "Ninguém além do Edu mexe nisso" descreve um risco, e não uma especialidade.

**O time alinhado que carrega o resto.** Quando os outros três tipos têm fronteiras bem defendidas, o que não é de ninguém cai em quem atende o público. É o caso mais difícil de ver, porque o quadro está bonito.

## A carga também pode virar arma
Dar nome à sobrecarga ajuda quem estava calado. O mesmo nome serve a outros usos.

- **Para recusar sem conversa.** "Isso não cabe na nossa carga" encerra o assunto se ninguém puder perguntar o que ocupa o espaço.
- **Para culpar.** Um time que "não aguenta" três assuntos passa a ser visto como fraco, quando os três podem ser mal divididos.
- **Para vigiar.** Um questionário semanal com nome da pessoa, lido pela chefia, deixa de medir carga. Passa a medir medo. O cuidado com esse tipo de dado está em [aula:metricaspessoas].

No Brasil, há ainda uma linha legal por perto. Desde 26 de maio de 2026, a Norma Regulamentadora nº 1 inclui os fatores de risco psicossociais relacionados ao trabalho no gerenciamento de riscos de saúde e segurança, com participação e consulta a quem trabalha [@nr1, itens 1.5.3.1.4 e 1.5.3.3]. O material de orientação do Ministério do Trabalho esclarece dois pontos que servem a esta aula. O alvo são as condições e a **organização do trabalho**, e não um exame clínico de cada pessoa. E um questionário aplicado sozinho não é suficiente como prova de gestão [@nr1perguntas, p. 2, 4 e 6].

Uma folha de carga de time não é uma avaliação de risco ocupacional, e não a substitui. As duas olham para lugares próximos. Se a conversa revelar sofrimento ou adoecimento, ela deixou de ser sobre arquitetura: procure a área de saúde e segurança do trabalho e o jurídico.

## Um modelo para empresas grandes, usado por pequenas
Volte à conta e às entrevistas. No modelo de horas, a plataforma se paga a partir do terceiro time. Na contagem de assuntos, a partir do quarto. No estudo de campo, nenhuma empresa com time de plataforma tinha menos de 200 pessoas [@leite2021, p. 12]. E na tese, a causa mais citada para ter um departamento só foi ser uma empresa nova e pequena, com foco no negócio e serviços de nuvem [@leitetese, p. 77].

Uma empresa com dois times que desenha quatro tipos criou mais fronteiras do que tinha. Para ela, o papel da plataforma costuma ser cumprido por um **serviço comprado**, o de habilitador por alguém que visita, e o de subsistema complicado por uma biblioteca bem escolhida. Os papéis continuam úteis. Os times, não necessariamente. O próprio livro sugere de seis a nove times alinhados para cada time de outro tipo. Diz que é o que empresas bem-sucedidas relatam, sem citar a fonte [@skelton2019, cap. 5]. Tomada ao pé da letra, a proporção só permite o primeiro time de apoio a partir do sétimo time.

# agora
## Exercícios, do caderno à banca
::: exercicio Aquecer: a conta completa
Quatro times repetem três assuntos: publicação, segurança e registro de eventos. Cada time tem ainda dois assuntos próprios. Uma plataforma passa a oferecer os três. Conte os assuntos dos quatro times antes e depois. Depois inclua o time de plataforma e diga se o total caiu.
:::

::: solucao Cai, por um
Antes, cada time tem $2 + 3 = 5$ assuntos, e os quatro somam 20. Depois, cada um fica com $2 + 1 = 3$, e os quatro somam 12.

O time de plataforma carrega 3 assuntos e 4 clientes internos: 7. O total é $12 + 7 = 19$. Caiu um. A regra confirma: $(4-1)(3-2) = 3$, maior que 2. Com os mesmos três assuntos e três times, daria empate.
:::

::: exercicio Plataforma ou ensino
Dos cinco times de uma cooperativa de crédito, quatro publicam sozinhos em minutos. O quinto, Investimentos, abre um chamado a cada publicação. A direção quer "melhorar a plataforma". Que evidência você pediria, e o que recomendaria em cada caso?
:::

::: solucao A mesma queixa, dois remédios
Peça o ponto exato em que Investimentos para. Se for um passo que os outros também acham confuso, embora consigam passar, a plataforma tem um defeito escondido pela experiência dos quatro. Conserte. Se for algo que só Investimentos desconhece, um time habilitador passa duas ou três semanas com ele e sai.

Há um terceiro caso. Investimentos pode ter uma exigência própria, como uma aprovação regulatória que a plataforma não prevê. Aí o remédio é uma saída do caminho padrão, com o motivo registrado. Melhorar a plataforma para quatro times que já conseguem gastaria o esforço onde não há dor.
:::

::: exercicio Fixar pessoas ou fixar papéis
Uma central de atendimento em saúde tem 24 pessoas de tecnologia em plantão, com escalas que mudam toda semana. A direção quer quatro times alinhados com membros fixos. O sindicato lembra que as escalas foram negociadas e não podem mudar agora. Proponha um arranjo, diga em que estudo ele se apoia e onde o apoio é fraco.
:::

::: solucao O andaime no lugar do time fixo
Quatro frentes com nome, fronteira e fila própria. Em cada turno, cada frente recebe os mesmos **papéis**, por exemplo uma pessoa que conhece o serviço, uma de operação e uma de apoio. As pessoas mudam conforme a escala. A frente responde pela fila inteira, e a passagem de turno segue um roteiro escrito.

O apoio vem do pronto-socorro estudado por Valentine e Edmondson [@valentine2015]. É fraco em três pontos: era um hospital que ia mal antes, o trabalho era presencial e os casos duravam horas. Uma mudança em sistema dura semanas e atravessa muitos turnos. Por isso vale manter fixa ao menos uma pessoa por frente, se a escala permitir, para guardar a memória dos casos longos.

Preveja a rivalidade entre frentes: combine antes quando uma ajuda a outra. E não use o arranjo para contornar a negociação da escala.
:::

::: exercicio Desmontar um número
Um relatório interno diz: "após a plataforma, a carga média dos times caiu de 7,2 para 6,1". O questionário foi respondido por 34 de 60 pessoas, antes, e por 41, depois. Liste ao menos quatro perguntas que precisam de resposta antes de usar o número.
:::

::: solucao Seis perguntas possíveis
Quem não respondeu, e por quê? As pessoas mais sobrecarregadas podem ter pulado. São as mesmas pessoas nas duas rodadas? Como ficou a **distribuição**: alguém continua em 10? O que mais mudou no período, como uma entrega grande que terminou? A resposta tinha nome, e quem a leu? A pergunta falava de esforço, de quantidade ou de estresse?

Uma sétima, mais funda: de onde a carga saiu e para onde foi? Se o time de plataforma não respondeu, o número mede só a parte que melhorou.
:::

::: exercicio Reescrever uma justificativa
"Vamos criar um time de plataforma porque o Team Topologies recomenda e a pesquisa prova que empresas com plataforma têm alto desempenho." Reescreva em até cinco frases que você defenderia diante de alguém que leu os estudos.
:::

::: solucao Uma versão defensável
"Três dos nossos times gastam, somados, cerca de 600 horas por mês com publicação e segurança. Queremos que uma equipe de três pessoas ofereça as duas prontas, começando por publicação, o pedido mais frequente. Em um estudo com 37 entrevistas, as quatro organizações que tinham adotado essa estrutura iam bem, e eram todas maiores do que nós [@leite2021]. Uma pesquisa de 2024 associou plataformas a mais produtividade percebida e a menos estabilidade [@dora2024], então vamos acompanhar as falhas desde a primeira semana. Se em seis meses menos de 70% das publicações saírem sem ajuda, paramos e revemos."

A versão nova diz de onde vem a dor, qual é o tamanho, o que a evidência mostra **e** o que ela não mostra, e quando desistir.
:::

::: exercicio Questão de qualificação: o hospital Serra Clara
O hospital Serra Clara, fictício, tem 74 pessoas em tecnologia. São seis times alinhados: Internação, Ambulatório, Laboratório, Farmácia, Faturamento e Portal da pessoa atendida. Há ainda um time de Infraestrutura com 9 pessoas e um de Segurança com 4.

Levantamento de um trimestre:

- Os seis times abriram 310 pedidos a Infraestrutura. A mediana de espera foi de 4 dias. Desses, 190 eram do mesmo tipo: criar ou alterar um ambiente de testes.
- Laboratório abriu só 12 pedidos. Mantém ambientes próprios, feitos por uma pessoa, Noemi.
- Na conversa sobre carga, quatro times apontaram "interrupções da área assistencial" como o maior peso. Dois apontaram "ambientes".
- Farmácia calcula doses com um programa de 15 anos. Duas pessoas o entendem. Em doze meses, ele teve 3 mudanças e nenhuma falha.
- Segurança revisa toda publicação. A mediana de espera é de 3 dias. Em um trimestre, a revisão barrou 4 de 260 publicações.
- Uma pesquisa interna deu nota 8 à "satisfação com Infraestrutura".

A diretoria quer adotar o Team Topologies: transformar Infraestrutura em plataforma, Segurança em time habilitador e criar um time de subsistema complicado para as doses. Escreva um parecer de até duas páginas: o que fazer primeiro, o que não fazer agora, com que evidência, o que mudaria sua posição e como medir.
:::

::: solucao Um parecer possível e como corrigir outros
**O que os fatos dizem.** Há uma dor clara e concentrada: 190 dos 310 pedidos, 61%, são de um só tipo. É o melhor candidato a sair sem ajuda. Ao mesmo tempo, quatro dos seis times apontam outra origem para a carga, as interrupções da área assistencial, e nenhuma das três medidas propostas toca nisso. A nota 8 não contradiz a espera de 4 dias: mede simpatia, e pode medir gratidão por um favor.

**Fazer primeiro.** Tornar o ambiente de testes algo que se cria sem pedido. Duas pessoas de Infraestrutura constroem, com Laboratório e Internação como primeiros usuários, e sete continuam atendendo. Pela lógica da fila, tirar gente demais do atendimento faria a espera explodir antes da melhora. Trazer Noemi para o desenho aproveita quem já resolveu o problema, e reduz o risco de o conhecimento estar em uma pessoa só. Isso exige acordo com ela e com o time dela.

**Fazer em paralelo.** Uma investigação curta das interrupções, com as quatro equipes e a área assistencial. Talvez falte um canal de triagem, e não uma mudança de estrutura.

**Segurança.** Barrar 4 de 260 é 1,5%. Se as quatro eram graves, a revisão vale; se eram formais, custa 3 dias a 256 publicações sem retorno. Leia as quatro antes de decidir. Trocar revisão por ensino faz sentido para mudanças de baixo risco, com critério escrito, e mantém a revisão para dados de saúde.

**Não fazer agora.** O time para as doses. O programa muda três vezes por ano e não falha. O risco é a dependência de duas pessoas, e o remédio é documentar, testar e formar uma terceira. Criar um time daria nome ao risco sem reduzi-lo.

**Posições também defensáveis.** Começar pela revisão de Segurança, se as quatro barradas forem formais, porque ela atinge **toda** publicação. Ou começar pelas interrupções, que atingem mais times, se a investigação mostrar uma causa simples.

**O que mudaria a posição.** Descobrir que os 190 pedidos vêm de dois times. Descobrir que as doses terão mudança regulatória no próximo ano, o que justificaria reforçar o grupo já.

**Como medir.** Parte dos ambientes criados sem ajuda, espera dos pedidos **restantes**, falhas nas publicações e uma nova conversa sobre carga em três meses. Laboratório, que quase não usa Infraestrutura, serve de comparação.

**Correção sugerida, em 10 pontos.** Achou a concentração dos 190 pedidos (1). Percebeu que a carga mais citada não é tocada pela proposta (2). Desconfiou da nota 8 (1). Tratou a revisão de Segurança com a taxa de 4 em 260 e pediu o conteúdo das quatro (2). Separou risco de pessoa-chave de necessidade de time (1). Planejou o atendimento durante a construção (1). Definiu medidas com comparação e gatilho para mudar (2). Respostas que classificam os oito times nos quatro tipos e param aí ficam abaixo de 3, por mais corretas que sejam as etiquetas.
:::

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** Quando um assunto sai de um time para uma plataforma, para onde vai a carga?

**Método.** Antes e depois da entrada de **um** serviço de plataforma, converse por meia hora com cada time usuário e com o time de plataforma. Use os oito lugares de Helgesson como roteiro: tarefa, ambiente, informação, ferramenta, comunicação, estrutura, interrupção e tempo [@helgesson2021, p. 18]. Peça, para cada um, um exemplo da última semana. Conte também pedidos de ajuda e falhas em publicações.

**Dado.** De três a seis times, em duas rodadas separadas por oito semanas. Registre por time, sem nome de pessoa. Diga antes quem lerá e para quê, e deixe claro que participar é opcional.

**Análise.** Uma tabela com os oito lugares nas linhas e os times nas colunas, marcando subiu, desceu ou igual, com o exemplo ao lado. Uma segunda pessoa classifica os mesmos exemplos sem ver a sua marcação.

**Ameaças à validade.** Quem construiu a plataforma não deveria entrevistar quem a usa. Outras mudanças acontecem em oito semanas. As pessoas lembram melhor do que aconteceu ontem. E poucos times permitem descrever, não generalizar.

**Por que vale a pena.** Os estudos que lemos perguntam se a plataforma ajuda. Quase nenhum acompanha a carga de **quem a constrói**. Mesmo um caso bem descrito acrescentaria algo.

# lembrar
## O que está firme e o que ainda balança
| Afirmação | Situação |
|---|---|
| Na contagem de assuntos, o total só cai se $(n-1)(k-2) > 2$ | Demonstrado, dentro do modelo da aula |
| Times que já trabalharam juntos erram menos | Medido em 1.004 projetos de uma empresa [@huckman2013] |
| Quem planeja subestima o custo de um time maior | Medido em laboratório e em 1.118 projetos [@staats2012] |
| Plataforma vem com alto desempenho | 4 de 4 organizações em um estudo qualitativo [@leite2021]; sinais opostos em uma pesquisa grande [@dora2024] |
| A memória de um grupo é maior do que a de uma pessoa, com custo de conversa | Teoria com apoio em estudos de aprendizagem [@kirschner2018]; aplicação ao trabalho em aberto |
| Os quatro tipos cobrem tudo e híbridos dão errado | Opinião dos autores do modelo [@ttconceitos] |
| Adotar o modelo melhora o resultado da empresa | Relatos de quem adotou; não encontramos comparação com quem não adotou |

## Perguntas em aberto e como atacá-las
::: aberto Como medir a carga de um time, e não a média das pessoas?
Funke e colegas concluem que o conceito e a medida de carga de time não amadureceram junto com o interesse pelo tema [@funke2011]. O artigo é de 2011, e a busca desta aula não achou um instrumento validado para times de software.

**Método:** comparar, nos mesmos times, a média individual, a pergunta feita ao time reunido e sinais do trabalho, como interrupções e retomadas. Ver qual antecipa falha ou atraso. **Ameaça:** a pergunta feita em grupo mede também quem tem coragem de falar.
:::

::: aberto Por que a estabilidade caiu com as plataformas?
O relatório DORA deixa três explicações na mesa: mais ousadia, qualidade não garantida ou causa invertida [@dora2024, p. 54].

**Método:** acompanhar organizações **antes** e depois de adotar, com registros de publicação em vez de memória. Se a instabilidade já era alta antes, a terceira hipótese ganha força. **Ameaça:** a adoção é gradual, e a data de início é difícil de fixar.
:::

::: aberto Quanto tempo um time deve durar?
A familiaridade ajudou em projetos de software [@huckman2013]. O andaime com pessoas trocando a cada turno também funcionou, em um hospital [@valentine2015]. Grupos muito antigos podem se fechar [@biazzi1994, p. 33]. Falta saber em que condições cada efeito domina.

**Método:** em uma empresa com registro de alocações, relacionar tempo de convivência, tipo de tarefa e defeitos, procurando uma curva em vez de uma reta. **Ameaça:** times que vão mal são desfeitos cedo, e os antigos são os sobreviventes.
:::

::: aberto O que a pessoa perde quando a plataforma esconde?
As entrevistas de Leite registram a perda de conhecimento de infraestrutura e a ideia de que a plataforma é mágica [@leitetese, p. 78]. Falta saber quando isso vira problema no trabalho e na carreira.

**Método:** dar a pessoas de empresas com plataformas mais e menos transparentes a mesma falha para investigar, e observar onde param. **Ameaça:** quem escolhe trabalhar em cada empresa já é diferente.
:::

::: aberto A inteligência artificial alivia a carga ou a muda de lugar?
Um assistente pode responder dúvidas que antes iam ao time de plataforma. Pode também acrescentar um assunto: conferir o que ele escreveu. A pergunta é da aula, e não a investigamos na literatura. Um começo viável é repetir a pesquisa pequena da seção anterior, trocando a plataforma pelo assistente.
:::

## Uma folha para usar na segunda-feira
Reserve uma hora com **um** time. Quem preenche é o time. Quem facilita escuta e não classifica.

```svg alt="Folha com cinco campos numerados: o que o público percebe, o que se repete em outros times, o que só uma pessoa sabe, o que nos interrompe e o que vamos largar" legenda="Uma folha por time, preenchida pelo próprio time. Os quatro primeiros campos são a conversa. O quinto é a decisão: sem ele, a folha vira mais um assunto."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><rect x="14" y="12" width="372" height="258" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><rect x="14" y="12" width="372" height="34" rx="10" fill="#1b2f4a"/><text x="200" y="35" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">Mapa de carga do time</text><circle cx="38" cy="69" r="12" fill="#6aaeff"/><text x="38" y="74" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><text x="60" y="68" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">O que o público percebe</text><text x="60" y="86" fill="#a9b7c6" font-size="15" text-anchor="start">assuntos que ficam sempre conosco</text><circle cx="38" cy="111" r="12" fill="#facc15"/><text x="38" y="116" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">2</text><text x="60" y="110" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">O que se repete em outros times</text><text x="60" y="128" fill="#a9b7c6" font-size="15" text-anchor="start">candidato a plataforma ou serviço</text><circle cx="38" cy="153" r="12" fill="#34d399"/><text x="38" y="158" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">3</text><text x="60" y="152" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">O que só uma pessoa sabe</text><text x="60" y="170" fill="#a9b7c6" font-size="15" text-anchor="start">candidato a ensino, com data</text><circle cx="38" cy="195" r="12" fill="#c084fc"/><text x="38" y="200" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">4</text><text x="60" y="194" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">O que nos interrompe</text><text x="60" y="212" fill="#a9b7c6" font-size="15" text-anchor="start">pedidos, avisos, esperas do mês</text><circle cx="38" cy="237" r="12" fill="#fb8b8b"/><text x="38" y="242" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">5</text><text x="60" y="236" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">O que vamos largar</text><text x="60" y="254" fill="#a9b7c6" font-size="15" text-anchor="start">um assunto, com quem recebe e quando</text></svg>
```

::: exemplo A folha de Exames, na clínica fictícia
**O que o público percebe:** laudo no prazo e imagem legível. **O que se repete em outros times:** servidor, segurança e publicação. **O que só uma pessoa sabe:** a ligação com o aparelho de imagem, que só o Raul conhece. **O que nos interrompe:** a recepção, umas dez vezes por dia, perguntando se o laudo saiu. **O que vamos largar:** a pergunta da recepção. Agenda passa a mostrar a situação do laudo na tela, até 15 de março.
:::

A folha de Exames não pediu plataforma. Pediu uma linha em uma tela. A plataforma continua sendo uma boa ideia, por causa do campo 2, e o alívio mais rápido estava no campo 4. É para isso que a folha existe: para que a resposta não venha antes da pergunta.

## Escolher o alívio, um assunto por vez
Para cada assunto da folha, e não para cada time, faça as perguntas da tabela.

| Se o assunto... | Alívio provável | Pergunta que o derruba |
|---|---|---|
| Se repete em vários times e muda pouco | Plataforma, ou serviço comprado | Aprender a usar custa menos do que fazer? |
| Falta a um time e os outros já dominam | Habilitador, com data de saída | O que o time fará sozinho no dia seguinte? |
| Exige anos de estudo | Subsistema complicado | É raro de verdade ou só está mal documentado? |
| É o que o público percebe | Fica onde está | O time tem folga para cuidar bem dele? |
| Não serve a ninguém | Parar de fazer | Quem sentiria falta, e quando? |

A última linha é a mais barata e a mais esquecida. Nenhum desenho de times ganha de um trabalho que deixou de existir.

**Quando não usar.** Se a empresa tem um ou dois times, fale de assuntos e esqueça os tipos. Se a carga vem de metas que mudam toda semana, o problema está na direção, como a Creditas descobriu ao medir a própria liderança [@ttcreditas]. E se a reorganização já está decidida por corte de custo, não a vista com este vocabulário: as pessoas percebem, e a palavra "carga" perde a utilidade por anos.

## O que faria esta aula mudar de opinião
A aula recomenda começar pela carga de quem atende o público, com uma plataforma pequena e opcional onde houver repetição. Ela mudaria se um estudo com grupo de comparação mostrasse que padronizar por obrigação rende mais do que aliviar por escolha. Mudaria também se medidas de carga de time, uma vez validadas, não tivessem relação com entrega nem com bem-estar. Por ora, o que há é uma boa pergunta com nome novo, alguns estudos qualitativos sérios e muita gente confiante.
