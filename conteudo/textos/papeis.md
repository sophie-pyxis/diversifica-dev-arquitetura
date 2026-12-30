# ideia
## Cargo, papel, pessoa e decisão são quatro coisas
A primeira passada separou papel de cargo. Para resolver uma confusão de verdade, faltam duas palavras. O **cargo** está no contrato e muda uma vez a cada tantos anos. A **pessoa** tem história, talento e dias ruins. O **papel** é o conjunto de decisões que os outros esperam que alguém tome. E a **decisão** é o acontecimento: hoje, às dez, o ingresso digital passou a ter este formato.

As quatro andam soltas. Uma pessoa tem um cargo e vários papéis. Um papel pode trocar de mãos em uma semana sem que nenhum contrato mude. E uma decisão pode ser tomada sem papel nenhum por trás, por quem estava na sala quando o prazo apertou.

::: definicao Papel, nesta aula
Um conjunto de **perguntas** que voltam sempre, com três coisas combinadas: quem responde por elas, quem precisa ser ouvido antes e até quando o combinado vale. O papel existe quando os outros sabem a quem perguntar. Se só a própria pessoa sabe, ele ainda é uma intenção.
:::

A definição é da aula. Ela escolhe a pergunta, e não a tarefa, por um motivo prático: tarefas se dividem e mudam de nome a cada ferramenta nova. "O que vale mais agora?" existia antes do primeiro computador.

A última frase da definição é a que mais falha. Quando auditores perguntaram a funcionários do governo dos Estados Unidos quem liderava a construção do HealthCare.gov, vários citaram cargos que estavam **vagos**. Perguntados sobre que divisão liderava, apontaram **quatro divisões diferentes** [@oig2016, p. 10]. Havia gente, organograma e reuniões. O papel não existia, porque ninguém de fora sabia a quem perguntar. O caso volta inteiro em "Quebre de propósito".

## Por que quatro perguntas, e por que estas
Dá para dividir as decisões de um time de muitas formas. Estas quatro foram escolhidas porque diferem em três coisas que decidem quem deve responder: o **horizonte**, a **informação** que pesa mais e **quem sente** o erro.

| Pergunta | Horizonte | A informação que pesa | Quem sente primeiro |
|---|---|---|---|
| O que vale mais agora? (produto) | A vida do produto | O que as pessoas precisam e o negócio sustenta | Quem usa e quem paga a conta |
| Até quando, com que dinheiro? (projeto) | Do começo ao fim de um esforço | Custos, dependências, compromissos | Quem prometeu e quem espera |
| Como fazer dentro do time? (técnica) | Dias a meses | O sistema, a equipe, o que já foi tentado | O próprio time |
| O que cruza times ou custa caro desfazer? (arquitetura) | Anos | As ligações entre sistemas e o preço de voltar | Outros times, no futuro |

A ideia de que a decisão deve morar perto da informação é antiga na economia, e [aula:delegar] conta de onde ela veio. O que a tabela acrescenta é que a informação de cada pergunta mora em **lugares diferentes**. A pessoa que ouve quem usa não é a que conhece o custo de trocar o banco de dados. Por isso uma só cabeça raramente responde bem às quatro, por mais brilhante que seja.

A coluna do meio também explica os conflitos. Barney e colegas, resumidos na dissertação de Janina Paasila, observaram que gerentes de produto puxam para a perspectiva do negócio, desenvolvedores para a do produto e gerentes de projeto para a do projeto, o que pode desalinhar as decisões [@paasila2024, p. 26]. Ninguém ali está de má vontade. Cada pessoa defende o que consegue ver.

## Quem decide é uma pergunta; em que etapa é outra
Duas pessoas podem brigar por uma decisão e ter razão as duas, porque falam de etapas distintas. Em 1983, Eugene Fama e Michael Jensen dividiram qualquer decisão em quatro etapas: **iniciar**, que é propor; **ratificar**, que é escolher entre as propostas; **implementar**; e **monitorar**. Chamaram a primeira e a terceira de gestão da decisão, a segunda e a quarta de controle [@famajensen1983, p. 4]. A hipótese deles é que, quando quem decide não é quem arca com as consequências, as organizações separam a gestão do controle.

Cruze as duas ideias e a briga do ingresso se resolve no papel:

| | Propõe | Escolhe | Faz | Confere depois |
|---|---|---|---|---|
| Ordem dos pedidos | Qualquer pessoa | Produto | Time | Produto, com quem usa |
| Formato do ingresso | Técnica | Arquitetura | Time | Portaria e arquitetura |
| Data da troca | Projeto | Projeto, com a diretoria | Time | Projeto |
| Biblioteca de datas | Técnica | Técnica | Técnica | Colega que revisa |

Rui não perdeu a decisão do formato. Ele continua propondo e fazendo, que é a maior parte do trabalho. Muita disputa sobre "quem manda" acaba quando se descobre que uma pessoa quer ser **ouvida** e a outra quer **escolher**. Como pôr isso em uma tabela que funcione é o assunto de [aula:raciprojeto] e, para decisões de tecnologia, de [aula:quemdecide].

## A divisão em papéis nasceu para resolver um problema, e trouxe outro
No começo dos anos 1970, a IBM experimentou um jeito novo de organizar um time de programação. A inspiração era a equipe cirúrgica: uma pessoa programadora-chefe faz a parte crítica, e especialistas a ajudam. O núcleo tinha três papéis: a chefe, uma programadora reserva do mesmo nível e uma bibliotecária de programas. O relato publicado pela empresa conta que a produtividade melhorou e que os testes de aceitação saíram quase sem erros, em um projeto de 132 meses de trabalho somados [@baker1972, p. 7]. Quem conta é quem propôs a ideia, então leia como relato de caso.

Dois detalhes desse texto antigo são modernos. O primeiro é que havia **também** uma pessoa gerente do projeto, ao lado da chefe técnica. O relato diz que a dupla não gerou problema com quem usava o sistema, porque todos entendiam a responsabilidade de cada uma [@baker1972, p. 8]. A separação entre "como fazer" e "até quando, com que dinheiro" já estava lá, com a condição que a faz funcionar: os outros sabem a quem perguntar.

O segundo é a figura da bibliotecária. O texto registra que o trabalho não pedia uma técnica e que o combinaram com o de secretaria. Repare no que a divisão faz com o prestígio. A cirurgiã aparece na história; quem mantinha tudo em ordem virou função de apoio. **Toda divisão de papéis distribui decisões e também distribui reconhecimento**, e as duas distribuições costumam ser desenhadas pelas mesmas mãos.

O ágil reagiu a esse modelo por dentro. Em vez de uma chefe, um time sem títulos internos, que decide junto como fazer. O problema que voltou pela janela é o desta aula: quando ninguém tem título, quem responde pelas perguntas que o time não consegue responder sozinho?

## Produto: o papel mais estudado e o menos uniforme
O Guia do Scrum é curto e firme. O Product Owner é uma pessoa, e não um comitê. Responde por maximizar o valor do que o time produz e pela ordem do Product Backlog. Pode passar o trabalho a outras pessoas e continua respondendo por ele. E, para funcionar, a organização inteira precisa respeitar as decisões dele [@guia2020].

O que se encontra em campo varia bastante. Bass e colegas ouviram 55 profissionais de 10 empresas e listaram doze atividades de Product Owners, das quais oito apareciam em todos os casos [@bass2018]. Unger-Windeler e Klünder perguntaram a dez Product Owners de uma empresa de equipamentos de petróleo o que faziam. Nove se descreveram como intermediários entre todas as partes. Decisões técnicas quase não apareciam, o que as autoras acharam marcante [@ungerwindeler2018, p. 5-6].

O Brasil tem um estudo sobre a fronteira exata desta aula. Lucas Abreu, na Universidade Federal do Maranhão, juntou uma revisão da literatura com entrevistas e questionários para separar gerente de produto, dono do produto e gerente de projeto. Três achados interessam aqui. A sobreposição existe na literatura e na fala das pessoas. Cinco responsabilidades aparecem ligadas aos **três** papéis: prazos, orçamento, visão do produto, decisões e entender a dor de quem usa. E participantes dizem que as próprias empresas não entendem bem as diferenças [@abreu2025, p. 91-93].

Leia o segundo achado com atenção, porque ele corrige uma expectativa. **Ter três nomes não produz três territórios.** As cinco responsabilidades comuns são exatamente aquelas em que duas pessoas vão dizer "eu decidi". O nome do cargo não resolve. A pergunta, com uma pessoa ao lado, resolve. A diferença fina entre dono do produto e gerente de produto, com o dono do dado como terceiro, é de [aula:donosdados3].

## Projeto: a pergunta que o Scrum não responde
O guia não menciona gerente de projeto, orçamento nem contrato. Muitos times concluem que a pergunta deixou de existir. Ela só ficou sem dono.

Yogeshwar Shastri, Rashina Hoda e Robert Amor estudaram o descompasso. Na teoria, times ágeis não teriam gerentes de projeto; na prática, eles continuam lá, e o estudo descreve o que fazem: facilitar, orientar, negociar, coordenar e proteger. Descreve também três jeitos de fazer isso, do mais rígido ao mais brando [@shastri2021]. A pergunta segue viva porque continuam existindo contratos com data, orçamentos aprovados por ano e outros times que esperam.

O papel de projeto tem uma marca que os outros não têm: ele **acaba**. A dissertação maranhense observa que o projeto cobre uma parte do ciclo de vida, e o gerente de produto segue depois que ele termina [@abreu2025, p. 108]. Isso explica um acidente comum. Quando o projeto acaba e ninguém disse quem fica com cada decisão, o produto herda sistemas sem quem responda por eles. A pergunta do último dia de um projeto é "que decisões ainda vão aparecer, e para quem?".

## Técnica e arquitetura: mesma formação, alcances diferentes
As duas perguntas técnicas são feitas por pessoas parecidas, e por isso se confundem. O que as separa é o alcance. Se só o time sente e dá para voltar atrás na próxima semana, é técnica. Se outro time sente, ou se voltar custa meses, é de arquitetura. O critério fino, com a conta, está em [aula:decisao].

A pesquisa mostra que a segunda pergunta é respondida quase sempre por gente **sem** o cargo. Borowa, Nowak e Nowak perguntaram a 54 profissionais, a maioria da Polônia e de outros países europeus, quem toma decisões de arquitetura. Dezesseis disseram ter uma pessoa arquiteta formal no time. Vinte e um disseram que uma pessoa arquiteta participa com frequência das decisões [@borowa2026arq, p. 8]. A conta não fecha, e a explicação do estudo é boa: existem **arquitetas e arquitetos informais**, reconhecidos por colegas e invisíveis no organograma. A palavra final costuma ficar com pessoas desenvolvedoras seniores, especialistas no assunto e líderes técnicas.

