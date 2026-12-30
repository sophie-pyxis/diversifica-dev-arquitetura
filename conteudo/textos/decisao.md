# ideia
## Decidir é aceitar que voltar passa a custar
Uma equipe pode falar em trocar de banco de dados durante um ano inteiro sem decidir nada. Também pode decidir em um minuto, sem perceber, quando alguém grava o primeiro pedido de verdade em um banco escolhido por hábito. O que separa os dois casos é um fato: a partir de certo ponto, desfazer passa a ter preço. A conversa não mudou esse preço; a gravação mudou.

::: definicao Decisão de arquitetura (definição de trabalho desta aula)
É uma escolha entre opções possíveis que (1) já criou ou vai criar um **compromisso**, isto é, algo que custa trabalho, dinheiro ou acordo para desfazer; (2) tem esse custo acima do limite que a organização combinou, ou alcança gente fora de quem escolheu; e (3) afeta o sistema como um todo: sua forma, suas qualidades ou o que outros podem supor sobre ele.
:::

As três partes fazem trabalhos diferentes. A primeira separa decisão de intenção: "vamos usar eventos no futuro" ainda não compromete ninguém. A segunda é a régua da aula. A terceira evita que toda despesa grande vire arquitetura: assinar o aluguel do escritório é caro de desfazer e não muda o sistema.

Ann Langley, Henry Mintzberg e colegas olharam para a pesquisa sobre decisão nas organizações e apontaram um vício: tratar "a decisão" como uma coisa sólida, com hora marcada, quando a relação entre comprometer-se e agir é cheia de ambiguidade. Há ação sem decisão, há decisão que nunca vira ação, e as questões andam ligadas em rede, não em fila [@langley1995]. Guarde essa crítica. Ela não destrói a régua, mas avisa que a régua mede **escolhas que alguém enxergou**, e boa parte dos compromissos nasce sem que ninguém enxergue.

## A arquitetura deixou de ser só o desenho
Durante muito tempo, "arquitetura de software" quis dizer estrutura: caixas, ligações, forma. Em 1992, Dewayne Perry e Alexander Wolf já incluíam um terceiro ingrediente, a razão das escolhas, ao lado dos elementos e da forma. A razão, porém, ficou como nota de rodapé por mais de uma década: os métodos da época mencionavam sua importância e davam pouca orientação sobre como registrá-la, segundo a revisão de Uwe van Heesch, Paris Avgeriou e Rich Hilliard [@heesch2012, p. 1].

A virada veio em 2005. Anton Jansen e Jan Bosch propuseram ver a arquitetura como um **conjunto de decisões de projeto explícitas**. O argumento deles é sobre perda: quase todo o conhecimento das decisões fica embutido no sistema, sem representação própria, e por isso evapora. A arquitetura fica cara de mudar, complexa, e se desgasta conforme evolui [@jansen2005]. A partir daí, a pergunta "qual é a arquitetura?" ganhou uma segunda resposta possível. A primeira é um diagrama. A segunda é uma lista: "estas são as escolhas que sustentam o diagrama".

Philippe Kruchten organizou essa lista em quatro tipos, que outras pesquisas continuam usando [@soliman2019, p. 26; @shahbazian2017, p. 9].

| Tipo | O que afirma | Na cooperativa |
|---|---|---|
| existência | algo existirá no sistema | "haverá um banco só para pedidos" |
| proibição | algo não existirá | "nenhum relatório lê esse banco direto" |
| propriedade | uma regra ou qualidade que atravessa tudo | "toda mensagem leva data com fuso" |
| executiva | algo do negócio, das pessoas ou do processo que limita as outras | "só usaremos produtos com suporte em português" |

A tabela ajuda porque as linhas se escondem de modos diferentes. A existência aparece no diagrama. A propriedade não aparece em lugar nenhum: ela está em todas as caixas ao mesmo tempo. A executiva costuma estar em um contrato ou na cabeça de alguém da diretoria. E a proibição é a mais invisível de todas, porque não deixa peça para apontar. Ela é o assunto da aula seguinte, [aula:naoescopo].

## Quatro autores, quatro réguas
Quase todas as definições usam a palavra "significativa": arquitetura é o conjunto das decisões *significativas*. A palavra empurra o problema para a frente. Significativa para quem, medida como? Os autores discordam mais do que parece.

**A régua do assunto.** Michael Nygard, no texto que popularizou o registro curto de decisões, chama de significativas as que afetam a estrutura, as características não funcionais, as dependências, as interfaces ou as técnicas de construção [@nygard2011]. Você decide pelo tema. É rápido, e qualquer pessoa aplica. O defeito é que o tema não diz o tamanho: uma interface lida por uma equipe e outra lida por quarenta caem na mesma gaveta.

**A régua social.** Martin Fowler transcreve um argumento de Ralph Johnson contra as definições por estrutura. O que torna um componente significativo? As pessoas experientes do projeto dizem que ele é. A arquitetura seria o entendimento compartilhado delas sobre o sistema, uma construção social; por isso, o mesmo banco de dados pode ser arquitetura em um sistema de cadastro e um detalhe em um programa de imagens médicas [@fowler2003, p. 2-3]. É a régua mais honesta sobre como as coisas acontecem, e a mais perigosa: ela não tem como dizer que as pessoas experientes erraram.

**A régua da mudança.** No mesmo texto há outra ideia de Johnson: arquitetura são as decisões que a gente gostaria de acertar cedo, porque as *percebe* como difíceis de mudar [@fowler2003, p. 3]. Michael Waterman, depois de ouvir 44 pessoas de 36 organizações em sua tese de doutorado, juntou as duas: arquitetura é o conjunto das decisões que quem tem experiência na equipe precisa entender e que são difíceis, e portanto caras, de mudar durante o desenvolvimento [@waterman2014, p. 32].

**A régua do dinheiro.** Eltjo Poort e Hans van Vliet propõem uma conta. A significância de uma preocupação é o orçamento que a organização teria de reservar para cuidar dela: o custo de tratá-la mais o risco, isto é, a soma de probabilidade vezes impacto de cada coisa que pode dar errado [@poort2012, p. 6-7]. Aqui a dificuldade de voltar atrás é só uma das parcelas.

Uma quinta régua, de Olaf Zimmermann, é uma lista de perguntas para triagem em um ou dois minutos: valor ou risco alto para o negócio, interesse de alguém com muito peso, qualidade muito além do habitual, dependência externa que não se controla, efeito que atravessa o sistema, novidade para a equipe, e histórico de problemas em contexto parecido. O autor avisa que a lista não é uma calculadora de pesos [@zimmermann2020].

O que muda na prática? Aplique cada uma às quatro escolhas da cooperativa.

| Escolha | Assunto | Social | Mudança | Risco e custo |
|---|---|---|---|---|
| cor do botão | não | não | não | não |
| banco de dados | sim | depende | sim | sim |
| número do pedido | sim | só se alguém notar | sim | sim |
| formato da data | sim | quase nunca | não, são 2 dias | depende do que quebra |

A última linha é a que ensina. Quem usa a régua social ou a da mudança deixa a data passar. Quem usa a do assunto pega, mas pega também dezenas de interfaces sem importância. A régua da aula chega à data por outro caminho, o alcance. **Nenhuma régua é neutra: cada uma tem um tipo de erro preferido**, e escolher a régua é escolher com qual erro se prefere conviver.

## O que a régua da aula deixa de fora
Custo de voltar e alcance cabem em uma conversa de dez minutos. O preço dessa economia são três pontos cegos.

**O dano antes da volta.** Uma escolha pode ser desfeita em um dia e, até ser desfeita, ter exposto dados de milhares de pessoas. O custo de reverter o programa é pequeno; o de reverter a consequência é infinito. Segurança, privacidade e segurança física pedem uma terceira pergunta: "enquanto estiver errado, quem se machuca?".

**A chance de querer voltar.** Trocar de linguagem custaria anos, e talvez ninguém queira trocar nunca. Uma escolha caríssima de desfazer e quase certa pede menos conversa do que uma cara e duvidosa. É o que a conta de Poort e van Vliet captura e a régua da aula não.

**A falta de alternativa.** Se a lei manda guardar um documento por cinco anos, não há decisão, há uma **restrição**. O que ainda pode ser decidido é como cumpri-la.

## Duas teorias que dizem que a régua chega tarde
A aula supõe que dá para estimar o custo de voltar no momento de decidir. Duas tradições, nascidas longe do software, duvidam disso por razões diferentes.

**O dilema do controle.** David Collingridge estudou como as sociedades tentam governar tecnologias, e o problema que ele descreveu leva seu nome. No começo, a tecnologia ainda pode ser mudada, e ninguém sabe bem que danos ela trará. Quando os danos ficam visíveis, ela está tão entranhada que mudar custa caro demais, ou já não dá [@eguiluz2025, p. 1, 4]. Troque "tecnologia" por "escolha de projeto" e aparece um defeito na primeira coluna. **O número é mais incerto justamente quando seria mais útil.** No primeiro dia, a equipe estima mal e pode mudar tudo. No terceiro ano, sabe exatamente quanto custa, e não pode mais.

Audley Genus e Andy Stirling, que releram a obra inteira, notam que o dilema é muito mais citado do que estudado, e que as partes esquecidas tratam de método e de filosofia da decisão [@genus2018]. O uso apressado conclui que não há o que fazer. A leitura que serve a esta aula é outra: se não dá para saber cedo, escolha de modo que ainda dê para corrigir quando souber. A régua deixa de ser uma previsão e vira um pedido, o de manter barata a volta enquanto se aprende.

**Os problemas malcomportados.** O termo em inglês é *wicked*. Horst Rittel e Melvin Webber escreveram em 1973 sobre o planejamento de cidades e serviços públicos. Para eles, há problemas em que a formulação já é a solução: quem define o que está errado já escolheu para onde ir. Neles não existe teste imediato, nem ponto natural de parada, e cada tentativa deixa marcas que não se apagam. Quando a ação não tem volta e a consequência dura muito, dizem os autores, toda tentativa conta [@rittel1973, p. 161-163].

O golpe na régua vem da primeira ideia. As quatro escolhas da cooperativa chegaram prontas ao quadro. Quem as escreveu já tinha decidido que o problema era "fazer um aplicativo". Se o problema fosse "as pessoas idosas não conseguem pedir", a lista teria telefone, entregador que anota e horário de ligação, e nenhum banco de dados no topo. **A decisão mais cara de desfazer costuma ser a de como o problema foi descrito, e ela nunca aparece na lista de escolhas.**

As duas críticas têm alcance desigual. A maior parte do trabalho de uma equipe é bem mais mansa do que uma cidade: dá para testar, medir e voltar. Rittel e Webber reconhecem que a engenharia tem problemas assim [@rittel1973, p. 163]. Por isso a régua continua servindo, com uma pergunta posta antes dela: "quem disse que o problema é este, e quem discordaria?".

