# ideia
## Conway falou de limite, e a frase famosa fala de cópia
O artigo de 1968 trata de qualquer grupo que desenha um sistema. Os exemplos vão de uma arma militar a uma lei e à investigação de um acidente aéreo. Para Conway, desenhar um sistema é juntar partes em um todo coerente, e um comitê que escreve uma recomendação faz isso tanto quanto uma equipe de programação [@conway1968].

::: definicao A tese, nas palavras do argumento
Uma organização que desenha um sistema fica **limitada** a produzir desenhos cuja estrutura repete a sua estrutura de comunicação [@conway1968]. O sujeito é a organização. O verbo é de restrição. O objeto é a comunicação, e não o organograma.
:::

O verbo faz diferença. "Limitada a produzir" diz que alguns desenhos ficam fora do alcance. Não diz que a organização escolhe o desenho, nem que o desenho é ruim. O próprio autor explica o mecanismo: dada uma forma de organizar o grupo, há uma classe de alternativas que ninguém consegue perseguir, porque faltam os caminhos de conversa que elas exigiriam. Daí a frase mais forte do texto, a de que não existe grupo de desenho que seja ao mesmo tempo organizado e isento [@conway1968].

O organograma entra só no fim, e com uma condição. A estrutura de comunicação se parece com a estrutura administrativa **na medida em que** o protocolo da casa obriga a falar pela linha de comando. É por isso, diz ele, que organizações de estilo militar desenham sistemas com a cara do organograma [@conway1968]. Onde as pessoas conversam por fora da hierarquia, o organograma deixa de ser um bom mapa. Quem aplica a lei olhando para as caixas da empresa usou a versão fraca do argumento.

A história da publicação também ensina. Conway enviou o texto à *Harvard Business Review*, que o recusou porque ele não teria provado a tese. A *Datamation* publicou em abril de 1968, e o nome "lei de Conway" veio de Fred Brooks, no livro *The Mythical Man-Month* [@conwaypagina]. O artigo tem um argumento, analogias e três exemplos. O mais citado cabe em uma linha: cinco pessoas fizeram um compilador de COBOL que rodava em cinco fases, e três fizeram um de ALGOL que rodava em três [@conway1968]. É uma boa história e uma amostra de dois.

## O primeiro esboço decide quem será ouvido
A parte menos citada do artigo descreve uma sequência. Primeiro vêm os limites do trabalho. Depois, uma ideia preliminar do sistema. Com ela na mão, alguém forma os grupos e reparte as tarefas. Só então os grupos se coordenam e juntam as partes [@conway1968].

Repare na ordem. A ideia preliminar aparece **antes** de alguém entender o problema a fundo, e é ela que cria os grupos. A partir daí, cada repasse de tarefa estreita o que cada grupo pode investigar. Se a primeira ideia separou "aluno" de "transporte", ninguém recebe a pergunta "e se o ponto de embarque fizer parte da matrícula?". A pergunta não foi recusada. Ela ficou sem dono.

Conway tira disso uma recomendação que raramente acompanha a citação: como o primeiro desenho quase nunca é o melhor, a organização precisa ser **flexível**, e quem a dirige deveria ser premiado por mantê-la enxuta e fácil de mudar [@conway1968]. O remédio do artigo é poder mudar de ideia. Congelar times em volta de um desenho, mesmo de um bom, vai na direção oposta.

::: exemplo Girassol, três meses antes
A rede de escolas da aula é fictícia. Imagine a primeira reunião do projeto. Alguém desenha três caixas no quadro: ensino, comida, ônibus. As caixas viram três times na semana seguinte. Em três meses, o ponto de embarque está guardado no transporte, o endereço está na matrícula, e uma criança com dois endereços vira um problema que nenhum dos três times reconhece como seu. O erro nasceu quando três palavras escritas em um quadro viraram uma divisão de pessoas.
:::

## Thompson disse quase o mesmo com a seta ao contrário
Um ano antes, em 1967, o sociólogo James Thompson publicou uma teoria das organizações com uma ideia vizinha. Pessoas têm atenção e memória limitadas. Então quem faz trabalhos que dependem muito um do outro deveria ficar junto, falar mais entre si e ter um jeito comum de resolver disputas. Colfer e Baldwin, que comparam os dois textos, não encontraram sinal de que um autor conhecesse o outro [@colfer2016, p. 10-12].

A diferença está no sentido da causa. Em Thompson, a dependência técnica pede uma organização. Em Conway, a organização molda a dependência técnica. As mesmas autoras observam um hábito simétrico: quem estuda administração costuma tratar a técnica como dada e a organização como o que se projeta; quem faz engenharia costuma tratar a organização como dada e a técnica como o que se projeta [@colfer2016, p. 12]. As duas coisas mudam, cada uma com o seu custo.

```svg alt="Duas caixas, quem conversa em cima e o que se liga embaixo. Uma seta cheia desce, marcada Conway 1968. Uma seta tracejada sobe, marcada Thompson 1967" legenda="Siga as duas setas. Conway vai da conversa para o sistema. Thompson vai do trabalho para a organização. Quem mede só a semelhança entre as caixas não sabe qual seta agiu."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><g fill="#17202c" stroke-width="2.5"><rect x="60" y="14" width="280" height="58" rx="10" stroke="#6aaeff"/><rect x="60" y="178" width="280" height="58" rx="10" stroke="#facc15"/></g><text x="200" y="38" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">quem conversa</text><text x="200" y="60" fill="#a9b7c6" font-size="15" text-anchor="middle">a organização</text><text x="200" y="202" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">o que se liga</text><text x="200" y="224" fill="#a9b7c6" font-size="15" text-anchor="middle">a técnica</text><path d="M120 72V166" stroke="#34d399" stroke-width="3"/><path d="M113 164h14l-7 12z" fill="#34d399"/><path d="M280 178V86" stroke="#c084fc" stroke-width="3" stroke-dasharray="7 5"/><path d="M273 88h14l-7-12z" fill="#c084fc"/><text x="132" y="100" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">Conway</text><text x="132" y="119" fill="#a9b7c6" font-size="15" text-anchor="start">1968</text><text x="268" y="140" fill="#c084fc" font-size="15" text-anchor="end" font-weight="700">Thompson</text><text x="268" y="159" fill="#a9b7c6" font-size="15" text-anchor="end">1967</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M120 72V166"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-1.5s" repeatCount="indefinite" path="M280 178V86"/></circle></svg>
```

Outras tradições chegaram ao mesmo ponto. A tabela separa o que cada uma acrescenta, porque a palavra "Conway" hoje cobre todas elas.

| Autoria | O que afirma | Em que sentido corre a causa |
|---|---|---|
| Thompson, 1967 | Trabalhos muito dependentes devem ficar no mesmo grupo [@colfer2016, p. 10] | Do trabalho para a organização |
| Conway, 1968 | A conversa possível limita o desenho possível [@conway1968] | Da organização para o sistema |
| Parnas, 1972 | Um módulo é uma atribuição de responsabilidade, e esconde uma decisão dos demais [@herbsleb1999, p. 63; @colfer2016, p. 5] | Do desenho para a divisão do trabalho |
| Henderson e Clark, 1990 | O conhecimento sobre como as partes se encaixam fica embutido nos canais da empresa, que deixam de ver outro encaixe [@colfer2016, p. 9 e 29] | Do produto antigo para a organização, e dela para o produto novo |
| Baldwin e Clark, 2000 | Regras de desenho permitem que grupos separados trabalhem sem se falar [@colfer2016, p. 6 e 14] | Nos dois sentidos |

Na literatura de administração, o conjunto recebeu um nome neutro: **hipótese do espelhamento** (*mirroring hypothesis*). Ela afirma que os vínculos entre pessoas, como conversar, trabalhar no mesmo lugar ou ter o mesmo empregador, correspondem às dependências técnicas do trabalho, sem dizer quem causou o quê [@colfer2016, p. 2]. É a versão que se consegue testar, e por isso quase toda a evidência desta aula fala dela.

## O espelho economiza atenção, e a novidade é o que a consome
Por que organização e sistema acabariam parecidos sem ninguém mandar? A explicação da revisão é econômica: alinhar conversa e dependência **poupa atenção**, que é o recurso escasso de quem resolve problemas difíceis. As pessoas criam vínculos onde os problemas aparecem e deixam morrer os que não usam. Se a necessidade persiste, o vínculo persiste, e o parecido surge aos poucos, por acúmulo [@colfer2016, p. 9].

"Vínculo" cobre três coisas de força diferente. **Conversar** é o mais barato e o mais difícil de observar. **Trabalhar no mesmo lugar** facilita a conversa e serve muitas vezes de substituto quando ela não foi medida. **Ter o mesmo empregador** acrescenta algo que a conversa sozinha não dá: disposição a cooperar e alguém com autoridade para encerrar uma disputa [@colfer2016, p. 8]. Dois times podem conversar toda semana e continuar presos, porque o que falta entre eles é quem decida.

Nem toda dependência gasta atenção do mesmo jeito. Puranam, Raveendran e Knudsen propuseram separar a dependência em que preciso **prever o que você fará** para escolher bem o que eu faço. Colfer e Baldwin adotam essa ideia, com o nome de interdependência epistêmica, e dela tiram uma consequência útil: quando a ligação é bem conhecida, uma regra ou um padrão resolve; quando é nova, só a troca de informação em tempo quase real resolve [@colfer2016, p. 10 e 32-33].

::: exemplo A mesma ligação, em dois momentos
Em fevereiro, a Frota ainda está descobrindo se o transporte precisa do endereço da criança, do ponto de embarque ou dos dois. A Frota não consegue desenhar a rota sem adivinhar o que Ensino vai guardar. É hora de conversar. Em agosto, o ponto de embarque tem um significado estável e um formato escrito. A ligação técnica é a mesma, e a conversa semanal virou hábito sem função.
:::

A pergunta útil deixa de ser "há dependência?" e passa a ser "ainda precisamos adivinhar o que o outro vai fazer?". Ela também diz quando a conversa pode **terminar**, que é o assunto de [aula:interacao].

## A mesma frase carrega três afirmações que pedem provas diferentes
Quando alguém diz "é a lei de Conway", pode estar afirmando uma de três coisas.

::: definicao Três versões da lei
**Descritiva:** organização e sistema costumam se parecer. **Causal:** a organização molda o sistema, e mudar uma muda o outro. **Normativa:** é bom que os dois se pareçam, e quem os alinha tem melhor resultado.
:::

A versão descritiva se apoia em correlação. A causal precisa de mais: comparar o que acontece quando a organização muda e o resto fica igual. A normativa precisa de uma medida de resultado, como defeito, prazo ou custo. Colfer e Baldwin separam a primeira da terceira de propósito e montam hipóteses distintas para cada uma [@colfer2016, p. 14-16].

A **manobra inversa de Conway** é a aposta de que a versão causal funciona como ferramenta: muda-se a organização para incentivar a arquitetura desejada. Martin Fowler atribui o termo a Jonny LeRoy e Matt Simons, em um artigo de dezembro de 2010, e avisa que mudar os times de um sistema que já existe não o conserta de imediato [@fowlerconway]. Volte a esta distinção sempre que ouvir uma citação confiante. A evidência é forte para a primeira versão, mista para a terceira e escassa para a segunda.

O livro *Team Topologies* mostra como se passa de uma versão a outra sem perceber. Ele começa com estudos da versão **descritiva**, em software, veículos e motores de avião, e conclui que a tendência vale de modo amplo. Em seguida recomenda a manobra e afirma que ela funciona, com a experiência dos autores e uma citação do livro *Accelerate* como apoio [@skelton2019, cap. 2]. O salto é da primeira versão para a segunda, e os estudos do começo não o cobrem. O texto traz a ressalva certa algumas linhas antes: moldar os caminhos de conversa torna o desenho desejado mais provável, e não o garante [@skelton2019, cap. 2].

## Uma teoria rival: as organizações copiam umas às outras
Há outra explicação para sistemas e organizações parecidos, e ela vem da sociologia. Em 1983, Paul DiMaggio e Walter Powell perguntaram por que organizações de um mesmo setor ficam cada vez mais iguais. A resposta deles dispensa a eficiência. As organizações se parecem por pressão de quem as regula ou financia, por imitação quando não sabem o que fazer, e porque os profissionais se formaram nos mesmos lugares [@dimaggio1983].

