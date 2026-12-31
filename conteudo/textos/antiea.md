# ideia
## Um anti-padrão precisa parecer uma boa ideia
Todo mundo reconhece um erro depois que ele aconteceu. O **anti-padrão** é outra coisa, e a diferença está na origem da palavra. Martin Fowler conta que Andrew Koenig a criou em 1995, em um artigo que não está na internet. A ideia: um anti-padrão é como um padrão, só que no lugar da solução ele oferece algo que parece solução e não é. Fowler lamenta que o termo tenha virado sinônimo de qualquer ideia ruim, porque o perigo está na aparência. Pessoas sensatas seguem por ali e só descobrem o problema depois de muito esforço [@fowler2015].

Leve isso ao repositório da Universidade Campo Novo. Ninguém decidiu "vamos gastar 700 horas em um catálogo inútil". Alguém disse "precisamos saber o que temos", e a frase é sensata. Ninguém decidiu publicar uma regra órfã. Alguém disse "vamos publicar logo, o responsável a gente define na semana que vem". Um anti-padrão bem descrito precisa começar pela frase sensata.

Fowler acrescenta um segundo cuidado: a mesma solução pode ser boa em um contexto e ruim em outro [@fowler2015]. Um catálogo completo de aplicações é desperdício para uma equipe de duas pessoas que decide três coisas por ano. É obrigação para quem precisa responder em horas a um incidente de segurança.

::: definicao Anti-padrão de arquitetura corporativa, nesta aula
Uma prática que **parece** resolver um problema, que se repete em organizações diferentes, e que, em um **contexto** descrito, produz mais custo que ajuda por um **mecanismo** que se consegue explicar. Uma boa descrição traz cinco campos: a frase sensata que o inicia, o contexto em que falha, o mecanismo, o sinal observável e a saída.
:::

A definição é da aula. Ela exige o mecanismo de propósito. Sem ele, a lista de anti-padrões vira um catálogo de coisas de que a autora não gosta.

| Palavra | O que nomeia | Na Campo Novo |
|---|---|---|
| Erro | Um ato que saiu diferente do pretendido | Digitar o servidor errado na ficha |
| Cheiro | Um sinal que sugere um problema, sem prová-lo | 40 leituras e nenhuma decisão |
| Dívida | Um atalho cujo custo cresce enquanto não é pago | Duas integrações feitas fora do padrão, à espera de conserto |
| Anti-padrão | Uma solução atraente que falha por um motivo conhecido | Catalogar tudo antes de saber para quê |
| Incidente | O dia em que o custo aparece | O padrão sem dono quebra a matrícula |

A pesquisa da área começou pelos cheiros. Johannes Salentin e Simon Hacks partiram de 56 cheiros de código já descritos na literatura e traduziram o que coube para modelos de arquitetura corporativa. Chegaram a 45 [@salentin2020, p. 7]. O próprio artigo avisa que a tradução olha para a estrutura dos **modelos**, deixa de fora os aspectos de gestão e não traz avaliação ampla [@salentin2020, p. 3 e 5]. Cinco anos depois, o catálogo tinha 63 itens, e uma dissertação defendida em Viena registra que a maioria ainda não tem definição precisa nem modo concreto de detecção [@alexanian2025, p. xi].

Guarde essa ausência. As duas doenças da primeira passada, o documento sem uso e a regra sem responsável, são doenças de **gestão**. Elas não aparecem em nenhum desenho, por mais correto que ele seja. Para entendê-las é preciso sair da engenharia e perguntar a quem estuda organizações.

## São duas doenças, com duas causas
A sociologia das organizações tem um nome para a distância entre o que se declara e o que se faz: **desacoplamento**. Patricia Bromley e Walter Powell revisaram décadas dessa literatura e mostraram que a palavra esconde dois fenômenos. No primeiro, a política existe e a prática não a segue. No segundo, a prática segue a política à risca, e a ligação entre o que se faz e o que se queria alcançar é frágil. Eles defendem que o segundo é mais comum e mais grave hoje, porque a pressão por prestar contas empurra as organizações a cumprir de verdade aquilo que prometeram. O resultado são estruturas internas cada vez mais complexas, reforma permanente e recursos desviados do objetivo principal [@bromley2012].

A distinção cai como luva no repositório da Campo Novo.

| | Regra seguida | Regra contornada |
|---|---|---|
| **Ajuda a decidir** | Vivo: o mapa de capacidades | Desacoplado da prática: o padrão que 9 de 12 projetos evitam |
| **Não ajuda a decidir** | Desacoplado do fim: o catálogo com 100% das fichas | Morto: o modelo de processos que ninguém abriu |

```svg alt="Três caixas em linha: o fim, a regra e a prática. Em cima, a ligação entre fim e regra está rompida; embaixo, a ligação entre regra e prática está rompida" legenda="As duas doenças quebram elos diferentes. Em cima, a equipe faz o que está escrito, e isso não ajuda ninguém a decidir. Embaixo, o escrito ajudaria, e ninguém o faz. Cobrar mais disciplina só conserta o caso de baixo."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="12" y="30" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">1. Meio sem fim</text><rect x="12" y="44" width="100" height="42" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2.5"/><text x="62" y="71" font-size="16" text-anchor="middle" fill="#e6edf3">o fim</text><path d="M112 65H123M139 65H150" stroke="#fb8b8b" stroke-width="4"/><path d="M125 56l12 18M137 56l-12 18" stroke="#fb8b8b" stroke-width="3"/><rect x="150" y="44" width="100" height="42" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="71" font-size="16" text-anchor="middle" fill="#e6edf3">a regra</text><path d="M250 65H288" stroke="#34d399" stroke-width="4"/><rect x="288" y="44" width="100" height="42" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="338" y="71" font-size="16" text-anchor="middle" fill="#e6edf3">a prática</text><text x="200" y="114" font-size="15" text-anchor="middle" fill="#a9b7c6">Cumprem, e não ajuda a decidir</text><text x="12" y="158" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">2. Regra sem prática</text><rect x="12" y="172" width="100" height="42" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2.5"/><text x="62" y="199" font-size="16" text-anchor="middle" fill="#e6edf3">o fim</text><path d="M112 193H150" stroke="#34d399" stroke-width="4"/><rect x="150" y="172" width="100" height="42" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="199" font-size="16" text-anchor="middle" fill="#e6edf3">a regra</text><path d="M250 193H261M277 193H288" stroke="#fb8b8b" stroke-width="4"/><path d="M263 184l12 18M275 184l-12 18" stroke="#fb8b8b" stroke-width="3"/><rect x="288" y="172" width="100" height="42" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="338" y="199" font-size="16" text-anchor="middle" fill="#e6edf3">a prática</text><text x="200" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">Ajudaria, e ninguém cumpre</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M288 65H252"/></circle><text x="200" y="284" font-size="15" text-anchor="middle" fill="#e6edf3">Cobrar só conserta a segunda.</text></svg>
```

Repare no que muda no remédio. Quando a regra é contornada, cobrar ajuda, se a regra for boa. Quando a regra é cumprida e não serve, **cobrar piora**: quanto mais disciplina, mais horas no catálogo. O painel que media "campos preenchidos" fazia exatamente isso. Ele tratava a segunda doença com o remédio da primeira.

## Uma teoria rival: a distância pode puxar para a frente
Nem todo mundo vê doença na distância entre o escrito e o feito. Lars Thøger Christensen, Mette Morsing e Ole Thyssen examinaram empresas que falam de responsabilidade social mais do que praticam. Em vez de tratar a diferença como hipocrisia a eliminar, defendem que a fala que antecipa um ideal pode ser um recurso de mudança, mesmo quando a organização ainda não chega lá [@christensen2013]. Quem declara em público ganha um padrão pelo qual pode ser cobrada.

Vale para a arquitetura? Em parte. "Toda aplicação nova terá um responsável" pode ser falsa em janeiro e verdadeira em dezembro, justamente porque foi escrita. O que separa a promessa que puxa da regra que apodrece é observável: a primeira tem data, alguém que a cobra e uma distância que **diminui**. Na Campo Novo, os desvios foram 1, 4 e 9. A distância cresce. Ali não há aspiração nenhuma, há abandono.

## Por que gente inteligente guarda o que não usa
Há uma explicação incômoda e bem estabelecida. Martha Feldman e James March notaram, em 1981, que as organizações recolhem sistematicamente mais informação do que usam e, mesmo assim, continuam pedindo mais. A teoria simples da decisão não explica isso, porque informação custa. A resposta deles é que o uso de informação está dentro de normas sociais que o tornam altamente simbólico [@feldman1981].

Traduzindo para a sala do reitor: ter um catálogo de 600 aplicações diz "somos uma universidade séria". Pedir o catálogo antes de decidir diz "eu decido com cuidado". A frase continua valendo mesmo que ninguém abra a página 2. O documento funciona, só que em outra função: ele **sinaliza**.

Essa leitura protege de um julgamento apressado. Rui, que cuida do catálogo, não é preguiçoso nem ingênuo. Ele atende a um pedido real da organização, que é parecer organizada. Se você arquivar o catálogo sem oferecer outra forma de mostrar cuidado, ele volta em dois anos, com outra capa.

## "Apoiou uma decisão" é um só dos usos possíveis
A primeira passada usou uma régua direta: quantas decisões o item apoiou? Ela é boa para começar e tem um limite conhecido desde 1979. Carol Weiss quis saber se a pesquisa social era usada por quem governa e percebeu que a pergunta estava mal feita: o verbo "usar" cobria pelo menos **sete** significados diferentes na literatura. Muita briga sobre se algo é útil vinha dessa confusão [@weiss1979].

Um item de arquitetura também pode ser usado de modos que não viram linha em um registro de decisão. A lista abaixo é da aula, inspirada na pergunta dela.

- **Decidir.** O mapa aponta onde investir, e alguém investe.
- **Entender.** Uma pessoa nova lê o diagrama e para de fazer perguntas erradas. Nenhuma decisão foi registrada.
- **Conversar.** Duas áreas que brigavam descobrem que usavam a mesma palavra para coisas diferentes.
- **Justificar.** A decisão já estava tomada, e o documento serve de escudo.
- **Provar.** A auditoria pede a lista, e ela existe.
- **Sinalizar.** O item na estante mostra que a casa é séria.

Os três primeiros são benefícios. O quarto é o mais perigoso, porque infla a conta de decisões apoiadas: o documento é citado, e não mudou nada. O quinto pode ser obrigatório. O sexto tem valor, e quase sempre existe um jeito mais barato de obtê-lo.

A pergunta da aula ganha então uma versão mais exigente: "**o que teria sido diferente sem isto?**". Ela derruba a justificativa e deixa em pé o entendimento.

## Regras nascem ruins ou ficam ruins
A segunda doença, a regra sem responsável, tem a sua própria tradição de pesquisa. Barry Bozeman, em 1993, definiu a burocracia inútil como regras que continuam em vigor, dão trabalho para cumprir e não servem ao objetivo para o qual foram criadas. Separou duas origens: regras que **nascem ruins** e regras boas que **ficam ruins** com o tempo. Quem lê essa história em uma revisão recente encontra também a objeção mais forte: inútil para quem? A mesma regra pode servir a um grupo e atrapalhar outro, e o próprio Bozeman passou a admitir isso [@perez2022, p. 1-2].

Leisha DeHart-Davis virou a pergunta do avesso: o que têm em comum as regras que **funcionam**? A partir de um estudo com servidores municipais nos Estados Unidos, propôs cinco condições que precisam aparecer juntas [@dehart2009]. A coluna da direita aplica cada uma ao padrão de troca de dados; essa parte é da aula.

| Condição da regra eficaz | Pergunta para o padrão da Campo Novo |
|---|---|
| Está escrita | Existe um texto só, com data? |
| O meio leva ao fim | Seguir o padrão evita mesmo dados divergentes? |
| O controle é proporcional | Um projeto de três semanas precisa das mesmas dez páginas? |
| É aplicada de modo coerente | O projeto da reitoria também cumpre? |
| Quem cumpre entende o motivo | Alguém fora da arquitetura sabe explicar para que serve? |

