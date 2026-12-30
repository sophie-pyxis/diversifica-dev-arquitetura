# ideia
## A ideia nasceu na física, virou ferramenta na fábrica e chegou ao software
Na primeira passada, duas pessoas contaram a mesma lista e discordaram em quatro casos. A pergunta por trás é antiga: **o que quer dizer uma palavra quando ela vira número?** Três tradições responderam, e cada uma pediu uma coisa diferente.

A primeira veio da **física**. Percy Bridgman, de Harvard, trabalhava com pressões quase cem vezes maiores que as já obtidas por outras pessoas. Nessa faixa, todos os medidores conhecidos quebravam. Ele precisou perguntar o que "pressão" queria dizer onde ninguém sabia medi-la [@chang2009]. Em 1927 propôs uma resposta radical: um conceito não é nada além do conjunto de operações usado para medi-lo. Se há duas operações, há dois conceitos, mesmo que o nome seja um só. O comprimento medido com régua e o medido com luz seriam ideias distintas que dividem uma palavra.

A segunda veio da **fábrica**. Walter Shewhart, dos laboratórios Bell, é lembrado pelo gráfico de controle, assunto de [aula:controle]. Em 1939 ele dedicou um capítulo inteiro ao que chamou de significado operacional. Pegou de um manual de física a instrução para medir a tensão superficial de um líquido e leu frase por frase. O texto mandava deixar o arame "livre de gordura". Para algumas pessoas, observou, isso quer dizer limpo o bastante para comer em cima. Para um físico experimental, pode querer dizer aquecido a alta temperatura no vácuo. E concluiu que nenhum esforço tornaria a instrução absolutamente definida [@shewhart1939, p. 130-131].

A terceira veio do **software**. Em 1992, Robert Park e um grupo do Software Engineering Institute tentaram definir algo que parecia não precisar de definição: quantas linhas tem um sistema. O relatório tem mais de 200 páginas. A justificativa está no começo: uma frase como "produzimos 163 mil instruções" pode ser mal entendida por um fator de três ou mais [@park1992, p. 2]. Linha em branco conta? Comentário conta? E o que foi gerado por uma ferramenta, ou copiado de outro sistema?

| Tradição | Pergunta que a move | O que ela exige | Onde ela para |
|---|---|---|---|
| Física, com Bridgman | O que este conceito significa aqui? | Uma operação para cada conceito | Multiplica conceitos sem fim |
| Fábrica, com Shewhart | Que resultado posso prever se repetir? | Instrução mais critério de consistência | A instrução nunca fica completa |
| Software, com Park | O que está dentro deste número? | Lista do que entra e do que não entra | Não diz se o número presta para a decisão |

A ligação entre as três não é coincidência. Ingela Mauléon e Bo Bergman defendem que Shewhart e Edwards Deming foram muito influenciados pela filosofia de Clarence Irving Lewis, também de Harvard, e apontam as definições operacionais como um dos pontos de contato [@mauleon2009]. O próprio livro de Shewhart cita Lewis ao falar de medida [@shewhart1939, p. 135].

## Bridgman recuou, e o recuo é a parte mais útil
A versão forte da ideia não sobreviveu. Hasok Chang, que escreveu o verbete de referência sobre o tema, reúne as objeções [@chang2009].

**A operação não esgota o conceito.** O mundo pode concordar sobre como medir o comprimento e ainda assim saber mais sobre comprimento do que aquela medida diz. O próprio Bridgman admitiu, onze anos depois, que a frase famosa ia longe demais fora do contexto.

**Sem folga, não existe erro.** Chang atribui a Donald Gillies o argumento decisivo. Se a operação **define** o conceito, então a medida é válida por decreto. Perguntar "este indicador mede mesmo o que queremos?" deixa de fazer sentido. A pergunta só volta a existir quando o conceito é maior que a operação.

**A ciência se partiria em pedaços.** Carl Hempel lembrou que um conceito para cada instrumento daria uma coleção interminável de comprimentos e temperaturas, sem a visão de conjunto que a ciência procura.

Em 1953, em um simpósio sobre a própria obra, Bridgman disse ter criado um Frankenstein e que detestava a palavra "operacionalismo". O que defendia era um hábito: analisar o que se **faz**, e não só o que se nomeia [@chang2009].

Esse hábito é o que serve ao painel da Mirela. "Resolvido" não é sinônimo de "luz acesa, confirmada, em até 5 dias". É uma palavra maior, que inclui a rua segura e a moradora tranquila. A definição operacional escolhe **um** jeito de observar essa ideia, deixa escrito qual foi e aceita ser julgada: este jeito está perto o suficiente do que nos importa?

## A psicologia levou a ideia mais longe, e voltou com um conserto
Nenhuma área adotou Bridgman com tanto entusiasmo quanto a psicologia americana. Edwin Boring e o seu estudante Stanley Smith Stevens viram ali um modo de dar à disciplina o rigor da física. Edward Tolman tratou a fome de ratos como o tempo desde a última refeição. A ironia, conta Chang, é que Bridgman se opôs a esse uso: para ele, operações eram experiência de quem as faz, e não uma forma de expulsar a experiência da ciência [@chang2009].

O conserto veio nos anos 1950. A geração seguinte passou a usar **várias** operações para a mesma ideia e a tratar cada uma como indicação parcial e provisória. Se três medidas diferentes de fome sobem juntas, cresce a confiança de que há algo por trás. Se só uma sobe, a suspeita recai sobre ela.

A prefeitura pode fazer o mesmo sem laboratório. Sensor, resposta do morador e visita sorteada são três operações para "a rua está iluminada". Quando as três andam juntas, uma só, a mais barata, serve para o dia a dia. Quando se separam, a separação é a notícia. Esse uso de medidas cruzadas protege contra o defeito mais difícil de ver: o de uma definição que duas pessoas repetem perfeitamente e que mede outra coisa.

## Uma definição da definição
::: definicao Definição operacional, nesta aula
É um texto que permite a uma pessoa, sem falar com quem o escreveu, olhar um caso e chegar à mesma resposta que outra pessoa chegaria. Ele diz seis coisas: **qual é a unidade** contada; **o que entra**; **o que não entra**; **como e quando se olha**; **o que fazer quando não dá para saber**; e **para que decisão** o número serve.
:::

A definição é da aula. Os itens vêm de lugares diferentes. Entrar e não entrar é o centro do método de Park, que pede valores completos e sem sobreposição: se um caso cabe em duas categorias, uma incluída e outra excluída, quem coleta não sabe o que fazer com ele [@park1992, p. 7]. O modo de olhar vem de Shewhart. A finalidade vem de Park, que manda perguntar por que queremos a informação antes de definir qualquer medida [@park1992, p. 5]. O caso sem resposta foi o que derrubou a primeira regra da prefeitura.

O mesmo relatório oferece dois critérios de qualidade que cabem em um cartão [@park1992, p. 5]:

- **Comunicação.** Outra pessoa saberá exatamente o que foi medido, o que entrou e o que ficou de fora?
- **Repetição.** Outra pessoa conseguiria refazer a medida e chegar ao mesmo resultado?

O primeiro se verifica lendo. O segundo só se verifica fazendo. Por isso a primeira passada insistiu no teste com duas pessoas: uma definição pode parecer clara a todas na sala e falhar no primeiro chamado estranho.

## Quatro perguntas que a palavra "confiável" mistura
"O dado é confiável" pode querer dizer quatro coisas. Andrew Hayes e Klaus Krippendorff separam três delas: estabilidade, reprodutibilidade e exatidão [@hayes2007]. A quarta, a validade, fecha a lista. O exemplo é o poste.

| Pergunta | Nome | Como testar | O que ela não prova |
|---|---|---|---|
| Ana, daqui a um mês, dá a mesma resposta? | Estabilidade | Ana relê os mesmos chamados | Que Bruno concorda |
| Ana e Bruno dão a mesma resposta? | Reprodutibilidade | Os dois leem em separado | Que os dois estão certos |
| A resposta bate com a luz medida na rua? | Exatidão | Comparar com uma referência | Que luz acesa era a pergunta certa |
| Luz acesa é o que importa? | Validade | Olhar a decisão e quem é afetado | Nada; é julgamento, e pede argumento |

A ordem importa. Ron Artstein e Massimo Poesio, em um levantamento sobre concordância, dizem que a reprodutibilidade é condição para a validade, e nunca prova dela: duas testemunhas podem compartilhar o mesmo preconceito e errar juntas [@artstein2008, p. 557]. Ana e Bruno poderiam concordar nos 20 casos olhando a data de fechamento, e a rua continuaria escura.

Dois psicólogos, Lee Cronbach e Paul Meehl, deram em 1955 o exemplo que mais ajuda a não confundir as duas últimas linhas. Em experimentos com animais, "fome" era definida como horas desde a última refeição. É uma medida excelente: qualquer pessoa repete. Só que quem estuda fome quase sempre quer dizer mais do que isso, por exemplo a necessidade do corpo, e então o tempo no relógio não serve como sinônimo [@cronbach1955]. Troque fome por "cliente satisfeito" e tempo por "chamado fechado". O engano é o mesmo.

## A incerteza que mora no texto
Quem mede peças em laboratório já deu nome a esse problema. O vocabulário internacional de metrologia chama de **incerteza definicional** a parte da incerteza que vem da quantidade finita de detalhes na definição do que se mede. E acrescenta: ela é o piso prático. Nenhum instrumento melhor leva a incerteza abaixo dela [@jcgm2012, p. 25].

Para categorias, como resolvido e não resolvido, o mesmo vocabulário usa outro termo e separa essa incerteza da incerteza de medida. O empréstimo aqui é da aula. A consequência continua valendo: se a palavra permite doze leituras, contratar gente mais cuidadosa não resolve.

Doze não é exagero. Suponha 100 chamados, com números inventados. Em 52, a luz acendeu em até 5 dias corridos e alguém confirmou. Em 18, a equipe fechou e ninguém confirmou. Em 7, a luz acendeu no prazo e apagou de novo em dois dias. Em 9, acendeu depois de 5 dias corridos e antes de 5 dias úteis. Em 14, não acendeu em prazo nenhum. Agora leia "resolvido em até 5 dias" e responda a três perguntas:

1. Chamado sem confirmação conta como sim, como não ou sai da conta? Três respostas.
2. Luz que voltou a apagar conta? Duas respostas.
3. Os dias são corridos ou úteis? Duas respostas.

São $3 \times 2 \times 2 = 12$ indicadores, todos defensáveis, todos chamados de "resolvidos em até 5 dias".

```svg alt="Três fileiras de quatro pontos entre 50% e 90%. A primeira começa em 52% e a última termina em 86%" legenda="Cada ponto é um indicador possível para os mesmos 100 chamados fictícios. As cores separam o que se faz com o caso sem confirmação. Quanto mais longe os pontos extremos, mais a definição deixou de dizer."
<svg viewBox="0 0 400 316" font-family="system-ui"><rect width="400" height="316" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Doze leituras da mesma frase</text><text x="20" y="60" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">sem confirmação conta como não</text><path d="M34 78H370" stroke="#334155" stroke-width="2"/><circle cx="50.8" cy="78" r="7" fill="#fb8b8b"/><circle cx="109.6" cy="78" r="7" fill="#fb8b8b"/><circle cx="126.4" cy="78" r="7" fill="#fb8b8b"/><circle cx="185.2" cy="78" r="7" fill="#fb8b8b"/><text x="20" y="126" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">sem confirmação sai da conta</text><path d="M34 144H370" stroke="#334155" stroke-width="2"/><circle cx="146.6" cy="144" r="7" fill="#facc15"/><circle cx="218.8" cy="144" r="7" fill="#facc15"/><circle cx="239.0" cy="144" r="7" fill="#facc15"/><circle cx="310.4" cy="144" r="7" fill="#facc15"/><text x="20" y="192" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">sem confirmação conta como sim</text><path d="M34 210H370" stroke="#334155" stroke-width="2"/><circle cx="202.0" cy="210" r="7" fill="#34d399"/><circle cx="260.8" cy="210" r="7" fill="#34d399"/><circle cx="277.6" cy="210" r="7" fill="#34d399"/><circle cx="336.4" cy="210" r="7" fill="#34d399"/><text x="51" y="101" font-size="15" text-anchor="middle" fill="#fb8b8b">52%</text><text x="336" y="233" font-size="15" text-anchor="middle" fill="#34d399">86%</text><path d="M34 254H370" stroke="#64748b" stroke-width="2"/><path d="M34 250V258" stroke="#64748b" stroke-width="2"/><text x="34" y="275" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text><path d="M118 250V258" stroke="#64748b" stroke-width="2"/><text x="118" y="275" font-size="15" text-anchor="middle" fill="#a9b7c6">60%</text><path d="M202 250V258" stroke="#64748b" stroke-width="2"/><text x="202" y="275" font-size="15" text-anchor="middle" fill="#a9b7c6">70%</text><path d="M286 250V258" stroke="#64748b" stroke-width="2"/><text x="286" y="275" font-size="15" text-anchor="middle" fill="#a9b7c6">80%</text><path d="M370 250V258" stroke="#64748b" stroke-width="2"/><text x="370" y="275" font-size="15" text-anchor="middle" fill="#a9b7c6">90%</text><text x="200" y="302" font-size="15" text-anchor="middle" fill="#e6edf3">A rua é a mesma nas doze contas.</text></svg>
```

