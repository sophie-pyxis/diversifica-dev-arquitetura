# ideia
## Um método diz a ordem do trabalho, e uma moldura diz a forma do resultado
Na primeira passada você viu o ADM como um caminho que se repete. Falta separar duas palavras que andam grudadas. **Metodologia** de arquitetura corporativa é um processo repetível, com passos em sequência e com os produtos que cada passo deve entregar. Essa definição reúne o que há de comum em mais de uma dezena de métodos publicados desde 1992 [@kotusev2018, p. 323]. **Moldura** (*framework*) é a estrutura que classifica as descrições de uma organização: que tipos de desenho existem e onde cada um se encaixa.

O TOGAF traz as duas coisas. O ADM, sigla de *Architecture Development Method*, diz o que fazer para criar uma arquitetura. A parte de conteúdo diz como a arquitetura deve se parecer quando estiver pronta [@kotusev2018, p. 323]. Quem confunde as duas costuma cometer um destes enganos: preencher todas as formas porque o método "manda", ou seguir todos os passos porque uma forma ficou em branco.

::: definicao O ADM como objeto de estudo
Nesta aula, um método de arquitetura é um conjunto de quatro peças. **Fases**: grupos de perguntas com um produto esperado. **Dependências**: que produto alimenta qual fase. **Regra de volta**: o que faz a equipe reabrir uma fase. **Regra de parada**: o que faz a equipe encerrar. O ADM oficial nomeia as fases e as dependências. As duas regras são decisões da equipe, e é nelas que o ciclo vive ou morre. Esta decomposição é da aula, não do padrão.
:::

| Fase | Pergunta que ela responde | Se a resposta mudar, o que cai |
|---|---|---|
| Preliminar | Quem decide, e com que princípios? | A legitimidade de tudo o que vem depois |
| A, visão | Que promessa, para quem, até onde? | O escopo e a medida de sucesso |
| B, negócio | Como o trabalho flui e onde trava? | Dados, sistemas e tecnologia que servem ao fluxo |
| C, dados e aplicações | Que informação e que sistemas sustentam o fluxo? | A tecnologia e o tamanho das lacunas |
| D, tecnologia | Sobre que plataforma isso roda? | Custo, prazo e risco da mudança |
| E, oportunidades | Que pacotes de trabalho fecham as lacunas? | A ordem e o financiamento |
| F, migração | Em que ordem, com que dinheiro? | O calendário |
| G, implementação | O que foi construído é o que foi decidido? | A confiança na medida final |
| H, mudança | Isto é um ajuste ou um novo ciclo? | O ponto de recomeço |

As perguntas da tabela são uma leitura nossa, curta de propósito. O texto oficial da 10ª edição pede cadastro, e esta aula não o leu. O que afirmamos sobre ele vem da página pública, que informa a estrutura e a história [@c220], e de autores que leram o texto e o citam com página.

## A ideia de planejar sistemas por etapas tem mais de meio século
É comum ouvir que a arquitetura corporativa nasceu em 1987, com o quadro de John Zachman. Kotusev foi aos documentos e chegou a outra história. O ancestral direto é o **Business Systems Planning** (BSP), método que a IBM iniciou nos anos 1960 e publicou em 1975. Um grupo dedicado entrevistava a direção, relacionava processos, dados e sistemas em matrizes, descrevia o estado desejado e terminava com um plano de ação [@kotusev2016hist, p. 29-30].

Troque os nomes e você reconhece as fases A a F. O mesmo autor aponta de onde vieram as outras peças. Os quatro domínios, os princípios e os padrões aparecem em 1986 no quadro PRISM. O primeiro método com "arquitetura corporativa" no nome é o de Spewak e Hill, de 1992, que declara raiz no BSP. Do quadro de Zachman, conclui ele, nenhuma ideia acionável passou para os métodos posteriores [@kotusev2016hist, p. 31-34].

| Ano | Método | O que ficou no ADM |
|---|---|---|
| 1975 | BSP, da IBM | Etapas, de cima para baixo: hoje, alvo, plano |
| 1986 | PRISM | Quatro domínios, princípios e padrões |
| 1992 | EAP, de Spewak e Hill | Lacunas entre hoje e alvo, plano de implantação |
| 1991 a 1996 | TAFIM, volume 4 | Blocos reutilizáveis, platôs de migração, revisão contínua |
| 1995 em diante | TOGAF | Fase Preliminar, oito fases em ciclo, requisitos no centro |

A tabela resume a leitura de Kotusev e acrescenta, na linha do TAFIM, o que lemos no próprio documento.

O elo com o TOGAF é declarado pelo próprio The Open Group: a versão 1, de 1995, baseou-se no TAFIM, um conjunto de documentos do Departamento de Defesa dos Estados Unidos [@c220]. Há uma aresta nessa história que vale notar. O relato de Kotusev diz que os materiais do TAFIM foram entregues ao The Open Group depois que ele foi substituído, e situa a retirada oficial em 2000 [@kotusev2016hist, p. 32-33]. Só que o TOGAF começou em 1995. As duas frases só convivem se a transferência ocorreu antes da retirada, ou em etapas. As fontes que abrimos não resolvem o ponto, e por isso esta aula não o afirma.

```svg alt="Linha vertical com cinco marcos: BSP em 1975, PRISM em 1986, EAP em 1992, TAFIM 3.0 em 1996 e TOGAF 10ª edição em 2022, cada um com a ideia que acrescentou" legenda="Leia de cima para baixo. Cada caixa traz o que o método acrescentou. O TOGAF nasceu em 1995 e aparece aqui pela edição vigente."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><path d="M96 28V302" stroke="#a9b7c6" stroke-width="3"/><circle cx="96" cy="34" r="8" fill="#a9b7c6"/><text x="80" y="39" font-size="16" text-anchor="end" fill="#a9b7c6" font-weight="700">1975</text><rect x="116" y="10" width="272" height="50" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="128" y="30" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">BSP</text><text x="128" y="50" font-size="15" text-anchor="start" fill="#a9b7c6">hoje, alvo e plano</text><circle cx="96" cy="98" r="8" fill="#c084fc"/><text x="80" y="103" font-size="16" text-anchor="end" fill="#c084fc" font-weight="700">1986</text><rect x="116" y="74" width="272" height="50" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="128" y="94" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">PRISM</text><text x="128" y="114" font-size="15" text-anchor="start" fill="#a9b7c6">domínios e princípios</text><circle cx="96" cy="162" r="8" fill="#6aaeff"/><text x="80" y="167" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">1992</text><rect x="116" y="138" width="272" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="128" y="158" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">EAP</text><text x="128" y="178" font-size="15" text-anchor="start" fill="#a9b7c6">lacunas e implantação</text><circle cx="96" cy="226" r="8" fill="#facc15"/><text x="80" y="231" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">1996</text><rect x="116" y="202" width="272" height="50" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="128" y="222" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">TAFIM 3.0</text><text x="128" y="242" font-size="15" text-anchor="start" fill="#a9b7c6">volta a qualquer ponto</text><circle cx="96" cy="290" r="8" fill="#34d399"/><text x="80" y="295" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">2022</text><rect x="116" y="266" width="272" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="128" y="286" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">TOGAF, 10ª edição</text><text x="128" y="306" font-size="15" text-anchor="start" fill="#a9b7c6">diagrama sem setas</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M96 28V302"/></circle></svg>
```

## O manual de 1996 já mandava voltar a qualquer ponto
O TAFIM é documento público, e o volume 4 é um guia de planejamento com 378 páginas no arquivo. Lê-lo muda a conversa sobre o ADM. Ele descreve sete fases: iniciação e moldura, caracterização do estado atual, arquitetura alvo, identificação de oportunidades, opções de migração, planejamento da implementação e administração [@tafim1996, p. xiv-xvii].

A sétima fase existe para manter a arquitetura viva, e o texto diz que a revisão pode provocar a reentrada no processo em qualquer ponto, conforme a área a ajustar [@tafim1996, p. xvii]. É a regra de volta da sua primeira passada, trinta anos antes. O guia vai além:

- Descrever o estado atual sem esgotar o detalhe, e parar quando houver o suficiente para decidir o alvo [@tafim1996, p. xv].
- Entregar em semanas, não em meses, e mostrar resultado cedo [@tafim1996, p. xvii].
- Na falta de um dado, assumir o melhor palpite e documentar a suposição [@tafim1996, p. xvii].
- Tratar o trabalho como processo contínuo, e não como evento que produz um documento de prateleira [@tafim1996, p. xviii].
- Preferir resultados que todos aceitem a seguir um processo específico [@tafim1996, p. xviii].

O texto também critica o planejamento "tradicional", estático e linear, com planos de 3 a 5 anos que envelhecem em 12 a 24 meses e acabam no arquivo [@tafim1996, p. 1-13 e 1-14].

::: debate A iteração é novidade do TOGAF?
Kotusev, ao comparar as três épocas, escreve que a iteração é a única diferença notável do TOGAF em relação ao BSP [@kotusev2016hist, p. 33]. No mesmo artigo ele descreve o TAFIM como um processo iterativo de sete passos [@kotusev2016hist, p. 32]. O documento de 1996 confirma a segunda frase.

Nossa leitura: a **intenção** de iterar é antiga e está escrita. O que não aparece é prova de que ela aconteceu. O mesmo TAFIM que pedia semanas ficou conhecido por projetos longos e caros, segundo a crítica que Kotusev recolhe [@kotusev2018, p. 336]. Um método pode declarar o ciclo e ser praticado como cascata. Por isso a pergunta útil sobre uma equipe é "quando vocês voltaram a uma fase pela última vez, e por quê?".
:::

O manual também conta, sem alarde, sobre quanta experiência se apoiava. A versão de 1996 incorporou lições de **dois** trabalhos completos: um pequeno, em um escritório da Secretaria de Defesa, e um grande, no Corpo de Fuzileiros Navais [@tafim1996, p. vii-viii]. O método de origem veio de um programa de pesquisa de uma consultoria. Nada disso o desqualifica: todo método começa com poucos casos. O que faltou foi o passo seguinte, contar o que aconteceu com os outros. Quando a expressão "melhores práticas" aparecer ao lado de um método, a pergunta justa é: de quantos casos, e quem contou os que deram errado?

## Três leituras do mesmo desenho dão três trabalhos diferentes
O círculo de fases é uma figura, e figuras não dizem como devem ser usadas. Três leituras convivem na literatura.

**Sequência.** Cada fase consome o produto da anterior. É como boa parte da pesquisa usa o ADM: como modelo do que as equipes fazem. Kotusev lista dezessete estudos que partem dessa suposição e a contesta, porque a prática que observou não a confirma [@kotusev2018, p. 339].

**Mapa de perguntas.** As fases são assuntos a cobrir, em qualquer ordem. A 10ª edição caminhou para cá. Segundo quem comparou os textos, o diagrama perdeu as pontas das setas, e o volume introdutório passou a dizer que nenhuma ordem específica é exigida [@kotusev2023, p. 1].

**Ciclo de aprendizagem.** Cada volta é uma hipótese com medida, e o erro diz onde reabrir. É a leitura desta aula, e a do caso do Banco Alameda.

