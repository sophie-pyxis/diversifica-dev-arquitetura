# ideia
## Antes da primeira decisão existe outra: como se decide
A parte curta combinou três destinos para um pedido. Falta notar o que aquela conversa foi. Ninguém ali decidiu sobre contas. As pessoas decidiram **quem decidiria** e em que ordem as regras seriam lidas. É uma decisão de outra espécie, e quase toda organização a toma sem perceber.

A economia política deu a ela um nome de Estado. James Buchanan e Gordon Tullock, em 1962, separaram dois momentos: a escolha das regras, que chamaram de **constitucional**, e as escolhas feitas depois, sob aquelas regras. No primeiro, a pergunta não é "o que eu quero?", e sim "sob que regra eu aceito viver, sem saber em que lado estarei?" [@buchanan1962, cap. 6 e 7].

Elinor Ostrom chegou a uma separação parecida por outro caminho. Ela estudou como comunidades cuidam de um recurso comum, água de irrigação, pesca, floresta, sem dona única e sem um governo mandando em cada gesto. Seu quadro distingue a situação em que as pessoas agem, a situação em que escrevem as regras da ação e a situação em que decidem quem pode escrevê-las [@ostrom2009, p. 414].

::: definicao Fase Preliminar, nesta aula
É o trabalho de escolher e registrar **as regras sob as quais as decisões de arquitetura serão tomadas**: quem decide cada tipo de caso, com que princípios, com que parte do método, e quem pode mudar essas próprias regras. Termina quando pedidos reais passam pelas regras e chegam à mesa certa. A definição é nossa.
:::

```svg alt="Três andares empilhados: quem muda as regras, quem escreve as regras e quem decide o caso. Uma seta tracejada leva o caso difícil do andar de baixo ao de cima" legenda="Desça para aplicar, suba para corrigir. A fase Preliminar é o trabalho dos dois andares de cima, antes que o de baixo comece."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="14" y="16" width="330" height="66" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="28" y="43" font-size="17" text-anchor="start" fill="#c084fc" font-weight="700">Quem muda as regras</text><text x="28" y="66" font-size="15" text-anchor="start" fill="#e6edf3">a direção assina a carta da prática</text><path d="M180 82V92" stroke="#a9b7c6" stroke-width="2.5"/><path d="M180 98l-6-10h12z" fill="#a9b7c6"/><rect x="14" y="98" width="330" height="66" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="28" y="125" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">Quem escreve as regras</text><text x="28" y="148" font-size="15" text-anchor="start" fill="#e6edf3">quem é afetado participa</text><path d="M180 164V174" stroke="#a9b7c6" stroke-width="2.5"/><path d="M180 180l-6-10h12z" fill="#a9b7c6"/><rect x="14" y="180" width="330" height="66" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="28" y="207" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">Quem decide o caso</text><text x="28" y="230" font-size="15" text-anchor="start" fill="#e6edf3">equipe, fórum ou risco</text><path d="M344 213H372V49H354" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><path d="M345 49l12-6v12z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M344 213H372V49H350"/></circle><text x="200" y="286" font-size="15" text-anchor="middle" fill="#fb8b8b">o caso que não coube volta para o alto</text></svg>
```

O andar de cima é o que mais falta. Uma equipe escreve três regras, elas falham em um caso, e aparece a pergunta que ninguém respondeu: quem pode mudá-las? Se a resposta for "quem estiver com mais pressa", as regras duram até o primeiro pedido difícil.

## O que o método oficial põe nesta fase
Da 10ª edição do TOGAF, esta aula leu a parte introdutória. Ela apresenta a fase como o preparo para criar a capacidade de arquitetura, o que inclui adaptar a própria moldura e definir princípios [@togaf10, seção 3.4]. A parte que detalha os passos de cada fase não foi lida. Para ela, usamos quem a leu. Uma dissertação da PUC-Rio resume a fase, na versão 9.1, como as atividades de preparação que a direção precisa para começar, incluindo a definição de princípios e de uma moldura própria da organização [@chequer2013, p. 35]. Uma tese da Universidade de Tecnologia de Sydney a descreve como a montagem da prática, em que o método é ajustado às restrições de quem vai usá-lo [@kempegowda2018, p. 90]. A mesma tese sugere revisitá-la quando a organização se funde, encolhe ou se reorganiza [@kempegowda2018, p. 118].

Traduzimos isso em sete perguntas. A lista é da aula, e cabe em uma página.

| Pergunta | Sem resposta, o que acontece |
|---|---|
| Que parte da organização está dentro? | Cada reunião rediscute o tamanho |
| Quem pediu, e o que espera? | O primeiro resultado frustra alguém importante |
| Quem decide cada tipo de caso? | O caso vai para quem grita |
| Que princípios valem, e quais ganham em conflito? | Cada área cita o seu |
| Que partes do método ficam de fora? | A equipe preenche tudo por medo |
| Com que gente, tempo e dinheiro? | A arquitetura vira favor |
| Quem muda estas respostas, e quando? | Elas mudam no corredor |

Deixar partes de fora, a quinta pergunta, não trai o método. O próprio texto recomenda adaptar o ciclo à organização e avisa que não impõe uma ordem fixa às fases [@togaf10, seção 3.4]. A prática da autora responde com três verbos. É a escolha de quem trabalha com pouca gente, sem estudo que a teste.

| Verbo | Partes do método | No Banco Alameda |
|---|---|---|
| Usar | Princípios, visão, capacidades, dados e aplicações, tecnologia | Dois princípios e o desenho da abertura de contas |
| Adaptar | Oportunidades e plano; governança da implementação | Roteiro com riscos no lugar do processo inteiro; registro e fórum no lugar do contrato formal |
| Simplificar | Gestão da mudança | Revisão trimestral do roteiro; registro antigo marcado como substituído |

A linha do meio é a que mais muda de casa para casa. Se quem constrói é um fornecedor, ou se uma norma pede prova, o contrato formal volta.

O guia da série sobre montar a prática também existe, e vimos dele a ficha pública [@g184].

## Mandato, patrocínio e legitimidade não são a mesma coisa
Quem começa uma prática de arquitetura costuma dizer "temos apoio". A palavra esconde três coisas que podem faltar em separado.

- **Mandato** é o que está escrito: a decisão que a equipe pode tomar ou barrar.
- **Patrocínio** é uma pessoa com poder que gasta esse poder a favor do trabalho.
- **Legitimidade** é a disposição das outras áreas de aceitar a decisão mesmo quando perdem.

| O que há | O que falta | Como aparece no dia a dia |
|---|---|---|
| Mandato | Legitimidade | Todos pedem parecer e ninguém muda o plano |
| Patrocínio | Mandato | Tudo anda enquanto a diretora está no cargo |
| Legitimidade | Mandato | As equipes consultam, e o caso grave escapa |
| Mandato e patrocínio | Legitimidade | Exceções por atalho, cumprimento de fachada |

As definições são desta aula. O que a pesquisa mostra é que a falta de um deles deixa marcas próprias. Kristian Hjort-Madsen acompanhou doze órgãos federais dos Estados Unidos obrigados a planejar com arquitetura corporativa. Em três, a adoção ficou no papel, com efeito pequeno na rotina. Eram órgãos com gente responsável por tecnologia e com o planejamento exigido. Nenhuma daquelas áreas controlava o próprio orçamento, e as decisões de gastar aconteciam em outra sala, sem olhar a arquitetura [@hjortmadsen2009, p. 339-340].

A pergunta que vale uma Preliminar inteira sai desse caso: **a decisão de gastar passa por onde a arquitetura fala?** Se não passa, os princípios são literatura.

## "Pode usar o meu nome"
Uma rede fictícia tem 22 hotéis. Graça, vice-presidente de operações, patrocina a carta de decisões e dá a Otoniel, o arquiteto principal, a frase que todo mundo quer ouvir: "se alguém resistir, diga que fui eu".

Otoniel usa a frase três vezes em cinco semanas. Funciona no mesmo dia. Na terceira, a carta manda que a situação de cada quarto tenha uma fonte só, o sistema da recepção. Mirtes, que coordena a arrumação dos quartos, escreve: "ciente". No terceiro mês, ele visita os hotéis e descobre que 14 dos 22 mantêm uma planilha paralela. A regra é cumprida no papel por todos.

É a última linha da tabela acima: mandato, patrocínio e nenhuma legitimidade.

**A conversa que faltava.** Otoniel procura Mirtes sem citar ninguém.

- **Otoniel:** O que a planilha sabe que o sistema não sabe?
- **Mirtes:** Que o quarto foi recusado. Para o sistema, ele está pronto quando a camareira sai. A supervisora entra depois e devolve um em cada nove.
- **Otoniel:** Por que você não me disse isso em março?
- **Mirtes:** Você não perguntou. Você disse que era ordem da Graça.

A carta tinha um erro, e o nome emprestado o escondeu. **Quem invoca uma autoridade maior recebe a obediência e perde a objeção.** E a objeção era a informação que faltava à regra.

Gary Yukl e Bruce Tracey pediram a subordinados, pares e chefes que avaliassem como cada gerente os influenciava. Razões, inspiração e consulta foram as táticas mais eficazes para conseguir compromisso. Pressão, aliança com terceiros e invocar a regra ou o direito de mandar foram as menos [@yukltracey1992]. "Foi a Graça que mandou" usa as três últimas de uma vez. Lemos o resumo. É uma associação, e o caminho inverso é possível: talvez as pessoas recorram à ordem justamente quando o caso já está difícil. O quadro completo dessas táticas está em [aula:influencia].

### Quatro meses de patrocínio, e como gastá-los
Aí vem a notícia: Graça vai dirigir a operação de outro país. Sai em quatro meses. Não é azar raro. Nos órgãos que você verá em "Quebre de propósito", metade das pessoas que já tinham deixado o cargo ficou menos de dois anos e meio [@gao1893, p. 8].

Otoniel pode usar a frase mais vezes, enquanto ela vale. Ou pode listar o que só Graça consegue fazer e que continuará de pé sem ela.

| Pedido a Graça | Por que só ela | Continua sem ela? |
|---|---|---|
| Ligar para os 14 hotéis e mandar parar a planilha | Todos obedecem | Não |
| Pôr na aprovação de verba uma linha: "que decisão da carta isto cumpre?" | A verba é dela | Sim |
| Apresentar a carta a quem vai substituí-la, com Mirtes na sala | O convite tem o peso dela | Sim |
| Reconhecer em público que a regra dos quartos estava errada | O erro saiu em nome dela | Sim |

Ele leva os três últimos e deixa o primeiro de fora. A regra muda: a fonte é o sistema da recepção, **depois** da supervisora. As planilhas morrem quando ele tiver esse campo, em junho.

**O preço.** Até junho há duas fontes, contra um princípio que a carta traz em negrito. Graça ficou contrariada: queria deixar o assunto resolvido, e recebeu um pedido de desculpa para assinar. E a sucessora pode ler a carta e recusar. Otoniel prefere saber disso com Graça ainda no prédio.