## Vizinhas que se confundem
**Requisito que muda a arquitetura** é uma necessidade; a decisão é a resposta a ela. Lianping Chen, Muhammad Ali Babar e Bashar Nuseibeh entrevistaram 90 profissionais para caracterizar esses requisitos e tratam os dois lados como coisas que se influenciam [@chen2013]. A aula [aula:atributos] cuida deles.

**Suposição** é algo tomado como verdade sem prova. Uma decisão sempre se apoia em algumas. Quando a suposição cai, a decisão pode cair junto, e a parte "Quebre" mostra um caso em que isso custou um foguete.

**Registro** é o texto que conta a decisão. Há decisão sem registro e registro sem decisão. O formato está em [aula:adr].

**Reversibilidade** é a propriedade que a primeira coluna da régua mede. Como ajustar o rigor a ela, com portas de ida e de volta, é assunto de [aula:reversivel]. Aqui interessa o passo anterior: descobrir quais escolhas merecem essa pergunta.

# imagine
A parede acerta em um ponto que passa despercebido. Ninguém descobre que uma parede sustenta o andar de cima olhando para a parede: descobre olhando para o que está **apoiado** nela. Em software é igual. O número do pedido não tem nada de especial por dentro. O que o torna uma parede são as etiquetas, as notas e as planilhas que se apoiam nele.

Ela engana de dois modos. Na casa, a parede nasceu estrutural, e a planta mostra. No software, uma divisória de gesso vira estrutural depois de pronta, porque alguém, em outra sala, encostou uma laje nela sem avisar. A classificação de uma escolha muda com o tempo, e ninguém recebe um aviso.

E a casa tem física. No software, dá para tirar o peso da parede. Fowler conta o caso de um administrador de banco de dados que criou um modo de mudar o esquema e levar os dados junto; com isso, o esquema deixou de ser arquitetura naquele projeto. Daí a conclusão dele de que uma das tarefas mais importantes de quem faz arquitetura é **remover arquitetura**, achando modos de eliminar o que é irreversível. Johnson completa com o limite: dá para tornar qualquer aspecto fácil de mudar, mas não todos ao mesmo tempo, porque cada facilidade acrescenta complexidade [@fowler2003, p. 4].

O que a analogia esconde é quem mora em cima. Na reforma, quem decide derrubar a parede costuma ser quem mora na casa. Em um sistema, o andar de cima é de outra equipe, ou de uma pessoa que usa o serviço e nunca foi convidada para a reunião.

# preveja
## Confundimos difícil com importante
A aula mostrou uma equipe que gastou seis horas com um botão. A explicação que mais circula é uma sátira de C. Northcote Parkinson sobre um comitê que aprova uma usina em minutos e discute longamente um abrigo de bicicletas. É uma boa história, e não é um dado. Nesta busca, não encontramos um experimento que testasse a versão original, com um comitê e uma pauta.

Encontramos algo mais útil, no nível da pessoa. Aner Sela e Jonah Berger partiram de uma regra que todo mundo usa: decisões importantes costumam ser difíceis. E se a mente aplicar a regra ao contrário, "está difícil, então deve ser importante"? Em um dos quatro experimentos, a tarefa era escolher entre dois voos, e a dificuldade era só uma letra ruim de ler. Quando a escolha tinha sido apresentada como pouco importante, a letra ruim fez o tempo médio subir de 35,9 para 51,3 segundos, e as pessoas passaram a dizer que acertar era mais importante: de 3,6 para 5,1, em uma escala de sete pontos. Quando a escolha tinha sido apresentada como importante, a letra não mudou nada. E quando avisaram que a letra poderia atrapalhar, o efeito quase sumiu: 37,5 segundos [@sela2012].

O primeiro experimento do artigo interessa ainda mais a esta aula, por causa do modo como "importante" foi criado. Para metade das 106 pessoas, a escolha era definitiva. Para a outra metade, podia ser trocada quando quisessem. É a nossa primeira coluna. Com a escolha reversível e opções trabalhosas de comparar, as pessoas gastaram mais tempo do que queriam e saíram menos satisfeitas [@sela2012].

::: limite Até onde isso vai
São escolhas individuais, de segundos, feitas por participantes pagos na internet. Uma reunião de arquitetura tem hierarquia, história e horas. O salto entre as duas é uma inferência desta aula, plausível e não testada.
:::

O que dá para levar para a segunda-feira é a correção que funcionou no experimento: **nomear a fonte da dificuldade**. Antes de aceitar que um assunto merece mais uma hora, alguém pergunta: "está difícil porque as consequências são grandes, ou porque há muitas opções parecidas?". No segundo caso, sortear é um método decente.

## O grupo conversa sobre o que todos já sabem
Por que o banco de dados ficou com uma hora? Uma causa provável não é preguiça. É o modo como grupos trocam informação. Jessica Mesmer-Magnus e Leslie DeChurch reuniram 72 estudos, com 4.795 grupos. No recorte que mediu do que se fala, os grupos gastaram muito mais tempo com informação que todos já tinham do que com a que só uma pessoa tinha: correlação corrigida de 0,69, a partir de 23 amostras. E a tendência foi **mais forte quando a tarefa não tinha uma resposta que se pudesse demonstrar**, 0,86 contra 0,62 [@mesmer2009].

Decisão de arquitetura é quase sempre do segundo tipo: não há gabarito. Então a pessoa que sabe que o estoque lê aquela data, e é a única que sabe, tende a não falar, ou a falar uma vez e não ser ouvida. A cor do botão, que todos enxergam, ocupa a sala.

Os mesmos dados trazem o remédio. Discussão estruturada e cooperação andaram junto com mais troca de informação [@mesmer2009]. A coluna "quantos times mudam" é uma estrutura desse tipo. Ela obriga a fazer, para cada escolha, uma pergunta cuja resposta está na cabeça de quem está calado.

::: exemplo Uma rodada que custa seis minutos
Antes de qualquer debate, cada pessoa escreve, sozinha, a resposta a duas perguntas por escolha: "o que, que eu conheço, encosta nisso?" e "quem sofreria se isso mudasse sem aviso?". Depois se leem as respostas em voz alta, sem comentar. O debate só começa em seguida. A rodada escrita separa o que se sabe do que se tem coragem de dizer.
:::

## O mesmo número muda no mês seguinte
A régua depende de estimar dias. Quanto se pode confiar em uma estimativa dessas? Stein Grimstad e Magne Jørgensen deram as mesmas sessenta tarefas a sete profissionais experientes, ao longo de três meses. Sem avisar, seis tarefas voltaram, com pelo menos um mês de intervalo. A diferença entre as duas estimativas **da mesma pessoa para a mesma tarefa** foi de 71% em média e de 50% na mediana. Em 28 dos 42 pares, passou de 25% [@grimstad2007, p. 1, 8]. São só sete pessoas, e os próprios autores apontam isso como ameaça à robustez [@grimstad2007, p. 4].

O erro comum de previsão, então, é duplo. Quem lê "60 dias" imagina uma medida, e é um palpite com margem larga. E quem descobre a margem larga conclui que a régua não serve, o que também está errado. A parte "Veja acontecer" mostra que uma régua ruim em volta do limite pode ser excelente longe dele.

## Quem decide nem sempre é quem tem o título
Pergunte a uma empresa quem toma as decisões de arquitetura, e virá um cargo. Klara Borowa, Dominik Nowak e Mikołaj Nowak perguntaram a 54 pessoas de empresas diferentes, a maior parte na Polônia e em outros países da Europa. Em 38 das 54 equipes não havia arquiteta ou arquiteto formal [@borowa2026, p. 5]. A palavra final ficava em geral com gente sênior ou líderes técnicos, em um papel informal, sustentado por reconhecimento dos colegas [@borowa2026, p. 13]. Entre as pessoas com até três anos de experiência, 26% disseram nunca participar dessas decisões [@borowa2026, p. 7].

No Brasil, a dissertação de Fagner Candido da Silva, na UFPE, ouviu 33 pessoas responsáveis por decisões de arquitetura. Trinta e uma disseram que a equipe decide junto, e 17 disseram que não existe um momento certo: as decisões aparecem a qualquer hora [@silva2023, p. 60]. É uma amostra por conveniência, recrutada em redes sociais, e o autor diz que isso reduz o poder de generalizar [@silva2023, p. 71].

Junte os dois estudos. Se não há cargo nem hora marcada, **a decisão de arquitetura não se anuncia**. Alguém precisa reconhecê-la no meio de uma tarefa comum. Para isso serve uma régua curta, que caiba na memória de todo mundo, inclusive de quem chegou ontem.

# rodar
## Quantos dias de erro pagam uma hora de registro
A régua da aula tem um limite, 10 dias, e a aula diz que ele é da equipe. De onde uma equipe tira o seu? Dá para derivá-lo de três números mais fáceis de discutir do que o próprio limite.

Chame de $r$ o custo de conversar e registrar uma escolha. Chame de $p$ a chance de alguém precisar mexer nela, ou entendê-la, enquanto o sistema viver. Chame de $q$ a parte da perda que o registro evita, porque quem chega não repete a investigação nem desfaz algo que tinha motivo. E chame de $L$ a perda em dias, se a mudança for feita às cegas.

::: teorema O limite que paga o registro
Se o único objetivo é gastar o mínimo esperado de dias, vale registrar a escolha quando
$$ p\,q\,L > r, \qquad \text{isto é,} \qquad L > L^* = \frac{r}{p\,q}. $$
:::

::: demonstracao
Sem registro, a perda esperada é $pL$. Com registro, paga-se $r$ com certeza, e a perda esperada cai para $p(1-q)L$. Registrar custa menos quando $r + p(1-q)L < pL$. Subtraindo $p(1-q)L$ dos dois lados, sobra $r < pqL$. Como $p$ e $q$ são positivos, dividir por $pq$ mantém a desigualdade.
:::

Com números inventados para a aula: registrar custa meio dia, há 1 chance em 4 de alguém precisar, e o registro evita um quinto da perda. O limite sai $0{,}5 / (0{,}25 \times 0{,}2) = 10$ dias. A régua da cooperativa não caiu do céu: ela equivale a essas três apostas.

Isso muda a conversa. "Dez dias é muito?" não tem resposta. "Um registro nosso custa mesmo meio dia?" tem. Se a equipe adotar um modelo de uma página e o custo cair para uma hora, um oitavo de dia, o limite cai para 2,5 dias. **O jeito de registrar mais decisões não é pedir disciplina; é baratear o registro.** Em uma pesquisa com 81 profissionais, a maior parte na Austrália e na Nova Zelândia, a causa mais citada para não documentar os motivos do projeto foi falta de tempo ou orçamento, 60,5%; só 4,9% disseram não saber que era preciso [@tang2005, p. 11].

Quanto custa de verdade? Há uma medida, de um projeto só. Van Heesch e colegas documentaram depois do fato as 56 decisões de um sistema, com motivos, relações e ordem. Gastaram cerca de 0,65% do esforço total de desenvolvimento, menos de uma hora a cada cem [@heesch2012, p. 15]. A maior parte foi para redescobrir as decisões, porque nada tinha sido escrito na época. Um projeto não faz uma lei, mas sugere que o custo que as pessoas alegam e o custo que elas teriam podem estar distantes.

