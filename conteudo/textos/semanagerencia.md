# ideia
## A semana é inventada, e as perguntas que ela responde não são
Nazaré Quirino está no quinto mês como gerente do time de ferramentas editoriais da Pitombeira, a editora fictícia de [aula:chegargerencia]. São sete pessoas, uma vaga aberta e um livro de ciências que foi impresso com uma legenda trocada. Esta aula abre a agenda dela, de segunda a sexta, com as horas, as conversas e o que saiu do lugar.

Nenhuma semana é típica. A sua terá outras proporções, e a dela, na semana seguinte, também. O que se aproveita daqui são quatro perguntas, que servem para qualquer agenda de gerência:

1. Para que tipo de trabalho o tempo foi?
2. O que ficou pronto por causa dele, e quem vai ver?
3. O que custou horas e não vai aparecer para ninguém?
4. O que ficou de fora, e quem percebeu?

::: definicao Três cargas em uma agenda só
Pesquisadores do trabalho separam três coisas que a palavra "carga" mistura.

- **Prescrita:** o que se espera de você, no papel e no costume.
- **Real:** o que você de fato fez, com os desvios do dia.
- **Percebida:** quanto isso pesou, e por quê.

Boucher e colegas usaram essa divisão com 61 gerentes de um serviço de saúde do Quebec [@boucher2024]. A agenda mostra a primeira. A quarta pergunta da lista tenta alcançar as outras duas.
:::

A distinção resolve uma briga comum. "Ela tem poucas reuniões" fala da carga prescrita. "Ela não parou um minuto" fala da real. "Ela saiu exausta de uma conversa de vinte minutos" fala da percebida. As três frases podem ser verdade no mesmo dia.

## O que mudou desde que ela escrevia código
No emprego anterior, a semana de Nazaré tinha uma linha principal e interrupções. Agora as interrupções fazem parte da linha principal. Quem chega à gerência costuma demorar a aceitar isso, e passa meses esperando "a semana em que vou conseguir trabalhar".

Os médicos que viraram gerentes, na pesquisa de Selma Loch, contam a mesma surpresa. A rotina era feita de pequenos problemas seguidos, e não sobrava tempo para as prioridades deles [@loch2009, p. 270]. De tudo o que tentaram implantar, o planejamento contínuo foi o que menos deu certo, e o que mais os frustrou [@loch2009, p. 272].

## O que esta aula deixa para as vizinhas
Preparar e conduzir a conversa individual está em [aula:umaum] e [aula:roteiro11]. Reunião que decide está em [aula:reuniao]. O custo de trocar de tarefa e a proteção do foco estão em [aula:multitarefa] e [aula:tempofoco]. Quanto vale destravar o time, em horas, é a conta de [aula:gestor]. E a jornada, com a lei brasileira e os limites do cargo de confiança, fica em [aula:sustentavel]. Aqui olhamos para a semana inteira de uma vez.

# imagine
## O que o porteiro do prédio sabe e o síndico não
A imagem do porteiro acerta porque o trabalho dele é feito de coisas pequenas que evitam coisas grandes. Quem passa pela portaria vê uma pessoa sentada. O registro do que não aconteceu não existe.

Ela também acerta no ritmo. Ninguém marca hora para a encomenda errada, o vazamento e a visita que esqueceu o nome do morador. Se o porteiro reclamasse de cada interrupção, estaria reclamando do emprego.

A imagem engana em três pontos.

**O porteiro não escolhe a ordem da fila.** Uma gerente escolhe, e a escolha é parte grande do que ela vale. Atender por ordem de chegada é uma decisão, tomada por quem gritou primeiro.

**O turno do porteiro acaba.** Outra pessoa assume e lê o livro de ocorrências. Poucas gerentes têm quem assuma, e quase nenhuma tem o livro.

**O porteiro não avalia os moradores.** As conversas de Nazaré valem nota, salário e permanência. Uma pergunta feita no corredor pesa diferente quando quem pergunta assina a sua avaliação.

# preveja
## Cinco palpites sobre a própria agenda
### "Passo a semana em reunião"
Antes de olhar, Nazaré apostou em 60%. A conta deu 21% em reunião de grupo e 19% em conversa a dois. O palpite soma as duas coisas e ainda empresta o cansaço das conversas difíceis às horas das fáceis.

Em um estudo sueco, com dez gerentes de primeira e segunda linha da saúde observados por três dias e meio ou quatro dias cada, quase metade do tempo foi em reunião. Menos de 1% foi a sós com a própria chefia. E a diferença entre uma pessoa e outra era grande [@arman2009]. A última frase é a mais útil: a média não descreve você.

### "Se eu organizar melhor, as interrupções param"
Gonzalez e Mark observaram analistas, programadores e gerentes. Nos três papéis, a pessoa ficava cerca de três minutos em uma tarefa antes de trocar, e uns doze minutos em um mesmo assunto antes de ir para outro. Cada uma lidava, em média, com dez assuntos [@gonzalez2004]. A gerência não inventou a fragmentação.

Organizar ajuda a proteger alguns blocos. Não transforma o cargo em outro. Quando metade das interrupções vem de um mesmo lugar, o remédio está no lugar, e não na agenda.

### "Esta terça foi normal"
Muitos estudos pedem que a pessoa descreva o dia mais típico da semana. É um método sério, com o cuidado de fazer a memória passar pelo dia em ordem. Na pesquisa de Teodorovicz e colegas, 973 gerentes dos Estados Unidos preencheram assim um diário, e os autores avisam que a lembrança pode falhar [@teodorovicz2021, p. 15-19].