As três não são equivalentes. A sequência dá previsibilidade e custa rigidez. O mapa dá liberdade e deixa sem resposta a pergunta "e agora?". O ciclo exige algo que as outras dispensam: uma medida que possa dar errado. Sem ela, a palavra "iterativo" cobre qualquer coisa que a equipe fizer.

| Se a equipe lê o ADM como | Ela pergunta | Ela para quando | Risco típico |
|---|---|---|---|
| Sequência | Que fase vem agora? | A última fase termina | Chegar ao fim sem cumprir a promessa |
| Mapa de perguntas | O que ainda não olhamos? | O tempo acaba | Nunca fechar uma decisão |
| Ciclo de aprendizagem | O que a medida desmentiu? | A promessa se cumpre ou deixa de valer o custo | Medir a coisa errada com disciplina |

## Os vizinhos com que o ADM é confundido
O ADM não é a gestão de um projeto: um projeto termina, e a arquitetura continua a ser consultada depois dele. Não é uma linguagem de desenho: para isso existe o ArchiMate, assunto de [aula:archimate]. Não é um sistema de direitos de decisão: ele supõe que alguém decide e não resolve quem, tema de [aula:cobit] e de [aula:board]. E ele não é a arquitetura corporativa inteira. Há prática de arquitetura sem TOGAF e, como você verá na parte "Quebre de propósito", há TOGAF declarado sem ADM.

Duas vizinhas do mapa merecem fronteira clara. Como planejar as voltas, com seus três sentidos e seus pontos de checagem, está em [aula:iteracao]. O que cortar do método está em [aula:tailoring]. Aqui ficamos com a pergunta anterior às duas: o que é esse ciclo, de onde veio, quanto custa cada volta e que provas existem de que ele funciona.

# imagine
## O que a horta ensina e o que ela esconde
A horta acerta em três pontos. Ela tem uma medida que não depende de opinião: a alface nasceu ou queimou. Ela separa o que é caro de rever, o terreno, do que é barato, o canteiro. E ela tem memória, o caderno.

Ela engana em outros três. O primeiro é o **tempo**. A horta devolve a resposta em uma estação. Uma arquitetura pode levar um ano para mostrar o efeito, e nesse intervalo a direção muda, o mercado muda e a causa se mistura com outras.

O segundo é a **reversibilidade**. Rittel e Webber, ao descrever problemas de planejamento social, afirmam que cada solução é uma operação de uma tentativa só: construir a estrada errada deixa marcas, e não há como tentar de novo no mesmo lugar limpo [@rittel1973, p. 163]. Com sistemas acontece algo parecido. Depois de migrar cinco milhões de contas, voltar à fase C não devolve o banco ao estado anterior.

O terceiro é o **acordo sobre a colheita**. Na horta, todo mundo quer alface. Em uma empresa, a área de risco pode querer menos contas aprovadas, e a área comercial pode querer mais. Os mesmos autores dizem que um problema assim não tem formulação definitiva nem regra que avise que ele terminou. Quem planeja para porque acabou o tempo, o dinheiro ou a paciência [@rittel1973, p. 161-162].

## O canteiro pequeno demais
A horta também pode ensinar errado sobre tamanho. Se a volta curta é boa, a curtíssima seria melhor? Rittel e Webber avisam que não necessariamente. Atacar o problema em um nível baixo demais pode piorar o conjunto, porque o conserto local torna mais difícil mexer no nível de cima. O exemplo deles é de 1973 e continua atual: informatizar um processo administrativo reduz o custo e, ao mesmo tempo, endurece a organização que existe, porque a perfeição técnica reforça os padrões e encarece mudar [@rittel1973, p. 165].

No Banco Alameda, automatizar a digitação duplicada traria um ganho rápido e gravaria a duplicação em código. A volta curta só é boa quando alguém confere, uma vez por ciclo, se o incremento não está cimentando o que deveria sair. É o papel de manter a fase A por perto.

## Quando usar a imagem
Fica uma regra de uso: a analogia vale quando a volta é curta, reversível e com uma medida aceita por todos. Quanto mais o seu caso foge disso, mais cuidado a primeira volta pede.

# preveja
## Quatro previsões erradas que se repetem
Diante do diário do Banco Alameda, a resposta "24" é a mais comum entre as erradas, porque trata a volta como repetição. O erro tem parentes mais caros, e alguns foram medidos.

**Concluir é cumprir.** Em 2012, o órgão de auditoria do Congresso dos Estados Unidos, o GAO, examinou a arquitetura corporativa de 27 grandes órgãos federais. Todos tinham objetivo definido, ao menos em parte. Só 11 tinham método ou medida para saber se o objetivo foi alcançado, e só 5 tinham medido e relatado algum resultado [@gao2012, p. 12-13]. Em outras palavras, a maioria sabia dizer para onde ia e não sabia dizer se chegou.

**Quem está dentro enxerga o benefício.** Em uma pesquisa finlandesa publicada em 2024, com 47 respostas, 72,3% das pessoas viam a arquitetura como uma possibilidade para sua organização, e só 19,2% achavam que a prática atual apoiava o negócio inteiro [@tiitinen2024, p. 7 e 9]. A crença no potencial convive com a decepção com o presente. Quem pergunta "arquitetura é útil?" e quem pergunta "a nossa foi útil?" colhe respostas diferentes.

**O obstáculo é técnico.** Nakakawa, van Bommel e Proper receberam 70 questionários de pessoas que atuam como arquitetas corporativas. O problema mais citado, por 77% delas, foi que as pessoas-chave dão baixa prioridade ao trabalho ou não têm tempo para ele. A falta de ferramentas e técnicas de colaboração apareceu em 17% das respostas [@nakakawa2013, p. 12-13]. A amostra foi de conveniência, e o próprio artigo avisa que os números não representam a profissão.

**Dizer que há ciclo é ter ciclo.** A medicina adotou décadas atrás um método iterativo muito parecido com o que esta aula defende: planejar, fazer, estudar, agir, e recomeçar. Taylor e colegas revisaram como ele aparece em artigos revisados por pares. Dos 73 que entraram na revisão, menos de 20% documentavam por inteiro uma sequência de ciclos ligados entre si. Dos 47 que davam para analisar em detalhe, 4 escreveram uma previsão explícita do resultado, e 7 usaram dados ao menos mensais para guiar o avanço [@taylor2013].

Os autores tiram daí uma conclusão dura: os ciclos não estavam sendo usados para testar ideias. É um campo com tradição de medir, com artigos publicados, e mesmo assim o ciclo ficou no nome. O resultado não fala do ADM. Ele torna razoável suspeitar do mesmo em um campo que mede menos.

::: exemplo Uma previsão para testar na sua equipe
Só 4 dos 47 estudos médicos escreveram a previsão antes. Faça melhor. Antes da próxima volta, peça a cada pessoa que escreva em segredo dois números: a medida que espera no fim e a semana em que ela será conhecida. Guarde os papéis. No fim da volta, compare. Se todas as previsões ficaram acima do resultado, o problema da equipe é de calibração, e a próxima promessa deve ser menor. Se ninguém soube escrever o segundo número, falta a medida, e esse é o primeiro trabalho a fazer. O roteiro é uma sugestão da aula.
:::

# rodar
## Quanto custa uma volta: o trabalho que gera trabalho
O diário do caso trata as fases como uma fila. Na prática, as fases B, C e D conversam: uma decisão de tecnologia reabre um dado, que reabre um processo. Dá para prever quando essa conversa converge e quando ela nunca acaba.

O modelo vem do projeto de engenharia. Smith e Eppinger, no MIT, estudaram tarefas acopladas, em que cada uma produz informação que faz as outras refazerem parte do trabalho. Eles usam uma matriz $A$ em que $a_{ij}$ é a fração da tarefa $i$ que precisa ser refeita para cada unidade de trabalho na tarefa $j$. Se $u_0$ é o trabalho inicial, o que sobra para a rodada seguinte é [@smith1997, p. 10-11]:

$$ u_{t+1} = A\,u_t \qquad \Rightarrow \qquad U = \sum_{t=0}^{\infty} A^t u_0 $$

$U$ é o trabalho total, contando tudo o que foi refeito. As páginas citadas são as da versão de 1995, aberta pelo MIT. Os autores aplicaram o modelo ao projeto de freios de automóvel. Trazê-lo para fases de arquitetura é uma transposição desta aula, com números inventados.

Suponha quatro frentes no Banco Alameda: visão, negócio, dados e aplicações, e tecnologia, com 1, 2, 3 e 2 semanas na primeira passada. A aula compara três situações. Na segunda, dados e tecnologia combinaram um **contrato**: um formato estável entre elas, que faz uma mudança de um lado atingir menos o outro. Na terceira, tudo está em disputa.

A primeira tabela é a matriz de hoje. Cada linha mostra que fração daquela frente precisa ser refeita por causa de cada coluna.

| Refaz, por causa de | Visão | Negócio | Dados | Tecnologia |
|---|---|---|---|---|
| Visão (1 semana) | 0 | 0,1 | 0,1 | 0 |
| Negócio (2 semanas) | 0,3 | 0 | 0,2 | 0,1 |
| Dados (3 semanas) | 0,2 | 0,4 | 0 | 0,3 |
| Tecnologia (2 semanas) | 0,1 | 0,1 | 0,4 | 0 |

Faça a segunda rodada no papel. Na primeira, cada frente trabalhou uma vez. Então some cada linha e multiplique pelas semanas da frente:

- visão: 0,2 × 1 = 0,2
- negócio: 0,6 × 2 = 1,2
- dados: 0,9 × 3 = 2,7
- tecnologia: 0,6 × 2 = 1,2

O total é 5,3 semanas. Com o contrato, as duas frações entre dados e tecnologia, 0,3 e 0,4, caem para 0,1, e a mesma conta dá 0,2 + 1,2 + 2,1 + 0,6 = 4,1. Com tudo em disputa, todas as frações dobram, e a rodada custa 10,6. As rodadas seguintes repetem o passo com o que sobrou em cada frente. Uma planilha dá conta delas.

| Semanas de trabalho | Como está | Contrato entre dados e tecnologia | Tudo em disputa |
|---|---|---|---|
| Rodada 1 | 8,0 | 8,0 | 8,0 |
| Rodada 2 | 5,3 | 4,1 | 10,6 |
| Rodada 3 | 3,0 | 1,8 | 12,0 |
| Rodada 4 | 1,7 | 0,8 | 13,9 |
| Rodada 5 | 1,0 | 0,4 | 15,9 |
| Rodada 6 | 0,6 | 0,2 | 18,4 |
| Soma até o fim | 20,4 | 15,4 | não tem fim |
| Raio da matriz | 0,57 | 0,45 | 1,15 |

Leia primeiro a coluna do meio. O contrato mexeu em dois números da matriz, e o total caiu de 20,4 para 15,4 semanas. Nenhuma pessoa trabalhou mais depressa. Agora leia a última coluna: cada rodada gera mais trabalho que a anterior, e a soma não tem fim. Uma equipe nessa situação sente que está sempre ocupada e sempre longe.