Há um caso em que o nome deve ser usado sem demora: quando a regra protege alguém de dano e não há tempo de convencer. Nesse caso, quem patrocina fala pessoalmente. Recado é pouco para o que é grave.

::: exercicio O patrocinador que sai em sessenta dias
Seu patrocinador se aposenta em sessenta dias. Você tem três pedidos na gaveta: que ele cobre um diretor que não responde; que ele inclua a arquitetura na aprovação de contratos; que ele elogie a sua equipe na festa de fim de ano. Escolha um, escreva o pedido em quatro frases e diga o que fará com os outros dois.
:::
::: solucao
O segundo muda um processo, e continua de pé. Uma versão: "Em sessenta dias, a carta perde a sua voz e fica só com o que estiver escrito. Peço uma linha no formulário de contratos: que decisão da carta este contrato cumpre. Quem responde é a área que pede, e não nós. Pode assinar comigo e com quem vai ficar no seu lugar?". O diretor que não responde merece uma visita sua, para saber por quê. O elogio, peça já e em particular: que ele diga a cada pessoa o que viu.

**Correção, de 0 a 5.** Escolhe o que sobrevive à saída (2). Inclui quem vai suceder (1). Não gasta o nome dele em uma briga que ainda é sua (1). Diz o custo para quem vai preencher a linha (1). A versão acima perde o último ponto: não fala do trabalho novo.
:::

**Um degrau acima.** Quem é principal conta quantas vezes usou o nome de outra pessoa no trimestre. Se o número sobe, a carta está perdendo força própria. Graça, do lugar dela, tem uma pergunta mais incômoda: por que ofereceu o nome, e não a presença? "Diga que fui eu" custa uma frase e deixa o arquiteto sozinho com a raiva. Uma hora na sala com Mirtes, em março, teria mostrado o quarto recusado antes de a regra sair.

## Nem todo efeito sobre os outros pede uma decisão coletiva
É tentador mandar ao fórum tudo o que afeta mais alguém. Buchanan e Tullock discordam com um exemplo doméstico. A cor do carro da sua colega afeta um pouco o seu dia. Ainda assim, você prefere que ela escolha sozinha, porque a alternativa seria uma assembleia sobre cores que também alcançaria o seu carro [@buchanan1962, cap. 5].

O argumento tem duas partes. Primeiro, deixar a decisão com cada pessoa tem um custo para as outras, o **custo externo**. Segundo, decidir em conjunto custa tempo, conversa e barganha. A existência do primeiro custo **não é suficiente** para justificar o segundo. Só vale reunir quando o dano evitado é maior que o esforço de chegar ao acordo [@buchanan1962, cap. 5 e 6].

É a regra 3 da sua primeira passada, com fundamento. "Nos outros casos, decide a própria equipe" inclui muita coisa que toca de leve em outras equipes. Uma Preliminar que manda ao fórum qualquer efeito alheio confunde existir efeito com valer a pena.

## A teoria rival: as regras emergem, e escrever antes engessa
Há uma objeção séria a tudo isto. Práticas que funcionam muitas vezes não nasceram de uma carta de fundação. Nasceram de gente que resolveu casos, ganhou confiança e só depois escreveu o que já fazia. Escrever antes seria adivinhar.

A pesquisa dá munição aos dois lados. Hjort-Madsen conclui que a adoção da arquitetura corporativa tende a **reforçar** os arranjos de poder que já existem, e que a transformação só apareceu onde uma reforma maior já estava em curso [@hjortmadsen2009, p. 1]. Se é assim, uma carta não cria autoridade. Três pesquisadoras e pesquisadores finlandeses, depois de ouvir 54 especialistas, recomendam não se perder em afinar o método e cuidar de compromisso e entendimento [@seppanen2018, p. 56].

Do outro lado, Ostrom comparou comunidades que duraram com comunidades que ruíram. As que duraram tinham limites claros de quem participa, modo combinado de mudar as regras, vigilância e um lugar rápido e barato para resolver conflito [@ostrom2009, p. 422]. As regras vinham de quem as usava, e não de fora. Uma revisão de mais de cem estudos apoiou essa lista em cerca de dois terços dos casos; parte do restante criticou a leitura rígida dela [@ostrom2009, p. 422-423].

A síntese que propomos para o trabalho: **escreva pouco e cedo, com quem será afetado, e marque a data em que vai corrigir**. Três regras e dois princípios testados com casos aguentam. Um manual de quarenta páginas aprovado antes do primeiro caso é uma aposta em adivinhação.

## Quando refazer a fundação
A fase tem "preliminar" no nome e não acontece uma vez só. Quatro acontecimentos pedem que a carta seja reaberta, e os quatro têm data, de modo que dá para marcá-los na agenda.

- **Muda quem patrocina.** A pessoa nova lê a carta na primeira semana e diz se a sustenta. Silêncio dela não é apoio.
- **Muda o alcance.** Uma fusão, uma venda, uma área que entra.
- **Muda a norma.** Um controle que era escolha vira obrigação, e o peso dele sobe.
- **A regra parou de decidir.** Um trimestre em que nenhum caso difícil passou pela carta mostra que as decisões acharam outro caminho.

Fora disso, resista. Uma carta reaberta a cada derrota deixa de ser regra, e a próxima pessoa contrariada saberá o que fazer.

## O que fica com as aulas vizinhas
Como escrever um bom princípio está em [aula:principios]. Os quatro sentidos de "responsável" e a passagem da decisão estão em [aula:quemdecide]. A carta de direitos de decisão por tipo de assunto está em [aula:cobit], e o funcionamento do fórum em [aula:board]. O que cortar do método é tema de [aula:tailoring]. Aqui ficamos com o ato de **fundação**: em que momento combinar, com quem, quanto combinar, como testar o que foi combinado e o que acontece quando a regra muda no meio do jogo.

# imagine
## O prédio acerta no alcance
A sala, a fachada e a viga ensinam a ideia central: o tamanho do grupo que decide acompanha o alcance do efeito. E ensinam a exceção. Na viga, não adianta aumentar o grupo. Cem vizinhos de acordo não seguram uma laje. Há decisões que dependem de número de pessoas e há decisões que dependem de **quem sabe e responde**. O fórum é do primeiro tipo; a autoridade de risco, do segundo.

## O que a planta não mostra
**O condomínio já existia.** Quem compra um apartamento recebe uma convenção pronta e aceita as regras ao assinar. Em uma empresa, as pessoas estavam lá antes da regra, já decidiam, e a Preliminar pede que algumas deixem de decidir. O que o prédio apresenta como instalação é, na empresa, uma perda para alguém.

**A parede engana.** No prédio, sala e fachada se distinguem no olho. Num banco, quase ninguém sabe na hora se um campo de tela é sala ou viga. O pedido "mudar o texto do aceite" parece cor de parede e pode ser estrutura, se o texto sustenta um consentimento. Por isso a regra precisa de casos, e não só de definições.

**Falta a síndica.** A história conta quem decide e cala sobre quem recebe o pedido, reconhece o tipo e o leva à mesa certa. Esse trabalho sem glamour decide se a convenção é lida ou emoldurada.

**Quem mora de aluguel não vota.** Muita gente vive as consequências da assembleia sem ter assento nela. Em arquitetura, são a pessoa que atende no balcão, a terceirizada que opera a fila e a cliente. Pergunte, ao escrever a lista de quem decide, quem está morando ali e não aparece.

# preveja
## Quem já sabe de que lado está lê outra regra
O pedido C tem uma resposta escrita, e em uma reunião de verdade haveria duas opiniões sinceras. A pessoa do canal leria "afeta várias equipes, é do fórum". A pessoa do risco leria "toca controle, é minha". Nenhuma estaria fingindo.

A psicologia chama isso de **viés em causa própria**. Linda Babcock, George Loewenstein e Samuel Issacharoff deram o mesmo processo judicial, com as mesmas 27 páginas, a pares de estudantes de administração. Um recebia o papel de quem processa, o outro, o de quem é processado. Os dois tinham de prever a sentença e tentar um acordo. No grupo sem intervenção, quem processava previu em média cerca de 21,8 mil dólares **a mais** que a outra parte, e 35% dos pares não fizeram acordo, mesmo pagando caro por isso [@babcock1997, p. 917-919].

No outro grupo, cada pessoa escreveu, antes de negociar, os pontos fracos do **próprio** caso. A distância entre as previsões caiu para menos de 5 mil, e só 4% ficaram sem acordo [@babcock1997, p. 918-919]. Eram 49 pares, estudantes, valendo nota. O efeito é grande, e convém esperar um menor entre diretorias com anos de história.

Há duas lições para a Preliminar. A primeira é de **calendário**. Combine a regra antes de existir um caso com nome e dono, enquanto ninguém sabe de que lado estará. É a condição que Buchanan e Tullock supõem para uma boa regra [@buchanan1962, cap. 7]. A segunda é de **método**: se o caso já existe, peça a cada área que escreva o melhor argumento contra a própria posição, e só depois discuta a regra.

::: exemplo Três frases que denunciam a regra feita sob medida
"Vamos definir que integrações críticas ficam com a nossa área." Pergunte qual integração a pessoa tem em mente. "O fórum decide, exceto em projetos estratégicos." Pergunte quem declara um projeto estratégico. "Essa regra vale a partir do próximo." Pergunte qual é o atual. As três podem ser justas. Todas pedem um caso contrário para teste: a regra ainda pareceria boa se beneficiasse a outra área?
:::

## O obstáculo esperado e o obstáculo encontrado
Diante de uma prática que não anda, a previsão habitual é "falta método" ou "falta ferramenta". A pesquisa finlandesa com 54 especialistas perguntou item por item. A inadequação do método foi o item **menos** importante: 24% o encontraram, e 3% o consideraram um grande desafio. No topo estava o entendimento fraco do propósito e das metas. Entre os comentários, aparece o mandato estreito, com a arquitetura vista como ocupação do pessoal de informática [@seppanen2018, p. 51-52].

O contexto torna o achado mais forte. Na Finlândia, a lei obriga o setor público a usar arquitetura corporativa. Das organizações representadas na pesquisa, 85% tinham começado e 17% tinham concluído a adoção [@seppanen2018, p. 50]. A obrigação produz começo. Terminar depende de outra coisa. A amostra é pequena e de pessoas ligadas ao tema, o que os autores reconhecem [@seppanen2018, p. 55].

| Previsão comum | O que a evidência sugere conferir |
|---|---|
| "Precisamos escolher a moldura certa" | As pessoas sabem dizer para que serve? |
| "Precisamos de apoio da direção" | A direção já disse não a alguém por causa disto? |
| "Precisamos de um fórum" | O dinheiro passa por ele? |
| "Precisamos de treinamento" | Quem decide mudou alguma decisão depois do último? |