Um detalhe do estudo descreve melhor um papel do que muita definição. Uma pessoa entrevistada conta que se assume o papel durante o desenho do sistema e, quando ele acaba, volta-se a ser uma pessoa desenvolvedora comum [@borowa2026arq, p. 11]. É um chapéu, com hora de pôr e de tirar.

O título engana também de uma empresa para outra. Mayara Figueiredo e colegas entrevistaram 22 pessoas de nove empresas no Brasil. Em cinco delas, quem tinha o título de arquitetura de software fazia o trabalho que o estudo classifica como arquitetura de soluções. Em duas dessas cinco, o mesmo título cobria ainda quem ficava perto do código [@figueiredo2014, p. 1240]. Outra pesquisa, com 105 profissionais, mostra o avesso: 59% disseram que a empresa não tem ninguém contratado como arquiteta ou arquiteto de software, e 68%, que alguém sem o título faz o trabalho [@gracianoneto2025, p. 5].

Por isso, quando Íris chega à rede de cinemas com o mesmo título de Nara, a primeira conversa não é sobre o título. "Me conta a sua última terça-feira", pede Nara. Íris passou a manhã com quem escreve o aplicativo e a tarde testando uma ideia. A terça de Nara foi quase toda fora do time: a portaria, o fornecedor do leitor, a diretoria. São dois trabalhos com um nome só. Elas escrevem duas linhas e mandam ao time: "o que fica dentro do aplicativo, fale com Íris; o que a portaria e o fornecedor também sentem, fale com Nara". O nome no crachá continua igual. O que cada uma faz passou a ser sabido por quem precisa perguntar. A aula [aula:arqpapeis] mostra cinco desses dias lado a lado.

## Cinco vizinhos que parecem papel
| Palavra | O que descreve | Como se confunde com papel |
|---|---|---|
| Cargo | A posição no contrato e a faixa de salário | "Sou arquiteta, então decido" |
| Especialidade | O que a pessoa sabe fazer melhor | "Entendo mais de banco, então a escolha é minha" |
| Hierarquia | Quem avalia e pode desfazer | "Minha chefe opinou, então está decidido" |
| Letra em uma tabela | A relação com **uma** decisão | "Tenho o R em tudo" |
| Dono de um sistema | Quem cuida dele no dia a dia | "O sistema é meu, então a data também" |

A segunda linha engana mais gente boa do que as outras. Saber mais dá o direito de ser ouvida com atenção, e não o de escolher. A pessoa que mais entende de banco de dados pode não saber que a empresa vai encerrar aquele produto em março. Conhecimento qualifica a **proposta**. A escolha pede também a visão de quem sente a consequência.

A terceira linha é um problema de poder, e merece honestidade. Se a diretoria pode desfazer qualquer decisão a qualquer hora, o papel é um empréstimo. Emprestar é legítimo; esconder que é empréstimo, não. Combine quais decisões podem ser desfeitas por cima, por quem e com que aviso.

## Alguns papéis não respondem a nenhuma das quatro
Se papel é decisão, onde ficam a Scrum Master, a pessoa que traduz o jargão, a que acalma o cliente? Rashina Hoda acompanhou 58 profissionais de 23 organizações na Nova Zelândia e na Índia, na tese de doutorado que defendeu em Wellington. Encontrou seis papéis **informais** que fazem um time conseguir se organizar sozinho: quem orienta, quem coordena com o cliente, quem traduz entre a linguagem técnica e a do negócio, quem defende o time diante da direção, quem convence clientes e quem identifica gente que ameaça o funcionamento do grupo. São implícitos, passageiros e espontâneos [@hoda2011, p. 64].

Eles não competem com as quatro perguntas. São o que permite que elas sejam feitas. A pessoa que traduz evita que produto e técnica decidam coisas diferentes com a mesma palavra. Uma organização que só desenha os papéis de decisão costuma descobrir os outros quando alguém sai de férias e nada mais anda.

Daí o cuidado com o vocabulário. Dizer que um papel "não decide nada" não o diminui. As quatro perguntas servem para tirar decisões do escuro, e não para medir a importância das pessoas.

# imagine
## O palco acerta na divisão e esconde como ela se mantém viva
O teatro acerta em separar perguntas, e não talentos. A diretora pode entender de luz melhor do que a iluminadora e, ainda assim, a decisão sobre o refletor é da iluminadora. Acerta também em mostrar que o grupo pequeno acumula papéis sem drama.

O que a analogia esconde é o trabalho diário de manter a divisão. Beth Bechky estudou sets de filmagem, onde dezenas de pessoas que mal se conhecem trabalham juntas por poucas semanas. A explicação habitual seria que os papéis já vêm prontos do ofício. Ela viu que isso é metade da história. Os papéis são **ensinados e negociados no local**, por três práticas miúdas: agradecer com entusiasmo, repreender com educação e fazer piada sobre o próprio papel [@bechky2006].

Pense no que cada uma ensina. "Obrigada por ter trazido isso para mim antes de mexer" diz de quem é a decisão, sem documento nenhum. "Da próxima vez, fala com a Nara primeiro" corrige a fronteira sem humilhar. E a piada permite dizer em voz alta que a diretora anda decidindo o cenário.

A analogia engana em mais um ponto. A peça estreia e sai de cartaz: tem a forma de um projeto. O produto continua, e é justamente depois da estreia que se descobre quais perguntas ficaram sem dono.

# preveja
## Adivinhamos quem decide pelo cargo, e erramos com frequência
Diante das quatro decisões do cinema, quase todo mundo procura primeiro o **título** da pessoa. O atalho falha de um jeito medido.

Janina Paasila entrevistou dez gerentes de produto de empresas de vários setores, para a dissertação que defendeu na Universidade Aalto, na Finlândia. Pelo título, são as pessoas que decidem o produto. Cinco das dez disseram que **não** participam das decisões sobre a visão dele [@paasila2024, p. 41]. Uma contou que passa os dias em reunião, mas que a palavra final é da dona do negócio, de quem precisa de um carimbo para seguir [@paasila2024, p. 39].

O estudo registra ainda um jogo que vale reconhecer. Três pessoas admitem dar às partes interessadas só a **impressão** de negociar, quando a decisão já está tomada. Ao menos uma delas é, em outras decisões, o alvo do mesmo teatro [@paasila2024, p. 39]. Perguntar "quem decide?" em voz alta estraga a peça, e é por isso que a pergunta incomoda.

A previsão melhora com uma troca simples. Em vez de "qual é o cargo dela?", pergunte: **na última vez em que esta decisão foi tomada, quem mudou de ideia, e por causa de quem?** O passado recente diz mais do que o organograma.

## Supomos que quem tem a palavra final é quem mais decide
Outra previsão que falha é a de que a experiência concentra as decisões. No estudo de Borowa e colegas, as pessoas com mais de dez anos de carreira disseram ter a palavra final em decisões de arquitetura **mais** vezes do que participam delas. Quem está no meio da carreira participa mais: perto de 40% decidem com frequência ou sempre [@borowa2026arq, p. 7]. Uma pessoa entrevistada explica que as seniores delegam porque estão ocupadas, e que algumas têm hoje uma função quase de representação [@borowa2026arq, p. 11].

Na outra ponta, 26% das pessoas juniores nunca participam. Uma das razões contadas é medo: quem chegou há pouco fica nervosa para propor um desenho. O dado muda a pergunta de quem lidera. Além de "quem decide?", vale perguntar "quem teria uma informação útil e não vai falar?". Um papel claro ajuda aqui de um modo pouco lembrado. Ele diz à pessoa júnior em que decisões a opinião dela é **esperada**, e tira dela o peso de adivinhar se pode falar.

## "Com duas pessoas ao menos está coberto" é o erro oposto
Muita gente acha a decisão com duas pessoas menos grave do que a decisão sem ninguém. O raciocínio é o do cinto e suspensório. Ele funciona para **conferir** e falha para **escolher**.

Quando duas pessoas conferem, a segunda pega o que escapou da primeira. Quando duas pessoas escolhem, o time recebe duas respostas, e cada parte constrói sobre uma. O aplicativo lê o formato de Rui, a portaria lê o de Nara, e o defeito aparece na noite de estreia. Enquanto isso, as duas pessoas se sentem responsáveis e nenhuma vê problema.

A decisão sem ninguém tem outra dinâmica: o silêncio. Cada pessoa supõe que outra cuida. Por que a chance de alguém agir pode **cair** quando mais gente percebe o problema é uma história com nome e fórmula, contada em [aula:quemdecide].

## Quando a palavra "papel" ajuda o desempenho, e quanto
Clareza de papel melhora o trabalho? A intuição diz que muito. Travis Tubre e Judith Collins juntaram os estudos disponíveis até 2000 em uma metanálise. A ambiguidade de papel, que é não saber o que esperam de você, anda junto com desempenho menor: correlação de **-0,21**. O conflito de papéis, que é receber expectativas incompatíveis, quase não se relaciona com desempenho: **-0,07** [@tubre2000].

Uma correlação de 0,21 corresponde a cerca de 4% da variação do desempenho. É pouco para quem promete transformar um time com uma oficina de papéis. É bastante para algo que custa uma hora. E o efeito muda conforme o tipo de trabalho e conforme quem avalia, segundo o próprio estudo.

::: limite O que a metanálise não diz
São correlações: quem vai mal também pode passar a receber instruções mais confusas. As medidas são de percepção individual, em ocupações variadas, e não de times de software. Tratamos de outro lado desse assunto, o mal-estar que o papel confuso provoca, em [aula:quemdecide].
:::

# rodar
## Quatro pessoas, cada uma com sua pergunta: quando isso dá o melhor resultado
A aula recomenda separar as perguntas. Existe uma condição para que a separação não custe nada, e ela pode ser provada.

::: definicao Decisões separáveis
Há $n$ decisões, com escolhas $x_1, \dots, x_n$. O resultado para a organização é $V(x_1, \dots, x_n)$. As decisões são **separáveis** quando $V$ é uma soma de partes, uma para cada decisão: $V = f_1(x_1) + \dots + f_n(x_n)$.
:::
::: teorema Separar sem perda
Se as decisões são separáveis e cada pessoa escolhe a opção que maximiza a sua parte, sem falar com as outras, o conjunto das escolhas maximiza $V$.
:::
::: demonstracao
Seja $x_i^{*}$ a escolha que maximiza $f_i$. Para quaisquer outras escolhas, $f_i(x_i) \le f_i(x_i^{*})$ em cada $i$. Somando as $n$ desigualdades, $V(x_1, \dots, x_n) \le V(x_1^{*}, \dots, x_n^{*})$. Logo nenhuma combinação supera a formada pelas escolhas separadas.
:::

A biblioteca de datas e a ordem dos pedidos são quase separáveis: mudar uma não altera o valor da outra. Quatro pessoas decidindo em paralelo não perdem nada, e ganham velocidade.