```svg alt="Gráfico de linhas de seis rodadas. A linha tudo em disputa sobe de 8 para 18,4 semanas. As linhas como está e contrato caem de 8 para perto de zero, a segunda mais depressa" legenda="Eixo vertical: semanas de trabalho na rodada. Duas linhas caem e o trabalho acaba. A de cima sobe: cada rodada cria mais trabalho do que resolve."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><g stroke="#2b3a4d"><path d="M56 222H360"/><path d="M56 174H360"/><path d="M56 126H360"/><path d="M56 78H360"/><path d="M56 30H360"/></g><text x="48" y="227.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="48" y="179.0" font-size="15" text-anchor="end" fill="#a9b7c6">5</text><text x="48" y="131.0" font-size="15" text-anchor="end" fill="#a9b7c6">10</text><text x="48" y="83.0" font-size="15" text-anchor="end" fill="#a9b7c6">15</text><text x="48" y="35.0" font-size="15" text-anchor="end" fill="#a9b7c6">20</text><text x="60" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="118" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="176" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="234" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="292" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="350" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="208" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">rodada</text><polyline points="60,145.2 118,120.2 176,106.8 234,88.6 292,69.4 350,45.4" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray=""/><circle cx="60" cy="145.2" r="4" fill="#fb8b8b"/><circle cx="118" cy="120.2" r="4" fill="#fb8b8b"/><circle cx="176" cy="106.8" r="4" fill="#fb8b8b"/><circle cx="234" cy="88.6" r="4" fill="#fb8b8b"/><circle cx="292" cy="69.4" r="4" fill="#fb8b8b"/><circle cx="350" cy="45.4" r="4" fill="#fb8b8b"/><polyline points="60,145.2 118,171.1 176,193.2 234,205.7 292,212.4 350,216.2" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><circle cx="60" cy="145.2" r="4" fill="#facc15"/><circle cx="118" cy="171.1" r="4" fill="#facc15"/><circle cx="176" cy="193.2" r="4" fill="#facc15"/><circle cx="234" cy="205.7" r="4" fill="#facc15"/><circle cx="292" cy="212.4" r="4" fill="#facc15"/><circle cx="350" cy="216.2" r="4" fill="#facc15"/><polyline points="60,145.2 118,182.6 176,204.7 234,214.3 292,218.2 350,220.1" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="2 4"/><circle cx="60" cy="145.2" r="4" fill="#34d399"/><circle cx="118" cy="182.6" r="4" fill="#34d399"/><circle cx="176" cy="204.7" r="4" fill="#34d399"/><circle cx="234" cy="214.3" r="4" fill="#34d399"/><circle cx="292" cy="218.2" r="4" fill="#34d399"/><circle cx="350" cy="220.1" r="4" fill="#34d399"/><text x="210" y="62" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">tudo em disputa</text><text x="200" y="166" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">como está</text><text x="70" y="212" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">contrato</text></svg>
```

O número chamado de **raio**, na última linha da tabela, resume a história. É o maior valor, em módulo, entre os autovalores da matriz. Abaixo de 1, as voltas encolhem. Em 1 ou acima, não. A prova está na parte "Linha a linha".

Os dois caminhos para acelerar também saem do modelo: fazer rodadas mais rápidas ou precisar de menos rodadas [@smith1997, p. 3]. Contratar mais gente ajuda no primeiro. Reduzir o acoplamento ajuda no segundo, e é trabalho de arquitetura.

## De onde recomeçar quando a causa é incerta
O caso da primeira passada foi generoso: a equipe descobriu a causa e acertou a fase. Na vida real, a causa é um palpite com alguma confiança. Quanto de confiança é preciso para pular as fases A e B?

Chame de $F$ o custo da volta completa, de $c$ o custo de recomeçar em uma fase do meio e de $p$ a probabilidade de a causa estar mesmo dali em diante. Suponha que a volta completa sempre resolve e que o erro só aparece no fim do trecho curto. Quem recomeça no meio paga $c$ e, se errou, paga também a volta completa:

$$ E[\text{curto}] = c + (1-p)\,F $$

Isso é melhor que $F$ quando $c + (1-p)F < F$, ou seja, quando

$$ p > \frac{c}{F} $$

A regra cabe em uma frase: **a certeza mínima para pular o começo é a fração do ciclo que você vai refazer mesmo assim**. A tabela usa as semanas do desafio da primeira passada: A 1, B 2, C 3, D 2, E 1, F 1, G 4 e H 1.

| Recomeçar em | Semanas até o fim ($c$) | Certeza mínima ($c/F$) |
|---|---|---|
| A, volta completa | 15 | não se aplica |
| B | 14 | 93% |
| C | 12 | 80% |
| D | 9 | 60% |
| E | 7 | 47% |
| G | 5 | 33% |

Agora ponha três certezas na fórmula, para quem recomeça em C:

| Certeza de que a causa está em C ou depois | Conta | Semanas esperadas |
|---|---|---|
| 60% | 12 + 0,40 × 15 | 18 |
| 80% | 12 + 0,20 × 15 | 15 |
| 95% | 12 + 0,05 × 15 | 12,75 |

O resultado contraria a intuição. Recomeçar em C economiza 3 semanas, e só vale com mais de 80% de certeza sobre a causa. Com 60%, a esperteza sai mais cara que refazer tudo: 18 semanas contra 15. Já recomeçar em G, que fica no fim, compensa com pouco mais de um terço de certeza.

```svg alt="Gráfico com o custo esperado em semanas. A linha de recomeçar em C desce de 27 para 12 conforme a certeza cresce e cruza a linha fixa de 15 semanas em 80%" legenda="Eixo vertical: semanas esperadas. Antes do cruzamento, em 80%, refazer desde A sai mais barato. A faixa verde é onde o atalho vale."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M60 230.0H360M60 230.0V41.0" stroke="#a9b7c6" stroke-width="2" fill="none"/><text x="52" y="214.0" font-size="15" text-anchor="end" fill="#a9b7c6">12</text><text x="52" y="182.5" font-size="15" text-anchor="end" fill="#a9b7c6">15</text><text x="52" y="130.0" font-size="15" text-anchor="end" fill="#a9b7c6">20</text><text x="52" y="77.5" font-size="15" text-anchor="end" fill="#a9b7c6">25</text><text x="60" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="210.0" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text><text x="300.0" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">80%</text><text x="368" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><rect x="300.0" y="41.0" width="60" height="189.0" fill="#123a2e"/><path d="M60 177.5H360" stroke="#6aaeff" stroke-width="3" stroke-dasharray="7 5"/><path d="M60 51.5L360 209.0" stroke="#facc15" stroke-width="3"/><circle cx="300.0" cy="177.5" r="7" fill="#34d399"/><text x="70" y="197.5" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">volta completa: 15</text><text x="170" y="97.69999999999999" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">recomeçar em C</text><text x="330" y="58" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">vale</text><text x="210" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">certeza de que a causa está em C ou depois</text></svg>
```

Duas consequências práticas. Se as fases iniciais são curtas, revisitá-las por uma semana é um seguro barato, e a pressa de pular a visão não se paga. E **investigar tem preço de mercado**: um diagnóstico que eleva a certeza de $p_0$ para $p_1$ vale até $(p_1 - p_0)F$ semanas para quem já ia recomeçar no meio. No caso, subir de 60% para 95% vale $0{,}35 \times 15 = 5{,}25$ semanas. Compare com o que custaria seguir dez pedidos do começo ao fim.

::: limite O que o modelo deixa de fora
A volta completa também pode falhar. O erro pode aparecer antes do fim, o que favorece o recomeço curto. Refazer A e B desgasta a confiança de quem já aprovou, custo que não está em semanas. E $p$ é um palpite: se a equipe costuma ser otimista, desconte.
:::

## A volta pequena limita o tamanho do erro
O lema trabalha com uma volta de tamanho fixo. A equipe também escolhe o tamanho. Suponha que a promessa da fase A esteja errada com probabilidade $r$ e que isso só se descubra na medida do fim. Uma volta de $F$ semanas arrisca $rF$ semanas de trabalho perdido. Partida em $n$ voltas menores, com $F/n$ semanas cada uma, a primeira medida chega cedo e o risco da promessa errada cai para $rF/n$.

A divisão tem preço. Cada volta carrega um custo fixo $s$ de preparar, aprovar e medir. O custo total esperado fica

$$ C(n) = F + n\,s + \frac{rF}{n} $$

Quanto maior o $n$, maior o segundo termo e menor o terceiro. O mínimo está onde os dois se igualam, em $n^* = \sqrt{rF/s}$. Com $F = 45$, $r = 0{,}4$ e $s = 2$, temos $n^* = \sqrt{9} = 3$ voltas de 15 semanas. Se a preparação de cada volta custasse 0,5 semana, o melhor seriam 6 voltas de 7,5 semanas.

A leitura prática está no $s$. Uma empresa em que cada volta exige dois comitês e quatro apresentações tem um $s$ alto, e para ela voltas longas são racionais. Pedir "sejam mais iterativos" sem baixar esse custo é pedir prejuízo. **Primeiro barateie a volta; depois encurte-a.** O modelo é desta aula, supõe que a primeira medida revela o erro e ignora o acoplamento entre os pedaços, que a matriz do começo mostra não ser gratuito.

## Quando parar: a última volta que se paga
Cada volta fecha parte da distância que falta, e a parte que falta vai ficando menor. No diário, faltavam 38 pontos para 100% depois da primeira volta. A segunda ganhou 22 e a terceira ganhou 7. Se cada volta fecha uma fração fixa $q$ do que falta, o ganho da volta $k+1$ é

$$ g_k = q\,(1-q)^k\,D $$

em que $D$ é a distância inicial. Se cada ponto vale $v$ semanas de trabalho e a volta custa $c$, a próxima volta se paga quando $v\,g_k > c$. Como $g_k$ só diminui, a primeira volta que não se paga encerra a sequência: nenhuma das seguintes se pagaria. O critério míope, que olha só um passo, é aqui também o ótimo.

Com $q$ igual a 0,5, a segunda volta do diário ganharia 19 pontos, a seguinte 9,5 e a outra 4,75. Uma volta de C a H custa 12 semanas. Divida 12 pelo valor do ponto e terá o ganho mínimo que justifica a próxima volta.

| Um ponto vale | Ganho mínimo por volta | Voltas que se pagam | Onde a medida para |
|---|---|---|---|
| 0,5 semana | 24 pontos | nenhuma | 62% |
| 1 semana | 12 pontos | 1, a de 19 | 81% |
| 2 semanas | 6 pontos | 2, de 19 e 9,5 | 90,5% |
| 5 semanas | 2,4 pontos | 3, de 19, 9,5 e 4,75 | 95,25% |

Com $q$ igual a 0,5, a meta de 90% só se paga quando cada ponto vale mais de 1,26 semana de trabalho, que é 12 dividido pelos 9,5 pontos da volta que a alcança. Se valer 1, o certo é parar em 81% e gastar a energia em outra jornada. Uma meta escolhida sem essa conta pode mandar a equipe perseguir pontos que custam mais do que devolvem.

