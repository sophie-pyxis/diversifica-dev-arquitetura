# ideia
## Um evento se resolve, uma explicação se sustenta
Na primeira passada, incidente e problema apareceram como dois trabalhos. Vale descer um degrau: eles são dois tipos de coisa. O incidente é um **acontecimento**. Tem hora de começo e de fim, e termina quando o serviço volta. O problema é uma **suposição sobre o que liga acontecimentos**. Não tem hora marcada, e só termina quando alguém mostra que a ligação foi desfeita.

A diferença explica por que tanta equipe se confunde. "Resolvido" quer dizer uma coisa para o acontecimento e outra para a suposição. Quando Ivo escreveu "resolvido", ele falava do primeiro. Keila leu o segundo.

::: definicao Quatro registros, nesta aula
**Incidente:** uma interrupção ou piora do serviço, com começo, fim e alguém prejudicado.

**Problema:** a causa, ainda desconhecida ou só suspeita, de um ou mais incidentes, com dono e com uma pergunta aberta.

**Contorno:** um jeito conhecido de devolver o serviço sem remover a causa.

**Erro conhecido:** um problema cuja causa já se sabe e que ainda não foi removido. Ele tem contorno, dono e uma decisão escrita sobre consertar ou conviver.
:::

A definição de problema vem da tradição da ITIL. Fabiano de Carvalho, em dissertação na Universidade Federal de Pernambuco, cita o livro de operação de serviços de 2007, para o qual problema é a causa desconhecida de um ou mais incidentes. Ele acrescenta a regra prática que decorre disso: o registro continua aberto mesmo depois do contorno, até que a causa seja determinada [@carvalho2011, p. 2]. As páginas públicas atuais da PeopleCert, citadas na aula, não trazem a definição por extenso. O texto completo das práticas é pago, e não o lemos.

O quarto registro é o que mais falta nas equipes. Sem ele, um defeito compreendido e não consertado fica sem casa. Não é mais mistério, então sai da lista de problemas. Não está acontecendo agora, então não é incidente. Some, e volta em uma sexta-feira à noite. A parte sobre o que dá errado conta o caso de uma lista de erros conhecidos que existia, era boa e foi tratada como irrelevante diante de um tribunal.

```svg alt="Três caixas de incidentes ligadas por linhas a uma faixa única de problema, que leva à causa sabida e daí a dois ciclos calmos ou a um erro conhecido" legenda="Em cima, três acontecimentos curtos. Embaixo, uma pergunta só, que dura mais. Com a causa sabida, há duas saídas honestas: conferir o conserto ou assumir que se convive com ela."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><text x="16" y="28" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">incidentes: terminam quando volta</text><rect x="20" y="42" width="72" height="36" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="56" y="65" font-size="15" fill="#e6edf3" text-anchor="middle">50 min</text><path d="M56 78V122" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 4"/><rect x="110" y="42" width="72" height="36" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="146" y="65" font-size="15" fill="#e6edf3" text-anchor="middle">45 min</text><path d="M146 78V122" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 4"/><rect x="200" y="42" width="72" height="36" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="236" y="65" font-size="15" fill="#e6edf3" text-anchor="middle">40 min</text><path d="M236 78V122" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 4"/><rect x="20" y="124" width="364" height="44" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="120" y="151" font-size="15" fill="#e6edf3" text-anchor="middle">mesma causa?</text><text x="300" y="151" font-size="15" fill="#e6edf3" text-anchor="middle">causa sabida</text><path d="M190 146H232" stroke="#facc15" stroke-width="3"/><path d="M244 146l-12 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M194 146H236"/></circle><path d="M300 168V194" stroke="#34d399" stroke-width="3"/><path d="M300 206l-6 -12h12z" fill="#34d399"/><rect x="206" y="208" width="178" height="38" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="295" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">dois ciclos calmos</text><path d="M250 168V188H110V194" fill="none" stroke="#c084fc" stroke-width="3"/><path d="M110 206l-6 -12h12z" fill="#c084fc"/><rect x="20" y="208" width="170" height="38" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 4"/><text x="105" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">erro conhecido</text><text x="16" y="274" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">problema: termina quando se confere</text></svg>
```

## A medicina chama de problema outra coisa, e a diferença ensina
Anita Tucker e Amy Edmondson observaram 26 enfermeiras em nove hospitais, durante 239 horas. Elas separam **erro** de **problema** por um critério que não aparece na ITIL: a consciência de quem trabalha. O erro acontece sem que a pessoa perceba na hora. O problema é a falta que ela percebe, porque interrompe a tarefa: o lençol que não veio, o equipamento quebrado, a informação que falta. Das falhas observadas, 86% eram problemas, e não erros [@tucker2003, p. 57].

Nessa língua, "problema" é o que Ivo vive na estação, e a ITIL chamaria aquilo de incidente. O que importa vem depois. As autoras dividem a resposta em duas ordens. A **primeira ordem** devolve a tarefa. A **segunda ordem** também faz alguma coisa sobre a causa, mesmo pequena, como avisar quem pode mudar o que falhou. Elas comparam o par a uma ideia mais antiga de Chris Argyris e Donald Schön, o aprendizado de circuito simples e de circuito duplo [@tucker2003, nota 15].

| Pergunta | ITIL | Tucker e Edmondson |
|---|---|---|
| O que é "problema"? | Uma causa por trás de incidentes | Uma falta que interrompe o trabalho |
| Quem o vê? | Quem junta os registros | Quem está fazendo a tarefa |
| O que separa os dois trabalhos? | O objeto: serviço ou causa | A resposta: devolver ou também mudar |
| Onde costuma travar? | Na investigação que ninguém começa | No aviso que ninguém dá |

As duas visões se completam. A ITIL supõe que os registros existem e pergunta o que fazer com eles. As pesquisadoras mostram que a maior parte do que se repete nunca vira registro. Uma equipe que só lê a primeira monta um processo elegante sobre dados que não chegaram.

## Reiniciar funciona por um motivo, e ele foi medido
O gesto de Ivo tem uma teoria. Em 1985, Jim Gray, da Tandem, analisou as falhas comunicadas por clientes de mais de 2 mil sistemas em sete meses e se perguntou por que tantas sumiam ao tentar de novo. A resposta dele separou dois bichos. O defeito **sólido** falha sempre que as mesmas condições se repetem. O defeito **esquivo** depende de uma combinação rara de momento, carga e estado, e some quando se recomeça do zero. Gray chamou os primeiros de Bohrbugs e os segundos de Heisenbugs, com humor de físico [@gray1985, p. 11-12].

Em um teste pequeno, ele examinou o registro de erros de um programa de impressão em algumas dezenas de sistemas. De 132 falhas, uma só se repetiu na segunda tentativa [@gray1985, p. 12]. O número é de um programa, em uma empresa, e o próprio autor diz que gostaria de medir melhor. A ideia sobreviveu ao número.

A família cresceu. Michael Grottke, Allen Nikora e Kishor Trivedi classificaram as falhas dos programas de bordo de 18 missões espaciais da Nasa em três tipos. Os sólidos se isolam em teste. Os esquivos podem pedir só uma nova tentativa. E há um subgrupo que **envelhece**: a chance de falhar cresce com o tempo ligado, e nesse caso vale agir antes [@grottke2010]. Lemos o resumo desse estudo, e não as proporções.

Isso muda a leitura da primeira passada. Reiniciar resolve o incidente **porque** apaga o estado que provocava a falha. O mesmo gesto apaga a prova. O contorno que melhor funciona é o que mais esconde a causa.

## Saber as palavras não separa os trabalhos
Marko Jäntti e Aileen Cater-Steel acompanharam três prestadoras de serviços de tecnologia em uma pesquisa-ação publicada pela revista de sistemas de informação da Universidade de São Paulo. Separar incidente, pedido e problema estava entre as maiores dificuldades das três [@jantti2017, p. 212]. O estudo não mede efeito, e a autoria avisa que três casos não falam por todas as empresas [@jantti2017, p. 214].

A recomendação mais útil trata de gente, e não de vocabulário. Se a mesma pessoa atende o telefone e cuida dos problemas, é bem provável que apagar incêndio ganhe sempre [@jantti2017, p. 213]. Há uma razão de fila por trás disso. O telefone tem alguém esperando na linha, e a investigação não tem. Todo trabalho sem alguém do outro lado perde para o que tem.

Daí uma consequência para a sua equipe: a fronteira entre os dois trabalhos precisa aparecer na **agenda**, antes de aparecer no sistema. Duas horas por semana em que Ivo não atende valem mais que um campo novo chamado "problema". Como proteger essas horas é assunto de [aula:tempofoco].

## Seis vizinhos, seis perguntas
| Assunto | Pergunta que ele responde | Aula |
|---|---|---|
| Resposta a incidente | Quem faz o quê enquanto está parado? | [aula:incidente] |
| Relato depois do incidente | O que aconteceu **desta vez**, sem culpar? | [aula:aposincidente] |
| Problema | O que liga **várias** vezes? | esta |
| A3 | Como ir do problema à causa e ao teste em uma folha? | [aula:a3] |
| Pareto | Em que ordem atacar, dado um critério? | [aula:pareto] |
| Risco | O que ainda não aconteceu e pode acontecer? | [aula:registrorisco] |

A fronteira mais útil é a do meio. O relato olha um acontecimento com profundidade. O problema olha vários com paciência. Dez relatos excelentes podem morar em dez pastas sem que ninguém perceba que contam a mesma história. Esta aula cuida do que só aparece quando eles são postos lado a lado.

# imagine
## O disjuntor é a defesa, e não o defeito
**Onde acerta.** Religar era a resposta certa em cada noite, e a pergunta da quinta noite só pôde ser feita porque alguém lembrava das outras quatro. Sem memória, cada queda seria a primeira.

**Onde engana.** A história sugere que o forno com o ferro "é" a causa. Falta metade da conta: em quantas noites os dois estavam ligados e nada caiu? Se foram vinte, a dupla deixa de explicar sozinha. Pode haver um fio aquecido, um disjuntor cansado ou uma geladeira que liga na mesma hora. A pergunta das outras quatro noites olha só para as quedas, e a parte sobre a conferência de Ivo mostra por que isso é pouco.

**O que esconde.** O disjuntor caiu para proteger a casa. Quem trata a queda como o defeito tem um conserto barato à mão: trocar por um disjuntor mais forte. A luz para de cair, a contagem de incidentes vai a zero, e o fio passa a esquentar sem aviso. Um registro de problema precisa dizer se a mudança removeu a causa ou calou o alarme. As duas produzem o mesmo gráfico bonito.

A história também não conta quem se levanta para religar. Se é sempre a mesma pessoa, ela sabe há dias o que os outros descobriram na quinta noite.