Agora o caso que incomoda. O **tamanho** da primeira entrega é pergunta de produto. A **data** é de projeto. Elas se tocam. Suponha estes valores para a organização, inventados:

| | Data em junho | Data em setembro |
|---|---|---|
| Entrega pequena | 6 | 4 |
| Entrega completa | 1 | 9 |

O time está em "pequena, em junho", com valor 6. A pessoa de produto pensa em crescer a entrega sozinha: cairia para 1, porque a completa não cabe em junho. Ela fica onde está. A pessoa de projeto pensa em adiar sozinha: cairia para 4. Também fica. Cada uma decidiu bem, dentro da sua pergunta, e a organização está presa em 6, com um 9 disponível a duas mudanças simultâneas de distância.

```svg alt="Quatro quadros com valores 6, 4, 1 e 9; do quadro com 6 saem uma seta para 4 e outra para 1, que são piores, e uma seta em diagonal para 9" legenda="Comece no quadro com 6. Nenhuma das duas pessoas melhora mexendo só na sua decisão: setas vermelhas. O caminho verde até 9 exige mexer nas duas ao mesmo tempo."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="170" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">junho</text><text x="315" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">setembro</text><text x="8" y="86" font-size="15" fill="#a9b7c6" text-anchor="start">entrega</text><text x="8" y="106" font-size="15" fill="#a9b7c6" text-anchor="start">pequena</text><text x="8" y="206" font-size="15" fill="#a9b7c6" text-anchor="start">entrega</text><text x="8" y="226" font-size="15" fill="#a9b7c6" text-anchor="start">completa</text><rect x="115" y="40" width="110" height="96" rx="10" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="139" y="82" font-size="32" fill="#facc15" text-anchor="middle" font-weight="700">6</text><rect x="260" y="40" width="110" height="96" rx="10" fill="#2a1a1e" stroke="#fb8b8b" stroke-width="2"/><text x="315" y="98" font-size="32" fill="#fb8b8b" text-anchor="middle" font-weight="700">4</text><rect x="115" y="160" width="110" height="96" rx="10" fill="#2a1a1e" stroke="#fb8b8b" stroke-width="2"/><text x="170" y="218" font-size="32" fill="#fb8b8b" text-anchor="middle" font-weight="700">1</text><rect x="260" y="160" width="110" height="96" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="340" y="218" font-size="32" fill="#34d399" text-anchor="middle" font-weight="700">9</text><path d="M225 72H250" stroke="#fb8b8b" stroke-width="3"/><path d="M260 72l-12-6v12z" fill="#fb8b8b"/><path d="M144 136V150" stroke="#fb8b8b" stroke-width="3"/><path d="M144 160l-6-12h12z" fill="#fb8b8b"/><path d="M196 118L284 180" stroke="#34d399" stroke-width="4"/><path d="M296 189l-16-4l8-11z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M196 118L284 180"/></circle><text x="200" y="280" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">só melhora quem muda junto</text></svg>
```

::: teorema Donos separados podem parar no lugar errado
Se as decisões não são separáveis, pode existir uma situação em que ninguém melhora o resultado mudando só a própria decisão e que, mesmo assim, não é a melhor.
:::
::: demonstracao
A tabela acima é um exemplo. Em (pequena, junho), a mudança isolada de tamanho leva de 6 a 1, e a de data leva de 6 a 4. Nenhuma melhora. Mas (completa, setembro) vale 9, que é maior que 6.
:::

A lição tem duas metades. Dar dono a cada pergunta é bom, e em decisões que se tocam **só dar dono é pouco**: os donos precisam de um lugar para mexer nas duas ao mesmo tempo. Na prática, é uma conversa curta e marcada, com uma pergunta fixa: "que mudança só vale a pena se você também mudar?". Ninguém a faz espontaneamente, porque, de dentro de cada papel, tudo parece no lugar.

## O outro lado: juntar tudo em uma fila única
O exemplo da primeira passada comparou uma pessoa decidindo tudo com quatro dividindo o trabalho. A comparação é justa como alerta e tem uma falha: no segundo caso há quatro vezes mais gente decidindo. O que acontece se as **mesmas quatro pessoas** pudessem responder a qualquer pergunta, com uma fila única?

A teoria das filas dá uma resposta que surpreende. Suponha que cada papel receba 3 decisões por semana e resolva até 4, com chegadas e tempos que variam ao acaso. A tabela traz o resultado.

| Arranjo | Tempo médio, da chegada à resposta |
|---|---|
| Quatro filas, cada pessoa na sua | 5,0 dias úteis |
| Fila única, todas igualmente rápidas | 1,9 |
| Fila única, 10% mais lentas | 2,8 |
| Fila única, 20% mais lentas | 7,0 |

As duas primeiras linhas cabem no papel. Em uma fila com uma pessoa, o tempo médio é 1 dividido pela folga: $1/(4 - 3) = 1$ semana, ou 5 dias úteis. Na fila única com quatro pessoas, a chance de encontrar todo mundo ocupado é de 51%, pela fórmula de Erlang para filas com várias pessoas atendendo. Quem espera, espera $1/(16 - 12) = 0{,}25$ semana. Some a isso o quarto de semana da própria análise: $0{,}51 \times 0{,}25 + 0{,}25 = 0{,}38$ semana, ou 1,9 dia.

Cada um na sua fila, a decisão leva em média 5 dias úteis entre chegar e sair. Com fila única e quatro pessoas igualmente boas em tudo, leva 1,9. O ganho vem de um desperdício que some: na separação, uma pessoa fica parada enquanto a fila da vizinha cresce. É um resultado clássico, e quanto mais gente se junta maior o efeito [@vanleeuwaarden2017, p. 2].

Então separar papéis é errado? Olhe as outras linhas. Se cada pessoa fica 10% mais lenta porque responde a perguntas que não são a sua, a fila única ainda vence. Com 20%, perde feio: 7 dias. A virada fica perto de **18%** de lentidão. Quem nunca falou com cliente perde muito mais do que isso ao decidir a ordem do backlog, e o modelo nem conta a **qualidade** da resposta.

O dado de campo é ainda mais interessante. Hummy Song, Anita Tucker e Karen Murrell estudaram um pronto-socorro que usou os dois arranjos entre 2007 e 2010. Pela teoria, a fila compartilhada entre médicas e médicos deveria ser mais rápida. Foi mais lenta. Com a fila dedicada, o tempo total de permanência caiu 17%, ou 39 minutos para um caso de gravidade média. As observações sugerem o motivo: quem sabe que a paciente é **sua** cuida do caminho inteiro, e adianta o que a trava [@song2015].

A fórmula supõe que a velocidade não depende do arranjo. No hospital, dependeu. Ter dono muda o comportamento de quem é dono. É o argumento mais forte que encontramos a favor de papéis claros, e ele vem de fora do software.

::: limite Onde a comparação para
É um hospital, com pacientes que chegam a qualquer hora e um só tipo de fila. Decisões de um time são mais raras e mais diferentes entre si. Use o caso como contraprova da teoria, e não como previsão de que seu time ficará 17% mais rápido. O modelo também supõe chegadas ao acaso e capacidade folgada; o efeito de limitar o trabalho em andamento está em [aula:wip].
:::

## Uma medida simples para o seu time
::: experimento As últimas dez decisões
Liste as dez últimas decisões que mudaram o trabalho do time. Sem conversar, três pessoas escrevem ao lado de cada uma: que pergunta era, quem decidiu e quantos dias levou. Compare as folhas.

Conte três coisas. **Nomes diferentes** para a mesma decisão indicam papel que só existe na cabeça de alguém. **Decisões sem nome** indicam silêncio. **Dias** acima do que o trabalho aguenta indicam fila ou decisão que se toca com outra. Dez decisões não dão estatística. Dão, quase sempre, uma conversa que o time estava adiando.
:::

# linhas
## O que o Guia do Scrum diz sobre quem decide, frase por frase
Metade das discussões sobre papéis em times ágeis cita o guia sem abri-lo. Estas são as decisões que ele distribui [@guia2020]:

- **A ordem da lista** é do Product Owner. Quem quer mudá-la tenta convencê-lo.
- **Quanto cabe na sprint** e **como** transformar itens em resultado são dos Developers. O guia diz que ninguém mais lhes diz como fazer.
- **O tamanho** de um item é de quem vai fazê-lo. O Product Owner pode ajudar a entender e a escolher trocas.
- **Cancelar a sprint** é só do Product Owner, quando a meta ficou obsoleta.
- **A meta da sprint** é do time inteiro.
- **A definição de pronto** é da organização, como mínimo, ou do time.

Agora o que ele **não** distribui: orçamento, contrato, data prometida a terceiros, escolha que afeta outros times, contratação e avaliação de pessoas. O silêncio é deliberado, porque o guia descreve o trabalho de um time, e não o de uma empresa. O erro está em tratar o silêncio como resposta. "O Scrum não tem gerente de projeto" é verdade. "Logo, ninguém precisa responder pela data" não se segue.

O guia também encerra uma dúvida frequente: a Scrum Master não decide prioridade nem técnica. Responde pela eficácia do time. O equilíbrio entre as três responsabilidades é examinado em [aula:scrum].

## Doze decisões que confundem, e um caminho para cada
A tabela é um ponto de partida para o seu time discutir. Ela supõe uma empresa média, com um produto em uso.

| Decisão | Pergunta principal | Quem escolhe | Quem precisa ser ouvido antes |
|---|---|---|---|
| Função nova ou dívida técnica | Produto | Produto | Técnica, com chance, prejuízo e custo |
| Desligar uma função pouco usada | Produto | Produto | Suporte e quem ainda usa |
| Prometer uma data a um cliente | Projeto | Projeto | Quem vai fazer |
| Reduzir o escopo para caber no prazo | Produto e projeto, juntas | Produto | Projeto e técnica |
| Contratar um serviço de nuvem novo | Arquitetura | Arquitetura | Quem paga e quem opera |
| Trocar a biblioteca de testes | Técnica | Técnica | Ninguém de fora |
| Publicar um dado para outro time | Arquitetura | Arquitetura | O time que vai ler |
| Definir quanto tempo o serviço pode ficar fora | Produto | Produto | Operação e técnica |
| Refazer do zero | Todas as quatro | Diretoria | As quatro |
| Dispensar uma exigência legal | Nenhuma delas | Ninguém do time | Jurídico |
| Em que ordem corrigir falhas graves | Técnica, durante a crise | Quem comanda o incidente | Produto, para o aviso a quem usa |
| Encerrar o projeto antes do fim | Projeto | Quem financia | Produto |

Três linhas merecem comentário. **Quanto o serviço pode ficar fora** parece técnica e é de produto, porque troca dinheiro por conforto de quem usa; a técnica diz quanto custa cada opção. **Exigência legal** não entra na troca: não existe papel de time com autoridade para dispensá-la. E **refazer do zero** toca as quatro perguntas de uma vez, por isso sobe.