::: exercicio Mexa nos números
Troque $q$ para 0,3 e refaça a tabela em uma folha ou planilha. A equipe aprende mais devagar. Ela deveria dar mais voltas ou menos? Antes de calcular, escreva sua previsão.
:::
::: solucao
Depende do valor do ponto. Com $q$ menor, a primeira volta ganha menos ($0{,}3 \times 38 = 11{,}4$ pontos), e por isso quem dá pouco valor ao ponto para mais cedo. Em compensação, a distância encolhe devagar, os ganhos seguintes continuam altos por mais tempo e quem dá muito valor ao ponto segue por mais voltas. Com 1 semana por ponto, o ganho de 11,4 fica abaixo do custo de 12, e a equipe para em 62%. Com 5 semanas por ponto, a equipe dá 5 voltas em vez de 3 e chega a 93,6%.
:::

## A medida também erra: 91% cumpriu mesmo a promessa?
As contas anteriores trataram a medida como um fato. Ela é uma amostra. Se a equipe mediu 100 pedidos e 91 ficaram prontos no prazo, outra semana com o mesmo processo poderia mostrar 86 ou 95. Parar a sequência de voltas é uma decisão tomada com esse ruído dentro.

O **intervalo de Wilson** dá a faixa de valores verdadeiros compatíveis com uma proporção observada. O manual de estatística do NIST, o instituto de padrões dos Estados Unidos, o apresenta como um método cujo desempenho pouco depende do tamanho da amostra e da proporção [@nist7241]. A tabela aplica o nível usual de 95% às três voltas, supondo 100 pedidos medidos em cada uma. A fórmula é

$$ \frac{\hat p + \dfrac{z^2}{2n} \pm z\sqrt{\dfrac{\hat p(1-\hat p)}{n} + \dfrac{z^2}{4n^2}}}{1 + \dfrac{z^2}{n}} $$

Aqui $\hat p$ é a proporção medida, $n$ é o número de pedidos e $z = 1{,}96$ corresponde aos 95%. Para 91 em 100, o centro é (0,91 + 0,0192) ÷ 1,0384 = 0,895, e a folga é 0,0593 ÷ 1,0384 = 0,057. A faixa vai de 0,838 a 0,952.

| Medida | No prazo | Faixa compatível |
|---|---|---|
| Volta 1 | 62 de 100 | 52,2% a 70,9% |
| Volta 2 | 84 de 100 | 75,6% a 89,9% |
| Volta 3 | 91 de 100 | 83,8% a 95,2% |
| Volta 3, com mais dados | 910 de 1.000 | 89,1% a 92,6% |
| Volta 3, com mais ainda | 3.640 de 4.000 | 90,1% a 91,8% |

A subida da volta 1 para a volta 2 resiste ao ruído: as faixas nem se tocam. A da volta 2 para a volta 3 é duvidosa, porque as faixas se sobrepõem. E a frase "cumprimos os 90%" não se sustenta com 100 pedidos: a faixa vai de 83,8% a 95,2%. Mesmo com mil pedidos e os mesmos 91%, o valor verdadeiro ainda poderia estar abaixo da meta. Com quatro mil, a faixa inteira passa dos 90%.

O número de pedidos não é a única armadilha:

- **A semana escolhida.** Um feriado ou uma campanha muda quem pede conta. Compare semanas parecidas, ou meça antes e depois por mais de uma.
- **A volta que sucede o pior mês.** Quem começa a mudar logo depois de um resultado muito ruim tende a ver melhora sem fazer nada, porque parte do ruim era azar.
- **O que ficou fora da conta.** Se os pedidos recusados saem do denominador, recusar mais melhora a medida e piora a promessa.
- **Quem mede.** Se a mesma pessoa desenha, implanta e mede, combine a definição por escrito antes.

A regra de parada fica mais honesta assim: **pare quando o limite de baixo da faixa passar da meta, ou quando a próxima volta não se pagar**. Se a direção prefere parar com 91 de 100, pode ser uma boa decisão. Só precisa saber que está apostando, e por quanto.

# linhas
## Por que as voltas convergem ou não
A parte "Veja acontecer" afirmou que um número, o raio, decide se o retrabalho acaba. O resultado é clássico e aparece em Smith e Eppinger com outra redação [@smith1997, p. 12-14]. A demonstração a seguir é nossa e cobre os dois lados.

::: teorema Convergência do retrabalho
Seja $A$ uma matriz quadrada com entradas maiores ou iguais a zero e seja $u_0$ um vetor com todas as entradas positivas. O trabalho total $U = \sum_{t \ge 0} A^t u_0$ é finito se, e somente se, o raio espectral $\rho(A)$ é menor que 1. Nesse caso, $U = (I - A)^{-1} u_0$.
:::
::: demonstracao
**Se** $\rho(A) < 1$. As potências $A^t$ tendem a zero. Para qualquer $M$ vale a conta

$$ (I-A)\sum_{t=0}^{M} A^t = I - A^{M+1} $$

porque os termos do meio se cancelam. A matriz $I-A$ tem inversa, já que 1 não é autovalor de $A$. Multiplicando pela inversa e fazendo $M$ crescer, a soma tende a $(I-A)^{-1}$, e portanto $U = (I-A)^{-1}u_0$, que é finito.

**Se** $\rho(A) \ge 1$. Pelo teorema de Perron e Frobenius, uma matriz com entradas não negativas tem um autovetor à esquerda $w \ge 0$, diferente de zero, com $w^{\top}A = \rho\,w^{\top}$. Então $w^{\top}u_t = w^{\top}A^t u_0 = \rho^t\, w^{\top}u_0$. Como $u_0$ só tem entradas positivas e $w$ tem ao menos uma, $w^{\top}u_0 > 0$. Logo $w^{\top}u_t \ge w^{\top}u_0 > 0$ em toda rodada, e a soma dos $u_t$ cresce sem limite.
:::

Existe um teste que dispensa autovalor: se a soma de cada coluna for menor que 1, o processo converge [@smith1997, p. 12]. Uma coluna soma o retrabalho que uma frente espalha nas outras. Em linguagem de reunião: **se cada decisão nossa obriga os outros a refazer, somados, menos do que ela própria custou, a conversa termina**. O teste é suficiente e não é necessário: uma coluna acima de 1 pode ser compensada por outras.

::: lema Quando pular o começo vale a pena
Sejam $F>0$ o custo da volta completa, que sempre resolve, e $c<F$ o custo do trecho curto, que resolve com probabilidade $p$ e, se falhar, é seguido da volta completa. O trecho curto tem custo esperado menor se, e somente se, $p > c/F$.
:::
::: demonstracao
O custo esperado do trecho curto é $c + (1-p)F$. Ele é menor que $F$ exatamente quando $c < pF$, isto é, $p > c/F$.
:::

O lema explica uma assimetria que a intuição não mostra. Para pular $k$ fases no começo de um ciclo, a economia é o que elas custam, e o risco é o ciclo inteiro. Fases iniciais baratas tornam o atalho quase inútil. É um argumento a favor de manter a visão curta, para poder revisitá-la sem dor.

## Qual acordo assinar primeiro
A equipe não consegue fazer contrato entre todas as frentes ao mesmo tempo. Qual ligação da matriz rende mais quando enfraquece? Olhar o maior número da matriz parece natural e pode enganar, porque o efeito depende também de quanto trabalho passa por ali.

::: teorema O valor de enfraquecer uma ligação
Seja $T = w^{\top}(I-A)^{-1}u_0$ o total de semanas, em que $w$ traz as semanas de cada frente e $\rho(A)<1$. Então

$$ \frac{\partial T}{\partial a_{ij}} = v_i\,U_j, \qquad v = (I-A^{\top})^{-1}w, \quad U = (I-A)^{-1}u_0 $$
:::
::: demonstracao
Chame $B = (I-A)^{-1}$. De $(I-A)B = I$ vem, derivando em relação a $a_{ij}$, que $-E_{ij}B + (I-A)\,\partial B = 0$, em que $E_{ij}$ tem 1 na posição $(i,j)$ e zero no resto. Logo $\partial B = B E_{ij} B$. Portanto $\partial T = w^{\top}B\,E_{ij}\,B u_0 = (B^{\top}w)_i\,(Bu_0)_j = v_i\,U_j$.
:::

Em palavras, a ligação vale o produto de duas coisas: $U_j$, quanto a frente de origem trabalha no total, e $v_i$, quanto custa, somando todas as consequências, uma unidade nova de trabalho na frente de destino. A tabela traz as quatro ligações que mais rendem quando cada uma é reduzida em 10%. A última coluna confere a previsão refazendo a conta inteira.

| Ligação, da origem ao destino | Fração na matriz | $U_j$, origem | $v_i$, destino | Ganho previsto, em semanas | Ganho refazendo a conta |
|---|---|---|---|---|---|
| Negócio para dados | 0,4 | 2,32 | 6,28 | 0,58 | 0,57 |
| Dados para tecnologia | 0,4 | 3,01 | 4,42 | 0,53 | 0,52 |
| Tecnologia para dados | 0,3 | 2,59 | 6,28 | 0,49 | 0,48 |
| Dados para negócio | 0,2 | 3,01 | 5,38 | 0,32 | 0,32 |

Confira a primeira linha: 10% de 0,4 é 0,04, e 0,04 × 2,32 × 6,28 = 0,58 semana.

Duas ligações têm o mesmo número na matriz, 0,4: a de negócio para dados e a de dados para tecnologia. A primeira rende mais. O motivo é que trabalho novo em dados custa 3 semanas por unidade e ainda se espalha. Um acordo sobre **quando o negócio pode mudar a definição de um dado** vale, neste caso inventado, mais que um acordo entre equipes técnicas do mesmo tamanho. A conta também mostra o limite: cortar 10% da melhor ligação poupa pouco mais de meia semana em 20. Um contrato só muda o jogo quando corta a ligação de verdade.

## O manual de 1996 e o ciclo de hoje, fase a fase
Comparar os dois textos mostra o que mudou em trinta anos. A coluna da esquerda foi lida no TAFIM [@tafim1996, p. xiv-xvii]. A correspondência é interpretação desta aula.

| TAFIM, volume 4 | ADM | O que mudou |
|---|---|---|
| 1. Iniciação e moldura | Preliminar, A e parte de B | A preparação da equipe virou fase própria; a visão ganhou vida separada |
| 2. Caracterização do estado atual | Primeira metade de B, C e D | O retrato atual deixou de ser uma etapa única e entrou em cada domínio |
| 3. Arquitetura alvo | Segunda metade de B, C e D | O alvo é feito por domínio, e não de uma vez |
| 4. Oportunidades | E | Quase igual: pacotes e ganhos rápidos |
| 5. Opções de migração | E e F | Os platôs viraram arquiteturas de transição |
| 6. Planejamento da implementação | F | Quase igual: plano do primeiro platô |
| 7. Administração | G e H | A conferência do que foi construído ganhou fase própria |

Três diferenças merecem atenção. **A primeira** é a ordem do retrato e do alvo. No TAFIM, as quatro visões do estado atual são caracterizadas antes de começar o alvo. No ADM, o par "hoje e alvo" se repete por domínio, o que permite terminar um domínio sem ter fotografado os outros.