O problema aumenta quando você julga a sua própria semana por um dia. A seção "Veja acontecer" mostra que, na agenda de Nazaré, a fatia de imprevistos vai de 10% a 24% conforme o dia escolhido.

### "Em casa eu renderia mais"
Rende para algumas coisas. Quando o trabalho foi para casa em 2020, o dia dos gerentes daquela pesquisa ficou cerca de uma hora mais esticado entre a primeira e a última atividade. As atividades aumentaram em número e encurtaram em duração [@teodorovicz2021, p. 21-23]. São duas amostras diferentes de pessoas, antes e durante uma pandemia. Não dá para concluir que casa causa isso em tempo normal.

### "Quem trabalha bem não precisa contar o que fez"
Precisa, se o trabalho não deixa marca. Volte à terceira pergunta da abertura. Uma parte cara da semana de Nazaré só vai existir para os outros se alguém a nomear, e o que não tem nome é cortado primeiro quando falta gente.

# rodar
## As 37 horas, classificadas
Todas as noites, Nazaré anotou o que fez em blocos de quinze minutos, com uma palavra de um conjunto de cinco: conversa a dois, reunião, imprevisto, contratação, sozinha. O almoço e as pausas ficaram de fora. Os números são inventados.

```python rodar
semana = {
    "segunda": [90, 90, 75, 75, 150],
    "terça": [90, 90, 45, 150, 75],
    "quarta": [90, 105, 105, 0, 135],
    "quinta": [75, 60, 90, 90, 120],
    "sexta": [75, 120, 45, 30, 150],
}
tipos = ["conversa a dois", "reunião", "imprevisto", "contratação", "sozinha"]
total = sum(map(sum, semana.values()))
print(f"total: {total / 60:.0f} h")
for i, tipo in enumerate(tipos):
    parte = sum(dia[i] for dia in semana.values())
    por_dia = [100 * dia[i] / sum(dia) for dia in semana.values()]
    print(
        f"{tipo:15} {parte / 60:5.2f} h {100 * parte / total:3.0f}%"
        f"  por dia: {min(por_dia):.0f}% a {max(por_dia):.0f}%"
    )
```

Leia a última coluna antes da primeira. Se ela escolhesse a terça como dia típico, diria que passa um terço do tempo contratando. Se escolhesse a quarta, diria que não contrata ninguém. Um dia é uma amostra de tamanho um.

::: limite O que a tabela não vê
Ela mede horas, e hora não mede importância. A conversa com Jandira durou 45 minutos e mudou o trimestre. A limpeza das mensagens levou mais de quatro horas na semana e ninguém sentiria falta de metade. A classificação também é de quem anota: uma conversa sobre um imprevisto poderia cair em duas palavras. O que importa é usar a mesma regra toda semana.
:::