Aplique a ideia a duas empresas de comércio que têm times de "catálogo", "carrinho" e "pagamento" e um sistema com os mesmos três nomes. O defensor de Conway vê a organização moldando o sistema. O leitor de DiMaggio e Powell propõe outra história: as duas copiaram a **divisão pronta** de uma palestra, e copiaram os times e os serviços no mesmo pacote. O espelho aparece, e nenhum dos lados causou o outro.

As duas teorias fazem previsões diferentes, e isso permite separá-las.

| Observação | Se for Conway | Se for imitação |
|---|---|---|
| Os times mudam e o sistema fica | O encaixe piora, com sinais em semanas ou meses | Pouco acontece, porque os nomes já não descreviam o trabalho |
| Duas empresas com conversas muito diferentes | Sistemas diferentes | Sistemas parecidos, se seguem a mesma moda |
| Pergunta sobre a origem da divisão | "Porque é assim que trabalhamos" | "Porque é assim que se faz" |

A tabela é uma dedução da aula, e não um teste publicado. Ela tem uso prático. Quando a resposta a "por que esta fronteira?" é o nome de uma empresa famosa, a divisão pode não ter relação nenhuma com as conversas da casa.

## O que não é a lei de Conway
Quatro ideias vizinhas se misturam com ela em reuniões.

- **O custo de somar pessoas.** Quantos caminhos de conversa surgem quando o grupo cresce é o assunto de [aula:brooks]. Conway usa a mesma conta para explicar por que a conversa precisa ser restrita [@conway1968].
- **Coesão e acoplamento.** Medem a estrutura dos programas, e estão em [aula:coesao]. Aqui a pergunta é quem precisa combinar o quê por causa deles.
- **Contexto delimitado.** É uma fronteira de linguagem, em [aula:contexto2]. O nome da relação entre dois contextos está em [aula:mapa].
- **Tipos de time.** Decidir se um grupo atende o público, oferece uma plataforma ou ensina é o assunto de [aula:topologies]. O jeito de dois times trabalharem juntos está em [aula:interacao].

# imagine
## O muro mostra o encaixe e esconde o que veio antes
A analogia acerta no essencial. Cada turma trabalhou bem, e o defeito apareceu na linha entre as duas. Ele também só ficou visível no fim, quando as metades se encontraram. É o que Herbsleb e Grinter viram em um projeto de software entre o Reino Unido e a Alemanha: as especificações das interfaces não diziam o tipo das mensagens nem as suposições de desempenho, cada time testou a sua parte contra um simulador que ele mesmo escreveu, e as diferenças só surgiram na integração [@herbsleb1999, p. 65]. O simulador é a turma pintando o rio do vizinho como ela o imagina.

A imagem engana em três pontos.

- **O muro já tinha uma linha no meio.** No software, alguém decidiu onde a linha passa. A pergunta mais valiosa costuma ser se ela deveria estar ali.
- **O rio fica pronto.** Um sistema muda toda semana. Combinar a altura uma vez resolve o muro e não resolve uma ligação que muda sempre.
- **Conversar parece sempre bom.** Duas turmas que discutem cada pincelada não terminam. Uma linha bem escolhida, com a altura do rio marcada antes, dispensa a conversa. Era essa a esperança de quem inventou os módulos.

# preveja
## O palpite costuma seguir o organograma
Quem prevê fronteiras frágeis pela primeira vez pega o organograma, porque ele está pronto. A lei fala de comunicação, e o organograma mostra autoridade. Os dois se afastam em todo lugar onde as pessoas almoçam juntas, já trabalharam no mesmo projeto ou dividem um canal de mensagens.

No estudo do Reino Unido e da Alemanha, as conversas de corredor resolviam conflitos que ninguém tinha percebido. Um desenvolvedor descobriu em um encontro casual que ele e um colega supunham placas diferentes para o mesmo chip. Nenhum dos dois sabia que precisava combinar algo [@herbsleb1999, p. 66]. Por isso a pergunta "com quem você precisa falar?" acha só uma parte das dependências. A outra parte é a que a pessoa não sabe que tem.

## Cinco minutos viram três semanas quando falta o caminho
O mesmo estudo traz um retrato do preço de uma fronteira sem conversa. A documentação de uma função pedia que a pessoa digitasse "blank" (em branco) para receber todos os parâmetros. Quem testava, em outra cidade, relatou que a função não devolvia tudo. Quem desenvolvia não conseguia repetir o erro. Trocaram mensagens por três semanas, até que o desenvolvedor viajou. Em cinco minutos ele viu a pessoa digitar as letras b, l, a, n, k [@herbsleb1999, p. 68].

Não havia ninguém incompetente nessa história, e a interface estava documentada. A previsão ruim é achar que documento substitui conversa quando a dependência ainda é nova. A equipe da época estimava que uma mudança pequena dentro de um local saía em uma hora, e a mesma mudança entre dois locais levava um dia [@herbsleb1999, p. 68]. É a estimativa de uma pessoa entrevistada, em um projeto. Serve para calibrar a ordem de grandeza, e não para planejar.

## Quatro previsões comuns e o que os estudos mostram
| Previsão | O que se observou |
|---|---|
| "Se há dependência sem conversa, vai quebrar" | Em um projeto da IBM, muitas integrações sem nenhuma das conversas esperadas deram certo [@kwan2011] |
| "Mais conversa é sempre melhor" | No mesmo projeto, em certos tipos de integração, mais congruência veio com menos sucesso [@kwan2011] |
| "Se a interface está definida, os times não precisam se falar" | Onze semanas de observação em uma empresa mostraram interfaces que mudavam, vinham incompletas e escondiam quem dependia delas [@desouza2004, p. 5-6] |
| "Projeto aberto prova a lei" | Depende do que se mede. Dois grupos de pesquisa usaram projetos abertos e concluíram coisas opostas, como você verá adiante |

O erro comum às quatro é tratar uma tendência como mecanismo. A lei dá uma lista de lugares para olhar primeiro. Ela não dá o resultado do jogo.

# rodar
## A previsão vira uma conta com duas listas
O passo a passo da primeira passada tem nome na literatura. Marcelo Cataldo e colegas o chamaram de **congruência sociotécnica**: a parte das combinações necessárias que de fato acontece [@cataldo2008, p. 4-5]. A ideia usa três quadros de zeros e uns.

O quadro $A$ diz quem trabalha em qual tarefa. O quadro $D$ diz quais tarefas dependem uma da outra. Multiplicá-los dá o quadro das coordenações necessárias:

$$ C = A \, D \, A^{T} $$

Leia da direita para a esquerda. $A^{T}$ parte de uma pessoa e chega às tarefas dela. $D$ vai dessas tarefas às que dependem delas. $A$ volta às pessoas que cuidam dessas outras tarefas. O resultado diz quem precisa falar com quem. Compare com um quarto quadro, o das conversas observadas, e a congruência é uma fração:

$$ \text{congruência} = \frac{\text{pares que precisam combinar e combinam}}{\text{pares que precisam combinar}} $$

No exemplo dos autores, se dez pares deveriam se coordenar e cinco o fazem, a congruência é 0,5 [@cataldo2008, p. 5].

```svg alt="Tabela de três times por três times. Ensino e Cozinha têm um xis dentro de um círculo verde. Ensino e Frota, e Cozinha e Frota, têm um xis vermelho sem círculo" legenda="Leia a metade de baixo da tabela. O xis mostra que os dois times dependem um do outro. O círculo mostra que conversam. A congruência é a parte dos xis que tem círculo: aqui, 1 de 3."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="200" y="24" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">precisa combinar × combina</text><text x="161.0" y="54" fill="#a9b7c6" font-size="15" text-anchor="middle">Ensino</text><text x="120" y="98.0" fill="#a9b7c6" font-size="15" text-anchor="end">Ensino</text><rect x="130" y="62" width="58" height="58" rx="6" fill="#2a3139" stroke="#3b4652"/><rect x="192" y="62" width="58" height="58" rx="6" fill="#2a3139" stroke="#3b4652"/><rect x="254" y="62" width="58" height="58" rx="6" fill="#2a3139" stroke="#3b4652"/><text x="223.0" y="54" fill="#a9b7c6" font-size="15" text-anchor="middle">Cozinha</text><text x="120" y="160.0" fill="#a9b7c6" font-size="15" text-anchor="end">Cozinha</text><rect x="130" y="124" width="58" height="58" rx="6" fill="#17202c" stroke="#3b4652"/><path d="M147.0 141.0l24 24M171.0 141.0l-24 24" stroke="#34d399" stroke-width="4" stroke-linecap="round"/><circle cx="159.0" cy="153.0" r="22" fill="none" stroke="#34d399" stroke-width="3"/><rect x="192" y="124" width="58" height="58" rx="6" fill="#2a3139" stroke="#3b4652"/><rect x="254" y="124" width="58" height="58" rx="6" fill="#2a3139" stroke="#3b4652"/><text x="285.0" y="54" fill="#a9b7c6" font-size="15" text-anchor="middle">Frota</text><text x="120" y="222.0" fill="#a9b7c6" font-size="15" text-anchor="end">Frota</text><rect x="130" y="186" width="58" height="58" rx="6" fill="#17202c" stroke="#3b4652"/><path d="M147.0 203.0l24 24M171.0 203.0l-24 24" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><rect x="192" y="186" width="58" height="58" rx="6" fill="#17202c" stroke="#3b4652"/><path d="M209.0 203.0l24 24M233.0 203.0l-24 24" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><rect x="254" y="186" width="58" height="58" rx="6" fill="#2a3139" stroke="#3b4652"/><circle cx="24" cy="272" r="10" fill="none" stroke="#34d399" stroke-width="3"/><text x="42" y="277" fill="#e6edf3" font-size="15" text-anchor="start">há conversa</text><path d="M218 264l14 14M232 264l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><text x="242" y="277" fill="#e6edf3" font-size="15" text-anchor="start">falta conversa</text></svg>
```

Refaça a Girassol no papel. Para cada situação, escreva os pares de times que têm alguma dependência entre si e marque os que conversam. O boletim não gera par, porque matrícula e boletim são do mesmo time.

| Situação | Pares que precisam combinar | Pares que combinam | Congruência |
|---|---|---|---|
| Hoje | Ensino e Cozinha, Ensino e Frota, Cozinha e Frota | 1 de 3 | 33% |
| Reunião entre Ensino e Frota | Os mesmos três | 2 de 3 | 67% |
| Transporte passa para a Cozinha | Só Ensino e Cozinha | 1 de 1 | 100% |
| Todos falam com todos | Os mesmos três | 3 de 3 | 100% |
| Um time só cuida de tudo | Nenhum | 0 de 0 | Não se define |

As três primeiras linhas contam a mesma história da primeira passada, agora por pares de times. As duas últimas são um aviso. Se todos falam com todos, a congruência é perfeita. Se existe um time só, não sobra par nenhum para cobrir, e a fração nem se define. Os dois arranjos "resolvem" a medida e podem arruinar o trabalho: o primeiro ocupa a agenda inteira, o segundo junta tudo em um grupo que não cabe em uma sala. Uma medida que se maximiza com uma solução ruim serve de **pergunta**, e não de meta.

## Quantos sistemas a Girassol consegue desenhar
Conway fala em alternativas que ficam fora do alcance. Dá para contá-las em um modelo pequeno. Suponha que uma ligação entre dois módulos só nasce bem quando os donos são o mesmo time ou conversam. Quatro módulos formam seis pares possíveis, e cada par pode ter ou não uma ligação. São $2^6 = 64$ sistemas imagináveis.

| Situação | Pares permitidos | Sistemas ao alcance |
|---|---|---|
| Hoje: só Ensino e Cozinha conversam | 3 de 6 | $2^3 = 8$ |
| Com reunião entre Ensino e Frota | 5 de 6 | $2^5 = 32$ |
| Com o transporte na Cozinha | 6 de 6 | $2^6 = 64$ |

A Girassol de hoje alcança 8 dos 64 desenhos. O sistema que ela tem usa quatro ligações, e duas delas estão fora dos 8. Foi por isso que as duas nasceram frágeis: alguém as escreveu sem que existisse o caminho para combiná-las.

O modelo é uma caricatura. Na vida real, a conversa que falta torna a ligação cara e arriscada, e não impossível. A tabela serve para ver uma coisa que a frase famosa esconde: uma única conversa nova multiplicou por quatro o espaço de desenhos. A organização age sobre o que se consegue **imaginar em conjunto**, muito antes de alguém escrever código.