## Escreva a previsão antes de publicar a carta
A sua equipe também tem previsões sobre a própria carta, só que ninguém as anotou. Faça isso em cinco minutos, no dia da assinatura. Cada pessoa escreve, sem mostrar às outras, três números para o primeiro mês: que parte dos pedidos vai parar na equipe, no fórum e no risco; quantos vão voltar por estarem na mesa errada; e quantos ninguém saberá classificar.

Guarde os papéis e abra em trinta dias. Se quase todo mundo previu 70% na equipe e o registro mostra 30%, as marcas estão largas demais, e a delegação virou papel. Se ninguém previu dúvidas e apareceram doze, faltam exemplos. Se os números bateram, ótimo, e desconfie um pouco: talvez os pedidos difíceis nem tenham sido registrados.

O valor do exercício está na divergência entre as pessoas. Uma previsão de 80% e outra de 20%, para a mesma regra, mostram que duas pessoas da mesma sala assinaram cartas diferentes. É mais barato descobrir isso antes do primeiro caso.

## Ninguém prevê o efeito de uma regra lendo a regra
Uma regra de decisão parece neutra até encontrar pessoas. O caso brasileiro que você verá em "Quebre de propósito" é o de uma assembleia de políticas e políticos profissionais, que aprovou um regimento e só meses depois percebeu o que ele produzia. A cientista política que estudou o episódio considera plausível que as consequências não tenham sido antecipadas por inteiro, por se tratar de um procedimento novo [@gomes2006, p. 206].

Se elas e eles não previram lendo, sua equipe também não vai. A saída é parar de ler e **passar casos** pela regra. É o assunto da próxima parte.

# rodar
## Teste a regra com todos os casos possíveis
Três pedidos mostraram que a regra funciona em três situações. Quantas existem? Se um pedido pode ter ou não cada uma de quatro marcas, são $2^4 = 16$ combinações. Ninguém as percorre de cabeça, e quase todas as falhas de uma regra moram em uma combinação que não foi imaginada.

O teste usa três regras com peso e quatro marcas. Primeiro, conte em quantas combinações mais de uma regra serve. Depois inverta a ordem da lista e veja quantas respostas mudam, em dois modos de ler: "a primeira que serve" e "a mais séria vence". Por fim, procure uma marca sem regra.

As três regras da carta têm estes pesos, e a lista está nesta ordem:

| Ordem na página | Marca | Quem decide | Peso |
|---|---|---|---|
| 1ª | controle | risco | 3 |
| 2ª | equipes | fórum | 1 |
| 3ª | gasto alto | diretoria | 2 |

A quarta marca é dado pessoal, e nenhuma regra fala dela. Só há disputa quando o pedido tem ao menos duas das três marcas com regra. São quatro casos, e cada um aparece duas vezes, com e sem dado pessoal: 4 × 2 = 8 das 16 combinações.

| Marcas do pedido | Primeira que serve, na ordem da página | Primeira que serve, na ordem inversa | A mais séria, em qualquer ordem |
|---|---|---|---|
| controle e equipes | risco | fórum | risco |
| controle e gasto alto | risco | diretoria | risco |
| equipes e gasto alto | fórum | diretoria | diretoria |
| controle, equipes e gasto alto | risco | diretoria | risco |

Compare a segunda coluna com a terceira, linha por linha. Depois olhe a quarta, que tem uma resposta só.

Em metade das combinações há disputa entre regras. Lendo pela primeira que serve, **todas** essas oito respostas mudam quando alguém reorganiza a página. Lendo pela mais séria, nenhuma. E aparece uma lacuna: um pedido que só envolve dado pessoal cai na equipe por falta de regra, e não porque alguém decidiu isso. Pode até ser a escolha certa. Ela precisa ser uma escolha.

::: experimento Faça com a sua carta, em vinte minutos
Escreva as marcas que sua organização usa, de três a cinco. Liste as combinações de duas marcas; com cinco marcas, são dez. Para cada uma, peça a duas pessoas de áreas diferentes que escrevam, sem conversar, quem decide. Onde as respostas divergirem, há disputa que a carta não resolveu. Onde as duas escreverem "não sei", há lacuna. O exercício é da aula, e as divergências costumam surpreender quem escreveu a carta.
:::

## Quantas áreas precisam concordar
Mandar para o fórum é uma coisa. Outra é o fórum exigir que todas as áreas concordem. Buchanan e Tullock desenharam a escolha com duas curvas. Conforme mais gente precisa concordar, cai o dano que alguém sofre por ter ficado de fora, e sobe o esforço de chegar ao acordo. A melhor regra é a que minimiza a **soma**, e por isso ela muda com o tipo de decisão [@buchanan1962, cap. 6].

O esforço não sobe em linha reta. Perto da unanimidade, cada pessoa percebe que seu sim é indispensável e pode cobrar por ele. A negociação vira disputa de teimosia [@buchanan1962, cap. 6].

O exemplo usa nove áreas e fórmulas inventadas com essa forma. O dano a quem ficou de fora é $D(1-k/9)^2$, e o esforço, $2k^2/9$, em que $k$ é o número de áreas que precisam concordar.

Faça a conta para a fonte única do status, com dano $D = 12$. Quando 4 áreas concordam, o dano é 12 × (5/9)² = 3,7, e o esforço, 2 × 16 ÷ 9 = 3,6. A soma dá 7,3.

| Áreas que concordam | Dano a quem ficou de fora | Esforço | Soma |
|---|---|---|---|
| 1 | 9,5 | 0,2 | 9,7 |
| 2 | 7,3 | 0,9 | 8,1 |
| 3 | 5,3 | 2,0 | 7,33 |
| 4 | 3,7 | 3,6 | 7,26 |
| 5 | 2,4 | 5,6 | 7,9 |
| 6 | 1,3 | 8,0 | 9,3 |
| 7 | 0,6 | 10,9 | 11,5 |
| 8 | 0,1 | 14,2 | 14,4 |
| 9 | 0 | 18,0 | 18,0 |

A soma quase empata entre 3 e 4 áreas. As outras duas decisões usam a mesma conta com danos diferentes:

| Decisão | Dano $D$ | Melhor número de áreas | Custo no melhor ponto | Custo com uma só | Custo com todas |
|---|---|---|---|---|---|
| Ordem dos campos | 1 | 1 | 1,0 | 1,0 | 18 |
| Fonte única do status | 12 | 4 | 7,3 | 9,7 | 18 |
| Conta sem verificação | 120 | 8 | 15,7 | 95 | 18 |

```svg alt="Três curvas. O dano a quem ficou de fora cai conforme mais áreas concordam, o esforço de acordo sobe, e a soma tem o ponto mais baixo em 4 áreas" legenda="Caso da fonte única do status, com números inventados. Siga a linha cheia até o ponto amarelo: menos áreas machucam alguém, mais áreas travam."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><path d="M50 226H370" stroke="#2b3a4d"/><text x="42" y="231.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><path d="M50 180H370" stroke="#2b3a4d"/><text x="42" y="185.0" font-size="15" text-anchor="end" fill="#a9b7c6">5</text><path d="M50 134H370" stroke="#2b3a4d"/><text x="42" y="139.0" font-size="15" text-anchor="end" fill="#a9b7c6">10</text><path d="M50 88H370" stroke="#2b3a4d"/><text x="42" y="93.0" font-size="15" text-anchor="end" fill="#a9b7c6">15</text><path d="M50 42H370" stroke="#2b3a4d"/><text x="42" y="47.0" font-size="15" text-anchor="end" fill="#a9b7c6">20</text><text x="58" y="248" font-size="16" text-anchor="middle" fill="#a9b7c6">1</text><text x="172" y="248" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">4</text><text x="362" y="248" font-size="16" text-anchor="middle" fill="#a9b7c6">9</text><polyline points="58,138.8 96,159.2 134,176.9 172,191.9 210,204.2 248,213.7 286,220.5 324,224.6 362,226.0" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><polyline points="58,224.0 96,217.8 134,207.6 172,193.3 210,174.9 248,152.4 286,125.8 324,95.2 362,60.4" fill="none" stroke="#6aaeff" stroke-width="3" stroke-dasharray="2 4"/><polyline points="58,136.7 96,151.0 134,158.5 172,159.2 210,153.1 248,140.1 286,120.4 324,93.8 362,60.4" fill="none" stroke="#34d399" stroke-width="3"/><path d="M172 159V228" stroke="#facc15" stroke-width="2" stroke-dasharray="3 3"/><circle cx="172" cy="159" r="7" fill="#facc15"/><text x="66" y="56" font-size="15" text-anchor="start" fill="#fb8b8b">dano a quem ficou de fora</text><text x="66" y="78" font-size="15" text-anchor="start" fill="#6aaeff">esforço para chegar ao acordo</text><text x="66" y="34" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">soma dos dois</text><text x="210" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">áreas que precisam concordar, de 9</text></svg>
```

Três decisões, três regras. A ordem dos campos fica com uma área. A fonte única do status pede quatro das nove, talvez as que leem ou escrevem o status. A conta sem verificação pede quase todas. Repare no custo do erro. Aplicar unanimidade à ordem dos campos custa 18 onde bastaria 1. Aplicar decisão isolada à conta sem verificação custa 95 onde caberia 15,7.

::: limite O que a conta esconde
Os números são inventados; a forma das curvas é o argumento. O modelo trata as áreas como iguais, e na vida real a pergunta costuma ser **quais** quatro, e não quantas. Ele também não serve para a viga: quando a decisão depende de conhecimento ou de responsabilidade legal, somar concordâncias não substitui a pessoa que responde. Foi por isso que a primeira passada mandou o controle para a autoridade de risco, e não para um quórum maior.
:::

## Ter voto não é ter poder
Se o fórum vota, a Preliminar precisa dizer quanto vale o voto de cada área. Duas fórmulas aparecem em quase toda conversa: um voto para cada uma, ou votos conforme quem paga. A segunda parece justa e esconde uma surpresa.

Dennis Leech estudou o Fundo Monetário Internacional, em que os votos seguem a contribuição de cada país. A capacidade de influir em uma decisão **não** é igual à fração dos votos. Nas decisões comuns, o maior contribuinte tinha bem mais poder que os seus 17%. Nas que exigem 85%, os mesmos 17% davam um veto, e o órgão inteiro perdia capacidade de decidir [@leech2002, p. 1-2].

Dá para medir o poder contando em quantas combinações o voto de uma área é **decisivo**: com ela a proposta passa, sem ela não. Vamos comparar votos conforme o custeio com os mesmos votos limitados por um teto. As áreas e os números são inventados.

Comece pelos votos conforme quem paga. São 100 votos, e a proposta passa com 51. O canal tem 50 e precisa de mais alguém. As outras três áreas juntas somam 26 + 22 + 2 = 50 e não passam sem ele. O canal é decisivo em 7 combinações: com crédito, com operações, com risco, com cada um dos três pares e com os três juntos. Cada uma das outras é decisiva em uma só, quando está sozinha ao lado do canal. O total é 7 + 1 + 1 + 1 = 10.