## Cinco perguntas para achar o dono de uma decisão nova
Quando a decisão não está em tabela nenhuma, siga a ordem. Pare na primeira resposta sim.

1. Uma lei, norma ou contrato já diz quem decide? Então está decidido, e o resto é execução.
2. Alguém fora do time vai precisar mudar algo, ou voltar atrás custa mais de um mês? **Arquitetura.**
3. A escolha muda uma data, um valor ou um compromisso com terceiros? **Projeto.**
4. A escolha muda o que a pessoa que usa consegue fazer, ou o que fica para depois? **Produto.**
5. Nada disso? **Técnica**, e quem faz decide sem pedir licença.

```svg alt="Escada de cinco degraus: já há lei ou contrato, cruza times ou custa caro voltar, muda data ou dinheiro, muda o que a pessoa consegue; cada sim leva à direita, para já decidido, arquitetura, projeto e produto; quem chega ao fim encontra a técnica" legenda="Desça enquanto a resposta for não. O primeiro sim dá o papel. É bom que a maior parte das decisões chegue ao último degrau."
<svg viewBox="0 0 400 388" font-family="system-ui"><rect width="400" height="388" fill="#0f1419"/><rect x="10" y="12" width="214" height="54" rx="10" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="117" y="35" font-size="15" fill="#e6edf3" text-anchor="middle">Lei ou contrato</text><text x="117" y="55" font-size="15" fill="#e6edf3" text-anchor="middle">já decide?</text><path d="M224 39H272" stroke="#34d399" stroke-width="2.5"/><path d="M280 39l-11-6v12z" fill="#34d399"/><text x="248" y="31" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">sim</text><rect x="280" y="12" width="112" height="54" rx="10" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="336" y="45" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">Já decidido</text><path d="M60 66V79" stroke="#fb8b8b" stroke-width="2.5"/><path d="M60 88l-6-11h12z" fill="#fb8b8b"/><text x="74" y="83" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">não</text><rect x="10" y="88" width="214" height="54" rx="10" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="117" y="111" font-size="15" fill="#e6edf3" text-anchor="middle">Cruza times ou</text><text x="117" y="131" font-size="15" fill="#e6edf3" text-anchor="middle">custa caro voltar?</text><path d="M224 115H272" stroke="#34d399" stroke-width="2.5"/><path d="M280 115l-11-6v12z" fill="#34d399"/><text x="248" y="107" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">sim</text><rect x="280" y="88" width="112" height="54" rx="10" fill="#2f2545" stroke="#c084fc" stroke-width="2"/><text x="336" y="121" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">Arquitetura</text><path d="M60 142V155" stroke="#fb8b8b" stroke-width="2.5"/><path d="M60 164l-6-11h12z" fill="#fb8b8b"/><text x="74" y="159" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">não</text><rect x="10" y="164" width="214" height="54" rx="10" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="117" y="187" font-size="15" fill="#e6edf3" text-anchor="middle">Muda data, valor</text><text x="117" y="207" font-size="15" fill="#e6edf3" text-anchor="middle">ou promessa?</text><path d="M224 191H272" stroke="#34d399" stroke-width="2.5"/><path d="M280 191l-11-6v12z" fill="#34d399"/><text x="248" y="183" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">sim</text><rect x="280" y="164" width="112" height="54" rx="10" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="336" y="197" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Projeto</text><path d="M60 218V231" stroke="#fb8b8b" stroke-width="2.5"/><path d="M60 240l-6-11h12z" fill="#fb8b8b"/><text x="74" y="235" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">não</text><rect x="10" y="240" width="214" height="54" rx="10" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="117" y="263" font-size="15" fill="#e6edf3" text-anchor="middle">Muda o que a</text><text x="117" y="283" font-size="15" fill="#e6edf3" text-anchor="middle">pessoa consegue?</text><path d="M224 267H272" stroke="#34d399" stroke-width="2.5"/><path d="M280 267l-11-6v12z" fill="#34d399"/><text x="248" y="259" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">sim</text><rect x="280" y="240" width="112" height="54" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="336" y="273" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">Produto</text><path d="M60 294V307" stroke="#fb8b8b" stroke-width="2.5"/><path d="M60 316l-6-11h12z" fill="#fb8b8b"/><text x="74" y="311" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">não</text><rect x="10" y="316" width="214" height="54" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="117" y="349" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">Técnica</text><text x="236" y="349" font-size="15" fill="#a9b7c6" text-anchor="start">quem faz decide</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M60 12V320"/></circle></svg>
```

A ordem não é de importância. Ela vai do erro mais caro de ignorar para o mais barato. Se a sua lista de decisões do mês quase nunca chega ao quinto degrau, desconfie: o time está pedindo licença demais.

## Função nova ou dívida técnica: como o número atravessa a fronteira
O desafio da primeira passada pôs um número técnico na mesa de quem decide o produto: 20% de chance de falha, prejuízo de 90 mil, contra uma função que rende 25 mil. A conta deu 18 contra 25, com virada em 28%. Falta examinar a parte frágil, que é a **passagem** do número de um papel para outro.

Suponha que a pessoa técnica acorde de madrugada quando o serviço cai. Para ela, a correção já vale a pena a partir de 15% de chance, e não de 28%. Ela não está mentindo sobre nada: o custo que ela sente é outro. Suponha também que a chance verdadeira possa ser qualquer valor entre 0 e 40%, com igual probabilidade, e que só ela a conheça. Ela pode dizer "risco alto" ou "risco baixo".

A pessoa de produto raciocina assim: se ela diz "alto" sempre que passa de 15%, ouvir "alto" significa, em média, uma chance de 27,5%. Isso dá uma perda esperada de 24,75 mil, menor que 25. Então a decisão é fazer a função nova, **mesmo depois do aviso**. O aviso deixou de carregar informação útil. E no dia em que a chance for 38%, com perda esperada de 34 mil, a frase dita será a mesma, e será ignorada do mesmo jeito.

Vincent Crawford e Joel Sobel estudaram esse tipo de situação em 1982: quando quem sabe e quem decide têm interesses parecidos, mas não iguais, a mensagem fica necessariamente mais grosseira do que a informação, e quanto mais os interesses se afastam menos ela diz [@crawfordsobel1982]. O exemplo é nosso e simplifica bastante o modelo deles. Hongbin Cai e Joseph Wang testaram a teoria em laboratório: quanto mais distantes os interesses, menos informação passou, como previsto. Mas as pessoas contaram mais, e acreditaram mais, do que o modelo permitia [@caiwang2006]. Gente costuma ser um pouco mais honesta do que a conta.

Três consertos agem sobre a causa:

- **Mostre a evidência, e não o adjetivo.** "Quatro quedas em vinte meses, aqui estão as datas" pode ser conferido; "risco alto" só pode ser acreditado.
- **Separe o número da recomendação.** "Estimo 20%, entre 10% e 30%. Eu corrigiria, e digo por quê: sou eu que acordo." O interesse declarado deixa de contaminar o número.
- **Aproxime os interesses.** Se produto também recebe o alerta de madrugada por um mês, a distância entre 15% e 28% encolhe sem nenhuma reunião.

Quanto vale conferir a estimativa antes de decidir? Suponha que a chance seja 10% ou 30%, com igual probabilidade. Sem saber, escolhe-se a função, com 25. Sabendo, escolhe-se a função no primeiro caso, com 25, e a correção no segundo, com 27. A média é 26. A informação vale **mil** por mês, e não mais. Se a investigação custa uma semana de duas pessoas, melhor decidir. Se a incerteza vai de 5% a 35%, a conta sobe para 3,25 mil. O tamanho da dúvida, e não o tamanho do medo, diz quanto pesquisar.

## Aviação: duas pessoas decidem, e o desenho é proposital
A regra "nem zero, nem duas" tem exceções bem construídas, e estudá-las ensina o que uma dupla precisa ter para funcionar.

Nos voos domésticos regulares dos Estados Unidos, a norma federal diz que a pessoa no comando da aeronave e a despachante de voo são **conjuntamente** responsáveis pelo planejamento antes do voo, pelo atraso e pela liberação [@cfr121533]. Uma está na cabine. A outra está em terra, acompanha o tempo e a rota. À primeira vista, é o nosso formato de ingresso com dois donos.

Leia o resto do artigo e a diferença aparece. A despachante monitora o voo, passa informação e deve cancelar ou redespachar se, na opinião **dela ou** da comandante, o voo não puder seguir com segurança. Já durante o voo, a comandante tem controle e autoridade plenos [@cfr121533]. Na nossa leitura, o arranjo tem quatro peças:

1. **As duas precisam concordar para ir.** Uma só é suficiente para não ir.
2. **O empate tem resultado definido**: fica-se no chão, que é o lado seguro.
3. **A responsabilidade conjunta acaba em um momento preciso.** Depois da decolagem, há uma pessoa.
4. **As duas têm informações diferentes**, e essa é a razão de serem duas.

A última peça é a decisiva. Dois donos com a mesma informação são redundância cara. Dois donos com informações diferentes, regra de empate e hora para acabar são um controle. Confira uma decisão conjunta do seu time contra a lista. Se faltar o lado seguro do empate, ela vai travar no primeiro desacordo.

## A norma brasileira que proíbe acumular
Quem trabalha com contratos de tecnologia no governo federal encontra as quatro perguntas escritas em norma. A Instrução Normativa SGD/ME nº 94, de 2022, monta a equipe que planeja uma contratação com três papéis: a pessoa **requisitante**, da área que precisa da solução; a **técnica**, da área de tecnologia; e a **administrativa** [@in94, art. 2º]. Depois da assinatura, há uma pessoa gestora do contrato, e a fiscalização se divide do mesmo modo: técnica, requisitante e administrativa. A requisitante fiscaliza do ponto de vista de negócio.

O interessante são as proibições. Os papéis do planejamento não podem ficar com a mesma pessoa, salvo requisitante e técnica, em casos excepcionais e com justificativa aprovada por um comitê [@in94, art. 10, § 3º]. Na execução, quem é gestora não pode ser fiscal [@in94, art. 29, § 3º]. E as pessoas precisam ter ciência expressa da indicação e das atribuições **antes** de serem designadas [@in94, art. 10, § 2º].

Duas lições servem fora do governo. A primeira é que alguns pares de papéis podem se acumular e outros não, e o critério é o interesse. Requisitante e técnica olham para a solução; juntar as duas perde qualidade. Gestora e fiscal são quem conduz e quem confere; juntar as duas perde o **controle**. A segunda é a ciência expressa. Quantas pessoas do seu time descobriram que respondiam por algo no dia em que deu errado?