O modelo tem um limite sério: trata a perda como dias de trabalho. Se a perda é a confiança de quem usa ou a segurança de alguém, não a converta em dias para caber na fórmula. Registre.

## O "ou" da régua é uma afirmação forte
A régua junta dois motivos com "ou". Parece um detalhe de redação, e é uma hipótese sobre quanto custa combinar com outros times.

Suponha que desfazer custe $d$ dias de trabalho próprio e mais $k$ dias para cada time além do primeiro: reuniões, espera, teste em conjunto. A perda fica $L = d + k(t-1)$, com $t$ times. Registrar quando $L \ge L^*$ é uma reta. Registrar quando "$d \ge L^*$ ou $t > 1$" é um degrau. Os dois dizem o mesmo?

Volte à data: 2 dias, 3 times. A reta dá $2 + 2k$. Com limite 10, ela só vira decisão se $k \ge 4$. Se combinar com um time vizinho custar 3 dias, a conta dá 8, e **a data volta a ser um detalhe**. A resposta da previsão, "são 3 escolhas", depende dessa hipótese escondida.

::: teorema Quando o degrau e a reta concordam
Seja $m$ o menor custo de volta possível, em dias. Para todo $d \ge m$ e todo $t \ge 1$ inteiro, a regra do "ou" e a regra da reta dão a mesma classificação se, e somente se, $k \ge L^* - m$.
:::

::: demonstracao
Com $t = 1$, as duas regras perguntam se $d \ge L^*$, e concordam sempre. Com $t \ge 2$, a regra do "ou" registra sempre. A reta registra quando $d + k(t-1) \ge L^*$. O lado esquerdo cresce com $d$ e com $t$, então o caso mais difícil é $d = m$ e $t = 2$, que exige $m + k \ge L^*$. Se essa condição vale, vale para todos os outros casos, e as regras concordam. Se não vale, o par $d = m$, $t = 2$ é registrado por uma e não pela outra.
:::

Para a cooperativa, com $m = 1$ e $L^* = 10$, o "ou" afirma que combinar com **um** time vizinho custa pelo menos 9 dias. Em uma empresa em que os times almoçam juntos, é exagero, e a régua vai encher a pauta. Entre empresas diferentes, com contrato no meio, 9 dias é otimismo.

Há um motivo para suspeitar de que $k$ seja maior do que as pessoas dizem. Se cada time fica pronto na data combinada com probabilidade 0,9, e os atrasos são independentes, a chance de todos estarem prontos é $0{,}9^t$. Com 3 times, 73%. Com 4, 66%. Com 8, 43%. Mudança que precisa ser simultânea não soma dificuldades: multiplica chances menores que 1.

## A régua erra muito no meio e pouco nas pontas
E se os dias estimados vierem com o ruído que Grimstad e Jørgensen mediram? A conta supõe que o custo real existe e que a estimativa o multiplica por um fator aleatório de mediana 1 (uma distribuição log-normal). O espalhamento de 0,42 foi escolhido por nós para que duas estimativas da mesma tarefa difiram 50% na mediana, como no estudo.

| Custo real | Chance com uma estimativa | Chance com a média de duas |
|---|---|---|
| 1 dia | 0% | 0% |
| 2 dias | 0% | 0% |
| 5 dias | 5% | 1% |
| 8 dias | 30% | 24% |
| 10 dias | 50% | 50% |
| 12 dias | 67% | 72% |
| 20 dias | 95% | 99% |
| 40 dias | 100% | 100% |
| 60 dias | 100% | 100% |

Leia a coluna do meio. Uma escolha que custa 40 ou 60 dias passa na régua praticamente sempre, mesmo com palpites tão instáveis. Uma de 1 ou 2 dias, nunca. A confusão mora entre 5 e 20 dias: no limite exato, a régua é uma moeda.

```svg alt="Curva em S: a chance de registrar é quase zero até 2 dias, metade em 10 dias e quase um a partir de 20 dias; a faixa entre 5 e 20 dias está destacada como zona de dúvida" legenda="O eixo de baixo cresce por multiplicação. Procure o custo real da sua escolha e suba até a curva. Fora da faixa amarela, uma estimativa ruim já classifica certo."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="178" y="46" width="108" height="150" fill="#3a3216"/><path d="M52 40V196H380" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M232 46V196" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><polyline points="52,196 106,196 138,196 160,194 178,189 192,179 204,166 215,151 224,136 232,121 239,108 246,96 258,78 269,66 278,58 286,53 304,48 318,47 340,46 372,46" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="232" cy="121" r="6" fill="#facc15"/><text x="52" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">1</text><text x="106" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">2</text><text x="178" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">5</text><text x="232" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">10</text><text x="286" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">20</text><text x="372" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">60</text><text x="44" y="51" font-size="15" text-anchor="end" fill="#e6edf3">1</text><text x="44" y="201" font-size="15" text-anchor="end" fill="#e6edf3">0</text><text x="60" y="19" font-size="15" fill="#6aaeff">chance de a régua mandar registrar</text><text x="232" y="41" font-size="15" text-anchor="middle" fill="#facc15">zona de dúvida</text><text x="114" y="184" font-size="15" text-anchor="middle" fill="#34d399">detalhe claro</text><text x="336" y="84" font-size="15" text-anchor="middle" fill="#34d399">decisão clara</text><text x="214" y="246" font-size="15" text-anchor="middle" fill="#94a3b8">custo real de voltar, em dias</text></svg>
```

Parece motivo para caprichar nas estimativas do meio. A conta diz o contrário. Classificar errado custa a diferença entre o que se gastou e o que se deveria gastar, $\lvert pqL - r \rvert$, e essa diferença é **zero no limite**. Com os números da aula, e contando o dia com 8 horas:

| Custo real | Chance de errar a classe | Preço do erro | Perda média |
|---|---|---|---|
| 5 dias | 5% | 0,25 dia | 6 minutos |
| 8 dias | 30% | 0,10 dia | 14 minutos |
| 12 dias | 33% | 0,10 dia | 16 minutos |
| 20 dias | 5% | 0,50 dia | 12 minutos |
| 40 dias | menos de 0,1% | 1,50 dia | menos de 1 minuto |

A régua erra muito justamente onde errar custa pouco. Uma segunda estimativa, para um custo real de 8 dias, baixa a chance de erro de 30% para 24% e poupa, em média, 3 minutos. Qualquer reunião para obtê-la custa mais do que isso.

Daí sai uma regra de trabalho que contraria o costume: **perto do limite, não refine a estimativa; escolha um lado e siga**. Longe dele, também não refine, porque a classe não muda. Discutir se o banco custa 50 ou 70 dias é desperdício. A segunda opinião vale quando o que está em dúvida não são os dias: alguém pode se machucar, ou talvez exista um time que ninguém lembrou.

O cálculo tem duas fraquezas. Supõe que as duas estimativas erram de modo independente, e duas pessoas que aprenderam com o mesmo projeto erram juntas. E supõe que não há viés: se a equipe sempre estima para menos, a curva inteira se desloca, e escolhas de 15 dias passam por detalhe. O segundo problema se corrige olhando para trás, com uma pergunta a cada trimestre: "o que chamamos de detalhe e custou caro?".

## Dez escolhas pequenas podem fazer uma grande que ninguém escolheu
A régua olha uma escolha de cada vez. Há um tipo de compromisso que ela não vê, por construção.

O economista Alfred Kahn chamou de tirania das pequenas decisões o caso em que muitas transações, cada uma limitada em tamanho e em horizonte, somam um resultado que as mesmas pessoas talvez reprovassem se alguém o pusesse em votação [@kahn1966]. William Odum levou a ideia para a ecologia. Ninguém planejou destruir quase metade dos pântanos costeiros de Connecticut e Massachusetts entre 1950 e 1970. Foram centenas de aterros pequenos. A decisão grande aconteceu depois do fato, por acúmulo, sem que a pergunta central fosse feita em nível nenhum [@odum1982, p. 728].

Na cooperativa, o caso seria assim. Alguém pede um relatório, e o caminho mais curto é ler a tabela de pedidos direto. Desfazer custa 4 dias. Detalhe. No mês seguinte, outro relatório, mais 4 dias. Detalhe.

| Mês | O que se acrescentou | Custo de desfazer este item | Custo de desfazer todos |
|---|---|---|---|
| 1 | relatório de vendas lê a tabela | 4 dias | 4 dias |
| 2 | planilha do estoque lê a tabela | 4 dias | 8 dias |
| 3 | painel da diretoria lê a tabela | 4 dias | 12 dias |
| 6 | mais três leitores | 4 dias cada | 24 dias |

Nenhuma linha passa na régua. No sexto mês, a cooperativa tem uma decisão de arquitetura de 24 dias que ninguém tomou: "a tabela interna de pedidos é uma interface pública".

O conserto é somar por **aquilo em que as escolhas se apoiam**, e não por escolha. A pergunta que pega o caso é: "esta é a terceira vez que fazemos isto?". Na terceira, a escolha da vez deixa de ser "mais um relatório" e passa a ser "queremos que todos leiam esta tabela?". É barato perguntar, e é a única coluna da régua que olha para trás.

# linhas
## Os dias da primeira coluna são a soma de quatro contas
"60 dias para voltar atrás" parece um número só. Quem estima de uma vez costuma pensar na primeira parte e esquecer as outras.

| Parcela | Pergunta que a revela | No banco de dados da cooperativa |
|---|---|---|
| refazer o trabalho | o que precisa ser escrito de novo? | consultas, configuração, rotina de cópia |
| levar o que se acumulou | o que já existe no formato antigo? | todos os pedidos gravados até hoje |
| conviver | por quanto tempo os dois existem juntos? | semanas gravando nos dois, conferindo |
| o que saiu de casa | o que já foi entregue e não volta? | notas emitidas, cópias em planilhas alheias |

A primeira é quase constante. A segunda e a terceira **crescem com o uso**. A quarta não se paga com trabalho nenhum: uma nota impressa com o número antigo vai continuar existindo.

Isso separa duas escolhas que hoje têm o mesmo número. Uma troca de biblioteca de telas pode custar 12 dias agora e 12 no ano que vem. Um formato de dado gravado custa 4 agora, e cada mês de uso acrescenta mais. A primeira pode esperar. A segunda está encarecendo enquanto a equipe conversa.

::: exemplo Quando um detalhe vira decisão
Suponha que desfazer custe $a$ dias hoje e que cada mês de uso acrescente $b$. O custo no mês $u$ é $R(u) = a + bu$. A escolha cruza o limite $L^*$ em
$$ u^* = \frac{L^* - a}{b}. $$
Com $a = 4$, $b = 3$ e $L^* = 10$, dá 2 meses. Hoje é um detalhe. Quem for perguntar no terceiro mês já encontra uma decisão.
:::