Observe o que falta na lista: **ninguém responde pela regra**. E é justamente isso que liga as cinco. Sem responsável, ninguém corrige o texto, ninguém percebe que o meio deixou de levar ao fim, ninguém decide a exceção com o mesmo critério e ninguém explica o motivo. O posto vago não é um sexto defeito. É o que impede de consertar os outros cinco.

## O direito já resolveu o caso da regra órfã
Órgãos públicos são extintos, fundidos e rebatizados. Suas normas continuam em vigor. O Brasil teve de escrever o que fazer nesse caso, e a solução serve a qualquer organização.

O Decreto 10.139, de 2019, mandou rever todos os atos federais abaixo de decreto. Definiu três degraus de competência: revisa quem editou a norma; se o órgão acabou, revisa quem herdou as suas atribuições; se nem isso se descobre, revisa quem tem competência sobre o **assunto** [@decreto10139, art. 6]. O decreto foi substituído em 2024 pelo Decreto 12.002, que mantém a mesma escada e acrescenta um dever de manutenção: quem edita uma norma nova sobre o tema atualiza a consolidação, e cada órgão faz revisões periódicas segundo um plano de trabalho [@decreto12002, art. 65 e 67].

O terceiro degrau é o mais útil. Quando ninguém sabe de quem é a regra, a pergunta deixa de ser "quem escreveu?" e passa a ser "**quem sofre se ela estiver errada?**". Na Campo Novo, a troca de dados atinge primeiro a secretaria acadêmica. Ela não precisa saber escrever o padrão. Precisa ter poder para convocar quem saiba.

Há ainda uma lição severa sobre o silêncio. No direito brasileiro, uma lei sem prazo vale até que outra a modifique ou revogue [@lindb, art. 2]. O desuso não a apaga. Nas organizações, a frase equivalente costuma ser esquecida: a regra que ninguém segue **continua escrita**, e um dia alguém a usa contra um projeto de que não gosta. Voltaremos a isso.

## Vizinhas desta aula
Escolher entre lista, matriz e desenho é assunto de [aula:catalogos]. Escolher indicadores e medir a prática é [aula:medirea]. Escrever princípios com motivo e implicação está em [aula:principios]. Prazo e alçada do fórum ficam em [aula:board], e depreciar um serviço com quem depende dele, em [aula:depreciar]. Esta aula cuida de uma pergunta: **o que está vivo, o que está doente e como saber**.

# imagine
## O corredor do clube, visto com calma
**Onde a imagem acerta.** Os dois extintores passam em uma inspeção que olha para a coisa errada. Um tem brilho. O outro tem localização. Nenhum dos dois é testado contra a pergunta que importa: apaga o fogo? É a mesma falha do painel de fichas preenchidas.

**Onde ela engana.** Um extintor tem uma função só e uma data impressa. Um catálogo de aplicações tem várias funções, e ninguém imprime nele a data em que deixa de valer. Além disso, o extintor vencido pode ser trocado por outro igual. O modelo de processos arquivado leva embora o que duas pessoas aprenderam em um ano de entrevistas, e parte disso não estava no papel.

**O que ela esconde.** A imagem sugere que o extintor atrás das cadeiras é culpa dos funcionários. Olhe de novo. Alguém pôs as cadeiras ali porque não havia outro lugar para guardá-las. Se a gerência só pedir "mais atenção", as cadeiras voltam na festa de sábado. A saída é um depósito para as cadeiras **e** uma pessoa com nome no quadro. Quase todo anti-padrão tem uma cadeira: um problema verdadeiro que alguém resolveu do jeito que deu.

Falta mais uma coisa na foto. O extintor quase nunca é usado, e isso não o torna inútil. Se você aplicasse a regra "arquive o que ficou um ano sem uso", o clube ficaria sem os dois. A conta que mostra por quê está logo adiante, em Veja rodar.

# preveja
## Três palpites que costumam falhar
**"Foi lido 40 vezes, então serve."** Quarenta leituras podem ser quarenta pessoas ajudadas. Podem ser quarenta pessoas que abriram, não confiaram e foram perguntar a um colega. O número é o mesmo. Para separar os casos, pergunte a cinco dessas pessoas o que fizeram **depois** de fechar a página. É uma tarde de trabalho e vale mais que um ano de estatística de acesso.

**"Tem um nome na ficha, então tem dono."** O catálogo e o modelo têm o Rui. Nos dois casos ele guarda, e ninguém disse que ele pode mudar, cortar ou aposentar. Um nome sem poder é um endereço para reclamações.

**"Está quebrado, então vamos completar."** Este é o mais caro, e merece uma seção.

## O remédio que não vem à cabeça é tirar
Gabrielle Adams e colegas fizeram uma série de experimentos sobre como as pessoas melhoram objetos, textos e situações. Elas procuram primeiro o que acrescentar e deixam de lado, com frequência, o que poderiam retirar. Em um dos dados analisados, o novo reitor de uma universidade tinha pedido sugestões à comunidade. Só 11% das respostas propunham eliminar uma regra, uma prática ou um programa existente [@meyvis2021, p. 189].

O detalhe que importa: as pessoas não rejeitavam a retirada depois de pensar nela. **Elas não chegavam a pensar nela.** Quando a instrução lembrava que tirar também era permitido, ou quando havia mais tempo e mais tentativas, as soluções por subtração apareciam mais [@meyvis2021, p. 189].

Tom Meyvis e Heeyoung Yoon, que comentaram o estudo na mesma revista, somam motivos sociais. Quem propõe tirar espera menos crédito, supõe que aquilo está ali por alguma razão e sente pena do esforço já gasto. Eles também lembram o limite: em algumas situações, imaginar a retirada pode ser até mais natural que imaginar algo novo [@meyvis2021, p. 189-190].

Leia de novo as três opções da primeira passada. "Completar e atualizar tudo" e "começar de novo com outra ferramenta" somam. Só "arquivar, reduzir e nomear" subtrai. Em uma reunião comum, as duas primeiras surgem em minutos, e a terceira talvez nunca surja. A correção custa uma linha na pauta: **"o que podemos parar de manter?"**, escrita antes de "o que falta?".

::: limite De onde vem esse número
Os 11% vêm de um arquivo de sugestões em uma universidade dos Estados Unidos. Os experimentos usaram peças de montar, desenhos em grade e textos. Nenhum testou equipes de arquitetura. Lemos o comentário publicado na mesma edição, e não o artigo completo. A passagem para repositórios é uma hipótese desta aula.
:::

## "Alguém deve estar cuidando disso"
O padrão de troca de dados foi lido 90 vezes. Noventa oportunidades para alguém perguntar "quem responde por isto?". Ninguém perguntou, ou ninguém registrou. A psicologia social estuda há meio século por que muita gente olhando pode resultar em ninguém agindo.

Peter Fischer e colegas reuniram 105 medidas do fenômeno, com mais de 7.700 participantes. Na média, a presença de outras pessoas reduz a chance de alguém ajudar, com efeito de tamanho moderado ($g = -0{,}35$). O efeito **encolhe** quando a situação é claramente perigosa [@fischer2011]. Um padrão sem responsável é o contrário de uma emergência clara. Ele falha devagar, sem fumaça.

Existe um resultado que parece contradizer o anterior. Richard Philpot e colegas analisaram 219 conflitos reais em ruas do Reino Unido, da Holanda e da África do Sul, gravados por câmeras de segurança. Em nove de cada dez, pelo menos uma pessoa fez alguma coisa para ajudar. E quanto mais gente presente, **maior** a chance de que alguém agisse [@philpot2020].

Os dois podem ser verdade, porque medem coisas diferentes. Um mede a chance de **cada** pessoa agir. O outro mede a chance de **alguém** agir. Com mais gente, cada um pode agir menos e, mesmo assim, o grupo agir mais. Para o padrão da Campo Novo, a pergunta certa é a segunda, e a resposta depende de o problema ser visível. Na próxima parte, a teoria dos jogos ajuda a ver por quê.

# rodar
## Um ano sem uso prova menos do que parece
A triagem da primeira passada começa por "apoiou alguma decisão?". Ela trata zero como sinal de doença. Para o catálogo, faz sentido: aplicações são compradas e renovadas toda hora, e ele teve muitas chances de ajudar. Para um plano de recuperação de desastre, não faz sentido nenhum. A chance de precisar dele em um ano é pequena, e no dia em que ele faltar o prejuízo é enorme.

Dá para pôr número nessa intuição. Suponha que um item seja realmente útil e que a ocasião de usá-lo apareça ao acaso, em média uma vez a cada $k$ anos. A chance de passar $t$ anos sem nenhum uso é:

$$ \Pr[\text{nenhum uso em } t \text{ anos}] = e^{-t/k} $$

É o modelo de Poisson, o mais simples para eventos raros e independentes. A tabela traz a conta para cinco itens, do mais usado ao mais raro.

| Uma ocasião de uso a cada | Nenhum uso em 1 ano | Nenhum uso em 3 anos | Quanto observar para errar só 5% das vezes |
|---|---|---|---|
| Três meses | 2% | 0% | 0,7 anos |
| 1 ano | 37% | 5% | 3,0 anos |
| 2 anos | 61% | 22% | 6,0 anos |
| 5 anos | 82% | 55% | 15,0 anos |
| 10 anos | 90% | 74% | 30,0 anos |

Confira a linha dos 5 anos com uma calculadora. Em 1 ano, $t/k = 1/5 = 0{,}2$, e $e^{-0{,}2} \approx 0{,}82$. Em 3 anos, $t/k = 0{,}6$, e $e^{-0{,}6} \approx 0{,}55$. A última coluna vem do teorema logo abaixo.

```svg alt="Duas curvas que descem com o tempo. A do item usado todo ano cai depressa; a do item usado uma vez a cada cinco anos continua acima de 80% depois de um ano" legenda="A altura é a chance de um item útil ainda não ter sido usado. A amarela é de uso anual; a azul, de uso a cada cinco anos. Na linha tracejada, um ano de espera quase não separa o útil raro do inútil."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M52 30V214H388" fill="none" stroke="#64748b" stroke-width="2"/><path d="M52.0 38.0 L58.6 69.9 L65.2 96.0 L71.8 117.4 L78.4 134.9 L85.0 149.3 L91.6 161.0 L98.2 170.6 L104.8 178.5 L111.4 184.9 L118.0 190.2 L124.6 194.5 L131.2 198.0 L137.8 200.9 L144.4 203.3 L151.0 205.2 L157.6 206.8 L164.2 208.1 L170.8 209.2 L177.4 210.1 L184.0 210.8 L190.6 211.4 L197.2 211.8 L203.8 212.2 L210.4 212.6 L217.0 212.8 L223.6 213.0 L230.2 213.2 L236.8 213.3 L243.4 213.5 L250.0 213.6 L256.6 213.6 L263.2 213.7 L269.8 213.8 L276.4 213.8 L283.0 213.8 L289.6 213.9 L296.2 213.9 L302.8 213.9 L309.4 213.9 L316.0 213.9 L322.6 214.0 L329.2 214.0 L335.8 214.0 L342.4 214.0 L349.0 214.0 L355.6 214.0 L362.2 214.0 L368.8 214.0 L375.4 214.0 L382.0 214.0" fill="none" stroke="#facc15" stroke-width="4"/><path d="M52.0 38.0 L58.6 44.9 L65.2 51.5 L71.8 57.9 L78.4 64.0 L85.0 69.9 L91.6 75.6 L98.2 81.0 L104.8 86.2 L111.4 91.2 L118.0 96.0 L124.6 100.6 L131.2 105.1 L137.8 109.4 L144.4 113.5 L151.0 117.4 L157.6 121.2 L164.2 124.8 L170.8 128.3 L177.4 131.7 L184.0 134.9 L190.6 138.0 L197.2 141.0 L203.8 143.9 L210.4 146.6 L217.0 149.3 L223.6 151.8 L230.2 154.2 L236.8 156.6 L243.4 158.8 L250.0 161.0 L256.6 163.1 L263.2 165.1 L269.8 167.0 L276.4 168.8 L283.0 170.6 L289.6 172.3 L296.2 173.9 L302.8 175.5 L309.4 177.0 L316.0 178.5 L322.6 179.9 L329.2 181.2 L335.8 182.5 L342.4 183.7 L349.0 184.9 L355.6 186.0 L362.2 187.1 L368.8 188.2 L375.4 189.2 L382.0 190.2" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M85 30V214" stroke="#e6edf3" stroke-width="2" stroke-dasharray="5 5"/><circle cx="85" cy="69.9" r="6" fill="#6aaeff"/><circle cx="85" cy="149.3" r="6" fill="#facc15"/><text x="97" y="61.903387458275205" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">82%</text><text x="97" y="145.25321835382616" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">37%</text><text x="48" y="42" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><text x="48" y="218" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="85" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="217" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="382" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="220" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">anos sem nenhum uso</text><text x="384" y="92" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">usado a cada 5 anos</text><text x="164" y="197" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">usado todo ano</text><circle class="pulso" r="5" fill="#fff"><animateMotion dur="5s" repeatCount="indefinite" path="M52.0 38.0 L68.5 54.7 L85.0 69.9 L101.5 83.6 L118.0 96.0 L134.5 107.3 L151.0 117.4 L167.5 126.6 L184.0 134.9 L200.5 142.4 L217.0 149.3 L233.5 155.4 L250.0 161.0 L266.5 166.0 L283.0 170.6 L299.5 174.7 L316.0 178.5 L332.5 181.8 L349.0 184.9 L365.5 187.7 L382.0 190.2"/></circle><text x="200" y="286" font-size="15" text-anchor="middle" fill="#e6edf3">Zero em um ano pesa pouco para o que é raro.</text></svg>
```