**A segunda** é a fase G. No TAFIM, acompanhar a aderência dos projetos é uma tarefa dentro da administração, ao lado das revisões trimestrais e semestrais [@tafim1996, p. 8-2 e H-1]. O ADM separa a conferência da obra (G) da decisão de mudar (H). A dissertação de Chequer, na PUC-Rio, dá um indício de que a separação importa. Ele comparou as 84 atividades que identificou no ADM da versão 9 com o guia de planejamento de TI do governo federal brasileiro. Só 15 atividades encontraram par, e **nenhuma** das fases G e H [@chequer2013, p. 52]. O guia planejava e parava antes da obra. O ADM continua até conferir.

**A terceira** é a gestão de requisitos, que o desenho do ADM põe no centro do círculo e o do TAFIM não tem [@tafim1996, p. xiv]. A aula [aula:requisitos] cuida dela.

## A ordem do relatório não é a ordem da descoberta
Em 1986, Parnas e Clements publicaram um artigo com um título que parece piada: um processo racional de projeto, como e por que fingi-lo. A tese tem duas metades.

A primeira: ninguém projeta em linha reta. As pessoas não sabem dizer tudo o que querem, detalhes só aparecem durante a construção, fatos externos mudam, ideias prontas contaminam e todo mundo erra [@parnas1986, p. 2]. A segunda: mesmo assim vale a pena descrever um processo ideal e escrever os documentos **como se** ele tivesse sido seguido. Isso orienta quem está perdido, aproxima o resultado do ideal, facilita a revisão por gente de fora e permite medir o avanço [@parnas1986, p. 3].

O artigo fala de software, e a transposição para o ADM é nossa. Ela resolve boa parte da briga entre "o ADM é uma sequência" e "o ADM não é uma sequência". As letras de A a H são uma ótima ordem para **ler e revisar** uma arquitetura: promessa, trabalho, dados e sistemas, plataforma, pacotes, plano, obra, mudança. Elas não precisam ser a ordem em que a equipe **descobriu** cada coisa.

| Artefato | Ordem que ele segue | O que registrar |
|---|---|---|
| Dossiê para quem decide | De A a H, limpo | A decisão que vale hoje e por quê |
| Diário da equipe | A ordem real, com idas e vindas | O que a medida desmentiu e que fase reabriu |

Misturar os dois faz mal aos dois. Um dossiê com todas as hesitações não é lido. Um diário reescrito para parecer linear apaga justamente o que a próxima volta precisa saber. Há também uma linha ética: fingir a ordem na apresentação é aceitável; esconder que a medida falhou não é.

## Por onde o benefício passa antes de chegar
Se o ADM funciona, por qual mecanismo? O estudo quantitativo mais útil que lemos é o de Foorthuis e colegas, com 293 questionários válidos de 116 organizações nos Países Baixos, coletados entre outubro de 2009 e maio de 2010 [@foorthuis2015, p. 11]. Eles não perguntaram sobre o TOGAF. Perguntaram sobre dez práticas, como avaliação de conformidade, apoio visível da direção, troca de conhecimento e ajuda a projetos, e sobre dezoito benefícios percebidos.

O modelo que emergiu tem uma forma clara. As práticas **não** levam direto ao resultado. Elas aumentam a conformidade dos projetos e o entendimento da arquitetura. Esses dois aumentam capacidades, como controlar a complexidade e integrar sistemas. Só então aparece o desempenho [@foorthuis2015, p. 9-10 e 15-16]. O caminho direto das práticas ao desempenho dos projetos não foi estatisticamente significativo, e acrescentar o caminho direto ao desempenho da organização quase não melhorou o modelo: a variância explicada passou de 0,598 para 0,610 [@foorthuis2015, p. 15].

```svg alt="Seis caixas ligadas por setas. Práticas levam a conformidade e a entendimento, que levam a capacidades. Dali se chega ao desempenho da organização; o entendimento chega aos projetos" legenda="Siga as setas de cima para baixo. As práticas não tocam o resultado direto. Desenho simplificado do modelo de Foorthuis e colegas: omite parte das ligações."
<svg viewBox="0 0 400 370" font-family="system-ui"><rect width="400" height="370" fill="#0f1419"/><rect x="110" y="10" width="180" height="52" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="200.0" y="32" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Práticas</text><text x="200.0" y="52" font-size="15" text-anchor="middle" fill="#a9b7c6">dez, no estudo</text><rect x="12" y="104" width="180" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="102.0" y="126" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Conformidade</text><text x="102.0" y="146" font-size="15" text-anchor="middle" fill="#a9b7c6">dos projetos</text><rect x="208" y="104" width="180" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="298.0" y="126" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Entendimento</text><text x="298.0" y="146" font-size="15" text-anchor="middle" fill="#a9b7c6">da arquitetura</text><rect x="110" y="198" width="180" height="52" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200.0" y="220" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Capacidades</text><text x="200.0" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">integrar, alinhar</text><rect x="12" y="304" width="180" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="102.0" y="326" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Organização</text><text x="102.0" y="346" font-size="15" text-anchor="middle" fill="#a9b7c6">60% explicado</text><rect x="208" y="304" width="180" height="52" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="298.0" y="326" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Projetos</text><text x="298.0" y="346" font-size="15" text-anchor="middle" fill="#a9b7c6">14% explicado</text><path d="M160 62L110 94" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M104 102l4-13 8 9z" fill="#a9b7c6"/><path d="M240 62L290 94" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M296 102l-4-13-8 9z" fill="#a9b7c6"/><path d="M110 156L160 188" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M166 196l-12-3 7-9z" fill="#a9b7c6"/><path d="M290 156L240 188" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M234 196l12-3-7-9z" fill="#a9b7c6"/><path d="M160 250L110 294" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M104 302l5-12 8 9z" fill="#a9b7c6"/><path d="M340 156V294" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M340 303l-6-12h12z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M160 62L110 94L110 156L160 188L160 250L110 294"/></circle></svg>
```

Duas leituras para quem usa o ADM. Primeira: os produtos das fases valem pelo entendimento e pela aderência que provocam. Um modelo aprovado que ninguém consulta interrompe a corrente no primeiro elo. Segunda: o mesmo modelo explica cerca de 60% da variação do desempenho percebido da organização e 14% da variação dos benefícios nos projetos. Quem carrega o esforço da conformidade, a equipe do projeto, é quem menos percebe retorno. Isso ajuda a explicar a resistência e sugere um dever: a cada volta, mostre à equipe do projeto o que ela ganhou.

## Assinar não é aderir
O mesmo estudo abriu a caixa das dez práticas para ver quais se ligam a cada resultado. Três achados mudam a forma de tocar as fases [@foorthuis2015, p. 17-18]:

- **Ser conferido é o que mais pesa.** A avaliação de conformidade tem a ligação mais forte com projetos que seguem a arquitetura. Depois vêm o apoio visível da direção e a troca de conhecimento entre quem desenha e quem constrói.
- **A aprovação formal pesa contra.** Controlando as outras práticas, a aprovação oficial se associa a **menos** aderência (coeficiente de −0,11, com $p$ de 0,010). Os autores tratam o resultado como inesperado e oferecem duas explicações: burocracia, ou a acomodação de quem acha que assinar resolveu.
- **Modelos de documento não movem o ponteiro.** As práticas centradas em artefatos de projeto não mostraram efeito notável.

Compare com o que muita equipe faz ao "implantar o ADM": produz modelos de documento, colhe assinaturas ao fim de cada fase e deixa a conferência da fase G para depois. É investir nas duas práticas que o estudo não ligou à aderência e adiar a que mais se ligou.

O dado interessa em especial a um banco. Na amostra, governo e finanças ficaram um pouco abaixo dos demais setores em conformidade, entendimento e capacidades [@foorthuis2015, p. 17]. E ele tem um limite: um coeficiente de −0,11 é pequeno, veio de uma exploração e pede repetição antes de alguém abolir aprovações. Em setor regulado, a assinatura também cumpre deveres que o estudo não mediu.

::: limite O que esse estudo não prova
São percepções colhidas uma vez, sem grupo de comparação. O desenho é exploratório, e os autores dizem isso. Correlação entre "temos boas práticas" e "temos bons resultados" também aparece quando organizações bem geridas respondem bem às duas perguntas. A amostra veio de redes e conferências de arquitetura, onde o entusiasmo é maior que na média.
:::

## Vinte e dois pontos de ganho, trinta e cinco reivindicados
O modelo de Foorthuis mostra por onde o benefício passa. Falta ver quem se diz autor dele quando ele chega, porque isso costuma decidir a volta seguinte.

Um instituto de terras fictício prometeu entregar 90% dos títulos de propriedade em até 60 dias. A primeira volta do ciclo parou em 41%. A segunda, em 63%. Noêmia, a arquiteta principal, pediu a cada área uma linha: quanto desses 22 pontos veio do que vocês mudaram?

| Área | O que mudou na volta 2 | Pontos que diz ter trazido |
|---|---|---|
| Topografia, de Valdir | Medição com drone | 15 |
| Tecnologia, de Samira | Consulta direta ao cartório | 12 |
| Atendimento, de Dirce | Lista de documentos conferida na chegada | 8 |

A soma dá 35. A secretaria vai financiar uma área só na volta 3, e perguntou "quem trouxe o resultado?".

Ninguém mentiu. Valdir passou o ano no sol, viu o terreno que levava três dias ser medido em uma manhã, e foi ele quem convenceu a secretaria a pagar o programa inteiro. Samira viu sumir uma pilha de ofícios. Dirce disse 8 e pediu desculpa pelo número alto. Juliana Schroeder, Eugene Caruso e Nicholas Epley estudaram esse excesso em autores de artigos e em grupos de estudo: a soma do que cada pessoa diz ter feito passa de 100%, e passa mais quando o grupo é maior. Parte do motivo é que cada um enxerga melhor o próprio trabalho. O excesso diminuiu quando as pessoas pensaram, de forma explícita, no que as outras fizeram [@schroeder2016]. Lemos o resumo. São pessoas, e não diretorias que disputam verba. Com dinheiro na mesa, esperamos mais excesso, e isso é suposição nossa.

### O que os nove escritórios contam
As três mudanças não chegaram a todos os lugares ao mesmo tempo. Foi um atraso que irritou todo mundo, e é a única coisa que permite responder. Os escritórios têm o mesmo volume.

| Escritórios | O que receberam | Antes | Depois |
|---|---|---|---|
| 5 | Só a lista | 41% | 57% |
| 1 | Lista e cartório | 41% | 66% |
| 3 | Lista, cartório e drone | 41% | 72% |

A lista trouxe 16 pontos, em todos. O cartório acrescentou 9, em quatro dos nove: 4 pontos no conjunto. O drone acrescentou 6, em três dos nove: 2 pontos. São 16 + 4 + 2 = 22. A mudança mais barata, da área que menos pediu, fez quase três quartos do ganho.

A tabela é um indício, e tem furos. Um escritório sozinho separa o efeito do cartório do efeito da lista. Os três do drone podem ter terreno mais simples. E a conta supõe que os efeitos se somam.

### O que fazer com uma tabela que contraria o patrocinador
Escrever "foi um esforço de todos" preserva Valdir, e o dinheiro vai para quem falou mais alto. Projetar a tabela na reunião diz a verdade e transforma o homem que abriu a porta em exemplo de exagero.