::: limite Norma de contratação, e não de time
A instrução vale para contratações de tecnologia de órgãos federais e tem exceções que não reproduzimos. Lemos o texto publicado pelo Governo Digital. Para aplicar, parta da versão vigente e da orientação do órgão.
:::

## Que papéis uma pessoa pode acumular
Times pequenos acumulam, e tudo bem. O risco de cada par depende de quanto os interesses puxam em direções opostas.

| Par | Risco | Por quê |
|---|---|---|
| Técnica e arquitetura | Baixo | Mesma informação; o perigo é esquecer os outros times |
| Produto e projeto | Médio | A data próxima engole o valor distante |
| Produto e técnica | Médio | Falta quem defenda a pergunta que a pessoa entende menos |
| Projeto e facilitação do time | Alto | Quem cobra a data precisa ouvir que ela não vai ser cumprida |
| Decidir e conferir a mesma coisa | Alto | Ninguém reprova o próprio trabalho com facilidade |

Os graus são uma avaliação da aula, apoiada nos casos deste texto. Quem acumula ganha com um hábito pequeno: **dizer com que chapéu está falando**. "Como produto, eu queria isso em junho. Como projeto, digo que não cabe." A frase parece teatral na primeira semana. Ela torna visível o conflito que, calado, seria decidido pelo chapéu mais ansioso.

## As mesmas perguntas, em três tamanhos
As quatro perguntas não mudam com o tamanho da organização. Muda onde cada uma é respondida.

| | Um time | Quatro a oito times | Dezenas de times |
|---|---|---|---|
| Produto | Uma pessoa | Uma por time, e uma que ordena entre os times | Camadas; a de cima decide o que **não** será feito |
| Projeto | Muitas vezes a mesma de produto | Uma pessoa para as datas que cruzam times | Uma equipe pequena, só para os esforços com fim |
| Técnica | O time | Cada time | Cada time |
| Arquitetura | A líder técnica, algumas horas | Uma ou duas pessoas, com quem lidera cada time | Um grupo que cuida de poucas regras comuns |

Leia a tabela pelas linhas. A linha técnica é a única que não sobe, e esse é o melhor teste de saúde de uma organização que cresceu: se a escolha de uma biblioteca de testes precisa de reunião com gente de fora, algo que era pequeno foi promovido sem motivo.

As outras três sobem por razões diferentes. Produto sobe porque os times passam a disputar o mesmo dinheiro. Projeto sobe porque uma data de um depende da data de outro. Arquitetura sobe porque cada ligação entre sistemas tem dois lados. A tabela é uma síntese da aula, e os números de times são aproximados. O que muda quando há muitos times, e se vale adotar um método pronto para isso, está em [aula:escalaagil].

## Como um papel começa, muda de mãos e acaba
Papéis são bem descritos no nascimento e esquecidos depois. Três momentos merecem um gesto próprio.

**No começo**, a pessoa aceita em voz alta, diante de quem vai depender dela, e diz o que vai parar de fazer. É a ciência expressa da norma brasileira, em uma frase.

**Na troca**, o que se entrega é uma lista de decisões, e não de arquivos: as que estão abertas, as que voltam todo mês, as que foram prometidas a alguém. Durante duas semanas, quem saiu responde a perguntas e não decide. Se continuar decidindo, o time terá dois donos sem saber.

**No fim**, alguém diz que acabou. O papel de Bento termina quando o último cinema trocar de sistema. Se ninguém o encerra, ele vira uma cadeira vazia no organograma, do tipo que os funcionários do HealthCare.gov apontaram quando lhes perguntaram quem mandava.

Um bom registro tem por isso a coluna "até quando". Ela obriga a conversa que ninguém marca sozinho.

## Passar a condução sem disputar o volante
A troca mais delicada costuma ser a da reunião. Volte um pouco na história dos cinemas. Antes de Bento assumir o projeto, quem conduzia a conversa das terças era Nara, porque ninguém mais o fazia.

Na primeira terça de Bento, Nara chega cedo e abre a pauta, por hábito. Ele espera uma pausa que não vem. No fim, a diretora pergunta a Nara: "o leitor da portaria já está testado?". Quem cuida disso é Rui, sentado ao lado. Nara responde: "quase". Rui sabia que faltavam duas salas, e uma delas era a de estreia.

Ninguém agiu mal. Nara segurou o projeto quando ele não tinha dona, e teme que algo caia na troca. Bento precisa que o time olhe para ele, e acha indelicado pedir. A diretora pergunta a quem sempre respondeu. Três hábitos razoáveis produziram **duas pessoas conduzindo e uma informação errada**.

| Saída | O que ganha | O que custa |
|---|---|---|
| Nara conduz até Bento conhecer tudo | Nada cai nas primeiras semanas | Ninguém sabe quando ele começa de verdade |
| Nara some das reuniões | O sinal é claro | Ele descobre as promessas antigas quando alguém as cobra |
| Nara passa a condução em uma semana e fica na sala com outro papel | Sinal claro e memória por perto | Ela terá de ouvir em silêncio coisas que faria de outro jeito |

O time escolheu a terceira. Na prática da autora, ela cabe em três gestos.

1. **Dizer em uma frase quem conduz.** "A partir de hoje, o Bento conduz as terças e responde pela data. Eu continuo com o que cruza sistemas." O motivo da troca não entra. Se houver algo delicado, ele pertence a uma conversa reservada.
2. **Parar de abrir a reunião.** Nem para ajudar. Quando a pergunta vier por costume, Nara vira a cabeça: "Bento, é com você".
3. **Entregar por escrito.** Uma página: frentes, quem cuida de cada uma, pendências, ritmo das conversas e o que já foi prometido, a quem e para quando.

Há uma quarta regra, que vale para todos na sala: **cada pessoa fala do que é seu**. Se Rui está presente, a resposta de Nara é "Rui, como estão as salas?". Se ele faltou, ela diz o que está escrito e oferece levar a pergunta: "o registro de ontem fala em duas salas por testar. Confirmo com ele e respondo hoje". Quem dá notícia da entrega alheia vira porta-voz sem querer. Na semana seguinte, a cobrança chega à pessoa errada.

A página escrita tem um apoio vindo dos hospitais. Nove deles adotaram um roteiro único para passar pacientes de uma equipe médica a outra, falado e por escrito, com treino e observação. Em 10.740 internações, os erros médicos caíram 23%, e a conversa de passagem não ficou mais longa de forma significativa [@starmer2014]. Dois limites: a queda foi clara em seis dos nove hospitais, e o estudo comparou antes e depois, sem sorteio. E passar um turno não é passar uma coordenação. O que se aproveita é a ideia: combinar **o que** se entrega vale mais do que confiar na boa memória de quem sai.

**O preço da escolha.** Por algumas semanas, Bento levará dois dias para achar o que Nara responderia em dez segundos. Ela conta a ele depois, em particular. A exceção é o risco de hoje: se a sala de estreia vai abrir sem leitor, ela fala na hora.

::: exercicio A pergunta veio para você
Você passou a condução de um projeto há duas semanas. Na reunião, a diretoria olha para você e pergunta por que a entrega de outra colega, ausente, atrasou. Você sabe parte do motivo. Escreva a sua resposta, em até quatro frases, e a mensagem que mandará depois à nova coordenadora.
:::
::: solucao
Uma versão: "Quem conduz agora é a Lívia, e ela tem o quadro inteiro. O que está registrado é a data nova, dia 14. O motivo eu prefiro que venha de quem cuida da entrega. Lívia, você leva a pergunta a ela?" Depois, à coordenadora: "Perguntaram a mim por costume. Sei de um detalhe que talvez ajude; te conto em cinco minutos, e você decide se usa".

**Correção, de 0 a 5.** Devolve a condução a quem a tem, com o nome (1). Diz o que está registrado e não supõe o motivo (2). Diz quem vai trazer a resposta (1). Entrega o que sabe à coordenadora, sem usá-lo para mostrar que ainda manda (1).
:::

**Um degrau acima.** Quem é principal passa várias conduções por ano, e mede a passagem por um sinal: na quarta semana, as perguntas ainda chegam a ela? Uma diretora olha para a própria mão. Foi ela quem perguntou à pessoa errada. Enquanto quem está no alto consultar a antiga condutora, nenhuma frase de anúncio muda quem conduz.

## Papel combinado sem time por trás ainda é pouco
Melissa Valentine e Amy Edmondson estudaram a reforma de um pronto-socorro. Antes, qualquer enfermeira podia trabalhar com qualquer médico, cada pessoa com o papel bem definido. Ainda assim, a coordenação falhava: ninguém respondia a ninguém pelo andamento, e era arriscado cobrar alguém de outro ofício. A reforma criou grupos pequenos com **papéis fixos e pessoas que se revezam**, responsáveis juntos por um conjunto de pacientes. O tempo de atendimento melhorou 40% [@valentine2015].

As autoras chamam a estrutura de andaime. O que ela acrescentou ao papel foi uma tarefa **inteira** em comum, um limite visível e a permissão de cobrar. Para um time de produto, a tradução é direta. Definir quem decide o quê resolve uma parte. A outra é que as quatro pessoas respondam juntas por algo que se possa ver, como "vender ingresso no cinema do bairro sem fila".

# quebre
## HealthCare.gov: as quatro perguntas sem dono, uma a uma
Em 1º de outubro de 2013 abriu nos Estados Unidos o site em que milhões de pessoas comprariam seguro de saúde. As quedas começaram em duas horas, e só **seis** pessoas conseguiram escolher um plano no primeiro dia [@oig2016, p. 32]. A auditoria interna do departamento responsável estudou os cinco anos do projeto e publicou, em 2016, uma conclusão que interessa a esta aula. O mais crítico entre os muitos erros foi a **ausência de liderança clara**, que atrasou decisões, confundiu tarefas e impediu a agência de perceber o tamanho do problema [@oig2016, resumo executivo].

O relatório tem 92 páginas. Lido com as nossas quatro perguntas, ele mostra cada uma vazia.

**Produto: o que vale mais agora?** Dos primeiros planos à primeira temporada de inscrições, a direção nunca declarou uma pessoa "dona do negócio", com responsabilidade pelo todo [@oig2016, p. 10]. Pessoas de áreas diferentes discordavam até sobre o que estavam construindo. Uma delas reclamou que o projeto tinha virado algo grandioso demais, quando era uma loja [@oig2016, p. 9].

**Projeto: até quando?** Aqui está o achado mais desconcertante. Ninguém na direção discutiu a sério adiar o lançamento, embora houvesse muitas conversas sobre o atraso. Uma das razões possíveis: parte das equipes acreditava que a data do **site** estava na lei. A lei exigia que a cobertura começasse em 1º de janeiro de 2014, e não que o site abrisse em outubro [@oig2016, p. 28]. Uma pergunta de projeto ficou tanto tempo sem dono que a resposta virou lenda.