Um item útil que serve a cada cinco anos tem 82% de chance de aparecer como "sem uso" no seu primeiro ano de medição. Arquivar por esse critério condena quatro em cada cinco itens desse tipo, e entre eles estão os mais caros de perder.

::: teorema Quanto tempo observar antes de concluir
Se a ocasião de uso segue o modelo acima, com uma ocasião a cada $k$ anos em média, a janela de observação que deixa em 5% a chance de condenar um item útil é $t = k \ln 20 \approx 3k$.
:::

::: demonstracao
Queremos $e^{-t/k} = 0{,}05$. Aplicando o logaritmo dos dois lados, $-t/k = \ln 0{,}05 = -\ln 20$. Logo $t = k \ln 20$, e $\ln 20 \approx 2{,}996$.
:::

A regra prática é curta: **observe por três vezes o intervalo em que o item deveria ser usado.** Item mensal, três meses. Item ligado ao orçamento anual, três anos. Item de desastre, não espere pelo uso: ensaie. Um simulado de duas horas produz a ocasião que a natureza demoraria uma década para trazer.

::: limite O que o modelo supõe
Ocasiões independentes e com ritmo constante. Na vida real elas vêm em grupo: uma troca de fornecedor puxa outra. O modelo também supõe que o uso foi registrado. Um item consultado por telefone tem zero no papel e está vivo.
:::

## Arquivar errado e guardar errado não custam o mesmo
Falta a outra metade da decisão. Todo item pode ser julgado errado de dois modos: arquivar o que era útil e manter o que não serve. O segundo erro custa horas todo ano. O primeiro custa o que se perde no dia em que o item faltar.

Comece pela crença. Antes de observar, você acha que a chance de o item ser útil é $\pi$. Depois de $t$ anos sem uso, a regra de Bayes atualiza essa chance para:

$$ p = \frac{\pi\, e^{-t/k}}{\pi\, e^{-t/k} + 1 - \pi} $$

Arquive quando a perda esperada, $p \cdot L$, for menor que o custo de manter, $m$. Os números abaixo são inventados, com $\pi = 0{,}2$ e um ano sem uso.

| Item | Uso esperado | $p$ | Perda se faltar, $L$ | $p \cdot L$ | Manter por um ano, $m$ | Decisão |
|---|---|---|---|---|---|---|
| Modelo de processos | todo ano | 8% | 900 horas para refazer | 76 h | 300 h | Arquivar |
| O mesmo, com cópia guardada | todo ano | 8% | 20 horas para reabrir | 2 h | 300 h | Arquivar sem susto |
| Plano de desastre | a cada 5 anos | 17% | 5.000 horas de sistemas parados | 850 h | 16 h | Manter |

A linha do meio é a que muda a conversa. Guardar uma cópia não altera a chance de estar errado. Altera o **preço** do erro, de 900 para 20 horas. Por isso a primeira passada insistiu em arquivar com data em vez de apagar. Quando alguém resistir à limpeza, não discuta a probabilidade. Baixe o preço de voltar atrás.

A linha de baixo mostra o contrário: com um item raro e grave, nem a certeza de 83% de que ele é inútil justifica o corte. O modelo supõe que perdas e horas se somam na mesma unidade. Se do outro lado houver risco à vida, a conta não se aplica, e o item fica.

## Quando todos são responsáveis, a conta empurra para ninguém
Suponha que o padrão de troca de dados tenha um erro e que $n$ pessoas saibam. Se alguém corrigir, todos ganham $b$. Quem corrigir paga um custo $c$, menor que $b$: uma tarde de trabalho e a discussão que vem junto. Se ninguém corrigir, ninguém ganha nada. Andreas Diekmann descreveu esse jogo em 1985 com o nome de **dilema do voluntário** e o ligou à difusão de responsabilidade [@diekmann1985].

Não existe uma jogada que seja sempre a melhor. Se você soubesse que outra pessoa vai corrigir, esperaria. Se soubesse que ninguém vai, corrigiria. O equilíbrio em que todos agem do mesmo jeito é aquele em que cada um corrige com certa probabilidade.

::: teorema Mais responsáveis sem nome, mais chance de ninguém agir
No equilíbrio simétrico em que cada uma das $n \ge 2$ pessoas corrige com a mesma probabilidade $p$, a chance de ninguém corrigir é $(c/b)^{n/(n-1)}$. Ela **cresce** com $n$ e se aproxima de $c/b$.
:::

::: demonstracao
Quem corrige recebe $b - c$. Quem espera recebe $b$ se pelo menos uma das outras $n-1$ pessoas corrigir, o que ocorre com probabilidade $1 - (1-p)^{n-1}$. Cada pessoa só sorteia entre as duas ações se elas renderem o mesmo:
$$ b - c = b\,[1 - (1-p)^{n-1}] \;\Rightarrow\; (1-p)^{n-1} = \frac{c}{b} $$
Então $1 - p = (c/b)^{1/(n-1)}$. A chance de ninguém corrigir é $(1-p)^n = (c/b)^{n/(n-1)}$. O expoente $n/(n-1) = 1 + 1/(n-1)$ diminui quando $n$ aumenta. Como $0 < c/b < 1$, um expoente menor dá um valor maior. No limite, o expoente é 1 e a chance é $c/b$.
:::

Se corrigir custa metade do que rende, a chance de ninguém corrigir é de 25% com duas pessoas, 42% com cinco e 46% com dez. Ampliar a lista de "responsáveis" piora a previsão. Trocar dez responsáveis por **um**, com nome, muda o jogo: essa pessoa já não tem por quem esperar.

::: debate A teoria prevê, e o laboratório discorda em parte
Anita Kopányi-Peuker levou o jogo ao laboratório, na Espanha, com grupos de 3, 15, 39 e cerca de 100 pessoas. Nos grupos de 3, houve voluntário em 67% dos casos com custo baixo e em 41% com custo alto. Nos grupos maiores, **sempre** houve pelo menos um. As pessoas se ofereceram mais do que o equilíbrio prevê, e o tamanho do grupo não teve efeito em uma direção só [@kopanyi2018, p. 1 e 8].

Quem tem razão? No laboratório, o problema é visível, a escolha é uma só e acontece agora. Havia um grupo de 39 e um de cerca de 100 por condição, o que é pouco. Em um repositório, o erro é invisível para a maioria, a tarefa se repete todo ano e não há hora marcada. A leitura da aula: gente boa se oferece para **uma** correção urgente. O que ninguém assume de graça é o cuidado que volta todo mês.
:::

## Contornar a arquitetura pode ser a escolha sensata
A pergunta de entrevista da primeira passada pede que você investigue por que as equipes contornam a área de arquitetura. Um modelo pequeno organiza a investigação. Esperar a resposta custa $W$ dias, e cada dia de atraso custa $d$. Contornar evita a espera e traz um risco $q$ de ser descoberta, com um retrabalho de custo $F$. A equipe racional contorna quando:

$$ d\,W > q\,F $$

| Situação, com números inventados | $d\,W$ | $q\,F$ | O que se espera |
|---|---|---|---|
| Resposta em 2 dias, revisão em todo projeto | 2 mil | 0,9 × 30 mil = 27 mil | Pede parecer |
| Resposta em 30 dias, revisão em todo projeto | 30 mil | 27 mil | Contorna, por pouco |
| Resposta em 30 dias, um projeto revisto em dez | 30 mil | 0,1 × 30 mil = 3 mil | Contorna sem hesitar |

A reação mais comum é subir $F$, com punição, ou $q$, com fiscalização. As duas mexem no lado direito e custam confiança. A alavanca barata está à esquerda: responder em dois dias. Prazo e alçada do fórum são assunto de [aula:board] e de [aula:relogiodecisao].

Há evidência de campo de que a espera pesa. Svyatoslav Kotusev e Sherah Kurnia estudaram um departamento de governo australiano com mais de 14 mil pessoas, onde a relação com a arquitetura ia mal. Em nove entrevistas e na análise dos documentos, encontraram 16 fatores que afastavam as pessoas. Entre os que atuavam nos projetos: a resposta chegava tarde demais, e gerentes tinham motivo para evitar arquitetos se quisessem entregar no prazo. Pesava também a falta de decisão, com análises de todas as opções e nenhuma recomendação [@kotusev2019eng, p. 5-6 e 10].

Do lado de quem contorna, um questionário com 345 pessoas que usam tecnologia no trabalho, na Nigéria, associou o uso de ferramentas não autorizadas primeiro à **sobrecarga** ($\beta = 0{,}225$) e, com efeito bem menor, à falta de acesso às ferramentas oficiais ($\beta = -0{,}087$) [@alaba2025]. É uma fotografia de um momento, com respostas das próprias pessoas, e não prova causa. Sugere que, antes de chamar de indisciplina, convém perguntar quanto trabalho havia na mesa.

No Brasil, Gabriela Mallmann dedicou uma tese de doutorado, na Universidade Federal do Rio Grande do Sul, ao uso de tecnologia não autorizada. Ela observa que os estudos olhavam para a pessoa e que faltava olhar para o **grupo** [@mallmann2020]. A observação combina com o desafio da primeira passada: quando 9 de 12 projetos desviam, você está diante de um costume, e um costume não se corrige com nove advertências individuais.

## De quanto em quanto tempo rever uma regra
"Revisão anual" é o que se escreve por hábito. A medicina, que publica recomendações por escrito e pode matar com uma recomendação velha, mediu quanto elas duram.

Laura Martínez García e colegas pegaram 113 recomendações de quatro guias clínicos do sistema de saúde espanhol e procuraram, na literatura posterior, provas que mudassem cada uma. Depois de quatro anos, 25 precisavam de atualização. A análise de sobrevivência dá a chance de uma recomendação continuar válida: 92% depois de um ano, 85,7% depois de dois, 81,3% depois de três e 77,8% depois de quatro. A conclusão: esperar mais de três anos pode ser demais [@garcia2014]. O trabalho de conferir também foi medido: 43 pessoas e 1.170,9 horas [@garcia2014].

Dois números da mesma pesquisa brigam. Rever cedo custa caro, e rever tarde mantém regra errada em uso. Quando há dois custos que puxam em sentidos opostos, dá para procurar o ponto de equilíbrio.