Noêmia levou a folha a Valdir na véspera, com uma pergunta: "o que o drone faz que esta medida não vê?". Ele respondeu na hora: brigas de divisa. Ela não tinha como conferir, e não prometeu dizer que era verdade. Prometeu medir na volta 3. Na reunião, apresentou os escritórios, os furos e uma proposta: levar o cartório aos cinco que faltam. Se o efeito se repetir, são uns 5 pontos. O drone nos seis que faltam daria uns 4, pelo triplo do preço.

**O preço.** Valdir não apareceu nas duas reuniões seguintes, e o programa perdeu a voz mais forte que tinha na secretaria. Avisar antes poupou a surpresa. Não comprou o acordo.

::: exercicio Quatro áreas e catorze pontos
Uma medida subiu 14 pontos. Quatro áreas dizem ter trazido 9, 7, 4 e 3. Todas as mudanças entraram no mesmo dia, em todos os lugares. Escreva o que você responde à direção e o que combina para a próxima volta.
:::
::: solucao
As falas somam 23, ou 9 pontos a mais do que houve. Resposta possível: "Ganhamos 14 pontos com quatro mudanças simultâneas. Não sei repartir o ganho, e ninguém consegue com estes dados. Na próxima volta, cada mudança entra em um grupo de lugares por vez, em ordem sorteada. Isso atrasa o último grupo em seis semanas e nos dá a resposta".

**Correção, de 0 a 5.** Recusa repartir os 14 na proporção das falas (2). Propõe entradas em datas ou lugares diferentes (1). Diz o que essa separação custa (1). Pede a cada área que escreva primeiro o que as outras fizeram (1).
:::

**Um degrau acima.** Como principal, Noêmia muda o contrato da volta: a ordem em que cada mudança chega a cada lugar passa a ser escolhida para ensinar, e o crédito deixa de depender da memória. Uma diretora olha para a própria pergunta. Com uma verba só para quem "trouxe o resultado", ela pagou três áreas para aumentar o número e nenhuma para dizer "não sei". Se quer a verdade sobre a volta 2, o dinheiro da volta 3 não pode ser o prêmio.

# quebre
## Os antepassados do ADM foram avaliados, e o resultado foi ruim
Antes de perguntar se o ADM funciona, vale olhar a família. Os métodos por etapas dos anos 1970 e 1980 foram estudados em campo, o que o ADM quase não foi.

Goodhue, Kirsch, Quillard e Wybo reconstruíram a história de quatro planejamentos de dados em três organizações, feitos com métodos da linha do BSP. Todos foram caros: perto de meio milhão de dólares cada um, e de 6 a 12 meses [@goodhue1990, p. 21]. Um dos casos considerados bem-sucedidos traz a frase mais incômoda. A pessoa que o dirigiu disse que provavelmente não gastaria aquele dinheiro de novo, porque o processo demora demais, custa demais e não parece produzir um plano tão melhor [@goodhue1990, p. 19]. Um gestor da mesma empresa resumiu o defeito: o método trouxe à tona o segundo problema mais importante de todo mundo e o primeiro de ninguém.

O estudo cita um levantamento anterior, de Lederer e Sethi, com 80 executivos de TI: insatisfação moderada com os recursos exigidos e alta com a execução dos planos [@goodhue1990, p. 3]. E lista por que é difícil implantar: o negócio muda durante o planejamento, a direção não consegue dar o tempo pedido, e fica nebuloso se o produto é um plano, uma arquitetura ou um banco de dados.

Há um detalhe a favor da tese desta aula. O único caso que avançou rumo aos sistemas integrados foi aquele em que a direção via o compartilhamento de dados como crítico para sua estratégia [@goodhue1990, p. 23]. Interesse não bastava. Dito no vocabulário do ADM: a fase A foi verdadeira ali, e protocolar nos outros.

## O plano completo serve a um objetivo, e as equipes têm cinco
O achado mais útil de Goodhue e colegas é uma pergunta: o que vocês querem que o planejamento produza? Eles separam cinco objetivos e julgam o método por cada um [@goodhue1990, p. 6-7 e 21-29]. Os métodos estudados pedem descrever tudo antes de escolher, como o ADM feito por inteiro. Por isso a tabela ajuda a decidir hoje.

| Objetivo | O que o estudo concluiu sobre o plano completo | Para o ADM, sugere |
|---|---|---|
| Sistemas totalmente integrados | É onde o método cabe, se a direção depende disso | Ciclo completo, com patrocínio provado |
| Uma arquitetura de dados | Pode servir, e sai cara; precisa ser cobrada para valer | C reforçada, com G desde o início |
| Escolher o que fazer primeiro | Esforço demais em áreas que não importam | A e E curtas, sem detalhar B a D |
| Repensar o trabalho | O volume de detalhe afoga a criatividade | B com quem opera, sem modelar tudo |
| Educar e aproximar pessoas | Benefício real, caro se for o único | Conversa, e não um ciclo |

A última coluna é desta aula. O estudo registra ainda um efeito perverso: um método que exige meio ano de dedicação atrai quem pode ser dispensado da operação, e não quem mais a conhece [@goodhue1990, p. 27]. Se as pessoas certas não têm tempo para o seu ciclo, isso é uma medida do ciclo, e não das pessoas.

## Três governos mostram o que acontece quando o ciclo não fecha
**Estados Unidos, Defesa.** Depois de mais de 10 anos e ao menos 379 milhões de dólares, a arquitetura de negócios do Departamento de Defesa tinha capacidade limitada de orientar e restringir investimentos. O GAO apontou, entre outras causas, a falta de um plano detalhado [@gao2013]. O caso usa outra moldura, não o TOGAF. Ele ilustra a quebra do ciclo: muita descrição e pouca consequência sobre a decisão de gastar.

O mesmo órgão registrou ganhos em outros lugares. Quatro agências, além do Departamento do Interior, relataram benefícios financeiros ligados à arquitetura, entre eles 179 milhões de dólares na própria Defesa, por enxugar operações da Marinha e aposentar sistemas entre 2008 e 2010 [@gao2012, p. 11]. Os valores foram relatados pelas agências. Quem cita só um dos dois números conta meia história.

**Finlândia.** O governo criou um método próprio e obrigou o setor público a usá-lo por lei. Katja Penttinen acompanhou o caso com dados de 2007 a 2017. Segundo a universidade, ela concluiu que o avanço foi lento e o impacto, fraco, com sinais de cansaço em relação ao próprio conceito. A autora diz que não recomenda o modelo a outros países: obrigou-se o uso sem garantir recursos, competência ou incentivo [@penttinen2018]. Lemos a notícia oficial da defesa, e não a tese, cujo repositório estava fora do ar.

**Brasil.** O governo federal discutiu em fóruns, entre 2014 e 2017, uma moldura própria de arquitetura corporativa, o FACIN. O estudo de Vilela-Cury, Ramos, França e Montezano analisou os documentos e os fóruns do período. As autoras associam a descontinuidade à falta de apoio da alta administração e apontam também dificuldade de aplicação prática. Quando o artigo foi escrito, as páginas da moldura já não estavam disponíveis, e as autoras leem o caso como a dificuldade de um programa sobreviver à troca de governo [@vilela2023].

Os três casos têm um padrão. Nenhum falhou por falta de fases. Falhou o elo entre a arquitetura e alguém com poder, dinheiro e motivo para usá-la.

## O estudo de caso mais citado contra o TOGAF, lido com o mesmo rigor
Em 2018, Kotusev publicou o estudo que a parte curta desta aula menciona. Uma universidade australiana com cerca de 500 pessoas em TI e 20 arquitetas e arquitetos declarava o TOGAF como sua moldura principal. Ele fez nove entrevistas, com sete papéis diferentes, e leu mais de 200 documentos [@kotusev2018, p. 325 e 328].

O que encontrou: só uma recomendação importante tinha sido adotada, a divisão em domínios, e com mudanças. O ADM, a estrutura de conteúdo e o vocabulário não eram usados [@kotusev2018, p. 334]. A pessoa que dirigia a área disse as duas coisas na mesma fala: que o TOGAF era a referência central e que quase nada dele era usado.

Daí o autor sobe para uma conclusão bem mais larga: não haveria razão válida para crer que alguma organização tenha achado o TOGAF útil em sentido real [@kotusev2018, p. 338-339]. Vamos separar as peças do argumento.

| Passo do argumento | O que o sustenta | O que o enfraquece |
|---|---|---|
| Nesta universidade, o ADM não foi seguido | Entrevistas e documentos cruzados | Quase nada; é a parte forte |
| O que foi adotado não é exclusivo do TOGAF | História das ideias, bem documentada | Um método pode ser útil por **reunir** ideias antigas |
| Não há caso publicado de sucesso | Revisão de 1.075 publicações do próprio autor | Ausência de registro não é prova de ausência |
| O antecessor fracassou, logo o sucessor é suspeito | O TAFIM foi abandonado | A origem de uma ideia não decide se ela funciona |
| A universidade é um caso típico | Porte médio, setor citado como usuário | Um caso não permite estimar frequência |

O próprio artigo recua no fim: diz que o estudo não dá respostas fundamentadas à maioria das perguntas que levanta e deve ser visto como um primeiro passo [@kotusev2018, p. 342]. Há também um interesse a declarar. O autor vende livros e consultoria com uma visão alternativa, como informa o site dele. Isso não invalida o dado. Pede de nós o mesmo cuidado que ele pede diante do que o The Open Group afirma sobre o próprio produto.

O indício mais forte dele está em outro estudo. Entre 27 organizações, cinco constavam da lista oficial de usuárias do TOGAF. Ele não encontrou diferença visível entre os documentos usados por elas e pelas demais [@kotusev2019, p. 113]. Aqui há comparação, ainda que pequena, e 24 das 27 organizações são australianas [@kotusev2019, p. 114].

## Uma defesa do planejamento que vem de fora da TI
Até aqui, o planejamento por etapas parece só perder. Há um corpo de pesquisa que o defende, em outra área. George, Walker e Monster reuniram 87 correlações de 31 estudos sobre planejamento estratégico e desempenho, em empresas e governos. A associação média é positiva: 0,229, com intervalo de 95% entre 0,186 e 0,271. Usando uma só correlação por estudo, sobe para 0,255. Os autores a classificam entre pequena e moderada [@george2019, p. 814-815]. Os estudos discordam muito entre si: a parcela da variação que vem de diferenças reais entre eles, e não do acaso, passa de 90%.

Três detalhes do estudo interessam a quem escolhe um método de arquitetura:

- **O planejamento formal foi o que mais se associou ao desempenho.** O participativo teve associação menor. Isso contraria a crença comum de que a formalidade é sempre o defeito.
- **O tipo de resultado importa.** A ligação é mais forte com eficácia, atingir o que se propôs, do que com eficiência, gastar menos.
- **A régua infla o efeito.** Estudos com mais de uma fonte de dados acharam associações menores. Quando a mesma pessoa responde sobre o plano e sobre o resultado, os dois tendem a combinar.

O terceiro ponto pesa sobre Foorthuis e van de Wetering, que perguntaram as duas coisas às mesmas pessoas. O primeiro pesa contra quem descarta fases e registros como burocracia por definição.