# preveja
## Três medidas, três donos, e a energia elétrica já passou por isso
Na folha de Keila, vezes, maior parada e total apontaram para falhas diferentes. Parece um capricho do exemplo. A regulação brasileira de energia elétrica encontrou o mesmo impasse e decidiu não escolher.

A Agência Nacional de Energia Elétrica acompanha três indicadores para cada consumidor. O DIC soma o tempo sem energia. O FIC conta quantas vezes faltou. O DMIC olha a interrupção mais longa. Eduardo Hassin, em dissertação na Universidade Federal de Itajubá, explica o papel do terceiro: ele impede que alguém fique um período inteiro no escuro, mesmo que a soma do mês esteja boa [@hassin2003, p. 54]. A dissertação é de 2003 e analisa a regra daquela época. Os limites mudaram depois; aqui interessa o desenho.

| O que se mede | Na energia | Na folha de Keila | Quem escolheria |
|---|---|---|---|
| Quantas vezes | FIC | Painel, 5 | Quem atende o balcão |
| A mais longa | DMIC | Site, 90 minutos | A direção |
| O total | DIC | Recarga, 135 minutos | Quem fica na estação |

A lição para a reunião é parar de perguntar qual medida é a certa. Cada uma protege alguém. O erro de previsão é achar que uma lista ordenada pela medida que você acompanha mostra o que os outros sentem.

## Quem está no meio do trabalho conserta e segue
Se você perguntar a uma equipe se ela costuma ir atrás da causa, a maioria dirá que sim. A observação conta outra história. As enfermeiras acompanhadas por Tucker e Edmondson seguiram a mesma regra em 93% dos problemas: fazer o necessário para continuar o cuidado, e nada além [@tucker2003, p. 61]. O critério para contar como resposta de segunda ordem era generoso. Um simples aviso valia. Mesmo assim, só 7% das respostas passaram [@tucker2003, p. 62].

Ninguém ali era descuidado. Faltava tempo, e quem recebia o cuidado estava na frente delas. O estudo é qualitativo, feito nos Estados Unidos, com 26 pessoas; a proporção exata não se transporta para uma empresa de ônibus. O mecanismo, sim: quem resolve depressa recebe agradecimento na hora, e quem avisa recebe, com sorte, uma reunião.

## A folha conta quem ligou, e muita gente não liga
Outra previsão que falha: "se fosse grave, alguém teria reclamado". Gray já desconfiava disso em 1985. Ele estimou que os relatos cobriam cerca de metade das paradas e que faltavam principalmente as causadas pelo próprio cliente, porque quem derruba o sistema tem menos vontade de contar [@gray1985, p. 5-6].

Vinte e quatro anos depois, a área de tecnologia da Intel parou de esperar as ligações e passou a recolher dos computadores os registros de travamento. Descobriu que uma atualização do antivírus tinha provocado cerca de 70 mil travamentos a mais, enquanto a central de atendimento ainda quase não ouvia queixas [@intel2009, p. 5].

O silêncio de quem usa tem muitas traduções. "Está tudo bem." "Já desisti de avisar." "Achei que fosse culpa minha." Na estação de ônibus, a pessoa que não consegue recarregar e vai a pé não entra na folha de Keila. Antes de ordenar os montes, pergunte o que não chegou a ser papel.

## Um mês de folha diz menos do que parece
Mais uma previsão errada é tratar a contagem do mês como retrato do sistema. O site caiu uma vez. Quantas vezes por mês ele cai, em média?

Se as quedas acontecem ao acaso, em ritmo constante, uma única queda em um mês combina com médias muito diferentes. O intervalo de 95% calculado pelo método exato para contagens dá:

| Falha | Vezes no mês | Médias mensais compatíveis |
|---|---|---|
| Site | 1 | de 0,03 a 5,6 |
| Recarga | 3 | de 0,6 a 8,8 |
| Painel | 5 | de 1,6 a 11,7 |

Os três intervalos se cruzam. Com um mês só, nem dá para afirmar que o painel falha mais que o site. A ordem da folha é um bom motivo para começar pela recarga e um mau motivo para brigar. Guarde a folha: três meses estreitam a tabela mais do que três reuniões.

## O silêncio convence depressa demais
A última previsão é a do trimestre na outra cidade: passaram dias calmos, então acabou. Clare Patterson, Jason Nurse e Virginia Franqueira entrevistaram 34 profissionais de segurança de organizações que atuam no Reino Unido. Perguntaram como sabiam que tinham aprendido com um incidente. Nenhuma pessoa contou que a organização avaliava isso de propósito. Muitas citaram o fato de o incidente não ter se repetido [@patterson2024, p. 5].

O silêncio é uma prova. O valor dele depende de uma pergunta que quase nunca aparece no registro: nesse período, a falha **teve chance** de acontecer? A parte sobre o que está por dentro transforma essa pergunta em número.

# rodar
## Juntar é classificar, e a classe errada parte o monte
Keila empilhou papéis. Em uma empresa com mil registros por mês, o monte se faz por uma palavra em um campo, escolhida às pressas por quem atende. É ali que os problemas se perdem.

Michael Hsu entrevistou 23 profissionais de suporte na Nova Zelândia e na Austrália sobre o que atrapalha a gestão de problemas. Dezoito deram notas de 1 a 10 a cada dificuldade. O primeiro lugar não foi dinheiro nem ferramenta. Foi a quantidade e a qualidade da informação recolhida, com média 8,5. Dinheiro ficou em 21º de 23, com 6,72, e as ferramentas, logo atrás [@hsu2011, p. 63]. É a opinião de um grupo pequeno, de poucas empresas. A mesma tese cita um estudo holandês em que 30% dos incidentes estavam classificados errado, o que impedia o processo de funcionar [@hsu2011, p. 37].

Faça a conta com esse 30%, supondo que os erros sejam independentes. A recarga falhou três vezes. A chance de os três papéis caírem no monte certo é $0{,}7^3 = 0{,}343$. Em dois meses de cada três, a pilha de Keila teria no máximo dois papéis, e a recarga perderia para o site. Não porque a conta estivesse errada, e sim porque o nome estava.

Carvalho atacou o mesmo ponto em uma prestadora brasileira de serviços de tecnologia. Construiu uma ferramenta que cruza os registros e procura categorias suspeitas. Relata que a média de problemas concluídos subiu de 1,25 para 1,50 por mês, um aumento de 20% [@carvalho2011, p. 82]. Leia com calma: é um caso a cada quatro meses, em uma empresa, sem grupo de comparação. A proposta é útil, e o número não a prova.

Três hábitos seguram o monte inteiro, sem ferramenta nova:

1. **Escreva o sintoma, e não o diagnóstico.** "Recarga não confirma, erro 504" junta. "Rede instável" separa, porque é palpite.
2. **Deixe a categoria provisória na abertura e confira no fechamento.** Quem fecha sabe mais do que quem abriu.
3. **Releia o monte "outros" uma vez por mês.** O problema novo mora lá, porque ainda não tem nome.

::: exemplo O que comparar em dois papéis
Não procure textos iguais. Procure quatro coincidências: o mesmo sintoma visto por quem usa, a mesma parte do sistema, o mesmo momento do ciclo (hora, dia do mês, depois de uma entrega) e o mesmo contorno que funcionou. Duas já merecem um grampo. O último item é o mais esquecido: se o mesmo gesto devolve o serviço, talvez ele apague o mesmo estado.
:::

## Errar juntando custa diferente de errar separando
Todo monte pode falhar de dois modos. Juntar o que é diferente manda Ivo procurar uma causa que não existe. Separar o que é igual deixa três papéis em três gavetas. A vontade de acertar sempre esconde uma escolha: qual dos dois erros você prefere?

Seja $p$ a sua confiança de que dois registros têm a mesma causa. Juntar errado custa $J$, e a chance desse erro é $1-p$. Separar errado custa $S$, com chance $p$. Juntar é a escolha mais barata quando $(1-p)\,J < p\,S$, isto é, quando

$$ p > \frac{J}{J+S} $$

Um grampo errado se desfaz em dez minutos. Um problema não visto pode custar mais três manhãs de fila. Se $S$ é nove vezes $J$, junte a partir de 10% de confiança. É por isso que o conselho desta aula é grampear cedo e desgrampear sem vergonha.

A conta vira do avesso em um lugar: a **conclusão**. Encerrar três registros porque "é o mesmo defeito já corrigido" também é juntar, e ali o erro custa caro. A mesma dupla de papéis pede confiança baixa para abrir a investigação e alta para fechá-la.

## Quando parar de reiniciar e começar a investigar
Com duas falhas, investigar parece exagero. Com dez, parece atraso. Existe um ponto razoável no meio, mesmo sem saber quantas vezes a falha ainda voltaria. A computação estuda essa situação como o problema do aluguel de esquis: cada dia você aluga por pouco ou compra de uma vez, sem saber quantos dias de neve restam.

Troque os esquis. Cada volta da falha custa $b$: a fila, o reinício, as ligações. Investigar e consertar custa $B$, uma vez só. O serviço precisa voltar em cada falha, então $b$ é pago de qualquer jeito. A escolha é em qual delas começar a investigação.

::: teorema Investigue quando a soma dos contornos alcançar o custo da investigação
Seja $k$ o menor número inteiro com $k\,b \ge B$. Quem investiga logo depois da falha de número $k$ nunca gasta mais que o dobro do que gastaria sabendo o futuro, desde que a investigação resolva.
:::

::: demonstracao
Seja $N$ o número de falhas que aconteceriam sem conserto. Quem conhece o futuro tem duas escolhas boas: nunca investigar, por $N b$, ou investigar logo depois da primeira, por $b + B$. O melhor gasto é $O = \min(Nb,\ b + B)$.

**Se $N < k$**, a regra nunca investiga e gasta $Nb$. Como $Nb < B$, esse também é o melhor gasto. A razão é 1.

**Se $N \ge k$**, a regra gasta $kb + B$. Pela escolha de $k$, vale $(k-1)b < B$, isto é, $kb < b + B$. E $Nb \ge kb$. Logo $O \ge kb$. A razão fica no máximo em $(kb + B)/(kb) = 1 + B/(kb)$. Como $kb \ge B$, ela não passa de 2.
:::

O fator 2 é o menor que uma regra fixa garante quando cada volta é barata perto da investigação. Anna Karlin e colegas mostraram que sortear o momento, segundo uma certa distribuição, baixa a garantia para perto de $e/(e-1) \approx 1{,}58$ [@karlin1994]. O artigo trata de memória de computadores, e a tradução para o suporte é desta aula. Ninguém vai sortear investigações na reunião. O valor da ideia está em outro lugar: **a regra não pede previsão nenhuma**, só dois custos.

::: exemplo A recarga, com custos inventados
Cada queda da recarga ocupa 5 horas de trabalho, somando Ivo, o balcão e as devoluções. Investigar e consertar custaria 14 horas. A regra dá $k = 3$, porque $3 \times 5 = 15 \ge 14$. A terceira queda é a hora de começar, e foi o que Keila fez.