**Técnica: como fazer?** Pessoas-chave da área técnica contaram que nunca conversaram com a direção sobre a data, nem quando foi marcada nem na véspera [@oig2016, p. 28]. A empresa contratada disse que não pediu mais tempo porque achou que não o teria.

**Arquitetura: o que cruza times?** As equipes ficaram espalhadas em divisões com procedimentos, chefias e linhas de autoridade diferentes. Entrevistadas, duas delas descreveram o trabalho uma da outra de formas muito distintas [@oig2016, p. 8]. A ideia de contratar alguém para **integrar** as partes circulava desde 2011 e não foi adiante. Uma pessoa resumiu: havia duas conversas em andamento, e elas nunca se casaram.

```svg alt="Quatro caixas tracejadas com interrogação: produto sem dono do negócio, projeto com a data tida como lei, técnica que nunca falou da data com a direção e arquitetura sem quem integre; abaixo, três faixas: integradora técnica contratada, chefia conduz todo dia e problemas chegam à direção" legenda="Em cima, como a auditoria encontrou cada pergunta. Embaixo, o que mudou na recuperação. Organizar o caso pelas quatro perguntas é leitura desta aula."
<svg viewBox="0 0 400 372" font-family="system-ui"><rect width="400" height="372" fill="#0f1419"/><text x="12" y="22" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">antes do lançamento</text><rect x="10" y="34" width="186" height="82" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2" stroke-dasharray="7 5"/><text x="22" y="58" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Produto</text><text x="178" y="62" font-size="22" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="22" y="82" font-size="15" fill="#e6edf3" text-anchor="start">ninguém nomeado</text><text x="22" y="102" font-size="15" fill="#e6edf3" text-anchor="start">dono do negócio</text><rect x="204" y="34" width="186" height="82" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><text x="216" y="58" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">Projeto</text><text x="372" y="62" font-size="22" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="216" y="82" font-size="15" fill="#e6edf3" text-anchor="start">a data foi tida</text><text x="216" y="102" font-size="15" fill="#e6edf3" text-anchor="start">como se fosse lei</text><rect x="10" y="126" width="186" height="82" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2" stroke-dasharray="7 5"/><text x="22" y="150" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Técnica</text><text x="178" y="154" font-size="22" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="22" y="174" font-size="15" fill="#e6edf3" text-anchor="start">nunca falou da data</text><text x="22" y="194" font-size="15" fill="#e6edf3" text-anchor="start">com a direção</text><rect x="204" y="126" width="186" height="82" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2" stroke-dasharray="7 5"/><text x="216" y="150" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">Arquitetura</text><text x="372" y="154" font-size="22" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="216" y="174" font-size="15" fill="#e6edf3" text-anchor="start">ninguém integra</text><text x="216" y="194" font-size="15" fill="#e6edf3" text-anchor="start">as partes</text><path d="M200 218V236" stroke="#94a3b8" stroke-width="3"/><path d="M200 246l-7-13h14z" fill="#94a3b8"/><text x="12" y="242" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">na recuperação</text><rect x="10" y="254" width="380" height="31" rx="10" fill="#12302a" stroke="#c084fc" stroke-width="2"/><text x="24" y="275" font-size="15" fill="#e6edf3" text-anchor="start">integradora técnica contratada</text><rect x="10" y="292" width="380" height="31" rx="10" fill="#12302a" stroke="#facc15" stroke-width="2"/><text x="24" y="313" font-size="15" fill="#e6edf3" text-anchor="start">chefia conduz todo dia</text><rect x="10" y="330" width="380" height="31" rx="10" fill="#12302a" stroke="#6aaeff" stroke-width="2"/><text x="24" y="351" font-size="15" fill="#e6edf3" text-anchor="start">problemas chegam à direção</text></svg>
```

A recuperação confirma a leitura pelo avesso. Depois do lançamento, a agência contratou uma integradora técnica para coordenar as partes. Pelos relatos, isso trouxe coordenação e acelerou a correção [@oig2016, p. 36]. Alguém passou a levar os problemas até a direção, coisa que as pessoas nem sempre querem fazer. E a chefia máxima assumiu a condução diária.

::: limite Cuidado com a causa única
A auditoria aponta também falta de dinheiro certo, disputa política, contrato mal gerido e decisões técnicas ruins. Liderança clara talvez tivesse corrigido muitas das deficiências, diz o texto; é um juízo de auditoria, feito depois do fato. E o relatório lembra que algumas pessoas perceberam na hora: em 2011, um diretor de tecnologia da Casa Branca já recomendava nomear uma pessoa para comandar o projeto [@oig2016, p. 10]. O aviso existiu. Faltou a quem entregá-lo.
:::

## Phoenix: quem executava também aprovava e informava
O oposto do vazio é o excesso. No sistema de pagamento Phoenix, do governo do Canadá, cuja história técnica está em [aula:dod], não faltou dono. A mesma equipe executiva conduzia o projeto, decidiu pô-lo em uso e controlava a informação que subia. Muitos comitês orientavam as decisões, e quase todos eram presididos por ela ou por pessoas que respondiam a ela. A autoridade máxima do departamento não recebia notícias do projeto por nenhuma fonte independente [@canada2018].

É a separação de Fama e Jensen, faltando. Propor e fazer estavam nas mesmas mãos que escolher e conferir. Quando uma revisão externa foi contratada, a equipe revisada aprovou o questionário e a lista de quem seria ouvido [@canada2018].

Compare com o HealthCare.gov. Lá, ninguém respondia pelo todo. Aqui, um grupo respondia por tudo e ninguém o conferia. Os dois sistemas falharam em público. A lição conjunta é que "uma pessoa por decisão" resolve metade. A outra metade é que **quem confere uma decisão grande não pode depender de quem a tomou**. Em um time de sete pessoas, isso cabe em uma pergunta mensal feita por alguém de fora: "o que vocês me diriam se eu não fosse contar para ninguém?".

## O "mini presidente" do produto é um mito caro
Uma frase muito repetida diz que a pessoa de produto é a presidente em miniatura do seu produto. Ela seduz e atrapalha. Uma presidente contrata, demite e controla o dinheiro. As dez gerentes e gerentes de produto ouvidas por Paasila raramente têm autonomia na decisão, sobretudo na visão do produto, e passam boa parte do tempo comunicando e negociando [@paasila2024, p. 38-39].

O mito faz dois estragos. Quem o leva a sério decide sozinho o que era de projeto ou de arquitetura, e descobre os limites em público. Quem contrata com ele cobra resultados sem dar os meios. É a pior combinação para quem está no papel: **responder por tudo e escolher pouco**. A diferença entre as duas coisas está em [aula:quemdecide].

Uma pergunta de entrevista separa a promessa da realidade: "conte uma decisão que a pessoa de produto tomou contra a vontade da diretoria, e o que aconteceu depois". Se ninguém lembra de nenhuma, o papel é de porta-voz. Pode ser um bom trabalho, desde que tenha o nome certo.

## O time que decide tudo junto encontra três paredes
A opção recusada no caso do cinema tem defensores sérios, e um estudo que mostra onde ela emperra. Nils Brede Moe, Aybüke Aurum e Tore Dybå acompanharam quatro projetos em duas empresas que tentavam decidir em conjunto. Os três desafios encontrados foram alinhar o plano do produto com o da iteração, distribuir pessoas entre trabalhos e cuidar da manutenção [@moe2012].

Olhe os três com as nossas perguntas. O primeiro é produto e projeto se tocando. O segundo é dinheiro e gente, que dependem de alguém fora do time. O terceiro é o trabalho que ninguém quer, e que em uma decisão coletiva perde sempre. Nenhum deles fala de **como fazer**, que é a parte que times costumam decidir bem em conjunto.

A regra que sai daí é modesta: decida em grupo o que o grupo inteiro vai executar e sentir. Para o que chega de fora, ou o que ninguém defende espontaneamente, dê um nome.

## Quando o papel vira escudo
Papéis claros também protegem quem não quer se mexer. "Isso não é comigo" pode ser informação ou pode ser abandono. O sinal que separa as duas é a segunda metade da frase. "Não é comigo, **é com o Bento, e já avisei**" fecha um buraco. "Não é comigo", com ponto-final, abre um.

Há um motivo estrutural para o escudo. Quem é cobrado só pela sua pergunta tem interesse em definir a pergunta de forma estreita. A saída não é apagar os papéis. É acrescentar uma obrigação que vale para todos: **quem encontra uma decisão sem dono a carrega até achar um**. A decisão não vira sua. O transporte, sim.

Lucas Gren e Paul Ralph ouviram treze lideranças ágeis de dez empresas e chegam a uma tese que incomoda esta aula inteira: liderança ágil seria uma propriedade do **time**, dividida de forma dinâmica, e não de um papel [@gren2022]. Ela convive com as quatro perguntas se distinguirmos duas coisas. Liderar é fazer a decisão acontecer, e pode vir de qualquer pessoa. Responder pela decisão é ser quem explica a escolha seis meses depois. Um time em que todos lideram e ninguém responde é animado e esquecido. Um time em que uma pessoa responde e ninguém mais lidera é uma fila.

## O acúmulo no Brasil tem consequência no contrato
"Você também cuida da arquitetura, né?" A frase parece um elogio e pode ser um problema jurídico. A CLT presume que, sem prova ou cláusula expressa em contrário, a pessoa empregada se obrigou a todo serviço **compatível com a sua condição pessoal** [@clt, art. 456, parágrafo único]. É uma regra ampla, que costuma favorecer a empresa. O limite está na palavra compatível.

Quando a soma de papéis deixa de ser compatível, e se há diferença salarial a pagar, é discutido caso a caso na Justiça do Trabalho. Esta aula não resolve isso e não dá aconselhamento jurídico. O que ela recomenda é de organização: escreva o papel acumulado, até quando ele vale e o que **sai** do prato de quem o recebeu. Um papel novo sem nada que saia é trabalho escondido. Em dúvida sobre contrato, procure uma advogada trabalhista ou o sindicato.

## Quem perde quando as perguntas são distribuídas
**Quem tem o papel e não tem o poder.** A pessoa júnior nomeada "dona" de um serviço que três diretorias disputam vai assinar decisões alheias. Antes de aceitar um papel, pergunte: quem pode desfazer a minha decisão, e com que frequência faz isso?

**Quem faz o trabalho que ninguém chama de decisão.** Organizar, lembrar, acolher quem chegou, traduzir. São os papéis informais que Hoda descreveu. Quando a avaliação só enxerga as quatro perguntas, essas pessoas somem na hora da promoção. Escreva esses papéis também, e revezem os que ninguém quer.

**Quem está longe.** Papéis combinados no corredor não chegam a quem trabalha de outro fuso. O registro de quatro linhas é, antes de tudo, uma ferramenta de igualdade.