Como conciliar isso com o fracasso dos planos de dados? Uma hipótese desta aula: planejamento estratégico define **aonde ir** e distribui recursos; os planos de Goodhue desenhavam **tudo o que existe** antes de escolher. O primeiro cabe em uma fase A bem feita. O segundo é um B, C e D sem fim. Se a hipótese estiver certa, o valor do ADM se concentra nas pontas, em prometer com clareza e em conferir a obra, e o risco mora no meio. Correlação média entre estudos não prova isso; só torna a pergunta boa.

## Por que alguém declara um método que não segue
A universidade australiana dizia usar o TOGAF. Seria mentira? Há uma explicação que dispensa má-fé.

Um método adotado faz dois serviços. Por dentro, organiza o trabalho. Por fora, **sinaliza**: diz à auditoria, à diretoria, a fornecedores e a candidatas a uma vaga que aquela área é séria. O segundo serviço funciona mesmo quando o primeiro não acontece, porque quem olha de fora vê o nome, e não o uso. Declarar custa pouco. Seguir custa muito. Quando ninguém confere, o previsível é ver muita declaração e pouco uso.

A leitura faz três previsões que você pode checar na sua organização. O nome do método aparecerá mais em apresentações para fora do que em atas de decisão. A cobrança externa aumentará documentos, e não reaberturas de fase. E a distância entre o declarado e o feito cairá quando alguém pedir o registro da última fase reaberta, que é caro de inventar.

Este argumento é da aula e aplica uma ideia geral sobre sinais baratos e caros. Kotusev chega perto por outro caminho, ao tratar o uso do TOGAF como simbólico e a área como sujeita a modas de gestão [@kotusev2018, p. 339]. A diferença importa para agir. Se é moda, espere passar. Se é sinal, mude o que se confere.

## Existe uso real, e ele também é modesto
A afirmação de que ninguém usou o ADM não sobrevive a uma busca. Agnes Nakakawa e colegas relataram, em 2013, dois trabalhos em Uganda guiados por ele: um serviço de radioterapia e um centro de pesquisa clínica. A equipe criou uma técnica de colaboração para as fases A a D, porque julgou que o método diz o que produzir e apoia pouco a conversa entre as pessoas [@nakakawa2013, p. 57 e 67-68].

As notas foram altas em quase tudo. Em uma escala de 1 a 5, a liberdade para expressar a própria opinião recebeu 4,43 em um lugar e 4,67 no outro. A exceção ensina mais: o estímulo a criticar ideias de forma construtiva recebeu 1,50 no hospital e 4,56 no centro de pesquisa [@nakakawa2013, p. 70]. A mesma técnica, com o mesmo método, deu resultados opostos conforme o lugar. E os limites são claros: as pessoas avaliaram as sessões, o trabalho parou na visão, e a equipe diz que os efeitos só se conheceriam depois da implantação, fora do alcance do estudo [@nakakawa2013, p. 67 e 69].

Há também uma produção numerosa de estudos de caso que aplicam o ADM a uma empresa e terminam no desenho. Dois exemplos da Indonésia, de que lemos só os resumos: um para um aplicativo de transações de uma rede de lojas [@fianty2023] e outro para uma locadora de equipamentos pesados [@safrianto2025]. Os produtos são modelos, lacunas, recomendações e roteiro. O segundo resumo afirma ganhos de planejamento e agilidade, e o método que descreve, com entrevistas e levantamento de sistemas, não inclui medição depois da implantação. Se a volta termina na fase F, falta a única parte que diria se ela valeu.

::: experimento Leia um estudo de caso em cinco perguntas
1. A organização tinha uma medida **antes**? Qual era o valor?
2. O que foi construído, além do documento?
3. A medida foi repetida **depois**? Quanto tempo depois?
4. Quem avaliou tinha interesse no resultado?
5. O que mais mudou no mesmo período?

Um estudo que para na pergunta 2 mostra que o método **pode ser executado**. Só a partir da 3 ele começa a mostrar que **serve**. A escala é da aula.
:::

## O que dá para afirmar hoje, e com que força
| Afirmação | Força | Base |
|---|---|---|
| O ADM descende de métodos por etapas dos anos 1960 a 1990 | Alta | Documentos da época [@kotusev2016hist; @tafim1996] |
| Declarar TOGAF não significa seguir o ADM | Média para alta | Um caso profundo e uma comparação de 27 organizações [@kotusev2018; @kotusev2019] |
| Boas práticas de arquitetura andam junto com benefícios percebidos | Média | Pesquisas transversais com 293 e 299 respostas [@foorthuis2015; @vandewetering2020] |
| Planejar formalmente anda junto com desempenho, fora da TI | Média | 87 correlações de 31 estudos [@george2019] |
| O ADM **causa** benefícios | Muito baixa | Nenhum estudo com comparação antes e depois apareceu em nossa busca |
| O ADM é inútil | Muito baixa | Extrapola um caso; há usos documentados [@nakakawa2013] |

A penúltima e a última linhas têm a mesma força. Quem vende o método e quem o ataca costumam pular essa informação.

O campo inteiro tem o mesmo ponto fraco. Na revisão de 1.075 publicações sobre arquitetura corporativa, 54,2% eram conceituais, e mais de dois terços das que recomendavam algo o faziam sem base empírica [@kotusev2017, p. 10 e 12]. Uma tese recente sobre governos do Egito e de Gana parte da mesma falta: sem métricas comuns, muitos governos não conseguem dizer que valor a arquitetura trouxe [@nehemia2023].

## Quem paga quando o ciclo vira ritual
Um método também distribui poder. Quem domina o vocabulário das fases fala com mais autoridade na reunião. Quem conhece a operação, e não conhece as letras, pode sair dela com a impressão de que não entendeu o próprio trabalho. Na pesquisa de Nakakawa, metade das pessoas arquitetas reconheceu que explica o valor da arquitetura em uma linguagem abstrata para quem escuta [@nakakawa2013, p. 11].

O custo do ritual cai em lugares previsíveis: na equipe do projeto, que preenche o documento e, segundo Foorthuis, percebe pouco retorno; em quem atende no balcão, que espera mais um trimestre pela correção de um campo; e na cliente, que digita o mesmo dado duas vezes enquanto a visão é aprovada. Três sinais de que isso está acontecendo: ninguém lembra a última fase reaberta, a medida da fase A não aparece na ata da fase G, e as pessoas pedem o documento "por causa do TOGAF".

# agora
## Um contrato de volta para usar na segunda-feira
Este é o menor documento que transforma o ADM em ciclo de aprendizagem. Cabe em uma página, é escrito antes da volta e reaberto no fim. O exemplo está preenchido para a volta 2 do Banco Alameda, com dados fictícios.

| Campo | Preenchido |
|---|---|
| Promessa que não mudou | 90% das contas prontas em um dia útil |
| Medida de partida | 62%, na semana de 1º a 5 de junho |
| Fase de recomeço e causa | C. Um dado do cadastro é digitado duas vezes |
| Certeza na causa, e de onde vem | 85%. Sete de dez pedidos atrasados pararam ali |
| O que continua valendo, e por quê | A e B. A promessa e o fluxo não mudaram |
| Medida esperada e data | De 80% a 88%, na semana de 14 de setembro |
| O que faria a equipe voltar a A | Medida abaixo de 70%, ou mudança de promessa |
| O que faria a equipe parar | Medida de 90%, ou ganho esperado menor que 6 pontos |
| Quem decide na data | A diretora de operações |

De onde sai cada campo: a certeza e o ponto de recomeço vêm do lema da parte "Linha a linha"; o limite de parada, da regra do ganho decrescente; a data e a medida esperada, da falha mais comum dos programas auditados pelo GAO, que tinham objetivo e não tinham medida [@gao2012, p. 12]. O modelo de documento é da aula. Não encontramos estudo que o tenha testado.

**Quando não usar.** Se a mudança cabe em uma equipe e pode ser desfeita em um dia, converse e faça. Se a direção já decidiu e não vai rever, o contrato vira teatro. Se ninguém consegue medir a promessa, o primeiro trabalho é construir a medida, e não desenhar a arquitetura.

## Nove conselhos de 1996, usados como auditoria
O manual do TAFIM traz no resumo executivo uma lista de fatores críticos de sucesso [@tafim1996, p. xvii-xviii]. Transformada em perguntas, ela serve para examinar uma volta que já aconteceu. A coluna do sinal é nossa.

| Conselho | Pergunta para a sua última volta | Sinal de que falhou |
|---|---|---|
| Guiado pelo negócio | Que resultado de negócio cada produto apoiou? | Ninguém fora da TI lembra o nome do programa |
| Participativo | Quem opera estava nas sessões ou só recebeu a ata? | A primeira objeção vem depois da aprovação |
| Rápido | Quantos dias entre a dúvida e a primeira entrega? | O calendário tem fases, e não resultados |
| Resolver por suposição | Que suposições foram escritas? | O trabalho parou à espera de um dado |
| Arquitetura, e não projeto detalhado | O que foi deixado para quem constrói? | O documento descreve telas |
| Conjunto mínimo | Que padrão foi recusado por ser desnecessário? | Nenhum |
| Resultado acima do método | Que passo foi pulado, e com que motivo? | "Todos os passos foram cumpridos" é a única defesa |
| Aberto | Quem discordou, e onde está escrito? | O rascunho circulou só entre arquitetas e arquitetos |
| Contínuo | Quando foi a última revisão depois da entrega? | O arquivo não muda desde a aprovação |

Duas ou três falhas por volta são normais. A mesma falha em duas voltas seguidas é um assunto para a fase H. E repare no que a lista é: conselhos sensatos de 1996, sem teste posterior que tenhamos encontrado. Use-a como roteiro de conversa, e não como nota.

## Que leitura do ciclo cabe no seu problema
Rittel e Webber separam problemas domesticados, com formulação clara e fim reconhecível, dos perversos, em que definir já é tomar partido [@rittel1973, p. 160-162]. A separação ajuda a escolher entre as três leituras do ADM. O cruzamento é desta aula.

| Situação | Leitura que cabe | Por quê |
|---|---|---|
| Trocar um sistema fora de suporte por outro equivalente | Sequência | A meta é clara, e a surpresa mora na execução |
| Abrir conta em um dia, com causas desconhecidas | Ciclo de aprendizagem | A meta é clara, e o caminho não |
| Decidir o que a empresa deve fazer em cinco anos | Mapa de perguntas, com voltas curtas em cada aposta | Nem a meta tem acordo |
| Cumprir uma regra com data marcada | Sequência, com uma volta pequena de teste antes | O prazo não aceita descobrir no fim |

O erro mais comum é aplicar a primeira linha à terceira: um cronograma de A a H para uma questão em que as diretorias ainda não concordam sobre o que é sucesso. O cronograma fica pronto, e o desacordo reaparece na fase F, na hora de pagar.