O menor dá 52%. O maior dá 86%. Nenhuma pessoa errou uma conta. A distância de 34 pontos é o tamanho do silêncio da definição, e ela só diminui quando alguém escreve as três respostas. Jessica Flake e Eiko Fried chamam atenção para o risco que isso abre na pesquisa em psicologia: decisões de medida que ninguém relata deixam espaço para escolher, de propósito ou sem perceber, a versão que mais agrada [@flake2020, p. 456-458]. Em um painel de gestão o espaço é igual, e quase nunca há revisor.

## Vizinhos com que a definição operacional se confunde
| Ideia | Pergunta que responde | Onde estudar |
|---|---|---|
| Definição operacional | Duas pessoas contariam igual? | Esta aula |
| Definição de pronto | O trabalho pode ser entregue? | [aula:dod] |
| Glossário | Que sentido a palavra tem na empresa, e quem responde por ele? | [aula:glossario] |
| Métrica única em camada semântica | O cálculo é feito uma vez só? | [aula:semantica] |
| Meta | Que número queremos, e o que ele faz com as pessoas? | [aula:goodhart] |
| Gráfico de controle | Esta variação é sinal ou é a de sempre? | [aula:controle] |

A confusão mais cara é com a quarta linha. Uma camada semântica garante que todo painel use a mesma fórmula. Se a coluna `resolvido` foi preenchida por Ana em um bairro e por Bruno no outro, a fórmula única soma as duas leituras com perfeição. O cálculo ficou idêntico. A contagem continua diferente.

# imagine
## O que a festa mostra e o que ela esconde
**Onde acerta.** As duas amigas olham a mesma sala e contam bem. A diferença está na regra, e não na atenção. É assim que a maior parte das divergências entre painéis começa, e por isso a primeira pergunta útil é "o que você contou?", antes de "quem errou?".

**Onde engana.** Na festa, dá para juntar as duas pessoas na porta e contar de novo. Em um indicador, a festa já acabou. O chamado 5 foi lido em março, o morador se mudou, a equipe trocou. O que resta é o que alguém registrou. Uma definição escrita depois pode pedir um dado que ninguém guardou, como a hora em que a luz acendeu.

**O que esconde.** A regra "todos dentro da casa ou na varanda às 20h" parece neutra. Ela tem dono e consequência. Se a contagem serve para comprar comida, o bebê sai. Se serve para saber quantas pessoas retirar em um incêndio, o bebê é o primeiro da lista. Não existe contagem certa da festa sem dizer para quê. E quem está no quintal, fora das duas contas, só descobre que ficou de fora quando a comida acaba.

# preveja
## Totais iguais permitem quase qualquer discordância
A resposta certa da previsão era 16 em 20. Vale perguntar o pior caso: sabendo só que cada pessoa contou 12 em 20, até onde a discordância poderia ir?

::: teorema Quanto dois totais iguais garantem
Duas pessoas classificam $n$ casos em sim ou não, e cada uma diz sim em $m$ deles. O número de casos em que concordam fica entre $\lvert n - 2m \rvert$ e $n$, e os dois extremos são possíveis.
:::

::: demonstracao
Chame de $a$ os casos em que as duas dizem sim. Cada uma tem $m - a$ casos de sim sozinha, então as discordâncias são $2(m-a)$ e as concordâncias são $n - 2m + 2a$. O valor de $a$ não passa de $m$. Ele também não pode ser menor que zero nem menor que $2m - n$, porque o número de casos em que as duas dizem não, $n - 2m + a$, não pode ser negativo. Com $a = m$, a concordância é $n$. Com o menor $a$ possível, ela é $n - 2m$ quando $2m \le n$ e $2m - n$ quando $2m > n$. Nos dois casos, $\lvert n - 2m \rvert$.
:::

Para Ana e Bruno, $n = 20$ e $m = 12$. O mínimo é $\lvert 20 - 24 \rvert = 4$. O empate que tranquilizou Mirela era compatível com qualquer coisa entre 100% e **20%** de concordância.

```svg alt="Linha que desce de 100% de concordância, sem trocas, até 20%, com oito trocas para cada lado. O ponto de Ana e Bruno está em duas trocas e 80%" legenda="Siga a linha da esquerda para a direita. Cada passo acrescenta um caso que só Ana marcou e outro que só Bruno marcou. O total de cada pessoa nunca muda, e a concordância cai até 20%."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Os totais são 12 e 12 em todos os pontos</text><path d="M48 44V220H382" fill="none" stroke="#64748b" stroke-width="2"/><text x="43" y="191.0" font-size="15" text-anchor="end" fill="#a9b7c6">20</text><path d="M48 186H376" stroke="#263241" stroke-width="1.5"/><text x="43" y="123.0" font-size="15" text-anchor="end" fill="#a9b7c6">60</text><path d="M48 118H376" stroke="#263241" stroke-width="1.5"/><text x="43" y="55.0" font-size="15" text-anchor="end" fill="#a9b7c6">100</text><path d="M48 50H376" stroke="#263241" stroke-width="1.5"/><path d="M62 50L366 186" stroke="#6aaeff" stroke-width="3"/><circle cx="62" cy="50" r="5" fill="#6aaeff"/><text x="62" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><circle cx="100" cy="67" r="5" fill="#6aaeff"/><text x="100" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><circle cx="138" cy="84" r="8" fill="#facc15"/><text x="138" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><circle cx="176" cy="101" r="5" fill="#6aaeff"/><text x="176" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><circle cx="214" cy="118" r="5" fill="#6aaeff"/><text x="214" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><circle cx="252" cy="135" r="5" fill="#6aaeff"/><text x="252" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><circle cx="290" cy="152" r="5" fill="#6aaeff"/><text x="290" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><circle cx="328" cy="169" r="5" fill="#6aaeff"/><text x="328" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><circle cx="366" cy="186" r="5" fill="#6aaeff"/><text x="366" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><text x="152" y="80.0" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Ana e Bruno: 80%</text><text x="372" y="208.0" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">pior caso: 20%</text><text x="215" y="263" font-size="15" text-anchor="middle" fill="#a9b7c6">trocas para cada lado</text><text x="200" y="288" font-size="15" text-anchor="middle" fill="#e6edf3">Concordância, em %, com o mesmo empate</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M62 50L366 186"/></circle></svg>
```

O resultado tem uma leitura prática. Quando um total fica perto da metade, ele não garante quase nada. Quando quase todos os casos são sim, dois totais iguais garantem muita concordância, e mesmo assim não dizem se as duas pessoas concordam nos poucos casos de não, que costumam ser os que interessam. O desafio dos postes com risco de choque é esse caso.

## Prevemos que os outros mudam, e que nós não mudamos
Quase ninguém testa a própria constância. Gavin Abercrombie e colegas pediram a pessoas contratadas pela internet que rotulassem textos em quatro tarefas e repetissem tudo duas semanas depois. Trinta começaram, 16 terminaram as duas rodadas. Em média, cada uma repetiu a própria resposta em 74,2% dos itens [@abercrombie2025, p. 4]. Entre pessoas diferentes, a concordância foi de 66,7%.

Leia com cuidado antes de citar. Os 50 itens de cada tarefa foram escolhidos por já terem gerado discordância, então o número não vale para itens comuns. A amostra é pequena e toda dos Estados Unidos. O que o estudo mostra bem é que uma parte do desacordo entre Ana e Bruno pode existir dentro da própria Ana. A mesma equipe procurou quem relata essa medida na sua área: 56 publicações em mais de 80 mil [@abercrombie2025, p. 2].

Mary McHugh, na fonte que a primeira passada já citava, registra o mesmo tipo de surpresa na saúde: em um estudo sobre leitura de radiografias de densidade óssea, a concordância de cada pessoa consigo mesma foi de 0,15 a 0,90 [@mchugh2012].

## Prevemos que o mesmo nome traz a mesma conta
Equipes de software gostam de comparar o tempo que uma mudança leva até chegar a quem usa. Duas ferramentas conhecidas publicam como calculam esse tempo. As páginas foram lidas em 28 de dezembro de 2026.

| | GitLab | Datadog |
|---|---|---|
| O relógio começa | quando alguém aceita a mudança e a junta ao ramo principal [@gitlab2026] | quando a pessoa grava a mudança, no *commit* [@datadog2026] |
| O relógio termina | quando ela roda em produção | quando a implantação termina |
| Tempo de revisão | fica fora | fica dentro |

Uma equipe que revisa com calma por três dias e implanta em uma hora tem "uma hora" em uma ferramenta e "três dias" na outra. As duas documentações são honestas. O erro acontece na sala, quando alguém compara a equipe A, que usa a primeira, com a equipe B, que usa a segunda. O que essas medidas são e como usá-las é assunto de [aula:dora]. Aqui fica a regra: **antes de comparar dois números com o mesmo nome, leia onde cada relógio começa e termina.**

# rodar
## O teste em sete passos, com o motivo de cada um
A conversa entre Ana, Bruno e Mirela resolveu um caso. Para repetir o teste todo trimestre, a prefeitura precisa de um roteiro. Os três primeiros requisitos vêm das recomendações de Krippendorff, resumidas por Artstein e Poesio: instruções completas e fixadas antes, critério escrito para escolher quem lê e leitura independente [@artstein2008, p. 574-575]. O restante é proposta da aula.

1. **Congele o texto.** A definição testada é a que está no papel hoje. Se alguém ajustar a regra no meio da leitura, metade dos casos foi lida com uma regra e metade com outra.
2. **Escolha quem lê pelo critério de quem lerá depois.** Se o painel será alimentado por atendentes, atendentes fazem o teste. Quem escreveu a regra não serve: concorda consigo por lembrar o que quis dizer, e não pelo que escreveu.
3. **Sorteie os casos.** Hayes e Krippendorff pedem uma amostra ao acaso, ou próxima disso, do conjunto cuja qualidade está em questão [@hayes2007]. Vinte casos escolhidos por quem conhece o assunto costumam ser os mais claros.
4. **Leiam em separado.** Conversar antes da comparação mede a capacidade de convencer, e não a clareza do texto.
5. **Registre caso a caso.** Anotar só o total por bairro destrói a informação de que você precisa. A tese de Dagmar Vituri, contada mais adiante, tropeçou nisso.
6. **Abra as divergências juntas.** Para cada uma, pergunte: faltou regra, a regra foi lida de dois jeitos ou alguém se distraiu? Só a terceira é da pessoa.
7. **Reescreva e teste com casos novos.** Repetir com os mesmos 20 mede memória.

Repare onde está a maior parte do ganho. O índice, no passo cinco, diz **se** há problema. O passo seis diz **qual** é. Uma equipe com pouco tempo pode ficar sem o índice. Sem a conversa caso a caso, o teste vira um carimbo.