```svg alt="Cinco barras, uma por dia, divididas em cinco tipos de tempo. A terça tem a maior parte de contratação; a quarta não tem nenhuma e tem a maior de imprevistos" legenda="Cada barra é um dia, e o número dentro diz o tipo de tempo. Procure o tipo 4, contratação: ocupa um terço da terça e some na quarta. Semana inventada."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="44" y="35" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">seg</text><rect x="52.0" y="16" width="54.8" height="27" rx="3" fill="#6aaeff"/><text x="80.1" y="35" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">1</text><rect x="108.2" y="16" width="54.8" height="27" rx="3" fill="#c084fc"/><text x="136.4" y="35" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">2</text><rect x="164.5" y="16" width="45.4" height="27" rx="3" fill="#fb8b8b"/><text x="187.9" y="35" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">3</text><rect x="211.4" y="16" width="45.4" height="27" rx="3" fill="#facc15"/><text x="234.8" y="35" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">4</text><rect x="258.2" y="16" width="92.2" height="27" rx="3" fill="#34d399"/><text x="305.1" y="35" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">5</text><text x="358.0" y="35" font-size="14" fill="#a9b7c6">8h</text><text x="44" y="73" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">ter</text><rect x="52.0" y="54" width="54.8" height="27" rx="3" fill="#6aaeff"/><text x="80.1" y="73" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">1</text><rect x="108.2" y="54" width="54.8" height="27" rx="3" fill="#c084fc"/><text x="136.4" y="73" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">2</text><rect x="164.5" y="54" width="26.6" height="27" rx="3" fill="#fb8b8b"/><text x="178.6" y="73" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">3</text><rect x="192.6" y="54" width="92.2" height="27" rx="3" fill="#facc15"/><text x="239.5" y="73" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">4</text><rect x="286.4" y="54" width="45.4" height="27" rx="3" fill="#34d399"/><text x="309.8" y="73" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">5</text><text x="339.2" y="73" font-size="14" fill="#a9b7c6">7h30</text><text x="44" y="111" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">qua</text><rect x="52.0" y="92" width="54.8" height="27" rx="3" fill="#6aaeff"/><text x="80.1" y="111" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">1</text><rect x="108.2" y="92" width="64.1" height="27" rx="3" fill="#c084fc"/><text x="141.1" y="111" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">2</text><rect x="173.9" y="92" width="64.1" height="27" rx="3" fill="#fb8b8b"/><text x="206.7" y="111" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">3</text><rect x="239.5" y="92" width="82.9" height="27" rx="3" fill="#34d399"/><text x="281.7" y="111" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">5</text><text x="329.9" y="111" font-size="14" fill="#a9b7c6">7h15</text><text x="44" y="149" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">qui</text><rect x="52.0" y="130" width="45.4" height="27" rx="3" fill="#6aaeff"/><text x="75.4" y="149" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">1</text><rect x="98.9" y="130" width="36.0" height="27" rx="3" fill="#c084fc"/><text x="117.6" y="149" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">2</text><rect x="136.4" y="130" width="54.8" height="27" rx="3" fill="#fb8b8b"/><text x="164.5" y="149" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">3</text><rect x="192.6" y="130" width="54.8" height="27" rx="3" fill="#facc15"/><text x="220.8" y="149" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">4</text><rect x="248.9" y="130" width="73.5" height="27" rx="3" fill="#34d399"/><text x="286.4" y="149" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">5</text><text x="329.9" y="149" font-size="14" fill="#a9b7c6">7h15</text><text x="44" y="187" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">sex</text><rect x="52.0" y="168" width="45.4" height="27" rx="3" fill="#6aaeff"/><text x="75.4" y="187" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">1</text><rect x="98.9" y="168" width="73.5" height="27" rx="3" fill="#c084fc"/><text x="136.4" y="187" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">2</text><rect x="173.9" y="168" width="26.6" height="27" rx="3" fill="#fb8b8b"/><text x="187.9" y="187" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">3</text><rect x="202.0" y="168" width="17.2" height="27" rx="3" fill="#facc15"/><text x="211.4" y="187" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">4</text><rect x="220.8" y="168" width="92.2" height="27" rx="3" fill="#34d399"/><text x="267.6" y="187" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">5</text><text x="320.5" y="187" font-size="14" fill="#a9b7c6">7h</text><rect x="20" y="212" width="18" height="18" rx="3" fill="#6aaeff"/><text x="29" y="226" font-size="14" text-anchor="middle" fill="#0b1220" font-weight="700">1</text><text x="44" y="226" font-size="15" fill="#e6edf3">a dois</text><rect x="150" y="212" width="18" height="18" rx="3" fill="#c084fc"/><text x="159" y="226" font-size="14" text-anchor="middle" fill="#0b1220" font-weight="700">2</text><text x="174" y="226" font-size="15" fill="#e6edf3">reunião</text><rect x="280" y="212" width="18" height="18" rx="3" fill="#fb8b8b"/><text x="289" y="226" font-size="14" text-anchor="middle" fill="#0b1220" font-weight="700">3</text><text x="304" y="226" font-size="15" fill="#e6edf3">imprevisto</text><rect x="20" y="242" width="18" height="18" rx="3" fill="#facc15"/><text x="29" y="256" font-size="14" text-anchor="middle" fill="#0b1220" font-weight="700">4</text><text x="44" y="256" font-size="15" fill="#e6edf3">contratação</text><rect x="150" y="242" width="18" height="18" rx="3" fill="#34d399"/><text x="159" y="256" font-size="14" text-anchor="middle" fill="#0b1220" font-weight="700">5</text><text x="174" y="256" font-size="15" fill="#e6edf3">sozinha</text><text x="200" y="290" font-size="15" text-anchor="middle" fill="#a9b7c6">o comprimento é o tempo do dia</text></svg>
```

## Quanto vale fechar a porta por noventa minutos
Foram 14 imprevistos em 37 horas, um a cada 2 horas e 40 minutos, mais ou menos. Suponha que eles caiam ao acaso, sem hora preferida, a um ritmo $\lambda$ por hora. A chance de um bloco de $h$ horas passar sem nenhum é

$$ P(\text{bloco limpo}) = e^{-\lambda h} $$

Com $\lambda = 14/37 \approx 0{,}38$, um bloco de 45 minutos passa limpo em 75% das vezes. Um de 90 minutos, em 57%. Um de três horas, em 32%. Dobrar o bloco não dobra a perda: eleva a chance ao quadrado, porque $e^{-2\lambda h} = (e^{-\lambda h})^2$, e o quadrado de um número menor do que 1 é menor do que ele.

Duas consequências para a agenda. Reservar três horas seguidas e esperar silêncio é apostar contra a própria semana; dois blocos de 90 minutos, em dias diferentes, dão chance de 81% de pelo menos um sair limpo. E reduzir o ritmo ajuda mais do que aumentar o bloco. Se as seis perguntas que outra pessoa podia responder sumirem, $\lambda$ cai para $8/37$, e o bloco de 90 minutos sobe de 57% para 72%.

::: limite Acaso é uma simplificação
Imprevistos não caem ao acaso. Eles se juntam perto do fechamento da gráfica e puxam uns aos outros. A conta serve para comparar arranjos, e não para prever a terça. Porta fechada também não é parede: na conta, um imprevisto que podia esperar conta igual a um que não podia.
:::

## Segunda a sexta, como foi
**Segunda, 8 horas.** Começa com meia hora de mensagens e meia de reunião do time. Às 10h15, no meio da manhã planejada, a gráfica devolve um arquivo com fonte que não abre. Nazaré não resolve; descobre quem resolve e avisa quem espera. Antes do almoço, uma hora com as cinco chefias de edição para pôr em ordem catorze pedidos. Saem com seis em ordem, e oito com data de resposta. À tarde, escreve a vaga em pedaços, porque Ciro para na porta. Das 16h às 17h30, orçamento, com a porta fechada.

**Terça, 7 horas e meia.** Duas entrevistas de candidatas, com as mesmas perguntas e a mesma régua, e meia hora para comparar as notas dadas em separado. Conversa individual com Tomás. Reunião da diretoria com as gerências. Às 16h, a conversa que ela adiou duas semanas: Jandira queria o cargo dela e tem respondido por monossílabos.