**Quem usa.** Nenhuma das quatro perguntas pertence a ela. Se a pessoa de produto só ouve quem paga, a primeira pergunta passa a ser "o que vale mais para a diretoria agora?". Vale conferir, uma vez por mês, quantas decisões mudaram por causa de alguém que usa.

## Quando a fronteira se move: agentes que escrevem código
Em 2025, uma pesquisa da Microsoft com 885 gerentes de produto da própria empresa registrou o uso de inteligência artificial generativa no trabalho. Só 12% a usavam para fazer protótipos e escrever código [@ulloa2025, p. 4]. Mesmo assim, o tema dos papéis apareceu com força. Uma das pessoas previu que a engenharia vai subir, ficando menos perto do código, a gerência de produto vai descer, e as duas vão trocar muitas responsabilidades [@ulloa2025, p. 10].

As quatro perguntas ajudam a olhar para isso sem susto. A **tarefa** muda de mãos: quem é de produto passa a fazer um protótipo que funciona em duas horas. A **pergunta** fica onde estava. Um protótipo feito pela pessoa de produto não transfere a ela a decisão sobre como o sistema guarda dados pessoais. O perigo novo é a decisão técnica tomada por omissão, dentro de um código que ninguém leu porque "era só um teste".

O título desse estudo cita uma participante, e a frase serve de regra: a responsabilidade não deve ser delegada a quem não é humano [@ulloa2025]. No registro de quatro linhas, no campo "quem responde", só cabe o nome de uma pessoa. O que muda quando se entrega uma tarefa a uma máquina está em [aula:delegar].

::: limite Uma empresa, falando de si
São funcionárias e funcionários da empresa que vende uma das ferramentas, estudados por pesquisadoras em boa parte ligadas a ela. O estudo reconhece o limite de ser uma organização só. As previsões sobre papéis são opiniões de participantes.
:::

Falta a decisão sobre a própria ferramenta: que IA pode ser usada, com que dados, por qual time? Ela toca as quatro perguntas, e por isso costuma ficar sem dono. A divisão abaixo é prática da autora, sem estudo por trás, contada com a rede de cinemas. A última linha é da aula.

| Decisão | Quem responde |
|---|---|
| Que ferramentas valem, com quais dados, e como observar o uso e o custo | Arquitetura, depois de ouvir segurança e jurídico |
| Que modelo serve ao caso, e como construir com ele | O time |
| Se o resultado vale o que custa a cada uso | Produto |

Nara define uma vez que nome e cartão de cliente não entram em ferramenta de fora. Rui escolhe o modelo que sugere filmes, e troca de modelo sem pedir licença. É o critério de sempre: o que cruza times sobe, e o resto fica com quem faz.

## Quando não separar os papéis
**Três pessoas em uma sala.** Com o time inteiro ouvindo tudo, a conversa resolve. Combine só duas coisas: quem desempata e quem fala com quem está fora.

**Descoberta no começo.** Enquanto ninguém sabe o que construir, separar produto de técnica atrasa o aprendizado. Decidam juntos e marquem a data em que as perguntas serão distribuídas.

**Crise em andamento.** Durante um incidente, uma pessoa comanda todas as perguntas, por poucas horas, e devolve o comando quando ele acaba.

**Para curar desconfiança.** Se duas áreas não se falam, uma tabela de papéis vira munição. A conversa difícil vem antes, e está em [aula:conversadificil].

# agora
## Para segunda-feira: trinta minutos com as decisões do mês
1. **Cinco minutos, sozinhos.** Cada pessoa escreve três decisões do último mês que travaram, voltaram ou surpreenderam alguém.
2. **Cinco minutos, juntar.** Tirem as repetidas. Fiquem com cinco.
3. **Dez minutos, perguntar.** Para cada uma: que pergunta é? Usem a escada de cinco degraus. Só depois escrevam um nome.
4. **Cinco minutos, procurar toques.** Que par de decisões só melhora se mudar junto? Marquem uma conversa para ele.
5. **Cinco minutos, registrar e publicar.** Quatro campos por linha, onde quem está fora do time também veja.

O registro da rede de cinemas fictícia ficou assim:

| Decisão | Pergunta | Quem responde | Até quando |
|---|---|---|---|
| Ordem dos pedidos | Produto | Olga | Revisão em seis meses |
| Formato do ingresso digital | Arquitetura | Nara, depois de ouvir Rui e a portaria | Enquanto houver um só time |
| Data da troca | Projeto | Bento, com a diretoria | Até a troca terminar |
| Biblioteca de datas | Técnica | Quem fizer | Sempre |

Repare na última linha. "Quem fizer" é uma resposta completa: diz que ninguém precisa pedir. Um registro só com nomes de chefia é sinal de que as decisões pequenas estão subindo sem necessidade.

## A carta de um papel, em seis linhas
Quando a mesma pergunta gera confusão duas vezes, escreva uma carta curta. Esta é a de Nara, da rede de cinemas:

1. **A pergunta que eu respondo:** o que afeta outro sistema ou custa mais de um mês para desfazer.
2. **O que eu escolho:** formatos trocados entre sistemas, contratação de serviço novo, onde cada dado mora.
3. **O que eu não escolho:** ordem dos pedidos, datas, como cada pessoa escreve a parte dela.
4. **Quem eu ouço antes:** quem vai fazer e quem vai receber do outro lado. No caso do ingresso, Rui e a portaria.
5. **Em quanto tempo:** dois dias úteis. Passou disso, quem pediu segue com a opção que propôs.
6. **Até quando:** revisão em março, ou quando houver um segundo time.

A terceira linha é a que mais evita brigas, porque quase ninguém a escreve. A quinta impede que o papel vire fila: o silêncio passa a ter um resultado conhecido, e ele favorece quem está com a mão no trabalho. Use essa regra só no que dá para desfazer; para o que é caro, o silêncio não pode valer como sim.

## Três frases para usar em reunião
**Quando duas pessoas dizem coisas diferentes ao time:** "Antes de escolher a resposta, vamos escolher a pergunta. Isto é sobre o que vale mais, sobre a data ou sobre como fazer?"

**Quando ninguém responde:** "Vou carregar esta decisão até quinta. Se até lá não aparecer dono, levo à diretoria com duas opções."

**Quando você acumula papéis:** "Falando como projeto, junho não cabe. Falando como produto, eu cortaria a venda de pipoca e manteria junho."

## Exercícios
::: exercicio 1. Básico: que pergunta é esta?
Classifique em produto, projeto, técnica ou arquitetura e diga o que o fez decidir: (a) usar ou não o mesmo cadastro de clientes que a loja da rede; (b) trocar a cor do botão de compra; (c) contratar duas pessoas até o Natal; (d) dividir uma função longa em três; (e) deixar de vender ingresso por telefone.
:::
::: solucao
(a) Arquitetura: outro sistema passa a depender da escolha, e voltar custa caro. (b) Técnica ou produto, conforme a razão. Se é para ficar legível, quem faz decide; se é para vender mais, é produto, e pede medida. (c) Projeto: dinheiro e data, dentro de um esforço com fim. (d) Técnica. (e) Produto: muda o que as pessoas conseguem fazer. Repare que alguém vai ficar sem alternativa, então a conversa com o suporte vem antes.

O item (b) é o mais útil. A **mesma** ação pertence a perguntas diferentes conforme o motivo. Por isso classifique o porquê, e não a tarefa.
:::
::: exercicio 2. Básico: propor, escolher, fazer, conferir
Rui diz: "a Nara tirou de mim a decisão do formato". Usando as quatro etapas de Fama e Jensen, escreva o que Rui mantém, o que perdeu e uma frase que Nara poderia dizer.
:::
::: solucao
Rui mantém a iniciativa, porque propõe opções, e a implementação. Perdeu a ratificação, que é escolher entre as opções quando elas afetam a portaria. A conferência passa a incluir a portaria. Uma frase possível: "Traga duas opções com o que cada uma custa ao aplicativo. Eu escolho pensando também no leitor, e digo o porquê por escrito. Se eu estiver errada sobre o aplicativo, me corrija antes." A frase dá a Rui uma influência real e deixa claro onde ela termina.
:::
::: exercicio 3. Intermediário: as decisões se tocam?
Para cada par, diga se é separável ou se precisa de conversa: (a) preço do ingresso e linguagem de programação; (b) prazo da entrega e quantidade de testes; (c) guardar ou não o CPF e a tela de cadastro.

Depois, para a tabela a seguir, com o ponto de partida em (A, X), diga se alguém sairia sozinho dali e qual é a melhor combinação.

| | X | Y |
|---|---|---|
| A | 5 | 7 |
| B | 3 | 10 |
:::
::: solucao
(a) Separável, na prática. (b) Precisa de conversa: encurtar o prazo muda quanto vale cada hora de teste. (c) Precisa de conversa, e com uma quinta voz: guardar dado pessoal tem regra legal, e a tela muda conforme a resposta.

Na tabela, quem escolhe a coluna sai sozinho: de X para Y, com A, o valor vai de 5 a 7. Depois, com Y fixo, quem escolhe a linha troca A por B e chega a 10, que é a melhor. Aqui, mudar um de cada vez funciona. A diferença para o exemplo da aula é que existe um caminho em que cada passo melhora. Quando ele existe, donos separados chegam lá, desde que o segundo **saiba** que o primeiro mudou.
:::
::: exercicio 4. Intermediário: juntar ou separar as filas
Duas pessoas decidem pedidos de compra. Cada uma recebe 2 por semana e resolve 4. Em filas separadas, o tempo médio entre chegar e sair é $1/(4-2) = 0{,}5$ semana. Com fila única e duas pessoas, a fórmula para dois atendentes dá $W = \mu / (\mu^2 - \lambda^2)$, em que $\lambda$ é a chegada por pessoa e $\mu$ é o ritmo de cada uma. (a) Calcule $W$ com $\mu = 4$. (b) Quanto mais lentas as duas podem ficar antes de a fila única perder?
:::
::: solucao
(a) $4/(16 - 4) = 0{,}333$ semana, contra 0,5. (b) Procuramos $\mu$ com $\mu/(\mu^2 - 4) = 0{,}5$, isto é, $\mu^2 - 2\mu - 4 = 0$, logo $\mu = 1 + \sqrt{5} \approx 3{,}24$. As duas podem ficar até cerca de 19% mais lentas. Acima disso, vale separar.

O número parece com os 18% do exemplo de quatro pessoas. É coincidência dos valores escolhidos: com mais folga ou menos folga, a virada muda. E a conta ignora o achado do pronto-socorro, em que ter paciente próprio **mudou** o ritmo.
:::
::: exercicio 5. Avançado: critique a afirmação
"Um estudo com 54 profissionais mostrou que times Scrum não precisam de arquitetura: só 11% têm uma pessoa arquiteta." A tabela do estudo traz 9 respostas de times Scrum. Aponte os problemas e escreva o que se pode dizer.
:::
::: solucao
(1) Onze por cento de nove é **uma** pessoa. (2) Não ter o cargo não é não precisar da decisão; o próprio estudo mostra pessoas arquitetas informais. (3) As respostas vieram de quem os pesquisadores encontraram em eventos e na internet, sobretudo na Polônia e em outros países europeus. (4) "Não precisa" é uma opinião de quem respondeu, e o estudo sugere que ela depende do que a pessoa já viveu.