## As quatro divergências, abertas uma a uma
O passo seis é o que mais ensina e o que mais se pula. Veja como ele ficaria para os quatro chamados. A primeira linha está na história da primeira passada; as outras três completam o caso fictício.

| Chamado | Ana | Bruno | O que cada um contou | Causa | O que muda no texto |
|---|---|---|---|---|---|
| 5 | sim | não | Ela, o serviço fechado; ele, a moradora que ligou depois | Leitura dupla | "Resolvido" passa a ser luz acesa |
| 8 | não | sim | A luz voltou no 6º dia; ela contou o prazo, ele não | Falta de regra | O prazo entra na definição |
| 11 | sim | não | O poste acendeu e apagou de novo na mesma semana | Falta de regra | Continua acesa 7 noites depois |
| 17 | não | sim | Ela pulou uma linha da folha | Distração | Nada; vale corrigir a resposta |

Três das quatro pedem mudança no texto. Uma pede desculpa e um café. Se a equipe tivesse ficado com o índice de 0,58, a conclusão natural seria "precisamos treinar as pessoas". Treinar Ana e Bruno sem mudar a frase ensinaria os dois a adivinhar melhor o que Mirela queria, e a próxima atendente começaria do zero.

O chamado 11 merece atenção. A definição que Mirela escreveu no fim da conversa ainda não resolve esse caso: a luz acendeu e foi confirmada. A próxima parte volta a ele.

## O que "acaso" quer dizer dentro do índice
A primeira passada mostrou a conta do kappa: 80% de acordo, 52% esperados por acaso, 0,58 no fim. Os 52% não são um fato da natureza. Eles saem de um modelo, e modelos diferentes dão índices diferentes. Todos usam a mesma forma:

$$ \text{índice} = \frac{P_o - P_e}{1 - P_e} $$

$P_o$ é a concordância observada e $P_e$ é a que se esperaria por acaso. O que muda é a história contada sobre o acaso [@artstein2008, p. 559-562].

| Índice | O que "responder ao acaso" significa | $P_e$ de Ana e Bruno | Resultado |
|---|---|---|---|
| S, de Bennett e colegas | Cada resposta tem a mesma chance, como cara ou coroa | $0{,}50$ | $0{,}60$ |
| Pi, de Scott | As duas pessoas seguem uma proporção comum de sim | $0{,}52$ | $0{,}58$ |
| Kappa, de Cohen | Cada pessoa mantém a própria proporção de sim | $0{,}52$ | $0{,}58$ |

Pi e kappa empataram porque Ana e Bruno disseram sim o mesmo número de vezes. Quando as proporções se afastam, o kappa fica um pouco acima. Artstein e Poesio dizem que a escolha depende da pergunta, e não do tamanho da diferença. Se você quer saber se **o texto** funciona com quaisquer leitoras, use um índice de proporção comum, como o pi ou o alfa de Krippendorff. Se quer estudar **estas duas** pessoas, o kappa responde [@artstein2008, p. 570-572]. Na prática, os dois números costumam ficar próximos.

O alfa merece uma menção porque resolve dois incômodos do dia a dia: aceita mais de duas pessoas e aceita casos que alguém deixou em branco [@hayes2007]. Também permite dizer que confundir "grave" com "médio" é menos sério que confundir "grave" com "leve". Em troca, quem usa pesos precisa defendê-los, porque o resultado muda com eles.

## Com 20 casos, o 0,58 é quase um palpite
Um índice calculado em poucos casos balança muito. Existe uma aproximação para o tamanho do balanço, que trata o acaso esperado como fixo:

$$ \text{erro padrão} \approx \frac{1}{1 - P_e}\sqrt{\frac{P_o\,(1 - P_o)}{n}} $$

Com $P_o = 0{,}80$, $P_e = 0{,}52$ e $n = 20$, o erro padrão é $0{,}186$. A faixa de 95% vai de $0{,}22$ a $0{,}95$. Refizemos a conta por outro caminho, sorteando 20 mil vezes vinte chamados com reposição entre os de Ana e Bruno, e a faixa ficou entre $0{,}17$ e $0{,}90$. Os dois caminhos contam a mesma história: com vinte casos, "acordo fraco" e "acordo quase total" cabem no mesmo resultado.

| Casos lidos | Margem de 95% em torno de 0,58 | O que dá para afirmar |
|---|---|---|
| 20 | mais ou menos 0,37 | Há divergência; abra os casos |
| 50 | mais ou menos 0,23 | Ainda serve mais para conversar que para comparar |
| 100 | mais ou menos 0,16 | Dá para distinguir um texto ruim de um bom |
| 200 | mais ou menos 0,12 | Dá para acompanhar de um ano para o outro |

A tabela vale para estas proporções e usa a mesma aproximação. Um tutorial de 2026, voltado à saúde mental, chega a uma ordem parecida por outra pergunta: para mostrar que a concordância passa de 0,60 quando a verdadeira é 0,75, com o diagnóstico presente em 40% das pessoas, seriam cerca de 177 [@madadizadeh2026]. Mohamad Bujang e Nurakmal Baharum fizeram tabelas para muitas combinações e acharam mínimos de 2 a 927 casos [@bujang2017]. Não existe um número mágico. Existe a pergunta "que erro eu aceito?".

A decisão da primeira passada, reler 50 chamados por trimestre, é defensável com essa tabela na mão. Ela **não** permite anunciar que o índice subiu de 0,58 para 0,65. Permite achar buracos no texto. Quantos?

## Cinquenta chamados acham os buracos comuns e deixam passar os raros
Imagine que a regra tenha um furo que atinge uma fração $f$ dos chamados, como o caso sem confirmação. A chance de nenhum deles aparecer em $n$ chamados sorteados é $(1-f)^n$.

| O furo atinge | Chance de não aparecer em 20 | Em 50 | Em 100 |
|---|---|---|---|
| 10% dos chamados | 12% | 0,5% | perto de zero |
| 5% | 36% | 8% | 0,6% |
| 2% | 67% | 36% | 13% |

Com 50 chamados, um furo que atinge um caso em cada vinte aparece em 92% das vezes. Um que atinge um em cada cinquenta escapa em mais de um terço das vezes. E se nada apareceu? Resolver $(1-f)^{50} = 0{,}05$ dá $f \approx 0{,}058$. A frase honesta para o relatório é: "não achamos caso sem resposta em 50; ainda pode haver até uns 6%".

## Casos raros precisam ser procurados de propósito
Postes com risco de choque talvez sejam 1% dos chamados. Em 50 sorteados, a expectativa é de meio caso, e em 60% das vezes não virá nenhum. O sorteio puro nunca testará a parte da definição que mais importa.

A saída é sortear **dentro** de grupos: por exemplo, 25 chamados com palavras como "faísca", "fio" ou "choque" e 25 dos demais. A inspetoria de polícia da Inglaterra e do País de Gales fez isso em 2014 ao conferir registros de crimes: escolheu proporcionalmente mais casos de roubo e de crimes sexuais, que eram poucos, e depois deu a cada grupo o peso certo na conta nacional [@hmic2014, p. 105].

O peso não é detalhe. Um índice calculado na amostra enriquecida não vale para a cidade, porque o kappa muda quando muda a proporção de casos. Relate os dois grupos em separado e reserve o número geral para a amostra ponderada. A próxima parte mostra por que o índice se move.

::: experimento Meça a clareza da sua definição em uma hora
Escolha um indicador que você usa e que alguém preenche à mão. Copie a definição para uma folha, sem comentar nada. Sorteie 30 registros e apague a resposta. Peça a duas pessoas que os classifiquem em separado, com uma terceira opção: "o texto não me diz". Depois conte três coisas: em quantos concordaram, em quantos cada uma usou a terceira opção e quantos dos registros batem com o que está no sistema. A terceira opção costuma ensinar mais que as outras. Ela mostra onde as pessoas vinham preenchendo o vazio em silêncio, como Bruno fez no chamado C.
:::

# linhas
## A definição nova, lida palavra por palavra
Mirela escreveu: "resolvido é luz acesa, confirmada por morador ou sensor, em até 5 dias". Ficou muito melhor que "resolvido". Faça com ela o que Shewhart fez com a instrução do manual de física: leia cada pedaço procurando onde duas pessoas honestas se separam.

| Trecho | Leituras possíveis | Regra que fecha |
|---|---|---|
| "resolvido" | O chamado ou o poste? Três moradoras avisaram do mesmo poste | Unidade é o poste por ocorrência; avisos repetidos se juntam |
| "luz acesa" | Acesa uma vez ou acesa até quando? | Continua acesa 7 noites depois |
| "confirmada" | Por quem? Qualquer resposta serve? | Resposta de quem avisou, de outra pessoa da rua ou do sensor |
| "em até 5 dias" | Os 5 dias valem para acender ou para confirmar? | Para acender; a confirmação pode chegar até o dia 10 |
| "5 dias" | Corridos ou úteis? | Corridos, porque a rua fica escura também no domingo |
| desde quando | Do aviso, do registro ou da visita? | Do primeiro aviso recebido, por qualquer canal |
| sem confirmação | Sim, não ou fora? | Categoria própria, sempre visível |

São sete decisões. As respostas da terceira coluna são uma proposta para o caso fictício. Outra cidade pode escolher diferente e ter razão. O que não pode é não escolher.

E a definição continua incompleta, como Shewhart avisou. O que é "outra pessoa da rua"? Quem mora na esquina conta? Em algum ponto se para. O critério de parada é prático: **pare quando o próximo detalhe não mudar nenhum caso da amostra.** Se a dúvida da esquina apareceu em 1 de 50 chamados, escreva a regra. Se nunca apareceu, deixe para quando aparecer.

## A ficha preenchida
Esta ficha cabe em uma página e responde às seis partes da definição. Os três últimos campos vêm da conversa com o painel: sem eles, o texto envelhece sem que ninguém perceba.

| Campo | Exemplo |
|---|---|
| Nome | Postes com luz restabelecida no prazo |
| Decisão que alimenta | Cobrar a empresa contratada e reforçar equipes por bairro |
| Unidade | Um poste em uma ocorrência |
| Entra | Luz acesa em até 5 dias corridos do primeiro aviso, ainda acesa 7 noites depois |
| Não entra | Poste novo, poda, luz de praça privada |
| Como se olha | Sensor, onde existe; onde não existe, mensagem a quem avisou e uma ligação |
| Quando não dá para saber | "Sem confirmação", contado e publicado por bairro |
| Conta | Restabelecidos no prazo ÷ total de ocorrências, com os três números à vista |
| Quando o mês fecha | 20 dias depois do último dia do mês |
| Concordância medida | 50 ocorrências, duas atendentes, março de 2027 |
| Quem responde e versão | Mirela; versão 3, de 02/01/2027; muda só no início do trimestre |

"Quando o mês fecha" é o campo mais esquecido. Um chamado do dia 30 ainda tem 5 dias para acender e mais alguns para confirmar. Quem publica no dia 1º mostra um mês pela metade. A parte sobre falhas traz um caso brasileiro em que esse detalhe faz o último ano parecer outro.

## O nome mudou, e isso também é parte da definição
A ficha diz "luz restabelecida no prazo", e não "resolvido". A troca é deliberada. Oswalcir Azevedo, em tese na Universidade de São Paulo sobre registros de enfermagem, escreveu duas definições para cada item: a **conceitual**, que diz o que a ideia é, e a **operacional**, que diz como se observa [@azevedo2020]. As duas foram julgadas por especialistas antes de qualquer medida.

A separação evita o defeito que Gillies apontou em Bridgman. "Resolvido" fica na linha conceitual: a rua voltou a ser segura à noite. "Luz restabelecida no prazo" fica na operacional. Se um dia a luz estiver acesa e a rua continuar perigosa por causa de uma árvore, a primeira linha acusa a segunda. Quando as duas têm o mesmo nome, ninguém percebe a distância.

## O caso sem resposta tem limites que dá para calcular
Pôr os chamados sem confirmação em uma categoria própria parece fugir da pergunta. Na verdade, permite uma conta que as outras opções escondem. Suponha 100 ocorrências: 60 com luz confirmada, 15 com escuridão confirmada e 25 sem confirmação.