```svg alt="Duas linhas de custo de voltar em dias: o formato gravado começa em 4 e sobe até 22 em seis meses, cruzando o limite de 10 no mês 2; a biblioteca de telas fica em 12 o tempo todo" legenda="Suba a partir de um mês e leia os dois custos. O ponto amarelo é quando o formato deixa de ser detalhe sem que ninguém tenha decidido nada."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M56 34V200H384" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M56 134H380" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M56 174L368 55" stroke="#fb8b8b" stroke-width="4"/><path d="M56 121H368" stroke="#34d399" stroke-width="4"/><circle cx="160" cy="134" r="7" fill="#facc15"/><path d="M160 142V200" stroke="#facc15" stroke-width="1.5" stroke-dasharray="3 4"/><g font-size="15" fill="#e6edf3" text-anchor="end"><text x="48" y="179">4</text><text x="48" y="144">10</text><text x="48" y="120">12</text><text x="48" y="60">22</text></g><g font-size="15" text-anchor="middle" fill="#e6edf3"><text x="56" y="219">0</text><text x="160" y="219">2</text><text x="264" y="219">4</text><text x="368" y="219">6</text></g><text x="230" y="59" font-size="15" text-anchor="middle" fill="#fb8b8b">formato gravado</text><text x="62" y="112" font-size="15" fill="#34d399">biblioteca de telas</text><text x="372" y="153" font-size="15" text-anchor="end" fill="#facc15">limite: 10 dias</text><text x="216" y="245" font-size="15" text-anchor="middle" fill="#94a3b8">meses de uso</text></svg>
```

A consequência prática é escrever um terceiro valor ao lado dos dois: **o custo cresce com o uso, sim ou não?** Um "sim" em uma escolha de 4 dias merece mais atenção do que um "não" em uma de 12.

## O que a pesquisa diz, e não diz, sobre "mudar tarde é mais caro"
A ideia de que tudo encarece com o tempo é repetida como lei. Convém saber em que terreno se está pisando. Tim Menzies e colegas examinaram 171 projetos feitos entre 2006 e 2014 e procuraram o efeito: o mesmo tipo de problema custaria mais para resolver se ficasse mais tempo no sistema? Não encontraram evidência de que o esforço em fases posteriores fosse consistentemente ou substancialmente maior [@menzies2016, p. 1].

Isso derruba a primeira coluna da régua? Não, e entender por quê é um bom treino de leitura. Três diferenças separam o estudo do nosso caso.

**O objeto.** Eles mediram defeitos registrados e o tempo de consertá-los, em minutos. Em um exemplo do próprio artigo, um problema introduzido no código e achado no teste de sistema levava 13 minutos na mediana [@menzies2016, p. 20]. Trocar o identificador que quatro áreas usam não aparece nesses registros.

**O contexto.** Todos os projetos seguiam um mesmo processo de desenvolvimento, criado e divulgado pela instituição de dois dos autores, que declaram isso com clareza [@menzies2016, p. 3].

**O mecanismo.** O custo que cresce na nossa conta não vem do calendário. Vem de dados acumulados e de gente apoiada. Sem uso, um sistema de cinco anos pode ser tão barato de mudar quanto um de cinco dias.

O artigo ainda lembra resultados na direção contrária à lenda: em um sistema de defesa de um milhão de linhas, mudanças de projeto custaram cerca do dobro das de implementação, e o custo de consertar subiu devagar, o que se atribuiu a ter atacado cedo o risco de arquitetura [@menzies2016, p. 7]. A conclusão honesta fica assim: **não afirme que uma escolha vai encarecer porque o tempo passa; mostre o que se acumula.** Se nada se acumula, espere sem culpa.

## A segunda coluna mede quem fez suposições sobre você
"Quantos times mudam junto" parece uma pergunta sobre organograma. É uma pergunta sobre suposições. Um time precisa mudar quando o trabalho dele depende de algo que você tratou como interno.

David Parnas explicou em 1972 como impedir isso. Em vez de dividir o programa pelos passos do processamento, comece por uma lista das decisões difíceis ou com chance de mudar, e desenhe cada módulo para **esconder uma delas** dos outros [@parnas1972, p. 1058]. Lida ao lado da régua, a frase ganha uma segunda utilidade. Uma decisão bem escondida tem alcance 1: só um módulo sabe. A mesma decisão, exposta, tem o alcance de quem a leu.

O alcance, portanto, não é uma propriedade da escolha. É uma propriedade **de onde ela foi posta**. O formato da data tem alcance 3 porque viaja dentro da mensagem. Se cada time recebesse a data por uma função comum, o formato poderia mudar sem reunião. A decisão de arquitetura passaria a ser a função, e o formato voltaria a ser detalhe. É o que Fowler chama de remover arquitetura, com o mecanismo à vista. Como esconder bem é assunto de [aula:ocultar].

Por isso, diante de uma escolha com alcance alto, há sempre duas perguntas, nesta ordem: "dá para baixar o alcance?" e, só depois, "qual opção escolhemos?". A primeira costuma ser mais barata.

## Desfazer uma decisão é desfazer também as que se apoiam nela
Até aqui, cada escolha ficou sozinha na sua linha. Elas não vivem assim. Escolher o banco de dados abre algumas opções de relatório e fecha outras. Mudá-lo depois reabre todas. A crítica de Langley e colegas às decisões tratadas como peças isoladas vale aqui ao pé da letra [@langley1995], e quem estuda registro de decisões trata "depende de" como uma relação de primeira classe: se B depende de A, B não pode ser aprovada sem que A esteja [@heesch2012, p. 20].

Isso dá uma conta. Ligue cada decisão às que dependem dela. Se $c(v)$ é o custo de refazer a decisão $v$ sozinha, o custo de voltar atrás em $v$ é
$$ R(v) = c(v) + \sum_{w \in D(v)} c(w), $$
em que $D(v)$ reúne tudo o que depende de $v$, direta ou indiretamente. É um limite superior: supõe que tudo o que se apoia precisa ser refeito, e às vezes parte se aproveita.

| Decisão | Depende de | Custo sozinha | Custo de voltar |
|---|---|---|---|
| número do pedido | nenhuma | 10 | 10 + 25 + 6 + 8 = 49 |
| banco de dados | número do pedido | 25 | 25 + 6 + 8 = 39 |
| rotina de cópia | banco | 6 | 6 |
| relatório mensal | banco | 8 | 8 |

São outros números inventados, só para esta conta. Visto sozinho, o número do pedido custa menos da metade do banco. Visto com o que carrega, é o mais caro da tabela. **A ordem em que se decide importa por isso.** Quem estima cada linha isoladamente erra para menos, e erra mais justamente nas primeiras decisões, as que serão a base das outras.

Há duas consequências. A primeira é de pauta: comece pelo que tem mais coisa em cima, e não pelo que parece mais difícil. A segunda é de desenho: cortar uma seta da tabela vale tanto quanto escolher bem. Se o relatório passar a ler uma cópia com formato próprio, ele sai do conjunto do banco, e o custo de voltar no banco cai de 39 para 31 sem que ninguém tenha escolhido um banco melhor. Mohamed Soliman nota que a escolha de tecnologia está entre as mais importantes por realizar vários conceitos de uma vez, e que é difícil de mudar depois de implementada [@soliman2019, p. 146]. Na conta acima, é uma linha com muitas setas chegando.

## Quando todos esperam que o outro comece
A coluna dos times esconde ainda outro custo, que não é de trabalho. Suponha que todos concordem que o formato da data deveria mudar. Cada time tem um pequeno esforço a fazer, e o ganho só chega quando todos tiverem feito. O que acontece?

::: teorema Duas situações estáveis, e uma delas é não mudar
Considere $t \ge 2$ times. Cada um escolhe mudar, pagando $c > 0$, ou ficar como está. Se todos mudarem, cada um ganha $b > c$. Se faltar um, ninguém ganha nada. Então "todos mudam" e "ninguém muda" são equilíbrios: em nenhuma das duas situações um time melhora sozinho trocando de ideia.
:::

::: demonstracao
Se todos mudam, cada um tem $b - c > 0$. Quem desistir sozinho faz a mudança falhar e fica com 0, que é menor. Se ninguém muda, cada um tem 0. Quem mudar sozinho paga $c$ e não ganha nada, porque com $t \ge 2$ falta alguém: fica com $-c < 0$. Nos dois casos, desviar sozinho piora.
:::

Ninguém precisa ser preguiçoso ou contrário à mudança para ela não acontecer. Todos podem querê-la e esperar, com razão, que outro comece. Ole Hanseth, Eric Monteiro e Morten Hatling observaram isso nas redes de comunicação dos anos 1990. A dificuldade de mudar um padrão não vem só da técnica. Ela cresce com o número de pessoas, empresas e instituições envolvidas e com as relações entre elas, e existe o risco de todo mundo esperar pelos outros [@hanseth1996, p. 419].

O trabalho deles vem da sociologia da tecnologia e dá um nome útil ao que se acumula: **base instalada**. Para Michel Callon, em quem se apoiam, o grau de irreversibilidade depende de duas coisas: quão difícil ficou voltar ao ponto em que aquela era uma opção entre outras, e quanto ela passou a moldar as escolhas seguintes [@hanseth1996, p. 418]. São as nossas duas contas anteriores, a dos dias e a das decisões que se apoiam em outra, ditas por quem nunca pensou em uma régua.

O modelo também aponta a saída. É preciso algo que mude o jogo, e não mais argumentos a favor da mudança. Três coisas funcionam: uma **data** que alguém com autoridade garanta; um **período em que os dois formatos valem**, para que começar sozinho deixe de ser prejuízo; e **pagar parte do custo** de quem precisa mudar por causa de uma escolha sua. Por isso, ao registrar uma decisão de alcance alto, escreva quem tem poder para marcar a data de uma eventual volta. Se ninguém tem, trate-a como se não tivesse volta.

## Esperar tem valor só quando voltar é caro
Falta explicar por que o custo de voltar vem antes de tudo. A resposta mais limpa vem da economia ambiental. Se uma escolha não pode ser desfeita e o futuro é incerto, substituir o futuro pela sua média leva a decidir cedo demais. Kenneth Arrow e Anthony Fisher, e em paralelo Claude Henry, mostraram isso em 1974, pensando em áreas naturais que, depois de ocupadas, não voltam. O próprio Fisher reconta a derivação e mostra que ela equivale formalmente à teoria de investimento irreversível de Dixit e Pindyck [@fisher1997, p. 1-3].

O coração do argumento cabe em uma linha. Quem espera pode escolher *depois* de saber. Quem se compromete agora escolhe pela média. E o valor esperado do melhor caso nunca é menor que o melhor dos valores esperados:
$$ E\big[\max(X, Y)\big] \;\ge\; \max\big(E[X],\, E[Y]\big). $$

::: demonstracao
Em qualquer cenário, $\max(X,Y) \ge X$ e $\max(X,Y) \ge Y$. Tomando a esperança dos dois lados, que preserva desigualdades, $E[\max(X,Y)]$ é maior ou igual a $E[X]$ e a $E[Y]$; logo, é maior ou igual ao maior dos dois. A diferença entre os lados é o valor de poder esperar a informação.
:::