Se a investigação custasse 40 horas, a regra mandaria esperar a oitava. Antes de aceitar, confira o $b$. Ele contou as pessoas na fila? Quem mede só o tempo do suporte acha todo contorno barato.
:::

```svg alt="Barras de horas gastas para 1 a 6 falhas: seguindo a regra, 5, 10, 29, 29, 29 e 29; sabendo o futuro, 5, 10, 15, 19, 19 e 19" legenda="Contorno de 5 horas, investigação de 14. O pior caso é a falha que para sozinha logo depois da terceira: 29 contra 15, menos que o dobro."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><path d="M44 226H388" stroke="#263241" stroke-width="1"/><text x="38" y="231.0" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><path d="M44 170H388" stroke="#263241" stroke-width="1"/><text x="38" y="175.0" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><path d="M44 114H388" stroke="#263241" stroke-width="1"/><text x="38" y="119.0" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><path d="M44 58H388" stroke="#263241" stroke-width="1"/><text x="38" y="63.0" font-size="15" fill="#a9b7c6" text-anchor="end">30</text><rect x="62" y="198" width="20" height="28" rx="2" fill="#facc15" stroke="none" stroke-width="2"/><rect x="84" y="198" width="20" height="28" rx="2" fill="#34d399" stroke="none" stroke-width="2"/><text x="83" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="117" y="170" width="20" height="56" rx="2" fill="#facc15" stroke="none" stroke-width="2"/><rect x="139" y="170" width="20" height="56" rx="2" fill="#34d399" stroke="none" stroke-width="2"/><text x="138" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="172" y="64" width="20" height="162" rx="2" fill="#facc15" stroke="none" stroke-width="2"/><rect x="194" y="142" width="20" height="84" rx="2" fill="#34d399" stroke="none" stroke-width="2"/><text x="193" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="227" y="64" width="20" height="162" rx="2" fill="#facc15" stroke="none" stroke-width="2"/><rect x="249" y="120" width="20" height="106" rx="2" fill="#34d399" stroke="none" stroke-width="2"/><text x="248" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><rect x="282" y="64" width="20" height="162" rx="2" fill="#facc15" stroke="none" stroke-width="2"/><rect x="304" y="120" width="20" height="106" rx="2" fill="#34d399" stroke="none" stroke-width="2"/><text x="303" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">5</text><rect x="337" y="64" width="20" height="162" rx="2" fill="#facc15" stroke="none" stroke-width="2"/><rect x="359" y="120" width="20" height="106" rx="2" fill="#34d399" stroke="none" stroke-width="2"/><text x="358" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">6</text><text x="216" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">falhas que aconteceriam</text><rect x="24" y="286" width="14" height="14" rx="2" fill="#facc15" stroke="none" stroke-width="2"/><text x="44" y="298" font-size="15" fill="#e6edf3" text-anchor="start">quem segue a regra</text><rect x="214" y="286" width="14" height="14" rx="2" fill="#34d399" stroke="none" stroke-width="2"/><text x="234" y="298" font-size="15" fill="#e6edf3" text-anchor="start">quem sabia o futuro</text><text x="44" y="20" font-size="15" fill="#a9b7c6" text-anchor="start">horas gastas</text><text x="193" y="48" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">investiga na 3ª</text></svg>
```

::: limite Três coisas que a regra não vê
**A investigação pode falhar.** Se cada tentativa acha a causa com chance $p$, sem aprender com a anterior, o custo esperado passa a ser $B/p$, e o momento de começar anda para a frente.

**O próximo pode ser pior.** A regra supõe que toda volta custa o mesmo. Quando a falha pode ferir alguém, vazar dados ou travar salários, investigue na primeira.

**Abrir o registro custa minutos.** A regra decide quando **investigar**. O registro nasce na segunda ocorrência, ou não haverá soma para comparar.
:::

## Quem decide sente quanto da dor?
A regra das somas tem um corolário desconfortável. Suponha que quem decide enxergue só uma fração $\alpha$ do custo de cada volta. Um gerente vê as horas do suporte e não vê a fila. A regra dele é a mesma, com $\alpha b$ no lugar de $b$. Ele começa na falha de número $B/(\alpha b)$, arredondada para cima. **Quem sente um quinto da dor espera cinco vezes mais falhas.**

Ele não é mau nem descuidado. Está aplicando bem uma regra boa a um número incompleto. Na recarga, o suporte gasta 40 minutos por queda e o balcão, com as devoluções, gasta mais de quatro horas. Se a conta de Ivo só tiver os 40 minutos, contra 14 horas de investigação, ele começaria na 21ª queda.

Discutir a cultura da empresa resolve pouco aqui. Pôr o número do balcão na folha resolve bastante. É o mesmo movimento do exercício da secretaria, mais adiante.

## Investigar em degraus, com um preço em cada um
Dizer "vamos investigar" costuma assustar porque soa como um mês de trabalho. Quase sempre dá para comprar informação em parcelas.

| Degrau | O que se faz | Custo típico | Quando parar aqui |
|---|---|---|---|
| 1. Grampo | Ligar os registros, dar um nome e um dono | 10 minutos | Só duas vezes, e sem gravidade |
| 2. Tabela | Comparar momentos com e sem falha | 2 horas | Nenhum fator separa os dois |
| 3. Armadilha | Guardar o estado antes do próximo reinício | Meio dia | A armadilha ainda não pegou nada |
| 4. Provocação | Repetir a condição suspeita em teste | Dias | A falha apareceu, e a causa também |
| 5. Conserto | Mudar, conferir e observar | Varia | O ciclo passou em silêncio |

Os custos são ordem de grandeza desta aula. O terceiro degrau é o mais ignorado e o que mais rende contra defeitos esquivos. Se o reinício apaga a prova, combine com o turno: antes de reiniciar, um comando guarda memória, conexões abertas e as últimas mensagens. São trinta segundos a mais de parada, comprados com autorização dada **antes**, em dia calmo. No meio da fila, ninguém vai concordar.

## O total esconde a hora e a pessoa
A leitura da primeira passada já desconfiava: um minuto às seis da manhã não vale um às onze da noite. Dá para corrigir com uma multiplicação. Em vez de somar minutos, some **pessoas-minuto**: os minutos parados vezes quantas pessoas precisavam do serviço naquele momento.

Suponha que a recarga pare quando 30 pessoas estão na estação e que o site, na segunda-feira, atendesse 60. Então a recarga custou $135 \times 30 = 4.050$ pessoas-minuto e o site, $90 \times 60 = 5.400$. A ordem virou. Com 40 pessoas na estação, a recarga empata em 5.400. O **ponto de virada** é o número que a reunião precisa discutir: "a recarga merece vir primeiro se houver mais de 40 pessoas esperando". Dora sabe responder. A planilha não.

Nem toda pessoa perde o mesmo. Quem está sem saldo às seis da manhã não chega ao trabalho. Quem não abriu o site tenta à noite. Nenhum peso resolve isso com justiça sozinho. O que a conta faz é mostrar onde o julgamento entrou.

::: experimento Uma hora com os seus registros
Pegue os últimos cem incidentes. (1) Peça a duas pessoas que os juntem em montes, sem conversar. (2) Compare os montes que cada uma fez e anote onde discordam. (3) Para os cinco maiores, calcule vezes, maior parada, total e, se der, pessoas-minuto. (4) Conte quantos dos cinco têm dono hoje. Leve à reunião só a resposta do item 4 e a lista de discordâncias do item 2. As discordâncias mostram quais nomes precisam mudar. Não use o resultado para comparar pessoas.
:::

# linhas
## A tabela de Ivo, lida como quem revisa um estudo
No desafio da aula, a recarga falhou em 3 dos 4 dias com queda da rede e em 1 dos 8 dias sem queda. São 75% contra 12,5%. Quanto disso o acaso faria sozinho?

Imagine doze cartões, um por dia, quatro deles marcados com "falha". Se a rede não tivesse relação com nada, os quatro dias de queda seriam quatro cartões tirados sem olhar. O número de jeitos de tirar 4 entre 12 é 495. Os que trazem três falhas ou mais são $\binom{4}{3}\binom{8}{1} + \binom{4}{4} = 32 + 1 = 33$. A chance é $33/495 = 1/15$, perto de 6,7%.

Então a suspeita ficou mais forte, e um baralho sem segredo daria isso uma vez em quinze. Some a isso uma dúvida que o número não carrega: quantas suspeitas Ivo olhou antes de parar na rede? Se ele testou cinco, encontrar uma com essa cara deixa de surpreender. Quem conta "a suspeita" deve contar também as descartadas.

## Olhar só os dias ruins já custou caro
A tabela tem quatro casas. A tentação é preencher só a coluna das falhas, porque é ela que tem registro. Dia calmo não gera papel.

Existe um caso em que essa ausência ficou gravada em um relatório oficial. Na véspera do lançamento da Challenger, em janeiro de 1986, discutiu-se se o frio prejudicava os anéis que vedavam os foguetes. A decisão e o caminho da informação estão em [aula:quemdecide]. Aqui interessa o gráfico. A comissão presidencial mostrou que, olhando só os voos em que os anéis sofreram, a temperatura parecia não importar. Havia estrago com frio e com calor. Quando os voos **sem** estrago entraram, o desenho mudou. Com os anéis a 66 graus Fahrenheit ou mais (cerca de 19 °C), houve estrago em 3 de 20 voos. A 63 graus ou menos (cerca de 17 °C), em 4 de 4 [@rogers1986, p. 145-148].

```svg alt="Dois quadros. No primeiro, só voos com estrago: quatro no frio e três no calor. No segundo, todos: quatro de quatro no frio e três de vinte no calor" legenda="Cada marca é um voo. No quadro de cima, frio e calor parecem iguais. Os círculos vazios, que não tinham relatório de estrago, é que mudam a leitura."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="16" y="26" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">só os voos com estrago</text><rect x="12" y="38" width="150" height="58" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="174" y="38" width="214" height="58" rx="8" fill="#17202c" stroke="#fb923c" stroke-width="2"/><path d="M29 61l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M59 61l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M89 61l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M119 61l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M191 61l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M221 61l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M251 61l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><text x="16" y="132" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">todos os voos</text><rect x="12" y="144" width="150" height="82" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="174" y="144" width="214" height="82" rx="8" fill="#17202c" stroke="#fb923c" stroke-width="2"/><path d="M29 179l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M59 179l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M89 179l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M119 179l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M183 165l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M203 165l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M223 165l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><circle cx="250" cy="172" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="270" cy="172" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="290" cy="172" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="310" cy="172" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="330" cy="172" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="350" cy="172" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="370" cy="172" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="190" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="210" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="230" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="250" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="270" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="290" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="310" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="330" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="350" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="370" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><text x="87" y="248" font-size="15" fill="#6aaeff" text-anchor="middle">até 17 °C</text><text x="281" y="248" font-size="15" fill="#fb923c" text-anchor="middle">19 °C ou mais</text><text x="87" y="270" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">4 de 4</text><text x="281" y="270" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">3 de 20</text><path d="M93 287l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><text x="114" y="299" font-size="15" fill="#e6edf3" text-anchor="start">com estrago</text><circle cx="226" cy="294" r="7" fill="none" stroke="#34d399" stroke-width="3"/><text x="240" y="299" font-size="15" fill="#e6edf3" text-anchor="start">sem estrago</text></svg>
```