## Parecido por acaso ou parecido de verdade
Dois quadros podem combinar por sorte, sobretudo quando são pequenos. Uma equipe que diz "nossa arquitetura espelha nossos times" deveria responder: comparada a quê?

::: experimento Todas as divisões possíveis
Oito módulos, quatro times com dois módulos cada, nove dependências. Dois pares de times conversam. Uma dependência conta como coberta quando fica dentro de um time ou entre times que conversam. Os módulos vão de A a H. As dependências são AB, CD, EF, GH, AC, BD, CE, EG e FH. Os times reais são AB, CD, EF e GH. O primeiro conversa com o segundo, e o terceiro com o quarto. Em vez de sortear, examinamos **todas** as maneiras de repartir os módulos e contamos quantas cobririam tantas dependências quanto a divisão real.
:::

Comece pela divisão real. AB, CD, EF e GH ficam dentro de um time. AC e BD ligam o primeiro time ao segundo, que conversam. EG e FH ligam o terceiro ao quarto, que também conversam. Sobra CE, entre o segundo e o terceiro, sem conversa. São 8 cobertas em 9.

Quantas divisões existem? Oito módulos em fila podem ser ordenados de $8! = 40{.}320$ maneiras. Trocar os dois módulos de um mesmo time não muda nada, e isso acontece em quatro times, então divida por $2^4 = 16$. São 2.520. A contagem completa foi feita para esta aula.

| Dependências cobertas | Divisões que chegam a esse número |
|---|---|
| 0 | 72 |
| 1 | 72 |
| 2 | 288 |
| 3 | 288 |
| 4 | 1.008 |
| 5 | 720 |
| 6 ou 7 | 0 |
| 8 | 72 |
| 9 | 0 |
| Total | 2.520 |

A média dá para conferir no papel. Fixe um módulo. O seu par na dependência pode cair em qualquer uma das 7 vagas restantes. Uma vaga é no mesmo time e duas são no time que conversa com ele: 3 chances em 7. Com nove dependências, a média é $9 \cdot 3/7 = 3{,}86$. A divisão real cobre 8, e só 72 das 2.520 chegam a tanto, menos de 3%. Para sentir o efeito, troque os módulos D e E de time e reconte: a cobertura cai de 8 para 5. Aqui o espelho é difícil de atribuir à sorte. Note o que a conta **não** diz: ela não sabe se os times foram montados em volta do sistema ou se o sistema cresceu em volta dos times. Os números são inventados para a aula, e o método se aplica aos seus.

Mauerer e colegas fizeram uma versão grande desse cuidado antes de medir qualidade. Em 25 projetos abertos, mostraram primeiro que os padrões de quem mexe em arquivos dependentes e conversa são muito improváveis em redes sorteadas. Só depois perguntaram se esses padrões ajudam o software [@mauerer2021, p. 8]. São duas perguntas, e a segunda teve outra resposta.

## Quando vale mudar o dono, e quando vale conversar
A decisão da Girassol comparou três caminhos sem pôr números. Suponha horas inventadas: cada mudança que atravessa a fronteira custa 8 horas quando ninguém combina, 3 quando há conversa e 1 quando tudo está no mesmo time. A reunião semanal custa 52 horas por mês, somadas as agendas. Passar o módulo a outro time custa 240 horas, uma vez.

| Mudanças por mês | Aceitar os erros | Conversar | Mudar o dono | A troca se paga contra aceitar em | A troca se paga contra conversar em |
|---|---|---|---|---|---|
| 2 | 16 h | 58 h | 2 h | 17,1 meses | 4,3 meses |
| 6 | 48 h | 70 h | 6 h | 5,7 meses | 3,8 meses |
| 12 | 96 h | 88 h | 12 h | 2,9 meses | 3,2 meses |
| 24 | 192 h | 124 h | 24 h | 1,4 mês | 2,4 meses |

As colunas do meio são horas por mês. Para doze mudanças, aceitar custa $12 \cdot 8 = 96$, conversar custa $12 \cdot 3 + 52 = 88$ e mudar o dono custa $12 \cdot 1 = 12$. A troca economiza $96 - 12 = 84$ horas por mês contra aceitar, e $240 / 84 = 2{,}9$ meses.

Leia por linha. Com duas mudanças por mês, trocar o dono leva mais de 17 meses para se pagar contra aceitar os erros, e a reunião custa mais do que evita. Com 24, a troca se paga em um mês e meio. A frequência com que a fronteira muda decide mais do que a opinião sobre a estrutura ideal.

A conta também acha o ponto em que a reunião começa a valer. Ela custa $3m + 52$ horas, e aceitar custa $8m$. A reunião vence quando $8m > 3m + 52$, ou seja, a partir de onze mudanças por mês. Uma fronteira que muda duas vezes por mês e tem reunião semanal gasta mais tempo combinando do que consertando.

::: limite O que ficou fora da conta
As 240 horas não incluem a pessoa que perde o trabalho de que gostava, nem a sobrecarga de quem recebe o módulo, nem o erro grave que aparece no primeiro dia de aula. Se um único erro pode deixar crianças sem transporte, a comparação de horas médias deixa de servir, e a decisão passa a ser sobre risco.
:::

# linhas
## A "prova" de Conway, linha por linha
O artigo traz um argumento que o próprio autor chama de prova, entre aspas. Vale lê-lo devagar, porque ele diz menos e mais do que se costuma repetir [@conway1968].

1. Tome um sistema e a organização que o desenhou. Represente os dois como pontos ligados por linhas.
2. Para cada parte $x$ do sistema existe um grupo $X$ que a desenhou. Duas partes podem ter o mesmo grupo.
3. Se há uma linha entre $x$ e $y$, os grupos $X$ e $Y$ precisaram negociar uma interface. Logo há uma linha entre $X$ e $Y$.
4. Se não há linha entre $x$ e $y$, não havia o que negociar, e portanto não há linha entre $X$ e $Y$.
5. Conclusão: existe uma correspondência que preserva a estrutura, um **homomorfismo**, do sistema para a organização.

O passo 3 é o coração. O passo 4 está errado como lógica, se for lido ao pé da letra: dois grupos podem conversar por mil motivos sem que as suas partes se liguem. O erro não derruba a conclusão, porque um homomorfismo só precisa do passo 3. Ele importa por outro motivo. É do passo 4 que nasce a leitura da **cópia** exata, com a mesma quantidade de linhas dos dois lados.

A nota de rodapé do artigo é ainda mais honesta. Ali se admite que a afirmação pode ser trivial, dependendo de como se define uma negociação "com significado" [@conway1968, nota 3]. Se toda interface que existe conta como prova de que houve conversa, a lei não pode falhar, e uma afirmação que não pode falhar não informa nada. Para virar ciência, conversa e dependência precisam ser medidas **em separado**. Vários problemas que você verá adiante vêm de estudos em que elas não foram.

## O que se consegue demonstrar de fato
O artigo usou a palavra homomorfismo, e dá para levá-la a sério. Matsutani e colegas fizeram isso em 2023 e notaram um tropeço: no sentido estrito, um homomorfismo de grafos proíbe que duas partes ligadas tenham o mesmo grupo, e uma pessoa sozinha que escreve um programa complicado já contrariaria a lei. Eles propõem uma versão mais fraca, em que a ligação interna pode se dobrar sobre um ponto [@matsutani2023, p. 2-3]. Uso essa versão. As demonstrações são desta aula.

::: definicao Desenho compatível
Sejam $M$ os módulos, $L$ o conjunto de pares ligados, $f$ a função que dá o time de cada módulo e $K$ o conjunto de pares de times que conversam. O desenho é **compatível** com a organização quando, para todo par $\{x, y\}$ em $L$, vale $f(x) = f(y)$ ou $\{f(x), f(y)\} \in K$.
:::

::: teorema A organização só vê a sombra do sistema
Chame de sombra o conjunto $S$ dos pares de times diferentes que têm ao menos uma ligação entre os seus módulos. O desenho é compatível se, e somente se, $S \subseteq K$.
:::

::: demonstracao Nos dois sentidos
Suponha o desenho compatível e tome um par $\{P, Q\}$ em $S$. Por definição de $S$, os times são diferentes e há $\{x, y\}$ em $L$ com $f(x) = P$ e $f(y) = Q$. Como $f(x) \ne f(y)$, a compatibilidade obriga $\{P, Q\} \in K$. Logo $S \subseteq K$.

Suponha agora $S \subseteq K$ e tome $\{x, y\}$ em $L$. Se $f(x) = f(y)$, a condição vale. Se não, $\{f(x), f(y)\}$ está em $S$ pela definição, e portanto em $K$. O desenho é compatível.
:::

O resultado é modesto e útil. Vários sistemas diferentes têm a **mesma** sombra. Um emaranhado de duzentas ligações entre dois times e uma única interface limpa entre eles projetam o mesmo traço. A organização pode combinar com os dois. Portanto, times alinhados não garantem um bom desenho: garantem que as conversas necessárias têm onde acontecer.

::: teorema Quantos desenhos cabem
Se $p$ é o número de pares de módulos cujos donos são iguais ou conversam, existem exatamente $2^{p}$ desenhos compatíveis com a organização.
:::

::: demonstracao Contagem
Um desenho é a escolha, para cada par de módulos, de ligar ou não. Um par cujos donos são iguais ou conversam pode ser ligado ou não: duas escolhas. Um par cujos donos são diferentes e não conversam só pode ficar desligado: uma escolha. As escolhas são independentes. O total é $2^{p} \cdot 1 = 2^{p}$.
:::

São os 8, 32 e 64 da Girassol. Cada par bloqueado corta o espaço pela metade, e com muitos módulos o corte é brutal: dez pares bloqueados deixam menos de um milésimo dos desenhos. Aí está a parte boa da frase de Conway, a de que a organização decide antes que alguém perceba.

::: teorema Duas maneiras de tirar nota máxima sem melhorar nada
Para qualquer sistema com ao menos uma ligação entre times, a congruência chega a 1 fazendo todos os times conversarem com todos. E, juntando todos os módulos em um time, não resta nenhum par descoberto.
:::

::: demonstracao Direta
Se $K$ contém todos os pares de times, então $S \subseteq K$ e toda combinação necessária está coberta. Se $f$ é constante, não existem módulos com times diferentes, $S$ é vazio, e a condição $S \subseteq K$ vale sem que ninguém converse.
:::

A consequência prática é direta. Quem recebe a ordem de "aumentar a congruência" tem dois atalhos, e os dois custam caro: encher as agendas ou criar um time enorme. Toda proposta de alinhamento precisa trazer ao lado a conta das conversas e o tamanho dos grupos.

## A tabela que todos leem é um módulo sem dono
O modelo ajuda a ver uma ligação que quase nenhum diagrama mostra. Suponha que $n$ módulos de $n$ times diferentes leem e gravam a mesma tabela. O diagrama de serviços não desenha seta entre eles, porque nenhum chama o outro.

::: teorema O preço de não nomear a tabela
Se a tabela tem um time dono e os demais a usam por meio dele, a sombra do sistema tem $n - 1$ pares quando o dono é um dos $n$ times. Se ninguém é dono e qualquer time pode mudar o significado de uma coluna, a sombra tem $n(n-1)/2$ pares.
:::

::: demonstracao Contando pares
Com dono, cada um dos outros $n - 1$ times depende do dono, e nenhum depende de outro, porque só o dono altera a tabela. São $n - 1$ pares. Sem dono, a alteração feita por qualquer time pode atingir qualquer outro. Todo par de times está ligado, e os pares são $n(n-1)/2$.
:::

Com quatro times, são 3 combinações contra 6. Com dez, são 9 contra 45. Dar um dono à tabela não elimina a dependência. Ela passa a ter um endereço. O outro lado da moeda é o que a Girassol viveu com o time de Dados: se o dono é um time à parte, todas as mudanças passam por uma só fila. Por isso a pergunta certa sobre um banco compartilhado vem em duas partes: quem decide o significado de cada coluna, e quem espera por essa decisão. A versão dessa pergunta para dados analíticos está em [aula:mesh2].

## Como medir os dois lados em uma empresa de verdade
O modelo supõe que as duas listas existem. Consegui-las é a maior parte do trabalho, e a engenharia de produtos físicos tem um método em três passos, descrito na tese de doutorado de Manuel Sosa sobre um grande motor de avião [@sosa2000, p. 3 e 23-35].