**Quarta, 7 horas e 15.** Noventa minutos sem reunião para escrever o plano do trimestre. Depois, avisa pessoalmente o diretor comercial, Evaristo, de que um projeto dele vai parar. Conta ao time em seguida, antes que o corredor conte. Às 15h30, Tomás aparece com o rosto branco: a legenda de uma figura do livro de ciências está trocada, e o livro já foi impresso.

**Quinta, 7 horas e 15.** Rosaura, a diretora, fica sabendo às 8h40, pela própria Nazaré. Uma hora com a editoria para decidir entre errata e reimpressão. Sai errata, porque a figura não muda o conteúdo da prova. O resto do dia é de encaixes, e a última hora é gasta escrevendo o que se sabe e o que não se sabe.

**Sexta, 7 horas.** O time revisa o erro sem procurar culpado, e descobre que a conferência de legendas nunca foi de ninguém. A proposta vai para a candidata. Meia hora de café com a gerente da gráfica, sem pauta. O relatório da semana, de meia página, sai às 16h. Ela gasta a última hora olhando a semana seguinte.

## O que ficou pronto, e para quem
| resultado | quem vê | horas dela | quem fez de verdade |
|---|---|---|---|
| seis pedidos em ordem, oito com data | chefias de edição | 1 | as cinco chefias, juntas |
| proposta enviada a uma candidata | candidata, time, RH | 5 h 45 | quem entrevistou, inclusive duas pessoas do time |
| projeto encerrado, com aviso | Evaristo e o time | 1 h 30 | a decisão foi dela, com Rosaura |
| errata decidida em um dia | escolas, editoria | 3 | Tomás, que contou; a editoria, que decidiu |
| conferência de legendas com dona | ninguém, por enquanto | 1 | Mirela, que se ofereceu |

Nenhuma linha diz "Nazaré produziu". A quarta coluna existe para ela não esquecer, e para o relatório de sexta dar nome a quem fez.

## O que custou horas e não apareceu
- **A conversa com Jandira.** Setenta e cinco minutos, com o preparo. O efeito, se houver, será uma pessoa que não pede demissão em março. Ninguém vai saber.
- **O aviso a Evaristo antes do anúncio.** Quarenta e cinco minutos para que ele não soubesse em público.
- **O café com a gráfica.** Vai valer no dia em que ela precisar de um favor às 17h50.
- **Os seis "não" escritos com motivo.** Três minutos cada um para não virarem seis ressentimentos.

A sociologia do trabalho estuda há décadas esse tipo de esforço que só se nota quando falta; [aula:capacidade] trata dele nos times. A pergunta de gerência é prática: qual destes você quer que continue acontecendo quando não estiver aqui? Esse precisa ser contado.

# linhas
## Compare com quem mediu, e desconfie da comparação
| estudo | quem e quanto | o que se viu | o que não dá para concluir |
|---|---|---|---|
| [@arman2009] | dez gerentes de saúde, Suécia, 3,5 e 4 dias cada | muitas atividades com menos de nove minutos; quase metade em reunião; 16% em administração; pouco trabalho estratégico declarado | que essa seja a divisão certa |
| [@gonzalez2004] | analistas, programadores e gerentes | três minutos por tarefa, doze por assunto, dez assuntos | que gerentes sejam mais interrompidos que os outros |
| [@teodorovicz2021] | 973 gerentes, Estados Unidos, diário de um dia | em 2020, dia mais longo, com mais atividades e mais curtas | que trabalhar em casa cause isso sempre |
| [@cruz2008] | 14 direções de curso em uma universidade privada brasileira | 40% das atividades citadas são lidar com pessoas; 31%, papelada; 5%, o projeto do curso | quantas horas cada uma toma |

Em três dos quatro, o trabalho aparece picado. A coluna da direita impede o passo seguinte, que muita palestra dá: do "é assim" para o "é assim que deve ser".

O quarto estudo pede uma explicação. Regina Cruz perguntou a 14 pessoas que dirigiam cursos de graduação o que faziam na rotina. Contou 94 menções, e não minutos [@cruz2008, p. 47]. O projeto pedagógico, que é a razão de existir da função, apareceu em 5 das 94. Isso não prova que elas lhe davam pouco tempo. Mostra que, ao falar da rotina, ele não vinha à cabeça.

Faça o mesmo teste: peça a si mesma, sem olhar a agenda, a lista do que fez esta semana. O que é a razão de existir do seu cargo aparece em que posição?

## Uma escola ensina a olhar para o tipo de hora
A Pitombeira vende para escolas, e foi em escolas que o tempo de quem dirige foi mais ligado a resultado. Dois estudos do mesmo grupo observaram diretores escolares em um grande distrito americano.

No primeiro, com direções do ensino médio, o tempo gasto em organizar a escola veio junto com resultados melhores. O tempo gasto em atividades do dia a dia do ensino teve pouca ou nenhuma ligação com o desempenho, e muitas vezes ligação negativa com a opinião de professores e famílias [@horng2010].

O segundo, com cerca de cem direções observadas em três anos letivos, separou melhor. O total de horas ligadas a ensino não previa avanço. Três usos previam: orientar professores, avaliá-los e desenvolver o programa da escola. As visitas rápidas às salas, que parecem o retrato da liderança presente, vinham junto com avanço *menor*. A explicação sugerida é que muitas visitas não faziam parte de um plano [@grissom2013].

Traduza com cuidado para o time de Nazaré. Passar de mesa em mesa perguntando "tudo bem?" ocupa a tarde e dá sensação de presença. Sentar quarenta minutos com Otávio para rever como ele decidiu um caso é outra coisa. Os dois são "tempo com o time". Os estudos são de associação, em um só lugar; lemos os resumos. Servem de alerta sobre como somar horas, e não de receita.