- No pior caso, os 25 estão escuros: a taxa verdadeira é 60%.
- No melhor caso, os 25 estão acesos: é 85%.
- Quem descarta os 25 publica $60 \div 75 = 80\%$ e está supondo, sem dizer, que os que não responderam são iguais aos que responderam.

A faixa de 60% a 85% é larga e verdadeira. Ela também diz o que fazer: a largura é igual à fração sem confirmação, então cada resposta a mais estreita a faixa. O número único de 80% não pede nada a ninguém.

Quem costuma ficar sem confirmar? Quem avisou por um telefone emprestado, quem trabalha à noite, quem já desistiu de responder à prefeitura. Se esses 25 se concentram em dois bairros, a taxa de 80% está escondendo justamente os lugares que o painel deveria mostrar. Por isso a ficha manda publicar a categoria por bairro.

## Por que o kappa despenca quando o caso é raro
No desafio dos postes perigosos, 90% de acordo deu kappa negativo. Alvan Feinstein e Domenic Cicchetti chamaram de paradoxo o encontro de concordância alta com kappa baixo [@feinstein1990]. Dá para demonstrar de onde ele vem, com um modelo pequeno.

::: teorema O índice cai com a raridade, mesmo com leitoras igualmente boas
Um caso é "sim" de verdade com probabilidade $\pi$. Duas pessoas leem sem se falar. Cada uma acerta um "sim" com probabilidade $s$ e acerta um "não" com probabilidade $e$. Se $q = \pi s + (1-\pi)(1-e)$ é a chance de cada uma dizer sim, então

$$ \kappa = \frac{\pi(1-\pi)\,(s + e - 1)^2}{q(1-q)} $$
:::

::: demonstracao
As duas têm a mesma chance $q$ de dizer sim. Se $p$ é a chance de ambas dizerem sim, a concordância é $P_o = 1 - 2q + 2p$. Por acaso, seria $P_e = 1 - 2q + 2q^2$. Logo $P_o - P_e = 2(p - q^2)$ e $1 - P_e = 2q(1-q)$, o que dá $\kappa = (p - q^2)/(q(1-q))$.

Falta calcular $p - q^2$. Fixado o caso, as respostas são independentes. A chance de ambas dizerem sim é $s^2$ quando o caso é sim e $(1-e)^2$ quando é não, então $p = \pi s^2 + (1-\pi)(1-e)^2$. Essa é a média do quadrado de uma quantidade que vale $s$ com probabilidade $\pi$ e $1-e$ com probabilidade $1-\pi$; $q$ é a média dela. A média do quadrado menos o quadrado da média é a variância, que para dois valores vale $\pi(1-\pi)$ vezes a distância entre eles ao quadrado. A distância é $s - (1-e) = s + e - 1$.
:::

Ponha números. Duas leitoras que acertam 90% dos sim e 90% dos não concordam em 82% dos casos **sempre**, seja o caso comum ou raro. O kappa, não:

```svg alt="Linha tracejada reta em 82% de concordância e linha do kappa descendo de 0,64 a 0,07 conforme os casos ficam raros" legenda="As duas pessoas acertam 90% em todos os pontos. A linha tracejada mostra a concordância. A cheia mostra o kappa. Compare índices só entre conjuntos com raridade parecida."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">As mesmas leitoras, casos cada vez mais raros</text><path d="M46 36V210H384" fill="none" stroke="#64748b" stroke-width="2"/><path d="M70 71H366" stroke="#34d399" stroke-width="3" stroke-dasharray="9 5"/><text x="218" y="60.599999999999994" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">concordância: 82% sempre</text><path d="M70 101L145 120L220 144L295 168L366 198" fill="none" stroke="#facc15" stroke-width="3"/><circle cx="70" cy="101" r="6" fill="#facc15"/><text x="74" y="125.2" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">0,64</text><text x="70" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text><circle cx="145" cy="120" r="6" fill="#facc15"/><text x="149" y="143.89999999999998" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">0,53</text><text x="145" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">20%</text><circle cx="220" cy="144" r="6" fill="#facc15"/><text x="224" y="167.7" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">0,39</text><text x="220" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">10%</text><circle cx="295" cy="168" r="6" fill="#facc15"/><text x="299" y="191.5" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">0,25</text><text x="295" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">5%</text><circle cx="366" cy="198" r="6" fill="#facc15"/><text x="360" y="186.1" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">0,07</text><text x="366" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">1%</text><text x="215" y="253" font-size="15" text-anchor="middle" fill="#a9b7c6">casos que são sim de verdade</text><text x="200" y="279" font-size="15" text-anchor="middle" fill="#e6edf3">O kappa cai porque o problema ficou mais difícil.</text></svg>
```

| Casos "sim" de verdade | Concordância | Kappa |
|---|---|---|
| 50% | 82% | 0,64 |
| 20% | 82% | 0,53 |
| 10% | 82% | 0,39 |
| 5% | 82% | 0,25 |
| 1% | 82% | 0,07 |

As pessoas não pioraram. O problema ficou mais difícil. Quando só 1% dos postes é perigoso, dez erros em cada cem postes comuns geram muito mais alarme falso do que acerto. Artstein e Poesio defendem o índice por isso: ser confiável é saber **distinguir**, e com uma categoria dominante é possível concordar muito sem distinguir nada. Para casos raros, mostram, o kappa fica perto da fração dos sim de uma pessoa que a outra confirmou [@artstein2008, p. 573-574].

Kilem Gwet discorda do conserto. Para ele o defeito está no cálculo do acaso, e propôs outro coeficiente, chamado AC1, que se mantém mais estável nessas situações [@gwet2008]. Um grupo que comparou os dois em 67 pacientes na Tailândia encontrou médias de 0,82 para o kappa e 0,95 para o AC1, e preferiu o segundo [@wongpakaran2013]. O próprio Gwet assina o estudo. Repare no que a comparação não prova. Um índice mais alto não é um índice mais verdadeiro. No caso dos postes, uma medida que resistisse à raridade diria que está tudo bem, e nenhum poste perigoso teria sido visto pelas duas pessoas.

**O que fazer na segunda-feira:** mostre a tabela de quatro casas. Ela traz a concordância nos sim, a concordância nos não e a raridade. O índice é um resumo dela, e um resumo é útil depois que a tabela já está na mesa.

## O que a leitura diferente faz com a comparação entre bairros
A definição frouxa causa dois estragos distintos, e eles pedem respostas opostas. Chame de $t$ a taxa verdadeira de postes acesos. Quem lê acerta os acesos com probabilidade $s$ e os apagados com probabilidade $e$. A taxa que sai no painel é:

$$ r = t\,s + (1 - t)(1 - e) = (1 - e) + t\,(s + e - 1) $$

**Quando todos leem igual, e mal, a diferença encolhe.** Se $s = 0{,}90$ e $e = 0{,}80$ nos dois bairros, taxas verdadeiras de 80% e 60% aparecem como 76% e 62%. Os 20 pontos viraram 14, porque a diferença é multiplicada por $s + e - 1 = 0{,}7$. A ordem está certa. O tamanho, não. Uma melhora real pode parecer fraca demais para continuar.

**Quando cada bairro lê do seu jeito, a diferença é fabricada.** Dois bairros com exatamente 70% de postes acesos. No primeiro, a leitura é generosa: $s = 0{,}95$ e $e = 0{,}70$. No segundo, é rigorosa: $s = 0{,}90$ e $e = 0{,}95$. O painel mostra 75,5% e 64,5%. Onze pontos de distância saíram inteiros da regra que cada equipe tinha na cabeça.

O primeiro estrago é um viés conservador. O segundo premia e pune por acidente. Por isso vale mais ter **uma regra mediana usada por todos** do que duas regras ótimas e diferentes, quando o objetivo é comparar. Quando o objetivo é encontrar cada poste perigoso, a preferência se inverte: um bairro que lê com mais rigor deve continuar.

## Trocar a regra sem perder a história
A primeira passada mandou anotar a data e não ligar as duas séries. Falta o que pôr no lugar. O melhor é uma **ponte**: um conjunto de casos lido pelas duas regras.

Mirela sorteia 200 chamados do último ano e aplica as duas. Números inventados:

| | Regra nova: sim | Regra nova: não | Total |
|---|---|---|---|
| Regra antiga: sim | 115 | 45 | 160 |
| Regra antiga: não | 5 | 35 | 40 |
| Total | 120 | 80 | 200 |

A regra antiga dá 80%, e a nova, 60%. A diferença de 20 pontos vem de $45 - 5 = 40$ chamados. Como os mesmos casos foram lidos duas vezes, o erro padrão sai das casas em que as regras discordam:

$$ \frac{1}{n}\sqrt{(b + c) - \frac{(b - c)^2}{n}} = \frac{1}{200}\sqrt{50 - \frac{1600}{200}} \approx 0{,}032 $$

A faixa de 95% vai de 13,6 a 26,4 pontos. A nota do painel pode dizer: "a regra mudou em 2 de janeiro; nos mesmos 200 chamados, a nova dá cerca de 20 pontos a menos, com margem de 6".

Três avisos completam a ponte.

1. **A diferença não é uma constante para descontar do passado inteiro.** Ela depende da mistura de casos. Se há três anos havia menos sensores, a distância entre as regras era outra. Use a ponte para explicar o degrau, e não para reescrever dez anos.
2. **As 5 trocas na direção contrária merecem ser abertas.** São chamados que a regra antiga dizia não resolvidos e a nova diz que sim. Costumam revelar um erro de registro que ninguém procurava.
3. **Só dá para reler o que foi guardado.** Se a hora em que a luz acendeu nunca foi registrada, não há ponte, e a frase correta é "a série começa aqui".

Alain Desrosières descreve a mesma escolha entre países europeus que queriam estatísticas comparáveis. Dá para combinar a definição do **resultado** e deixar cada país medir com os seus meios. Ou dá para padronizar também o **processo**, da pergunta à coleta, o que é mais ambicioso [@desrosieres2000]. O segundo caminho custa mais. A próxima parte mostra um caso em que o primeiro não foi suficiente.

# quebre
## A mesma definição, a mesma cidade, e dois números de desemprego
A regra da prefeitura falhou porque faltava um caso. Dá vontade de concluir que uma definição completa resolve. O Brasil fez esse teste sem querer.

Em 2014, o IBGE passou a divulgar uma pesquisa nova, a Pnad Contínua, enquanto ainda mantinha a antiga, a PME, em seis regiões metropolitanas. As taxas de desocupação ficavam sempre pelo menos 1,5 ponto acima na pesquisa nova. Carlos Henrique Corseuil e Lauro Ramos, do Ipea, foram procurar a causa [@corseuil2015, p. 19-20]. Eles eliminaram as explicações uma a uma, usando a Pnad anual de 2012 e 2013.

- **A definição de trabalho?** Praticamente a mesma. Refizeram a conta com a mesma regra e o mesmo prazo de 30 dias para procura de emprego.
- **A idade?** Igualaram em 14 anos ou mais.
- **O território?** Compararam as mesmas seis regiões. A PME dava 5,4% em 2012; a Pnad, 8,0%. Em Salvador, 6,2% contra 13,5% [@corseuil2015, p. 22].
- **As pessoas sorteadas?** Recalcularam com os pesos por idade, estudo e gênero. A diferença quase não mudou.

Duas suspeitas sobraram. A PME voltava ao mesmo domicílio até oito vezes, e há evidência de que as pessoas passam a ser classificadas como desocupadas com menos frequência a cada nova visita. Usar só a primeira entrevista aproximou as taxas, sem juntá-las. O restante, dizem, deve estar no questionário e no trabalho de campo: a ordem das perguntas, as palavras, a orientação a quem entrevista [@corseuil2015, p. 23-24]. A nota não testou essa última parte. Ela chegou lá por eliminação.

A lição corrige a ideia de que o texto resolve sozinho. Entre a definição e o número existem camadas, e cada uma pode separar duas medidas que concordam no papel.