1. **Documentar o produto.** Quem projeta as peças lista as interfaces entre elas, com tipo e importância. O motor tinha 54 componentes em oito sistemas.
2. **Documentar a organização.** Os 54 times de projeto, um por componente, dizem com quem interagiram para resolver o trabalho.
3. **Cruzar as duas.** O interesse está nos descasamentos, e eles vêm em dois tipos: interface conhecida sem interação, e interação que nenhuma interface previa.

Os números contam uma história mais fina do que "o espelho existe". Das 569 interfaces, 61% tinham uma interação entre os times correspondentes. Onde não havia interface, em 97% dos casos também não havia interação [@sosa2000, p. 52]. O acaso daria algo muito menor. Até aqui, Conway e Thompson sorriem.

```svg alt="Duas barras. Entre times do mesmo grupo, 81 por cento das interfaces tiveram conversa, 187 de 231. Entre grupos diferentes, 48 por cento, 162 de 338" legenda="As duas barras medem a mesma coisa: ligações técnicas conhecidas em que os times responsáveis interagiram. Compare a parte cheia. Cruzar a fronteira de um grupo derruba a conversa de 81% para 48%. Dados da tese de Sosa."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="14" y="26" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Interfaces em que os times conversaram</text><text x="14" y="60" fill="#e6edf3" font-size="15" text-anchor="start">mesmo grupo</text><rect x="14" y="70" width="372" height="34" rx="6" fill="#2a3139"/><rect x="14" y="70" width="301.3" height="34" rx="6" fill="#34d399"/><text x="26" y="93" fill="#0f1419" font-size="17" text-anchor="start" font-weight="700">81%</text><text x="378" y="93" fill="#e6edf3" font-size="15" text-anchor="end">187/231</text><text x="14" y="144" fill="#e6edf3" font-size="15" text-anchor="start">grupos diferentes</text><rect x="14" y="154" width="372" height="34" rx="6" fill="#2a3139"/><rect x="14" y="154" width="178.6" height="34" rx="6" fill="#fb8b8b"/><text x="26" y="177" fill="#0f1419" font-size="17" text-anchor="start" font-weight="700">48%</text><text x="378" y="177" fill="#e6edf3" font-size="15" text-anchor="end">162/338</text><path d="M14 214H386" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="7 5"/><text x="200" y="236" fill="#a9b7c6" font-size="15" text-anchor="middle">a diferença é uma linha no organograma</text></svg>
```

A diferença aparece na fronteira. Entre times do **mesmo grupo**, 81% das interfaces tinham conversa. Entre times de **grupos diferentes**, 48% [@sosa2000, p. 54]. A ligação técnica era do mesmo tipo de coisa nos dois casos, e uma linha no organograma cortou a chance de conversa quase pela metade. É a medida mais direta que encontramos do efeito que o muro da primeira passada ilustra.

A tese distingue ainda sistemas **modulares**, com poucas interfaces para fora, de sistemas **integradores**, que tocam quase tudo. Os times dos integradores atendiam 54% das interfaces que cruzavam grupos, contra 36% dos times modulares [@sosa2000, p. 55-56]. Quem precisa atravessar fronteiras todo dia aprende a atravessá-las. No software, autenticação, registro de eventos e cadastro de pessoas costumam ser integradores. Nenhuma divisão de times os isola, e faz sentido dar a eles gente que goste de circular.

Restam 74 interações que nenhuma interface explicava, 2% dos pares possíveis [@sosa2000, p. 52 e 72]. Sosa as lê como interfaces que os especialistas não sabiam que existiam, e elas se concentravam entre sistemas diferentes. A conversa sabia mais do que o desenho.

::: limite O que um motor não diz sobre um programa
É um projeto, em uma empresa, com dados pedidos às pessoas depois do trabalho feito. O autor reconhece que algumas interfaces e conversas podem ter ficado de fora [@sosa2000, p. 70]. E o motor era a terceira geração de uma família, com cerca de 80% da organização vinda da geração anterior [@sosa2000, p. 24]. Um sistema novo, feito por gente nova, tende a ter um desenho mais incerto.
:::

## A conversa do mês passado prevê melhor do que a arquitetura
Vinte anos depois, uma dissertação de mestrado, também do MIT, levou o mesmo quadro para um programa ágil de grande porte em uma empresa de telecomunicações. Siddharth Bajpai acompanhou o planejamento de cinco iterações, com 19 grupos entre times de engenharia, arquitetura e áreas vizinhas [@bajpai2020, p. 23]. E fez uma pergunta incômoda: dá para prever quem vai precisar de quem olhando a arquitetura?

| Previsão feita a partir de | Das interações reais, quantas previu | Das previstas, quantas ocorreram |
|---|---|---|
| Arquitetura e divisão dos times | 41,9% | 16,5% |
| Interações da iteração anterior | 53,7% | 51,3% |

Os valores são médias das iterações [@bajpai2020, p. 29]. A arquitetura acertou menos da metade das conversas e, pior, anunciou cerca de seis para cada uma que aconteceu. Olhar a iteração anterior funcionou melhor. O autor confirma a diferença com um teste estatístico e avisa que é um único programa, em um único ciclo de planejamento [@bajpai2020, p. 29-30 e 37].

Para a Girassol, isso inverte a ordem do trabalho. A lista de dependências diz onde uma conversa **pode** ser necessária. O registro de quem procurou quem no último mês diz onde ela **é** necessária agora. Comece pelo segundo e use a primeira para achar o que está calado.

## Como 142 estudos viraram uma resposta
A revisão de Lyra Colfer e Carliss Baldwin é a fonte que mais pesa aqui, e o modo como ela contou muda o que se pode concluir. Elas reuniram 142 estudos, dos quais 68 perguntavam se o espelho aparece e 74 perguntavam se ele compensa. Classificaram cada um à mão, como espelhado, parcialmente espelhado ou não espelhado [@colfer2016, p. 2-3 e 17-19].

```svg alt="Duas barras. Empresas e setores, 50 estudos: 70 por cento sim, 22 em parte, 8 não. Projetos abertos, 18 estudos: 28 por cento sim, 17 em parte, 56 não" legenda="Cada barra soma os estudos descritivos de um grupo. Compare o pedaço verde das duas. A tendência que domina nas empresas é minoria nos projetos abertos. Os números vêm da revisão de Colfer e Baldwin; as porcentagens da segunda barra somam 101 pelo arredondamento."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="14" y="26" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">O espelho apareceu?</text><text x="14" y="58" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Empresas e setores (50)</text><rect x="14.0" y="70" width="257.4" height="38" rx="5" fill="#34d399"/><text x="143.2" y="95" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">70%</text><rect x="274.4" y="70" width="78.8" height="38" rx="5" fill="#facc15"/><text x="314.3" y="95" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">22%</text><rect x="356.2" y="70" width="26.8" height="38" rx="5" fill="#fb8b8b"/><text x="370.1" y="95" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">8</text><text x="14" y="150" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Projetos abertos (18)</text><rect x="14.0" y="162" width="100.3" height="38" rx="5" fill="#34d399"/><text x="64.7" y="187" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">28%</text><rect x="117.3" y="162" width="59.0" height="38" rx="5" fill="#facc15"/><text x="147.3" y="187" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">17%</text><rect x="179.3" y="162" width="203.7" height="38" rx="5" fill="#fb8b8b"/><text x="281.7" y="187" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">56%</text><rect x="14" y="230" width="16" height="16" rx="3" fill="#34d399"/><text x="36" y="243" fill="#a9b7c6" font-size="15" text-anchor="start">sim</text><rect x="140" y="230" width="16" height="16" rx="3" fill="#facc15"/><text x="162" y="243" fill="#a9b7c6" font-size="15" text-anchor="start">em parte</text><rect x="266" y="230" width="16" height="16" rx="3" fill="#fb8b8b"/><text x="288" y="243" fill="#a9b7c6" font-size="15" text-anchor="start">não</text></svg>
```

Nos estudos descritivos de empresas e setores, 35 de 50 apoiam a hipótese, 11 em parte e 4 não. Nos projetos abertos, 5 de 18 apoiam, 3 em parte e 10 não [@colfer2016, p. 23 e 25]. Software aparece muito na amostra, com 39 estudos, e as próprias autoras dizem que ela está longe de ser aleatória [@colfer2016, p. 19].

Os 64 estudos normativos de empresas contam a parte que as apresentações costumam omitir.

| Resultado | Estudos | Parte |
|---|---|---|
| Espelhado e foi bem | 21 | 33% |
| Parcialmente espelhado e foi bem | 20 | 31% |
| Não espelhado e foi bem | 13 | 20% |
| Não espelhado e foi mal | 10 | 16% |
| Espelhado e foi mal | 6 | 9% |

Os números são da tabela 5 da revisão, que dá o total de 64 [@colfer2016, p. 24]. As cinco linhas somam 70. O texto que lemos não explica a diferença; uma possibilidade é que alguns estudos tragam mais de um resultado. Conte de outro jeito: dos casos que foram bem, 33 não eram plenamente espelhados, contra 21 que eram. O espelhamento parcial nunca aparece indo mal, e as autoras avisam por quê. Quem pesquisa administração escolhe empresas de sucesso para estudar, então a amostra mostra que muitas empresas bem-sucedidas agem assim, sem dizer quantas tentaram e fracassaram [@colfer2016, p. 26-27].

O que é "espelhamento parcial"? É manter a divisão de tarefas alinhada ao desenho e, ao mesmo tempo, saber mais do que se faz. O time cuida de uma parte e conhece um pouco das vizinhas. Custa mais, e protege contra a dependência que ninguém tinha visto [@colfer2016, p. 29-30 e 41].

## O estudo do Windows Vista, com a lupa na medida
O estudo citado na primeira passada merece uma leitura de perto. Nagappan, Murphy e Basili tomaram 3.404 programas executáveis do Windows Vista, com mais de 50 milhões de linhas, e tentaram prever quais falhariam nos seis meses após o lançamento. Compararam seis famílias de medidas [@nagappan2008, p. 5-9].

| Medidas usadas para prever | Precisão | Alcance |
|---|---|---|
| Estrutura da organização | 86,2% | 84,0% |
| Volume de mudanças no código | 78,6% | 79,9% |
| Complexidade do código | 79,3% | 66,0% |
| Dependências | 74,4% | 69,9% |
| Cobertura de testes | 83,8% | 54,4% |
| Defeitos antes do lançamento | 73,8% | 62,9% |

**Precisão** é a parte dos programas apontados como frágeis que eram mesmo frágeis. **Alcance** (*recall*) é a parte dos frágeis que o modelo apontou. A organização ganhou nas duas colunas.

Agora a lupa. As oito medidas "da organização" incluem quantas pessoas mexeram no programa, quantas delas saíram da empresa, quantas **edições** ele recebeu e em que altura da hierarquia as edições se concentram. O número de edições também aparece, com outro nome, na família do volume de mudanças. E ele anda quase junto com o número de pessoas: a correlação entre os dois é 0,86 [@nagappan2008, p. 4, 6 e 8]. Uma parte da vantagem pode vir de medir atividade, e não estrutura. Esta ressalva é da aula.

O estudo prevê e não explica. Ele não mostra que reorganizar o Windows teria reduzido falhas. Os autores tratam o resultado como um caso, em um sistema, e estimam que a abordagem pede pelo menos trinta pessoas e três níveis de hierarquia [@nagappan2008, p. 9]. Um time de oito pessoas não pode usar essa tabela.

## Cinco pares de programas e o que eles comparam
MacCormack, Baldwin e Rusnak testaram a lei de outro modo. Compararam programas com a mesma função, feitos por organizações opostas: uma empresa, com pessoas no mesmo lugar, e uma comunidade aberta, espalhada. Mediram quanto uma mudança em um arquivo pode alcançar os outros, direta ou indiretamente, uma medida explicada em [aula:coesao] [@maccormack2012, p. 11-20].

| Par | Comunidade aberta | Empresa |
|---|---|---|
| Finanças pessoais | 7,74% | 47,14% |
| Editor de texto | 8,25% | 41,77% |
| Planilha | 23,62% | 54,31% |
| Sistema operacional (Linux e Solaris) | 7,18% | 22,59% |
| Sistema operacional (Linux e XNU) | 7,21% | 24,83% |
| Banco de dados | 11,30% | 43,23% |