| Área | Votos, sem teto | Vezes em que decide | Poder |
|---|---|---|---|
| Canal | 50 (50%) | 7 | 70% |
| Crédito | 26 (26%) | 1 | 10% |
| Operações | 22 (22%) | 1 | 10% |
| Risco | 2 (2%) | 1 | 10% |

Agora ninguém pode ter mais de 30 votos. O total cai para 80, e a maioria, para 41. Duas das três áreas grandes já bastam: 56, 52 ou 48 votos. Cada área grande decide em 4 combinações: com cada uma das outras duas, com e sem o risco.

| Área | Votos, com teto de 30 | Vezes em que decide | Poder |
|---|---|---|---|
| Canal | 30 (38%) | 4 | 33% |
| Crédito | 26 (32%) | 4 | 33% |
| Operações | 22 (28%) | 4 | 33% |
| Risco | 2 (2%) | 0 | 0% |

No primeiro arranjo, o canal tem metade dos votos e 70% do poder. Crédito, com 26%, e risco, com 2%, têm **o mesmo** poder: cada um só serve para completar a maioria do canal. O teto corrige o exagero, e as três áreas grandes ficam iguais. E produz outro efeito, que ninguém pediu: o voto do risco nunca mais decide nada. Ele continua na mesa, com assento, crachá e poder zero.

Duas conclusões para a carta. Mudar o teto ou a maioria muda quem manda, mesmo sem mexer nos votos, e por isso **a regra precisa ser testada no papel antes de ser assinada**. E um controle obrigatório não se protege com voto. Protege-se com a regra de peso 3, que o tira da votação. A ideia de medir poder pela posição em que alguém vira o resultado, com outra conta, está em [aula:stake].

## Quanto vale a semana de preparo
A parte curta cobrou o preço da fase: uma semana antes do primeiro desenho. Ela se paga? Depende de quantas decisões virão e de quantas iriam para a mesa errada.

Seja $P$ o custo do preparo em horas, $n$ o número de decisões, $e$ o custo de uma decisão que vai para a mesa errada e volta, e $p_0$ e $p_1$ a proporção delas antes e depois da regra. O preparo compensa quando

$$ n\,(p_0 - p_1)\,e > P $$

Suponha cinco pessoas, por cinco dias, com seis horas por dia: 5 × 5 × 6 = 150 horas de preparo. Cada decisão que vai para a mesa errada custa 30 horas.

| Decisões na mesa errada | O preparo se paga com | Saldo com 6 decisões | Saldo com 40 decisões |
|---|---|---|---|
| de 35% para 10% | 150 ÷ (0,25 × 30) = 20 decisões | 45 − 150 = −105 horas | 300 − 150 = +150 horas |
| de 15% para 10% | 150 ÷ (0,05 × 30) = 100 decisões | 9 − 150 = −141 horas | 60 − 150 = −90 horas |

Troque os números pelos da sua organização. O ganho é sempre decisões × queda na proporção × horas por erro.

Com seis decisões pela frente, a semana de cinco pessoas é prejuízo nos dois casos. Uma conversa de uma hora resolveria. Com quarenta, e um terço delas indo para o lugar errado hoje, ela se paga com folga. E se só 15% se perdem, nem quarenta decisões bastam.

A conta explica por que a mesma fase é indispensável em um lugar e burocracia em outro. Também sugere a primeira tarefa. Antes de propor a Preliminar, **meça $p_0$**: pegue as vinte últimas decisões que envolveram mais de uma área e conte quantas foram a uma mesa e voltaram. Se forem duas, escreva cinco linhas e siga. O modelo é da aula, ignora decisões ruins tomadas na mesa certa e trata o erro como hora perdida, quando às vezes ele é uma multa.

# linhas
## Por que o peso resiste e a ordem não
A tabela de casos mostrou que "a primeira que serve" depende de como a página está arrumada. Dá para dizer exatamente quando, e a prova traz um efeito colateral que muda a forma de vigiar a regra.

Uma carta tem regras $1, \dots, m$. A regra $i$ olha uma marca $a_i$, aponta quem decide, $d_i$, e tem peso $w_i > 0$. Os pesos são todos diferentes, e quem decide também. Um pedido é um conjunto de marcas. Se nenhuma regra serve, decide a equipe, com peso zero. A leitura **pela mais séria** escolhe, entre as regras que servem, a de maior peso.

::: teorema O que cada leitura garante
(a) Na leitura pela mais séria, reordenar a lista nunca muda quem decide. (b) Nela, acrescentar uma marca a um pedido nunca o leva a uma mesa de peso menor. (c) A leitura pela primeira que serve coincide com ela em todos os pedidos possíveis se, e somente se, a lista está em ordem decrescente de peso.
:::
::: demonstracao
(a) O conjunto de regras que servem depende só do pedido. O maior peso desse conjunto é um só, porque os pesos são diferentes, e ele não depende da ordem em que os elementos são lidos.

(b) Com uma marca a mais, as regras que serviam continuam servindo, e talvez outra se junte. O maior valor de um conjunto que só ganhou elementos não diminui.

(c) Se a lista está em ordem decrescente, a primeira regra que serve é a de maior peso entre as que servem, e as leituras coincidem. Se não está, existem duas regras $i$ e $j$, com $i$ antes de $j$ e $w_i < w_j$. Tome o pedido que tem exatamente as marcas $a_i$ e $a_j$. A primeira leitura responde $d_i$; a segunda, $d_j$. Como são diferentes, as leituras discordam nesse pedido.
:::

A parte (c) dá um teste rápido para qualquer carta: olhe os pares vizinhos e pergunte qual dos dois é mais sério. A parte (b) parece só uma boa notícia. Leia de novo, do ponto de vista de quem pede. Se acrescentar marca só pode subir o pedido, **omitir marca só pode descê-lo**. Quem quer uma aprovação rápida ganha ao não declarar que toca um controle. A regra é sólida, e a declaração é o ponto fraco.

A primeira passada já avisava que quem pede precisa declarar com honestidade. A teoria mostra que isso não se resolve com apelo. Suponha que omitir poupe $g$ horas e que, quando descoberto, custe $m$ horas de retrabalho e explicação. Se uma fração $f$ dos pedidos decididos pela equipe é relida, omitir não compensa quando $f\,m > g$. Com $g = 20$ e $m = 200$, reler um em cada dez já empata a conta. O número é inventado, e a receita é prática: reler por sorteio, com o mesmo cuidado que se dá a um pedido do fórum, uma parte pequena do que **não** subiu.

::: limite Vigiar tem custo de confiança
Releitura por sorteio trata todo mundo igual e não acusa ninguém. Releitura por suspeita ensina a esconder melhor. E boa parte das omissões não é esperteza: é uma pessoa que não sabia que o texto do aceite era um controle. O resultado da releitura deve corrigir primeiro a lista de exemplos, e só depois as pessoas.
:::

## Um padrão técnico já deu nome às quatro leituras
Decidir quem pode acessar um arquivo é o mesmo problema em miniatura. Várias políticas servem ao mesmo pedido e se contradizem. O padrão aberto XACML, do consórcio OASIS, obriga quem escreve a política a declarar **como** as respostas se combinam, e oferece um cardápio [@xacml30, seção 2.3 e apêndice C].

| Combinação no padrão | O que faz | Equivalente em uma carta |
|---|---|---|
| Primeira aplicável | Vale a primeira regra que serve | A lista da primeira passada |
| Negação prevalece | Um "não" derruba todos os "sim" | Veto da autoridade de risco |
| Permissão prevalece | Um "sim" vence todos os "não" | Direito de seguir em emergência |
| Só uma aplicável | Se duas servem, é erro | Alçadas sem sobreposição |

A lição não está em copiar a linguagem do padrão. Está em perceber que ele **não deixa** alguém publicar regras sem dizer como resolver o conflito entre elas. A maioria das cartas de governança publica as regras e esquece essa linha. Escreva-a no alto: "se mais de uma regra servir, vale a mais séria; as demais áreas são avisadas".

A última linha da tabela é a mais ambiciosa. Alçadas que nunca se sobrepõem dispensam desempate. Em um banco, isso costuma ser impossível, porque risco e operação olham o mesmo pedido por lados diferentes. Quando alguém disser que desenhou alçadas sem sobreposição, peça a tabela das combinações.

## Quando ninguém responde, a carta responde
Toda alçada tem um buraco: o prazo que passa em silêncio. A lei brasileira da liberdade econômica escolheu um lado para certos atos públicos de liberação. Entre os direitos que ela lista está o de saber, na hora do pedido, o prazo máximo da análise. Vencido o prazo, o silêncio vale como **aprovação tácita**, com as exceções que a própria lei traz [@lei13874, art. 3º, IX].

As exceções ensinam mais que a regra. Uma delas afasta a aprovação por silêncio quando quem pede é agente público, ou parente próximo, e o pedido vai ao órgão em que trabalha [@lei13874, art. 3º, § 7º]. O legislador percebeu que, ali, o silêncio poderia ser combinado.

Leve a mesma tabela para a sua carta.

| Tipo de pedido | Vencido o prazo sem resposta | Motivo |
|---|---|---|
| Cruza equipes, dá para desfazer | Aprovado, com aviso às áreas | A demora custa mais que o erro |
| Cruza equipes, difícil de desfazer | Sobe para a direção | O fórum não deu conta, e alguém precisa saber |
| Toca controle obrigatório | Continua **negado** | Silêncio não é verificação |
| Pedido de quem faz parte da mesa | Nunca se aprova por silêncio | Quem julga não pode se beneficiar da própria demora |

A tabela é da aula, e a lei citada trata de atos da administração pública, e não de empresas. O ponto comum é que escolher o lado do silêncio é uma decisão de governo. Se a carta cala, quem escolhe é a sobrecarga da agenda.

## A regra que decide sobre as regras
O andar de cima do desenho pede uma resposta: quem muda a carta, e com que dificuldade? A Constituição brasileira é um bom modelo de resposta graduada. Uma lei comum muda por um caminho. A própria Constituição só muda por **três quintos** dos votos, em dois turnos, em cada Casa. E algumas matérias nem podem ser objeto de proposta que tenda a aboli-las, como o voto secreto e os direitos e garantias individuais [@cf1988, art. 60, § 2º e § 4º].

São três graus de rigidez no mesmo documento. Uma carta de arquitetura aguenta os mesmos três, em tamanho humano:

| Grau | Na Constituição | Na carta do Banco Alameda | Quem muda |
|---|---|---|---|
| Fácil | Lei comum | Exemplos e modelos de registro | A equipe de arquitetura |
| Difícil | Emenda | Regras e pesos | As áreas afetadas, com a direção |
| Fora do alcance | Cláusulas que não podem ser abolidas | Verificação exigida por norma | Ninguém de dentro |

O mesmo texto traz uma segunda ideia boa. As disposições transitórias marcaram uma **revisão** para depois de cinco anos da promulgação, por maioria absoluta, mais fácil que a emenda [@cf1988, ADCT, art. 3º]. Quem escreveu sabia que não sabia tudo, e combinou de antemão uma data em que mudar seria menos difícil. Uma carta de arquitetura faz o mesmo com uma linha: *vale por seis meses; em 15 de março, revisamos com os casos na mão*.