```svg alt="Seis caixas em sequência: ideia, definição, idade e território, visitas repetidas, pergunta e campo, e o número, 5,4% contra 8,0%" legenda="Leia de cima para baixo. As caixas tracejadas são onde a PME e a Pnad se separaram ou podem ter se separado. A nota do Ipea eliminou as de cima e não testou a pergunta."
<svg viewBox="0 0 400 382" font-family="system-ui"><rect width="400" height="382" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Da ideia ao número, há camadas</text><rect x="16" y="40" width="190" height="36" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="111" y="63" font-size="15" text-anchor="middle" fill="#e6edf3">desemprego</text><text x="220" y="63" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">a mesma ideia</text><path d="M111 76V86" stroke="#94a3b8" stroke-width="2.5"/><path d="M111 92l-6 -8h12z" fill="#94a3b8"/><rect x="16" y="92" width="190" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="111" y="115" font-size="15" text-anchor="middle" fill="#e6edf3">definição escrita</text><text x="220" y="115" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">igual</text><path d="M111 128V138" stroke="#94a3b8" stroke-width="2.5"/><path d="M111 144l-6 -8h12z" fill="#94a3b8"/><rect x="16" y="144" width="190" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="111" y="167" font-size="15" text-anchor="middle" fill="#e6edf3">idade e território</text><text x="220" y="167" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">igualados</text><path d="M111 180V190" stroke="#94a3b8" stroke-width="2.5"/><path d="M111 196l-6 -8h12z" fill="#94a3b8"/><rect x="16" y="196" width="190" height="36" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 4"/><text x="111" y="219" font-size="15" text-anchor="middle" fill="#e6edf3">visitas repetidas</text><text x="220" y="219" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">diferentes</text><path d="M111 232V242" stroke="#94a3b8" stroke-width="2.5"/><path d="M111 248l-6 -8h12z" fill="#94a3b8"/><rect x="16" y="248" width="190" height="36" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 4"/><text x="111" y="271" font-size="15" text-anchor="middle" fill="#e6edf3">pergunta e campo</text><text x="220" y="271" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">suspeita restante</text><path d="M111 284V294" stroke="#94a3b8" stroke-width="2.5"/><path d="M111 300l-6 -8h12z" fill="#94a3b8"/><rect x="16" y="300" width="190" height="36" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="111" y="323" font-size="15" text-anchor="middle" fill="#e6edf3">número de 2012</text><text x="220" y="323" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">5,4% e 8,0%</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M26 48V328"/></circle><text x="200" y="368" font-size="15" text-anchor="middle" fill="#e6edf3">Combinar o texto não combina o resto.</text></svg>
```

Para a prefeitura: duas atendentes podem usar a mesma ficha e obter respostas diferentes porque uma pergunta "a luz voltou?" e a outra pergunta "está tudo certo por aí?". A pergunta feita ao morador faz parte da definição e precisa estar na ficha.

## Quando a diferença é de propósito
Nem toda divergência é falha. No Distrito Federal, outra pesquisa, a PED, convivia com a Pnad Contínua e dava números próprios. Uma nota da Codeplan comparou os conceitos. A PED conta como desocupada também a pessoa que faz um bico precário enquanto procura outro trabalho e a que desistiu de procurar por desânimo. A Pnad Contínua coloca a primeira entre as ocupadas e a segunda fora da força de trabalho [@codeplan2020, p. 9-10].

Qual está certa? A pergunta está mal feita. Uma medida responde "quanta gente está disponível e procurando agora?", o que ajuda a ler o ritmo da economia. A outra responde "a quanta gente falta trabalho de verdade?", o que ajuda a dimensionar o sofrimento e a política social. O erro seria escolher, a cada mês, a que dá o título melhor. O remédio é publicar as duas com nomes diferentes, como a prefeitura faria com "serviço fechado" e "luz confirmada".

## A ordem dos hospitais virou de cabeça para baixo
Hospitais dos Estados Unidos publicam a taxa de infecção ligada a cateter. Há uma definição nacional, longa e detalhada, aplicada por profissionais treinadas. Michael Lin e colegas compararam o que essas profissionais registravam com o resultado de um programa que aplicava uma adaptação das mesmas regras aos prontuários, em 20 UTIs de 4 centros médicos, entre 2004 e 2007 [@lin2010].

No conjunto, a ligação entre as duas medidas foi fraca, com correlação de 0,34. Em um dos centros foi de 0,83, em outro, de 0,10. O resultado que assusta é o da classificação. O centro com a **menor** taxa pelo método tradicional, 2,4 por mil dias de cateter, tinha a **maior** pelo programa, 12,6. Quem escolhesse hospital pela tabela pública poderia estar escolhendo a equipe que lia a regra de modo mais restrito.

O próprio artigo avisa que o programa não é a verdade: não existe um padrão perfeito para esse diagnóstico, e os quatro centros eram universitários e interessados no tema. O que ele sustenta é mais estreito e suficiente. A leitura da definição variava de um lugar para outro, e a variação era grande o bastante para trocar a ordem. É a segunda conta da parte anterior, a da diferença fabricada, com vidas no lugar de postes.

## O registro perfeito dos casos que chegaram a ser registrados
A definição pode estar escrita, ser clara e não ser aplicada. Na Inglaterra e no País de Gales, a regra diz que a polícia registra um crime quando, pelo que foi relatado, é mais provável que ele tenha ocorrido do que não. A inspetoria revisou 10.267 relatos entre 2013 e 2014 [@hmic2014, p. 48]. Estimou que 19% dos crimes relatados não eram registrados: mais de 800 mil por ano. Nos crimes sexuais, 26%; na violência contra a pessoa, 33% [@hmic2014, p. 49]. Meses antes, em janeiro de 2014, a autoridade estatística já havia retirado desses dados o selo de estatística nacional [@hmic2014, p. 26].

Agora o detalhe que muda o jeito de testar. Entre os crimes **registrados**, 96% estavam na categoria certa [@hmic2014, p. 49]. Quem fizesse o teste das duas pessoas sorteando casos do banco de crimes concluiria que tudo ia bem. O problema estava nos casos que nunca entraram no banco. A inspetoria os achou porque sorteou os **relatos**, e não os crimes, e ouviu as ligações.

O relatório atribui a falha sobretudo a supervisão fraca e a desconhecimento das regras. Sobre a pressão por metas, foi cuidadoso: muita gente a mencionou, algumas forças admitiram que no passado ela distorceu registros, e ninguém apresentou prova firme de casos recentes [@hmic2014, p. 20].

**Para o seu teste:** sorteie um passo antes. Se o indicador conta chamados resolvidos, sorteie ligações recebidas. Se conta incidentes, sorteie alertas. A definição de entrada é a que ninguém confere, porque os casos perdidos não reclamam na planilha.

## Duzentos e doze dias sem acidente, e trinta e um curativos
Adauto cortou a mão com uma chapa às 10h20. Sete pontos. Não foi para casa: passou três dias conferindo parafusos no almoxarifado. Pergunte a quatro pessoas da obra, um parque eólico fictício, se houve um acidente.

| Quem responde | Resposta | O que está contando |
|---|---|---|
| Túlio, gerente da obra | "Não. Ninguém foi afastado" | Dias de trabalho perdidos |
| Iracema, técnica de enfermagem | "Sim. Sete pontos" | Ferimento que precisou de tratamento |
| Norma, diretora de operações | "O que diz a placa?" | O número que o cliente vê |
| Adauto | "Não põe aí, não" | Quatrocentos reais |

Os quatrocentos reais são o prêmio de cada pessoa da equipe se o ano fechar com a placa intacta. Ela diz: **212 dias sem acidente**.

### A gaveta de Iracema
No mesmo período, ela fez 31 atendimentos. Nove eram dor de cabeça e casos que nada tinham com o serviço. Dos outros 22, 6 foram ao hospital e voltaram, e 16 ela tratou ali. A placa mostra zero. Com 480 pessoas em 150 dias de 8 horas, são 576 mil horas. Vinte e dois casos dão 7,6 para cada 200 mil horas, que é o que 100 pessoas trabalham em um ano de 2 mil horas.

Pelo teste desta aula, a definição da placa é ótima. Duas pessoas que lessem as 31 fichas procurando "afastamento" dariam zero, as duas. **Concordância total sobre uma pergunta que esconde 22 pessoas.**

Túlio não fraudou nada. Recebeu essa definição pronta do contrato, e ela tem lógica: afastamento se comprova com papel. O concorrente dele usa a mesma. Se só ele mudar, a sua obra parecerá, na planilha do cliente, a pior das cinco. Iracema, por seu lado, perguntou duas vezes o que fazer com a gaveta e ouviu "guarda". Adauto não quer mentir. Não quer ser o homem que custou quatrocentos reais a 60 colegas.

### O que não está em discussão
Uma definição de painel é escolha da empresa. A comunicação legal não é. No Brasil, a empresa tem de comunicar o acidente de trabalho ao INSS até o dia útil seguinte; se ela não o fizer, a própria pessoa pode registrar [@cat2026]. Que casos se enquadram é pergunta para quem responde por segurança do trabalho e para o jurídico, com cada ficha na mão. Foi o primeiro telefonema de Norma, antes de qualquer conversa sobre a placa. E Adauto precisa saber disso por alguém que não seja o chefe do prêmio.

### O dia em que o número piora
Sobrava a placa. Norma podia trocá-la pela taxa nova na segunda, e Túlio apareceria como o gerente que deixou 22 pessoas se ferirem em um mês. Podia esperar o próximo contrato. Fez uma ponte, como a da troca de regra desta aula: publicou as duas medidas do mesmo período, a antiga e a nova, com uma frase assinada por ela. "A obra não piorou em maio. Passamos a contar quem já estava ferido." E tirou o prêmio de cima do número. O dinheiro foi para uma lista combinada com a equipe: riscos relatados e consertados no prazo.

**O preço.** O cliente pediu explicações às cinco obras, e duas empresas acusaram Norma de quebrar um acordo que ninguém tinha escrito. Parte da equipe sentiu que perdeu 400 reais por causa da mão de Adauto. Túlio ficou meses explicando uma taxa de 7,6 a quem só conhecia zero.

### Quanto fica na gaveta, segundo quem abriu
Tahira Probst e colegas compararam, em 38 empresas de uma grande obra nos Estados Unidos, os acidentes que elas registravam com os pedidos de atendimento pagos pelo seguro. Foram 3,11 casos registrados para cada 100 pessoas, e 10,90 que deveriam constar e não constavam. Onde o clima de segurança era ruim, 81% ficavam de fora. Onde era bom, 47% [@probst2008]. Lemos o resumo. É uma obra, um país e outra lei.

O último número é o que mais ensina. Mesmo nas empresas com bom clima, perto de metade não aparecia. Boa vontade da chefia ajuda e não substitui uma segunda fonte. Na obra de Norma, a segunda fonte era uma gaveta.

::: exercicio O zero que todos confirmam
Uma escola publica "nenhum caso de agressão no semestre". A definição é "ocorrência com boletim policial". A enfermaria tem 14 fichas de estudantes machucados por colegas. Escreva: por que duas pessoas concordariam com o zero; a definição que você proporia; e como publicaria a mudança sem punir a diretora que herdou a regra.
:::
::: solucao
As duas procurariam boletins e não achariam nenhum. O teste mede se a regra é clara, e não se ela pega o que importa.

Definição: "estudante ferido ou ameaçado por outra pessoa, na escola ou na saída, relatado por qualquer canal, inclusive a enfermaria, com ou sem boletim". Conta-se o caso, com uma linha para "relatado e ainda não apurado". O nome da criança não entra no painel, e o que a lei manda comunicar segue o seu caminho.

Publicação: "No semestre, houve zero caso com boletim e 14 atendimentos na enfermaria. A partir de agosto contamos os dois. O número novo é maior porque a pergunta mudou". Assina quem responde pela rede, e não só a diretora.

**Correção, de 0 a 5.** Explica por que concordância alta não prova que a medida presta (1). A definição inclui outra fonte e o caso não apurado (1). Publica as duas medidas do mesmo período (1). Quem tem mais poder assina o degrau (1). Protege a criança e separa o painel do dever legal (1).
:::