Em todos os pares, o programa da comunidade espalha menos. Se fosse sorte, a chance de isso acontecer nos cinco tipos de produto seria $0{,}5^5$, perto de 3% [@maccormack2012, p. 17]. A exceção reforça a tese: a planilha aberta, a pior do seu lado, era feita quase toda por poucas pessoas, e uma delas respondia por perto de 40% das mudanças [@maccormack2012, p. 21-23].

Três cuidados ao citar. A versão que lemos fala em diferença de até oito vezes, e a maior razão da tabela é $47{,}14 / 7{,}74 \approx 6{,}1$. As organizações foram **classificadas** como soltas ou coesas, e não medidas por suas conversas. E os autores reconhecem um mecanismo rival: comunidades abertas talvez só cresçam em volta de programas que já nasceram modulares, porque nos outros ninguém consegue contribuir [@maccormack2012, p. 25-26]. Nesse caso a técnica teria escolhido a organização, e a seta seria a de Thompson.

# quebre
## Dois estudos grandes, duas respostas sobre a mesma medida
A congruência nasceu com um resultado animador. Cataldo, Herbsleb e Carley acompanharam 114 pessoas, em oito times e três cidades, por 39 meses. Analisaram 2.375 pedidos de mudança que envolviam mais de um time. Onde as conversas batiam com as dependências, o pedido ficava pronto mais cedo: em média 32% menos tempo, somando os quatro tipos de congruência que mediram [@cataldo2008, p. 5 e 9].

Treze anos depois, Mauerer e colegas procuraram o efeito em 25 projetos abertos grandes. Não acharam relação estatística entre congruência e defeitos, nem entre congruência e volume de mudanças, em nenhum período. Pior: o sentido da pequena relação que aparecia mudava com o tempo, de modo que o mesmo arranjo coincidia com bons resultados em um ano e com maus no seguinte [@mauerer2021, p. 1 e 20].

::: debate A congruência ajuda ou não?
Os dois lados mediram coisas diferentes. Cataldo mediu **tempo** para fechar um pedido, dentro de **uma** empresa. Mauerer mediu **defeitos e retrabalho** em **projetos abertos**. Mauerer e colegas também releem os números do outro grupo: os coeficientes da congruência são pequenos perto dos de fatores como a prioridade do pedido, e mudar uma prioridade custa um clique, enquanto mudar times custa meses [@mauerer2021, p. 20-21].

Cada lado tem razão em sua condição. Se a pergunta é quanto tempo um pedido espera quando atravessa times de uma empresa, a evidência de Cataldo é a mais próxima. Se a pergunta é se alinhar times reduz defeitos, a maior amostra disponível diz que não se vê efeito. Os próprios autores do estudo negativo deixam uma porta aberta: seus projetos tinham acoplamento mediano, e o efeito pode aparecer em sistemas muito emaranhados [@mauerer2021, p. 21].
:::

Um detalhe do primeiro estudo muda a prática. O efeito apareceu quando a dependência foi medida por **arquivos que mudam juntos**. Quando foi medida por chamadas de função, quase tudo sumiu [@cataldo2008, p. 7-9]. As dependências que pedem conversa são, em boa parte, as que ninguém escreveu em lugar nenhum. Quem monta a lista de ligações lendo só o diagrama ou as importações monta a lista errada.

Kwan, Schröter e Damian acrescentam um desconforto. Em um projeto da IBM, a relação entre congruência e sucesso na montagem do sistema existia só para alguns tipos de montagem, e em certas situações era invertida. Muitas montagens com congruência zero deram certo [@kwan2011]. Do artigo, lemos só o resumo. Uma leitura possível, que é da aula: quem conversa muito pode estar conversando **porque** a mudança é difícil. A conversa seria o termômetro da febre.

Fora do software, há um sinal parecido com o de Cataldo. Em uma montadora de automóveis, o descompasso entre a rede de peças e a rede de comunicação esteve associado a mais consertos em garantia [@gokpinar2010].

## Um andar de distância, em uma empresa de vinte programadores
Muita gente supõe que a lei só importa em empresas enormes. Amrit e colegas acompanharam por seis meses uma empresa holandesa de software para prefeituras, com cerca de cinquenta pessoas, vinte delas desenvolvedoras, em três times [@amrit2012, p. 9]. Cruzaram repositórios, registros de defeitos e entrevistas.

No nível dos arquivos, não havia buraco: quem mexia no mesmo módulo sentava na mesma sala ou se escrevia. O buraco apareceu um nível acima, entre as três partes grandes da arquitetura [@amrit2012, p. 12]. O time que cuidava das regras de negócio trabalhava em outro andar, e os autores apontam o isolamento físico como causa provável [@amrit2012, p. 19]. As chefias já sabiam que a conversa entre os times era ruim. O **tamanho** do problema, quando desenhado, surpreendeu a todas [@amrit2012, p. 22].

A lição para a sua lista de ligações é de escala. Faça a conta em dois níveis: arquivos e grandes partes. Um time pode parecer perfeito no primeiro e estar cego no segundo. É um estudo de caso, em que a falta de conversa foi identificada à mão.

::: debate Conversa inesperada é defeito ou descoberta?
**Para o livro *Team Topologies*, é um sinal a investigar.** Se dois times não deveriam precisar um do outro e vivem conversando, algo falhou: uma interface ruim, uma peça que falta. Ele recomenda reduzir a conversa entre times ao mínimo que permita entregar com segurança, e admite pôr dois times em andares ou prédios diferentes para firmar uma fronteira [@skelton2019, cap. 2].

**Para a pesquisa citada aqui, o andar de distância foi o provável problema** [@amrit2012, p. 19]. E o espelhamento parcial, em que cada time sabe um pouco mais do que a sua parte exige, não aparece indo mal entre os casos que a revisão reuniu, com o viés de seleção já comentado [@colfer2016, p. 24, 26-27].

**Onde cada lado tem razão.** O próprio livro separa descobrir de executar, e pede conversa na descoberta [@skelton2019, cap. 2]. A distância serve quando a ligação já é conhecida. Antes disso, ela esconde o que ninguém sabia que precisava perguntar. O conselho do livro vem da prática, sem medida. A síntese é da aula.

O livro acrescenta uma pista barata: a **ferramenta** também desenha a conversa. Dois times que precisam colaborar e registram incidentes em sistemas separados vão conversar menos [@skelton2019, cap. 2]. Ao listar quem fala com quem, liste também quem enxerga a tela de quem.
:::

## Quem mexe de passagem traz mais falha, e tem um bom motivo
Bird e colegas olharam o Windows Vista e o Windows 7 por outro ângulo: a posse. Chamaram de contribuidor menor quem fez uma parte pequena das mudanças de um programa. Quanto mais contribuidores menores, mais falhas, mesmo descontando tamanho, volume de mudanças e complexidade [@bird2011, p. 7].

O achado mais útil vem depois. Quase todas as pessoas eram donas de um programa e visitantes em outros. E a visita tinha uma lógica: quem cuida do programa A costuma mexer no programa B **porque A depende de B** [@bird2011, p. 7]. A pessoa atravessa a fronteira para resolver o próprio problema e corrige o vizinho sem conhecê-lo bem.

Isso transforma cada visita em sinal. Uma fronteira que recebe muitos visitantes é uma fronteira que não serve a quem depende dela. As recomendações dos autores cabem em um time de qualquer tamanho: revisar com mais cuidado o que vem de fora, conversar com quem conhece antes de mudar e testar primeiro as partes sem dono claro [@bird2011, p. 10]. Eles avisam que o resultado vem de uma casa com posse forte, e que projetos abertos podem se comportar de outro modo.

## Projetos abertos servem de prova para os dois lados
MacCormack usa projetos abertos como evidência **a favor** da lei. Colfer e Baldwin usam projetos abertos como evidência **contra**. Carliss Baldwin assina os dois trabalhos, e não há incoerência: a medida mudou.

No primeiro, a organização é um rótulo (solta ou coesa) e o sistema é medido por inteiro. Uma organização solta fez um sistema solto. Espelho. No segundo, a pergunta é fina: as pessoas que mexem em partes dependentes conversam entre si? Em muitos projetos abertos, não conversam, ou os grupos se formam e se desfazem em poucos dias [@colfer2016, p. 25 e 37-38].

Como trabalham sem conversar? Pelo próprio sistema. Cada pessoa olha o estado do sistema, muda uma parte, publica e vê o que acontece. A biologia chama de **estigmergia** esse jeito de coordenar por marcas deixadas no ambiente, como fazem as formigas. As autoras observam que ele funciona quando a tarefa pode ser feita sem prever o que o outro fará, e quando o objeto é transparente e fácil de desfazer [@colfer2016, p. 37-39].

Isso tem um uso imediato. Um repositório que todos podem ler, testes que acusam o erro em minutos e um histórico que permite voltar atrás **substituem** parte das conversas.

## Quando a medida prova a si mesma
Um estudo de 2025 relacionou a modularidade de sistemas com a rede de colaboração de quem os fez, achou uma ligação forte e concluiu a favor de Conway. A rede, porém, foi construída assim: duas pessoas estão ligadas quando mexeram recentemente no **mesmo código** [@grewe2025]. Lemos só o resumo, e a dúvida que ele deixa é séria. Se o sistema é dividido em partes pequenas, menos gente mexe na mesma parte, e a rede fica mais solta por construção. O espelho aparece porque os dois lados saíram do mesmo dado.

O cuidado vale para o seu trabalho. "Os times que mais editam o mesmo repositório são os mais ligados" não testa nada. Para testar, a conversa precisa vir de outra fonte: agenda, comentários, uma pergunta direta às pessoas.

Um resultado de 2026 aponta na mesma direção. Li e Janes mediram, em sistemas abertos de microsserviços, o foco de quem contribui para cada serviço e o quanto as pessoas circulam entre serviços. As duas medidas quase não andam juntas [@li2026, p. 1-3]. Um time concentrado pode, ainda assim, ser atravessado por muita gente de fora.

## A interface esconde o detalhe e também a pessoa
A receita clássica para depender menos de conversa é esconder decisões atrás de uma interface estável, ideia tratada em [aula:ocultar]. Cleidson de Souza, da Universidade Federal do Pará, passou onze semanas dentro de uma empresa de software com esse método em pleno uso. Ele e os coautores viram a interface fazer três papéis: contrato entre times, fronteira entre times e assunto de conversa [@desouza2004, p. 3-5].

Viram também três falhas.

- **Instabilidade.** As interfaces mudavam, e os consumidores perguntavam em reunião se tal interface ia mudar de novo.
- **Incompletude.** Elas descreviam nomes e tipos, e deixavam de fora detalhes de que o outro lado precisava. Os problemas apareciam na integração.
- **Falta de percepção.** Times que dependiam da mesma peça não sabiam uns dos outros e faziam trabalho repetido. Algumas pessoas evitavam procurar o colega do outro lado para não parecer que estavam cobrando [@desouza2004, p. 5-6].

A terceira falha é a que Conway não previu. O contrato que dispensou a conversa apagou também o conhecimento de **com quem** falar quando ela voltasse a ser necessária. A correção é barata: toda interface traz o nome de um time e a lista de quem a usa.

## A nave que se perdeu em uma interface bem especificada
Em 23 de setembro de 1999, a sonda Mars Climate Orbiter ligou o motor para entrar na órbita de Marte e nunca mais respondeu. A comissão da NASA que investigou a perda achou uma causa raiz de uma linha: um arquivo gerado em terra trazia o impulso dos propulsores em libras-força segundo, e a navegação o lia em newtons segundo. O efeito foi subestimado por um fator de 4,45 [@nasa1999, p. 16].

A história costuma ser contada como distração de quem programou. Leia o relatório com esta aula na mão, e aparecem outras quatro coisas.

- **A interface estava escrita.** O documento de especificação dizia as unidades. Não foi seguido, e ninguém do outro lado conferiu [@nasa1999, p. 16-17].
- **O time de navegação chegou tarde.** Outro grupo tinha feito a navegação durante o desenvolvimento. O que operaria a nave entrou pouco antes do lançamento, não participou dos testes do programa nem das revisões do projeto [@nasa1999, p. 19].
- **Um lado viu o sinal e não foi ouvido.** Desde abril, os dados não fechavam. A navegação levou a preocupação por correio eletrônico, fora do procedimento formal de anomalias, e quem operava a nave não entendeu o tamanho dela [@nasa1999, p. 18 e 22].
- **Uma decisão não foi contada.** A engenharia tinha abandonado uma manobra diária que compensaria a pressão da luz do sol. Isso aumentou os disparos dos propulsores, e a navegação não soube [@nasa1999, p. 21].