Agora ponha a volta na conta. A cooperativa pode adotar já um banco novo. Há 60% de chance de ele servir, com ganho de 100 dias de trabalho poupados, e 40% de não servir, com perda de 80 se ficar com ele. Um teste de duas semanas, que custa 10, revela a resposta. Os números são inventados. Se der errado depois de adotar, a equipe fica com a perda ou paga para voltar, o que for menor.

Faça a primeira linha à mão. Se voltar custa 5 dias, decidir já vale $0{,}6 \times 100 - 0{,}4 \times 5 = 58$. Esperar vale $0{,}6 \times 100 - 10 = 50$, seja qual for o custo de voltar. Se voltar custa 200, a equipe prefere ficar com a perda de 80, e decidir já vale $60 - 0{,}4 \times 80 = 28$.

| Custo de voltar | Decidir já | Esperar | Melhor |
|---|---|---|---|
| 5 dias | 58 | 50 | já |
| 15 dias | 54 | 50 | já |
| 25 dias | 50 | 50 | tanto faz |
| 40 dias | 44 | 50 | esperar |
| 80 dias | 28 | 50 | esperar |
| 200 dias | 28 | 50 | esperar |

Com volta barata, decidir já ganha: o próprio uso é o teste, e errar custa pouco. Em 25 dias, tanto faz. Acima disso, o teste se paga. A partir de 80 dias a volta deixa de ser usada, porque sai mais barato conviver com o erro, e o valor para de cair.

**O mesmo banco, com as mesmas chances de dar certo, pede duas condutas diferentes conforme o custo de voltar.** É isso que a primeira coluna decide: não se a escolha é boa, mas se vale a pena descobrir antes. O modelo supõe que o teste acerta sempre. Um teste que não reproduz a carga real vale menos do que custa. Como esticar o prazo ou baratear a volta está em [aula:reversivel].

## Quando a régua é uma norma
Em alguns lugares, separar decisão de detalhe não é escolha da equipe. Duas normas brasileiras mostram modos diferentes de escrever a mesma ideia.

**A régua por relevância.** A Resolução CMN 4.893, de 2021, trata de segurança cibernética e de contratação de nuvem por instituições financeiras. Ela não manda tratar todo serviço igual: pede práticas de governança **proporcionais à relevância** do serviço e aos riscos. E diz o que considerar ao avaliar a relevância: a criticidade do serviço e a sensibilidade dos dados que o contratado vai processar, armazenar ou gerenciar (art. 12, inciso I e § 1º). A avaliação tem de ser documentada (§ 2º). A contratação de serviço relevante é comunicada ao Banco Central em até dez dias depois de contratada (art. 15). Consultamos a redação em 26 de dezembro de 2026, já com as alterações da Resolução CMN 5.274, de 2025 [@cmn4893].

Compare com a régua da aula. As colunas são outras, porque a pergunta é outra: a norma quer saber quem se machuca, e não quanto custa voltar. Mas a norma também se preocupa com a volta. Para contratação no exterior, exige prever alternativas de continuidade caso o contrato acabe (art. 16, inciso IV), e os contratos relevantes devem obrigar o prestador a transferir os dados na saída (art. 17, inciso IV). Uma instituição que escolhe sua régua interna sem olhar para essa classifica errado por definição.

**A régua por efeito.** A Lei 9.784, de 1999, que regula o processo administrativo federal, diz quando um ato precisa de motivação explícita, com fatos e fundamentos. Entre os casos estão os que negam, limitam ou afetam direitos, os que discordam de pareceres e laudos oficiais, e os que **anulam, revogam ou suspendem** um ato anterior (art. 50, incisos I, VII e VIII) [@lei9784].

O último item é uma ideia que quase nenhuma equipe de software tem na régua. Desfazer uma decisão registrada também precisa de motivo registrado. Sem isso, a decisão original fica no arquivo, com seus argumentos intactos, e quem chega encontra um texto que diz uma coisa e um sistema que faz outra.

Isto é leitura de engenharia, para entender a forma da régua. Para saber o que se aplica a um contrato ou a um órgão, chame a pessoa habilitada do jurídico ou da conformidade.

# quebre
## Ariane 501: uma decisão tomada, combinada e invisível
Em 4 de junho de 1996, o primeiro voo do foguete Ariane 5 se perdeu cerca de quarenta segundos depois da partida. O relatório da comissão de inquérito é curto, público e uma das melhores leituras que existem sobre decisão de arquitetura, embora não use essa expressão.

O sistema que mede a posição do foguete vinha do Ariane 4. Durante aquele projeto, uma análise achou sete valores cuja conversão para número inteiro poderia estourar. Proteger todas gastaria tempo de processador, e havia uma meta de ocupação máxima de 80%. Quatro foram protegidas. Três ficaram sem proteção, porque o raciocínio da época indicou que eram fisicamente limitadas ou tinham grande margem [@ariane1996, seção 2.2].

Passe as três pela régua. Custo de desfazer: pequeno, algumas linhas. Alcance: alto, pois o relatório ressalta que a escolha foi tomada em conjunto por parceiros do projeto em vários níveis de contrato. Era uma decisão de arquitetura, e foi tratada com seriedade: houve análise e acordo. O que faltou veio depois.

**O motivo não estava onde alguém o procuraria.** Não havia, no código, referência à justificativa. A comissão observa que, com o volume de documentos de um programa daqueles, a suposição, embora combinada, ficou de fato escondida de qualquer revisão externa, ainda que sem intenção [@ariane1996, seção 2.2].

**A suposição tinha validade, e a validade não foi escrita.** O raciocínio valia para a trajetória do Ariane 4. A do Ariane 5 era outra, e o relatório diz que se combinou, em conjunto, não incluir os dados dessa trajetória nos requisitos do sistema [@ariane1996, seção 2.2].

**Uma segunda decisão, ao lado, tornou a primeira fatal.** A especificação mandava desligar o processador diante de qualquer exceção. Fazia sentido para defeito aleatório de equipamento, em que o reserva assume. O erro era de projeto, e o reserva tinha o mesmo programa.

**Uma terceira explica por que aquele trecho estava ativo.** A parte que falhou só era útil antes da partida, para um tipo de contagem regressiva que o Ariane 5 não usava. Foi mantido por razões de padronização, segundo a comissão, presumivelmente pela ideia de não mexer no que funcionou bem [@ariane1996, seção 2.2].

```svg alt="Quatro caixas em sequência: três valores sem proteção, reuso do equipamento no Ariane 5, regra de desligar em qualquer exceção, e parada do titular e do reserva, que leva à perda da referência" legenda="De cima para baixo, em cada caixa: a escolha ou o fato e, colorida, a suposição que o acompanhava. Cada uma era defensável sozinha."
<svg viewBox="0 0 400 334" font-family="system-ui"><rect width="400" height="334" fill="#0f1419"/><rect x="24" y="12" width="352" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="33" font-size="15" text-anchor="middle" fill="#e6edf3">três valores sem proteção</text><text x="200" y="53" font-size="15" text-anchor="middle" fill="#6aaeff">valia para o Ariane 4</text><rect x="24" y="84" width="352" height="50" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="105" font-size="15" text-anchor="middle" fill="#e6edf3">mesmo equipamento no Ariane 5</text><text x="200" y="125" font-size="15" text-anchor="middle" fill="#facc15">a suposição foi junto, sem aviso</text><rect x="24" y="156" width="352" height="50" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="200" y="177" font-size="15" text-anchor="middle" fill="#e6edf3">qualquer exceção desliga</text><text x="200" y="197" font-size="15" text-anchor="middle" fill="#c084fc">pensado para defeito aleatório</text><rect x="24" y="228" width="352" height="50" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="249" font-size="15" text-anchor="middle" fill="#e6edf3">titular e reserva param</text><text x="200" y="269" font-size="15" text-anchor="middle" fill="#fb8b8b">os dois têm o mesmo programa</text><path d="M200 63V76" stroke="#94a3b8" stroke-width="2.5"/><path d="M193 75L207 75L200 83z" fill="#94a3b8"/><path d="M200 135V148" stroke="#94a3b8" stroke-width="2.5"/><path d="M193 147L207 147L200 155z" fill="#94a3b8"/><path d="M200 207V220" stroke="#94a3b8" stroke-width="2.5"/><path d="M193 219L207 219L200 227z" fill="#94a3b8"/><path d="M200 279V292" stroke="#94a3b8" stroke-width="2.5"/><path d="M193 291L207 291L200 299z" fill="#94a3b8"/><text x="200" y="320" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">o foguete perde a referência</text></svg>
```

É tentador concluir "deviam ter registrado melhor". O caso ensina algo mais exigente. **Reutilizar um componente é tomar de novo todas as decisões que estão dentro dele**, e ninguém marcou reunião para isso. A régua da aula, aplicada à escolha "usar o mesmo sistema no foguete novo", acharia um custo de volta alto e um alcance enorme. Aplicada à conversão daquele valor, anos antes, acharia um detalhe. As duas classificações estariam certas, e a segunda ficou velha no dia em que a primeira foi feita.

Há dois freios a pôr nessa leitura. A comissão atribui a falha também à ausência de um teste com a trajetória real e a limites das revisões; não há uma causa única. E nós lemos sabendo o final. Entre centenas de suposições combinadas naquele programa, a que falhou parece hoje gritar. Na época, era uma linha entre milhares.

::: exemplo A linha que teria mudado a leitura
"A conversão do valor de inclinação horizontal não tem proteção. **Vale enquanto** a trajetória for a do Ariane 4. **Rever se** o equipamento for usado em outro lançador." São três frases, a segunda com um prazo que não é uma data. O formato do gatilho de revisão está em [aula:adrvivo].
:::

## CNPJ: o identificador que virou parede de todo mundo
O número do pedido da cooperativa tem um primo famoso. O CNPJ identifica pessoas jurídicas no Brasil com 14 posições. Durante a vida toda do cadastro, elas foram números. Isso nunca foi anunciado aos programas do país como uma promessa eterna. Mesmo assim, uma quantidade desconhecida de sistemas se apoiou nela: coluna numérica, tela que só aceita algarismo, validação que recusa letra.

A numeração começou a apertar. A Receita Federal decidiu manter as 14 posições e permitir letras nas 12 primeiras, com os dois dígitos verificadores no fim. O motivo declarado é a demanda crescente por números e a necessidade de aumentar as combinações [@receita2026, perguntas 2 e 3]. O primeiro CNPJ com letras foi gerado em 31 de julho de 2026, para uma filial de banco: 00.000.000/E08G-12 [@fazenda2026].

O custo de mudar o cadastro ficou com a Receita. O de mudar o resto ficou com o país: a orientação diz que todos os sistemas públicos e privados precisam aceitar os dois formatos, e que as empresas arcam com a adaptação dos seus [@receita2026, perguntas 11 e 16]. Na régua da aula, é o caso extremo da segunda coluna. **O número de times que mudam junto é desconhecido por quem decide.**