::: teorema Um intervalo de revisão que equilibra os dois custos
Suponha que uma regra se torne errada ao acaso, com taxa pequena $\lambda$ por ano; que cada revisão custe $R$; e que manter a regra errada custe $h$ por ano até a próxima revisão. Com revisões a cada $T$ anos e $\lambda T$ pequeno, o custo médio anual é aproximadamente $R/T + h\lambda T/2$, e o menor custo ocorre em $T = \sqrt{2R/(h\lambda)}$.
:::

::: demonstracao
Em um ciclo de $T$ anos, a regra quebra com probabilidade próxima de $\lambda T$. Quando quebra, o momento é aproximadamente uniforme no intervalo, e ela fica errada em média por $T/2$. O dano esperado no ciclo é $h \cdot \lambda T \cdot T/2$. Dividindo o custo do ciclo, $R + h\lambda T^2/2$, por $T$, sai $R/T + h\lambda T/2$. A derivada em $T$ é $-R/T^2 + h\lambda/2$, que se anula em $T^2 = 2R/(h\lambda)$. A segunda derivada, $2R/T^3$, é positiva, então é um mínimo.
:::

Use a taxa $\lambda = 0{,}07$ por ano e uma revisão que custa $R = 20$. A conta $2R/\lambda$ dá $40/0{,}07 \approx 571$. Falta dividir pelo dano anual e tirar a raiz.

| Regra | Dano por ano, $h$ | $571/h$ | Rever a cada |
|---|---|---|---|
| Nome de campo | 5 | 114 | 10,7 anos |
| Padrão de troca de dados | 50 | 11,4 | 3,4 anos |
| Regra de acesso a dado de saúde | 500 | 1,14 | 1,1 ano |

A taxa de 0,07 por ano sai dos dados da medicina: com ela, $e^{-0{,}21} \approx 81\%$ das recomendações sobrevivem três anos. Os custos são inventados. O resultado interessante é a forma, e não o número. **Uma regra dez vezes mais perigosa pede revisão três vezes mais frequente**, e não dez, por causa da raiz quadrada. E a revisão anual para todas as regras erra em quase todas: aqui ela só serve para a mais grave e gasta demais com as outras duas. Leia os 10,7 anos como ordem de grandeza, porque ali $\lambda T$ chega a 0,75 e deixa de ser pequeno, como o teorema pede.

::: limite Emprestar números de outra área
Recomendação clínica envelhece porque a ciência anda. Um padrão de dados envelhece porque chega um fornecedor, uma lei ou um volume novo. Não encontramos, nesta busca, um estudo de sobrevivência de padrões de arquitetura. Use 0,07 como ponto de partida e troque pelo seu histórico: quantas regras mudaram de fato nos últimos três anos?
:::

# linhas
## Oito anti-padrões, cada um com a sua frase sensata
A primeira passada mostrou dois. A tabela reúne oito que aparecem com frequência em textos da área e na prática relatada. A organização em colunas é da aula. Leia a segunda coluna com atenção: se a frase não parecer razoável, a descrição está ruim.

| Nome | A frase que parece boa | Por que falha | Sinal que se observa |
|---|---|---|---|
| Catálogo total | "Precisamos saber tudo o que temos" | A coleta não tem pergunta, então não tem fim nem corte | Fichas completas, nenhuma decisão mudou |
| Regra órfã | "Publica já; o responsável a gente define depois" | Ninguém corrige, explica nem aposenta | A dúvida sobre a regra circula sem resposta |
| Torre de marfim | "Os melhores desenham com calma, longe da urgência" | Quem desenha não vê a restrição de quem executa | Projetos evitam o parecer |
| Exceção eterna | "Só desta vez, depois a gente arruma" | A volta não tem data, dono nem verba | Desvios vencidos sem revisão |
| Comitê de carimbo | "Mais olhos, menos risco" | Todos aprovam, ninguém responde | Taxa de aprovação perto de 100% |
| Ferramenta salvadora | "Com a ferramenta certa isso se resolve" | O hábito que deixou a lista morrer continua | Terceira migração do mesmo catálogo |
| Padrão para tudo | "Um jeito só é mais simples" | O custo de cumprir passa do benefício nos casos pequenos | Desvios concentrados nos projetos pequenos |
| Futuro sem ponte | "Primeiro o alvo, o caminho vem depois" | O alvo não diz qual é o primeiro passo na segunda-feira | O desenho de 2030 e o orçamento não se citam |

::: limite O que esta tabela é
Uma síntese de trabalho, e não um resultado de pesquisa. Não encontramos, nesta busca, um estudo que tenha contado a frequência de cada um em uma amostra de organizações. O que existe são catálogos de cheiros em modelos [@salentin2020; @alexanian2025] e estudos de caso sobre dificuldades. Use a tabela para fazer perguntas. Não a use para dar nota a ninguém.
:::

A torre de marfim merece uma linha a mais, porque a expressão virou insulto. Kotusev e Kurnia a descrevem com precisão: arquitetos que existem à parte do resto da organização e produzem arquiteturas idealizadas, distantes dos problemas reais, que acabam na prateleira [@kotusev2019eng, p. 3]. No departamento que eles estudaram, uma equipe anterior de três ou quatro pessoas tinha acabado exatamente assim, e foi desfeita. Só que a equipe nova, que não morava em torre nenhuma, ainda enfrentava a desconfiança deixada pela antiga [@kotusev2019eng, p. 7 e 11]. O anti-padrão deixa herança.

## A função também adoece: o ano de Bia em cinco cenas
Os oito anti-padrões falam de coisas: catálogo, regra, comitê. A própria função de arquitetura tem os seus. O modelo é da autora, com cinco modos de fracassar, e o quadro com as curas está em [aula:arqpapeis]. Aqui eles aparecem como Bia os viveu no primeiro ano, cada um com a sua frase sensata. Ninguém agiu mal em nenhuma das cenas.

**Março: invisível.** Bia mapeia capacidades há três meses. "Mostro quando estiver completo." No corredor, a coordenadora da secretaria pergunta se a área de arquitetura ainda existe. No dia seguinte, Bia publica uma página: os três sistemas que guardam a matrícula, e onde eles discordam. É feia e está incompleta. Recebe duas correções antes do almoço, e é assim que o mapa de capacidades começa a ser usado.

**Maio: bloqueio.** O padrão de troca de dados passa a exigir revisão em todo projeto. "É para garantir qualidade." A biblioteca, com um projeto de três semanas, espera duas. Na vez seguinte, não avisa. Bia vai até lá e pergunta: "qual parte atrasou vocês?". Era o preenchimento de dez páginas. Ela monta um exemplo pronto, que se copia em uma hora.

**Julho: lado escolhido.** A reitoria pede que Bia apresente às faculdades o sistema que ela, a reitoria, já escolheu. "É só uma apresentação." Depois disso, duas faculdades param de chamá-la. Para voltar, Bia escreve os critérios antes da próxima escolha, publica e aplica os mesmos ao projeto da reitoria, que perde pontos em um deles. A nota baixa, dita em voz alta, faz mais pela confiança do que qualquer discurso.

**Setembro: linguagem errada.** Bia avisa o conselho de que há "acoplamento entre cadastros". Todos concordam, e ninguém muda nada. Em outubro ela volta com o mesmo aviso: "Todo semestre, duas pessoas passam três semanas corrigindo matrículas. Com a mudança, isso acaba em março. Sem ela, a próxima correção cai na semana das provas". A pergunta seguinte do conselho é sobre a data.

**Novembro: só reage.** Foram 41 pedidos no mês, todos atendidos. "Estou ajudando todo mundo." Rui pergunta o que aconteceu com o roteiro, e ela não o abre desde agosto. Bia olha a lista: 12 dos 41 eram a mesma dúvida. Ela escreve a resposta uma vez, no lugar em que as pessoas perguntam, e fecha duas manhãs por semana para a própria pauta.

Parte dessas cenas tem eco em pesquisa. Nas 18 entrevistas de Sherah Kurnia e colegas, quem faz arquitetura corporativa citou como obstáculos a fama de quem bloqueia, a dificuldade de achar uma linguagem para falar com a direção e o foco excessivo no lado técnico [@kurnia2020, p. 5588-5589]. A resposta que chega tarde está no estudo australiano que veio antes, na conta de quem contorna. Para o lado escolhido e para a semana só de reação, ficamos com a experiência da autora.

### Propor ou reagir, aparecer ou sumir
Bia desenha um quadro com os meses do ano dela. Ele também é modelo da autora.

| | Pouco visível | Visível |
|---|---|---|
| **Propõe** | Março: boa intenção que ninguém viu | Outubro: referência, com pauta própria |
| **Só reage** | Rui, às dez da noite, consertando a matrícula sem contar a ninguém | Novembro: bombeira competente, cansada e sem roteiro |

O quadro descreve um mês, e não uma pessoa. Bia passou por três quadrantes em um ano. Para subir de reagir a propor, ela procurou o pedido que se repetia e resolveu a causa. Para sair do pouco visível, contou o resultado pela boca de quem usou: "a secretaria fechou a matrícula sem correção".

O canto de Rui pede outra leitura. O trabalho dele existe, segura a universidade, e quase ninguém o reconhece. Isso é problema da organização antes de ser dele. Bia leva o conserto noturno à reunião, com o nome de Rui e as horas, e pergunta duas coisas: por que a falha se repete e quem divide o plantão. A aula [aula:arquetipos] trata desse trabalho que segura tudo e não promove.

Dois limites. Aparecer não é fazer propaganda: é deixar que as pessoas afetadas saibam a tempo de discordar. E há semanas em que reagir é o certo. Na semana da matrícula, a melhor arquiteta da universidade atende o telefone.

## A triagem com cinco perguntas
Duas perguntas bastavam para quatro itens. Para um repositório de verdade, a ordem precisa proteger o que é raro e o que é obrigatório. Cada pergunta abaixo tem uma saída.

1. **Alguma lei, contrato ou auditoria exige este item?** Se sim, ele fica. Anote qual e em que artigo. Depois pergunte se existe um jeito mais barato de cumprir a mesma exigência.
2. **De quanto em quanto tempo ele deveria ser usado?** Compare com o tempo de observação. Se você olhou por menos de três vezes esse intervalo, ainda não sabe. Marque "em observação" ou faça um ensaio.
3. **O que teria sido diferente sem ele?** Peça um exemplo com data. "É importante ter" não conta como exemplo.
4. **Quem sofre se ele estiver errado?** Essa é a candidata natural a responder por ele.
5. **Essa pessoa tem poder para mudar, cortar e aposentar?** Se não tem, dê o poder ou escolha outra.

Aplicada à Campo Novo, a sequência muda um detalhe da primeira passada. O modelo de processos é arquivado, como antes. No catálogo, a segunda pergunta revela algo que a contagem escondia: 80 das 600 aplicações têm contrato ou dado pessoal, e para essas a ocasião de uso é frequente. As outras 520 nunca tiveram a sua ocasião. O corte de 600 para 80 deixa de ser "um número que cabe em duas pessoas" e passa a ter motivo.

## Arquivar tem procedimento
"Arquivar" pode querer dizer três coisas, e a confusão entre elas é o que faz as pessoas resistirem.

- **Retirar da vista.** O item sai da lista principal. Quem procurar, acha.
- **Encerrar.** O item recebe data de fim e motivo. Ninguém o atualiza mais, e a página diz isso no topo.
- **Eliminar.** O conteúdo é apagado. Só faz sentido quando guardar tem custo ou risco próprio, por exemplo dados pessoais.

A Campo Novo encerrou o modelo e não eliminou nada. A frase "nada foi apagado", na primeira passada, resolve metade das objeções.

Para regras, o caso é mais delicado, porque alguém pode depender delas sem que você saiba. O decreto brasileiro de 2019 oferece um procedimento maduro. Tornava **obrigatório** revogar expressamente as normas cuja necessidade ou cujo significado não pudesse ser identificado [@decreto10139, art. 8, III]. Reconheça a força disso: na dúvida, a norma cai, e não fica. Para atos antigos e difíceis de localizar, permitia revogar em bloco tudo o que fosse anterior a certa data, com duas travas: a data não podia passar de 5 de outubro de 1988, e a revogação só valeria depois de pelo menos três meses [@decreto10139, art. 8, § 2º]. O decreto atual conserva a revogação em bloco com as mesmas travas [@decreto12002, art. 66].