O que se pode dizer: "nesta amostra pequena, cargos formais de arquitetura foram raros em times Scrum, e as decisões de arquitetura costumavam ficar com gente experiente sem o título" [@borowa2026arq, p. 7-13].
:::
::: exercicio 6. Avançado: desenhe uma decisão conjunta
A rede de cinemas quer que Nara (arquitetura) e Bento (projeto) decidam **juntos** a liberação de cada cinema para o sistema novo. Use as quatro peças do caso da aviação para desenhar a regra. Depois diga quando ela deveria deixar de ser conjunta.
:::
::: solucao
**Informações diferentes:** Nara sabe se o leitor daquele cinema funciona; Bento sabe se a equipe local foi treinada e se há estreia grande na semana. **As duas para ir, uma para não ir:** qualquer uma segura a liberação. **Empate definido:** sem acordo até quarta, o cinema continua no sistema antigo naquela semana, que é o lado seguro. **Hora de acabar:** aberta a venda, quem responde é a pessoa gerente do cinema, com o telefone de Nara.

A regra deve acabar quando a informação deixar de ser diferente. Se, depois de seis cinemas, as conferências de Nara e Bento couberem na mesma lista, uma pessoa confere a lista e o par se dissolve. Um controle que ninguém encerra vira fila.
:::
::: exercicio 7. De qualificação: a cooperativa que nomeou todo mundo
**O caso, fictício.** A cooperativa de crédito Serra Alta tem 60 mil associados e quatro times de tecnologia. Há oito meses criou quatro cargos por time: produto, projeto, líder técnica e arquitetura. Os dados:

- o tempo entre pedir e usar uma mudança passou de 31 para 44 dias;
- em uma pesquisa interna, 81% dizem que "sei qual é o meu papel", eram 52%;
- das 40 últimas decisões, 14 foram refeitas; em 9 delas, escopo e data tinham sido decididos em semanas diferentes;
- as quatro pessoas de arquitetura discordam entre si sobre o cadastro único, e cada time seguiu a sua;
- as pessoas de produto dizem que a diretoria muda a ordem por mensagem, à noite;
- a líder técnica de um time pediu demissão e escreveu que "respondia por tudo e não escolhia nada";
- a diretoria conclui que "faltam pessoas" e quer um quinto cargo, de coordenação;
- uma consultoria propõe o contrário: acabar com os cargos e deixar os times decidirem.

Escreva um parecer de até uma página: o que os dados mostram, o que recusar das duas propostas, o que fazer em seis semanas e como saber se funcionou.
:::
::: solucao
**O que um bom parecer reconhece.** A clareza de papel **subiu** e o resultado piorou. Os dois fatos são compatíveis: saber qual é o meu papel não diz quem decide quando dois papéis se tocam. É também o que a metanálise faria esperar, já que a ligação entre clareza e desempenho é pequena.

**Três problemas diferentes.** Nove das quatorze decisões refeitas são de escopo e data em separado: decisões que se tocam, sem lugar comum. O cadastro único cruza os quatro times e tem quatro donos: falta **uma** pergunta de arquitetura respondida acima do time. E a ordem mudada à noite mostra que a pessoa de produto tem o cargo e não a escolha; a carta de demissão descreve a mesma doença.

**O que recusar.** O quinto cargo acrescenta uma mesa sem mover nenhuma escolha. Acabar com os cargos pode acertar em um ponto, o de que quatro cargos por time talvez sejam demais, e não resolve o cadastro único nem a mensagem noturna: sem dono, a decisão de quem manda mais prevalece em silêncio.

**Seis semanas, resposta defensável A.** Conversa fixa de vinte minutos por semana entre produto e projeto, com a pergunta "o que só vale a pena se você também mudar?". Uma das quatro pessoas de arquitetura escolhe sobre o cadastro, por seis meses, ouvidas as outras três. A diretoria passa pedidos por um lugar só, e a pessoa de produto pode dizer não por escrito.

**Resposta defensável B.** Reduzir para dois papéis por time, produto e técnica, com projeto e arquitetura compartilhados entre os quatro. Custa uma conversa delicada sobre cargos já dados, e pede apoio de quem cuida de pessoas e do jurídico.

**Como saber.** Decisões refeitas por escopo e data separados, dias entre pedir e usar, e quantas vezes a ordem mudou fora do lugar combinado. A pesquisa de clareza sozinha enganaria de novo. O aumento de 31 para 44 dias pode ter outra causa: pergunte o que mais mudou há oito meses.

**Critérios de correção, 10 pontos.** Explica a clareza que sobe com o resultado que piora (2). Separa os três problemas (2). Identifica decisões que se tocam e propõe onde conversar (1). Trata as duas propostas com o que têm de bom (2). Enfrenta o poder da diretoria (1). Dá prazo e medida que não seja só opinião (1). Levanta causa rival para os 44 dias (1). Perde 2 pontos quem atribuir a demissão ao temperamento da pessoa.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Decisões que se tocam e têm donos separados são refeitas com mais frequência do que as outras?

**Método.** Escolha dois ou três times que registrem decisões. Reúna as últimas sessenta, com autorização. Duas pessoas, sem saber quais foram refeitas, classificam cada par de decisões vizinhas no tempo como separável ou não, com um guia escrito. Outra pessoa marca quais foram refeitas em até noventa dias.

**Medida.** Proporção de decisões refeitas nos dois grupos, concordância entre quem classifica e, para as que se tocam, se houve conversa conjunta.

**Análise.** Compare as proporções com intervalo de confiança. Com sessenta decisões, só uma diferença grande aparecerá: diga isso antes de coletar.

**Ameaças.** Decisões importantes tendem a se tocar **e** a ser refeitas, por serem importantes: registre o tamanho de cada uma. Times que registram decisões são mais organizados do que a média. E "refeita" pode ser aprendizado, e não erro: peça ao time que diga qual foi o caso. Consulte a sua instituição sobre a necessidade de comitê de ética.

# lembrar
## O que está em disputa hoje
::: debate Papéis definidos ou liderança que circula?
**Pelos papéis.** O HealthCare.gov mostra o que acontece quando ninguém de fora sabe a quem perguntar [@oig2016]. No pronto-socorro, ter paciente próprio encurtou o tempo, ao contrário do que a teoria previa [@song2015].

**Pela circulação.** Lideranças ágeis descrevem um comando que passa de mão em mão, e a pesquisa que as ouviu conclui que liderança é do time [@gren2022]. Papéis fixos envelhecem: a pessoa certa para uma decisão muda com o assunto.

**Onde cada lado tem razão.** O papel vence quando a decisão se repete e quando há gente de fora esperando resposta. A circulação vence no trabalho novo, dentro de um grupo pequeno que se fala todo dia. A estrutura do pronto-socorro reformado combinou as duas: papéis fixos, pessoas que mudam e uma tarefa inteira em comum [@valentine2015].
:::
::: debate O gerente de projeto ainda faz sentido em times ágeis?
**Não.** O guia não o menciona, e parte do trabalho dele passou ao time e ao Product Owner [@guia2020].

**Sim.** Estudos de campo continuam a encontrá-lo, facilitando, negociando e protegendo o time [@shastri2021]. Data e dinheiro não somem porque um método os ignora.

**Onde cada lado tem razão.** A **pergunta** de projeto existe sempre que há um esforço com começo, fim e promessa a alguém. O **cargo** depende do tamanho da promessa. Um time que entrega toda semana a quem usa, sem data externa, vive bem sem ele. Uma troca de sistema em trinta cinemas, não.
:::

## Três problemas em aberto, e como investigá-los
::: aberto Por que a clareza de papel se liga tão pouco ao desempenho?
A metanálise mostra uma ligação pequena para a ambiguidade e quase nenhuma para o conflito [@tubre2000]. Uma hipótese desta aula: a clareza que importa é a dos **outros** sobre mim, e os questionários medem a minha. **Método possível:** perguntar a cada pessoa do time quem responde por dez decisões reais, calcular a concordância do grupo e relacioná-la com o tempo de decisão. **Ameaça:** times que vão bem conversam mais, e a conversa pode causar as duas coisas.
:::
::: aberto Quem decide a arquitetura quando ninguém tem o cargo, e com que efeito?
Sabemos que existem pessoas arquitetas informais [@borowa2026arq]. Pouco se sabe sobre o que acontece quando elas saem. **Dado:** registros de decisão e histórico de código de times que perderam a pessoa reconhecida como referência. **Método:** comparar, antes e depois, o tempo e a reversão das decisões que cruzam times. **Ameaça:** pessoas saem de projetos que já iam mal.
:::
::: aberto Onde ficam as fronteiras quando parte do trabalho é feita por máquinas?
Participantes da pesquisa da Microsoft esperam uma troca de responsabilidades entre produto e engenharia [@ulloa2025, p. 10]. É previsão, e de uma empresa só. **Método possível:** acompanhar por um ano o registro de decisões de alguns times e ver se muda a **pergunta** que cada pessoa responde ou só a tarefa que faz. **Ameaça:** os cargos mudam de nome mais depressa do que as decisões mudam de mãos.
:::

## O que faria esta aula mudar de conclusão
A aula defende uma pessoa por decisão, escolhida pela pergunta, com conversa marcada para decisões que se tocam. Três resultados a fariam recuar.

Um experimento com times de software em que donos claros **não** encurtassem o tempo de decisão nem reduzissem retrabalho. O apoio mais forte que temos vem de um hospital.

Evidência de que decisões tomadas por duas pessoas, sem regra de empate, saem melhores em software do que as tomadas por uma. Pesquisas sobre decisão em grupo permitem imaginar isso para problemas novos e difíceis.

E a demonstração de que quase todas as decisões de um time se tocam. Se assim fosse, a separação seria mais ilusão do que economia, e o melhor desenho seria um grupo pequeno decidindo junto.

## Para guardar
- Procure a pergunta antes da pessoa: o que vale mais, até quando, como fazer, o que cruza times.
- O papel existe quando quem está **fora** sabe a quem perguntar.
- Propor, escolher, fazer e conferir são etapas. Muita briga acaba quando cada pessoa diz qual delas quer.
- Decisões que se tocam precisam de donos **e** de uma conversa marcada.
- Quem encontra uma decisão sem dono a carrega até achar um.
- O projeto acaba. No último dia, diga para quem vai cada decisão que ainda vai aparecer.