A comissão listou a comunicação entre as partes do projeto como causa contribuinte, e descreveu o time de navegação como relativamente isolado, tanto do desenvolvimento quanto da própria linha de chefia [@nasa1999, p. 22]. A dependência técnica entre os dois grupos era total: um calculava a rota com o número do outro. A conversa era um arquivo.

Repare no que teria evitado a perda. Um teste automático de unidades teria bastado para **este** erro. Uma pessoa da navegação presente nas revisões poderia ter apanhado este e os outros. O relatório recomenda as duas coisas à missão seguinte: auditar os arquivos trocados entre os times e fazer encontros presenciais entre navegação, desenvolvimento e operação [@nasa1999, p. 16 e 19]. Contrato e conversa cobrem riscos diferentes. O contrato pega o que alguém já imaginou.

::: limite Uma tragédia bem documentada continua sendo um caso
Relatórios de acidente começam pelo fim conhecido, e quase toda organização tem falhas de comunicação que nunca derrubaram nada. O caso mostra **como** uma fronteira sem conversa produz uma perda. Ele não diz com que frequência isso acontece.
:::

## A armadilha do espelho perfeito
Uma organização muito bem alinhada ao sistema de hoje enxerga mal o sistema de amanhã. Henderson e Clark mostraram isso na indústria de equipamentos que imprimem circuitos: a cada geração em que as peças continuavam as mesmas e o encaixe entre elas mudava, as líderes tropeçavam. O conhecimento sobre o encaixe antigo estava embutido em quem falava com quem [@colfer2016, p. 9 e 29; @maccormack2012, p. 5-6].

A revisão chama isso de armadilha do espelhamento e reúne outros casos, com consequências que vão até a retirada de duas frotas de aviões de voo [@colfer2016, p. 29]. Uma dissertação do MIT acompanha a outra ponta do problema em um fabricante de motores: quando a arquitetura do motor muda, com uma engrenagem nova entre duas partes, surgem interações entre grupos que a organização anterior nunca tinha precisado ter [@james2011].

Existe também a armadilha oposta, a **modularização prematura**. Dez casos da revisão dividiram o trabalho confiando em uma arquitetura modular que ainda escondia dependências. As dependências apareceram depois, foram tratadas no improviso, e o desempenho caiu [@colfer2016, p. 26]. É o destino provável dos quatro serviços da Girassol.

## Dividir um time não conserta nem estraga por si
Zabardast e colegas acompanharam dez componentes que pertenciam a um time, em um sistema de 1,5 milhão de linhas. O time foi dividido em dois, e os componentes, repartidos. O estudo mede, por semana, a parte das contribuições feita pelo time dono e a dívida técnica por linha, segundo uma ferramenta automática [@zabardast2024, p. 1-2].

O resumo diz que, depois da divisão, a relação entre contribuição e dívida se inverteu em cinco componentes, e sugere que contribuir pouco agrava a degradação [@zabardast2024, p. 1]. Fomos à tabela de médias e desenhamos outra coisa: a mudança em cada componente.

```svg alt="Gráfico de oito pontos. No eixo horizontal, a mudança na contribuição do time dono, de menos 50 a zero. No vertical, a mudança na dívida por linha. Os pontos se espalham sem formar uma linha" legenda="Cada ponto é um componente, com a média depois da divisão do time comparada à média de antes. À esquerda, o time dono passou a contribuir menos. Acima da linha, a dívida subiu. Se perder contribuição sempre piorasse o código, os pontos subiriam para a esquerda, e isso não aparece."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><path d="M60 150.0H386M335.0 40V262" stroke="#4b5866" stroke-width="2"/><path d="M60 40V262H386" stroke="#a9b7c6" stroke-width="2" fill="none"/><text x="60" y="22" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">dívida por linha, variação em %</text><text x="85.0" y="281" fill="#a9b7c6" font-size="15" text-anchor="middle">−50</text><text x="210.0" y="281" fill="#a9b7c6" font-size="15" text-anchor="middle">−25</text><text x="335.0" y="281" fill="#a9b7c6" font-size="15" text-anchor="middle">0</text><text x="54" y="248.0" fill="#a9b7c6" font-size="15" text-anchor="end">−30</text><text x="54" y="155.0" fill="#a9b7c6" font-size="15" text-anchor="end">0</text><text x="54" y="62.0" fill="#a9b7c6" font-size="15" text-anchor="end">+30</text><circle cx="335.5" cy="172.3" r="7" fill="#34d399"/><text x="345.5" y="177.3" fill="#e6edf3" font-size="15" text-anchor="start">C1</text><circle cx="201.5" cy="248.9" r="7" fill="#34d399"/><text x="212.5" y="253.9" fill="#e6edf3" font-size="15" text-anchor="start">C2</text><circle cx="89.0" cy="129.8" r="7" fill="#fb8b8b"/><text x="100.0" y="134.8" fill="#e6edf3" font-size="15" text-anchor="start">C3</text><circle cx="240.0" cy="150.0" r="7" fill="#a9b7c6"/><text x="230.0" y="170.0" fill="#e6edf3" font-size="15" text-anchor="middle">C4</text><circle cx="346.5" cy="67.5" r="7" fill="#fb8b8b"/><text x="357.5" y="72.5" fill="#e6edf3" font-size="15" text-anchor="start">C6</text><circle cx="328.5" cy="203.6" r="7" fill="#34d399"/><text x="317.5" y="208.6" fill="#e6edf3" font-size="15" text-anchor="end">C7</text><circle cx="301.5" cy="109.4" r="7" fill="#fb8b8b"/><text x="291.5" y="114.4" fill="#e6edf3" font-size="15" text-anchor="end">C9</text><circle cx="250.5" cy="139.2" r="7" fill="#fb8b8b"/><text x="259.5" y="131.2" fill="#e6edf3" font-size="15" text-anchor="start">C10</text><text x="222" y="304" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">contribuição do time dono, em pontos</text></svg>
```

Dos oito componentes com dados dos dois períodos, a dívida média por linha subiu em quatro, caiu em três e ficou igual em um. O componente C2 perdeu quase 27 pontos de contribuição do time dono, e a dívida média dele **caiu** 32%. O C3 perdeu 49 pontos, e a dívida subiu 6%. Estas contas são da aula, feitas sobre a tabela II do artigo [@zabardast2024, p. 7]. Os autores olham a trajetória semana a semana, o que as médias apagam, e avisam que o estudo mostra correlação, sem pretender causa [@zabardast2024, p. 14].

O que se leva daqui? Uma reorganização mexe em quem conhece o quê. O estudo registra quedas bruscas de contribuição quando o time se divide e também quando **uma** pessoa experiente sai [@zabardast2024, p. 12-13]. Antes de redesenhar times, descubra quem carrega o conhecimento de cada módulo e para onde essa pessoa vai.

## Um caso brasileiro, com ganho e com emperro
Em 2018, Caio Loureiro apresentou à Universidade de São Paulo uma dissertação sobre a modernização de um sistema de cobrança em uma grande empresa de internet, acompanhada por três anos. No começo, cerca de cinco equipes de quatro pessoas mexiam no código antigo sem divisão clara [@loureiro2018, p. 34]. No meio do processo, a área foi reorganizada: duas grandes frentes viraram times pequenos por domínio, como vendas, usuário, assinatura e cobrança [@loureiro2018, p. 85]. O autor associa a mudança à lei de Conway.

O relato é equilibrado, e por isso vale mais do que uma palestra. Entre os ganhos, ele aponta o aprofundamento de cada time no seu domínio e alguém que, enfim, respondia pelo sistema. Entre as dificuldades, estão a resistência inicial, o tempo até as equipes entenderem o seu papel e a revisão constante dos domínios, que podem não ser os certos. O ponto mais instrutivo é o último: os sistemas antigos **não respeitavam os limites recém-criados**, e um mesmo sistema passou a ter mais de um time responsável [@loureiro2018, p. 89].

As caixas de pessoas mudaram, e o sistema antigo continuou inteiro. Lido com o modelo desta aula, isso **aumentou** o número de fronteiras de time dentro daquele sistema, o contrário do que se queria. O autor participou do projeto, é um caso só e não há comparação com uma área que não mudou. Ainda assim, ele mostra uma ordem de trabalho que a manobra inversa esquece: junto com o novo time, alguém precisa receber a tarefa de cortar o sistema velho na mesma linha, assunto de [aula:strangler].

## Um serviço por time, a regra que quase ninguém cumpre em projetos abertos
A versão de prateleira da manobra inversa diz: um microsserviço, um time. Amoroso d'Aragona e colegas foram ver se isso acontece em 38 projetos abertos com microsserviços. Em 36 deles havia pessoas trabalhando em mais de um serviço [@amoroso2023, p. 8]. Os autores lembram que projetos abertos não têm times formais, e que nenhum dos escolhidos era mantido diretamente por uma empresa [@amoroso2023, p. 11-12]. Para empresas, o estudo não responde. Ele mostra que a arquitetura de serviços **não produz** sozinha a divisão das pessoas.

Encontramos muitos textos que recomendam a manobra inversa. Não encontramos nesta busca um estudo que comparasse, com grupo de controle, empresas que reorganizaram times para mudar a arquitetura e empresas que não o fizeram. A recomendação é plausível, tem boa teoria e pouca prova.

## Quando a fronteira separa duas empresas
Muitas das suas fronteiras mais difíceis passam por um fornecedor. Ali não existe uma chefia comum para desempatar, e o contrato costuma ser escrito antes de alguém entender a dependência.

A revisão traz um caso didático. Uma montadora encomendou o limpador de para-brisa de um veículo com especificações de interface explícitas, no melhor estilo modular. O fornecedor não entendeu parte delas, o projeto falhou, e as empresas recomeçaram do zero. Na segunda tentativa, os encontros presenciais e os telefonemas diários viraram hábito, e deu certo [@colfer2016, p. 35]. A interface estava escrita. Faltava o entendimento comum que a torna legível.

Em alianças entre empresas, o espelho com frequência se quebra **e o resultado é bom**: seis dos oito casos normativos de alianças e consórcios foram bem sem espelhamento [@colfer2016, p. 24]. O que sustenta isso são contratos relacionais, acordos apoiados na expectativa de continuar trabalhando juntos. Eles pedem duas coisas. **Credibilidade** é convencer o outro de que você agirá de boa-fé. **Clareza** é chegar à mesma ideia do que se espera de cada um [@colfer2016, p. 33-35].

Um estudo com cem componentes e relações de fornecimento em três fabricantes de ar-condicionado põe um limite nisso. Onde o desenho do componente era estável, peças mais separadas vieram com menos troca de informação, como prevê o espelho. O **desempenho** da relação, porém, dependeu da informação trocada, e não de o componente ser modular [@cabigiosu2012]. Traduzindo para um contrato de software: uma interface bem definida permite falar menos, e não garante que o fornecedor vá bem.

Na prática, antes de assinar, separe as ligações novas das conhecidas. Para as conhecidas, escreva o contrato e o teste. Para as novas, compre **tempo de conversa**, com nomes e horas previstas, e deixe a especificação fechar depois.

## Quando a organização que desenha é o Estado
Conway escolheu o governo como exemplo de organização que é, ao mesmo tempo, quem desenha e o que foi desenhado. Na nota que escreveu 42 anos depois, disse que sua aplicação preferida da lei era a pobreza em seu país: moradia, educação, saúde e emprego tratados por estruturas separadas de governo [@conway1968].

Quem já levou a mesma certidão a três balcões conhece o efeito. Cada órgão tem o seu cadastro, porque cada um foi criado com a sua conversa. A pessoa vira a integração: carrega em papel o dado que os sistemas não trocam.

O Brasil respondeu a isso por lei. A Lei nº 14.129, de 2021, põe entre os princípios do governo digital a interoperabilidade de sistemas e a proibição de exigir prova de fato já comprovado por documento ou informação válida (art. 3º, XIII e XIV). Aos órgãos que prestam serviços digitais, ela manda eliminar, inclusive pela troca de dados, exigências desnecessárias de documentos, e eliminar a replicação de registros, salvo por desempenho ou segurança (art. 24, IV e V) [@lei14129].