Refaça a conta dos cartões: são 24 voos e 7 com estrago. A chance de os quatro voos frios caírem todos entre os sete é $\binom{20}{3}/\binom{24}{7} \approx 0{,}0033$, uma em trezentas. O dado já estava na casa. Faltava a coluna dos dias em que nada aconteceu.

::: limite O que esta conta não prova
Ela foi feita aqui, décadas depois, sobre uma divisão de temperatura escolhida por quem já conhecia o desfecho. Isso exagera a força da associação. E o voo mais frio até então tinha sido a 53 graus Fahrenheit, cerca de 12 °C [@rogers1986, p. 148]: para uma manhã mais fria que isso, a tabela não tinha linha nenhuma. A conta mostra que havia um sinal a perguntar. Não mostra que qualquer pessoa o teria lido na véspera.
:::

## Cada falha pode ser comparada consigo mesma
Montar a coluna calma dá trabalho: são milhares de horas sem falha. A epidemiologia tem um atalho elegante para causas passageiras. Em vez de comparar quem teve infarto com quem não teve, compara-se cada pessoa **consigo mesma** em outro momento. Ela fez esforço na hora anterior ao infarto? E na mesma hora do dia anterior? O desenho se chama caso-cruzado, e Dan Lewer, Irene Petersen e Malcolm Maclure o resumem assim: serve para gatilhos de eventos súbitos, e cada caso é seu próprio controle [@lewer2022].

Serve muito bem à recarga. Para cada falha, olhe a janela da hora anterior e, como controle, a mesma hora em outra semana. O que estava diferente: entrega de versão, queda de rede, fila de mensagens, arquivo grande?

A vantagem é apagar tudo o que não muda. O computador é o mesmo, o turno é o mesmo, o defeito antigo é o mesmo. A autoria lista também os perigos, e todos têm tradução direta [@lewer2022].

- **Janela errada.** Curta demais, perde o gatilho. Longa demais, dilui.
- **Controle em época diferente.** Comparar o dia do pagamento com uma terça-feira comum compara dois mundos.
- **Causas que andam juntas.** Se toda queda de rede acontece com carga alta, o desenho não separa as duas.
- **Efeito lento.** Um vazamento de memória de três semanas não aparece na hora anterior.

O último ponto é onde o método para e o tipo do defeito volta a importar.

## O tipo do defeito diz que prova procurar
| | Sólido | Esquivo | Que envelhece |
|---|---|---|---|
| Volta com os mesmos passos? | Sim | Às vezes | Só depois de um tempo ligado |
| O que o reinício faz | Nada, falha de novo | Costuma resolver | Resolve e zera o relógio |
| Onde está a prova | Na entrada que o provoca | No estado do momento | Na curva até a falha |
| Primeira pergunta | "Com que dado?" | "O que mais acontecia?" | "Há quanto tempo estava ligado?" |
| Conviver é razoável? | Raro | Às vezes, com nova tentativa automática | Às vezes, com reinício marcado |

A última linha incomoda quem aprendeu que contorno é sempre dívida. Para um defeito esquivo e raro, tentar de novo pode ser a solução de engenharia, desde que repetir não cause dano. Repetir uma cobrança causa. Esse cuidado está em [aula:idem].

Para o que envelhece, reiniciar às três da manhã, com aviso, pode sair melhor do que esperar cair às seis da tarde. Continua sendo um erro conhecido. A diferença entre conviver por decisão e conviver por esquecimento é uma linha escrita, com data para rever.

## Está piorando, ou parece?
Antes de escolher o que investigar, vale perguntar se as falhas estão se aproximando. O olho vê tendência em qualquer lista. Existe um teste curto, chamado teste de Laplace, descrito no manual de estatística do instituto de padrões dos Estados Unidos para sistemas que são consertados e voltam a operar [@nisttrend].

A ideia cabe em uma frase: se não há tendência, os dias das falhas se espalham pelo período como pontos jogados ao acaso, e a média deles fica perto do meio. Se a média está muito para o fim, as falhas estão se concentrando agora.

Em um período de $T$ dias, um ponto ao acaso tem média $T/2$ e variância $T^2/12$. A média de $n$ pontos tem variância $T^2/(12n)$. Então compare a distância entre a média observada $\bar d$ e o meio com o que o acaso costuma produzir:

$$ z = \frac{\bar d - T/2}{T/\sqrt{12\,n}} $$

::: exemplo Seis falhas em noventa dias
Os dias foram 12, 45, 61, 73, 80 e 86. Os intervalos encolhem: 33, 16, 12, 7, 6. Parece óbvio que está piorando. A média é $357/6 = 59{,}5$. O meio é 45. O desvio típico é $90/\sqrt{72} \approx 10{,}6$. Então $z \approx 1{,}37$, e o acaso produz algo assim ou mais forte em cerca de 9% das vezes.

É um sinal, e ainda não é uma prova. O olho disse "óbvio". A conta disse "talvez".
:::

Use o resultado para decidir **urgência**, e não causa. Um $z$ alto diz que esperar custa mais a cada semana. Um $z$ perto de zero diz que a falha tem ritmo próprio, e que os montes podem ser comparados com calma. Se o uso do sistema também cresceu, divida o tempo por uso antes de testar: mais gente recarregando traz mais falhas sem que nada tenha piorado. Quando a medida é uma série longa, o instrumento certo é o gráfico de [aula:controle].

## Quanto vale um mês de silêncio
Chegou a hora de medir o silêncio. Suponha uma falha que só pode aparecer no pagamento, uma vez por ciclo. Chame de $q$ a chance de ela aparecer em um ciclo **se o defeito ainda estiver lá**. Entre um pagamento e outro, ela não tem como aparecer.

::: teorema Dia sem oportunidade não é prova
Se a falha é impossível em um período, com ou sem o defeito, passar por ele em silêncio não muda em nada a chance de o defeito existir.
:::

::: demonstracao
Pela regra de Bayes, a chance de o defeito existir depois de observar o silêncio $S$ depende da razão $\Pr[S \mid \text{defeito}] / \Pr[S \mid \text{consertado}]$. No período sem oportunidade, o silêncio é certo nos dois casos: a razão é $1/1 = 1$. Multiplicar por 1 deixa a crença onde estava.
:::

Foi o que aconteceu na outra cidade. Entre o dia 64 e o dia 76 não houve pagamento. Aqueles doze dias não eram prova fraca. Eram prova nenhuma.

E os ciclos com oportunidade? Se $q$ fosse conhecido, $n$ ciclos calmos com o defeito vivo teriam chance $(1-q)^n$. O $q$ não é conhecido, mas há um indício: depois da primeira falha, o defeito teve duas oportunidades e apareceu nas duas. Partindo de nenhuma preferência entre os valores de $q$, vale um resultado limpo.

::: teorema A chance de um silêncio enganoso
Se a falha apareceu em todas as $s$ oportunidades depois da primeira, e a crença inicial sobre $q$ é uniforme entre 0 e 1, a chance de os próximos $n$ ciclos passarem calmos com o defeito ainda lá é
$$ \frac{1}{\binom{n+s+1}{n}} $$
:::

::: demonstracao
Depois de $s$ aparições em $s$ oportunidades, a densidade de $q$ é $(s+1)\,q^{s}$. A chance pedida é a média de $(1-q)^n$ sob ela:
$$ (s+1)\int_0^1 q^{s}(1-q)^n\,dq = (s+1)\,\frac{s!\,n!}{(s+n+1)!} = \frac{(s+1)!\,n!}{(s+n+1)!} $$
O último termo é o inverso de $\binom{n+s+1}{n}$.
:::

Com $s = 2$, os números são estes:

| Pagamentos calmos | Chance de o defeito ainda estar lá e calar |
|---|---|
| 0 | 100% |
| 1 | 25% |
| 2 | 10% |
| 3 | 5% |
| 4 | 2,9% |

A regra dos "dois ciclos" da aula ganhou um tamanho: ela aceita ser enganada uma vez em dez. Pode ser bom o bastante para a recarga. Para um equipamento médico, não seria. O número de ciclos é uma decisão sobre risco, e agora dá para tomá-la olhando.

A tabela traz a chance do silêncio **supondo o defeito vivo**. Para saber a chance de ele estar vivo depois do silêncio, falta dizer o quanto você acreditava no conserto. Se era meio a meio, dois ciclos calmos levam a $0{,}10/(0{,}10 + 1) \approx 9\%$. Se você só reiniciou e não mudou nada, não houve conserto em que acreditar, e o silêncio mede apenas sorte.

```python rodar
from math import comb, exp


def silencio_enganoso(calmos, voltas):
    return 1 / comb(calmos + voltas + 1, calmos)


def ainda_vivo(calmos, voltas, crenca):
    s = silencio_enganoso(calmos, voltas) * crenca
    return s / (s + 1 - crenca)


for n in range(5):
    s = silencio_enganoso(n, 2)
    v = ainda_vivo(n, 2, 0.5)
    print(f"{n} pagamentos calmos: {s:6.1%} cala, {v:5.1%} vivo")

acaso = exp(-12 / 29.5)
print(f"12 dias calmos, falha sem calendário: {acaso:.0%}")
```

A última linha compara com uma falha sem calendário, que cai ao acaso em média a cada 29,5 dias. Doze dias calmos aconteceriam em 67% das vezes com o defeito intacto. Para descer a 5%, seriam precisos cerca de 88 dias, três vezes o intervalo médio. É a mesma conta da regra do três, demonstrada em [aula:rastrearmudanca].

## Provocar vale mais que esperar
A fórmula também diz como encurtar a espera. O que conta são **oportunidades**, e não dias. Se a equipe consegue criar em teste a carga do pagamento, faz em uma tarde as oportunidades de um ano.

Há uma condição. A provocação precisa ter funcionado **antes** do conserto. Se a carga de teste nunca derrubou a versão antiga, passar com a nova não prova nada: é outro período sem oportunidade, fabricado em laboratório. A ordem certa é derrubar de propósito com o defeito, consertar, e repetir do mesmo jeito.

## O registro que separa o que se sabe do que se acha
Um registro de problema ruim é um incidente comprido. Um bom muda de forma conforme se aprende. Este é o da recarga, preenchido.