## De onde vêm as interrupções
Durante a semana, Nazaré pôs uma letra ao lado de cada imprevisto. Contou 14.

| origem | vezes | o que isso pede |
|---|---|---|
| uma pergunta que outra pessoa podia responder | 6 | dizer em público quem responde |
| uma decisão que só ela podia dar | 3 | dar um critério, para virar duas |
| algo quebrou | 3 | atender, e depois achar a causa |
| alguém precisava conversar | 2 | atender, e agradecer |

A primeira linha tem eco na pesquisa brasileira. Duas das direções de curso que se queixaram do local de trabalho contaram que qualquer pessoa entrava a qualquer hora. A maior parte das interrupções era pedido de informação que outra pessoa poderia dar [@cruz2008, p. 111].

A última linha tem outra natureza. Se ela tratasse as duas conversas como as outras doze, eliminaria a fonte das notícias ruins. Tomás só apareceu na porta na quarta porque, em outra semana, alguém apareceu e foi bem recebido.

## Mensagens, a tarefa sem dono
Uma das gerentes ouvidas no Quebec recebia de 50 a 75 e-mails por dia. Entre as saídas que aquele grupo usava estavam reservar horário sozinha, combinar critérios de prioridade antes, reduzir os canais por onde era achada e responder em duas linhas. Várias saídas empurravam trabalho para a noite, e as pessoas percebiam o custo [@boucher2024].

Repare que três delas mexem no arranjo e a última mexe na vida de quem trabalha. Uma pergunta separa as duas famílias: isto diminui o trabalho, ou muda a hora em que ele me alcança?

Em uma grande siderúrgica brasileira, a pesquisa de Magnus Emmendoerfer registrou o caso irmão: reuniões que passavam do horário previsto e esticavam o dia de quem gerencia, a ponto de chegar antes ou sair depois virar costume [@emmendoerfer2004, p. 123]. Nenhuma regra mandava. O costume bastou.

## Quem recebeu as suas horas
Nazaré fez mais uma conta, e foi a única que a deixou sem graça. Somou, por pessoa do time, os minutos de conversa a dois em quatro semanas.

| pessoa | minutos em quatro semanas | o que ela sabia dizer sobre a pessoa sem pensar |
|---|---|---|
| Otávio | 260 | o projeto, a dúvida da semana, o que ele quer aprender |
| Mirela | 210 | o projeto e uma queixa |
| Tomás | 160 | o projeto |
| Jandira | 45 | que estava calada |
| Caio | 90 | o projeto |
| Abel | 75 | que "está tudo bem" |
| Bruna | 20 | quase nada |

Os números são inventados, e o padrão é comum. O tempo vai para quem puxa conversa, para quem cuida do que a gerente conhece e para quem está dando certo. Ninguém escolheu isso.

A igualdade de minutos não é a meta. Quem chegou há um mês precisa de mais, e há quem prefira menos. A pergunta útil é se a diferença tem um motivo que você diria em voz alta. "Otávio assumiu o programa mais delicado" é um motivo. "Bruna não pediu" é a descrição do problema, porque quem mais precisa pedir costuma ser quem menos pede.

Duas semanas depois, a coluna da direita mudou mais do que a do meio. Com vinte minutos a mais, Nazaré descobriu que Abel queria sair dos plantões de sexta fazia um ano, e que nunca tinha dito porque ninguém perguntou.

# quebre
## A conversa que sempre cede o lugar
Três semanas seguidas, Evaristo Nóbrega, diretor comercial, marcou reunião em cima do horário de Bruna. Bruna é a pessoa mais nova do time e não reclama. Nas três vezes, Nazaré mandou uma mensagem gentil e remarcou. Na terceira, o novo horário caiu no feriado.

Bruna concluiu duas coisas, e só uma estava errada. A errada: "ela não gosta do meu trabalho". A certa: "o meu horário é o que menos custa desmarcar".

Olhe os interesses. **Evaristo** vende para escolas que decidem em poucas semanas do ano. Ele marca onde há um buraco e não sabe que o buraco tinha nome, porque na agenda aberta estava escrito "ocupada". **Bruna** quer dez minutos para contar que não entendeu uma regra e tem vergonha de perguntar no grupo. **Nazaré** quer ser vista como parceira pela diretoria. Dizer não a um diretor ainda lhe dá um frio na barriga, e dizer não a Bruna não dá. Foi assim que ela decidiu, três vezes, sem notar que decidia.

A agenda de quem gerencia é um mapa de poder. Sem regra, cede sempre o compromisso com quem tem menos.

O que ela podia fazer:

**Deixar como está e compensar Bruna depois.** Evita atrito com Evaristo. Bruna aprende a não contar com o horário e passa a guardar as dúvidas, que viram erro.

**Bloquear tudo e recusar Evaristo.** Protege Bruna. Também protege da informação de que ele precisa dela, e a deixa conhecida como a gerente que não atende.

**Trocar a regra, e não a reunião.** Ela escreve a Evaristo: "Terça às 10h é a conversa individual da Bruna, e eu já desmarquei três vezes. Consigo 11h30 hoje, ou quarta às 9h. Se for coisa de uma hora, me ligue e eu saio". Custa a ela a mensagem, o desconforto e a chance de ele achar ruim. Custa a ele uma hora e meia.