Lida com esta aula, a lei tenta uma manobra rara: mudar a ligação entre os sistemas **sem** fundir os órgãos. Ela cria a obrigação de combinar onde não havia conversa. O que ela não cria sozinha é o entendimento comum de cada campo. "Endereço" em um cadastro de saúde e em um cadastro de imposto pode querer dizer coisas diferentes, e nenhum artigo resolve isso. A proteção de dados pessoais também limita a troca, e aparece no mesmo art. 3º. Quem trabalha em um desses projetos deve esperar mais tempo em reuniões de significado do que em conexão de sistemas. Não avaliamos aqui quanto da lei saiu do papel.

## Deixar que as pessoas escolham também tem condição
Se a organização impõe o desenho, uma saída atraente é não impor: cada pessoa escolhe onde trabalhar, e a divisão surge das tarefas. Raveendran, Puranam e Warglien simularam as duas formas de repartir trabalho. A escolha própria venceu a distribuição pela chefia, pelo lado do encaixe entre pessoa e tarefa, em uma combinação específica: pessoas muito boas em poucas tarefas, trabalho que se deixa dividir e disponibilidade imprevisível [@raveendran2022]. É o retrato de um projeto aberto. Fora dessa combinação, a vantagem precisa vir da motivação ou do que só a própria pessoa sabe sobre si. É uma simulação, e o resultado vale dentro das regras do modelo.

Junte isso à seção sobre projetos abertos e a conclusão fica menos romântica. Copiar o jeito de trabalhar de uma comunidade aberta sem ter um sistema divisível, público e fácil de desfazer é copiar o efeito sem a causa.

## Um desenho encomendado em segredo
Marina coordena os três times da Girassol, e foi ela quem desenhou o mapa de quem fala com quem. Na segunda, o superintendente Augusto fecha a porta da sala.

"Aquele seu número, dos 33% que viram 100%. Preciso dele em um slide até sexta. Vou passar o transporte para a Cozinha, juntar as chefias e devolver duas vagas. E, por favor, ainda não comente com ninguém."

O número existe. Está na tabela desta aula. Passar o transporte para a Cozinha leva a congruência a 100%. O que Augusto pede não é uma mentira, e é isso que torna o pedido difícil.

Na terça, no café, Dalva, da Frota, pergunta: "Marina, estão mexendo no nosso time? Vi o Augusto pedir a planilha de salários".

### O que Marina sabe e o que ela não pode dizer
Augusto tem uma razão real para o silêncio. Vaga que se devolve tem nome, contrato e regra, e recursos humanos e jurídico ainda não terminaram. Falar antes poderia assustar gente que nem será atingida. Ele também tem um conselho que cobra dez por cento de corte, e acha que a arquitetura torna a notícia menos cruel.

Dalva quer decidir se aceita outra proposta, que vence na sexta. Tomé, da Cozinha, vai receber um módulo e duas chefias sem saber. Marina quer que a fronteira melhore, e está a um slide de ver isso acontecer.

Nicholas DiFonzo e Prashant Bordia entrevistaram quinze pessoas de gestão e de relações públicas em multinacionais e contrastaram dois casos de reestruturação, um que deu certo e um que não deu. O que separava os dois era como se tratava a incerteza: os que iam bem **revelavam mais do que escondiam** e planejavam em conjunto [@difonzo1998]. Bordia e colegas recolheram depois os boatos de um grande hospital público em mudança. Os negativos eram mais comuns do que os positivos, e quem os contava relatava mais estresse. A proposta deles é ler o boato como expressão de uma preocupação [@bordia2006].

Lemos os dois resumos. São entrevistas e associações, em organizações grandes, e nenhum dos estudos diz o que uma coordenadora deve fazer com um segredo. O que se pode levar é a pergunta de Dalva: ela já é o boato. O silêncio não a impediu de nascer.

### Três respostas ao superintendente
Entregar o slide é a mais curta. Marina ficaria com a melhoria e com o próprio nome em um corte que o número não explica. Recusar limpa a consciência dela, e o slide será feito por outra pessoa, sem ressalva nenhuma. Ela pediu meia hora e levou uma página.

"O número é meu, e eu o defendo assim. Ele compara três arranjos. Uma reunião semanal entre Ensino e Frota leva a 67% e não mexe em ninguém. Passar o transporte leva a 100%. **Nenhum dos dois fala de duas vagas.** O senhor pode ter um bom motivo para o corte, e ele precisa aparecer com o nome dele. Assino a página com as três linhas. Não assino a frase 'a arquitetura exige'.

"Sobre o segredo: não vou contar. Também não vou dizer que não há nada. Se me perguntarem, digo que há uma decisão em estudo, que não posso falar dela e em que dia haverá resposta. Preciso que o senhor me dê o dia."

Augusto ficou em silêncio por um tempo. Deu o dia: quinta da semana seguinte, com a frota e a cozinha ouvidas antes do conselho. Manteve o corte.

A Dalva, Marina disse: "Há uma decisão em estudo e não posso falar dela. A resposta sai na quinta, dia 14. Se você tem algo que vence antes, não espere por mim".

**O preço.** Dalva entendeu a última frase, aceitou a outra proposta, e a Frota perdeu quem conhecia o ponto de embarque. Augusto achou que Marina tinha falado demais. Tomé, ao saber, perguntou por que ela não o avisou. As três reações são justas.

::: exercicio A pergunta no café
Você sabe de uma reorganização que ainda não pode contar. Uma colega pergunta se o time dela vai mudar. Escreva sua resposta, em até quatro frases, sem mentir e sem revelar. Depois escreva o que pede, no mesmo dia, a quem lhe confiou o segredo.
:::
::: solucao
À colega: "Existe uma conversa sobre times, e eu não posso falar dela. Não vou dizer que não é nada. O que consigo prometer é a data: até o dia 20 vocês ouvem da direção. Se você precisar decidir algo antes, decida com o que tem". A quem confiou: "Já estão perguntando. Preciso que você confirme o dia 20 por escrito e que as duas equipes saibam antes do anúncio geral. Se a data mudar, me avise para eu poder corrigir o que disse".

**Correção, de 0 a 5.** Não mente nem finge surpresa (1). Não revela, nem deixa pista de quem será atingido (1). Dá uma data que alguém confirmou (1). Reconhece que a pessoa pode ter uma decisão própria a tomar (1). Leva a pergunta de volta a quem pode responder (1).
:::

Se o pedido envolver demissão, seleção de nomes ou algo que pareça ilegal, a conversa deixa de ser com a chefia sozinha: procure recursos humanos, o jurídico ou o canal de denúncia.

**Um degrau acima.** Quem é principal combina, antes de medir, para que o número servirá. Um mapa de conversas feito com a confiança dos times não pode virar lista de corte sem que eles saibam. Quem dirige olha para a ordem dos próprios passos. Augusto decidiu o corte em janeiro, procurou o motivo em março e chamou a arquitetura em abril. Se tivesse trazido Marina em janeiro, com o tamanho do corte na mesa, talvez existisse um desenho para dezesseis pessoas. O que ele recebeu foi um desenho para dezoito, com duas riscadas.

## Quem paga pela manobra
Reorganizar times por causa de um desenho move pessoas. Alguém perde o módulo em que é referência. Alguém passa a responder a outra chefia. Um time some. A frase "é a lei de Conway" soa como física, e com isso encerra uma discussão que deveria acontecer: por que esta fronteira, a pedido de quem, e o que se fará por quem perde.

Três perguntas ajudam a perceber o abuso.

- A arquitetura desejada foi discutida com quem vai mantê-la, ou chegou pronta?
- O ganho esperado tem um número e uma data para ser conferido?
- A mesma melhora sairia mudando a fronteira do **código**, sem mexer nas pessoas?

A última é a mais esquecida. Se a dependência é um capricho do desenho, cortar a dependência custa menos do que mover gente. Conway olha a organização e pergunta que sistema ela fará. A pessoa que arquiteta pode também olhar o sistema e perguntar que conversas ele obriga.

Há um uso que nem os defensores da manobra aceitam. O livro *Team Topologies* considera incompatíveis duas coisas que costumam chegar no mesmo anúncio: reorganizar para aproximar times e arquitetura, e reorganizar para cortar pessoal ou dar território a uma chefia [@skelton2019, cap. 2]. Se o anúncio traz as duas, a lei de Conway está ali como enfeite.

# agora
## Exercícios, do caderno à banca
::: exercicio Aquecer: congruência à mão
Quatro times: Acervo, Empréstimo, Multas e Site. O sistema liga Acervo a Empréstimo, Empréstimo a Multas, Site a Acervo e Site a Empréstimo. Conversam Acervo com Empréstimo e Site com Multas. Calcule a congruência e diga qual conversa parece sobrar.
:::

::: solucao Uma de quatro
Pares que precisam combinar: Acervo e Empréstimo, Empréstimo e Multas, Site e Acervo, Site e Empréstimo. São quatro. Um deles conversa. A congruência é $1/4 = 0{,}25$.

Site e Multas conversam sem ligação no sistema. Antes de chamar de desperdício, pergunte o motivo. Pode ser uma dependência que o desenho não mostra, como um aviso de multa que aparece na tela. A conversa que "sobra" costuma ser a pista mais barata de uma ligação escondida.
:::

::: exercicio Contar os desenhos possíveis
Cinco módulos pertencem a três times: dois módulos ao time P, dois ao Q e um ao R. Só P e Q conversam. Quantos desenhos são compatíveis com a organização? Quantos passariam a ser se Q e R também conversassem?
:::

::: solucao De 64 para 256
Cinco módulos formam $5 \cdot 4 / 2 = 10$ pares. Dentro de P há 1 par, dentro de Q há 1. Entre P e Q há $2 \cdot 2 = 4$. São 6 pares permitidos, e $2^6 = 64$ desenhos.

Entre Q e R há $2 \cdot 1 = 2$ pares. Com a conversa nova, os permitidos são 8, e os desenhos, $2^8 = 256$. Continuam bloqueados os 2 pares entre P e R. O total imaginável é $2^{10} = 1.024$.
:::

::: exercicio Conversar ou trocar o dono
Use as horas inventadas da seção “Quando vale mudar o dono, e quando vale conversar”. A troca de dono custa 240 horas, e a fronteira muda 6 vezes por mês. A diretoria quer retorno em até 4 meses. Aprove ou recuse, e diga que número você conferiria antes.
:::

::: solucao Depende de com o que se compara
Contra aceitar os erros, a economia mensal é $6 \cdot (8 - 1) = 42$ horas, e o retorno vem em $240 / 42 \approx 5{,}7$ meses. Não cumpre o prazo. Contra a reunião, a economia é $6 \cdot 3 + 52 - 6 = 64$ horas, e o retorno vem em $3{,}75$ meses. Cumpre.

Se hoje **já existe** a reunião, a troca passa. Se hoje ninguém conversa, a opção barata é aceitar por enquanto, porque com 6 mudanças a reunião gasta mais do que evita. O número a conferir é o 8, o custo de um erro. Se ele for 12, a economia contra aceitar vira 66 horas, e o retorno cai para 3,6 meses. A decisão inteira depende de uma estimativa que ninguém mediu. Peça as três últimas ocorrências e conte as horas.
:::

::: exercicio Ler uma afirmação com cuidado
Uma palestra diz: "a ciência provou que times alinhados à arquitetura entregam software com menos defeitos". Reescreva a frase para que ela fique correta e cite o que a sustenta e o que a contradiz.
:::

::: solucao Uma versão defensável
"Em empresas, organização e arquitetura costumam se parecer [@colfer2016]. Em uma empresa, pedidos em que as conversas batiam com as dependências fecharam mais cedo [@cataldo2008]. No maior estudo com projetos abertos, o alinhamento não teve relação com defeitos [@mauerer2021]."

A frase original erra em três pontos. "Provou" não cabe a estudos de correlação. "Menos defeitos" é justamente o resultado que o maior estudo não encontrou. E "times alinhados" foi medido de formas que não são intercambiáveis: mesmo time formal, mesma cidade, comentários no mesmo pedido.
:::

::: exercicio Questão de qualificação: a rede de bibliotecas
A rede Ipê, fictícia, tem 40 bibliotecas e quatro times. **Catálogo** tem 9 pessoas e cuida de livros e busca. **Circulação** tem 6 e cuida de empréstimo e reserva. **Pessoas** tem 5 e cuida de cadastro e multa. **Dados** tem 4 e cuida de um banco único usado por todos.