A revisão marcada resolve um impasse da fundação. Áreas desconfiadas aceitam uma regra imperfeita quando sabem que haverá um dia para corrigi-la. Sem essa data, cada uma briga pela regra perfeita agora, porque imagina que será para sempre.

## Um veto só funciona se quem veta não puder ser punido por vetar
"A autoridade de risco decide" cabe em quatro palavras. Fazer com que seja verdade exige mais. A norma do Conselho Monetário Nacional sobre gerenciamento de riscos mostra o quanto. Ela manda o banco indicar uma diretora ou um diretor para gerenciamento de riscos e, em volta do cargo, constrói proteções [@cmn4557, art. 44]:

- As atribuições precisam estar **escritas** no regimento.
- A pessoa atua de maneira independente e pode falar com o comitê de riscos, com quem preside a empresa e com o conselho **sem a presença da diretoria**.
- Tem acesso garantido à informação de que precisa.
- Pode ter outras funções, desde que não haja conflito de interesses.
- Quem nomeia e quem destitui é o **conselho de administração**, e não a diretoria que ela contraria.
- Se for destituída, o fato é divulgado, e as razões vão ao Banco Central.

Leia a lista ao contrário e ela vira um diagnóstico. Um veto é de fachada quando quem o exerce depende, para o bônus ou para o cargo, de quem pediu; quando recebe a informação filtrada; quando precisa pedir licença para subir o assunto; ou quando pode ser trocada em silêncio.

O detalhe da saída é o mais inteligente. Não se proíbe a destituição. Exige-se que ela tenha público e motivo. Em uma carta interna, isso cabe em uma linha: *a troca de quem ocupa este papel é comunicada ao fórum, com a razão*. A norma vale para instituições autorizadas pelo Banco Central, no enquadramento que ela define. Para saber o que se aplica à sua, procure a área jurídica ou de conformidade. A posição dessa função nas linhas de defesa está em [aula:tresLinhas].

## Criar o colegiado é a parte fácil
O decreto da Estratégia Federal de Governo Digital manda que cada órgão do Executivo federal institua um **comitê de governança digital**, ou colegiado equivalente, para deliberar sobre governo digital e uso de tecnologia. Os planos de cada órgão passam por ele. Os parâmetros para criá-lo ficaram para um ato posterior [@decreto12198, art. 5º e 6º].

É uma Preliminar por decreto, e tem uma virtude: impede que o assunto não tenha mesa. O texto não diz, nem poderia, o que faz a mesa funcionar em cada lugar: que pedidos chegam, quem fala por quem atende o público, o que acontece quando o comitê e o orçamento discordam. Quem recebe uma ordem dessas tem metade da Preliminar pronta. A outra metade são os casos.

## Quem escreve a regra muda o que ela vale
A lista de Ostrom traz uma condição que as cartas de governança costumam pular. Nas comunidades que duraram, **a maior parte das pessoas afetadas pela regra podia participar de escrevê-la e de mudá-la** [@ostrom2009, p. 422]. Traduza para o banco. Uma carta escrita só por arquitetas e arquitetos, por melhor que seja, chega às outras áreas como norma de fora.

Duas outras condições da lista merecem lugar na sua página. As sanções começam **leves** e crescem com a repetição. Existe um lugar **rápido, barato e próximo** para resolver conflitos [@ostrom2009, p. 422]. Compare com o que se vê nas empresas: a primeira falha gera uma apresentação à diretoria, e a dúvida de alçada espera o comitê do mês.

A transposição tem limite. Pescadoras e irrigantes dividem um recurso que se esgota e dependem dele para viver. As áreas de um banco dividem sistemas e respondem a uma chefia comum. O que se aproveita é a pergunta que a lista faz, e não a garantia de que o resultado se repete.

::: exemplo A mesa de quinze minutos
O Banco Alameda, fictício, criou um lugar para a dúvida "de quem é isto?". Todo dia, às 9h30, três pessoas ficam disponíveis por quinze minutos: uma de arquitetura, uma de risco e uma de operações, em rodízio. Elas não decidem o pedido. Decidem **para onde ele vai**, e escrevem uma linha. Nas primeiras semanas a fila tem dez dúvidas por dia. Quando cai para uma, os exemplos da carta já cobrem quase tudo, e a mesa passa a ser semanal. É a condição do lugar rápido e barato, no menor tamanho que conseguimos imaginar.
:::

## Quantos princípios cabem em uma fundação
A tentação da primeira semana é listar tudo o que se acredita. Kazem Haki e Christine Legner perguntaram a 26 especialistas o que pensavam dos princípios de arquitetura. Em uma escala de 1 a 5, a frase "devem ser poucos, para que se possa exigi-los e segui-los" recebeu 4,00. A ideia de que devem pesar nas decisões de projeto recebeu 4,38; na escolha de projetos, 4,31; e no **orçamento**, 4,08, com a maior discordância entre as pessoas [@haki2021, p. 1370].

A opinião de especialistas não é prova de efeito. Ela aponta, porém, para o mesmo lugar que os outros estudos desta aula: o dinheiro é o ponto em que a concordância acaba. Se um princípio não muda a escolha de um projeto, ele é uma preferência de engenharia com nome solene. Se muda, ele ainda poupa trabalho: sem princípio escrito, cada registro de decisão rediscute o mesmo fundamento, como mostra [aula:principios]. Escreva junto o que cada um encarece. O primeiro princípio do Alameda encarece toda campanha que promete conta na hora.

Para fundar, sugerimos **dois princípios, e no máximo quatro**, escolhidos por conflito, e não por importância. Pergunte: que discussão se repete aqui todo mês? O princípio que a resolveria entra na carta. "Os sistemas devem ser seguros" não resolve discussão nenhuma, porque ninguém é contra. "Nenhuma conta abre com verificação pendente" resolve, porque alguém quer o contrário. Os outros princípios podem nascer depois, dos casos, no ritmo que [aula:principios] descreve.

## A carta da equipe também precisa de um plano
A Preliminar reúne pessoas que vão trabalhar juntas. A psicologia organizacional estudou o efeito de escrever, no começo, como a equipe vai funcionar. John Mathieu e Tammy Rapp acompanharam 32 equipes de estudantes de MBA em uma simulação de empresa. As que mantiveram desempenho alto por mais tempo tinham as **duas** coisas: uma boa carta de convivência e um bom plano de como competir [@mathieu2009]. Lemos o resumo. Ele sustenta uma frase só, e ela é útil: acordo sobre como trabalhar, sem plano sobre o que fazer, não segurou o resultado.

Para uma equipe de arquitetura, a consequência é não sair da Preliminar só com regras. Saia com as regras e com o primeiro caso real na agenda, com data. O caso é o assunto da fase A, em [aula:fasea].

# quebre
## Uma assembleia mudou a regra no meio do jogo, e o jogo recomeçou
Entre 1987 e 1988, o Brasil escreveu a Constituição que vale até hoje. Antes de discutir qualquer artigo, a Assembleia Nacional Constituinte precisou de uma fase Preliminar: um regimento interno. A cientista política Sandra Gomes estudou o que esse regimento fez com o resultado, e o artigo dela é uma das melhores leituras que encontramos para quem monta governança [@gomes2006]. O interesse aqui é o mecanismo, e não o mérito dos lados.

O primeiro regimento era descentralizado. O trabalho começava em 24 subcomissões, subia para comissões temáticas e chegava a uma comissão de sistematização, que montava o projeto. Em novembro de 1987, o projeto tinha 496 artigos [@gomes2006, p. 197-200].

Aí apareceu o detalhe que ninguém tinha comentado. Pelo regimento, um trecho aprovado por poucas pessoas em uma comissão só podia ser retirado no plenário com **280 votos**, a maioria absoluta. Quem quisesse manter não precisava reunir nada. Quem quisesse mudar precisava reunir a metade da casa mais um [@gomes2006, p. 205 e 208]. Nem substituir um capítulo inteiro era permitido.

Um bloco insatisfeito com o projeto entendeu que o problema estava na regra e foi atrás dela. Em janeiro de 1988, um novo regimento foi aprovado por 290 votos a 16, com parte da casa fora do plenário em protesto [@gomes2006, p. 209]. Ele inverteu o ônus: a partir dali, **manter** qualquer trecho exigia os 280 votos [@gomes2006, p. 210].

```svg alt="Duas barras iguais, com 250 votos e a linha de corte em 280. Na primeira regra, o texto fica; na segunda, cai" legenda="As barras azuis são iguais. O que mudou foi quem precisa alcançar a linha amarela. O exemplo de 250 votos é hipotético; as regras são as de 1987 e de 1988."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="20" y="42" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Regra 1: 280 votos para mudar</text><rect x="20" y="54" width="360" height="34" rx="4" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><rect x="20" y="54" width="225" height="34" rx="4" fill="#6aaeff"/><text x="132" y="77" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">250 a favor</text><path d="M272 46V96" stroke="#facc15" stroke-width="3"/><text x="280.0" y="77" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">280</text><text x="20" y="110" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">o texto fica</text><text x="20" y="142" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Regra 2: 280 votos para manter</text><rect x="20" y="154" width="360" height="34" rx="4" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><rect x="20" y="154" width="225" height="34" rx="4" fill="#6aaeff"/><text x="132" y="177" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">250 a favor</text><path d="M272 146V196" stroke="#facc15" stroke-width="3"/><text x="280.0" y="177" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">280</text><text x="20" y="210" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">o texto cai</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">a mesma força, resultado oposto</text></svg>
```

O custo veio junto. As emendas anteriores, fora as populares, caíram. Mais de dez mil novas foram apresentadas. Questões que dividiam a casa ao meio corriam o risco de ficar sem maioria nenhuma, e o processo só andou quando as lideranças passaram a negociar o texto antes do voto [@gomes2006, p. 211]. O bloco que mudou a regra também não ganhou tudo o que esperava.

| O que aconteceu na assembleia | O que procurar na sua carta |
|---|---|
| Ninguém reparou, no começo, em quem precisava de 280 votos | Quem precisa agir para que algo mude? E para que fique? |
| A comissão que montava o texto não parecia com o plenário | Quem escreve a proposta representa quem a sofre? |
| A regra foi trocada quando já se sabia quem perderia | A data de revisão existe antes da briga? |
| Trocar a regra anulou o trabalho feito | O que acontece com as decisões tomadas pela regra antiga? |

A primeira linha é a que mais serve ao trabalho diário. Em toda carta existe um **lado que vence por silêncio**. "O fórum tem cinco dias para se opor; passado o prazo, está aprovado" e "o fórum tem cinco dias para aprovar; passado o prazo, volta" usam o mesmo fórum, o mesmo prazo e as mesmas pessoas. Os resultados são opostos. Se a sua carta não diz o que acontece quando ninguém responde, ela já escolheu um lado, e você não sabe qual.