O que torna o caso uma boa aula não é o tamanho, e sim o cuidado com o alcance. Repare em quatro escolhas.

1. **O tamanho não mudou.** Continuam 14 posições. Quem guarda texto de 14 caracteres não mexe na coluna.
2. **O que existe não muda.** Os números antigos continuam válidos, e os dois formatos convivem [@receita2026, perguntas 6, 7 e 20].
3. **O sentido foi retirado.** As letras são sorteadas, sem estado nem natureza jurídica embutidos, e o sufixo 0001 deixa de ser um sinal permanente de matriz [@receita2026, perguntas 18 e 25]. Menos significado dentro do identificador é menos coisa em que se apoiar.
4. **A conta do dígito é a mesma.** Cada caractere vale o seu código na tabela ASCII menos 48.

A quarta merece ser feita à mão. O algarismo zero tem código 48, o um tem 49. Subtraindo 48, os algarismos valem eles mesmos, e por isso a regra nova dá, para os números antigos, exatamente o dígito de sempre.

Tome o exemplo oficial, `12ABC34501DE`, ainda sem os dois dígitos do fim. Cada caractere vira um valor. Cada valor é multiplicado por um peso, que vai de 2 a 9 da direita para a esquerda e recomeça.

| Caractere | Valor | Peso | Produto |
|---|---|---|---|
| 1 | 1 | 5 | 5 |
| 2 | 2 | 4 | 8 |
| A | 17 | 3 | 51 |
| B | 18 | 2 | 36 |
| C | 19 | 9 | 171 |
| 3 | 3 | 8 | 24 |
| 4 | 4 | 7 | 28 |
| 5 | 5 | 6 | 30 |
| 0 | 0 | 5 | 0 |
| 1 | 1 | 4 | 4 |
| D | 20 | 3 | 60 |
| E | 21 | 2 | 42 |

A soma dos produtos é 459. Dividida por 11, deixa resto 8. O primeiro dígito é $11 - 8 = 3$. (Se o resto fosse 0 ou 1, o dígito seria 0.) Para o segundo, ponha o 3 no fim e repita: os pesos andam uma casa, a soma dá 424, o resto é 6, e o dígito é $11 - 6 = 5$. Refaça em uma planilha, se quiser. Feita com três números, a conta dá:

| Caso | Número completo | Só dígitos? |
|---|---|---|
| número antigo | 00000000000191 | sim |
| exemplo oficial | 12ABC34501DE35 | não |
| primeiro emitido | 00000000E08G12 | não |

A primeira linha é um número no formato antigo. A segunda é o exemplo do documento da Receita, que termina em 35. A terceira é o primeiro emitido, que termina em 12. A mesma conta acerta os três. A última coluna mostra onde a parede cai: uma validação que pergunta "são só dígitos?", comum em cadastros, recusa os dois últimos.

A lição volta para a cooperativa. Quando se escolhe um identificador, a escolha importante não é "número ou letra". É **o que os outros vão poder supor sobre ele**. A forma barata de tirar a parede dali é dizer desde o primeiro dia, e testar: "é um texto de até 20 caracteres, sem significado, e não faça conta com ele".

## O endereço da internet: quando diminuir o alcance adia a volta
O CNPJ cresceu sem mudar de tamanho. Há um caso vizinho em que isso não foi possível, e ele mostra o outro lado da recomendação "diminua o alcance".

Em 1981, a especificação do protocolo da internet fixou o endereço de cada máquina em 32 bits [@rfc791, seção 2.3]. São pouco mais de 4 bilhões de combinações. A escolha cabia em uma linha. Naquele ano, pouca coisa se apoiava nela.

Em meados dos anos 1990, com a rede crescendo depressa, veio a conta. Um levantamento interno citado por Hanseth e colegas contou o que precisaria ser revisto para trocar a versão do protocolo: pelo menos 27 dos 51 padrões completos da internet, além de dezenas de outros em preparação [@hanseth1996, p. 419]. É a segunda coluna da régua medida em documentos, e não em times. **O alcance de uma linha de 1981 era metade do edifício.**

Duas respostas apareceram. A de fundo é uma versão nova do protocolo, com endereços de 128 bits [@rfc8200, seção 1]. Ela não conversa diretamente com a antiga, e a transição foi desenhada para que as máquinas falem as duas línguas durante o caminho; o documento diz que a chave do sucesso é a compatibilidade com a base instalada [@rfc4213, seção 1]. A outra resposta foi um atalho. Uma caixa na borda da rede traduz endereços, e muitas máquinas dividem um só. O texto que a propôs, em 1994, destaca a vantagem: instala-se sem mudar máquinas nem roteadores. E avisa que pode ser boa no curto prazo, que tem características que a tornam inadequada como solução de longo prazo, e que quebra algumas aplicações [@rfc1631, p. 1, 9].

O estoque central de endereços antigos acabou em 3 de fevereiro de 2011 [@nro2011]. Os dois formatos ainda convivem, e o atalho de 1994, pensado para o curto prazo, continua em uso.

Compare com o CNPJ.

| | CNPJ com letras | Endereço da internet |
|---|---|---|
| o que apertou | combinações | combinações |
| o tamanho mudou? | não | sim, de 32 para 128 bits |
| o antigo continua valendo? | sim | sim, em paralelo |
| um lado novo entende o antigo? | sim, com a mesma conta | só se falar as duas línguas |
| alguém podia marcar a data? | sim, um órgão | ninguém |

A última linha pesa tanto quanto as técnicas. Uma autoridade única pôde anunciar julho de 2026. A internet não tem quem o faça, e o teorema da parte "Linha a linha" descreve o resultado.

O atalho deixa uma lição incômoda. Diminuir o alcance é quase sempre bom conselho, e foi o que a caixa de tradução fez: tirou de cada rede a necessidade de mudar agora. **Ao baratear o presente, ela também tirou a pressa de resolver.** Isso não a torna um erro, pois permitiu décadas de crescimento. Torna-a uma decisão de arquitetura, tomada por um grande número de instalações pequenas, cada uma abaixo de qualquer régua. Quando um atalho seu der certo, registre-o como tal, com a pergunta: "o que teria de acontecer para a gente tirar isto daqui?".

A leitura tem um limite. A troca dos endereços envolve economia, segurança e interesses que estes documentos não contam, e atribuir a demora a uma única causa seria repetir o erro que apontamos no Ariane.

## O que não sabemos sobre a própria régua
Uma aula que defende uma régua deve dizer qual é a prova de que ela funciona. A resposta é: pouca, e indireta.

A evidência mais próxima vem de quem propôs a régua do dinheiro. Poort e van Vliet treinaram mais de 150 pessoas e perguntaram depois se o trabalho melhorou. De 159 convidadas, 32 responderam, 20% [@poort2012, p. 23]. A maioria concordou que ficou mais eficaz, e 40% ficaram neutras ou discordaram [@poort2012, p. 25]. O estudo mede opinião, foi feito por quem criou o método, e quem não gostou tem menos motivo para responder. É um começo honesto, e não uma demonstração.

A revisão de Maryam Razavian, Barbara Paech e Antony Tang explica por que falta algo melhor. Ela analisou estudos empíricos sobre decisão em arquitetura e achou que a maioria olha para o processo, e poucos olham para o **resultado** das decisões ou para o comportamento de quem decide. Os achados sobre comportamento ainda não tinham gerado práticas novas testadas [@razavian2019, p. 4 do manuscrito].

Nesta busca, não encontramos um estudo que comparasse equipes com e sem um critério de significância e medisse retrabalho. Portanto, estas afirmações da aula são **argumento**, e não resultado: que classificar antes melhora a pauta, que duas colunas bastam para começar, que um limite combinado é melhor que nenhum. São argumentos que consideramos bons. Se um estudo mostrar o contrário, troque a aula.

## Quando a régua vira arma
Toda régua distribui poder, e convém olhar para quem ela favorece.

**Quem define "significativo" define quem entra na sala.** Se a definição é "o que as pessoas experientes dizem que importa", quem não é considerado experiente não tem como apontar um erro na lista. Lembre os 26% de pessoas em início de carreira que nunca participam [@borowa2026, p. 7]. Muitas delas são quem mais lê o que os outros escreveram e quem primeiro tropeça no que está errado.

**Quem paga pelo erro pode não estar entre quem o classifica.** Poort e van Vliet fazem uma distinção que vale copiar: a pessoa de quem vem a preocupação, a que paga pela solução e a que sofre se der errado são papéis separados, e podem ser três pessoas diferentes [@poort2012, p. 5]. Escolher um cadastro que exige telefone celular pode custar um dia para desfazer, e alcançar um só time. Quem não tem celular nem aparece na régua. A pergunta "quem se machuca?" precisa ser feita com o nome de gente de fora.

**"Isso é detalhe" encerra conversas.** Jenny Liang e colegas estudaram com questionário e entrevistas as escolhas que se fazem ao escrever código, aquelas que a régua chama de detalhe. Acharam que elas exigem acompanhar o tempo todo as escolhas de nível mais alto e, às vezes, as influenciam de volta [@liang2023, p. 1-2]. O detalhe é também o lugar onde uma decisão ruim aparece primeiro. Uma equipe saudável trata "isso é detalhe" como "resolva você, e me avise se doer".

**Quase tudo pode virar decisão.** O erro contrário tem custo igual. Cada registro que ninguém lê ensina as pessoas a não ler o próximo, e um processo pesado empurra as escolhas para a conversa informal, onde nenhuma régua chega. Klara Borowa, Rodrigo Rebouças de Almeida e Marion Wiese, em um experimento com 16 estudantes e 20 profissionais, sugerem ainda um custo mental: na única dupla de profissionais em que o treino contra vieses não ajudou, a pessoa treinada havia discutido 19 decisões, contra 9 da outra. É um caso só, e os autores o apresentam como suspeita: discutir muitas decisões depressa pode piorar o raciocínio [@borowa2025, p. 8-9].

## "Então não é mais minha"
Há uma linha da régua que ninguém lê em voz alta. Quando uma escolha sobe para "decisão de arquitetura", ela **sai da mão de alguém**.

Há quatro anos, Valdir decide, toda manhã, em que ordem os pedidos saem do depósito da cooperativa. O aplicativo novo vai mostrar às pessoas quando a cesta chega, e para isso precisa conhecer a ordem. Bento passa a régua: voltar atrás custa 3 dias, e três times leem a ordem, o depósito, a tela e o pagamento na entrega. É decisão. Ele escreve no quadro: "ordem de saída: resolver na quinta, com todos".

Valdir lê o quadro na quarta. "Resolver o quê? Isso está resolvido desde que eu entrei."

"Ninguém está dizendo que você errou", responde Bento. "É que agora afeta mais gente."

"Entendi. Então não é mais minha."