Os três meses são a parte genial. Eles transformam uma pergunta impossível, "alguém ainda usa isto?", em uma pergunta que se responde sozinha: "alguém vai reclamar até abril?". Copie o desenho:

1. Anuncie o encerramento com data, motivo e um endereço para objeções.
2. Avise por nome quem consta como usuário nos últimos registros. Aviso geral ninguém lê.
3. Espere um intervalo maior que o ciclo de uso. Regra ligada à matrícula espera uma matrícula.
4. Se surgir uma objeção com caso concreto, a regra volta **com o nome de quem objetou** como primeira candidata a responder por ela.
5. Sem objeção, encerre e guarde a cópia.

O passo 4 é uma sugestão da aula e tem um risco: punir quem avisa. Combine que o nome é um convite, com tempo pago para a tarefa.

## Quem responde: quatro verbos, e raramente a mesma pessoa
"Dar um nome" à regra parece resolver, e pode criar um segundo item de decoração. Desdobre a palavra "dono" em quatro verbos.

| Verbo | O que a pessoa faz | Na Campo Novo |
|---|---|---|
| **Manda** | Pode mudar, suspender e encerrar a regra | Coordenadora da secretaria acadêmica |
| **Explica** | Responde dúvidas em dois dias e registra a resposta | Bia, da arquitetura |
| **Mantém** | Atualiza o texto e os exemplos | Rui, duas horas por mês |
| **Sente** | É avisada de toda mudança e pode vetar a data | Equipes que integram sistemas |

Só o primeiro verbo precisa ser de **uma** pessoa. O teorema do voluntário explica o motivo. O terceiro precisa de horas no calendário, e é aqui que a maioria das organizações trapaceia sem perceber: põe o nome e não tira nada da agenda. Duas horas por mês, doze meses, dão três dias de trabalho por ano. Se a regra não vale três dias por ano, ela não vale a leitura dos noventa que a abriram.

## "Aceito o nome, se o poder vier junto"
A tabela dos quatro verbos parece resolvida no papel. Veja como ela chegou à mesa de Odete, que coordena a secretaria acadêmica da Campo Novo.

**Pró-reitor, quarta-feira:** "Odete, a auditoria chega na segunda e o padrão de troca de dados está sem responsável. Como a secretaria é a mais atingida, pus o seu nome. É só formalidade."

Odete não respondeu "sim" nem "não". Ligou para Bia: "o que acontece se o padrão quebrar a matrícula em fevereiro e o meu nome estiver lá?".

### A culpa viaja junto com a tarefa
Björn Bartling e Urs Fischbacher levaram essa pergunta a um laboratório em Zurique. Uma pessoa podia escolher entre uma divisão justa e uma injusta, ou passar a escolha adiante. Quem saía perdendo podia gastar pontos para punir. Quando a primeira pessoa escolhia a divisão injusta, recebia em média 4,27 pontos de punição. Quando passava a escolha e a segunda fazia o mesmo, a primeira recebia 1,31, e a segunda, 3,96 [@bartling2011, p. 10 da versão preliminar]. O resultado para quem perdia era idêntico. Mudou o rosto.

Leia também o contrário do que se teme. A primeira pessoa não saiu limpa, e em outra versão do jogo a punição da segunda caiu para 2,85, quando a primeira só podia ser justa ou passar adiante [@bartling2011, p. 27 da versão preliminar]. São estudantes e pontos, em uma rodada só. Lemos o desenho e os resultados, e não as provas. Ninguém ali tinha um colega para reencontrar no corredor.

Para uma regra órfã, a leitura é da aula: um nome posto às pressas pode servir mais a quem o põe do que à regra.

### O que cada um tenta proteger
O pró-reitor não prepara uma armadilha. Ele tem quatro dias, uma auditoria e um campo vazio, e Odete é mesmo quem mais sofre quando o padrão falha. Fábio, diretor de tecnologia, foi contra: "uma regra técnica na mão de quem não programa?". O medo dele é concreto, porque é a equipe dele que será acordada se alguém mudar um formato sem entender. Odete quer que a matrícula funcione, e já viu dois colegas responderem por coisas que não podiam mudar.

Bia, que ganharia com o campo preenchido, foi quem sugeriu que Odete pusesse condições. As duas escreveram a resposta juntas:

"Aceito mandar nesta regra, se quatro coisas estiverem escritas. **Um:** posso suspendê-la, inclusive na semana da matrícula. **Dois:** mudança de formato só sai com o parecer técnico da equipe do Fábio, em cinco dias, e a decisão final é minha. **Três:** Rui tem duas horas por mês para o texto, tiradas de outra tarefa, que vocês dizem qual é. **Quatro:** o que aconteceu antes de hoje fica registrado como anterior."

### A escolha do pró-reitor
Ele podia recusar as condições e escrever o próprio nome no campo, por um mês. É uma saída decente, que diz a verdade sobre quem responde hoje. Podia insistir na formalidade, e teria um campo cheio e uma regra tão órfã quanto antes. Aceitou as condições, com uma mudança: suspender na semana da matrícula exige avisar a ele e a Fábio na mesma hora.

**O preço.** A auditoria encontrou "responsável nomeada há três dias, termos em revisão", e anotou. Fábio perdeu o veto que nunca esteve escrito e passou a ter um prazo. A outra tarefa de Rui, a revisão do glossário, parou, e alguém vai reclamar em abril. E Odete passou a responder de verdade: se suspender a regra na hora errada, já não poderá dizer que ninguém a ouviu.

::: exercicio Aceito, se
Pediram que você respondesse por algo que hoje ninguém cuida: um cadastro, uma norma, um serviço antigo. Escreva a sua resposta com até quatro condições. Cada uma deve dizer o que você poderá fazer, com que horas, ou o que não cai sobre você. Depois marque a condição de que abriria mão primeiro.
:::

::: solucao
Um exemplo, para um cadastro de fornecedores: "Aceito, se eu puder bloquear um registro sem dono; se vierem quatro horas por mês, saindo da conciliação de notas; se as duplicidades anteriores a hoje forem contadas à parte; e se a revisão for em seis meses, com direito de devolver." A primeira a ceder: a contagem à parte. O número antigo incomoda, e dá para viver com ele. Sem o poder de bloquear, o nome não serve para nada.

**Correção, de 0 a 5.** Há uma condição de poder, com verbo concreto (1). Há uma de tempo, e ela diz de onde o tempo sai (1). Separa o passado do que começa hoje (1). Alguma condição protege a preocupação de outra pessoa (1). Escolhe do que abrir mão, com motivo (1).
:::

**Um degrau acima.** Uma principal, antes de sugerir um nome, pergunta "o que esta pessoa poderá fazer na terça-feira que não pode hoje?". Se a resposta for "nada", ela não sugere. O pró-reitor tem uma leitura mais dura à disposição. O padrão perdeu o responsável na reorganização que ele mesmo assinou, dois anos antes, e ninguém lhe perguntou que regras ficariam para trás. A auditoria foi a primeira a perguntar. Um campo vazio que só a auditoria enxerga diz que a direção não abre aquela página. Pôr um nome nela em quatro dias esconde isso. Pôr na própria agenda, uma vez por semestre, a lista do que está sem dono, mostra.

## Como uma regra fica órfã
Quase ninguém publica uma regra sem responsável de propósito. O posto fica vago em quatro momentos, e todos têm data conhecida. A lista é da aula, e serve para agir antes.

- **A reorganização.** O setor muda de nome, e a página continua citando o antigo. É o caso que o decreto brasileiro previu com os seus três degraus.
- **O fim do projeto.** O padrão nasceu em um projeto, com equipe e verba. O projeto entrega, a equipe se desfaz, e a regra fica.
- **A saída da pessoa.** Ela era a única que sabia por que o limite é 48 horas, e não 24. O nome some da ficha, ou pior, continua lá.
- **A autoria coletiva.** "Grupo de trabalho" assina. O grupo se reúne pela última vez no dia em que publica.

Cada momento pede uma linha em um processo que **já existe**: o formulário de reorganização pergunta que regras vão junto; o encerramento de projeto só fecha com um destinatário para cada padrão; a conversa de saída inclui "que regra você explica hoje?". Nenhum desses passos precisa de ferramenta. Todos custam minutos, porque a pergunta chega enquanto ainda há alguém para responder.

## O desvio também precisa de dono, data e caminho de volta
Um padrão sem nenhuma exceção é duro demais ou é ignorado em silêncio. O desvio registrado é um instrumento bom: ele permite que um projeto siga e deixa uma dívida anotada. A diferença entre a exceção saudável e a eterna está em três campos.

| Campo | Desvio saudável | Exceção eterna |
|---|---|---|
| Motivo | "O fornecedor só entrega a versão nova em agosto" | "Por prazo" |
| Vencimento | 30 de setembro, com quem reavalia | Em branco |
| Caminho de volta | Três passos e a verba | "Arrumar depois" |

Parece pouco, e a próxima parte traz uma agência federal com processo escrito e equipe dedicada em que nenhum dos desvios examinados tinha o terceiro campo.

## Nove em doze: quando a exceção é a regra
O desafio da primeira passada usa a metade como corte: acima dela, reveja o padrão. O corte é uma convenção. Com 12 projetos por ano, o acaso pesa, e vale saber quanto. Suponha que cada projeto desvie com a mesma chance desconhecida $\theta$ e que, antes de olhar, todos os valores de $\theta$ pareçam igualmente possíveis. Depois de ver $k$ desvios em 12, a teoria de Bayes dá a chance de $\theta$ passar da metade.

| Ano | Desvios | Fração vista | Chance de a maioria estar mesmo desviando |
|---|---|---|---|
| 2024 | 1 de 12 | 8% | 0,2% |
| 2025 | 4 de 12 | 33% | 13% |
| 2026 | 9 de 12 | 75% | 95% |

Em 2026 a conclusão é firme mesmo com a amostra pequena. O número que ensina mais está no meio: em 2025, com um terço de desvios, já havia 13% de chance de a maioria estar fora. Um corte fixo em 50% diria "trate o caso" e seguiria em frente. **A subida de 1 para 4 merecia uma conversa um ano antes.**

```svg alt="Três faixas, de 2024 a 2026, com 12 quadrados cada. Estão marcados 1, depois 4, depois 9; ao lado, as chances 0,2 por cento, 13 por cento e 95 por cento" legenda="Cada quadrado é um projeto; os marcados com X desviaram. À direita, a chance de a maioria estar mesmo desviando, pelo modelo da aula."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="12" y="70" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">2024</text><rect x="60" y="55" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M64 60l9 9M73 60l-9 9" stroke="#fff" stroke-width="2"/><rect x="81" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="102" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="123" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="144" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="165" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="186" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="207" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="228" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="249" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="270" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="291" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="388" y="71" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">0,2%</text><text x="12" y="126" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">2025</text><rect x="60" y="111" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M64 116l9 9M73 116l-9 9" stroke="#fff" stroke-width="2"/><rect x="81" y="111" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M85 116l9 9M94 116l-9 9" stroke="#fff" stroke-width="2"/><rect x="102" y="111" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M106 116l9 9M115 116l-9 9" stroke="#fff" stroke-width="2"/><rect x="123" y="111" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M127 116l9 9M136 116l-9 9" stroke="#fff" stroke-width="2"/><rect x="144" y="111" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="165" y="111" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="186" y="111" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="207" y="111" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="228" y="111" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="249" y="111" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="270" y="111" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="291" y="111" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="388" y="127" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">13%</text><text x="12" y="182" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">2026</text><rect x="60" y="167" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M64 172l9 9M73 172l-9 9" stroke="#fff" stroke-width="2"/><rect x="81" y="167" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M85 172l9 9M94 172l-9 9" stroke="#fff" stroke-width="2"/><rect x="102" y="167" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M106 172l9 9M115 172l-9 9" stroke="#fff" stroke-width="2"/><rect x="123" y="167" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M127 172l9 9M136 172l-9 9" stroke="#fff" stroke-width="2"/><rect x="144" y="167" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M148 172l9 9M157 172l-9 9" stroke="#fff" stroke-width="2"/><rect x="165" y="167" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M169 172l9 9M178 172l-9 9" stroke="#fff" stroke-width="2"/><rect x="186" y="167" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M190 172l9 9M199 172l-9 9" stroke="#fff" stroke-width="2"/><rect x="207" y="167" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M211 172l9 9M220 172l-9 9" stroke="#fff" stroke-width="2"/><rect x="228" y="167" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M232 172l9 9M241 172l-9 9" stroke="#fff" stroke-width="2"/><rect x="249" y="167" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="270" y="167" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="291" y="167" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="388" y="183" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">95%</text><text x="186" y="30" font-size="15" text-anchor="middle" fill="#a9b7c6">12 projetos por ano</text><text x="388" y="30" font-size="15" text-anchor="end" fill="#facc15">maioria?</text><text x="200" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">O aviso já estava em 2025.</text></svg>
```