Um estudo de caso, por melhor que seja, não prova que a regra causou o texto final. A própria autora registra a dificuldade de separar o peso das regras do peso dos valores das pessoas [@gomes2006, p. 218]. Mas ela mostra que as preferências medidas no começo não previam o resultado, e que a regra explica boa parte da diferença.

## Concorrentes tiveram de fundar uma governança comum
Montar regras entre áreas da mesma empresa já é difícil. O Open Banking brasileiro exigiu isso de concorrentes. Bancos grandes, cooperativas, instituições de pagamento e empresas de crédito digital precisavam decidir juntos os padrões de compartilhamento de dados, e cada padrão ajudava uns e pesava para outros. As normas do Banco Central deixam ver como a fundação foi feita, e depois refeita.

**Primeira versão, junho de 2020.** Uma circular criou uma estrutura **inicial** em três níveis: um conselho que delibera, um secretariado que organiza e grupos técnicos que propõem. O conselho tinha sete votos: três de instituições de conta e crédito, separadas por porte; três de pagamento e de crédito digital; e um de conselheira ou conselheiro independente. O Banco Central podia assistir, sem voto. A primeira tarefa do conselho era escrever o próprio regimento, que precisava ser público. E a circular marcava o dia em que o conselho teria de decidir a estrutura definitiva: até 25 de outubro de 2021 [@circ4032, art. 1º a 6º].

**Segunda versão, julho de 2024.** Uma resolução trouxe diretrizes para a estrutura permanente, que deveria funcionar até 2 de janeiro de 2025 [@resbcb400, art. 1º]. O número de votos na assembleia passou a acompanhar quanto cada instituição paga do custeio, com um **teto de 3%** para qualquer uma. Mudar o estatuto exige **quatro quintos** dos votos possíveis. O órgão de direção tem dez membros com voto, com lugares reservados por categoria [@resbcb400, art. 5º, 6º e 8º].

| Problema de fundação | Como as normas responderam |
|---|---|
| Quem tem mais dinheiro mandaria em tudo | Votos por categoria; depois, teto de 3% |
| Quem escreve as regras se protegeria | Uma cadeira independente; regimento público |
| A regra provisória viraria eterna | Data marcada para a estrutura definitiva |
| Mudar a regra seria tentador na primeira derrota | Quatro quintos para mexer no estatuto |
| Um padrão bom para o setor e ruim para a cliente | O que o conselho aprova sobre padrões depende do Banco Central |

A terceira linha traz a lição mais humana. A data inicial era outubro de 2021. As diretrizes da estrutura permanente saíram em 2024. Os textos não explicam o intervalo, e por isso não vamos adivinhar. O que se vê é que, mesmo com regulador, prazo e norma, o provisório durou mais que o previsto. Na sua empresa, sem regulador, conte com isso e escreva o que acontece se a data passar.

Também não sabemos, pelas normas, se essa governança decidiu melhor do que outra decidiria. Elas mostram o desenho, e não o resultado.

## Vinte e quatro cargos com o mesmo nome e poderes diferentes
Em 1996, uma lei dos Estados Unidos criou o cargo de responsável pela tecnologia em cada grande órgão federal. Outras leis ampliaram o papel, a última em 2014. Em 2018, o órgão de auditoria do Congresso comparou 35 responsabilidades previstas com o que as normas internas de 24 órgãos diziam. **Nenhum** cobria todas, e a maioria cobria pouco o planejamento e quase nada a gestão de pessoas [@gao1893, p. 13-14].

A diferença entre nome e poder aparece melhor em uma comparação. Na Agricultura, a pessoa responsável participava de 19 dos 23 conselhos que examinam recursos de tecnologia **sem direito a voto**. Nos Transportes, presidia ou votava em 12 de 14 [@gao1893, p. 22].

```svg alt="Duas filas de pontos. Na Agricultura, 19 de 23 conselhos em vermelho, sem voto. Nos Transportes, 12 de 14 em verde, com voto ou presidência" legenda="Cada ponto é um conselho que examina recursos de tecnologia. A cor mostra o lugar de quem dirige essa área no órgão. Os dois têm um cargo com o mesmo nome."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="20" y="38" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Agricultura: 23 conselhos</text><circle cx="28.0" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="43.6" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="59.2" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="74.8" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="90.4" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="106.0" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="121.6" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="137.2" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="152.8" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="168.4" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="184.0" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="199.6" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="215.2" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="230.8" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="246.4" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="262.0" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="277.6" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="293.2" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="308.8" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="324.4" cy="60" r="6.5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><circle cx="340.0" cy="60" r="6.5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><circle cx="355.6" cy="60" r="6.5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><circle cx="371.2" cy="60" r="6.5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><text x="20" y="90" font-size="15" text-anchor="start" fill="#a9b7c6">em 19, presença sem voto</text><text x="20" y="122" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Transportes: 14 conselhos</text><circle cx="28.0" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="43.6" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="59.2" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="74.8" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="90.4" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="106.0" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="121.6" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="137.2" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="152.8" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="168.4" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="184.0" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="199.6" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="215.2" cy="144" r="6.5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><circle cx="230.8" cy="144" r="6.5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><text x="20" y="174" font-size="15" text-anchor="start" fill="#a9b7c6">em 12, preside ou vota</text><circle cx="28" cy="212" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="42" y="217" font-size="15" text-anchor="start" fill="#a9b7c6">preside ou vota</text><circle cx="28" cy="236" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="42" y="241" font-size="15" text-anchor="start" fill="#a9b7c6">presente, sem voto</text><circle cx="28" cy="260" r="6.5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><text x="42" y="265" font-size="15" text-anchor="start" fill="#a9b7c6">o relatório não informa</text></svg>
```

Entre os fatores que ajudavam, 13 das 24 pessoas citaram a posição na hierarquia. Uma contou que, para marcar uma reunião com quem dirigia o órgão, precisava redigir um documento que passava por várias mesas antes [@gao1893, p. 26]. E o cargo gira: a mediana de permanência de quem o ocupava em caráter permanente era de 2,5 anos, para quem já tinha saído. Em auditoria anterior, as próprias pessoas do cargo tinham estimado de 3 a 5 anos para um trabalho efetivo [@gao1893, p. 8 e 67].

Junte os dois números e a Preliminar ganha uma razão que pouca gente cita. Se quem patrocina sai antes de o trabalho amadurecer, **o combinado precisa sobreviver à pessoa**. Patrocínio mora em alguém. Mandato mora em um documento que a próxima pessoa encontra na mesa. Quem tem só o primeiro refaz a Preliminar a cada troca de diretoria.

São respostas a um questionário e análise de documentos em um governo. O relatório não mede se órgãos com o papel bem descrito gastaram melhor.

## Três maneiras de obedecer à mesma ordem
Voltemos aos doze órgãos de Hjort-Madsen. A mesma obrigação, no mesmo governo e nos mesmos anos, produziu três padrões [@hjortmadsen2009, p. 339-344].

| Padrão | Quantos | O que se via | O que a Preliminar deveria ter perguntado |
|---|---|---|---|
| Aceitaram | 3 | Faziam para conseguir a verba; rotina igual | Onde o dinheiro é decidido? |
| Melhoraram | 7 | Usavam a exigência para organizar a tecnologia e chamar a atenção da chefia | Como chegar ao planejamento do negócio? |
| Transformaram | 2 | Uma reforma já em curso usou a arquitetura como instrumento | Que mudança maior já tem dona? |

A linha de baixo tem a melhor notícia e o maior aviso. Nos dois casos em que algo profundo mudou, a força veio de fora da arquitetura. Isso sugere um conselho para a fase: procure a mudança que a direção **já quer** e ofereça a carta como ferramenta dela. São doze casos, com cerca de 21 pessoas entrevistadas, no começo da adoção, e a classificação é do pesquisador.

## Começar o piloto antes de saber quem decide
A Finlândia escolheu dois órgãos para testar seu método nacional de arquitetura corporativa. Os projetos começaram **antes** que existissem processos de governança ou autoridades definidas acima deles [@seppanen2014, p. 33]. Sobrou autonomia e faltou destino. O estudo de doutorado de Ville Seppänen, que acompanhou os dois, descreve o que veio: projetos conduzidos pela tecnologia, dificuldade de conseguir as pessoas certas e um apoio da direção que as pessoas entrevistadas consideravam insuficiente [@seppanen2014, p. 90 e 113-114].

Uma das falas resume o problema de origem: a pessoa duvidava que aquilo pudesse dar certo se a área de tecnologia fosse a dona e a coordenadora do trabalho [@seppanen2014, p. 97]. O projeto respondeu com mais comunicação sobre os benefícios. Comunicar melhor não muda de quem é a mesa.

Dá para discutir a ordem. Esperar a governança nacional ficar pronta talvez significasse nunca começar. A lição mais segura é outra: um piloto sem governança serve para **descobrir que decisões ficaram sem dona**. Se esse for o produto combinado, ele é um sucesso. Se o produto combinado for um modelo, ele termina em gaveta.

## O organograma mostra uma seta, e a seta não manda
A tese de Hjort-Madsen traz ainda o caso de um grande hospital de Copenhague. No papel, três camadas definiam a arquitetura: a autoridade nacional de saúde, o corpo que reunia os hospitais da região e o próprio hospital. O desenho sugeria que as duas de cima podiam ditar o rumo da de baixo. A análise encontrou outra coisa: na prática, **ninguém tinha mandato claro** para exigir do hospital os requisitos de integração [@hjortmadsen2009, p. 17].

Quem visse só o desenho culparia a rebeldia do hospital. Quem entrevistou as pessoas ouviu um dono de sistema dizer que a arquitetura corporativa provavelmente pesaria pouco nas escolhas dele [@hjortmadsen2009, p. 18]. Ele não estava desobedecendo. Estava descrevendo a realidade.

O teste para a sua organização é curto. Pegue cada seta do desenho de governança e pergunte: qual foi a última vez que a caixa de cima disse não, e a de baixo parou? Seta sem exemplo é desejo. Marque-a com linha tracejada até que apareça o primeiro caso.

## A arquitetura que só documenta
Pesquisadores da Universidade de St. Gallen perguntaram a participantes de eventos do ramo, na Alemanha e na Suíça, como a gestão de arquitetura funcionava em suas empresas. Os dados de 94 respostas formaram três grupos. O maior, com 53, tinha governança, influência no desenho e papel de integração. Outro, com 22, cuidava do negócio e tinha valores baixos em quase tudo o mais. O terceiro, com 19, servia de fonte de informação para a tecnologia, sem influir em decisão [@aier2011, p. 650].

Em uma segunda pesquisa, o primeiro grupo relatou realizar mais, em quase todos os benefícios perguntados, com notas em torno de 3 em uma escala de 5. O grupo voltado só para o negócio ficou em último [@aier2011, p. 651-652]. O resultado incomoda quem imagina que a saída é trocar o extremo da tecnologia pelo extremo do negócio.