Ela mandou a terceira. Evaristo respondeu "11h30, sem problema", e ela percebeu que tinha pago, por três semanas, um preço que ninguém estava cobrando. Podia não ter sido assim. Se ele insistisse, a conversa seguinte seria com Rosaura, sobre qual das duas coisas a empresa prefere que ela proteja.

A pesquisa ajuda a pesar o caso sem o resolver. No estudo sueco, quem gerencia passava a maior parte do tempo com a própria equipe e menos de 1% a sós com a chefia [@arman2009]. A falta de Bruna na agenda é visível para Bruna; a falta de tempo com Rosaura também tem preço, e nem sempre Nazaré o vê.

**Escreva você.** O pedido agora vem de Rosaura, a diretora dela, para a mesma terça às 10h, e sem explicar o assunto. Escreva a resposta de Nazaré em até quatro linhas e, ao lado, em que caso ela desmarcaria Bruna sem discutir. Vale 5 se a resposta diz qual é o compromisso, oferece um horário próximo, pergunta a urgência sem ironia e se a exceção é concreta. Tire dois se ela esconde o motivo ("tenho um conflito"). Tire dois se usa Bruna como escudo para um incômodo com a chefia.

**Um degrau acima.** Quem dirige vê uma agenda cheia e conclui que falta organização. Costuma faltar outra coisa: ninguém combinou o que pode ser desmarcado. Rosaura podia dizer em voz alta que conversa individual só cai por emergência, inclusive quando ela mesma pede. Uma frase dessas vale mais do que um curso de gestão do tempo, porque muda o preço de dizer não para baixo.

## Seis agendas que parecem boas
**A agenda lotada e orgulhosa.** Tudo tem dono, menos o acaso. Na quarta às 15h30, Tomás não acha ninguém.

**A agenda vazia por princípio.** "Minha porta está sempre aberta." Quem usa a porta é quem já se sentia à vontade. Bruna não vai.

**A agenda herdada.** Metade das reuniões foi criada por quem ocupava o cargo antes. Ninguém lembra o motivo, e cancelar parece grosseria. O teste é perguntar que decisão saiu das três últimas.

**A agenda de especialista.** Quatro blocos de três horas para "trabalhar de verdade". A conta aparece na sexta, na fila de quem esperou.

**A agenda que mostra serviço.** Visitas, passadas, presença. Lembre-se do que se viu nas escolas: a visita sem plano veio junto com avanço menor.

**A agenda da noite.** O dia fica para os outros, e o trabalho com começo e fim vai para depois das 20h. É a mais elogiada de todas. No Quebec, houve quem marcasse oito horas extras de tempos em tempos para alcançar a fila [@boucher2024]. Quando isso vira hábito, o time copia. O assunto está em [aula:burnout].

## Aumentaram a pilha e não tiraram nada
Uma frase daquele estudo resume a queixa mais repetida: acrescentam tarefas novas e nada sai do prato. Uma das respostas mais firmes também veio de lá. Um gerente tinha 150 projetos na lista e disse que dava conta de 20. Combinou com a chefia os critérios, pôs em ordem e traçou uma linha. Quando alguém protestava por um projeto abaixo da linha, ele perguntava qual dos de cima deveria sair [@boucher2024].

A cena mostra o que uma lista de prioridades é. Enquanto todos os itens cabem, ninguém priorizou. A linha só existe quando algo de que alguém gosta fica do lado de baixo.

Há um limite que o relato não esconde: ele era experiente e tinha com quem negociar. Uma gerente no quinto mês pode ouvir "faça caber". Nesse caso, a saída é escrever o que não será feito, para quem pediu, com data. A conta de quanto trabalho cabe está em [aula:cargatrabalho].

## A outra semana, a que deu errado
Para não vender uma agenda exemplar, aqui vai a semana anterior de Nazaré. Ela respondeu tudo no mesmo dia. Aceitou três reuniões "rápidas" que não eram dela. Escreveu a vaga no domingo. Desmarcou Bruna. Na sexta, tinha a caixa de mensagens vazia e nenhuma decisão tomada.

O relatório daquela semana dizia "muito produtiva". O sinal de que ela não tinha sido apareceu na segunda, quando as chefias de edição perguntaram, pela segunda vez, em que ordem os pedidos seriam feitos. Ela não sabia. Ninguém tinha reclamado, porque cada pessoa havia recebido uma resposta educada.

Responder rápido a todos e decidir pouco são duas coisas que andam bem juntas. A primeira esconde a segunda por umas duas semanas.

## Quem paga pela semana de quem gerencia
**O time**, quando a gerente vira o único caminho para uma resposta. **A casa**, porque a noite tem outras pessoas dentro. A pesquisa com ex-dirigentes de universidade registra a cobrança da família por mais convívio [@silva2011, p. 232]. **Quem cuida de alguém**, homem ou mulher, que não pode deslocar para as 21h a parte do trabalho que pede silêncio. Se a promoção exige essa noite, ela escolhe quem pode subir, sem que ninguém tenha escrito a regra.

## Quando não medir a semana
Não anote em um mês de crise: os números só vão confirmar o que você já sabe. Não use a tabela para comparar gerentes, porque times diferentes pedem semanas diferentes, e quem é comparado passa a anotar para sair bem. E não peça ao time que faça o mesmo. Anotar o próprio dia por duas semanas é uma ferramenta; ser obrigado a isso é vigilância, tema de [aula:metricaspessoas].

# agora
## O caderno de duas semanas
Use uma folha. Anote ao fim de cada meio período, e não a cada tarefa.