**Um degrau acima.** Quem é principal pergunta, diante de um zero, onde ficariam guardados os casos se existissem, e vai até a gaveta. Uma diretora reconhece as duas canetas que fizeram aquele zero: a que copiou a definição do contrato e a que prendeu 400 reais a ela. Ninguém mandou esconder um corte. Só ficou caro, para sessenta pessoas, que ele existisse.

## A categoria "não sei" pode guardar o que mais importa
A ficha criou uma categoria para o caso sem confirmação. Ela é honesta e perigosa ao mesmo tempo, e a contagem de mortes violentas no Brasil mostra os dois lados.

Quando não se sabe se uma morte violenta foi homicídio, suicídio ou acidente, o sistema de saúde a registra como de intenção indeterminada. Daniel Cerqueira e Gustavo Lins contaram 294.752 mortes assim entre 1996 e 2021, 8,7% das mortes violentas do país. Com um modelo estatístico, estimaram que 128.567 delas eram homicídios [@cerqueira2024, p. 5]. É estimativa, e não contagem: o modelo aprende com as mortes esclarecidas e supõe que as outras se parecem com elas.

Gabriel Carvalho, em dissertação na Universidade de Brasília, pôde ver o que acontece quando alguém investiga. No Distrito Federal, de 2015 a 2024, comparou a causa registrada no início com a causa final [@carvalho2025, p. 34].

```svg alt="Duas colunas. No início, 32,1% não se sabe e 24,1% homicídio. No fim, 2,5% não se sabe e 31,1% homicídio" legenda="Compare as faixas do topo. A categoria sem resposta quase some, e as outras crescem. Dados de Carvalho (2025), Tabela 4; o último ano ainda estava em investigação."
<svg viewBox="0 0 400 382" font-family="system-ui"><rect width="400" height="382" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">As mesmas mortes, antes e depois de investigar</text><text x="150" y="50" font-size="15" text-anchor="middle" fill="#a9b7c6">causa no início</text><text x="320" y="50" font-size="15" text-anchor="middle" fill="#a9b7c6">causa final</text><rect x="92" y="60.0" width="116" height="80.2" fill="#7a6410" stroke="#facc15" stroke-width="1.5"/><text x="150" y="105" font-size="15" text-anchor="middle" fill="#ffffff" font-weight="700">32,1%</text><rect x="92" y="140.2" width="116" height="60.2" fill="#7f2f3a" stroke="#fb8b8b" stroke-width="1.5"/><text x="150" y="175" font-size="15" text-anchor="middle" fill="#ffffff" font-weight="700">24,1%</text><rect x="92" y="200.5" width="116" height="23.8" fill="#4b3a78" stroke="#c084fc" stroke-width="1.5"/><text x="150" y="217" font-size="15" text-anchor="middle" fill="#ffffff" font-weight="700">9,5%</text><rect x="92" y="224.2" width="116" height="57.2" fill="#1f4f7a" stroke="#6aaeff" stroke-width="1.5"/><text x="150" y="258" font-size="15" text-anchor="middle" fill="#ffffff" font-weight="700">22,9%</text><rect x="92" y="281.5" width="116" height="28.5" fill="#36414f" stroke="#94a3b8" stroke-width="1.5"/><text x="150" y="301" font-size="15" text-anchor="middle" fill="#ffffff" font-weight="700">11,4%</text><rect x="262" y="60.0" width="116" height="6.2" fill="#7a6410" stroke="#facc15" stroke-width="1.5"/><rect x="262" y="66.2" width="116" height="77.8" fill="#7f2f3a" stroke="#fb8b8b" stroke-width="1.5"/><text x="320" y="110" font-size="15" text-anchor="middle" fill="#ffffff" font-weight="700">31,1%</text><rect x="262" y="144.0" width="116" height="31.8" fill="#4b3a78" stroke="#c084fc" stroke-width="1.5"/><text x="320" y="165" font-size="15" text-anchor="middle" fill="#ffffff" font-weight="700">12,7%</text><rect x="262" y="175.8" width="116" height="65.8" fill="#1f4f7a" stroke="#6aaeff" stroke-width="1.5"/><text x="320" y="214" font-size="15" text-anchor="middle" fill="#ffffff" font-weight="700">26,3%</text><rect x="262" y="241.5" width="116" height="68.5" fill="#36414f" stroke="#94a3b8" stroke-width="1.5"/><text x="320" y="281" font-size="15" text-anchor="middle" fill="#ffffff" font-weight="700">27,4%</text><text x="86" y="105" font-size="15" text-anchor="end" fill="#facc15">não se sabe</text><text x="86" y="175" font-size="15" text-anchor="end" fill="#fb8b8b">homicídio</text><text x="86" y="217" font-size="15" text-anchor="end" fill="#c084fc">suicídio</text><text x="86" y="258" font-size="15" text-anchor="end" fill="#6aaeff">acidente</text><text x="86" y="301" font-size="15" text-anchor="end" fill="#94a3b8">outras</text><text x="320" y="340" font-size="15" text-anchor="middle" fill="#facc15">“não se sabe”: 2,5%</text><path d="M208 140L262 66" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><path d="M208 200L262 144" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="200" y="368" font-size="15" text-anchor="middle" fill="#e6edf3">Distrito Federal, 2015 a 2024</text></svg>
```

A categoria indeterminada caiu de 32,1% para 2,5%, e os homicídios subiram de 24,1% para 31,1%. As mortes eram as mesmas. O trabalho de ir atrás da informação mudou o retrato da cidade.

A mesma tabela traz a armadilha do mês que não fechou. Nos anos anteriores, a investigação deixava no máximo 13% dos casos indeterminados sem resposta. Em 2024 restavam 80,7%, porque os dados foram extraídos quando o trabalho daquele ano ainda estava em curso, e a dissertação avisa que o ano não é comparável [@carvalho2025, p. 35-36]. Quem ignorasse o aviso veria uma queda de homicídios. O dado mais novo é sempre o menos pronto, e a definição precisa dizer quando ele fica pronto.

Daí saem três regras para qualquer "sem confirmação": publique o tamanho da categoria ao lado do resultado; dê a alguém a tarefa de esvaziá-la; e desconfie quando ela cresce no mesmo mês em que a taxa melhora.

## Uma definição que muda sete vezes em sete semanas
Às vezes a definição tem de mudar, e depressa. Entre 15 de janeiro e 3 de março de 2020, a China publicou sete versões da definição de caso de covid-19. As primeiras eram estreitas e exigiam ligação com Wuhan. As seguintes abriram o critério conforme se aprendia sobre a doença. Tim Tsang e colegas, em Hong Kong, estimaram o efeito [@tsang2020].

| Mudança | Fração das infecções contada como caso |
|---|---|
| Versão 1 para a 2 | 7,1 vezes maior (faixa de 4,8 a 10,9) |
| Versão 2 para a 4 | 2,8 vezes maior (1,9 a 4,2) |
| Versão 4 para a 5 | 4,2 vezes maior (2,6 a 7,3) |

Até 20 de fevereiro havia 55.508 casos confirmados. Se a quinta versão valesse desde o começo, com testes suficientes, o grupo estima que seriam cerca de 232 mil, com faixa de 161 mil a 359 mil. Quem ligasse os pontos sem ler as notas veria uma epidemia acelerando mais do que acelerava, porque parte da subida era a regra ficando mais larga.

Mudar a definição foi correto: manter a primeira teria deixado gente doente de fora. O estudo é um modelo, com suposições sobre o crescimento da epidemia, e por isso traz faixas tão largas. A lição para um painel é modesta. **Estabilidade não é o valor supremo.** Uma definição pode mudar quando o conhecimento muda, desde que o degrau seja visível e alguém calcule o seu tamanho.

## "Bug" também não tem definição
Kim Herzig, Sascha Just e Andreas Zeller leram à mão 7.401 relatos de cinco sistemas abertos em Java. Entre os marcados como defeito, 33,8% não pediam correção de erro: eram pedido de função nova, documentação ou reorganização interna. Por consequência, 39% dos arquivos apontados como defeituosos nunca tinham tido um defeito [@herzig2013, p. 392]. O trabalho consumiu 725 horas. Uma das explicações que sugerem é a distância entre quem usa e quem desenvolve: quem usa tende a chamar de defeito tudo o que não funcionou como esperava [@herzig2013, p. 395-396].

Leia o método com a lente desta aula. O primeiro autor leu tudo. O segundo releu só os 3.093 casos que o primeiro tinha separado como suspeitos, sem ver a nova categoria, e chegou à mesma em 94% [@herzig2013, p. 393]. Ele sabia, portanto, que estava diante de prováveis erros. Os casos que o primeiro considerou corretos não foram conferidos por ninguém, e o artigo reconhece que por isso os números são um limite inferior. A regra deles era boa e está publicada em uma página. O teste dela foi parcial.

A gravidade não vai melhor. Yuan Tian e colegas aproveitaram um experimento que já estava pronto: defeitos relatados duas vezes, por pessoas diferentes, em três sistemas grandes. Em cerca de 51% dos grupos de relatos repetidos, a gravidade atribuída não era a mesma [@tian2015]. Conferiram à mão uma amostra para ter certeza de que falavam do mesmo problema, e 95% dos grupos passaram. Se sua equipe tem meta de prazo por gravidade, metade da meta pode depender de quem abriu o chamado. O assunto continua em [aula:itil].

## Um kappa quase perfeito, lido com atenção
Dagmar Vituri, enfermeira em Londrina, fez na sua tese o que esta aula recomenda, e contou inclusive o que deu errado. Havia doze indicadores de qualidade do cuidado, com manual. No primeiro teste, nove profissionais avaliaram 53 pacientes. O resultado foi anotado por enfermaria, e na hora de comparar **não dava para saber em qual paciente a discordância tinha acontecido** [@vituri2013, p. 105]. É o empate da primeira passada, visto em um hospital.

As pessoas também disseram o que não funcionava. Sobre o indicador da prescrição, mais de uma escreveu que o certo para uma podia não ser para outra. A pesquisadora mudou quase tudo no instrumento: uma folha por paciente, itens que misturavam duas perguntas divididos, a regra impressa ao lado do campo, uma figura com o exemplo correto e uma escala conhecida para o risco de queda, no lugar da impressão clínica [@vituri2013, p. 106-109]. No segundo teste, os kappas foram de 0,956 a 1,000.

Antes de copiar o número, veja como ele nasceu. No segundo teste havia três avaliadoras, e uma era a autora do instrumento. Foram 33 pacientes. E quando os totais das prescrições não batiam, a pesquisadora mostrava o caso às duas colegas, que podiam corrigir a anotação antes da conta [@vituri2013, p. 91-92]. A tese relata isso com clareza e explica que a causa era letra ilegível. Ainda assim, uma parte da concordância foi obtida conversando. O que o estudo demonstra bem é o ganho do **processo de reescrita**. O 0,956 não garante que atendentes sem contato com a autora chegariam lá.

## O número que ninguém conferiu: kappa ao quadrado
O artigo de McHugh é uma das introduções mais acessíveis ao assunto e merece um alerta. Uma das tabelas traduz o kappa em "percentual de dados confiáveis", elevando-o ao quadrado: um kappa de 0,21 a 0,39 corresponderia a 4% a 15% de dados confiáveis [@mchugh2012]. O raciocínio vem da correlação, em que o quadrado tem um sentido próprio. O kappa não o herda.

O engano viajou. Um texto sobre diagnóstico de depressão, de 2015, usou essa tabela para dizer que psiquiatras, com kappa de 0,28, só conseguiam concordar que um paciente tinha depressão entre 4% e 15% das vezes [@lieblich2015]. Faça a conta. Suponha que cada profissional diagnostique depressão em 30% das pessoas. Então $P_e = 0{,}58$, e um kappa de 0,28 exige $P_o = 0{,}58 + 0{,}28 \times 0{,}42 \approx 0{,}70$. Os dois concordam em **70%** dos pacientes. Entre os que um deles diagnosticou, o outro confirma perto da metade. É pouco para uma decisão clínica. Não é 4%.

O teorema da parte anterior dá outro contraexemplo. Com casos divididos ao meio e duas pessoas que acertam 90%, o kappa é 0,64. Pela tabela, de 35% a 63% dos dados seriam confiáveis. No modelo, 90% de cada leitura está certa.