::: exemplo Problema 14: recarga para no meio da manhã
**Sintoma, na voz de quem usa:** "o crédito não entra, e o dinheiro já saiu".

**Incidentes ligados:** três, com 50, 45 e 40 minutos. Pessoas na fila: a contar com Dora.

**Contorno:** reiniciar o serviço de recarga. Qualquer pessoa do turno pode. Antes, guardar o estado com o comando da folha. Depois, conferir as recargas pagas e não creditadas.

**O que se sabe:** as três foram entre 9h e 11h, e o reinício resolveu todas.

**O que se suspeita, e a favor de quê:** quedas curtas da rede (3 de 4 dias com queda, 1 de 8 sem).

**O que não combina:** no dia 7 falhou com a rede de pé. No dia 6 a rede caiu e nada houve.

**Próximo teste:** cortar a rede em ambiente de teste, na terça-feira. Dono: Ivo.

**Para encerrar:** falha provocada em teste antes do conserto, ausente depois dele, e dois pagamentos calmos.

**Se decidirmos conviver:** quem decidiu, por quê, quanto custa por mês e quando rever.
:::

O campo "o que não combina" é o que mais protege. Sem ele, a suspeita vira causa por falta de quem lembre do dia 7. E "para encerrar" é escrito **antes** do conserto, quando ninguém ainda torce por um resultado. A razão está em [aula:retro], na regra escrita antes.

# quebre
## Seis anos na mesma lista: a lista existia, e a causa ficou
Entre 2000 e 2006, o sistema de contabilidade das agências dos correios britânicos, o Horizon, teve um defeito que fazia transferências sumirem de um balcão e reaparecerem depois. Quem administrava a agência respondia pela diferença. A história geral está em [aula:stake], e a dos chamados encerrados com o código errado, em [aula:ticket]. O defeito desta seção interessa por outro motivo: ele passou por **todos** os registros que esta aula recomenda. Em 2019, a Alta Corte da Inglaterra reconstruiu o percurso [@fraser2019].

**O sintoma e a visita.** Em setembro de 2005, uma agência na região de Falkirk fechou a conta com 6.414 libras a menos. O registro da visita relata que o suporte reconheceu um problema, disse que já estava corrigido e encerrou a chamada [@fraser2019, par. 404].

**O contorno, por escrito.** Em novembro, o registro técnico dizia que a causa presumida era o programa. O contorno em vigor dependia da própria vítima: não repetir a operação quando a tela não a mostrasse. E havia uma frase sobre prioridade: não existia prazo para consertos, que podiam ficar abertos até que as empresas decidissem que valia a pena, ou que o contorno bastava [@fraser2019, pars. 407-408].

**A repetição.** Em janeiro de 2006, a mesma agência ligou de novo. Cerca de 43 mil libras apareceram e sumiram. O suporte respondeu que não encontrava problema algum [@fraser2019, pars. 409-411].

**O que a engenharia sabia.** Em fevereiro, uma especialista escreveu que aquilo existia havia anos e atingia várias agências quase toda semana [@fraser2019, par. 412]. O tribunal registrou que o defeito vinha provavelmente do ano 2000, que ao menos 19 agências tiveram contas afetadas e que uma planilha interna listava 13 efeitos diferentes [@fraser2019, par. 425].

```svg alt="Faixa longa do defeito desde 2000 e quatro marcos: falta na conta em setembro de 2005, causa atribuída ao programa em novembro, resposta de nada errado em janeiro de 2006 e versão nova em março" legenda="A faixa é o defeito. Os pontos são o que cada registro dizia. O terceiro contradiz o segundo dois meses depois."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="20" y="40" width="318" height="30" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="179" y="60" font-size="15" fill="#e6edf3" text-anchor="middle">várias agências, quase toda semana</text><text x="20" y="26" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">defeito presente</text><text x="20" y="90" font-size="15" fill="#a9b7c6" text-anchor="start">provável desde 2000</text><path d="M338 40V100" stroke="#34d399" stroke-width="3" stroke-dasharray="5 4"/><circle cx="34" cy="128" r="8" fill="#facc15"/><text x="56" y="133" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">set 2005</text><text x="166" y="133" font-size="15" fill="#e6edf3" text-anchor="start">falta na conta</text><path d="M34 136V160" stroke="#94a3b8" stroke-width="2"/><circle cx="34" cy="168" r="8" fill="#6aaeff"/><text x="56" y="173" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">nov 2005</text><text x="166" y="173" font-size="15" fill="#e6edf3" text-anchor="start">causa: o programa</text><path d="M34 176V200" stroke="#94a3b8" stroke-width="2"/><circle cx="34" cy="208" r="8" fill="#fb8b8b"/><text x="56" y="213" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">jan 2006</text><text x="166" y="213" font-size="15" fill="#e6edf3" text-anchor="start">"nada errado"</text><path d="M34 216V240" stroke="#94a3b8" stroke-width="2"/><circle cx="34" cy="248" r="8" fill="#34d399"/><text x="56" y="253" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">mar 2006</text><text x="166" y="253" font-size="15" fill="#e6edf3" text-anchor="start">versão nova</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M34 128V248"/></circle></svg>
```

Leia de novo os 13 efeitos. A regra que demos, juntar por sintoma, teria feito até 13 montes. Um defeito só, visto de 13 lugares. Por isso o grampo é provisório, e por isso alguém precisa ler os montes em conjunto, procurando o mesmo contorno e o mesmo momento.

A mesma especialista fez uma coisa que merece ser copiada. O fornecedor de uma parte do sistema avisou que tinha consertado. Ela deixou a chamada **aberta de propósito**, para lembrar de conferir todas as agências quando a versão nova chegasse, porque não aceitava a palavra de terceiros como prova [@fraser2019, par. 412]. É o "em observação, com dono e data" da nossa aula, escrito por alguém que sabia o que fazia. E não foi suficiente.

## A lista que ninguém de fora podia ler
A fornecedora mantinha um registro de erros conhecidos. Quando as pessoas processadas pediram para vê-lo, a primeira resposta foi que ele não era relevante, "se existisse". Depois, que era relevante só para outra coisa. Depois, que não estava sob controle dos correios, e que tratava de casos pequenos, incapazes de afetar contas [@fraser2019, pars. 576-582]. Os dois peritos, um de cada lado, leram o registro e o acharam muito relevante. O juiz concluiu que a descrição dada ao tribunal não era nem de longe correta [@fraser2019, par. 592].

A ferramenta estava certa. Faltavam quatro coisas em volta dela, e nenhuma é técnica:

1. **Quem sofre a falha sabe que ela é conhecida.** O atendimento dizia "não encontramos problema" enquanto a engenharia tinha um registro aberto. As duas frases precisam sair do mesmo lugar.
2. **O contorno não pode depender da vítima sem avisá-la.** "Não repita a operação" só protege quem recebeu a instrução.
3. **Conviver tem custo com nome.** "O contorno já serve" foi dito por quem não pagava a diferença.
4. **O registro resiste ao interesse de quem o guarda.** Uma lista de erros conhecidos é, ao mesmo tempo, uma confissão. Quem teme um processo tende a escondê-la, e isso a inutiliza.

O quarto ponto não é raro. Nas entrevistas de Patterson e colegas, o medo de litígio e de regulador apareceu como freio para escrever a causa com franqueza [@patterson2024, p. 6]. Não há solução limpa. O que se pode fazer é decidir antes, com o jurídico, o que se registra e por quanto tempo se guarda.

::: limite O que a sentença permite dizer
Ela julgou se o sistema era confiável, com base em provas e depoimentos, e não se a gestão de problemas era boa. O quadro das quatro faltas é leitura desta aula. Também não sabemos quantos defeitos a mesma lista ajudou a consertar em silêncio: casos que terminam bem não chegam a um tribunal.
:::

## O problema encerrado cinco dias antes
A Nasa tinha um sistema de acompanhamento de problemas em 1985. Ele fazia mais que o nosso: um problema crítico em aberto **impedia o voo** até ser resolvido, ou até alguém justificar a exceção. O desgaste nos anéis de vedação entrou nesse sistema em julho de 1985. Dali em diante, a restrição foi dispensada a cada voo [@rogers1986, p. 137].

Em dezembro, a fabricante dos foguetes pediu o encerramento do registro. O plano de melhoria estava em andamento, e a causa continuava lá. Um engenheiro explicou à comissão que o assunto exigia justificativa a cada voo e que continuariam trabalhando nele. O presidente da comissão traduziu: vocês encerraram porque não queriam ser incomodados a cada voo [@rogers1986, p. 142-144]. Em 23 de janeiro de 1986, uma anotação marcou o problema como encerrado. Os dois gerentes responsáveis disseram depois que foi engano. Na revisão do voo, o alerta não apareceu, porque o sistema dizia que não havia nada em aberto [@rogers1986, p. 144]. A Challenger decolou em 28 de janeiro.

Seria um exagero dizer que a anotação causou o acidente. Quem decidia conhecia o desgaste por outros caminhos. O que o caso mostra é um mecanismo que qualquer equipe reconhece: **quando manter aberto dá trabalho, encerra-se para descansar**. Se a reunião semanal cobra todos os registros velhos, os registros velhos somem. O defeito, não.

Uma defesa barata é ter três saídas em vez de duas. "Consertado", com a prova. "Aceito", com o nome de quem aceitou, o custo e a data de revisão. "Em observação", com o que falta acontecer. Encerrar por cansaço passa a exigir uma mentira escrita, e quase ninguém quer assiná-la.

## O conserto existe e não chegou
Há uma falha mais banal. Gray registra que um estudo interno da Tandem encontrou uma parte alta das paradas causada por defeitos **já conhecidos**, com conserto pronto, que o cliente ainda não tinha instalado. Ele põe ao lado a conclusão oposta, igualmente medida: mudar também derruba. Produtos novos respondiam por um terço das paradas, e a manutenção, por um terço das restantes. Os dois conselhos são "não mexa nunca" e "mexa já", e ele admite a contradição. A recomendação do estudo foi instalar o conserto de programa só se o defeito estiver causando parada ali [@gray1985, p. 8-9].

Quarenta anos depois, o conselho vale com um reparo. Falha de segurança não espera a parada acontecer. Para o resto, a pergunta de Gray continua boa: este defeito já nos atingiu, ou estamos trocando um risco conhecido por outro?

## Quase tudo se resolve sem consertar, e isso é certo e perigoso
Supriyo Ghosh e colegas examinaram 152 incidentes graves do Microsoft Teams em um ano. Defeitos de código ou de configuração causaram 40%. E cerca de 80% foram encerrados sem conserto de código ou de configuração: voltou-se à versão anterior, trocou-se o caminho, reiniciou-se [@ghosh2022, p. 131]. Como resposta a incidente, está certo. A mesma tabela, lida por quem cuida de problemas, é uma lista de dívidas.