A conta diz que o padrão perdeu a maioria. Ela não diz o motivo, e há três bem diferentes.

- **A regra é ruim.** O meio não leva ao fim. Reescreva ou encerre.
- **A regra é boa e difícil.** Falta exemplo pronto, biblioteca, tempo. Invista no apoio, e não na cobrança.
- **A regra é desconhecida.** Ninguém leu. Pergunte a três equipes o que ela diz.

Para separar, leia os nove motivos registrados. Se eles se repetem, a regra está errada para um tipo de projeto. Se cada um é diferente, falta apoio. Se não há motivos registrados, você achou uma quarta doença.

## A medicina já estudou a regra que quase todos contornam
Existe um lugar em que regras são emitidas aos milhares e cada desvio fica gravado: o sistema de prescrição eletrônica dos hospitais. Quando a combinação de remédios é arriscada, aparece um alerta. A pessoa que prescreve segue o aviso ou passa por cima.

Heleen van der Sijs e colegas revisaram 17 trabalhos. Fora os alertas de superdosagem grave, os avisos eram ignorados em **49% a 96%** das vezes. A conclusão surpreende: passar por cima muitas vezes estava certo, porque o alerta não servia para aquela paciente. As autoras recomendam atacar as condições que produzem o erro, como a pouca precisão dos avisos e a interrupção desnecessária, em vez de cobrar obediência [@sijs2006].

Na tese de doutorado que saiu desse trabalho, em Roterdã, a cadeia fica mais clara. Avisos demais gastam atenção. A atenção gasta faz a pessoa ignorar também o aviso importante [@sijs2009, p. 195]. Ela testou dois remédios que pareciam naturais, e os dois deram trabalho.

- **Desligar os inúteis.** Quem prescreve não concordou sobre quais eram. Um quarto preferia não desligar nenhum para o hospital inteiro, em parte por medo de que colegas menos experientes errassem [@sijs2009, p. 198-199].
- **Explicar melhor.** Mostrar a gravidade no alto do aviso **aumentou** a parte dos ignorados, de 10,8% para 12,8% dos pedidos [@sijs2009, p. 199].

Três lições atravessam bem para padrões de arquitetura, por analogia e não por prova. Uma regra ignorada por quase todos pode estar certa no conteúdo e errada no **alvo**. Regra inútil não é inofensiva, porque ensina a ignorar as outras. E o remédio precisa ser testado, porque "comunicar melhor" pode piorar.

# quebre
## Dez anos, 379 milhões de dólares e a pergunta que faltava
O painel que aprova tudo tem um caso real em escala difícil de imaginar. O Departamento de Defesa dos Estados Unidos mantém uma arquitetura corporativa para os seus sistemas de negócio, por exigência de lei. Em 2013, o órgão de auditoria do Congresso, o GAO, registrou que o departamento tinha gastado mais de dez anos e pelo menos 379 milhões de dólares com ela. A capacidade de usá-la para guiar e limitar investimentos continuava restrita [@gao2013].

Em 2015, o GAO fez o que o painel da Campo Novo não fazia: perguntou a quem deveria usar. Os 24 gestores de portfólio dos departamentos militares responderam, todos eles. A lei definia o que a arquitetura deveria alcançar, e a pesquisa perguntou se ela era eficaz em cada ponto [@gao2015, p. 17-18].

| O que a lei esperava da arquitetura | Diziam que é eficaz |
|---|---|
| Permitir o cumprimento das leis aplicáveis | 50% |
| Guiar a implantação de sistemas interoperáveis | 38% |
| Produzir informação financeira confiável e no prazo para a gestão | 25% |
| Integrar orçamento, contabilidade e programas | 21% |
| **Limitar** a implantação de sistemas | 13% |

```svg alt="Cinco barras horizontais: cumprir as leis, 50 por cento; guiar sistemas, 38; informar a gestão, 25; integrar, 21; limitar sistemas, 13" legenda="Cada barra é a parte dos 24 gestores que considerou a arquitetura eficaz naquele objetivo. A mais longa é cumprir a lei. A mais curta é dizer não a um sistema, que é a decisão mais difícil. Dados: GAO, 2015, tabela 4."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="12" y="27" font-size="15" text-anchor="start" fill="#e6edf3">Cumprir as leis</text><rect x="12" y="33" width="320" height="18" rx="4" fill="#1d2733"/><rect x="12" y="33" width="160.0" height="18" rx="4" fill="#6aaeff"/><text x="386" y="48" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">50%</text><text x="12" y="75" font-size="15" text-anchor="start" fill="#e6edf3">Guiar sistemas interoperáveis</text><rect x="12" y="81" width="320" height="18" rx="4" fill="#1d2733"/><rect x="12" y="81" width="121.60000000000001" height="18" rx="4" fill="#6aaeff"/><text x="386" y="96" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">38%</text><text x="12" y="123" font-size="15" text-anchor="start" fill="#e6edf3">Informar a gestão a tempo</text><rect x="12" y="129" width="320" height="18" rx="4" fill="#1d2733"/><rect x="12" y="129" width="80.0" height="18" rx="4" fill="#6aaeff"/><text x="386" y="144" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">25%</text><text x="12" y="171" font-size="15" text-anchor="start" fill="#e6edf3">Integrar orçamento e programas</text><rect x="12" y="177" width="320" height="18" rx="4" fill="#1d2733"/><rect x="12" y="177" width="67.2" height="18" rx="4" fill="#6aaeff"/><text x="386" y="192" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">21%</text><text x="12" y="219" font-size="15" text-anchor="start" fill="#e6edf3">Limitar sistemas</text><rect x="12" y="225" width="320" height="18" rx="4" fill="#1d2733"/><rect x="12" y="225" width="41.6" height="18" rx="4" fill="#fb8b8b"/><text x="386" y="240" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">13%</text><path d="M172 31v22" stroke="#facc15" stroke-width="2.5"/><path d="M172 79v22" stroke="#facc15" stroke-width="2.5"/><path d="M172 127v22" stroke="#facc15" stroke-width="2.5"/><path d="M172 175v22" stroke="#facc15" stroke-width="2.5"/><path d="M172 223v22" stroke="#facc15" stroke-width="2.5"/><text x="172" y="268" font-size="15" text-anchor="middle" fill="#facc15">metade</text><text x="200" y="290" font-size="15" text-anchor="middle" fill="#a9b7c6">parte dos 24 gestores que diz: é eficaz</text></svg>
```

Leia a tabela de cima para baixo. O item ajudava mais a **cumprir** que a **decidir**. É o desacoplamento entre meio e fim que Bromley e Powell descrevem, medido por dentro. Um gestor comentou que a arquitetura era um esforço isolado, que não puxava a gestão do portfólio. Outro, que ela era grande demais para examinar e não se ligava às atividades do resto do ano [@gao2015, p. 18].

O caso tem um lado que os críticos costumam omitir. Dois gestores deram exemplos de ganho: 10 milhões de dólares por ano com um sistema único de moradia militar e 11,5 milhões com a aposentadoria de 48 sistemas. Pelo menos duas propostas de sistemas novos foram barradas, em parte porque a revisão de arquitetura mostrou que a função já existia [@gao2015, p. 19]. Havia uso instrumental de verdade. Ele era pequeno diante do custo.

O que atrapalhava mais? Os três primeiros lugares foram a ferramenta de verificação difícil de usar (79%), as mudanças frequentes na própria arquitetura (75%) e a falta de treinamento e de gente qualificada (71% cada) [@gao2015, p. 19-20]. Nenhum deles é "conteúdo incompleto".