### O que cada um tem a perder
Bento tem a régua a seu favor. Se a ordem mudar sem aviso, a tela promete uma hora errada a centenas de pessoas, e quem ouve é ele. Lúcia, do pagamento, precisa saber que entrega vem antes, porque há clientes que só recebem depois das 17h.

Valdir ouviu outra coisa: que o trabalho dele era importante demais para ficar com ele. Ele sabe que a rua da feira fecha às terças e que a caixa de ovos não vai embaixo. Nada disso está escrito, e por isso a reunião de quinta teria tudo para decidir sem saber.

A leitura apressada é "ele resiste à mudança". Um experimento aponta uma explicação mais comum. Björn Bartling, Ernst Fehr e Holger Herz criaram um modo de medir quanto vale **poder decidir**, separado do que a decisão rende. A grande maioria das pessoas dava valor a isso além do ganho [@bartling2014]. Quase dez anos depois, outra equipe repetiu o teste com indivíduos e confirmou o resultado. Em times o valor médio foi igual, e uma análise exploratória sugeriu que ele é maior nos times com conflito interno [@buffat2023]. Lemos os resumos. São pessoas em laboratório, com dinheiro pequeno, e nenhuma cuidava de um depósito havia quatro anos. A medida diz que a perda de Valdir é real. Não diz que a ordem deva continuar com ele.

### Três jeitos de passar a quinta-feira
O primeiro é aplicar a régua como está: todos decidem a ordem, e Valdir tem um voto em quatro. O segundo é rebaixar a escolha a detalhe, para não o ferir. A paz dura até a primeira tela errada.

Lúcia propõe o terceiro. "O que eu preciso saber não é a ordem. É até que hora ela pode mudar." A frase divide a escolha em duas:

| parte | quem lê | quem decide |
|---|---|---|
| o que os outros podem supor: a ordem fecha às 8h, e entrega depois das 17h é respeitada | tela e pagamento | os três times, na quinta |
| a ordem, dentro desses limites | só o depósito | Valdir, toda manhã |

É a recomendação desta aula, baixar o alcance antes de escolher, com um efeito que a conta não mostrava: **o que ficou escondido dos outros também ficou com quem sabe**.

**O que custou.** Quem encomenda depois das 8h não entra mais no caminhão do dia. Antes, Valdir dava um jeito. Bento desistiu do programa que calcularia a rota sozinho, e que talvez poupasse combustível. E Valdir passou a ter hora para fechar a lista, o que ele não tinha. Ele aceitou, e não gostou.

::: exercicio A escolha que muda de mão
Rosângela escolhe há dois anos o nome das categorias de um catálogo. Pela régua, isso virou decisão: quatro times usam os nomes. Escreva a mensagem que ela recebe **antes** da reunião, em até cinco frases, e diga que parte da escolha pode continuar com ela.
:::
::: solucao
Uma versão: "Rosângela, os nomes das categorias agora aparecem em quatro sistemas, e uma troca sem aviso quebra dois deles. Por isso quero combinar com você, antes de levar aos outros, o que precisa ficar fixo. Penso que é o código da categoria e o prazo de aviso. O nome que a pessoa lê continuaria com você. O que eu não estou vendo?"

**Correção, de 0 a 5.** Diz o fato que mudou, sem julgar o trabalho anterior (1). Chega antes da reunião, e não por um quadro na parede (1). Separa o que os outros supõem do que só ela precisa decidir (2). Pede o que só ela sabe, de um jeito que possa mudar a proposta (1). Se nada puder ficar com ela, a mensagem deve dizer isso. Prometer uma parte que não existe custa mais do que a má notícia.
:::

**Um degrau acima.** Quem é principal olha as escolhas que a régua subiu no trimestre e pergunta quantas **desceram**. Se nenhuma desceu, a régua só tira. Uma diretora repara no que elogiou. Na cooperativa, a gerência comemorou em público "31 decisões de arquitetura registradas". Ninguém quis perguntar de quem eram antes.

## Quando não usar
- **Na emergência.** Com o serviço fora do ar, o critério é parar o dano. Anote as escolhas e classifique depois.
- **No protótipo que será jogado fora de verdade.** Tudo é barato de desfazer. O risco é ele não ser jogado fora; escreva a data em que será.
- **Quando a lei já classificou.** A sua régua não rebaixa o que a norma chama de relevante.
- **Para avaliar pessoas.** "Quantas decisões você registrou?" produz registros, e não decisões melhores.

# agora
## Uma folha para a próxima reunião
Esta é a régua completa, com as perguntas que as partes anteriores acrescentaram. Ela cabe em uma folha e está preenchida com o caso da cooperativa.

| Pergunta | Por que está aqui | Data nas mensagens |
|---|---|---|
| O que custa desfazer hoje, em dias? | compromisso | 2 |
| Quais times mudam junto? Com que custo por time? | alcance | estoque e pagamento; 4 dias cada |
| O custo cresce com o uso? | quando decidir | sim: há mensagens guardadas |
| Enquanto estiver errado, quem se machuca? | dano que não volta | entrega no dia errado |
| É a terceira vez que fazemos isto? | decisões por acúmulo | não |
| Dá para diminuir o alcance antes de escolher? | tirar a parede | sim: função comum de data |
| Vale enquanto o quê for verdade? | suposição | todos os depósitos no mesmo fuso |

Use as duas primeiras em toda escolha que alguém trouxer. As outras cinco, só nas que ficarem perto do limite ou tocarem em dados, dinheiro, acesso ou identificadores. A folha inteira para tudo é o processo pesado que a parte anterior criticou.

### Da régua ao nível: quem decide cada uma
A régua diz o que registrar. Falta dizer **quem decide**. O curso usa para isso o modelo em cinco níveis da autora, que [aula:adr] apresenta inteiro: 1 operacional, 2 componente, 3 plataforma, 4 estratégico, 5 princípio. Os dois números que a equipe já tem bastam para um primeiro palpite. Os times que mudam junto dão o degrau. Os dias para voltar atrás, quando passam do limite combinado, sobem um.

| escolha | pelo alcance | pela volta | nível | quem decide |
|---|---|---|---|---|
| cor do botão | um time: 1 | 1 dia: fica | 1 | Tainá, hoje |
| banco de dados | um time: 1 | 60 dias: sobe | 2 | a liderança técnica do sistema de pedidos, com Bento |
| formato da data | três times: 3 | 2 dias: fica | 3 | quem cuida da arquitetura, depois de ouvir estoque e pagamento |
| número do pedido | quatro times: 3 | 40 dias: sobe | 4 | arquitetura e a gerência da cooperativa |

Na reunião, Bento estranhou a última linha. "Gerência, para escolher um número?" Lúcia, do pagamento, respondeu: "ele sai na nota. Se mudar em dezembro, quem explica aos clientes não é você". A gerência não escolhe o formato. Ela aceita o custo de conviver com ele.

A data mostra outra coisa. A folha pergunta se dá para diminuir o alcance antes de escolher. Com uma função comum que esconde o formato, só uma equipe muda quando ele mudar. A decisão desce do nível 3 para o 1 ou o 2, e a próxima troca não precisa de reunião. **Desenhar melhor também é um jeito de precisar de menos assinaturas.**

Isso acontece na prática? Em uma empresa estudada por Sandun Dasanayake e colegas, com quinze entrevistas, os times decidiam sobre os próprios componentes, e o que tinha efeito fora do time subia para grupos de arquitetura ou para um comitê técnico [@dasanayake2017, p. 5]. É a mesma ideia com dois degraus, em um caso só.

Três cuidados. O nível não mede importância nem o cargo de ninguém: Tainá decide a cor porque ela para na tela de Tainá. Em equipe pequena, uma pessoa pode ter dois papéis, e mesmo assim quem propõe pede a outra que aprove. E os dois números não veem quem se machuca. Se a escolha expõe dados de alguém, suba, ainda que ela caiba em um time e em um dia.

## Exercícios
::: exercicio 1. Quatro réguas, uma escolha
A Biblioteca Girassol, fictícia, vai decidir se guarda o nome completo ou só as iniciais de quem pega livros. Mudar depois custa 3 dias e envolve um time. Classifique pela régua da aula, pela do assunto, pela da mudança e pela do dinheiro. Qual delas acerta, e por quê?
:::

::: solucao
Pela régua da aula, é detalhe: 3 dias, um time. Pela da mudança, também. Pela do assunto, depende de alguém considerar privacidade uma característica não funcional, o que é razoável. A do dinheiro acerta, se quem calcula incluir o risco: a probabilidade de vazamento vezes o dano às pessoas, que aprenderiam que outros sabem o que elas leem.

A régua da aula falha porque pergunta quanto custa desfazer **a escolha**, e aqui o que não se desfaz é **a consequência**. O histórico de leitura vazado não volta. É para casos assim que existe a pergunta "quem se machuca enquanto estiver errado?". Além disso, desfazer no sentido contrário é impossível: quem guardou só as iniciais não recupera os nomes, e quem guardou os nomes pode reduzi-los a iniciais em 3 dias. Quando a volta só existe em um sentido, comece pelo lado que pode voltar, a não ser que o dano esteja justamente nele, como aqui. Os dois critérios brigam, e o do dano ganha.
:::

::: exercicio 2. O preço de um time vizinho
Uma equipe usa limite de 8 dias e diz que combinar com cada time vizinho custa 3 dias. O menor custo de volta que ela enxerga é 1 dia. (a) A regra "8 dias ou mais, ou mais de um time" concorda com a conta $d + 3(t-1)$? (b) Se não, dê um caso em que discordam. (c) Que regra de bolso, com "ou", concordaria?
:::

::: solucao
(a) Pelo teorema da parte "Veja acontecer", concordam se, e somente se, $k \ge L^* - m$, ou seja, $3 \ge 8 - 1 = 7$. É falso, então discordam.

(b) $d = 1$ e $t = 2$. O "ou" registra. A conta dá $1 + 3 = 4 < 8$ e não registra.

(c) Procure o menor $t$ em que qualquer $d \ge 1$ passa: $1 + 3(t-1) \ge 8$ dá $t - 1 \ge 7/3$, logo $t \ge 4$. A regra "8 dias ou mais, ou quatro times ou mais" nunca registra algo que a conta recusa. Ela ainda erra para o outro lado: $d = 6$, $t = 2$ dá 9 na conta e não passa na regra. Nenhum "ou" de dois limites reproduz uma reta inclinada; o que se escolhe é qual dos erros fica.
:::

::: exercicio 3. A regra copiada
Em um sistema, cada tela nova copia a regra de desconto em vez de chamá-la. Desfazer uma cópia custa 2 dias. O limite é 10. Mostre em que cópia a decisão acumulada cruza o limite, escreva a decisão que ninguém tomou em uma frase, e diga em que momento você teria feito a pergunta.
:::

::: solucao
Com $n$ cópias, desfazer todas custa $2n$ dias. Chega a 10 na quinta. A decisão não tomada: "a regra de desconto não tem dono; cada tela decide a sua".