Uma Preliminar pode decidir isso sem perceber. Se a carta diz o que a equipe **documenta** e não diz o que ela **decide**, nasceu uma prática do terceiro tipo. O teste está nos verbos. Conte quantos são "levantar", "mapear" e "manter", e quantos são "aprovar", "recusar" e "recomendar até a data tal". As respostas são percepções de gente que frequenta eventos de arquitetura, e a pesquisa não acompanha empresas no tempo. A associação pode ir nos dois sentidos: empresas que decidem bem talvez deem mais espaço à arquitetura.

## O que os órgãos brasileiros dizem que decide o sucesso
Karoll Ramos, em um doutorado na Universidade de Brasília, entrevistou responsáveis por tecnologia de órgãos federais e reuniu 259 fatores que consideravam críticos para a governança. Três apareceram com mais frequência: alinhar o plano de tecnologia ao plano da instituição, **ter as áreas finalísticas participando** desse plano e mapear processos [@ramos2015, p. 180]. Ela cruzou as entrevistas com a base do Tribunal de Contas da União sobre governança de tecnologia. Dois terços dos fatores coincidiram nas duas fontes [@ramos2015, p. 180].

O segundo fator é o coração da Preliminar, dito por quem vive o problema: a área que atende o público precisa estar na sala quando as regras são feitas. O limite do estudo está no alvo. Ele explica a nota no índice do tribunal, que é uma medida de governança declarada por questionário, e não o serviço que a cidadã recebeu.

## "Apoio da direção" explica tudo e, por isso, explica pouco
Quase toda lista de fatores de sucesso começa pelo apoio da direção. Raymond Young e Ernest Jordan foram além da lista: com base em estudos de caso, defendem que ele é o **mais** importante dos fatores para o sucesso de projetos, e não um entre muitos [@young2008]. Lemos o resumo.

Aceite a tese e a pergunta fica mais difícil. Apoio como? Um estudo de caso que termina bem quase sempre encontra uma direção que apoiou, em parte porque quem deu certo recebe apoio. Para a Preliminar, troque o adjetivo por atos que dá para contar no trimestre:

- A direção **recusou** algum projeto por contrariar um princípio?
- Respondeu a um impasse do fórum em menos de uma semana?
- Perguntou por uma decisão registrada antes de aprovar uma verba?
- Defendeu a autoridade de risco quando ela disse não a alguém importante?

Quatro "não" descrevem uma direção que gosta da arquitetura e não a usa. É melhor saber disso na primeira semana. A lista é da aula, e contar atos também tem uma fraqueza: a direção pode aprender a produzi-los.

## Fundação que não termina, fundação que toma conta
Duas doenças opostas aparecem nesta fase.

**A que não termina.** A equipe discute princípios por quatro meses, porque princípio é confortável e pedido real, não. O sinal é a falta de casos: ninguém trouxe um pedido com nome. O remédio é um prazo curto e a regra de que a carta só é aprovada depois de decidir três pedidos de verdade.

**A que toma conta.** A equipe de arquitetura escreve a carta e, por coincidência, tudo passa por ela. Quem escreve a regra do primeiro andar ganha poder no terceiro, e é ingênuo fingir que não. O sinal está na contagem: em quantas linhas a arquitetura decide? Em quantas alguém pode desfazer o que ela decidiu? Uma carta honesta traz pelo menos uma situação em que a arquitetura perde.

## Quem perde quando a regra é escrita
**Quem decidia por costume.** Uma coordenadora resolvia as dúvidas de cadastro há dez anos, de boca. A carta entrega isso ao fórum. Ninguém a consultou, e ela descobre pela ata. O banco perde a melhor fonte de casos e ganha uma opositora com razão.

**Quem não tem assento.** As regras falam de equipes, e a terceirizada que opera a fila não é uma equipe no organograma. Uma pergunta por carta corrige parte disso: quem sofre o efeito e não está nesta lista?

**Quem fala outra língua dentro da empresa.** "Autoridade de risco", "fórum", "princípio" são palavras de quem escreve. Uma pessoa do balcão com um bom motivo para subir um pedido pode não saber qual marca declarar. Se a carta exige vocabulário para ser usada, ela protege quem já tinha voz.

**Quando não fazer a fase.** Com uma equipe só, um acordo verbal serve. Se a direção já decidiu e quer a assinatura do fórum, a carta será usada como decoração, e recusar-se a escrevê-la pode ser o melhor serviço. Se há uma crise aberta, resolva a crise com a regra que existir e escreva a carta depois, usando a crise como primeiro caso.

# agora
## A carta de uma página
Este é o documento que a Preliminar entrega. Está preenchido para o Banco Alameda, com dados fictícios. Se a sua não couber em uma página, provavelmente está decidindo casos em vez de regras.

| Campo | Preenchido |
|---|---|
| Alcance | Abertura de contas de pessoa física, do canal ao sistema central |
| Quem pediu, e o que espera | Diretora de operações: 90% das contas prontas em um dia útil |
| Princípio 1 | Nenhuma conta abre com verificação pendente |
| Princípio 2 | Cada dado tem uma fonte oficial |
| Quem decide, do mais sério ao menos | Autoridade de risco; diretoria, para gasto acima do limite; fórum; equipe |
| Se mais de uma regra servir | Vale a mais séria; as outras áreas são avisadas |
| Se ninguém responder | Fórum: aprovado em 5 dias se der para desfazer. Risco: continua negado |
| Dúvida de alçada | Mesa de quinze minutos, todo dia, 9h30 |
| O que tiramos do método | Descrição completa do estado atual; catálogo de tecnologia |
| Gente e tempo | Três pessoas por seis meses, metade da agenda; verba da diretoria de operações |
| Onde fica guardado | Quatro prateleiras: princípios; decisões; modelos e mapas, com data e responsável; padrões prontos |
| Quem muda esta carta | As áreas afetadas, com a direção; exemplos, a equipe de arquitetura |
| Validade | Até 15 de março, com revisão sobre os casos registrados |

Três campos têm mais evidência por trás: o que acontece quando ninguém responde, pelo caso da Constituinte; de onde sai a verba, pelos doze órgãos dos Estados Unidos; e a data de validade, pela Constituição e pelo Open Banking. Os outros são boa prática sem teste que tenhamos encontrado. As quatro prateleiras são prática da autora, e a data nos mapas tem motivo: desenho velho engana mais do que a falta de desenho. **Quando não usar:** uma equipe só, ou menos de umas vinte decisões entre áreas pela frente.

## Uma semana, do convite à assinatura
| Dia | O que fazer | O que não fazer |
|---|---|---|
| 1 | Reunir as vinte últimas decisões entre áreas. Anotar quem decidiu e quantas mesas cada uma visitou | Abrir um documento de princípios |
| 2 | Conversar, uma a uma, com quem decide hoje, inclusive por costume. Perguntar o que não pode ser perdido | Anunciar a nova regra |
| 3 | Escrever dois princípios e as regras, com as áreas na sala. Cada uma defende um caso em que a regra a prejudica | Discutir o caso que está pegando fogo |
| 4 | Passar dez dos vinte pedidos pela regra. Marcar disputas e lacunas | Corrigir a regra a cada caso; anote e corrija no fim |
| 5 | Ajustar, combinar o que acontece no silêncio e a data de revisão. A direção assina | Marcar outra reunião para fechar o texto |

O segundo dia é o que mais se pula e o que mais evita inimizade. A conversa individual descobre quem perde com a regra **antes** de ela ser anunciada, e às vezes descobre que o costume era melhor que a proposta.

## A conversa com quem vai perder a decisão
O diálogo é fictício. A coordenadora de cadastro decide, há dez anos, qual sistema vale quando dois discordam. A carta entrega isso ao fórum.

- **Arquiteto:** Quando dois sistemas discordam sobre o status, hoje quem resolve é você. Quero entender como.
- **Coordenadora:** Olho a data da última atualização e se houve ligação para a cliente. O sistema nunca conta da ligação.
- **Arquiteto:** Isso não está escrito em lugar nenhum. A proposta é que o fórum passe a definir a fonte, porque quatro equipes dependem dela agora.
- **Coordenadora:** Então vocês vão decidir uma coisa que eu sei e vocês não.
- **Arquiteto:** É esse o risco. Três pedidos. Que você escreva os cinco casos mais estranhos que já viu, para testarmos a regra com eles. Que tenha voto quando o assunto for cadastro. E que diga, em março, se a regra ficou pior que você.
- **Coordenadora:** E se ficar?
- **Arquiteto:** Está na carta que ela muda. E você está na lista de quem muda.

Três coisas seguram essa conversa. O arquiteto perguntou antes de anunciar. Reconheceu a perda em voz alta. E ofereceu poder de verdade, voto e lugar na revisão, em vez de agradecimento.

## Exercícios
::: exercicio 1. Princípio, regra ou tarefa?
Classifique e diga onde cada frase mora: carta, exemplos ou lista de afazeres. (a) "Cada dado tem uma fonte oficial." (b) "Pedido que afeta mais de uma equipe vai ao fórum." (c) "Levantar os sistemas que guardam endereço." (d) "Esta carta vale até 15 de março." (e) "Mudar o texto do aceite toca controle, porque sustenta o consentimento."
:::
::: solucao
(a) Princípio: orienta escolhas e não diz quem decide. Carta. (b) Regra de decisão. Carta. (c) Tarefa. Lista de afazeres; se aparecer na carta, alguém confundiu fundar com trabalhar. (d) Regra sobre a própria regra, do andar de cima. Carta. (e) Exemplo que ensina a reconhecer a marca. Vai para os exemplos, que a equipe pode atualizar sem reabrir a carta.
:::

::: exercicio 2. A ordem esconde uma escolha
Uma carta lê pela primeira que serve: 1. gasto acima do limite, diretoria; 2. toca controle, risco; 3. várias equipes, fórum. Os pesos combinados na reunião foram: controle 3, gasto 2, equipes 1. (a) Em que pedidos a carta erra? (b) Qual é o menor conserto? (c) Que conserto resiste à próxima revisão de texto?
:::
::: solucao
(a) Pela parte (c) do teorema, o par fora de ordem é gasto e controle. A carta erra em todo pedido que tem as **duas** marcas, com ou sem várias equipes: a diretoria decide o que era do risco. São duas combinações entre as oito possíveis com três marcas. (b) Trocar as linhas 1 e 2. (c) Escrever o peso ao lado de cada regra e a frase "vale a mais séria". A troca de linhas funciona até alguém reorganizar a página.
:::

::: exercicio 3. Vale preparar?
Uma rede de escolas prevê 15 decisões entre áreas neste ano. Hoje, 6 das 20 últimas foram à mesa errada, e cada uma custou 40 horas. O preparo custa 60 horas e deve reduzir a proporção para 10%. Vale? E se for uma escola só, com 4 decisões?
:::
::: solucao
Hoje, $p_0 = 6/20 = 30\%$. O ganho esperado é $15 \times (0{,}30 - 0{,}10) \times 40 = 120$ horas. Contra 60 de preparo, vale. Com 4 decisões, o ganho é $4 \times 0{,}20 \times 40 = 32$ horas. Não vale.