E depois? O GAO acompanha a recomendação em público. Em agosto de 2026, onze anos mais tarde, ela seguia aberta e atendida em parte. Em abril daquele ano o departamento publicou um guia para desenvolver, manter e aplicar a arquitetura, que incorporou resultados da pesquisa, sem mostrar ainda como e quando as melhorias seriam feitas ([página de acompanhamento](https://www.gao.gov/products/gao-15-627)).

::: limite O que este caso prova
São 24 pessoas, todas as que ocupavam a função, então não há erro de amostra. Há opinião: "eficaz" é a palavra delas, e não uma medida de resultado. A organização é militar, enorme e regida por lei própria. Não sabemos o que teria acontecido sem a arquitetura. O caso mostra que uma auditoria consegue perguntar por uso e que a resposta pode surpreender depois de dez anos de fichas.
:::

## Um processo completo, e nenhum caminho de volta
Este caso vem da agência de fronteiras do Canadá e trata dos desvios. A auditoria interna, publicada em 2019, encontrou coisas que muita organização invejaria: política escrita, equipe própria de conformidade, registro de desvios, validade de um ano. Entre setembro de 2017 e março de 2019, a equipe examinou 481 entregas [@cbsa2019, § 37-41].

Havia 91 desvios ativos. A auditoria sorteou 20 e foi atrás de cada um [@cbsa2019, § 43-46].

- Dos 20, 12 tinham aprovação registrada. Seis estavam vencidos, e de dois não se achou decisão nenhuma.
- Dez tinham mais de um ano e deveriam ter sido reavaliados. **Um** foi.
- **Nenhum** dos 20 tinha o plano que levaria a solução de volta ao padrão, embora o método da casa exigisse um.

Um detalhe do relatório explica mais que os números. Os desvios eram examinados como parte da liberação das entregas. A auditoria aponta o risco: perdem importância e deixam de ser contestados, para não atrasar a entrega marcada [@cbsa2019, § 47]. A pessoa certa, na reunião errada, decide errado.

O mesmo relatório traz a revisão anual que não aconteceu. Os princípios de arquitetura tinham sido aprovados em 2017, com revisão prevista para todo ano. Não havia sinal de nenhuma [@cbsa2019, § 55]. Data escrita na página não chama ninguém. É preciso que a reunião exista no calendário de alguém.

Honestidade com a agência: ao ser avisada, ela mandou 38 desvios vencidos ou não aprovados para análise, e todos menos um foram resolvidos ainda durante a auditoria [@cbsa2019, § 45]. O conserto era rápido. Faltava quem olhasse.

## O Brasil mandou revogar o que ninguém entende
O decreto de 2019 deu prazo a todos os órgãos federais. Cada um deveria publicar a lista completa de seus atos em vigor e, depois, os resultados da revisão por etapas [@decreto10139, art. 12 e 14]. O primeiro passo já é difícil: antes de rever, é preciso saber o que existe.

O IBGE publicou a tabela de uma das etapas. Foram examinados 58 atos: 26 ordens de serviço, 22 memorandos circulares e 10 normas de serviço. Foram revogados **58**. Restaram em vigor 2, já consolidados [@ibgeatos].

É uma etapa complementar, e por isso o resultado não descreve o conjunto das normas do instituto. Ela ilustra outra coisa: existem gavetas em que tudo pode sair, e ninguém descobre isso enquanto não houver obrigação de abrir. Procuramos um balanço nacional, com o total de atos examinados e revogados, e não o encontramos nesta busca. Seria a medida mais interessante, porque o decreto foi, na prática, uma limpeza em escala nacional.

A adoção de padrões conta a outra metade. Laura Macedo e Simone Dufloth revisaram 18 trabalhos acadêmicos brasileiros sobre interoperabilidade no serviço público, desde a criação do padrão federal, a e-PING. As contribuições se concentram nas **barreiras** à adoção, ligadas a normas, tecnologias, estruturas, comportamentos enraizados e operação [@macedo2025, p. 83 e 94]. Publicar a regra foi a parte rápida.

## Regras se acumulam mais depressa que gente para cuidar delas
Há uma força de fundo por trás de todos esses casos. Xavier Fernández-i-Marín e colegas acompanharam 21 países ricos por mais de 40 anos, em política social e ambiental. Governos criam mais políticas do que conseguem aplicar, e a distância entre a carga e a capacidade varia de um país para outro [@fernandez2023, p. 1240].

O que explica a variação interessa a qualquer arquiteta. A distância é menor onde quem **escreve** a regra participa da aplicação dela e onde quem **aplica** consegue levar as suas dificuldades até quem escreve [@fernandez2023, p. 1240]. São dois canais, um em cada sentido. A torre de marfim corta os dois.

O estudo é sobre Estados, com décadas de dados, e a passagem para uma universidade é desta aula. Ela sugere um teste barato antes de publicar qualquer padrão: quem o escreveu vai aplicá-lo em **um** projeto, até o fim, antes que ele valha para os outros. E sugere um limite: se a equipe consegue cuidar de quinze regras, a décima sexta entra quando uma sair.

## Dar dono melhora mesmo?
A primeira passada recomenda um nome. É hora de perguntar que evidência sustenta isso. O lugar em que a pergunta foi mais medida é o desenvolvimento de programas, onde o registro mostra quem mexeu em quê.

| Estudo | O que examinou | Resultado |
|---|---|---|
| Bird e outros (2011), citado por Greiler | Programas do Windows | Sem dono claro, mais propensão a falhas [@greiler2015] |
| Foucault e outros, citado por Greiler | Projetos de código aberto | Resultados que põem a relação em dúvida [@greiler2015] |
| Greiler e outros (2015) | Quatro produtos da Microsoft | Confirma a relação encontrada em 2011 [@greiler2015] |
| Koana e outros (2024) | Nove projetos de uma empresa de saúde digital | Nenhuma relação forte entre colaboradores ocasionais e falhas [@koana2024, p. 1] |

A mesma equipe de 2024 revisou 79 artigos e achou que só três ofereciam código e dados para repetição [@koana2024, p. 1].

O que dá para concluir? Que a relação apareceu dentro de uma empresa e não se repetiu com clareza fora dela. Que é correlação: módulos difíceis atraem mais gente **e** mais falhas. E que ninguém mediu isso com regras de arquitetura, que não têm histórico de alterações tão limpo.

A recomendação desta aula se apoia em outra base, mais modesta. Sem uma pessoa com poder, certas ações **não têm como** acontecer: decidir a exceção, encerrar a regra, mudar o texto. É um argumento de possibilidade. Um dono não garante uma regra boa. A falta dele garante que a ruim fica.

## Os cheiros fazem mal? A resposta demorou e veio dividida
Se um catálogo de anti-padrões serve para algo, os itens nele deveriam prever problemas. A engenharia de software testou isso com os cheiros de código, e o resultado aconselha humildade.

Dag Sjøberg e colegas contrataram seis desenvolvedores para manter quatro sistemas equivalentes e mediram o esforço em cada arquivo. Depois de descontar o tamanho do arquivo e o número de mudanças, **nenhum** dos 12 cheiros examinados esteve ligado a mais esforço [@sjoberg2013]. Zéphyrin Soh e colegas voltaram aos mesmos dados com outra hipótese: o esforço total esconde atividades diferentes. Separando leitura, edição, busca e navegação, os efeitos apareceram em algumas delas [@soh2016, p. 1].

São seis pessoas e quatro sistemas, e a segunda análise usa o mesmo conjunto da primeira. A lição de método vale mais que o placar: um cheiro pode ser verdadeiro e **pequeno**, ou pesar só em um tipo de tarefa. Para anti-padrões de arquitetura corporativa, não encontramos nem a primeira rodada desse debate.

Há um achado vizinho que reforça o cuidado. Tony Hope, Eng Chew e Rajeev Sharma compararam programas de arquitetura que deram certo com programas que fracassaram, em estudo de casos. Três fatores de sucesso ligados às ferramentas não separavam os dois grupos. Três ligados ao modo de implantar separavam. A conclusão deles: pesa mais **como** se pratica do que **o que** se pratica [@hope2017]. Um catálogo de anti-padrões que só olhe para artefatos procura no lugar errado.

## A palavra "anti-padrão" também fere
Chamar o trabalho de alguém de anti-padrão encerra a conversa. O nome tem ar de ciência, e quem o usa costuma ter mais poder na sala. Três danos aparecem com frequência, e esta seção é argumento da aula.

**Apaga o motivo.** O modelo de processos foi pedido por uma direção que já saiu. Rui atendeu. Dois anos depois, o item vira exemplo de desperdício em um slide, e o nome dele está na ficha. A direção não está.

**Pune o registro.** Quem documentou 700 horas aparece no quadro das horas perdidas. Quem gastou 700 horas em reuniões sem ata não aparece. Se a limpeza premiar o silêncio, no ano que vem ninguém anota nada.

**Confunde sinal com sentença.** Um cheiro pede investigação. Dizer "isto é um anti-padrão" soa como conclusão.

A regra que ninguém segue cria um dano ainda mais sério, e o direito penal o estudou. Joel Johnson descreve leis que são violadas à vista de todos e quase nunca aplicadas, e mostra que a permanência delas tem efeitos amplos e nocivos, entre eles o estigma e o uso com **pretexto**: a lei esquecida é lembrada contra quem já se queria atingir [@johnson2022, p. 98-100]. A escala é outra, e a forma é a mesma. Um padrão que 9 de 12 projetos ignoram ainda pode ser citado para barrar o décimo terceiro. Enquanto ele existir no papel, quem o guarda decide sozinho contra quem vale.

É por isso que encerrar uma regra morta é também uma questão de justiça, e não só de arrumação.

::: debate Medir pelo uso ou pelo sentido?
**A favor de contar decisões.** É a pergunta mais difícil de enganar com esforço. O caso americano mostra uma década de investimento sem que ela fosse feita aos usuários de modo sistemático.

**A favor de olhar além.** Weiss mostrou que "usar" tem vários sentidos [@weiss1979], e Feldman e March, que o valor simbólico existe [@feldman1981]. Uma régua só de decisões mata o diagrama que ensina gente nova.

**Onde cada um tem razão.** Para decidir **em que gastar horas**, conte decisões e pergunte o que teria sido diferente. Para decidir **o que apagar**, ouça quem aprende com o item. A Campo Novo separou as duas coisas: parou de gastar horas no modelo e guardou o modelo.
:::

# agora
## Um roteiro de duas semanas
Serve para um repositório de até cem itens e duas pessoas. Os tempos são sugestão da aula.

1. **Segunda-feira, uma hora.** Liste os itens com quatro colunas: nome, para que decisão, quem pode mudar, último exemplo de uso com data. Preencha o que souber de cabeça. As lacunas são o resultado do primeiro dia.
2. **Terça e quarta.** Converse 15 minutos com cinco pessoas que abriram algum item. Pergunte: "o que você fez depois?".
3. **Quinta.** Aplique as cinco perguntas da triagem. Separe em quatro grupos: vivo, em observação, precisa de alguém, a encerrar.
4. **Sexta.** Leve à reunião **três** itens a encerrar e **uma** regra a adotar. Mais que isso não cabe em uma conversa.
5. **Segunda semana.** Publique o aviso de encerramento com data. Marque no calendário de quem responde a primeira revisão da regra adotada, com o intervalo calculado pelo dano, e não pelo hábito.

O modelo de aviso abaixo está preenchido com o caso fictício.

| Campo | Texto |
|---|---|
| O que será encerrado | Modelo de todos os processos, versão de 2024 |
| Motivo | Nenhum uso registrado em 24 meses; a direção que o pediu já não existe |
| O que acontece | Deixa de ser atualizado. Continua legível no arquivo, com esta página no topo |
| Quando | 1º de abril, depois da matrícula do primeiro semestre |
| Como objetar | Escreva para Bia até 20 de março e conte um caso em que você precisou dele |
| O que aprendemos | O capítulo de matrícula ajudou na troca do sistema; foi copiado para o guia da secretaria |
| Agradecimento | A quem deu entrevistas e a quem escreveu as 240 fichas |

A penúltima linha é a mais importante. Ela obriga a procurar o que presta antes de fechar.

::: exercicio 1. Qual elo quebrou?
Diga se a ligação rompida é entre a regra e a prática, ou entre a prática e o fim. (a) Todas as equipes preenchem um formulário de risco com "não se aplica" em todos os campos. (b) O padrão pede cópia de segurança diária, e metade dos sistemas faz semanal. (c) Todo projeto desenha o diagrama obrigatório depois de pronto, para a aprovação.
:::

::: solucao
(a) As duas, e a segunda manda. O formulário é entregue, então a regra é cumprida na forma, e não ajuda a ver risco nenhum. Cobrar preenchimento "sério" sem mostrar quem lê o resultado produz textos mais longos e igualmente vazios.

(b) Entre a regra e a prática. O fim é claro, e a cópia diária leva a ele. Aqui faz sentido perguntar o que impede e cobrar.

(c) Entre a prática e o fim. O diagrama existe para ajudar a decidir, e chega depois da decisão. Ou ele muda de momento, ou muda de finalidade: pode ser um bom registro para quem vai manter o sistema, e então o critério de qualidade é outro.
:::

::: exercicio 2. Quanto tempo observar
Um plano de troca de fornecedor de pagamentos é usado, em média, uma vez a cada quatro anos. Ele está há dois anos sem uso. Qual é a chance de isso acontecer com um plano útil? Quanto seria preciso esperar para errar só 5% das vezes? O que você faria?
:::

::: solucao
$e^{-2/4} = e^{-0{,}5} \approx 0{,}61$. Em 61% dos casos, um plano útil estaria exatamente assim. A janela de 5% é $4 \times \ln 20 \approx 12$ anos, tempo que ninguém vai esperar.

A resposta é trocar espera por ensaio. Reúna as pessoas por duas horas, finja que o fornecedor avisou que sai em 90 dias e siga o plano passo a passo. Você descobrirá em uma tarde se ele presta, e provavelmente que o telefone do contato mudou.
:::

::: exercicio 3. Dez responsáveis
Uma regra de acesso tem dez "corresponsáveis". Corrigi-la custa 8 unidades de esforço e rende 10 a cada um. Pelo modelo do voluntário, qual é a chance de ninguém corrigir? E com três? Qual é a crítica mais forte a usar esse número em uma reunião?
:::

::: solucao
$c/b = 0{,}8$. Com dez: $0{,}8^{10/9} \approx 0{,}78$. Com três: $0{,}8^{3/2} \approx 0{,}72$. Reduzir de dez para três quase não ajuda. Nomear uma pessoa é outra categoria de mudança, porque desfaz a espera.

A crítica: o experimento de laboratório com grupos de 15 ou mais sempre teve voluntário, ao contrário do previsto. O número serve para explicar **por que** a lista longa é frágil, e não para prever a sua organização.
:::

::: exercicio 4. Doze projetos, dois tipos
Em 2026, dos 12 projetos, 7 eram pequenos e 5 grandes. Os 9 desvios se dividem assim: 7 pequenos e 2 grandes. O que muda no diagnóstico? Escreva a decisão.
:::

::: solucao
Todos os pequenos desviaram, e 2 dos 5 grandes. "O padrão está velho" deixa de ser a melhor explicação. A hipótese forte é que o custo de cumprir não cabe em projeto pequeno: controle fora de proporção, a terceira condição da regra eficaz.

Decisão possível: criar uma versão curta para projetos de até três semanas, com uma página e um exemplo pronto; manter a completa para os grandes; tratar os dois desvios grandes caso a caso; rever em um ano, vendo se os pequenos passaram a cumprir a versão curta. Atenção ao limite: 2 em 5 é pouco para afirmar que o padrão vai bem entre os grandes.
:::

::: exercicio 5. Leia o estudo como parecerista
Uma consultoria afirma: "organizações com catálogo completo de aplicações tomam decisões 30% melhores". A base são 60 respostas de gerentes de arquitetura, que deram nota à completude do próprio catálogo e à qualidade das decisões da empresa. Liste quatro problemas e diga que estudo convenceria você.
:::

::: solucao
1. **A mesma pessoa mede as duas coisas.** Quem está satisfeito dá nota alta às duas. A pesquisa sobre burocracia inútil recebeu a mesma crítica por relacionar percepções entre si.
2. **Quem responde tem interesse.** A pergunta avalia o trabalho de quem responde.
3. **Direção.** Empresas organizadas podem ter bons catálogos **e** boas decisões, sem que um cause o outro.
4. **"30% melhores" sem unidade.** Melhor em quê, medido como?

Um estudo convincente: duas dezenas de áreas com catálogos parecidos; metade, por sorteio, reduz o catálogo ao que tem contrato ou dado pessoal; depois de um ano, pessoas de fora, sem saber o grupo, contam decisões que citam o catálogo, tempo até achar um responsável em um incidente simulado e horas gastas em manutenção.
:::

## Questão de qualificação: a limpeza do hospital
::: exercicio 6. Decida e defenda
O Hospital Vale Azul é fictício. Uma diretora nova pede "limpar a arquitetura em 60 dias". O levantamento:

| Item | Leituras em 12 meses | Quem consta | Decisões citadas | Observação |
|---|---|---|---|---|
| Padrão de identificação do paciente | 310 | "Comitê", 11 pessoas | 14 | 6 de 20 projetos desviaram, nenhum desvio com data de fim |
| Plano de queda total de energia | 0 | Ninguém | 0 | Escrito há 4 anos, nunca ensaiado |
| Catálogo de 900 equipamentos conectados | 25 | Um técnico que se aposenta em março | 2 | Exigido por contrato com a seguradora |
| Mapa de jornadas do paciente | 5 | Uma analista | 0 | Enfermagem usa uma foto dele no treinamento |
| Norma de 2016 sobre uso de fax | 0 | Setor extinto | 0 | Citada mês passado para reprovar um projeto |

Escreva a recomendação para os cinco itens, o que fazer nos primeiros 60 dias, o que **não** fazer e que informação mudaria a sua ideia.
:::

::: solucao Uma resposta defensável, comentada
**Norma do fax: encerrar já.** É a mais inofensiva na aparência e a única que causou dano recente. O setor acabou, então decide quem tem competência sobre o assunto, provavelmente a direção de operações. Antes, ler o caso do mês passado: se a norma escondia uma preocupação legítima, por exemplo sigilo, a preocupação ganha um texto novo.

**Plano de energia: não arquivar.** Zero em um ano, para um evento de vez a cada década, é o esperado em 90% dos casos. O problema é ninguém responder e nunca ter havido ensaio. Dar um nome com poder, que deve vir da operação do hospital, e fazer um ensaio de duas horas dentro dos 60 dias. É o item mais urgente do quadro.

**Padrão de identificação: vivo e mal cuidado.** Quatorze decisões provam utilidade. O "Comitê" de 11 precisa virar uma pessoa com poder, com o comitê aconselhando. Os seis desvios recebem data e caminho de volta. A taxa de 30% não condena o padrão: pelo modelo da aula, a chance de a maioria estar desviando é pequena, perto de 4%.

**Catálogo de equipamentos: obrigatório, e em risco.** O contrato exige. Em março, o conhecimento sai pela porta. A ação é transferir, com horas pagas e sobreposição, antes de qualquer melhoria. Em paralelo, ler o contrato: ele exige os 900 ou só os críticos?

**Mapa de jornadas: vivo por um uso que ninguém registrou.** O número diz zero; a enfermagem diz outra coisa. Passar para quem treina, no formato que usam, e parar de atualizar o original.

**O que não fazer.** Não comprar ferramenta. Não anunciar "limpeza" com esse nome a quem passou anos escrevendo. Não apagar nada em 60 dias.

**O que mudaria a ideia.** Se a seguradora aceitar uma lista só dos críticos, o catálogo encolhe. Se os seis desvios do padrão vierem todos de um mesmo fornecedor, o problema é o contrato, e não a regra.

**Outra resposta que se sustenta.** Concentrar os 60 dias em dois itens, energia e catálogo, e deixar o resto como está, com o argumento de que são os únicos em que o atraso é irreversível. Quem escolher isso precisa explicar por que a norma do fax pode continuar sendo usada contra projetos por mais dois meses.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Uso raro | Arquiva o plano de energia | Mantém por prudência | Calcula ou explica por que zero não prova nada e propõe ensaio |
| Responsável | Escreve um nome | Escolhe quem tem poder | Distingue quem manda, quem mantém e dá horas |
| Regra morta | Ignora o fax | Encerra | Percebe o uso como pretexto e procura a preocupação por trás |
| Evidência | Repete a tabela | Desconfia de um número | Diz que informação mudaria cada decisão |
| Pessoas | Fala em "eliminar passivo" | Cuida do tom | Trata a aposentadoria como transferência de saber |

::: experimento Um projeto de pesquisa que cabe em um mestrado
**Pergunta.** Quanto tempo vive uma regra de arquitetura, e o que a mata: revisão, substituição ou esquecimento?

**Método.** Análise de sobrevivência, como a dos guias clínicos. Reúna os padrões publicados por três ou quatro órgãos públicos desde uma data. Para cada um, registre criação, revisões e revogação. Os que continuam em vigor entram como casos censurados.

**Dado.** Diários oficiais e páginas de atos normativos são públicos. A listagem que o decreto de 2019 mandou publicar é um bom ponto de partida.

**Ameaças à validade.** Regra revogada em bloco por limpeza não envelheceu naquele dia. Regra em vigor no papel pode estar morta na prática: entreviste uma amostra de equipes. Órgãos que publicam bem podem cuidar melhor.

**O que você aprenderia.** Uma taxa brasileira para pôr no lugar do 0,07 emprestado da medicina.
:::

# lembrar
## O que está firme e o que não está
| Afirmação | Base | Confiança |
|---|---|---|
| Organizações guardam mais informação do que usam, por razões também simbólicas | Teoria com quatro décadas e muitos seguidores [@feldman1981] | Boa |
| Pessoas esquecem de propor retiradas | Série de experimentos e um arquivo real [@meyvis2021] | Boa no laboratório; hipótese em repositórios |
| Um item útil e raro parece morto no curto prazo | Consequência matemática do modelo | Certa, se as ocasiões forem raras e independentes |
| Desvios sem data e plano se acumulam | Uma auditoria, amostra de 20 [@cbsa2019] | Caso bem documentado |
| Ter um dono melhora a qualidade | Estudos de código que discordam entre si | Fraca como efeito medido |
| Anti-padrões de arquitetura preveem fracasso | Não encontramos teste | Desconhecida |

A última linha não é motivo para abandonar a ideia. É motivo para tratá-la como o que é: experiência organizada, útil para perguntar e insuficiente para condenar.

## Por que as regras velhas ficam impossíveis de consertar
Existe uma explicação teórica para a regra que ninguém revisa e um dia é jogada fora inteira. Estudos sobre mudança de regras acharam um padrão estranho. Com o passar do tempo, a chance de uma pequena **revisão** diminui, e a chance de **suspensão** completa aumenta. Martin Schulz construiu uma simulação para entender e chegou à tolerância: a organização aceita um pouco de defasagem, depois mais um pouco, até que a regra está velha demais para conserto [@schulz2003].

O recado para a Campo Novo é prático. O padrão de troca de dados ainda tem 7 decisões apoiadas e pode ser revisado. Mais três anos sem responsável e a única opção será recomeçar, com 90 leitores no meio do caminho. **A janela do conserto barato fecha em silêncio.**

## Nem adoção por obrigação resolve
Seria confortável pensar que o problema é falta de mandato. A Finlândia tornou a arquitetura corporativa obrigatória por lei em 2011, para o governo central e os municípios. Na tese de doutorado que defendeu em Jyväskylä três anos depois, Ville Seppänen registrou resultados modestos e a maioria das organizações ainda lutando com a adoção [@seppanen2014]. O texto usa a palavra inglesa para o destino de muitos entregáveis, *shelfware*, coisa de prateleira, e nota que nada garante que eles não acabem lá [@seppanen2014, p. 57 e 223].

A lei americana, a política canadense e a lei finlandesa contam a mesma história por três ângulos. O mandato produz o documento. O uso depende de a pessoa que decide encontrar ali, no dia em que precisa, algo que muda a escolha dela.

## Três perguntas abertas
::: aberto Quantos itens de um repositório mudam uma decisão?
**Por que está aberta:** a auditoria americana mediu opinião de gestores [@gao2015], e não encontramos estudo que siga decisões até o documento.
**Método:** durante um trimestre, acompanhar toda decisão de investimento e registrar que documentos foram abertos nas duas semanas anteriores e o que a pessoa diz que mudou.
**Dado:** registros de acesso, atas e entrevistas curtas logo depois da decisão.
**Ameaça:** ser observado muda o que se cita. Compare com um período anterior, só com os registros de acesso.
**O que mudaria a conclusão:** se itens com zero citações forem abertos com frequência antes de boas decisões, a primeira pergunta da triagem está mal formulada.
:::

::: aberto Encerrar com aviso e prazo causa dano?
**Por que está aberta:** o procedimento brasileiro alcançou todos os órgãos federais, e não achamos avaliação do que aconteceu depois.
**Método:** seguir atos revogados por um ano e procurar consultas, reedições e processos que os mencionem.
**Dado:** diário oficial, sistemas de protocolo e pedidos de acesso à informação.
**Ameaça:** o dano pode cair em quem não reclama, por não saber que tinha um direito escrito ali.
**O que mudaria a conclusão:** uma taxa alta de reedição diria que três meses são pouco.
:::

::: aberto Modelos de linguagem ressuscitam regra morta?
**Por que está aberta:** é uma pergunta da aula; não encontramos estudo sobre ela. Assistentes que leem o repositório inteiro não sabem que a norma do fax morreu, se a página não disser.
**Método:** montar um repositório com itens vivos e encerrados, com e sem marca visível de encerramento, e fazer as mesmas perguntas a vários modelos.
**Dado:** quantas respostas citam item encerrado como válido.
**Ameaça:** o resultado envelhece com o modelo; publique as perguntas para que se repita.
**O que mudaria a conclusão:** se a marca no topo da página for suficiente, encerrar bem passa a render duas vezes.
:::

## O que faria esta aula mudar de ideia
Três resultados. Um estudo que mostrasse catálogos completos sem uso conhecido **evitando** perdas, por exemplo em incidentes. Um experimento em que regras com dono nomeado envelhecessem tão mal quanto as órfãs. Um acompanhamento em que a limpeza periódica custasse mais do que o acúmulo. Nenhum dos três é absurdo.

## Para a segunda-feira
Escolha um item. Faça as cinco perguntas. Se a resposta for encerrar, escreva a linha "o que aprendemos" antes de marcar a data. Se for adotar, tire da agenda de alguém o tempo que você está pedindo.

**Quando não usar esta aula.** Se há um incidente em curso, resolva o incidente. Se a equipe acabou de passar por cortes, uma "limpeza" vai soar como a próxima lista; comece por um item seu. E se o seu repositório tem seis páginas que todos leem, feche esta aula e vá trabalhar em outra coisa.