| hora | o que foi | tipo | veio de quem | alguém mais podia? |
|---|---|---|---|---|
| 10h15 | gráfica devolveu arquivo | imprevisto | gráfica | sim, Mirela |
| 14h00 | texto da vaga | contratação | eu | não |
| | | | | |

Na sexta da segunda semana, responda às quatro perguntas da abertura. Depois escolha **uma** mudança. Duas já competem entre si, e você não vai saber qual funcionou.

## Exercícios
::: exercicio 1. Classifique e desconfie
Uma gerente anotou uma quarta-feira: 2 horas de reunião, 3 de imprevistos, 1 sozinha, 1 de conversa a dois. Ela conclui: "43% da minha semana é imprevisto". a) Que erro há na frase? b) Quantos dias você pediria antes de aceitar um número? c) O que faria com a informação se fosse verdadeira?
:::

::: solucao
a) A conta do dia está certa: 3 de 7 horas dá 43%. A palavra errada é *semana*. É um dia, e talvez escolhido por ter sido ruim.

b) Não há número mágico. Duas semanas cobrem os ritos semanais e quinzenais, e mostram a variação de um dia para outro. Se o trabalho tem época, como o fechamento de um livro, compare uma semana de fechamento com uma sem.

c) Perguntaria de onde vêm. Três horas de "quem sabe isso?" pedem um nome publicado. Três horas de sistema quebrando pedem outra conversa.
:::

::: exercicio 2. O invisível que merece nome
Da lista abaixo, escolha dois itens que devem entrar no relatório de sexta para a diretora, um que deve ser contado só à pessoa envolvida e um que não deve ser escrito em lugar nenhum. Justifique em uma linha cada.

a) A conversa difícil com Jandira. b) O acordo com a gráfica para receber arquivos até as 17h. c) O que Bruna contou sobre um problema de família. d) A conferência de legendas, que agora tem dona.
:::

::: solucao
**Relatório:** b e d. São mudanças que continuam valendo sem Nazaré, e outras áreas dependem delas.

**Só com a pessoa:** a. Rosaura pode saber que a conversa existiu, se for quem decidiu a vaga. O conteúdo é das duas.

**Em lugar nenhum:** c. É da vida de Bruna. O que pode ser escrito é o efeito combinado, com o acordo dela, sem a causa: "Bruna sai às 16h nas próximas três semanas". O que guardar de uma conversa individual está em [aula:roteiro11].
:::

::: exercicio 3. A linha preta
O time tem 160 horas livres por mês. Os pedidos, em ordem de prioridade, custam 60, 45, 40, 30 e 25 horas. a) Onde fica a linha? b) A diretora quer que o quinto entre. O que você pergunta? c) Um colega sugere pular o quarto e encaixar algo de 15 horas que está mais abaixo. Quando isso é bom?
:::

::: solucao
a) Os três primeiros somam 145. O quarto levaria a 175, acima de 160. A linha fica depois do terceiro, com 15 horas de folga.

b) "Qual dos três de cima sai?" Tirar o segundo, de 45, abre 60 horas, e o quinto cabe com 35 de sobra; tirar o terceiro, de 40, também. A escolha é dela, e a conta fica à vista.

c) É bom quando o item pequeno vale por si e a folga existe de fato. Desconfie quando vira rotina: a lista passa a premiar o que é pequeno, e o quarto item, grande e importante, nunca chega. A folga também não é desperdício: a semana de Nazaré teve 16% de imprevistos.
:::

::: exercicio 4. Reescreva o relatório
"Semana puxada. Tivemos um problema no livro de ciências, mas já está resolvido. Também avançamos nas contratações e nas prioridades." Reescreva em até cinco linhas, para Rosaura.
:::

::: solucao
Um exemplo: "O livro de ciências saiu com a legenda da figura 12 trocada. Tomás achou depois da impressão; a editoria decidiu por errata, que chega às escolas até o dia 20. A conferência de legendas não tinha dona, e agora é da Mirela. Enviamos proposta a uma candidata, com resposta até quarta. Paramos o projeto de Evaristo, avisado antes. Preciso de você em uma coisa: confirmar que conversa individual só cai por emergência."

Compare. O segundo diz qual erro, quem achou, o que foi decidido, o que mudou no sistema, o que parou e o que pede. Não diz que a semana foi puxada.
:::

## Um caso de qualificação: quem está com a semana errada?
::: exercicio 5. Duas gerentes e um número
A diretoria da Pitombeira recebeu um levantamento, com dados de agenda de um mês. Nazaré tem 21% do tempo em reunião. Lourdes, que gerencia a produção gráfica com 22 pessoas em dois turnos, tem 48%. O consultor recomenda que Lourdes "adote o modelo de Nazaré" e corte reuniões pela metade.

Outros dados: o time de Lourdes teve uma saída no ano, o de Nazaré teve duas. Metade das reuniões de Lourdes são encontros de dez minutos na troca de turno. A agenda não registra conversas de corredor. Nazaré anota as conversas a dois como "conversa"; Lourdes, como "reunião".

Escreva um parecer de até uma página: o que os dados permitem dizer, o que não permitem, e o que você recomenda.
:::

::: solucao Uma resposta defensável, comentada
**O que os dados não permitem.** Comparar 21% com 48%. As duas usam a palavra "reunião" para coisas diferentes: somando reunião e conversa a dois, Nazaré vai a 40%. O número de Lourdes também mistura troca de turno, que é operação, com reunião de decisão. E a agenda mostra o que foi marcado, não o que aconteceu.

**O que eles sugerem, com cautela.** Uma saída em 22 pessoas e duas em sete apontam na direção contrária à do consultor. É pouco para concluir: com números tão pequenos, uma única pessoa que muda de cidade altera tudo.