A resposta madura desconfia do 30%: são 6 em 20, e a proporção verdadeira pode ser bem menor ou maior. Também pergunta se a escola isolada consegue um preparo de 10 horas, uma tarde com cinco linhas escritas. Aí volta a valer. O tamanho do preparo é uma escolha, e não um dado.
:::

::: exercicio 4. O lado do silêncio
Reescreva a frase "o fórum tem cinco dias para analisar" de três formas: uma em que o silêncio aprova, uma em que nega e uma em que sobe. Diga a quem cada versão dá poder.
:::
::: solucao
**Aprova:** "sem resposta em cinco dias úteis, o pedido está aprovado e as áreas são avisadas". Dá poder a quem pede e pune o fórum lento. Serve para o que se desfaz.

**Nega:** "sem resposta em cinco dias úteis, o pedido continua negado". Dá poder a quem não quer mudança e a quem não lê a caixa de entrada. Serve para controle obrigatório.

**Sobe:** "sem resposta em cinco dias úteis, o pedido vai à diretora de operações, com o registro da demora". Dá poder à direção e torna a fila visível. Serve para o que é difícil de desfazer. Se quase tudo subir, o fórum está pequeno ou mal desenhado.
:::

::: exercicio 5. Encontre o veto de fachada
A carta de um banco fictício diz: "a responsável por risco pode vetar qualquer lançamento". Outras informações: ela responde ao diretor comercial; recebe o pedido dois dias antes do lançamento; seu bônus depende da receita de novos produtos; vetou zero em três anos. Compare com as proteções da norma e proponha três mudanças, em ordem.
:::
::: solucao
Faltam três proteções: independência de quem pede, porque ela responde ao comercial; acesso à informação a tempo, porque dois dias não permitem analisar; e ausência de conflito, porque o bônus cresce com o que ela deveria barrar.

Ordem defensável: **primeiro, o tempo**, porque muda na semana que vem: pedidos chegam com vinte dias, ou não entram no calendário. **Depois, a quem ela responde**, porque exige a direção e corrige a causa. **Por fim, o bônus**, que depende do ciclo anual. Quem puser a linha de comando primeiro também tem razão, se a direção estiver disposta agora.

"Vetou zero" não prova nada sozinho. Pode ser fachada ou pode ser que ninguém traga absurdos, porque sabem que ela existe. Peça os pedidos que **mudaram** depois de passar por ela.
:::

## Uma questão de qualificação: três semanas, quatro versões da verdade
O Grupo Alameda, fictício, comprou uma financeira. Pedem a você a fase Preliminar da arquitetura conjunta, em três semanas. Os dados são inventados e se contradizem.

- A presidência diz: "vocês têm carta branca". O orçamento de tecnologia da financeira continua aprovado pelo diretor de lá.
- A financeira tem um comitê de arquitetura com atas impecáveis. Das 40 últimas decisões, 38 foram aprovadas por unanimidade, e o tempo médio de resposta foi de 34 dias.
- O banco tem uma carta de três regras. Em uma amostra de 20 decisões entre áreas, 9 passaram por duas mesas ou mais. A área de risco diz que "quase nada chega" a ela. A equipe do canal diz que "tudo vai para o risco".
- Uma norma exige que certo controle de identidade seja verificado antes da abertura. A financeira verifica depois, em até 24 horas, e diz que o regulador nunca reclamou.
- Quem coordena o comitê da financeira é a pessoa mais respeitada de lá e foi preterida para o seu cargo.

**Pergunta.** O que você entrega em três semanas? Quem decide o quê, por quanto tempo, e o que fica de fora de propósito? Defenda contra a melhor alternativa.

::: solucao Comentário e critérios
Não há gabarito único. Uma resposta defensável:

**Um assunto não espera.** O controle de identidade sai do alcance da negociação: a prática da financeira precisa ser examinada já pela área de conformidade e pelo jurídico. "O regulador nunca reclamou" descreve sorte, e não autorização. Quem faz arquitetura não interpreta a norma sozinha.

**Carta branca sem orçamento é patrocínio sem mandato.** Antes da primeira regra, uma pergunta à presidência: gastos de tecnologia da financeira acima de tal valor passam pela carta conjunta, sim ou não? Se for não, o alcance da Preliminar encolhe e isso é dito por escrito.

**Os números do comitê merecem outra leitura.** Unanimidade em 38 de 40, com 34 dias de espera, é compatível com carimbo: os casos difíceis se resolvem antes ou nem chegam. Olhar os dois que não foram unânimes ensina mais que os 38.

**A contradição do banco se resolve com dado.** Se "quase nada chega" e "tudo vai", as duas áreas falam de coisas diferentes. Nove em vinte com mais de uma mesa sugere que os pedidos **passam** pelo risco sem que ele decida. Pegar os nove e refazer o caminho custa um dia.

**Entrega.** Uma carta provisória de seis meses, com três regras, só para decisões que cruzam as duas empresas. O que é interno continua como está em cada uma. A coordenadora da financeira escreve a carta junto e tem voto. A data de revisão está marcada.

**A melhor alternativa** adota de vez a governança do banco. É mais rápida e clara, e ganha se as empresas forem se fundir em poucos meses. Perde se a financeira for continuar separada, porque chega como regra de vencedor.

| Critério | Insuficiente | Bom | Excelente |
|---|---|---|---|
| Autoridade | Confia na carta branca | Nota que o orçamento está em outro lugar | Transforma isso em uma pergunta de sim ou não e diz o que muda em cada caso |
| Evidência | Cita os números como vieram | Desconfia da unanimidade | Propõe a menor verificação que separa as explicações |
| Controle obrigatório | Trata como tema do fórum | Manda para o risco | Separa o que é urgente, o que é jurídico e o que é desenho |
| Pessoas | Ignora a coordenadora | Convida para participar | Dá voto e lugar na revisão, e prevê o conflito |
| Tamanho | Desenha a governança definitiva | Reduz o alcance | Diz o que deixou de fora, por quê e até quando |
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Uma carta de decisão testada com casos antes da assinatura reduz a proporção de decisões que passam por mais de uma mesa?

**Método.** Em uma organização com pelo menos seis unidades parecidas, sortear a ordem em que recebem a oficina de cinco dias. Medir, por mês, a proporção de decisões entre áreas que visitaram mais de uma mesa. Comparar unidades que já passaram com as que ainda esperam. A ordem sorteada permite atribuir a diferença à oficina com mais segurança que um antes e depois.

**Dado.** Registros de pedidos, atas e uma entrevista curta com quem pediu. Definir "mesa errada" antes de olhar os dados, com duas pessoas classificando em separado.

**Ameaças.** As unidades conversam, e a carta de uma vaza para outra. A oficina pode melhorar o registro, e com isso fazer aparecerem mais desvios. Seis unidades são poucas: o estudo dará uma direção, e não um número preciso.

**O que já seria contribuição.** A medida inicial. Não achamos, em nossa busca, estudo que conte quantas mesas uma decisão de arquitetura visita.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Força | Base |
|---|---|---|
| Ler pela mais séria dá o mesmo resultado em qualquer ordem | Provada | O teorema da aula |
| Quem já tem lado lê a mesma informação de outro modo | Alta | Experimentos com sorteio de papéis [@babcock1997] |
| Trocar o ônus da maioria muda o que é possível aprovar | Alta para o mecanismo | Uma assembleia bem documentada [@gomes2006] |
| Um cargo criado por lei pode ficar sem poder de decidir | Alta | 24 órgãos, com normas comparadas [@gao1893] |
| Sem controle do orçamento, a arquitetura vira formalidade | Média | Três de doze órgãos, um pesquisador [@hjortmadsen2009] |
| Regras duram mais quando quem é afetado ajuda a escrevê-las | Média, em outra área | Recursos naturais comuns [@ostrom2009] |
| Fazer a fase Preliminar melhora o resultado da arquitetura | Baixa | Nenhuma comparação encontrada |

A última linha merece a mesma honestidade das aulas vizinhas. Ninguém, que tenhamos achado, comparou organizações com e sem essa fase. O que sustenta o conselho é um conjunto de mecanismos conhecidos de outros lugares e uma conta que diz **quando** ele não vale.

## Três discussões abertas
**Escrever cria autoridade ou só a descreve?** Para Buchanan e Tullock, a regra combinada antes organiza o que vem depois. Para Hjort-Madsen, a arquitetura tende a reforçar os arranjos que já existem. As duas ideias convivem se a carta fizer o papel de **teste**: a primeira decisão que contraria alguém poderoso mostra se ela descreve ou se manda. Até lá, ninguém sabe, nem quem a escreveu.

**Pedir participação ou poupar as pessoas?** Ostrom sugere que quem é afetado escreva. A conta dos custos diz que cada área a mais encarece o acordo. Um caminho é participar na regra e delegar no caso: muitas pessoas na semana da carta, poucas em cada decisão. Falta saber quanto dura essa legitimidade quando as pessoas mudam de cargo.

**Uma pessoa, um voto, ou cada um conforme o que paga?** O Open Finance ficou no meio, com votos proporcionais ao custeio e teto de 3%. Dentro de uma empresa, a pergunta aparece disfarçada: a área que financia a plataforma deve pesar mais no fórum? Não há resposta geral. Há a obrigação de escrever a resposta antes de alguém precisar dela.

::: aberto Três perguntas e um caminho para cada uma
**1. Quanto tempo uma carta leva para deixar de valer?** Método: reunir cartas com data e sortear decisões tomadas 3, 12 e 24 meses depois, perguntando se a mesa que decidiu era a prevista. Ameaça: decisões fora da carta talvez não estejam registradas. **Mudaria a aula:** se a aderência já for baixa aos três meses, a revisão semestral que sugerimos chega tarde.

**2. Que lado do silêncio produz menos arrependimento?** Método: em pedidos de gravidade parecida, sortear entre "aprovado no vencimento" e "sobe no vencimento", com acordo da direção, e contar quantos foram desfeitos em seis meses. Ameaça ética: nada que toque controle ou cliente entra no sorteio.

**3. Quem omite marcas, e por quê?** Método: reler por sorteio pedidos que não subiram e entrevistar quem pediu, sem punição. Separar desconhecimento, pressa e intenção. Ameaça: a promessa de não punir precisa ser verdadeira, ou o dado não vale.
:::

## O que levar daqui
A fase Preliminar é curta quando faz a pergunta certa. Não é "que documentos o método pede?". É "quando duas pessoas razoáveis discordarem, o que acontece?". Uma boa carta responde a isso em uma página, diz o que o silêncio significa, protege quem pode dizer não e marca o dia em que será corrigida.

O sinal de que ela funcionou aparece mais tarde, e é discreto. Alguém importante quer uma exceção, abre a carta, vê quem decide e leva o pedido à mesa certa sem telefonar antes. A próxima aula, [aula:fasea], começa daí: com quem decide já combinado, falta combinar o que prometer.