A pergunta caberia na terceira cópia, a 6 dias, antes do limite. Esperar a quinta seria usar a régua direito e tarde. Há um argumento melhor que o dos dias: na segunda cópia já existe o risco de duas telas mostrarem descontos diferentes para a mesma pessoa. O dano chega antes do custo.
:::

::: exercicio 4. Quem começa?
Seis times querem trocar um código interno. Mudar custa 5 dias a cada um; quando todos mudarem, cada um economiza 12 dias por ano. Há um ano, todos dizem que concordam, e nada aconteceu. (a) Explique por que isso não prova falta de vontade. (b) O time que cuida da plataforma pode aceitar os dois códigos ao mesmo tempo, por 8 dias de trabalho, e assim quem muda economiza logo 6 dias por ano, mesmo sozinho. O que muda no jogo? (c) Vale a pena para o conjunto?
:::

::: solucao
(a) Mudar sozinho custa 5 e não rende nada. Ficar parado é a melhor resposta de cada um enquanto os outros estão parados. É o segundo equilíbrio do teorema.

(b) Quem muda sozinho passa a ter $6 - 5 = 1$ dia de saldo no primeiro ano. Ficar parado deixa de ser a melhor resposta. "Ninguém muda" já não é estável, e a mudança de um só já puxa as outras.

(c) No primeiro ano, se todos mudarem, o ganho é $6 \times 12 = 72$ dias. O custo é $6 \times 5 + 8 = 38$. Sobram 34. Mas os 8 dias caem em um time só, que ganha $12 - 5 - 8 = -1$ no primeiro ano. Sem um acerto, ele tem motivo para não oferecer a saída. A parte difícil da decisão não é técnica: é combinar quem paga pela convivência dos dois códigos e em que data o antigo deixa de valer.
:::

::: exercicio 5. Qualificação: o cartão de cinco cidades
Cinco cidades, fictícias, formam um consórcio para um cartão único de ônibus. Você tem duas semanas para dizer ao conselho o que precisa ser decidido agora. Os dados que chegaram:

- **Identificador do cartão.** A empresa A estima 6 dias para trocá-lo depois. A empresa B, 90. As duas são competentes. A estimou a troca antes do lançamento; B, com 200 mil cartões na rua.
- **Horário das viagens.** Quatro cidades usam o horário de Brasília e uma usa uma hora a menos. O time dessa cidade não veio à reunião. A ata diz "horário: resolvido, todos concordaram".
- **Fila de mensagens.** Trocar o produto custa 25 dias, segundo três pessoas que fizeram juntas o mesmo projeto. Uma quarta pessoa, que veio de outra empresa, diz 8.
- **Cor do cartão.** Já ocupou metade da última reunião. Um prefeito quer a cor do partido.
- **Histórico de viagens.** Guardar por pessoa permite calcular integração e também mostra onde cada pessoa esteve. Mudar custa 4 dias e um time.

Classifique as cinco escolhas, diga o que ainda precisa ser descoberto e escreva a recomendação ao conselho em até 200 palavras. Há mais de uma resposta defensável.
:::

::: solucao
**Identificador.** As duas estimativas estão certas, em momentos diferentes. O dado que importa é a distância entre elas: o custo cresce com cartões emitidos. É decisão, e tem prazo: antes do primeiro cartão. O que vale discutir é o que os outros poderão supor sobre ele, e não a sua aparência.

**Horário.** Dias de volta desconhecidos, alcance cinco. O problema é a ata: "todos concordaram" foi escrito sem o único time que poderia discordar. É a informação que uma pessoa só tinha. Decisão, com uma pendência: ouvir a cidade ausente. Guardar horário com fuso é barato agora; duas respostas são defensáveis sobre como mostrá-lo.

**Fila.** Três estimativas iguais de quem aprendeu junto não são três estimativas. O intervalo real é de 8 a 25 dias, com o limite no meio ou perto. Uma resposta: tratar como decisão, porque a dúvida atravessa o limite. Outra, igualmente boa: baixar o alcance, com uma camada que esconda o produto, e deixar a escolha para quem constrói. Resposta fraca: fazer a média e seguir.

**Cor.** Detalhe de arquitetura e decisão política. As duas coisas são verdade. Recomendar que o conselho a trate em outra reunião, com outro público. Dizer que é bobagem perde a sala; discutir cor de partido em um bem público pode ter limite legal, e cabe perguntar ao jurídico.

**Histórico.** Pela régua, 4 dias e um time: detalhe. É a armadilha. O dano é grande e não volta. Decisão, com participação de quem responde por dados pessoais, e a pergunta de quanto tempo de histórico a integração exige de verdade. Horas podem ser suficientes.

**Exemplo de recomendação.** "Decidir antes do primeiro cartão: o identificador, porque trocá-lo depois passa de 6 para cerca de 90 dias; e o que guardamos do trajeto de cada pessoa, porque o que vazar não volta. Decidir em duas semanas, depois de ouvir a cidade de fuso diferente: como registramos horário. Delegar à equipe técnica, com a condição de que possa ser trocada sem afetar as cidades: a fila de mensagens. Tratar em separado, com a comunicação: a cor. Rever esta lista quando a sexta cidade entrar."

**Critérios de correção (10 pontos).** Explica por que A e B divergem sem escolher um lado (2). Percebe a ausência na ata (2). Trata as três estimativas como dependentes (1). Tira o histórico da categoria "detalhe" com argumento de dano, e não de custo (2). Separa decisão política de arquitetura sem desprezo (1). A recomendação tem ordem, prazo e condição de revisão (2). Quem classifica tudo certo e não diz o que falta descobrir passa raspando.
:::

## Um projeto de pesquisa que cabe em seis meses
**Pergunta.** Uma régua de duas colunas, preenchida antes, prevê quais escolhas darão trabalho depois?

**Método.** Em três a cinco equipes, durante um mês, cada escolha trazida à reunião semanal recebe os dois números de duas pessoas, separadamente, e uma classe. A classificação fica guardada e não é mostrada a quem trabalha nas tarefas. Seis meses depois, outra pessoa, sem conhecer as classes, procura no histórico cada escolha que foi revertida ou alterada e soma o esforço registrado.

**Medidas.** Concordância entre as duas pessoas em cada coluna. Proporção de decisões e de detalhes que foram mexidos. Esforço de cada grupo. E, o mais interessante, quantos problemas vieram de escolhas que **ninguém trouxe** à reunião.

**Ameaças.** Escolhas marcadas como decisão recebem mais cuidado e, por isso, dão menos trabalho: a régua pareceria errada por ter funcionado. Esconder a classe diminui isso e não elimina. Seis meses são curtos para custos que crescem com o uso. Cinco equipes não representam ninguém além delas. Escreva as hipóteses antes de olhar os dados e publique também se der em nada.

**O que mudaria a prática.** Se a concordância na coluna "times" for alta e na coluna "dias" for baixa, a régua deveria começar pelos times.

# lembrar
## Decisões ou entendimento: o debate que continua
Há duas respostas em disputa para "o que é a arquitetura de um sistema", e a aula andou pelas duas.

Para a linha de Jansen e Bosch, são as **decisões**. Se é assim, registre-as, ligue uma à outra, e o conhecimento para de evaporar [@jansen2005]. Para a linha de Johnson e Fowler, é o **entendimento compartilhado** de quem trabalha no sistema [@fowler2003]. Se é assim, um arquivo perfeito que ninguém leu não é arquitetura nenhuma, e uma equipe que conversa bem pode ter uma arquitetura sólida com três folhas de papel.

O desacordo tem consequência. A primeira posição investe em ferramenta e modelo de registro. A segunda, em pessoas trabalhando juntas e ficando no projeto. Cada uma tem razão em uma condição. Onde a equipe é estável, pequena e próxima, o entendimento faz quase todo o trabalho. Onde há rotatividade, terceirização, auditoria ou reuso em outro produto, ele não chega a quem precisa. O Ariane 501 tinha entendimento, no Ariane 4. Faltou o registro no momento em que o equipamento mudou de casa.

A definição de Waterman, com a parte social e a parte do custo, é a tentativa mais equilibrada que encontramos de ficar com as duas [@waterman2014, p. 32]. O preço é uma régua que ninguém consegue aplicar sozinho.

## O que está em aberto
::: aberto Dá para achar as decisões que ninguém percebeu?
Arman Shahbazian e colegas inverteram o problema: em vez de pedir registros, reconstruíram decisões a partir do histórico de código e de tarefas de dois sistemas abertos. Em média, 76% das decisões recuperadas em um e 78% no outro foram consideradas aceitáveis por dois avaliadores [@shahbazian2017, p. 8]. O método parte das mudanças que ocorreram. Uma decisão por acúmulo, ou a de não fazer algo, continua escapando. **Como investigar:** aplicar o método e, em paralelo, entrevistar quem estava lá; medir o que só um dos lados encontrou. **Ameaça:** a memória de quem é entrevistado se ajusta ao que foi achado.
:::

::: aberto O que faz alguém considerar uma escolha importante?
Borowa e colegas perguntaram a 63 profissionais por que escolheram o que escolheram, e o motivo mais citado foi a facilidade de desenvolver; a familiaridade com a solução também pesou [@borowa2023, p. 1, 8]. Se a facilidade guia a escolha, é provável que guie também a classificação: o que é familiar parece barato de desfazer. Ninguém mostrou isso ainda, até onde achamos. **Como investigar:** pedir a grupos com e sem experiência em uma tecnologia que estimem o custo de abandoná-la, e comparar com casos reais de abandono. **Ameaça:** quem tem experiência pode estar certo.
:::

::: aberto Classificar melhora algum resultado?
A revisão de Razavian e colegas aponta a falta de estudos sobre o resultado das decisões [@razavian2019, p. 4 do manuscrito]. O projeto da parte "Agora você" é um passo pequeno nessa direção. **O que mudaria a conclusão desta aula:** um estudo em que equipes com régua e sem régua tivessem o mesmo retrabalho. Nesse caso, a conversa em torno da régua poderia ainda valer, e a régua não.
:::

Um último cuidado, com outra tecnologia. Programas que escrevem código fazem muitas escolhas por minuto, e cada uma chega pronta, com aparência de detalhe. A régua não muda por causa disso. Muda a frequência com que é preciso perguntar "é a terceira vez que fazemos isto?". Essa frase é inferência da aula, e não resultado de estudo.

## O que levar desta aula
**Compromisso é o que dá peso a uma escolha**, e ele pode nascer sem que ninguém decida.

**A régua mede dias e gente. Pergunte também quem se machuca e o que se acumula.** São os pontos cegos dela.

**O limite não é arbitrário.** Ele é o custo de registrar dividido pela chance de o registro ser útil. Barateie o registro e o limite desce.

**Não gaste reunião com a segunda casa da estimativa.** Longe do limite, a classe não muda. Perto dele, errar custa pouco.

**Antes de escolher a opção, tente diminuir o alcance.** Uma decisão bem escondida volta a ser detalhe.

**Escreva "vale enquanto".** Toda decisão carrega uma suposição, e a suposição vence antes da decisão.