**O que é diferente de verdade.** Lourdes gerencia dois turnos. Cortar a troca de dez minutos pode economizar uma hora por semana dela e custar um erro de máquina. O tipo de hora importa mais do que a soma, como nas escolas estudadas por Grissom e colegas [@grissom2013].

**Recomendação.** Não aplicar o corte. Pedir às duas duas semanas de anotação com a mesma lista de tipos. Perguntar a cada time quais reuniões fariam falta. Rever as de decisão, em que há mais chance de sobra. E perguntar a quem encomendou o levantamento qual problema ele queria resolver.

**Outra resposta defensável** aceita um corte experimental em uma parte das reuniões de Lourdes, escolhida por ela, com prazo de um mês e um sinal combinado para voltar atrás.

**Correção, de 0 a 5.** Um ponto por notar que a palavra foi usada de dois modos; um por refazer a soma; um por não tratar a saída de pessoas como prova; um por separar a troca de turno; um por recomendar algo que dá para desfazer e que ouve as gerentes. Zera quem escolhe "a melhor gerente".
:::

## Para usar na segunda-feira
1. Escreva na agenda o nome do compromisso, e não "ocupada". Quem marca por cima passa a saber o que derruba.
2. Combine com a sua chefia a lista do que pode ser desmarcado sem perguntar.
3. Ache a reunião herdada que não decidiu nada nas últimas três vezes e proponha encerrá-la, com data.
4. Conte, por dois dias, quantas perguntas outra pessoa poderia ter respondido.
5. Na sexta, escreva meia página: o que ficou pronto, quem fez, o que mudou, o que parou e um pedido.

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Em times de tecnologia brasileiros, que parte dos imprevistos de quem gerencia poderia ter sido resolvida por outra pessoa, e isso muda depois que se publica quem responde pelo quê?

**Método.** Vinte gerentes anotam os imprevistos por três semanas. Metade, por sorteio, publica então uma lista de quem responde por cada assunto; a outra metade publica depois. Anotam mais três semanas.

**Ameaças.** Anotar já muda o comportamento, e por isso o grupo que espera também anota. Com vinte pessoas, só um efeito grande aparece. Quem se oferece para o estudo já se importa com o assunto.

# lembrar
## O que está firme, o que é aposta e o que é da aula
**Firme.** O dia de quem gerencia é picado, cheio de gente e com pouco tempo contínuo. Isso aparece em observação direta, em diários e em entrevistas, em países e setores diferentes.

**Razoável.** O tipo de hora importa mais do que a soma. A evidência que lemos vem de escolas de um distrito americano, por associação.

**Contestável.** Que a fragmentação seja um defeito. Parte dela é o serviço. O erro de quem chega é tentar eliminar as duas partes juntas, a que é serviço e a que é falta de combinado.

**Da aula.** A semana inteira de Nazaré, com todos os números, a tabela da origem dos imprevistos e as seis agendas. São material para comparar com o seu, e não dados.

**Até onde lemos.** Das onze obras desta aula, quatro foram lidas só no resumo: as duas sobre escolas, a sueca e a de observação de escritório. São justamente as que mediram o tempo de perto. Quem for usar um número delas em uma decisão deve abrir o artigo.

## O que ainda se discute
::: debate Proteger a agenda ou ficar disponível?
**Proteger.** Trabalho que pede concentração não sai em pedaços de doze minutos, e uma parte da gerência é assim: avaliar, orçar, escrever uma decisão. Quem não reserva faz isso à noite.

**Ficar disponível.** Uma revisão recente reuniu 49 estudos sobre quem acumula cuidado de pacientes e gerência de enfermagem. Quando reuniões e deslocamentos tiravam a gerente da unidade, o apoio às pessoas diminuía [@siwan2026]. Quem some não recebe a notícia cedo.

As duas são compatíveis se a disponibilidade tiver lugar e hora conhecidos. O que não funciona é prometer porta aberta e viver de porta fechada.
:::

## Três perguntas em aberto
::: aberto Que divisão da semana faz bem ao time?
Há retratos de como o tempo se divide e pouca prova de qual divisão ajuda. Um caminho seria sortear, entre gerentes que aceitem, uma mudança pequena, como uma hora semanal de revisão de decisões com uma pessoa do time, e medir o que ocorre em seis meses.
:::

::: aberto O que acontece com a semana quando um assistente de IA resume, responde e marca?
O diário dos estudos citados é anterior a essas ferramentas. Elas podem reduzir a hora das mensagens. Podem também aumentar o número delas, já que escrever ficou barato. Uma medida honesta contaria as mensagens recebidas pelo time, e não só o tempo da gerente.
:::

::: aberto Quem gerencia pessoas à distância precisa de outra semana?
As amostras de 2020 são de emergência. Falta observar times que escolheram trabalhar assim, com anos de prática. [aula:remoto] trata do que se combina enquanto a resposta não vem.
:::

## O que faria esta aula mudar de conselho
Uma pesquisa que mostrasse, com sorteio, que gerentes com agenda toda aberta têm times melhores do que gerentes com blocos protegidos. Ou o contrário, com efeito grande. Por ora, o conselho é modesto: saiba para onde o seu tempo vai antes de decidir para onde deveria ir.

## Leve isto
No fim da semana, a pergunta "o que eu produzi?" vai dar em pouca coisa. Troque por esta: o que andou, quem fez andar, e o que teria parado se eu não estivesse aqui? A terceira resposta é a que você precisa diminuir.