As faixas de "moderado" e "substancial" também pedem cautela. McHugh as atribui a Cohen, e Artstein e Poesio, a Landis e Koch, em 1977 [@artstein2008, p. 576]. Eles acrescentam que decidir o que é suficiente continua sendo quase uma arte oculta e que Krippendorff, mais exigente, considera 0,8 um padrão ainda baixo. Uma etiqueta não substitui a pergunta: **o que acontece com as pessoas nos casos em que discordamos?**

## O índice caiu, e talvez a medida tenha ficado mais honesta
Aquele 0,28 tem história. A terceira edição do manual americano de diagnósticos adotou critérios operacionais. Nos testes dela, o kappa da depressão maior foi de 0,62, contra valores de 0,24 a 0,30 para os tipos de depressão nos estudos anteriores. Na quarta edição, chegou a 0,67 ou 0,68. No teste de campo da quinta, caiu para 0,28 [@lieblich2015]. Os autores do comentário culpam mudanças na definição. Eles próprios lembram que os testes antigos usaram pacientes muito selecionados e métodos mais controlados. Os novos, segundo o resumo oficial, buscaram pacientes comuns de cada serviço, entrevistados em dias diferentes, com o jeito habitual de atender [@regier2013].

As duas explicações podem ser verdade, e o índice sozinho não separa uma da outra. Fica o aviso para a prefeitura: se o segundo teste sorteia casos mais difíceis que o primeiro, a concordância cai mesmo com um texto melhor. Compare testes só quando a amostra foi escolhida do mesmo modo. Registre também que vários autores do comentário declaram ter recebido pagamentos de laboratórios, e que o texto trata justamente de facilitar o desenvolvimento de remédios.

## Quem é contado também tem algo a dizer
Até aqui o caso contado era um poste, um defeito, um chamado. Quando é uma pessoa, a pergunta "duas pessoas contam igual?" fica incompleta. Falta perguntar **quem tem o direito de responder**.

João Luiz Bastos e colegas entrevistaram mais de 3 mil pessoas em Pelotas. A entrevistadora anotava a cor ou raça que percebia e depois perguntava como a pessoa se declarava, com as categorias do IBGE. O kappa foi 0,8, "bom" por qualquer régua. As discordâncias, porém, tinham direção: quando divergia, a entrevistadora tendia a classificar pardos e pretos como brancos, sobretudo os de renda maior [@bastos2008]. Jerônimo Muniz analisou uma pesquisa nacional de 2002 com quatro modos de classificar e encontrou só metade das pessoas na mesma categoria em todos [@muniz2012].

O modo escolhido altera a conta da desigualdade. Em um estudo que Muniz resume, pessoas brancas ganhavam 26% a mais que pardas quando quem classificava era a entrevistadora, e 17% a mais pela autodeclaração [@muniz2012]. Nenhum dos dois é o erro do outro. A autodeclaração mede identidade. O olhar de fora se aproxima da exposição à discriminação, que depende de como as outras pessoas veem alguém [@bastos2008].

Procurar aqui "a" definição correta, para subir o kappa, seria trocar a pergunta. A estabilidade que se ganharia viria de calar um dos lados. Por isso a definição de uma medida sobre pessoas precisa de duas linhas a mais: quem responde por elas, e como contestar a resposta.

::: limite O que esta coleção de casos não mostra
Os casos foram escolhidos porque ensinam, e não por sorteio. Eles provam que o problema existe em áreas muito diferentes. Não permitem dizer com que frequência indicadores de empresas têm definições frouxas. Não encontramos, nesta busca, um levantamento que tenha testado a concordância de indicadores de gestão em uma amostra ampla de organizações.
:::

# agora
## Exercícios, do reconhecimento à decisão

::: exercicio 1. Ache o silêncio
Para cada indicador, escreva duas leituras honestas que dariam números diferentes e a regra que fecharia a dúvida: (a) "alunos presentes", em uma escola; (b) "refeições servidas", em uma cozinha solidária; (c) "clientes ativos", em um aplicativo; (d) "ônibus no horário".
:::

::: solucao
(a) Quem chegou depois da chamada conta? Quem saiu no intervalo? Regra possível: presente é quem estava em sala na chamada das 8h15 **e** na das 10h30; chegada tardia tem coluna própria.

(b) Pratos entregues ou pessoas atendidas? Quem repetiu conta duas vezes? Se a decisão é comprar comida, conte pratos. Se é pedir apoio à prefeitura, conte pessoas. São dois indicadores.

(c) Ativo é quem abriu, quem comprou ou quem não cancelou? Em que janela? "Ao menos uma compra nos últimos 90 dias corridos" fecha. Diga também o que acontece com conta usada por uma família inteira.

(d) No horário de saída, de chegada ou em cada ponto? Com que tolerância? O que fazer com a viagem que não aconteceu? O último caso é o que mais engana: uma viagem cancelada não atrasa, e o indicador melhora quando o serviço piora. Ela precisa entrar como fora do horário ou aparecer em separado.

Critério: a resposta está boa quando outra pessoa do grupo, lendo só a sua regra, classifica igual três casos inventados por uma terceira.
:::

::: exercicio 2. O que o empate garante
Duas avaliadoras leram 50 redações e cada uma aprovou 45. (a) Qual é a menor concordância possível? (b) No pior caso, em quantas reprovações elas concordam? (c) A coordenadora diz que o empate prova que o critério é claro. Responda em uma frase.
:::

::: solucao
(a) $\lvert 50 - 90 \rvert = 40$ redações, ou 80%. (b) Cada uma reprovou 5. No pior caso são 5 redações diferentes para cada uma, e o acordo sobre reprovar é **zero**. (c) "Com 45 aprovações em 50, vocês concordariam em pelo menos 80% até discordando de todas as reprovações; o que precisamos ver são as 5 folhas reprovadas de cada uma."

Compare com o caso da primeira passada. Ali o total perto da metade não garantia quase nada. Aqui o total extremo garante muito acordo geral e continua sem garantir nada sobre os casos que decidem a vida de alguém.
:::

::: exercicio 3. A mesma leitora, dois bairros
Use o teorema do kappa. Duas pessoas acertam 90% dos sim e 90% dos não. No bairro X, 50% dos postes estão apagados; no Y, 5%. (a) Calcule a concordância e o kappa em cada um, tratando "apagado" como sim. (b) A chefia quer trocar as pessoas que leem o bairro Y porque "o kappa delas é ruim". O que você diz? (c) No bairro Y, quando as duas dizem "apagado", qual é a chance de estar mesmo apagado?
:::

::: solucao
(a) A concordância é $0{,}9^2 + 0{,}1^2 = 0{,}82$ nos dois. Em X, $q = 0{,}5$ e $\kappa = 0{,}25 \times 0{,}64 / 0{,}25 = 0{,}64$. Em Y, $q = 0{,}05 \times 0{,}9 + 0{,}95 \times 0{,}1 = 0{,}14$ e $\kappa = 0{,}0475 \times 0{,}64 / (0{,}14 \times 0{,}86) \approx 0{,}25$.

(b) As pessoas são igualmente boas nos dois lugares, por construção. O que mudou foi a raridade. Trocar as pessoas não muda nada. Funciona aumentar o acerto nos postes acesos, porque são eles que geram os alarmes falsos: com 98% de acerto neles e os mesmos 90% nos apagados, o kappa sobe para cerca de 0,61.

(c) As duas dizem "apagado" em um poste apagado com chance $0{,}05 \times 0{,}81 = 0{,}0405$ e em um aceso com chance $0{,}95 \times 0{,}01 = 0{,}0095$. Logo $0{,}0405 / 0{,}05 = 0{,}81$. Com uma só pessoa seria $0{,}045/0{,}14 \approx 0{,}32$. Exigir duas leituras independentes para o caso raro é uma melhora enorme, e o kappa de 0,25 não deixava ver isso. A conta depende de os erros serem independentes: se as duas se enganam por causa da mesma foto escura, o ganho some.
:::

::: exercicio 4. A ponte e o descuido
Uma clínica mudou a definição de "consulta no prazo". Releu 100 consultas antigas pelas duas regras: 70 no prazo pelas duas, 15 só pela antiga, 3 só pela nova, 12 por nenhuma. (a) Quanto dá cada regra? (b) Qual é a diferença e a sua margem de 95%? (c) No primeiro mês da regra nova, o painel mostra 78%, contra 85% no mês anterior, pela antiga. A clínica piorou?
:::

::: solucao
(a) Antiga, 85%. Nova, 73%. (b) A diferença é de 12 pontos. O erro padrão é $\frac{1}{100}\sqrt{18 - 144/100} \approx 0{,}041$, e a margem é de cerca de 8 pontos: entre 4 e 20.

(c) A queda observada é de 7 pontos, e só a troca de regra tiraria algo entre 4 e 20. Os dados são compatíveis com melhora, com estabilidade e com uma pequena piora. A resposta honesta é "a mudança de regra explica a queda, e ainda não sabemos se houve mudança no serviço". O caminho mais curto para saber é aplicar a regra antiga também ao mês novo, se os dados permitirem.
:::

::: exercicio 5. O caso sem resposta
Um serviço de apoio por telefone tem 400 pedidos no mês: 220 resolvidos com confirmação da pessoa, 60 não resolvidos, 120 sem resposta. (a) Dê o menor e o maior valor da taxa. (b) A gerência publica 79%. De onde saiu? (c) Uma ligação de volta a 40 das 120 pessoas, sorteadas, encontrou 18 resolvidos. O que muda?
:::

::: solucao
(a) $220/400 = 55\%$ e $340/400 = 85\%$. (b) $220/280 \approx 79\%$, descartando quem não respondeu.

(c) Entre as sorteadas, 45% estavam resolvidos, bem abaixo dos 79% de quem respondeu sozinho. O silêncio não era neutro. Aplicando 45% aos 120, seriam 54, e a taxa ficaria perto de $274/400 \approx 69\%$. Com 40 pessoas, a margem desses 45% é de uns 15 pontos, o que desloca a taxa total em mais ou menos 5. Uma tarde de ligações valeu mais que qualquer ajuste na fórmula. A conta supõe que as 40 atenderam; se só atenderam as mais satisfeitas, o problema voltou por outra porta.
:::

::: exercicio 6. Leia o método
Uma equipe anuncia: "nossa definição de incidente grave tem kappa de 0,91". Escreva as cinco perguntas que você faria antes de acreditar.
:::

::: solucao
Uma lista possível, com o caso que ensinou cada pergunta:

1. Quem leu? Alguém escreveu a regra? (o segundo teste da tese de enfermagem)
2. As leituras foram mesmo separadas, e a conta foi feita antes ou depois da conversa? (a mesma tese)
3. De onde vieram os casos? Do que já estava registrado como incidente ou dos alertas? (a polícia inglesa)
4. Quantos casos, e quantos graves? Qual é a faixa? (a tabela de margens)
5. A pergunta feita a quem relata também foi testada? (as duas pesquisas de emprego)

Uma sexta vale ponto extra: "grave para quem?". Um sistema fora do ar às 3h pode não ser grave para a loja e ser grave para quem trabalha de madrugada.
:::

## Exercício de qualificação
::: exercicio 7. O contrato da iluminação
Uma cidade fictícia paga a uma empresa privada pela manutenção dos postes. O contrato diz: "95% dos chamados resolvidos em até 5 dias; abaixo disso, multa de R\$ 200 mil por trimestre". Os números a seguir são inventados.

- A empresa apresenta 96,2% de chamados **fechados** no prazo, em 5.000.
- A ouvidoria ligou para 200 pessoas sorteadas entre esses 5.000. Falou com 140. Dessas, 112 disseram que a luz voltou no prazo.
- Dois fiscais visitaram 60 postes, em separado, e concordaram em 54. A definição que usaram dizia "poste em funcionamento".
- Nos bairros da zona sul, 38% dos sorteados não atenderam. No centro, 18%.
- A palavra "resolvido" não está definida no contrato.
- A empresa argumenta que 6 dias de chuva forte impediram o trabalho em altura e que essa proteção é obrigatória.