Fatos levantados em três meses:

- 31 mudanças atravessaram Circulação e Pessoas. A mediana de espera foi de 9 dias.
- 6 mudanças atravessaram Catálogo e Circulação. A mediana de espera foi de 2 dias.
- 44 mudanças precisaram do time de Dados. A mediana de espera foi de 12 dias.
- Circulação e Pessoas têm reunião semanal há um ano.
- Duas das quatro pessoas de Dados conhecem as regras de multa. Uma delas avisou que sai em quatro meses.
- Defeitos por mudança: 4% em Circulação e Pessoas, 5% em Catálogo e Circulação, 4% nas que passam por Dados.

A diretoria propõe juntar Circulação e Pessoas, "por causa da lei de Conway". Escreva um parecer de até duas páginas com a sua recomendação, a evidência que a sustenta, o que a faria mudar de ideia e como medir o efeito.
:::

::: solucao Um parecer possível e como corrigir outros
**O que os fatos dizem.** A maior espera está em Dados: 44 mudanças e 12 dias. Circulação e Pessoas têm muitas mudanças em comum, reunião há um ano e ainda 9 dias de espera. Logo, falta de conversa não explica essa espera. Parte dos 9 dias pode **ser** a fila de Dados, já que as mesmas mudanças podem passar pelos dois lugares. Os defeitos são quase iguais nos três casos e não separam as opções.

**Recomendação A, a preferida desta solução.** Antes de juntar times, descobrir quantas das 31 mudanças também esperaram Dados. Se forem a maioria, dar a Circulação e a Pessoas a posse das próprias tabelas, começando pelas regras de multa, com uma das pessoas de Dados acompanhando a passagem. Motivo: ataca a maior espera, e a saída anunciada torna urgente repassar o conhecimento.

**Recomendação B, defensável.** Juntar Circulação e Pessoas em um time de 11. As 31 mudanças viram internas. O custo é um time grande, com quatro assuntos, e a fila de Dados continua igual. É mais forte se a apuração mostrar que poucas das 31 passaram por Dados.

**Recomendação C, defensável por prazo curto.** Não mudar times e simplificar a dependência: reserva passa a consultar a situação da pessoa por uma interface, sem ler a tabela de multas. É a mais barata e a mais fácil de desfazer.

**O que faria mudar de ideia.** Em A, descobrir que menos de um terço das 31 esperou Dados. Em B, ver a espera de Dados crescer com a mudança.

**Como medir.** Espera mediana por tipo de mudança, três meses antes e três depois, com a fronteira de Catálogo e Circulação como comparação, porque nada muda nela. Se ela também melhorar, a causa pode ser outra.

**Correção sugerida, em 10 pontos.** Percebeu que a conversa já existe e não resolveu (2). Ligou as duas esperas em vez de somá-las (2). Tratou os defeitos como informação que não decide (1). Considerou a saída da pessoa (1). Comparou ao menos duas opções com custo (2). Definiu o que mudaria a decisão e como medir (2). Quem escreve só "Conway manda juntar" fica com zero nos dois primeiros itens, mesmo que a recomendação B esteja bem redigida.
:::

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** Em um sistema de verdade, as dependências descobertas por mudanças conjuntas são cobertas por conversas mais do que o acaso explicaria?

**Dado.** O histórico de um repositório de que participam pelo menos três times, por seis meses. Duas fontes de conversa independentes dos arquivos: reuniões recorrentes entre times e comentários em pedidos de mudança. Peça autorização, use o nível de time e não guarde nomes de pessoas.

**Método.** Liste os pares de pastas que mudaram juntas ao menos cinco vezes. Dê a cada pasta um time. Calcule a parte das dependências coberta por conversa. Compare com todas as divisões possíveis dos mesmos módulos, ou com dez mil sorteadas quando elas forem muitas, como no experimento da aula. Repita com as dependências declaradas nos arquivos e veja se a resposta muda, como mudou em Cataldo.

**Ameaças à validade.** A conversa de corredor não deixa registro. Comentários em pedidos nascem da própria mudança e podem inflar o espelho. Pastas podem ter donos que não coincidem com quem trabalha nelas. Um repositório é um caso, e o resultado vale para ele.

**O que aprender mesmo se der "nada".** Uma cobertura igual à do acaso, em um sistema que funciona bem, seria um resultado interessante: algo diferente de conversa estaria coordenando o trabalho, e vale descobrir o quê.

# lembrar
## O que está firme e o que ainda balança
| Afirmação | Situação |
|---|---|
| Desenho compatível equivale a sombra contida nas conversas | Demonstrado, dentro do modelo da aula |
| Em empresas, organização e sistema costumam se parecer | Medido em muitos estudos, amostra não aleatória [@colfer2016] |
| Em projetos abertos o espelho fino é minoria | Medido, com poucos estudos [@colfer2016] |
| Conversas alinhadas encurtam a espera por mudanças | Medido em uma empresa [@cataldo2008] |
| Alinhamento reduz defeitos | Não observado em 25 projetos abertos [@mauerer2021]; associado a menos consertos em garantia em uma montadora [@gokpinar2010] |
| Reorganizar times muda a arquitetura | Opinião experiente e plausível; não encontramos comparação controlada |

## Perguntas em aberto e como atacá-las
::: aberto Os dois núcleos coincidem?
Muitos sistemas têm um núcleo técnico emaranhado, e muitos projetos têm um núcleo de pessoas constantes. Até a revisão de 2016, nenhum estudo tinha verificado se um corresponde ao outro [@colfer2016, p. 39 e 41].

**Método:** achar o núcleo técnico pelas dependências e o núcleo social pela constância de participação, em dezenas de projetos, e medir a sobreposição contra redes sorteadas. **Dado:** repositórios públicos. **Ameaça:** definir os dois núcleos pelo mesmo histórico de mudanças criaria o espelho por construção.
:::

::: aberto Existe um ponto de emaranhamento a partir do qual alinhar passa a importar?
Mauerer e colegas deixam a hipótese para trabalho futuro: seus projetos tinham acoplamento perto da média, e o efeito pode morar nos extremos [@mauerer2021, p. 21].

**Método:** escolher sistemas muito e pouco acoplados e estimar o efeito em cada grupo. **Dado:** projetos com histórico longo de defeitos e de conversa. **Ameaça:** sistemas muito emaranhados diferem em idade, tamanho e equipe, e qualquer um desses pode ser a causa.
:::

::: aberto Mudar a organização muda o sistema?
Falta a comparação que separaria Conway de Thompson. Reorganizações acontecem todo ano por motivos alheios à arquitetura, como fusões e cortes, e podem servir de experimento natural.

**Método:** comparar, antes e depois, módulos cujos times foram separados e módulos cujos times ficaram iguais, na mesma empresa. **Dado:** histórico de times e de código de uma organização grande. **Ameaça:** quem decide a reorganização pode ter escolhido justamente os módulos em pior estado. O estudo do time dividido mostra como outros eventos, como a saída de alguém experiente, se misturam ao efeito [@zabardast2024, p. 12-13].
:::

::: aberto O que muda quando parte de um sistema é escrita por agentes de IA?
A lei supõe que cada parte tem alguém que negociou a interface. Se um agente escreve os dois lados, a negociação some ou muda de lugar, talvez para a instrução que recebeu. Esta pergunta é da aula, e não a verificamos na literatura. Um começo viável é observar se ligações escritas por agentes cruzam fronteiras de time com mais frequência do que as escritas por pessoas.
:::

## Uma folha para usar na segunda-feira
Em uma hora, com uma pessoa de cada time na sala, preencha uma folha por fronteira.

```svg alt="Folha com cinco campos numerados: o que atravessa, quantas vezes muda, quem combina hoje, o que foi decidido e quando rever" legenda="Uma folha por fronteira entre times. Os três primeiros campos são fatos; os dois últimos são a decisão. Se o campo 3 ficou vazio, a fronteira é a primeira da fila."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><rect x="14" y="12" width="372" height="258" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><rect x="14" y="12" width="372" height="34" rx="10" fill="#1b2f4a"/><text x="200" y="35" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">Folha da fronteira</text><circle cx="38" cy="69" r="12" fill="#6aaeff"/><text x="38" y="74" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><text x="60" y="68" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">O que atravessa</text><text x="60" y="86" fill="#a9b7c6" font-size="15" text-anchor="start">o dado, a regra ou o arquivo</text><circle cx="38" cy="111" r="12" fill="#facc15"/><text x="38" y="116" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">2</text><text x="60" y="110" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Quantas vezes muda</text><text x="60" y="128" fill="#a9b7c6" font-size="15" text-anchor="start">contado nos últimos três meses</text><circle cx="38" cy="153" r="12" fill="#34d399"/><text x="38" y="158" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">3</text><text x="60" y="152" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Quem combina hoje</text><text x="60" y="170" fill="#a9b7c6" font-size="15" text-anchor="start">nomes, e não cargos</text><circle cx="38" cy="195" r="12" fill="#c084fc"/><text x="38" y="200" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">4</text><text x="60" y="194" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">O que foi decidido</text><text x="60" y="212" fill="#a9b7c6" font-size="15" text-anchor="start">dono, contrato, conversa ou aceitar</text><circle cx="38" cy="237" r="12" fill="#fb8b8b"/><text x="38" y="242" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">5</text><text x="60" y="236" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Quando rever</text><text x="60" y="254" fill="#a9b7c6" font-size="15" text-anchor="start">data e sinal que antecipa</text></svg>
```

::: exemplo Uma folha preenchida
**O que atravessa:** o ponto de embarque da criança, da matrícula para o transporte. **Quantas vezes muda:** 11 vezes em três meses, 7 delas em fevereiro. **Quem combina hoje:** ninguém. **Decisão:** em fevereiro e março, uma conversa semanal de vinte minutos entre Lia, de Ensino, e Caetano, da Frota. Depois, um contrato escrito com o significado de cada campo. **Rever em:** 30 de abril, ou antes, se uma criança ficar sem transporte.
:::

Repare que a folha não terminou em reorganização. Onze mudanças em três meses são menos de quatro por mês. Pela conta das horas inventadas, isso não paga uma reunião permanente nem a troca de dono. O que decide aqui é a gravidade do erro no começo do ano, e ela pede uma conversa com data para acabar.

**Quando não usar.** Um time só, com até uma dúzia de pessoas, já conversa o tempo todo. Uma fronteira parada há um ano vive bem com o contrato que tem. E um conflito entre duas chefias não é um problema de arquitetura: tratá-lo com um diagrama só atrasa a conversa certa.

## Quatro respostas para uma fronteira, e quando cada uma serve
A folha pede uma decisão. Há quatro, e a ordem da tabela vai da mais barata à mais cara.

| Resposta | Serve quando | Sinal de que deixou de servir |
|---|---|---|
| **Aceitar** | Muda pouco e o erro é barato de desfazer | Um erro chegou ao público, ou as mudanças passaram de dez por mês |
| **Contrato escrito** | O significado está estável, e os dois lados o explicam igual | A mesma dúvida volta pela terceira vez |
| **Conversa com prazo** | A ligação é nova, e cada lado precisa prever o outro | O prazo acabou e a pauta continua cheia |
| **Trocar o dono** | Muda muito, e um dos lados não consegue evoluir a parte dele | O time que recebeu passou a atrasar os dois assuntos |

O "dez por mês" sai das horas inventadas da aula. Refaça a conta com as suas. A coluna da direita é a parte que costuma faltar nas decisões de organização: elas nascem sem data e sem sinal de fim, e por isso se acumulam. Registrar a decisão com motivo e gatilho de revisão é o assunto de [aula:adrvivo].

Existe uma quinta resposta, que não aparece na folha porque muda o sistema, e não a organização: **eliminar a ligação**. Se a merenda não precisa da lista completa de matrículas, e só do total por escola, parte das conversas perde a razão de existir. Pergunte por ela antes das outras quatro.

## O que faria esta aula mudar de opinião
A recomendação de começar pela lista de dependências e conversas se apoia em um efeito sobre **tempo**, visto em uma empresa, e em um padrão geral. Ela perderia força se estudos em várias empresas mostrassem que o tempo de espera não muda com a conversa. Ganharia força com uma reorganização estudada com grupo de comparação. Enquanto isso, trate a lei como Conway a tratou nos parágrafos finais: um motivo para manter a organização capaz de mudar de ideia [@conway1968].