Yinfang Chen e colegas olharam o que vem depois, em outro serviço da mesma empresa, o transporte de correio eletrônico, com 653 incidentes em um ano. Entre os que voltaram, 93,8% voltaram em até 20 dias. Um tipo de causa apareceu 11 vezes em 15 dias. E perto de um quarto dos incidentes trazia uma causa nunca vista [@chen2024, p. 5-6].

::: limite O que esses dois estudos permitem
As equipes são de uma empresa só, com autoria ligada a ela. Os 152 casos são os graves, uma fatia de cerca de 2% [@ghosh2022, p. 128]. Os "20 dias" descrevem **só os que voltaram dentro do ano**: uma falha que leva 14 meses para reaparecer não tem como entrar na conta. Quem usar esse número para encerrar um problema aos 21 dias repetirá o erro do trimestre da aula.
:::

A utilidade é outra. Se a volta costuma ser rápida, a semana seguinte ao incidente é a melhor hora para montar a armadilha. Um mês depois, a prova e o interesse já esfriaram.

## Elogiar quem apaga o fogo mantém o fogo
Tucker e Edmondson procuraram o motivo de os hospitais aprenderem pouco e não acharam preguiça. Acharam três virtudes. A **vigilância individual**: boa profissional resolve sozinha. A **eficiência da unidade**: ninguém tem folga para investigar. E a **autonomia da equipe**: a chefia se afasta para não atrapalhar, e leva embora a única pessoa com poder de falar com o outro setor [@tucker2003, p. 63-64]. De quem foi entrevistada, 70% disse achar que a chefia esperava que resolvesse sem pedir ajuda [@tucker2003, p. 65].

O ciclo se fecha pelo corpo. O tempo perdido com contornos somava 33 minutos por turno de oito horas [@tucker2003, p. 60]. Contornar dá satisfação no dia e esgota no ano. Quem está esgotada investiga menos, e as falhas crescem [@tucker2003, p. 65-66]. Empresas de tecnologia têm um nome bonito para isso: a pessoa que salva o plantão. Conte quantas vezes, no último ano, ela foi elogiada por reiniciar e quantas por um problema que deixou de existir. O segundo elogio é mais difícil porque não há cena para contar. A armadilha geral, em que falta tempo porque falta melhoria, está em [aula:a3].

Há uma consequência de justiça. O contorno cai sobre quem está na ponta: o plantão noturno, o balcão, a central terceirizada. A decisão de conviver é tomada por quem nunca reinicia nada. Uma regra simples corrige parte disso: quem aceita conviver com um erro conhecido recebe, por escrito, a conta mensal de horas de quem o contorna.

## A visita da diretora que fez os chamados sumirem
Uma rede fictícia de postos de combustível sofre com a maquininha da bomba, que trava. Cecília, diretora de operações, decide ver com os próprios olhos. Em dois dias, passa por quatro postos, toma café com quem atende e enche um caderno com 31 queixas. Em cada posto, diz a mesma frase: "vou resolver".

Seis semanas depois, 5 das 31 foram resolvidas. Os chamados sobre a maquininha caíram de 40 para 22 por mês. No painel, a visita funcionou: 45% a menos.

Jurema, chefe de pista, explica a Nestor, do suporte, em uma ligação de dois minutos: "A gente parou de abrir. A diretora em pessoa já sabe. Se ela não resolveu, vai resolver um chamado?".

**A queda era silêncio.** A maquininha trava como antes. Jurema aprendeu a tirar o cabo e recolocar, e ensina isso a quem entra.

### Uma boa intenção que piora o resultado
A história parece exagerada, e há um experimento parecido. Anita Tucker e Sara Singer sortearam hospitais para um programa de 18 meses, com 56 áreas de trabalho, em que a alta gestão visitava a linha de frente, ouvia ideias e se comprometia com melhorias. Em média, o programa **piorou** o desempenho [@tucker2015].

O que separou as áreas que melhoraram incomoda esta aula. Priorizar os problemas de solução mais rápida andou junto com melhora, porque levou a mais ação, na interpretação das autoras. Priorizar os de maior valor não deu certo ali. E ajudou ter alguém da alta gestão com a responsabilidade de ver cada problema resolvido [@tucker2015]. Lemos o resumo. O sorteio foi do programa; a escolha de prioridades foi observada, e não sorteada.

Esta aula manda escolher o problema pelo impacto. O estudo sugere que, logo depois de pedir às pessoas que falem, a primeira coisa que elas medem é se falar adianta. As duas ideias cabem juntas, desde que se diga para que serve cada escolha.

### O que Nestor leva a Cecília
Ele poderia comemorar os 22 e guardar o que Jurema contou. Poderia corrigir o painel sem explicar, e deixar a diretora descobrir na reunião. Escolhe ligar para ela na véspera.

"A queda do gráfico não é melhora. As pessoas pararam de avisar, porque 26 queixas ficaram sem resposta. Isso tem conserto, e começa por três coisas pequenas."

Rubens, que cuida do contrato das maquininhas, discorda: "três coisinhas não resolvem. O problema é o equipamento, e a troca leva nove meses". Está certo sobre a causa. Se só as pequenas andarem, a rede vai passar um ano consertando rolo de papel.

Decidem por duas listas, cada uma com o seu dono.

- **Esta semana, para mostrar que falar adianta.** O rolo de papel certo em cada posto, a senha que expirava aos domingos, a mensagem da tela que mandava ligar para um número antigo. Dona: Cecília, que responde por posto, e por escrito.
- **O problema de fundo.** O travamento, com causa em investigação e troca prevista em contrato. Dono: Rubens. Os postos recebem a frase inteira: "a troca depende de contrato e não sai antes de outubro. Até lá, continuem abrindo chamado: é a contagem que sustenta a compra".

As outras 22 queixas ganharam resposta também, e muitas foram "não vamos fazer, e por este motivo".

**O preço da escolha.** Os chamados subiram para 47 no mês seguinte, e o conselho perguntou por que a operação piorou. Cecília precisou explicar um gráfico que subia porque as pessoas tinham voltado a confiar. Rubens continua achando que se perdeu uma semana com rolo de papel.

::: exercicio Melhora ou silêncio?
Os registros de um problema caíram pela metade depois de uma campanha. Escreva três sinais que ajudariam a separar melhora de silêncio, a pergunta que faria a quem está na ponta e a resposta honesta a uma queixa que não será atendida.
:::
::: solucao
Sinais: tempo parado medido pela máquina, e não por quem liga; compra de peças ou uso do contorno; se a queda foi igual em lugares com e sem visita. Pergunta: "da última vez que travou, o que você fez?". Resposta: "Lemos o seu pedido de trocar a cobertura. Não faremos neste ano, porque a verba foi para a bomba 3. Voltamos a olhar em março. Se virar risco para alguém, ligue neste número hoje mesmo".

**Correção, de 0 a 5.** Usa um sinal que não depende de alguém avisar (1). Compara lugares ou períodos (1). Pergunta pelo último caso concreto (1). O "não" traz motivo e data (1). Deixa aberta a porta para o que põe alguém em perigo (1).
:::

**Um degrau acima.** Quem é principal desconfia de toda curva de incidentes que cai sem um conserto ao lado. Uma diretora calcula, antes de visitar, quantas queixas consegue responder, e ouve nessa medida. Cecília não errou por ir. Ela saiu de quatro postos com 31 dívidas no nome dela, e quem pagou os juros foi Jurema, com o cabo na mão.

## Um caso contado como vitória, lido duas vezes
O relato mais detalhado de sucesso que encontramos vem da própria empresa que o conta. No fim de 2008, os cerca de 100 mil computadores da Intel travavam com tela azul 5.500 vezes por semana. A equipe recolheu os registros de travamento, juntou-os por causa e tratou uma de cada vez. Um único componente respondia por 10% dos casos. O conserto foi instalado só em quem tinha sofrido a falha, e uma semana depois mediram de novo. No terceiro trimestre de 2009, a queda era de 55% [@intel2009, p. 2 e 5].

**A primeira leitura** é favorável, e merece ser. Ele fez quase tudo o que esta aula pede: contou o que não era relatado, juntou por impressão digital do defeito em vez de pela fala de quem liga, escolheu por impacto e conferiu depois.

**A segunda leitura** olha o ponto de partida. O texto diz que o número tinha **disparado** até 5.500 [@intel2009, p. 5]. Quem começa a medir no pior momento vê melhora mesmo sem fazer nada, como mostra [aula:retro]. Não há grupo de comparação, nem a série dos anos anteriores. E a empresa aproveita o relato para recomendar, no resumo, um produto seu. Os autores trabalham ali.

As duas leituras convivem. A queda de um componente específico, medida uma semana depois do conserto, é evidência boa. A queda geral de 55% mistura o conserto com a volta ao normal. Ao contar o seu caso, escolha a primeira forma: um defeito, antes e depois, com o que mais mudou no período.

## A reunião existe porque as outras empresas têm
A tese de doutorado de Clare Patterson, na Universidade de Kent, faz uma pergunta que os manuais pulam: por que todas as organizações estudadas revisam incidentes de um jeito tão parecido? A resposta dela usa a sociologia das instituições. As práticas se espalham por pressão de regulador, de auditoria e de imitação. Todas as organizações faziam a revisão, e nenhuma a tinha desenhado de propósito para aprender [@patterson2025, resumo].

O teste para a sua equipe é curto. Pegue a última revisão e procure a decisão que mudou por causa dela. Se não houver, a reunião cumpriu outra função: mostrar que foi feita. Isso pode ter valor diante de um auditor. Chame pelo nome e gaste nela o tempo que uma formalidade merece.

## A aviação brasileira separou por lei a causa da culpa
O caso do Horizon deixou uma pergunta sem resposta: como manter honesto um registro que pode virar prova contra quem o escreve? A aviação brasileira tem uma resposta em lei. Desde 2014, o Código Brasileiro de Aeronáutica diz que a investigação de acidentes e incidentes tem por **objetivo único** a prevenção de outros. As análises e conclusões dela não servem como prova em processo judicial ou administrativo. E a informação prestada é espontânea, com garantia legal de uso só para prevenir [@lei12970, arts. 86-A e 88-I].

A separação não perdoa crime. Se aparecer ato ilícito intencional, a autoridade comunica à polícia e pode até parar a investigação. A apuração de responsabilidade corre em outro lugar, com as próprias provas.

Uma empresa não pode escrever uma lei para si. Pode copiar o desenho: quem investiga a causa não é quem avalia desempenho, e o relatório de um não é anexado ao processo do outro. E precisa ser honesta sobre o limite. Sem lei que a sustente, a promessa "isto nunca será usado contra você" não está nas mãos de quem conduz a reunião. Prometa o que controla.