A secretária pergunta: "aplicamos a multa?". Escreva um parecer de até duas páginas, com o que se sabe, o que não se sabe, uma recomendação para este trimestre e uma redação nova da cláusula. Diga o que faria você mudar de ideia.
:::

::: solucao
**O que se sabe.** Existem dois indicadores com o mesmo nome. "Fechado" dá 96,2%. "Luz voltou", entre quem atendeu, dá $112/140 = 80\%$, com margem de uns 7 pontos. Contando os 60 que não atenderam, a fração dos sorteados fica entre $112/200 = 56\%$ e $172/200 = 86\%$. Mesmo o melhor caso da amostra está abaixo de 95%, e a margem de sorteio não chega perto de cobrir a distância.

**O que não se sabe.** Se a zona sul está pior ou se atende menos ao telefone. Quantos chamados caíram nos dias de chuva. O que cada fiscal entendeu por "funcionamento", já que discordaram em 6 de 60. E se a memória das pessoas sobre "até 5 dias" é boa.

**Duas recomendações defensáveis.**

*Não multar agora e corrigir a definição.* A regra que tira dinheiro precisa ter sido combinada antes. O contrato não define "resolvido", e a empresa usou uma leitura possível. Aplicar outra depois do trimestre é mudar a regra com o jogo encerrado. A cidade notifica a diferença, corrige a cláusula e mede o próximo trimestre pelas duas regras.

*Abrir o processo de multa.* Um chamado fechado com o poste apagado dificilmente cabe em qualquer sentido comum de "resolvido", e a finalidade do contrato é iluminar a rua. A distância é grande demais para ser dúvida de interpretação.

A escolha tem uma parte jurídica que esta aula não decide: chame a procuradoria do município. A parte técnica do parecer é mostrar que o dado **sustenta** a existência de um problema e **não sustenta** um valor exato da taxa.

**Cláusula nova, em rascunho.** "Ocorrência restabelecida no prazo é o poste com luz acesa em até 5 dias corridos do primeiro aviso, por qualquer canal, e ainda acesa na sétima noite seguinte. A confirmação vem do sensor ou, na falta dele, de resposta de quem avisou ou de visita sorteada. Dias com alerta oficial que impeça trabalho em altura, listados pela Defesa Civil, suspendem a contagem. Ocorrências sem confirmação são publicadas por bairro e não podem passar de 10%. A cada trimestre, a cidade sorteia 200 ocorrências entre **todos os avisos recebidos**, com cota por região, para conferência por duas pessoas independentes."

**Por que cada parte existe.** A sétima noite evita o conserto que dura um dia. A lista da Defesa Civil tira da empresa a decisão de quando choveu e protege quem sobe no poste. O teto de 10% impede que "sem confirmação" vire esconderijo. O sorteio entre avisos evita o problema da polícia inglesa. A cota por região evita que o centro responda pela zona sul.

**O que mudaria a recomendação.** Se os chamados dos dias de chuva explicassem a maior parte dos atrasos; se a ligação de volta à zona sul mostrasse o mesmo resultado do centro; ou se aparecesse uma ata em que as duas partes combinaram o sentido de "resolvido".

| Critério de correção | Pontos |
|---|---|
| Separa os dois indicadores e não os mistura em uma conta | 2 |
| Trata os 60 que não atenderam, com limites ou outra defesa explícita | 2 |
| Reconhece as duas recomendações e defende uma com motivo | 2 |
| A cláusula tem unidade, início e fim do prazo, caso sem resposta e modo de conferir | 2 |
| Considera a segurança de quem trabalha e a diferença entre regiões | 1 |
| Diz o que faria mudar de ideia e o que cabe à procuradoria | 1 |
:::

## Um projeto de pesquisa que cabe em três meses
**Pergunta.** Mostrar três exemplos difíceis já resolvidos, ao lado da definição, aumenta a concordância mais do que um texto mais longo?

**Método.** Escolha um indicador real, preenchido por pessoas, e sorteie 120 casos. Escreva três versões da definição: a atual; a atual com mais regras; e a atual com três casos difíceis comentados. Convide 12 pessoas do trabalho e sorteie 4 para cada versão. Cada uma lê os mesmos 120 casos, em separado. Calcule o alfa de Krippendorff por versão e obtenha a faixa reamostrando os casos. Decida antes de olhar qual diferença seria relevante.

**Dado extra.** Duas semanas depois, repita 30 casos com as mesmas pessoas, para separar o que é desacordo entre elas do que é variação de cada uma.

**Ameaças à validade.** Quatro pessoas por versão é pouco, e uma leitora incomum pesa muito. Quem recebe exemplos pode copiar o exemplo e errar os casos que não se parecem com ele, então relate em separado os casos parecidos e os diferentes. Se o indicador tem prêmio ou multa, as pessoas podem responder o que convém: deixe claro que o teste avalia o texto, com participação voluntária e resultado sem nome.

**O que publicar mesmo se der empate.** As três versões, a tabela caso a caso e os casos em que todas as versões falharam. Eles são o material mais útil para a próxima pessoa.

# lembrar
## O debate de hoje: discordância é defeito ou informação?
A aula inteira tratou a divergência como algo a reduzir. Há uma corrente de pesquisa que contesta essa ideia, e ela tem bons argumentos.

::: debate Uma resposta só ou várias
**Para reduzir.** Artstein e Poesio, seguindo Krippendorff: se as pessoas não chegam ao mesmo resultado, ou alguma errou ou o esquema não serve para os dados. Sem concordância não há medida [@artstein2008, p. 557].

**Para preservar.** Barbara Plank: nas tarefas de linguagem, supor uma única resposta verdadeira ignora variação humana genuína, por subjetividade ou por haver mais de uma resposta plausível. Ela pede que se publiquem as respostas de cada pessoa, e não só a da maioria [@plank2022].

**Para modelar.** Rebecca Passonneau e Bob Carpenter: a concordância não é necessária nem suficiente para um bom conjunto de dados. Com muitas leituras por caso e um modelo que estima o acerto de cada pessoa, dá para obter respostas com grau de certeza até onde a concordância foi baixa [@passonneau2014, p. 311-312].

**Onde cada posição tem razão.** Um poste está aceso ou apagado: reduza. Uma mensagem ofende ou não conforme quem a recebe: preserve, porque a maioria não fala pela minoria atingida. Um diagnóstico difícil, com muitas opiniões disponíveis: modele, e mostre a incerteza. A pergunta que separa os casos é: **existe um fato que resolveria a discordância, se pudéssemos observá-lo?** Se existe, melhore a definição ou o modo de olhar. Se não existe, a divergência é o resultado.
:::

Separar os dois tipos é mais difícil do que parece. Abercrombie e colegas propõem combinar duas medidas. Se cada pessoa repete a própria resposta e discorda das outras, há pontos de vista diferentes. Se nem ela repete a sua, o caso é ambíguo ou difícil. Quando pediram a especialistas que explicassem cada discordância, os próprios especialistas concordaram pouco, com kappa entre 0,02 e 0,47, e a explicação deles não acompanhou as medidas [@abercrombie2025, p. 5]. No passo seis do roteiro, portanto, desconfie quando a causa de uma divergência parecer evidente a uma pessoa só.

## Quando quem lê é um modelo de linguagem
Pedir a um modelo que classifique os chamados parece encerrar o assunto: ele não cansa e aplica a mesma instrução a todos. A consistência é real em um sentido e falsa em outro. Trocar uma frase da instrução é trocar a definição.

Joachim Baumann e colegas refizeram 37 tarefas de classificação de 21 estudos publicados, com 18 modelos e 13 milhões de respostas. Variaram escolhas comuns, como o modelo e o modo de pedir. Em cerca de 31% das hipóteses testadas com os melhores modelos, a conclusão estatística saiu errada; com os menores, na metade [@baumann2025]. E poucas reformulações da instrução foram suficientes para apresentar quase qualquer coisa como resultado significativo. É um manuscrito de 2025, sobre perguntas de ciências sociais. As taxas não se transferem para chamados de iluminação. O mecanismo, sim.

O teste com duas pessoas ganha então um terceiro lugar à mesa. Guarde a instrução com número de versão, como a definição que ela é. Compare o modelo com as pessoas caso a caso, e não pelo total. E mantenha pessoas lendo uma amostra: no mesmo estudo, as anotações humanas foram a proteção mais importante contra falsos achados. Como avaliar um modelo que avalia é assunto de [aula:juiz].

## Problemas em aberto
::: aberto Como comparar índices entre estudos
A concordância exigida continua sem base firme. Artstein e Poesio relataram, em 2008, que uma década de prática não tinha resolvido qual valor é suficiente, e que índices com pesos pioram o problema [@artstein2008, p. 576]. **Como investigar:** ligar o índice à consequência. Simule decisões com dados de concordância conhecida e meça quantas mudam. **Ameaça:** o resultado vale para a decisão estudada, e a tentação de criar uma nova régua universal é grande.
:::

::: aberto Quanto tempo esperar para testar a própria constância
A revisão de Abercrombie e colegas encontrou intervalos que vão de minutos a um ano, e mais de um quarto dos trabalhos nem informava o seu. Os poucos que variaram o intervalo viram a constância cair com o tempo [@abercrombie2025, p. 3]. **Como investigar:** sortear intervalos diferentes para casos diferentes da mesma pessoa. **Ameaça:** se o mundo mudou no meio, a pessoa pode ter razão nas duas vezes.
:::

::: aberto O que faz a leitura derivar dentro de uma organização
Os casos desta aula comparam lugares no mesmo período. Falta acompanhar uma definição de indicador ao longo de anos, com gente entrando e saindo. Não encontramos nesta busca um estudo assim em empresas; pode haver. **Como investigar:** guardar 50 casos de referência e relê-los a cada trimestre com quem estiver no posto. **Ameaça:** depois de algumas rodadas, as respostas dos casos de referência viram conhecimento comum. Renove uma parte a cada vez.
:::

## Quando não gastar tempo com isto
Definir custa. Há situações em que o rigor desta aula é desperdício ou atrapalha.

- **O número não muda decisão nenhuma.** Aposente o indicador antes de defini-lo.
- **O assunto ainda está sendo descoberto.** No começo de uma pesquisa com usuárias, categorias fechadas escondem o que você foi procurar. Deixe as palavras das pessoas correrem primeiro.
- **O fato já é registrado por uma máquina e a unidade é óbvia para todos.** Verifique uma vez de onde vem o relógio e siga em frente.
- **A definição virou arma.** Se cada reunião rediscute a regra para adiar a decisão, congele a versão atual por três meses.

E há o risco oposto, o de definir tão bem que a pessoa some. A moradora disse que queria voltar para casa sem lanterna. "Luz acesa em 5 dias corridos, confirmada na sétima noite" é uma boa medida e não é isso. Leia a frase dela em voz alta quando o painel for apresentado. É a única forma de saber se a operação ainda aponta para a ideia.

## O que mudaria as conclusões desta aula
- Um estudo que mostrasse, em muitas organizações, que indicadores com concordância baixa levam a decisões tão boas quanto os de concordância alta. O teste trimestral perderia a razão de ser.
- Evidência de que reescrever a definição não aumenta a concordância quando o segundo teste usa leitoras novas e casos novos. A tese de enfermagem não separa os dois efeitos.
- Um modo de medir concordância que resistisse à raridade sem esconder o fracasso nos casos raros. A recomendação de olhar primeiro a tabela poderia mudar.

## Para levar à próxima segunda-feira
Escolha o indicador que mais aparece nas suas reuniões e responda por escrito, em dez minutos:

1. Que decisão ele muda, e de quem?
2. Qual é a unidade, e o que acontece quando ela aparece duas vezes?
3. Onde o relógio começa e onde termina?
4. O que se faz quando não dá para saber, e onde esse número aparece?
5. Quando o período está pronto para ser lido?
6. Quando foi a última vez que duas pessoas leram os mesmos casos em separado?
7. Quem é contado por ele e nunca foi ouvido sobre a definição?

Se a sexta resposta for "nunca", você já sabe o que fazer com 30 registros e uma hora. Se a sétima deixar silêncio na sala, comece por ela.