## Exercícios
::: exercicio 1. Do sintoma à fase
Para cada achado, diga em que fase recomeçar e o que provavelmente continua valendo. (a) A cliente desiste porque precisa ir à agência assinar. (b) O sistema de análise responde em 40 segundos quando há mais de 200 pedidos por minuto. (c) A diretoria decidiu atender também empresas. (d) O que foi construído ignora o padrão combinado para telefone.
:::
::: solucao
(a) **B**. O problema está no trabalho, e a promessa continua a mesma. Dados e tecnologia podem mudar em consequência.
(b) **D**, se a causa for capacidade da plataforma. Se a demora vier de consultas repetidas a um dado mal organizado, é **C**. O sintoma sozinho não decide, e a resposta completa diz que evidência separaria as duas.
(c) **A**. Mudou para quem é a promessa. Tudo o que vem depois precisa ser conferido, mesmo que sobreviva.
(d) **G**. O desenho está certo e a obra não. Voltar a C para redesenhar premiaria o desvio.
:::

::: exercicio 2. A conta do atalho
Uma equipe tem um ciclo de 20 semanas. A visão custa 5, o negócio custa 3 e o resto custa 12. Ela tem 65% de certeza de que a causa está nos dados. Recomeça em C ou desde A? Quanto vale um diagnóstico que levaria a certeza a 90%?
:::
::: solucao
O trecho curto custa 12, e $c/F = 12/20 = 60\%$. Com 65%, o atalho vence por pouco: $12 + 0{,}35 \times 20 = 19$ semanas contra 20.

O diagnóstico reduz o custo esperado do atalho para $12 + 0{,}10 \times 20 = 14$. A diferença é de 5 semanas, e esse é o preço máximo que vale pagar por ele. A resposta madura acrescenta que a margem de uma semana é menor que o erro de qualquer uma dessas estimativas. Com 65%, a decisão está em cima do muro, e o diagnóstico é a melhor compra.
:::

::: exercicio 3. A matriz da sua organização
Duas frentes, dados e tecnologia. Cada semana gasta em dados gera 0,8 semana de retrabalho em tecnologia, e cada semana em tecnologia gera 0,9 em dados. O processo converge? E se um contrato reduzir 0,9 para 0,3?
:::
::: solucao
Para a matriz com zeros na diagonal e valores $a$ e $b$ fora dela, os autovalores são $\pm\sqrt{ab}$. No primeiro caso, $\sqrt{0{,}8 \times 0{,}9} = 0{,}849$. Converge, devagar. Com o contrato, $\sqrt{0{,}8 \times 0{,}3} = 0{,}490$.

Partindo de uma unidade em cada frente, o total resolve $x = 1 + 0{,}9y$ e $y = 1 + 0{,}8x$. Sem contrato, $x = 1{,}9/0{,}28 = 6{,}79$ e $y = 6{,}43$, ou 13,2 unidades. Com contrato, $x = 1{,}3/0{,}76 = 1{,}71$ e $y = 2{,}37$, ou 4,1 unidades. O mesmo trabalho útil sai por menos de um terço do esforço.
:::

::: exercicio 4. Leia a frase de venda
"Nosso método é baseado no TOGAF, usado por 80% das maiores empresas do mundo, e reduz custos." Separe o que a frase afirma, o que ela sugere e o que você pediria para acreditar.
:::
::: solucao
Ela **afirma** uma origem e uma taxa de uso. Números desse tipo saem do próprio The Open Group, conforme registra quem os cita [@kotusev2018, p. 323]. Ela **sugere** que uso declarado é uso real e que uso real causa economia. O primeiro salto é contestado pelos dados que vimos, e o segundo não tem estudo que o sustente em nossa busca.

O que pedir: uma organização do mesmo porte, com a medida antes e depois, o prazo, quem mediu e o que mais mudou. Se não houver, a frase honesta seria "organizamos a conversa com as perguntas do TOGAF".
:::

## Uma questão de qualificação: três dossiês, uma verba
O Banco Alameda, fictício, tem 30 semanas de equipe e três pedidos. Os números são inventados e os dados se contradizem de propósito.

- **Dossiê 1, conta digital.** Ciclo de A a H concluído. Medida: 62% no prazo, meta de 90%. A arquiteta diz ter 85% de certeza de que a causa está nos dados. A gerente de atendimento discorda: na amostra dela, 11 de 20 atrasos vieram de clientes que não entenderam o que assinar.
- **Dossiê 2, crédito.** Documentos completos até a fase F, elogiados em auditoria. Nada foi implantado. O projeto está parado há sete meses porque duas diretorias disputam quem é dona do cadastro.
- **Dossiê 3, dados de risco.** Não há documento nenhum. Uma equipe de quatro pessoas mudou um relatório por conta própria e reduziu o fechamento mensal de 9 para 5 dias. A auditoria interna pede "aderência ao ADM" antes de estender a solução.

**Pergunta.** Como você distribui as 30 semanas, por qual fase começa em cada dossiê e o que responde à auditoria? Defenda a escolha contra a melhor alternativa.

::: solucao Comentário e critérios
Não há gabarito único. Uma resposta defensável, entre outras:

**Dossiê 1.** Antes de escolher a fase, resolver o conflito entre as duas amostras. Os 85% da arquiteta e os 11 de 20 da gerente não podem estar ambos certos sobre a causa principal. Duas semanas seguindo pedidos, com critério combinado entre as duas, valem mais que qualquer desenho. Se a gerente tiver razão, a volta começa em B, e não em C. Reserva: 2 + 13 semanas.

**Dossiê 2.** O bloqueio é de direito de decisão, assunto da Preliminar. Nenhuma semana de desenho resolve. A verba aqui é quase zero: uma decisão da presidência sobre a propriedade do cadastro, com prazo. Sem ela em um mês, o dossiê sai da fila. Quem propõe "atualizar os documentos" repete o que a auditoria já elogiou e ninguém usou.

**Dossiê 3.** É o único com resultado medido. A resposta à auditoria: aderência a um método é meio, e o risco que ela protege é real. Estender sem saber quem mantém a regra, de onde vêm os dados e como desfazer seria imprudente. Proposta: escrever o que já se sabe nas perguntas de A, C e G, em 3 semanas, e estender a uma segunda área em 8.

Restam 4 semanas de folga, declaradas. **A melhor alternativa contrária** põe tudo no dossiê 1, que tem a promessa pública. Ela ganha se o atraso custar multa ou perda de clientes que os dados do enunciado não mostram.

| Critério | Insuficiente | Bom | Excelente |
|---|---|---|---|
| Diagnóstico | Aceita os números como vieram | Nota a contradição no dossiê 1 | Diz que evidência a resolveria e quanto custa obtê-la |
| Uso do ciclo | Começa tudo em A | Escolhe fases diferentes com motivo | Reconhece que o dossiê 2 não é problema de fase |
| Evidência | "O método manda" | Cita o que a medida mostra | Separa o que é medido, relatado e suposto |
| Defesa | Ignora alternativas | Compara com uma | Diz em que condição a alternativa venceria |
:::

## Um projeto de pesquisa que cabe em um mestrado
**Pergunta.** Em equipes que declaram usar o ADM, com que frequência uma fase é reaberta por causa de uma medida, e isso se associa a cumprir a promessa inicial?

**Método.** Estudo de casos múltiplos, com 8 a 12 iniciativas de duas ou três organizações. Para cada uma, reconstruir a linha do tempo pelos documentos e por entrevistas com papéis diferentes, incluindo quem opera e quem construiu. Codificar cada reabertura: fase, motivo declarado e evidência anexada.

**Dado.** Atas, versões de documentos, registros de decisão e séries da medida prometida. A versão do documento tem data, e a memória das pessoas não.

**Ameaças.** Organizações que aceitam participar tendem a ser as que se orgulham do que fazem. Reaberturas informais não deixam rastro. Iniciativas mais difíceis reabrem mais e cumprem menos, o que inverte a leitura ingênua da associação. Registrar a dificuldade estimada no início ajuda a tratar esse último ponto.

**O que já seria contribuição.** Só a primeira metade da pergunta, a frequência, já responderia algo que não encontramos medido.

# lembrar
## O debate que continua aberto
**O ADM é um processo ou um mapa?** A edição de 2022 deixou a questão mais viva. Segundo Kotusev, que comparou os textos, um volume afirma que o ADM define uma sequência recomendada, e guias da mesma coleção afirmam que ele não deve ser entendido como processo nem como sequência [@kotusev2023, p. 2-3]. Ele conclui que o método ficou impossível de criticar, por não dizer nada específico. Há uma leitura mais generosa: coleções escritas por grupos diferentes, em anos diferentes, carregam desacordos reais da profissão. As duas leituras preveem coisas distintas. Se for vagueza, a contradição continuará na próxima revisão. Se for transição, os volumes centrais mudarão de redação. A próxima correção do padrão é um dado para essa pergunta.

**Três domínios e uma camada, ou uma grade?** Robert Weisman defendeu em 2019, na Universidade de Ottawa, um doutorado que termina com um pedido de mudança ao TOGAF. Ele critica o ADM por dentro: o método mistura em uma só sequência duas coisas diferentes, a área de interesse (negócio, informação, tecnologia) e o nível de detalhe. Segurança, por exemplo, não tem lugar próprio, e o grau de detalhe esperado fica ambíguo [@weisman2019, p. 218-220]. Dietz e Hoogervorst já tinham criticado a versão 9 pela falta de uma teoria que sustente a integração prometida [@dietz2011].

**O método importa, ou importam as práticas?** Foorthuis encontrou associação entre práticas e benefícios sem perguntar por moldura [@foorthuis2015]. Van de Wetering, Kurnia e Kotusev, com 299 respostas, ligam a forma de implantar a arquitetura à inovação de processos e ao alinhamento, e estes aos benefícios [@vandewetering2020]. Se o efeito vem de conversar cedo, conferir a obra e ter apoio da direção, talvez qualquer método que provoque isso sirva. Ou talvez alguns provoquem mais que outros. Ninguém, em nossa busca, comparou.

::: aberto Três perguntas e como atacá-las
**1. O ADM causa algum benefício?** Método: comparar unidades de uma mesma organização que adotam em datas sorteadas, com a medida colhida antes. Dado: tempo, custo ou erro de um processo real. Ameaça: as unidades conversam entre si, e o efeito vaza. **O que mudaria nossa conclusão:** duas ou mais replicações com efeito parecido.

**2. Qual fase paga o próprio custo?** Método: registrar horas por fase e a decisão que cada produto mudou. Dado: agenda e registro de decisões. Ameaça: decisões importantes são poucas, e a amostra será pequena. O modelo de retrabalho da parte "Veja acontecer" pode ser estimado com esses mesmos dados.

**3. Declarar um método muda o comportamento de quem?** Método: entrevistas e observação antes e depois da certificação de uma equipe. Base teórica: o estudo das modas de gestão, que Kotusev sugere para explicar a curva de publicações da área [@kotusev2017, p. 11]. Ameaça: quem se certifica já queria mudar.
:::

## O que levar para a próxima conversa
O ciclo é antigo, e a honestidade sobre ele é rara. O manual de 1996 já pedia semanas em vez de meses e volta a qualquer ponto. Trinta anos depois, a evidência não permite dizer que o ADM funciona nem que não funciona. Ela permite dizer onde olhar: se uma medida desmentiu alguém, se uma fase foi reaberta por causa disso, e se a promessa do começo aparece na ata do fim.

Quem quiser seguir vai a [aula:togafpartes] para achar o texto certo dentro da coleção, a [aula:iteracao] para planejar as voltas e a [aula:medirea] para escolher sinais que mudam decisões.