## No Brasil, a causa é obrigação para quem o Banco Central supervisiona
Para bancos e outras instituições autorizadas, estudar a causa não é só boa prática. A Resolução CMN nº 4.893, de 2021, exige que a política de segurança cibernética inclua o registro, a **análise da causa e do impacto** e o controle dos efeitos dos incidentes relevantes. O § 4º do mesmo artigo estende isso às informações recebidas de empresas prestadoras de serviços. E o art. 22 manda desenvolver iniciativas para compartilhar informações sobre esses incidentes com outras instituições [@cmn4893, arts. 3º e 22]. Lemos o texto atualizado, com mudanças de dezembro de 2025, em 28 de dezembro de 2026. Instituições de pagamento seguem norma própria do Banco Central.

Duas cautelas. A norma trata de incidentes **relevantes** no ambiente cibernético, e a instituição define os critérios. A recarga da nossa história, que cai por 40 minutos, pode ficar abaixo da linha três vezes seguidas. Nada na regra lida obriga a somá-las. A soma continua sendo trabalho de Keila. E isto é leitura de aula, e não parecer: quem responde pela aplicação é a área jurídica e de conformidade.

A leitura do contrato com o fornecedor merece uma linha a mais. Se a causa mora na casa de outra empresa, você depende do que ela contar. Peça no contrato o registro de erros conhecidos do serviço que você usa. O caso britânico mostra quanto custa pedir depois.

## Quando não abrir um problema
- **A falha não volta e não pode ferir ninguém.** Um relato curto resolve.
- **O sistema sai do ar em dois meses.** Aceite, escreva a data e cobre a data.
- **Já se sabe a causa e o conserto está na fila.** É erro conhecido. Investigar de novo é adiar.
- **A causa é uma decisão que ninguém quer nomear.** Se a recarga cai porque o contrato cobre metade da carga, o problema tem dono na diretoria, e não em Ivo. Leve a conta, e não uma investigação.
- **Há mais problemas abertos do que gente.** Feche a porta de entrada antes. Dez investigações com uma pessoa são zero investigação; a razão está em [aula:wip].

# agora
## Exercícios, do monte à banca
::: exercicio 1. Que registro é este?
Classifique cada frase como incidente, problema, contorno ou erro conhecido. (a) "O elevador parou das 8h às 8h20." (b) "Se travar, desligue da tomada e espere um minuto." (c) "A porta trava quando chove porque a madeira incha; a troca está orçada para março." (d) "Por que o elevador para sempre às segundas?"
:::
::: solucao
(a) Incidente: tem começo e fim. (b) Contorno: devolve o uso sem tocar na causa. (c) Erro conhecido: a causa está dita, e há uma decisão com data. (d) Problema: é uma pergunta sobre o que liga várias paradas.

O teste que resolve os casos duvidosos: pergunte **quando termina**. O incidente termina quando volta a funcionar. O problema, quando a pergunta tem resposta conferida. O erro conhecido, quando a troca de março for feita ou quando alguém desistir dela por escrito.
:::

::: exercicio 2. Na terceira ou na sexta?
Uma escola perde a chamada eletrônica de vez em quando. Cada queda custa 4 horas de trabalho da secretaria. Investigar e consertar custaria 22 horas. (a) Em que queda a regra manda investigar? (b) Se a escola seguir a regra e a falha viesse a ocorrer exatamente esse número de vezes, quanto gastou a mais que o melhor caminho? (c) A secretária avisa que, nesses dias, também liga para 30 famílias, o que custa mais 7 horas. O que muda?
:::
::: solucao
(a) $k$ é o menor inteiro com $4k \ge 22$: $k = 6$. (b) Gastou $6 \times 4 + 22 = 46$ horas. Sabendo que seriam seis, o melhor seria $\min(24,\ 26) = 24$. A razão é $46/24 \approx 1{,}92$, dentro do limite de 2. (c) O custo por queda é 11. Agora $k = 2$. Quatro quedas de diferença, por causa de um trabalho que ninguém tinha anotado.

A letra (c) é o ponto do exercício. A regra é boa, e o erro mora no $b$.
:::

::: exercicio 3. O padeiro e os dias calmos
Uma padaria perde a fornada quando falta energia de madrugada. Isso aconteceu em 4 fins de semana seguidos de festa na rua, e em nenhum outro dia. O padeiro trocou o disjuntor. Passaram 18 dias sem festa e sem falha. Depois veio uma festa, e nada falhou. (a) Quanto valem os 18 dias? (b) Quanto vale a festa calma? Trate o primeiro dos quatro fins de semana como o que abriu o registro. (c) O padeiro acreditava em 60% que a troca resolveria. Em quanto deve acreditar agora?
:::
::: solucao
(a) Nada, se a falha só pode ocorrer em festa: não houve oportunidade. (b) Aqui $s = 3$ e $n = 1$. A chance de um silêncio enganoso é $1/\binom{5}{1} = 0{,}20$. (c) A chance de o defeito estar vivo era 0,40. Depois da festa calma, $0{,}40 \times 0{,}20 = 0{,}08$, contra $0{,}60 \times 1 = 0{,}60$ de estar consertado. A crença no conserto sobe para $0{,}60/0{,}68 \approx 88\%$.

O modelo supõe que as festas se parecem. Se a festa calma foi menor, com menos barracas ligadas, a oportunidade foi menor, e 88% é demais.
:::

::: exercicio 4. A rede é culpada ou estava por perto?
Em 24 dias, a rede caiu em 8, e em 3 deles a recarga falhou. Nos outros 16 dias, falhou 1 vez. Ivo comemora: 37,5% contra 6,25%. Dora separa os dias. Em 8 deles havia pagamento: a rede caiu em 6, com 3 falhas, e ficou de pé em 2, com 1 falha. Nos 16 dias comuns, a rede caiu em 2 e ficou de pé em 14, sem nenhuma falha. (a) Refaça a comparação dentro de cada grupo. (b) O que explica o número de Ivo? (c) Que teste separaria as duas hipóteses?
:::
::: solucao
(a) Em dia de pagamento: $3/6 = 50\%$ com queda e $1/2 = 50\%$ sem. Em dia comum: $0/2$ e $0/14$, zero nos dois. Dentro de cada grupo, a rede não faz diferença. (b) O pagamento aumenta a carga, e a carga derruba a rede **e** a recarga. As duas aparecem juntas porque têm a mesma origem. (c) Cortar a rede em teste, com carga baixa: se a recarga aguenta, a rede sozinha não derruba o serviço. Depois, aplicar a carga do pagamento com a rede boa: se a recarga cai, o suspeito é a carga.

Uma cautela contra o entusiasmo de Dora: 2 dias de pagamento sem queda são quase nada. A tabela enfraquece a suspeita sobre a rede. Não a inocenta.
:::

::: exercicio 5. Demonstre que o silêncio rende cada vez menos
Seja $P(n) = 1/\binom{n+s+1}{n}$ a chance de $n$ ciclos calmos com o defeito vivo. (a) Mostre que $P(n+1)/P(n) = (n+1)/(n+s+2)$. (b) Conclua que cada ciclo calmo convence menos que o anterior, em proporção. (c) Compare com o caso em que $q$ é conhecido e explique a diferença em palavras.
:::
::: solucao
(a) Como $P(n) = \frac{(s+1)!\,n!}{(n+s+1)!}$, a razão é $\frac{(n+1)!}{n!} \cdot \frac{(n+s+1)!}{(n+s+2)!} = \frac{n+1}{n+s+2}$. (b) A razão é $1 - \frac{s+1}{n+s+2}$, que cresce com $n$ e se aproxima de 1. O primeiro ciclo multiplica a dúvida por $1/(s+2)$; o décimo, por muito menos corte. (c) Com $q$ conhecido, cada ciclo multiplica por $1-q$, sempre igual. Com $q$ desconhecido, o silêncio traz duas notícias ao mesmo tempo: talvez esteja consertado, ou talvez o defeito seja mais raro do que parecia. A segunda notícia atrapalha a primeira, e atrapalha mais a cada ciclo.

Critério de correção: a letra (c) vale tanto quanto as contas. Quem escreve "é a fórmula" não entendeu.
:::

::: exercicio 6. Piorou mesmo?
Uma impressora de crachás falhou nos dias 8, 20, 29, 52, 70 e 81 de um período de 90 dias. A gerente diz que "está cada vez pior" e quer trocá-la. (a) Calcule $z$. (b) O que você responde à gerente? (c) No dia 40, a portaria passou a atender dois prédios. Isso muda a sua resposta?
:::
::: solucao
(a) A média é $260/6 \approx 43{,}3$. Com o meio em 45 e o desvio típico de 10,6, $z \approx -0{,}16$. (b) Não há sinal de piora: as falhas estão espalhadas. A lembrança das últimas duas pesa mais porque são recentes. A troca pode até valer a pena, por outro motivo: seis falhas em três meses talvez já custem mais que uma impressora nova. Faça a conta das somas, e não a da tendência. (c) Muda, e a favor da máquina. Com dois prédios, ela imprime mais. Falhar no mesmo ritmo com mais uso significa falhar **menos** por crachá.
:::

## Um pedido ao fornecedor que recebe resposta
Metade dos problemas termina na porta de outra empresa. "Favor verificar com urgência" volta com "não encontramos falha". Este pedido foi escrito para a recarga e pode ser adaptado.

::: exemplo Mensagem à operadora do serviço de crédito
**Assunto:** três paradas com o mesmo sintoma; precisamos de três respostas até quinta-feira.

O serviço de recarga parou nos dias 3, 11 e 24, sempre entre 9h e 11h. O sintoma é a confirmação que não chega, com o erro 504. Reiniciar o nosso lado devolve o serviço. Anexamos os horários exatos e o estado guardado na terceira vez.

Pedimos: (1) o seu registro tem falha conhecida com esse sintoma? Se tiver, qual o contorno e a data prevista do conserto? (2) O que mudou do seu lado nesses três dias? (3) Podemos repetir a carga das 10h no seu ambiente de teste? Sugerimos quarta-feira.

Se a resposta à primeira pergunta for "não", pedimos que diga onde procuraram e em que período.

**Dono do nosso lado:** Ivo. Ele tem os registros e pode entrar em uma chamada hoje.
:::

A última pergunta do pedido é a mais importante. "Não encontramos" pode querer dizer que procuraram e não há, ou que ninguém procurou. No Horizon, a segunda coisa foi dita com as palavras da primeira.

## Um caso de qualificação: o laboratório que não quer parar
::: exercicio 7. Três propostas e uma semana
Um laboratório público fictício libera resultados de exames por um sistema. Em seis meses, o envio travou sete vezes, sempre resolvido com reinício em cerca de 25 minutos. Os fatos:

- Cinco das sete travadas foram em segundas-feiras. O volume de segunda é o dobro.
- O sistema é reiniciado todo domingo à noite. As duas travadas fora da segunda vieram em semanas de feriado, sem o reinício do domingo.
- Em uma delas, um resultado urgente atrasou 25 minutos. Ninguém se feriu.
- A fornecedora diz que a versão nova "melhora a estabilidade" e pede uma parada de quatro horas.
- A equipe tem 30 horas neste mês. A diretora quer uma resposta na sexta-feira.

Há três propostas: instalar a versão nova; reiniciar todas as noites; investigar por duas semanas. Escreva uma recomendação de uma página. Diga que hipótese cada proposta supõe, que dado falta e quando você encerraria o problema.
:::
::: solucao Uma resposta defensável, comentada
**As hipóteses.** O volume dobrado sugere defeito provocado por carga. As duas travadas em semanas sem reinício sugerem defeito que envelhece. Elas brigam: se fosse só envelhecimento, a segunda, logo depois do reinício, seria o dia mais seguro. Logo, ou são dois defeitos com o mesmo sintoma, ou é um só em que carga e tempo se somam.

**O que cada proposta supõe.** Reiniciar todas as noites supõe envelhecimento, e não ajuda na segunda-feira, que já começa reiniciada. A versão nova supõe que a fornecedora conhece o defeito, e a frase dela não diz isso. Investigar supõe que duas semanas bastam para ver uma falha que veio sete vezes em 26 semanas, cerca de uma a cada quatro.

**Recomendação.** (1) Hoje: escrever o contorno com o passo de guardar o estado antes do reinício e uma regra para exames urgentes, por telefone, durante a parada. O caso do resultado atrasado muda a conta: o próximo pode ser pior. (2) Esta semana: perguntar à fornecedora qual defeito a versão conserta, com que sintoma, e pedir a lista de erros conhecidos. (3) Em teste: aplicar a carga de duas segundas, com o sistema recém-ligado e com ele ligado há dez dias. São quatro ensaios que separam as hipóteses sem esperar o calendário. (4) A versão nova entra depois, no ambiente de teste, e precisa passar no ensaio que derrubou a antiga.

**Quando encerrar.** Quando o ensaio que derrubava parar de derrubar e passarem segundas suficientes. Se a chance de travar em uma segunda era cerca de $5/26 \approx 19\%$, dez segundas calmas ainda aconteceriam em $0{,}81^{10} \approx 12\%$ das vezes com o defeito vivo. O calendário, sozinho, pede uns quatro meses. Por isso o ensaio.

**Outra resposta defensável** instala a versão nova já, se a fornecedora mostrar que o sintoma é o mesmo e se houver volta pronta. É melhor quando a equipe não tem ambiente de teste.

**Critérios de correção.** Nota a perceber que as segundas contradizem o envelhecimento puro (3 pontos); a proteger o exame urgente antes de investigar (2); a pedir prova à fornecedora (2); a definir o encerramento por oportunidade, e não por dias (2); a dizer o que faria mudar de ideia (1). Perde quem escolhe uma causa sem dizer o que não combina com ela.
:::

## Para segunda-feira: quarenta minutos com os últimos registros
1. **Dez minutos.** Imprima ou liste os incidentes de 90 dias. Só título, data, minutos.
2. **Dez minutos.** Empilhem por sintoma. Depois releiam procurando o mesmo contorno.
3. **Cinco minutos.** Para os três maiores montes, escrevam vezes, maior parada e total. Perguntem quem estava do outro lado.
4. **Dez minutos.** Escolham **um**. Deem nome, dono e a próxima pergunta. Os outros ganham contorno escrito.
5. **Cinco minutos.** Escrevam como saberão que acabou: qual é a oportunidade da falha, e quantas precisam passar.

Três frases ajudam na reunião. "O serviço voltou; o que ainda não sabemos?" "Quando essa falha poderia ter acontecido e não aconteceu?" "Quem está reiniciando isso, e quantas horas por mês?"

## Um projeto de pesquisa que cabe em um semestre
**Pergunta:** guardar o estado antes do reinício aumenta a parte dos problemas que chega a uma causa conferida?

**Método:** escolha dois serviços parecidos da mesma organização, com falhas repetidas. Um passa a guardar o estado, o outro começa dois meses depois. O começo em datas diferentes ajuda a separar a mudança de uma melhora geral. Defina antes o que é "causa conferida": a falha foi provocada em teste e deixou de ocorrer depois da mudança.

**Dado:** registros de seis meses, tempo extra de parada por reinício e número de problemas concluídos.

**Ameaças à validade:** poucos eventos, e o acaso manda. Quem sabe que está sendo observado investiga mais. O serviço escolhido pode ter defeito sólido, em que a armadilha não ajuda. Classifique o tipo de defeito sem saber em que grupo ele está.

**Ética:** o estado guardado pode conter dados pessoais. Combine o que é apagado e em quantos dias, e não publique o desempenho de ninguém.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Situação |
|---|---|
| Período sem oportunidade não prova conserto | Provado nesta aula |
| Investigar quando os contornos somam o custo da investigação gasta no máximo o dobro | Provado, se a investigação resolve e toda volta custa igual |
| Quem está na ponta conserta e segue, sem avisar | Observado em 26 enfermeiras; citado em outros setores por analogia |
| Muitas falhas de programa somem ao tentar de novo | Medido em casos particulares, desde 1985 |
| A maioria dos incidentes graves termina sem conserto de código | Medido em um serviço de uma empresa |
| A falha que volta costuma voltar em semanas | Medido em um serviço, só entre as que voltaram no ano |
| Ter gestão de problemas reduz as falhas | Aposta razoável; nesta busca não encontramos comparação com e sem |

A última linha merece ser dita em voz alta em uma aula sobre o assunto. O que lemos de mais direto foram opiniões bem colhidas [@hsu2011], um caso brasileiro sem grupo de comparação [@carvalho2011] e entrevistas em que ninguém avaliava o próprio aprendizado [@patterson2024, p. 5]. A lógica é boa. A prova do efeito está por fazer.

## O que está em disputa hoje
::: debate Consertar a causa ou aprender a conviver?
**De um lado**, a tradição da ITIL, que a dissertação de Carvalho resume como erradicar a recorrência [@carvalho2011, p. 2]. Contorno é adiamento, e o fim natural é o conserto.

**Do outro**, a engenharia de sistemas tolerantes a falhas. Gray via a tolerância como o caminho principal, porque ninguém tiraria todos os defeitos de milhões de linhas [@gray1985, p. 10-11]. O programa detecta, recomeça, e a pessoa nem percebe.

As duas têm razão em terrenos diferentes. Conviver por desenho exige três coisas: a falha é percebida na hora, repetir não causa dano, e alguém conta quantas vezes acontece. O Horizon falhava nas três. Conviver por cansaço não é tolerância. É o mesmo desleixo com nome melhor.
:::

::: debate Uma máquina pode achar a causa?
Os modelos de linguagem leem mil registros em minutos, e juntar parecidos é o que fazem bem. Achar causa é outra coisa. No OpenRCA 2.0, com 500 falhas provocadas de propósito, 11 modelos acertaram o conjunto exato de causas em 20,7% dos casos, em média. Apontaram ao menos uma causa certa em 76,0%. Só em 61,5% a ligaram ao sintoma por um caminho verdadeiro [@fang2026]. É um trabalho de 2026 ainda em versão preliminar.

A distância entre os dois últimos números é a parte que interessa: respostas certas pelo motivo errado. Outro grupo examinou 1.675 execuções com cinco modelos e classificou as falhas em 12 tipos. As mais comuns, interpretar um dado que não existe e explorar pouco, apareceram em todos os modelos, e mudar o texto do pedido não resolveu [@kim2026].

O uso sensato hoje: a máquina sugere o monte e a lista de suspeitas, com o trecho do registro que a sustenta. A pessoa faz a coluna dos dias calmos e o teste. Se a sugestão entra no campo "causa" sem passar por isso, a empresa automatizou a resposta padrão que o Horizon dava à mão.
:::

## Problemas em aberto, e como investigar cada um
::: aberto Que aprendizado rende mais?
A revisão sistemática de Patterson, Nurse e Franqueira conclui que falta pesquisa para saber em quais práticas de aprendizado, e em que quantidade, vale investir [@patterson2023]. **Como investigar:** em uma organização com muitas equipes, sortear a ordem em que elas adotam a revisão conjunta de incidentes parecidos e comparar pessoas-minuto perdidas. **Dado:** registros de um ano. **Ameaça:** quem começa a revisar também passa a registrar mais, e a contagem sobe antes de cair. Meça minutos percebidos por quem usa, e não número de registros.
:::

::: aberto As lições são mesmo implantadas, e elas funcionam?
A tese de Patterson encontrou diferença entre setores: nos mais regulados, como energia e finanças, as ações eram acompanhadas por instâncias formais; nos outros, ficavam com quem as recebeu [@patterson2025, p. 145]. Ela pede estudos que meçam o efeito das recomendações [@patterson2025, p. 161]. **Como investigar:** sortear cem ações de relatórios de dois anos atrás e verificar no sistema se existem hoje e se foram testadas. **Ameaça:** ação fácil de verificar costuma ser ação fraca. Classifique a força antes, com a escada de [aula:retro].
:::

::: aberto Como avaliar uma explicação, e não só um acerto?
Os autores do OpenRCA 2.0 mostram que medir só a resposta final esconde diagnósticos sem fundamento [@fang2026]. O mesmo vale para gente. **Como investigar:** dar a mesma pasta de incidentes a várias equipes e comparar os caminhos, e não só a causa. **Ameaça:** em casos reais, ninguém sabe a resposta verdadeira. Use falhas provocadas, e diga que elas são mais limpas que a vida.
:::

## O que faria esta aula mudar de conselho
Se um estudo com sorteio mostrasse que equipes com registro de problema perdem tantos minutos quanto as outras, o conselho encolheria para "guarde o estado e escreva o contorno". Se a recorrência se concentrasse em causas fora do alcance da empresa, o esforço deveria ir para trocar de fornecedor ou tolerar a queda dele. E se abrir problema virasse meta, com prêmio por quantidade, seria melhor não ter o registro: ele se encheria de casos escolhidos por serem fáceis de fechar.

## Leve isto para segunda-feira
- **Quando alguém escrever "resolvido":** "o serviço ou a causa?".
- **Quando mostrarem só as falhas:** "e os dias em que a mesma coisa aconteceu e nada caiu?".
- **Quando quiserem encerrar:** "quantas oportunidades de falhar ela já teve?".
- **Quando decidirem conviver:** "quem reinicia, quantas horas por mês, e quem assina?".

A quarta pergunta é a que mais muda a conversa. Um contorno sem nome e sem custo é grátis para quem decide. Com nome e custo, ele volta a competir com o conserto.
