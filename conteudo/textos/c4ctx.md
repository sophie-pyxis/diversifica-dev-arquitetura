# ideia
## O desenho mais barato do projeto traça a linha mais cara
Um diagrama de contexto leva uma hora para fazer. A linha em volta da caixa do meio vale por anos. Ela diz o que esta equipe pode mudar sozinha, o que precisa negociar e quem é chamado quando algo para. Trocar a cor da caixa não custa nada. Mover a linha muda contrato, orçamento e plantão.

A definição oficial é curta. O sistema fica no centro, cercado das pessoas que o usam e dos outros sistemas com que ele interage. O foco está em pessoas e sistemas, e tecnologia, protocolo e detalhe ficam fora. Os elementos em volta são os **diretamente** ligados ao sistema do meio, e costumam ser aqueles pelos quais a equipe não responde. O público é todo mundo, técnico ou não, e o autor recomenda o diagrama para qualquer equipe [@c4contexto]. A página e os exemplos do site têm licença Creative Commons Atribuição 4.0 [@c4contexto]. As figuras desta aula são próprias, e o texto oficial foi lido em 29 de dezembro de 2026.

::: definicao Contexto de um sistema, nesta aula
O **contexto** de um sistema $S$ é o conjunto dos papéis e sistemas que trocam alguma coisa com $S$ sem intermediário, com uma frase para cada troca, em que se lê quem começa, o que passa e **quem responde** do outro lado.
:::

A parte em negrito é acréscimo desta aula. O guia pede título, tipo, descrição curta e rótulo em cada seta. Ele não pede o nome de quem responde. O sábado de Lourdes, na primeira passada, mostra por que vale acrescentar.

## A linha existia antes do C4
Mostrar um sistema como uma caixa só, com setas para o que está em volta, é prática dos anos 1970. A análise estruturada de Douglas Ross já descrevia um assunto de cima para baixo, abrindo cada caixa em outro diagrama [@ross1977]. Os métodos dessa família costumam começar por uma folha com o sistema inteiro em uma forma só, e o C4 herdou essa posição. A diferença está nas setas. Nos diagramas de fluxo, elas levam dados. No C4, podem representar dependência ou fluxo, à escolha da equipe, desde que o rótulo combine com o sentido da seta [@c4dfaq].

Michael Jackson, que passou a carreira estudando requisitos, deu à linha um sentido mais fundo. Quem faz programas cuida de duas coisas: do **mundo**, em que a máquina serve a um propósito, e da **máquina**. Ele argumenta que perder o equilíbrio entre as duas prejudica o trabalho, e que é preciso lutar contra hábitos arraigados da profissão para mantê-lo [@jackson1995]. O diagrama de contexto é o único do C4 em que o mundo ocupa mais espaço que a máquina. Quando a equipe o faz em cinco minutos e corre para os contêineres, entrega o equilíbrio inteiro à máquina.

## Três linhas diferentes passam pelo mesmo lugar
Pergunte a três pessoas onde termina o Atendimento, e é provável que cada uma trace uma linha.

| Linha | Pergunta | A Plataforma de Chamados está dentro? |
|---|---|---|
| De responsabilidade | Quem é chamado quando para? | Não: é do fornecedor, em contrato cuidado por Compras |
| De experiência | Onde a pessoa atendida acha que está? | Sim: Lourdes e o cliente veem uma tela só |
| De dado | Onde está guardado o que sabemos do cliente? | Em parte: o chamado mora lá, a história do caso mora aqui |

O C4 usa a primeira. É uma boa escolha, porque é a que se verifica com um telefonema. As outras duas continuam existindo, e cada uma tem um especialista que se sente ignorado: quem cuida da experiência, na segunda; quem cuida de dados pessoais, na terceira.

Isso explica reuniões que não terminam. Alguém diz "mas a plataforma faz parte do atendimento", e tem razão na segunda linha. Outra pessoa responde "não é nossa", e tem razão na primeira. A saída é escrever embaixo do desenho **qual linha ele usa**. Uma frase é suficiente para acabar com a discussão certa sobre a coisa errada: "a linha verde mostra o que o time de atendimento mantém".

```svg alt="Três contornos sobre as mesmas caixas: o de responsabilidade inclui o atendimento; o de experiência inclui os chamados; o de dado corta os chamados ao meio" legenda="As caixas são as mesmas nas três faixas. Só o contorno muda. O diagrama de contexto usa o primeiro, e vale escrever isso embaixo dele."
<svg viewBox="0 0 400 316" font-family="system-ui"><rect width="400" height="316" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Responsabilidade</text><text x="386" y="26" font-size="15" text-anchor="end" fill="#a9b7c6">quem é chamado?</text><rect x="8" y="36" width="136" height="62" rx="12" fill="#34d399" opacity=".16"/><rect x="8" y="36" width="136" height="62" rx="12" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="7 5"/><rect x="16" y="46" width="120" height="42" rx="8" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><text x="76" y="72" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Atendimento</text><rect x="150" y="46" width="98" height="42" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="199" y="72" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Chamados</text><rect x="282" y="46" width="104" height="42" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="334" y="72" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Pedidos</text><text x="14" y="128" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Experiência</text><text x="386" y="128" font-size="15" text-anchor="end" fill="#a9b7c6">onde a pessoa está?</text><rect x="8" y="138" width="252" height="62" rx="12" fill="#facc15" opacity=".16"/><rect x="8" y="138" width="252" height="62" rx="12" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><rect x="16" y="148" width="120" height="42" rx="8" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><text x="76" y="174" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Atendimento</text><rect x="150" y="148" width="98" height="42" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="199" y="174" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Chamados</text><rect x="282" y="148" width="104" height="42" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="334" y="174" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Pedidos</text><text x="14" y="230" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">Dado</text><text x="386" y="230" font-size="15" text-anchor="end" fill="#a9b7c6">onde ele mora?</text><rect x="8" y="240" width="198" height="62" rx="12" fill="#c084fc" opacity=".16"/><rect x="8" y="240" width="198" height="62" rx="12" fill="none" stroke="#c084fc" stroke-width="3" stroke-dasharray="7 5"/><rect x="16" y="250" width="120" height="42" rx="8" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><text x="76" y="276" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Atendimento</text><rect x="150" y="250" width="98" height="42" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="199" y="276" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Chamados</text><rect x="282" y="250" width="104" height="42" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="334" y="276" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Pedidos</text></svg>
```

## Quem está de fora é uma decisão, e alguém a tomou
Existe uma tradição inteira de pensamento sobre essa linha, e ela não veio da tecnologia. Werner Ulrich construiu, nos anos 1980, a **heurística crítica de sistemas**. A ideia central é que toda proposta depende de **julgamentos de fronteira**: escolhas sobre quais fatos e quais valores contam, e quais ficam de fora. Esses julgamentos são inevitavelmente parciais, em dois sentidos. Mostram uma parte, e não o todo. E servem melhor a uns que a outros [@ulrich2005, p. 2].

Para Ulrich, nenhuma teoria diz qual é a fronteira certa. O que se pode exigir é que ela seja **declarada e discutida**, inclusive por quem fica do lado de fora [@ulrich2005, p. 4]. Ele oferece doze perguntas para isso, em quatro grupos: motivação, poder, conhecimento e legitimidade. Uma delas incomoda qualquer equipe de sistemas: quem é testemunha dos interesses de quem é **afetado e não participa** [@ulrich2005, p. 11]?

No diagrama de contexto, a pessoa afetada e não envolvida não aparece. Ela não usa o sistema, então não tem seta. O morador que recebe a mercadoria trocada por engano, o entregador que perde o dia por causa de uma coleta mal marcada, a vizinha cujo telefone foi parar no cadastro de outra pessoa: nenhum deles "interage". Voltaremos a eles na parte "Quebre de propósito", com um jeito de fazê-los aparecer sem estragar o desenho.

## Para que serve, em cinco situações
O desenho não vale por existir. Vale quando muda o que alguém faz. Estas são as situações em que ele costuma pagar a hora gasta, com a pergunta que responde em cada uma.

| Situação | Pergunta | O que o contexto precisa ter |
|---|---|---|
| Parada no sábado | Para quem eu ligo? | Um nome que atende, em cada caixa |
| Compra de um serviço pronto | O que passa a ter outro dono? | Dois desenhos, o de hoje e o de depois |
| Pessoa nova no time | Com quem isto conversa, e por quê? | Verbos claros, sem sigla |
| Auditoria ou regulador | Que terceiros tocam nossos dados? | O sentido do dado e a exceção tracejada |
| Corte de custo | O que podemos desligar sem machucar ninguém? | A lista de afetados |

Repare que nenhuma das cinco se satisfaz com a figura sozinha. Cada uma pede uma coluna a mais, na página ou na ficha. Também não há uma ordem de importância. Pergunte qual delas aconteceu no último ano e comece por essa.

## Vizinhos que parecem um diagrama de contexto
| Nome | O que mostra | Como distinguir |
|---|---|---|
| Panorama de sistemas | Vários sistemas da empresa, sem um no centro | É um contexto sem foco em um sistema só [@c4panorama] |
| Mapa de contextos | Quem influencia o modelo de quem | As setas são de poder; ver [aula:mapa] |
| Mapa de partes interessadas | Quem tem interesse ou influência na decisão | Inclui quem nunca toca o sistema; ver [aula:stake] |
| Diagrama de casos de uso | O que cada papel consegue fazer | Mostra objetivos, e não vizinhos |
| Fronteira de confiança | Onde o dado passa a ser suspeito | É a linha da segurança; ver [aula:ameaca] |

O zoom seguinte, que abre a caixa do meio, é a aula [aula:c4cont]. Por que quatro níveis, e o que se perde ao subir de um para outro, está em [aula:c4].

# imagine
## O que o desenho da rua acerta e o que ele não vê
**Onde acerta.** A vizinha desenha quem ela procura e quem a procura. O encanamento de casa e o fornecedor de farinha ficam fora por motivos diferentes: um é de dentro demais, o outro é longe demais. Um bom contexto erra nas duas pontas quando alguém não resiste.

**Onde engana.** Na rua, a cerca está lá. Dá para bater nela com a mão. No sistema, a cerca é um acordo, e pode mudar em uma reunião sem que nenhuma parede se mova. O dia em que a oficina passa a consertar o portão da vizinha de graça, a relação mudou, e o desenho continua igual.

**O que esconde.** O fornecedor de farinha some porque é vizinho do vizinho. Agora suponha que a padaria e a escola comprem da mesma pessoa. Se ela adoecer, a rua fica sem pão e sem merenda na mesma manhã. O desenho mostrava dois vizinhos independentes. Eles nunca foram. A parte "Veja acontecer" põe números nisso.

# preveja
## "Isso é óbvio" é o que dizem do desenho quando ele está vazio
Muita equipe pula o contexto por achar que não ensina nada. Leonardo Barreto registrou essa reação em um estudo na Universidade Federal do Amazonas. Estudantes desenharam os sistemas dos próprios projetos com o C4. Quem fez o contexto o achou simples e rápido. Só uma pessoa o considerou útil, porque alguém sem técnica entenderia o sistema por ele. Outra disse que ele apenas mostrava o óbvio, e que só voltaria a usá-lo se houvesse vários tipos de usuário [@barreto2024, p. 99 e 100].

O detalhe que explica tudo está em um dos relatos: naquela etapa do projeto, o sistema **não conversava com nenhum outro** [@barreto2024, p. 99]. Um contexto sem vizinhos é uma caixa com um bonequinho. Claro que parece óbvio. O valor do diagrama cresce com o número de vizinhos que têm outro dono, e em um exercício de faculdade esse número é zero.

A própria pessoa que o achou útil disse também o que foi difícil: pensar se haveria **outros sistemas** que iriam interagir [@barreto2024, p. 99]. A dificuldade não era desenhar. Era lembrar. A previsão a fazer antes da reunião, então, não é "vai ser óbvio?", e sim "quantos donos diferentes há em volta?". Com um, uma frase resolve. Com seis, o desenho paga o próprio custo na primeira hora.

## O esquecimento é o defeito mais comum
No experimento seguinte da mesma dissertação, os participantes desenharam sistemas a partir de uma lista de requisitos. O defeito mais frequente foi faltar algo que estava escrito. O exemplo do contexto é uma aula em miniatura: em um sistema de hotel, o desenho trazia o cliente e **esquecia a pessoa da recepção**, que também usaria o sistema [@barreto2024, p. 123]. Outro defeito foi pôr um único papel genérico onde havia dois [@barreto2024, p. 124 e 125].

Fora da sala de aula, o esquecimento tem companhia. Em uma pesquisa com 228 empresas de dez países, das quais 74 brasileiras, pediram às pessoas que apontassem os cinco problemas mais críticos na engenharia de requisitos. O mais citado foi requisito **incompleto ou escondido**, por 109 empresas, 48% [@mendez2016, p. 13 e 17]. As respostas são opinião de quem trabalha com isso, e a pesquisa não mede contexto em particular. O que ela sustenta é o tamanho do terreno: o que falta incomoda mais do que o que está errado.

E há um motivo para faltar mais do que sobrar. O que está errado no desenho alguém vê e aponta. O que falta não chama a atenção de ninguém. Por isso, olhar mais uma vez para a figura ajuda pouco, e a parte "Veja acontecer" traz um jeito de **estimar quantos vizinhos faltam**.

## O nome da caixa do meio também é uma previsão
Antes dos vizinhos, há uma aposta que passa sem discussão: o nome do sistema em foco. "Atendimento" parece claro. Peça a cinco pessoas uma frase que diga o que ele faz. Para uma, é a tela da agente. Para outra, é tudo o que acontece depois que o cliente reclama, incluindo o telefone. Para uma terceira, é o time.

O guia pede uma descrição curta em cada elemento, com as responsabilidades principais [@c4not]. Na caixa do meio, ela faz mais do que informar. Escreva uma frase com duas metades: o que o sistema **promete** e o que ele **não faz**. "Guarda a história de cada reclamação até o fim; não decide reembolso nem agenda coleta." A segunda metade evita a maior parte das discussões sobre a linha, porque diz em voz alta o que alguém supunha em silêncio.

Um sinal de alerta: se a frase precisa de três "e" para caber tudo, talvez haja mais de um sistema na caixa. Se ela só consegue dizer "apoia a área de atendimento", talvez não haja nenhum, e a caixa seja o nome de um setor. A aula [aula:naoescopo] trata de escrever o que fica de fora.

## As previsões que falham sobre os vizinhos
**"Vizinho é quem a gente chama."** Metade das relações começa do outro lado. O arquivo que chega toda madrugada, a pessoa da auditoria que consulta uma vez por ano e o robô de preços que lê a página não aparecem na lista de quem só olha para as próprias chamadas.

**"Fornecedor de nuvem não é sistema, é chão."** Às vezes é. Para um depósito de arquivos que a equipe configura e enche, o autor do C4 recomenda desenhar como contêiner, do lado de **dentro**, porque a responsabilidade pelo conteúdo é da equipe [@c4conteiner]. Para um serviço pronto, com regras e dados que só o fornecedor vê por dentro, a caixa é externa. A pergunta que separa: quando o conteúdo está errado, quem conserta?

**"Se está no contrato, está coberto."** O contrato diz o que acontece quando a plataforma para. Ele raramente diz o que acontece quando ela funciona e devolve a informação errada. Uma seta tem dois modos de falhar, o silêncio e a mentira, e o segundo é o que demora a ser notado.

::: exemplo Antes de desenhar, três apostas em um papel
Peça a cada pessoa na sala que escreva, sem conversar: (1) quantos vizinhos o sistema tem; (2) qual deles, se parar, dói primeiro; (3) quem atende o telefone de cada um. Compare depois do desenho. Preste atenção à terceira resposta. Se ela variar de pessoa para pessoa, a reunião já tem pauta.
:::

# rodar
## Por que os vizinhos diretos são suficientes, e para quê
Cida aplicou uma regra: entra quem está em uma frase com o Atendimento. A regra parece arbitrária. Por que parar no primeiro passo, e não no segundo? Existe uma razão exata, e ela diz também onde a regra deixa de servir.

Desenhe todas as peças do mundo como pontos e todas as trocas como ligações. Chame de $V(S)$ o conjunto dos vizinhos diretos do sistema $S$.

::: teorema Tudo o que chega passa por um vizinho
Seja $x$ um ponto fora de $S$ e que não é vizinho direto. Todo caminho de $x$ até $S$ passa por algum elemento de $V(S)$.
:::

::: demonstracao
Tome um caminho de $x$ até $S$ e olhe para o ponto que vem imediatamente antes de $S$. Ele tem ligação com $S$, logo está em $V(S)$. Como $x$ não está em $V(S)$, esse ponto é outro, e está no caminho.
:::

A prova tem três linhas e uma consequência útil. **Quem conhece bem os vizinhos diretos conhece todas as portas.** Se a Transportadora mandar uma informação errada, ela só chega ao Atendimento pela mão de Pedidos. Para saber **por onde** o problema entra, com quem combinar e o que conferir na chegada, o primeiro passo é suficiente. Téo tinha razão no problema, e Cida, no lugar.

O teorema fala de caminhos. Ele não fala de **causas**. Duas portas diferentes podem quebrar no mesmo instante por um motivo que mora duas casas adiante.

## Duas portas, um fornecedor
A rede Bem-te-vi quer se proteger de uma parada. O cliente pode reclamar pela Plataforma de Chamados ou por telefone. Se uma cair, há a outra. No contexto, são dois sistemas externos, de empresas diferentes. Cada um fica fora do ar 0,5% do tempo. Os números são inventados.

Se as paradas são independentes, as duas só falham juntas em $0{,}005 \times 0{,}005$ do tempo. Em um ano de 8.760 horas, são 13 minutos. Agora Lourdes descobre que as duas empresas usam a mesma nuvem, e que é ela que causa quase todas as paradas. Se a causa for sempre comum, a reserva não reserva nada: são 43,8 horas por ano, com as duas portas fechadas ao mesmo tempo.

Entre os extremos, chame de $\beta$ a parte das paradas de cada porta que vem da causa comum, e de $u$ o tempo parado de cada uma. Uma aproximação usada em engenharia de confiabilidade soma os dois casos:

$$ P(\text{as duas paradas}) \approx \beta u + \big((1-\beta)\,u\big)^2. $$

| Parte das paradas com causa comum | Horas por ano sem nenhuma porta |
|---|---|
| 0% | 0,2 |
| 10% | 4,6 |
| 50% | 22 |
| 100% | 43,8 |

Olhe da primeira para a segunda linha. Pouca coisa em comum muda muito: 10% de causa compartilhada multiplica a parada conjunta por vinte. A redundância que o desenho sugeria vale quase nada, e **nada no desenho mente**. As duas caixas existem, têm donos diferentes e não se falam.

```svg alt="O atendimento recebe reclamações por duas portas, a plataforma e a telefonia; atrás das duas, tracejada, a mesma nuvem" legenda="As duas caixas do meio são vizinhas diretas e parecem independentes. A tracejada é vizinha das vizinhas. Ela só entra no desenho porque a rede conta com uma porta para cobrir a outra."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><rect x="136" y="14" width="128" height="42" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="40" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Atendimento</text><rect x="30" y="104" width="136" height="46" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="98" y="132" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Plataforma</text><rect x="234" y="104" width="136" height="46" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="302" y="132" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Telefonia</text><path d="M160 56L112 95" stroke="#94a3b8" stroke-width="2.5"/><path d="M104 104l2 -13l10 8z" fill="#94a3b8"/><path d="M240 56L288 95" stroke="#94a3b8" stroke-width="2.5"/><path d="M296 104l-2 -13l-10 8z" fill="#94a3b8"/><path d="M98 150V204M302 150V204" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><rect x="70" y="204" width="260" height="48" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="200" y="233" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">a mesma nuvem</text><text x="200" y="132" font-size="15" text-anchor="middle" fill="#facc15">reserva?</text><text x="200" y="186" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">não</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M98 204V150"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M302 204V150"/></circle></svg>
```

## O tamanho disso na internet
O exemplo não é exagero de sala de aula. Em outubro de 2016, um ataque derrubou a Dyn, empresa que traduz nomes de sites em endereços. Sites muito conhecidos ficaram inacessíveis para parte dos Estados Unidos. Aqsa Kashaf e colegas, da universidade Carnegie Mellon, contam o caso e mediram quantos dos 100 mil sites mais populares estavam expostos a algo parecido [@kashaf2018, p. 1].

Dois achados interessam aqui. O primeiro: 73% deles dependiam **só** de um fornecedor externo em ao menos um de três serviços básicos, sem alternativa [@kashaf2018, p. 1]. O segundo é sobre o vizinho do vizinho. Olhando apenas a dependência direta, uma falha no serviço de nomes da Akamai atingiria 1,3% dos sites. Somando quem depende de alguém que depende dela, 18% [@kashaf2018, p. 11]. Alguns fornecedores nem apareceriam na lista dos maiores se a conta parasse no primeiro passo.

Em um estudo posterior, com dados de 2016 e 2020, o mesmo grupo encontrou 89% dos sites com dependência crítica de um desses serviços, e pouca mudança depois do susto [@kashaf2020]. Rashna Kumar e colegas olharam para os sites mais visitados em 50 países, entre eles o Brasil, e encontraram uma variação enorme: de 15% a 80% dos sites dependem de um terceiro, conforme o país [@kumar2021, p. 1].

::: limite O que esses números medem
São serviços de infraestrutura da web, vistos de fora. O estudo conta exposição, e não paradas: diz quantos sites **sofreriam** se um fornecedor caísse por inteiro. Um banco ou um mercado tem outras dependências, que de fora não se veem. Use o resultado como alerta sobre a forma do problema, e nunca como taxa de falha.
:::

## Cada seta obrigatória cobra a sua parte
O contexto também permite uma conta que costuma assustar. Se o Atendimento **precisa** de cada vizinho para funcionar, ele só está no ar quando todos estão. Com paradas independentes e a mesma disponibilidade $d$ em cada um, $n$ vizinhos obrigatórios deixam

$$ D = d^{\,n}. $$

Com $d = 99{,}5\%$ e quatro vizinhos, $D \approx 98{,}0\%$: são 174 horas por ano, mais de sete dias, sem que o Atendimento tenha falhado uma única vez. Nenhum vizinho descumpriu o prometido. A soma é que ficou ruim.

A saída não é exigir mais dos vizinhos. É olhar para a palavra "precisa". Marque cada seta com uma de três letras:

| Marca | O que acontece se o vizinho parar | Na Bem-te-vi |
|---|---|---|
| **P**, para | O serviço para junto | Login das agentes |
| **D**, degrada | Continua pior, e alguém completa depois | Consulta à compra em Pedidos |
| **N**, ninguém nota hoje | Só aparece no fim do mês | Resumo para a auditoria |

Só as setas P entram no expoente. Trocar uma P por D, com um texto "não consegui ver a compra agora, conte o que houve", costuma custar uma semana de trabalho e devolve ao serviço os dias que ele perdia por culpa alheia. A semana é um palpite desta aula. A direção do ganho, não.

A marca N tem um perigo próprio. O que ninguém nota hoje é notado tarde. Escreva ao lado dela quem confere e quando.

## A regra dos vizinhos, com três exceções escritas
A definição oficial fica no primeiro passo, e ela é boa para o desenho principal. O que os números pedem é uma exceção pequena e explícita. Leve um vizinho de vizinho para o contexto, tracejado, quando:

1. **Dois vizinhos dependem dele e você conta com um para cobrir o outro.** É o caso das duas portas.
2. **A lei ou o contrato fazem você responder por ele.** A parte "Linha a linha" mostra uma norma do sistema financeiro que faz isso.
3. **Dado de pessoas passa por ele.** Quem entregou o dado responde a quem o confiou, mesmo que a cópia esteja duas empresas adiante.

Fora desses três casos, vale a regra de Cida: o lugar da Transportadora é o contexto de Pedidos.

## Dois times desenham um ao outro, e as setas não batem
Uma relação tem duas pontas, e cada ponta pertence a um time. Isso dá uma conferência barata que quase ninguém faz: comparar os contextos entre si. Se o Atendimento diz que consulta Pedidos, Pedidos deveria saber.

```python rodar
contextos = {
    "Atendimento": {"Pedidos", "Plataforma", "Login"},
    "Pedidos": {"Transportadora", "Pagamentos", "Login"},
    "Pagamentos": {"Pedidos", "Atendimento", "Login"},
    "Login": {"Atendimento", "Pedidos", "Pagamentos", "Portal Antigo"},
}


def situacao(a, b):
    diz_a = b in contextos.get(a, set())
    diz_b = a in contextos.get(b, set())
    if a in contextos and b in contextos:
        if diz_a and diz_b:
            return "os dois dizem"
        return f"só {a if diz_a else b} diz"
    return "o outro lado não tem desenho"


pares = {tuple(sorted((a, b))) for a, vizinhos in contextos.items() for b in vizinhos}
for a, b in sorted(pares):
    print(f"{a} e {b}: {situacao(a, b)}")
```

Leia a saída como uma lista de conversas. Pedidos **não sabe** que o Atendimento o consulta. No dia em que Téo mudar o formato da resposta, ninguém vai avisar Lourdes, porque ninguém sabia que ela existia. Pagamentos declara uma relação com o Atendimento que o Atendimento não listou: ou a relação acabou, ou Cida esqueceu um vizinho. O Login conhece um "Portal Antigo" que não tem desenho nem, talvez, dono.

Uma seta declarada pelos dois lados não é prova de verdade. É prova de que duas equipes têm a mesma crença, o que já é muito melhor do que uma. A seta declarada por um só lado é o achado. Ela mostra uma dependência que uma das partes carrega sozinha, sem o conhecimento de quem pode quebrá-la.

O cruzamento pede três cuidados. Os nomes precisam ser os mesmos, e por isso o melhor subproduto do exercício é uma lista comum de nomes. A comparação só alcança quem tem desenho. E um time pode ter bom motivo para não listar um vizinho, como o Login, que atende a empresa inteira e não conhece cada cliente. Nesse caso, a regra é que quem consome se apresente.

## Quantos vizinhos estão faltando?
Resta o problema mais difícil: o vizinho de que ninguém lembrou. Há um truque antigo para contar o que não se vê. Quem estuda animais marca alguns, solta todos e volta outro dia. Se quase todos os que aparecem na segunda visita já têm marca, a população é pequena. Se quase nenhum tem, há muitos por aí.

José Otaviano de Oliveira usou a ideia em uma dissertação da Universidade Federal de Lavras para estimar **carros estacionados no centro da cidade**, tratando placas como marcas. Chegou a 6.817 veículos, com um intervalo largo, de 4.360 a 9.785 [@oliveira2003, resumo]. Na engenharia de software, um grupo aplicou o método a revisões de documentos: cada pessoa procura defeitos sozinha, e a quantidade de defeitos achados por mais de uma diz quantos ninguém achou. Em treze revisões, a estimativa foi de cerca de 20% não encontrados [@eick1992]. A técnica rendeu mais de dez anos de pesquisa na área [@petersson2004].

Use-a na lista de vizinhos. Cida e Lourdes escrevem, **sem conversar**, quem troca algo com o Atendimento. Chame de $n_1$ e $n_2$ o tamanho das listas e de $m$ o número de itens em comum. Se Lourdes lembrou de uma fração $n_2/N$ de todos os vizinhos, deve ter lembrado de fração parecida dos que Cida anotou: $m/n_1 \approx n_2/N$. Daí

$$ \hat N = \frac{n_1\, n_2}{m}. $$

O programa faz a conta com listas inventadas e usa também uma versão corrigida, que se comporta melhor com números pequenos.

```python rodar
cida = {
    "Cliente",
    "Agente",
    "Pedidos",
    "Plataforma",
    "Pagamentos",
    "Cadastro",
    "E-mail",
    "Lojas",
    "Auditoria",
}
lourdes = {
    "Cliente",
    "Agente",
    "Pedidos",
    "Plataforma",
    "Pagamentos",
    "E-mail",
    "Telefonia",
    "Redes sociais",
}

n1, n2 = len(cida), len(lourdes)
comuns = len(cida & lourdes)
vistos = len(cida | lourdes)
simples = n1 * n2 / comuns
corrigida = (n1 + 1) * (n2 + 1) / (comuns + 1) - 1
variancia = (n1 + 1) * (n2 + 1) * (n1 - comuns) * (n2 - comuns) / ((comuns + 1) ** 2 * (comuns + 2))

print("só Cida viu:   ", *sorted(cida - lourdes))
print("só Lourdes viu:", *sorted(lourdes - cida))
print("vistos pelas duas juntas:", vistos)
print("estimativa simples:", simples)
print("estimativa corrigida:", round(corrigida, 1))
print("desvio aproximado:", round(variancia**0.5, 1))
```

```svg alt="Dois círculos que se cruzam: 3 vizinhos só na lista de Cida, 6 nas duas e 2 só na de Lourdes; fora deles, um ponto de interrogação" legenda="O que está no cruzamento foi lembrado pelas duas. Quanto maior ele for em relação às bordas, menos vizinhos devem estar faltando."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><circle cx="150" cy="136" r="96" fill="#6aaeff" opacity=".18"/><circle cx="150" cy="136" r="96" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="250" cy="136" r="96" fill="#34d399" opacity=".18"/><circle cx="250" cy="136" r="96" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="8 5"/><text x="96" y="24" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Cida: 9</text><text x="304" y="24" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Lourdes: 8</text><text x="200" y="132" font-size="30" text-anchor="middle" fill="#e6edf3" font-weight="700">6</text><text x="200" y="154" font-size="15" text-anchor="middle" fill="#a9b7c6">nas duas</text><text x="102" y="122" font-size="24" text-anchor="middle" fill="#e6edf3" font-weight="700">3</text><text x="298" y="122" font-size="24" text-anchor="middle" fill="#e6edf3" font-weight="700">2</text><text x="102" y="146" font-size="15" text-anchor="middle" fill="#a9b7c6">auditoria</text><text x="102" y="165" font-size="15" text-anchor="middle" fill="#a9b7c6">cadastro</text><text x="102" y="184" font-size="15" text-anchor="middle" fill="#a9b7c6">lojas</text><text x="298" y="146" font-size="15" text-anchor="middle" fill="#a9b7c6">telefonia</text><text x="298" y="165" font-size="15" text-anchor="middle" fill="#a9b7c6">redes</text><circle cx="150" cy="262" r="14" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="5 4"/><text x="150" y="267" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">?</text><text x="174" y="267" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">falta cerca de 1</text></svg>
```

As duas viram 11 vizinhos. A estimativa é 12, com desvio de um. **Deve faltar um, talvez dois.** A reunião continua por mais dez minutos, agora com uma pergunta concreta. Alguém lembra do sistema da prefeitura, que recebe por lei um resumo mensal das reclamações.

Repare também em **quem** viu o quê. Cida, da arquitetura, trouxe a auditoria, o cadastro e as lojas. Lourdes, do atendimento, trouxe o telefone e as redes sociais, por onde as pessoas de fato reclamam. Nenhuma das duas teria feito sozinha a lista boa.

## A estimativa é um piso
O método supõe que todos os vizinhos são igualmente lembráveis. Não são. Pedidos vem à cabeça de todo mundo; o relatório anual, de ninguém. Isso estraga a conta em uma direção conhecida.

::: teorema Se os mesmos são lembrados por todos, a conta fica abaixo da verdade
Seja $p_i$ a chance de a primeira pessoa lembrar do vizinho $i$, e $q_i$ a da segunda, com lembranças independentes entre as pessoas. Se os vizinhos mais lembráveis para uma são também os mais lembráveis para a outra, então o número esperado de itens em comum satisfaz
$$ E[m] \;\ge\; \frac{E[n_1]\,E[n_2]}{N}. $$
:::

::: demonstracao
Temos $E[n_1] = \sum p_i$, $E[n_2] = \sum q_i$ e $E[m] = \sum p_i q_i$. Se $p$ e $q$ crescem na mesma ordem, então $(p_i - p_j)(q_i - q_j) \ge 0$ para todo par. Somando sobre todos os pares $i, j$:
$$ 0 \le \sum_{i,j} (p_i - p_j)(q_i - q_j) = 2N \sum_i p_i q_i - 2 \sum_i p_i \sum_j q_j. $$
Logo $N \sum p_i q_i \ge \sum p_i \sum q_i$, que é o enunciado.
:::

Mais itens em comum fazem $\hat N$ ficar menor. Quando todos lembram dos mesmos, a conta diz "está completo" com uma confiança que não merece. A providência sai do teorema: escolha duas pessoas cujas memórias sejam **diferentes**. Alguém da tecnologia e alguém do balcão. Dois arquitetos concordam muito e, pela conta, não falta ninguém.

::: experimento Vinte minutos com o seu sistema
Peça as duas listas em papel, sem conversa. Una nomes repetidos com apelidos diferentes, e guarde os apelidos, porque eles são um achado. Calcule. Se $m$ for zero, não calcule nada: as duas pessoas estão falando de sistemas diferentes, e a conversa precisa começar por aí. Se der para fazer três listas, compare os pares.
:::

# linhas
## Linhas 1 e 2: dois papéis, e os que não estão na folha
"O Cliente abre reclamação." "A Agente resolve casos." As duas usam o mesmo sistema por motivos diferentes, e por isso são duas caixas. O teste está em [aula:c4]: se fazem perguntas diferentes ao sistema, são papéis diferentes.

A folha deixa três papéis de fora, e cada ausência tem um motivo próprio.

- **Quem supervisiona.** A chefe de Lourdes vê relatórios. É um papel a mais, esquecido por parecer "a mesma tela".
- **Quem abre exceção.** Alguém autoriza reembolso acima de um valor. Se faz isso por mensagem, fora do sistema, é uma relação que o desenho pode mostrar e que ninguém escreveu.
- **Quem opera.** Uma pessoa reenvia à mão os casos que travam. Ela não "usa" o sistema. Ela o mantém funcionando.

Para achar papéis esquecidos, pergunte por **horários**: quem toca nisto de madrugada, no fim do mês, uma vez por ano? A memória das pessoas guarda melhor cenas do que listas. Esta é uma sugestão da aula, e vale testá-la.

## Linha 3: o que cabe em uma seta
"O Atendimento consulta a compra em Pedidos." O guia do C4 pede três coisas da seta: um sentido só, um rótulo específico, e um rótulo que combine com o sentido [@c4not]. Ele deixa em aberto se a seta mostra dependência ou fluxo de dado, e aconselha que o texto combine com o sentido [@c4dfaq]. A escolha não é inocente. Na mesma relação, a dependência aponta para Pedidos, porque é o Atendimento que precisa dele, e o dado anda no sentido contrário.

| O rótulo diz | A seta aponta para | Quem lê pensa em |
|---|---|---|
| "consulta a compra em" | Pedidos | O que para se Pedidos parar |
| "envia os dados da compra a" | Atendimento | Que informação sai de onde |

Há uma terceira leitura, usada no desenho da primeira passada: a seta parte de quem **começa** a conversa. Ela costuma coincidir com a dependência e se separa dela em um caso comum. Quando Pedidos avisa o Atendimento de um atraso, quem começa é Pedidos, e quem precisa da informação é o Atendimento.

Escolha uma leitura para o desenho inteiro e escreva qual foi. Para a conversa sobre responsabilidade e plantão, dependência serve melhor. Para a conversa sobre privacidade, fluxo serve melhor, porque o que importa é por onde o dado passa. Dois desenhos honestos valem mais que um ambíguo.

O rótulo curto é um resumo. Atrás dele há um acordo, e o acordo precisa de mais campos do que cabem na figura. Guarde-os em uma ficha, uma por seta:

| Campo | Na seta para Pedidos |
|---|---|
| Quem começa | O Atendimento |
| O que passa | Número da compra, itens, valor, data de entrega |
| Em que unidade e formato | Valor em centavos; data com fuso de Brasília |
| De quanto em quanto tempo | A cada caso aberto; 3 mil por dia |
| O que fazemos sem resposta | Abrimos o caso sem a compra, e a agente completa depois |
| Como saberíamos de uma resposta errada | Valor da compra diferente do que o cliente informa |
| Quem responde do outro lado | Time de vendas; plantão pelo ramal indicado |

O campo da unidade parece detalhe de programador. Um caso da parte "Quebre de propósito" mostra que ele já custou uma nave.

## Linha 4: a vizinha do vizinho, e quando a lei a traz de volta
"Pedidos pede a coleta à Transportadora." A frase é verdadeira, e a caixa fica fora do desenho. Se a Bem-te-vi fosse um banco, a resposta poderia mudar.

A Resolução CMN 4.893 trata da contratação de serviços de processamento, armazenamento de dados e nuvem por instituições autorizadas pelo Banco Central. A contratação de serviço relevante precisa ser **comunicada** ao regulador em até dez dias, com o nome da empresa, o serviço e os países e regiões em que ele pode ser prestado [@cmn4893ctx, art. 15]. O contrato precisa prever, entre outras coisas, a obrigação de o fornecedor **avisar sobre a subcontratação** de serviços relevantes, e a devolução e a exclusão dos dados quando acabar [@cmn4893ctx, art. 17].

Traduzindo para o desenho: a caixa do fornecedor de nuvem tem uma ficha obrigatória, e a caixa de quem ele subcontrata também interessa. A norma puxa para dentro do seu campo de visão uma parte do segundo passo. O contexto tracejado da parte anterior deixa de ser capricho. Ela foi lida em 29 de dezembro de 2026, já com as mudanças de 2025. A leitura é de estudo; quem precisa cumprir a norma deve ouvir a área jurídica e a de conformidade.

Há uma lição para quem não é banco. O regulador não pede um diagrama. Ele pede respostas que um bom diagrama de contexto já teria: quem são os terceiros, o que fazem, onde ficam os dados, o que acontece no fim. Uma equipe que mantém a ficha das setas responde a uma pergunta dessas em uma tarde.

## Os casos em que a equipe discute
Toda equipe trava nas mesmas dúvidas. As respostas abaixo são desta aula, salvo indicação, e o critério vem antes da resposta.

| Caso | Critério | Resposta |
|---|---|---|
| O serviço de login da empresa | Outro time responde? | Sistema externo. Aparece uma vez, com a seta "confere a identidade em" |
| A nuvem em que tudo roda | O conteúdo é da equipe? | Fora do contexto; vai para a implantação, em [aula:c4din] |
| Um depósito de arquivos na nuvem | O conteúdo é da equipe? | Dentro, como contêiner [@c4conteiner] |
| O provedor de e-mail | Ele recebe algo e age? | Sistema externo |
| Uma planilha de outra área que o time lê | Outra área responde? | Sistema externo, mesmo sendo um arquivo |
| O malote com formulários em papel | Algo é trocado? | Entra a pessoa que traz, com o verbo |
| Uma biblioteca de código aberto | Ela roda por conta própria? | Fora; vira risco em outra lista |
| Um robô de outra empresa que lê o site | Ele interage? | Sistema externo, mesmo sem convite |
| O sistema que vai existir no ano que vem | Já responde a alguém? | Fora do atual; faça um segundo desenho, com data |

A penúltima linha rende boas conversas. Um robô que ninguém convidou é um vizinho com quem não há acordo. Pô-lo no desenho faz aparecer a pergunta: queremos essa relação? A última evita o contexto que mistura o presente com o desejo, em que ninguém sabe se a seta já funciona.

## Quem responde: a lista ao lado do desenho
Cida passou a escrever um nome ao lado de cada caixa. O nome precisa passar em um teste simples, o de Lourdes no sábado: **serve para ligar?** "Compras" é um setor e não atende no sábado. "Suporte do contrato 214, telefone tal, resposta em 4 horas" serve. Três respostas costumam disfarçar a ausência de resposta:

- **O nome de quem saiu.** Confere-se perguntando à própria pessoa.
- **O nome de um comitê.** Comitê decide em reunião, e a parada é agora.
- **"Todos."** Quer dizer ninguém, com educação.

Divida em dois campos o que quase sempre aparece como um: quem **conserta** e quem **cobra**. Na Plataforma de Chamados, o fornecedor conserta e Compras cobra. Lourdes precisa do primeiro no sábado e do segundo na segunda-feira. Uma tabela de papéis para o projeto inteiro é outra ferramenta, e está em [aula:raciprojeto].

## Como conduzir a hora do contexto
O desenho fica melhor quando nasce das frases, como Cida fez. Este roteiro cabe em uma hora, com quatro a sete pessoas. Os tempos são sugestão da aula.

1. **Convide pela diferença (antes).** Alguém que programa, alguém que atende, alguém que paga os contratos, alguém de um sistema vizinho. O teorema da estimativa pede memórias diferentes.
2. **Listas em silêncio (10 min).** Cada pessoa escreve quem troca algo com o sistema. Duas listas vão para a conta dos que faltam.
3. **Frases (15 min).** Uma por relação: quem, verbo, quem. Se a frase não tem o nome do sistema em foco, vai para outra folha, com o nome de quem vai cuidar dela.
4. **Verbos (10 min).** Troque "integra", "usa" e "acessa" por algo que se possa ver: consulta, envia, autoriza, avisa, cobra.
5. **Marca e dono (15 min).** P, D ou N em cada seta. Um nome para ligar. Deixe o branco em branco, e circule.
6. **Afetados (5 min).** Quem sente o efeito e não toca o sistema? No máximo cinco linhas.
7. **Leitura (5 min).** Uma pessoa de fora lê o desenho em voz alta. Onde ela hesitar, há um conserto.

O branco circulado vale mais do que um nome chutado. Ele tem data para ser preenchido e uma pessoa encarregada de perguntar. O pior resultado de uma hora assim é uma figura completa em que três dos nomes foram inventados para acabar logo.

## Quando a caixa muda de dono, a figura quase não muda
A decisão da primeira passada era manter o Atendimento próprio e contratar a plataforma ao lado. Suponha que a diretoria escolha levar tudo para o fornecedor. Compare os dois contextos. As pessoas são as mesmas. Pedidos continua lá. Some uma caixa, e o verbo de uma seta se desloca. Quem olha depressa conclui que quase nada mudou.

O que mudou está nas fichas, e pode ser lido em quatro linhas:

1. **Quem conserta** deixou de ser o time de Cida e virou um suporte com prazo de contrato.
2. **Quem pode mudar o comportamento** passou a ser o fornecedor, em uma data que ele escolhe.
3. **Onde fica a história do cliente** mudou de casa. Consultá-la depende de o contrato estar vivo.
4. **Quem se apresenta a Pedidos** é agora uma empresa de fora, e Téo precisa decidir se quer abrir a porta para ela.

A quarta linha costuma ser esquecida, porque o contrato foi negociado sem Téo na sala. Uma compra redesenha também o contexto dos vizinhos.

Por isso, peça sempre **dois contextos** em uma decisão de compra: o de hoje e o de depois, lado a lado, com as fichas. E um terceiro, o do fim: como fica a figura no dia seguinte ao encerramento do contrato? Para instituições financeiras, a norma já obriga a prever a devolução e a exclusão dos dados [@cmn4893ctx, art. 17]. Para as outras, ninguém obriga, e a pergunta é a mesma. A aula [aula:lockin] mede o tamanho dessa corda, e [aula:saida] prepara o dia do fim.

## Quando reler a página
O contexto muda devagar, e por isso ninguém lembra de relê-lo. A data de três em três meses ajuda. Ela não pega a mudança que acontece no meio. Ligue a releitura a **acontecimentos**, que alguém nota de qualquer jeito:

- um contrato assinado, renovado ou encerrado;
- uma pessoa citada na página que muda de função;
- um time dividido, juntado ou extinto;
- uma parada em que alguém ligou para o número errado;
- uma lei ou norma nova sobre um dado que atravessa a linha;
- um pedido de acesso vindo de quem não está na lista.

O último item é o melhor detector que uma equipe tem. Quem pede acesso está se apresentando como vizinho. Se o pedido é atendido e a página não muda, nasce mais uma relação que só um lado conhece. Uma regra curta resolve: **nenhum acesso novo sem uma linha nova na página**. O custo é de dois minutos, e quem aprova o acesso já está com a informação na mão.

## O que não entra, por mais que peçam
**Tecnologia.** A definição oficial a deixa fora, porque o desenho precisa servir a quem não é da área [@c4contexto]. Há um segundo motivo: escrever "Kafka" na seta faz a reunião discutir Kafka.

**O interior dos outros.** Se você desenha as partes de Pedidos, está afirmando algo que não controla. O time de Téo vai mudar por dentro sem avisar, e tem esse direito.

**Tudo.** Um sistema de verdade pode ter trinta vizinhos. O autor sugere, para figuras cheias, dividir em várias, cada uma com um foco e na mesma altura [@c4faqctx]. Para o contexto, o corte que funciona costuma ser por **tipo de relação**: um desenho com quem usa, outro com quem fornece dado, outro com quem recebe relatório. Os três com o mesmo sistema no centro, e uma lista única que diz em qual cada vizinho aparece.

## O que fica, mesmo quando as duas pontas pedem para tirar
A lista acima protege o desenho de quem quer acrescentar. Às vezes o pedido é o contrário: apagar uma seta verdadeira. A cena a seguir é fictícia e junta várias situações.

Aurelina desenhou o contexto do sistema de Pedidos de uma fábrica de calçados. Uma das setas diz: *"Pedidos **espera a grade de tamanhos** de Planilha do Planejamento"*. A grade é a conta de quantos pares de cada número vão em cada caixa. Quem a faz é Ivone, do Planejamento, em um arquivo próprio, que chega às 17h. Dos 2.400 pedidos de uma semana comum, 912 ficam parados até essa hora. São 38%.

Na mesma tarde chegam duas mensagens.

De Rubens, diretor comercial: *"Ficou ótimo. Só tira a planilha, isso é detalhe interno. Semana que vem mostro à presidência."*

De Ivone: *"Se puder não citar o arquivo, agradeço. Oficialmente a gente já usa o sistema novo."*

### Por que os dois querem o mesmo
Rubens anunciou em março que o Comercial tinha ficado independente das outras áreas. Ele acreditava nisso: ninguém lhe contou das 17h. A seta o desmente em uma folha com o logotipo da empresa.

Ivone tem outro medo. O sistema novo erra a grade dos números infantis, e ela voltou ao arquivo para que os pedidos saíssem certos. Contou à chefia por cima, em uma reunião. Se a planilha aparece, ela pode virar a pessoa que desobedeceu. Pode também virar indispensável, e ela não quer passar as férias com o telefone na mão.

A teoria ajuda a entender por que uma seta pesa tanto. Bob Hinings, David Hickson e colegas estudaram sete organizações, com quatro áreas em cada uma. A hipótese do grupo é que o poder de uma área nasce das **dependências** que as outras têm dela: quando lida com a incerteza alheia, quando está no centro do fluxo e quando ninguém a substitui [@hinings1974]. Ivone tem as três coisas, e nenhuma está no organograma. A seta não criou esse poder. Ela o tornou visível, e isso incomoda quem depende e quem é dependido.

Tornar visível leva ao conserto? Nem sempre. Tiziana Casciaro e Mikołaj Piskorski separaram duas situações que costumam ser misturadas. Quando duas empresas dependem **uma da outra**, tendem a se juntar. Quando a dependência pesa **de um lado só**, a união encontra obstáculo, porque o lado forte tem pouco motivo para mudar [@casciaro2005]. São fusões entre empresas americanas, de 1985 a 2000, e lemos só o resumo dos dois estudos. A aula tira daí uma pergunta para a conversa: o que o Planejamento ganharia se a espera acabasse?

### O que Aurelina faz com as mensagens
Apagar é cômodo e tem um defeito prático: na próxima quinta-feira em que Ivone adoecer, 912 pedidos param, e a folha dirá que não havia por quê. Mostrar a figura à presidência sem avisar ninguém também é verdadeiro, e ensina às duas áreas que não se conta nada a quem desenha.

Aurelina conversa com cada um antes, e muda a **forma** da seta. O fato fica.

A Ivone, primeiro, porque é quem tem menos proteção: "O arquivo vai aparecer, porque sem ele os pedidos param. Quero escrever também o motivo: o sistema novo erra os números infantis. Você tem dois exemplos? E a sua chefia precisa ouvir isso de você antes de ver o desenho. Quer que eu vá junto?".

A Rubens: "A seta fica. São 912 pedidos por semana, e se ela sair, a folha promete uma independência que não temos. Trago junto o conserto: corrigir a grade infantil no sistema, prazo a confirmar com a equipe até sexta. Você pode ser quem conta à presidência que achamos a causa da espera".

Rubens não responde naquele dia. No seguinte, leva a folha com a seta e a apresenta como descoberta do Comercial. Não cita Ivone nem Aurelina. Ela decide não disputar o crédito dela. O de Ivone, sim: pede por escrito que o nome conste no conserto, porque foi quem achou o erro. Consegue. E deixa de ser chamada para a reunião mensal de Rubens, sem que ninguém diga por quê. **Uma seta verdadeira pode custar um convite.**

**Um degrau acima.** Uma principal nota que as duas pontas pediram a mesma coisa e trata isso como achado: onde todos concordam em apagar, há algo que ninguém sabe como contar. A presidência teria de se perguntar por que Rubens anunciou independência. Em janeiro, ela mesma pusera "autonomia das áreas" entre as metas que valem bônus. Uma área que depende de outra e é paga para dizer que não depende vai preferir um desenho mais curto.

::: exercicio Responda ao pedido de apagar
O sistema de matrículas de uma rede de cursos só fecha a turma depois que Joel, da secretaria, confere à mão os descontos. A coordenadora escreve: "tira o Joel do desenho, fica parecendo que somos amadores". Escreva a resposta a ela e, em uma frase, o que você diz a Joel antes.
:::
::: solucao
Uma versão, à coordenadora: "Entendo a preocupação com a imagem. Se eu tirar a conferência, o desenho diz que a turma fecha sozinha, e na semana em que Joel faltar ninguém saberá por que parou. Proponho escrever 'conferência de descontos, feita pela secretaria', com o número de turmas por semana e o que falta para o sistema fazer isso. Se preferir, a versão para o público de fora pode ter menos detalhe, com um aviso de que é resumida." A Joel: "a sua conferência vai aparecer pelo que ela faz; veja se está certo e se há algo que eu não deva escrever".

**Correção, de 0 a 5.** Mantém o fato e explica a consequência de apagar (2). Muda a forma onde dá: função no lugar do nome, versão resumida declarada (1). Reconhece o interesse dela sem ironia (1). Fala com Joel antes da publicação (1). Perde ponto quem ameaça levar o caso a alguém acima na primeira mensagem.
:::

# quebre
## Uma seta sem unidade: a Mars Climate Orbiter
Em 23 de setembro de 1999, a NASA perdeu uma nave na chegada a Marte. A comissão que investigou apontou uma causa raiz e várias contribuições. A causa raiz cabe em uma seta.

Um programa em terra calculava o efeito de pequenos disparos dos motores e gravava um arquivo. Outro programa, o da navegação, lia o arquivo para estimar a trajetória. A especificação da interface dizia que o valor devia vir em newton-segundo. O programa o escrevia em libra-força-segundo. A diferença é de 4,45 vezes, e por esse fator a navegação subestimou o efeito dos disparos [@nasa1999, p. 16 e 17].

Três fatos do relatório interessam a quem desenha contextos.

**O acordo existia.** O documento da interface trazia o formato e a unidade, e não foi seguido [@nasa1999, p. 16]. Escrever na ficha da seta é o começo. Alguém precisa conferir que os dois lados a cumprem.

**A seta falhou antes de mentir.** Nos primeiros quatro meses de voo, erros de formato impediram o uso do arquivo. A equipe de navegação passou a receber avisos do fornecedor por e-mail e a fazer as próprias contas. Quando o arquivo finalmente funcionou, em abril, ficou visível que algo estava errado, e o problema não foi fechado [@nasa1999, p. 17 e 18].

**A dúvida não teve dono.** Diante do conflito nos dados, as pessoas trocaram e-mails, em vez de usar o processo formal de registro de anomalias. O relatório diz que isso ajudou o problema a escapar [@nasa1999, p. 22].

Leia de novo os três pontos com a ficha da seta na mão. A unidade estava escrita. O campo "como saberíamos de uma resposta errada" não tinha resposta. E o campo "quem responde" também não, porque a pergunta de verdade não é quem envia o arquivo. É **quem é avisado quando ele parece estranho**.

::: limite Uma causa raiz não conta a história toda
A própria comissão lista oito causas que contribuíram, entre elas falhas de comunicação entre equipes e de treinamento. Reduzir a perda da nave a "erraram a unidade" repete o hábito de culpar quem digitou. A lição sobre interfaces é uma das lições, e não a explicação completa.
:::

## Muitos vizinhos, ninguém no centro: HealthCare.gov
Em 1º de outubro de 2013, os Estados Unidos abriram o site em que milhões de pessoas contratariam plano de saúde. Na estreia e por algum tempo depois, ele saiu do ar e apresentou falhas. O órgão de fiscalização do ministério da saúde estudou o caso por dentro: entrevistou 86 pessoas e leu milhares de documentos, em um período de cinco anos [@oig2016].

O resumo do relatório aponta como falha **mais crítica** a ausência de liderança clara, que atrasou decisões e deixou confusas as tarefas do projeto. Fala também de má gestão do principal contrato de desenvolvimento e de pouca coordenação entre quem fazia a política e quem fazia a técnica [@oig2016]. A recuperação levou cerca de dois meses. Entre os fatores que ajudaram, o relatório cita uma cultura "sem crachá", em que servidores e contratados trabalharam como um time só, e uma priorização dura [@oig2016].

Para esta aula, o caso ensina o limite do desenho. Um diagrama de contexto com todos os vizinhos e todos os contratos mostraria muitas caixas com dono. O buraco estava **na caixa do meio**. Ninguém respondia pelo conjunto. A primeira passada recomendou escrever quem responde por cada vizinho. Acrescente a pergunta que ninguém faz, por parecer ofensiva: **quem responde pelo sistema em foco?** Se a resposta tiver três nomes, o desenho encontrou o seu achado mais importante.

A "cultura sem crachá" merece uma ressalva. Ela funcionou em uma emergência, com atenção do país inteiro. Apagar a fronteira por dois meses para salvar um lançamento é diferente de não ter fronteira. Depois da crise, alguém precisa voltar a dizer de quem é cada coisa, ou a próxima parada encontra um time que não existe mais.

## Uma caixa por onde todas as setas passavam: o ataque de julho de 2025
Nem toda instituição financeira brasileira se liga sozinha à rede do Banco Central. Muitas contratam um **provedor de serviços de tecnologia da informação**, credenciado para fazer essa ponte. Em 1º de julho de 2025, um desses provedores, a C&M Software, foi atacado. Segundo a Agência Brasil, os criminosos usaram credenciais vazadas de clientes da empresa e desviaram dinheiro de contas de reserva que instituições mantêm no Banco Central [@agenciabrasil2025]. A mesma agência noticiou depois ao menos R\$ 400 milhões desviados [@agenciabrasil2025b].

A resposta do regulador é a parte que interessa ao nosso desenho. O Banco Central mandou a C&M **desligar o acesso** das instituições às infraestruturas que ela operava. Houve relatos de bancos com o Pix suspenso por algum tempo [@agenciabrasil2025]. Pense em uma dessas instituições, que não foi invadida nem teve dinheiro desviado. No contexto dela havia uma seta para o provedor. Na manhã seguinte, a seta foi cortada por uma decisão tomada **por outro vizinho**, com bom motivo e sem pedir licença.

```svg alt="Uma instituição ligada a um provedor, que a liga ao Pix, a transferências e à liquidação; a seta da instituição está riscada" legenda="Siga da esquerda para a direita. Cortar uma seta desligou os três serviços. O desenho é um esquema da situação, e não a arquitetura de uma empresa real."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><rect x="14" y="104" width="98" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="63" y="135" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Instituição</text><rect x="156" y="96" width="96" height="68" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="204" y="135" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Provedor</text><rect x="290" y="20" width="98" height="46" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="339" y="48" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Pix</text><path d="M252 130L281 43" stroke="#94a3b8" stroke-width="2.5"/><circle cx="284" cy="43" r="4" fill="#94a3b8"/><rect x="290" y="108" width="98" height="46" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="339" y="136" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">TED</text><path d="M252 130L281 131" stroke="#94a3b8" stroke-width="2.5"/><circle cx="284" cy="131" r="4" fill="#94a3b8"/><rect x="290" y="196" width="98" height="46" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="339" y="224" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Liquidação</text><path d="M252 130L281 219" stroke="#94a3b8" stroke-width="2.5"/><circle cx="284" cy="219" r="4" fill="#94a3b8"/><path d="M112 130H147" stroke="#94a3b8" stroke-width="2.5"/><path d="M156 130l-11 -6v12z" fill="#94a3b8"/><path d="M124 112l18 36M142 112l-18 36" stroke="#fb8b8b" stroke-width="4"/><text x="110" y="196" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">cortada por ordem</text><text x="110" y="215" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">do regulador</text><text x="110" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">três serviços,</text><text x="110" y="79" font-size="15" text-anchor="middle" fill="#a9b7c6">uma porta só</text></svg>
```

Três leituras saem daí.

- **Uma caixa pode carregar muitas setas.** Se o Pix, as transferências e a liquidação passam pelo mesmo provedor, o contexto que mostra cinco serviços do Banco Central ligados direto ao sistema está errado. O caminho real tem uma caixa no meio, e ela é o vizinho.
- **A credencial também é uma relação.** Alguém do seu lado guarda a chave que abre a porta do outro lado. A ficha da seta precisa de mais um campo: quem tem a chave, e quem percebe se ela for usada fora de hora.
- **O regulador é vizinho.** Ele não aparece porque não troca mensagens todo dia. Ele pode parar uma seta sua.

Em setembro do mesmo ano, o Banco Central publicou regras novas para esses provedores, com requisitos de credenciamento, de governança e de gestão de riscos, prestação contínua de informações e a possibilidade de medidas cautelares [@bcb108]. O voto que as propôs fala em aumentar a transparência. Dito na língua desta aula, o regulador passou a exigir a ficha de uma caixa por onde passa o caminho de muita gente.

::: limite O que se sabe por estas fontes
São notícias dos primeiros dias, com valores que variaram entre reportagens, e um documento oficial que trata das regras e não descreve o ataque. A empresa declarou ter sido vítima. As investigações corriam quando os textos foram escritos, e esta aula não acompanhou o desfecho.
:::

## O vizinho que mora dentro da sua casa
Em julho de 2024, computadores com Windows no mundo todo travaram ao mesmo tempo. A causa foi uma atualização de conteúdo de um programa de segurança da empresa CrowdStrike, instalado em cada máquina. O relatório técnico da própria empresa explica o desencontro: a definição de um tipo de regra dizia receber **21** campos, e o código que a chamava fornecia **20**. A diferença passou por várias etapas de teste, porque nenhuma regra anterior usava o último campo [@crowdstrike2024, p. 2 e 3].

É outra vez uma seta em que os dois lados discordam. O que há de novo é o lugar. Quantas organizações afetadas tinham essa caixa no diagrama de contexto? Não sabemos. O tipo de relação ajuda a esquecer: o programa está **dentro** das máquinas da empresa, e por isso não parece vizinho. Só que outra organização o mantém e, neste caso, manda mudanças para ele sem passar pelo seu ciclo de publicação.

Fica um critério novo para a lista de casos duvidosos: **quem consegue mudar o comportamento do meu sistema sem me pedir?** Quem consegue é um sistema externo, ainda que o programa rode no seu computador. Procure por atualizações automáticas, por regras baixadas de fora, por preços e textos lidos de um serviço de outra empresa. Cada um é uma seta que aponta para dentro e que quase ninguém desenha.

O relatório é da empresa que causou a parada. Os fatos técnicos são detalhados, e o interesse em mostrar que o problema está resolvido é evidente.

## O contexto que ninguém questiona vira cerca
Ulrich avisa que esconder um julgamento de fronteira é uma forma de poder: quem o conhece e não o declara está falando de uma coisa e fingindo falar de outra [@ulrich2005, p. 2 e 3]. Um diagrama de contexto bem desenhado tem esse perigo, porque **parece neutro**. Três usos merecem desconfiança.

**"Está fora do nosso escopo."** A frase é útil e verdadeira muitas vezes. Ela vira cerca quando o problema existe, dói em alguém e ninguém diz de quem é. O teste: quem fica com ele? Se a resposta for "não sei", a linha está sendo usada para não ver. A Transportadora saiu do desenho do Atendimento, e isso foi correto **porque** Téo a recebeu no dele.

**A pessoa afetada que não tem seta.** A Bem-te-vi decide que reclamações sem número de compra serão recusadas. Dona Alzira comprou em dinheiro e perdeu o papel. Ela tentou usar o sistema, ele a recusou, e nos números dele ela não existe. No diagrama, continua tudo certo. Existe um jeito barato de fazê-la aparecer: uma lista curta embaixo da figura, com o título "afetados que não interagem", e uma frase para cada um. A lista não estraga o desenho e muda a conversa sobre a regra.

**O vizinho que perdeu a voz.** Quando uma área é desenhada como "sistema externo", ela passa a ser tratada como fornecedora. As pessoas de lá deixam de ser convidadas. O desenho não causa isso sozinho. Ele dá uma imagem pronta para quem já preferia assim.

::: debate O contexto deve mostrar quem é afetado?
**Não.** O diagrama responde "com quem o sistema troca algo". Encher a figura com o mundo inteiro destrói a única qualidade que ela tem. Para interesses e efeitos, há outras ferramentas.

**Sim.** O contexto é o único desenho que todos veem. O que não está nele não é discutido, e quem mais sofre costuma ser quem menos aparece.

**A posição desta aula.** Fora da figura e na mesma página. A figura mantém a regra dos vizinhos diretos. A lista de afetados fica embaixo, com no máximo cinco linhas, e é lida em voz alta na mesma reunião.
:::

## O que a pesquisa sustenta sobre este diagrama
Encontramos pouco, e convém dizer quanto. Lauma Jokste e Jānis Kampars usaram o C4 em um sistema para a manutenção de estradas no inverno da Letônia, com muitos papéis e interesses, e relatam que o método ajustou o nível de detalhe a cada público [@jokste2024]. É um relato de projeto, sem comparação. Naoyasu Ubayashi e colegas trataram do problema de fundo em sistemas embarcados: os métodos habituais não dizem **como decidir** até onde vai o contexto, e quem o explora sem critério se perde em uma lista sem fim. Propuseram seguir só os elementos que afetam, direta ou indiretamente, os valores que o sistema observa ou controla [@ubayashi2011].

Repare na palavra *indiretamente*. Para um freio de carro, o segundo e o terceiro passo podem matar. A regra dos vizinhos diretos é uma convenção de comunicação do C4, boa para conversar, e não uma lei sobre onde o perigo termina.

| Afirmação | Apoio que encontramos |
|---|---|
| O contexto ajuda quem não é técnico | Relato de estudantes e de projeto; sem medida [@barreto2024] |
| O defeito mais comum é esquecer | Contagem em um experimento pequeno, com estudantes [@barreto2024] |
| Dois olhares independentes revelam o que falta | Método testado em revisões de documentos, e não em contextos [@eick1992] |
| Dependência indireta aumenta muito o estrago | Medida em grande escala, em serviços da web [@kashaf2018] |
| Escrever quem responde evita paradas longas | Raciocínio desta aula, apoiado em casos; não encontramos estudo |

A última linha é o conselho central da primeira passada. Continuamos a dá-lo, porque custa minutos e o caso contrário custa sábados. Mas ele é um conselho sensato, e não um resultado.

# agora
## A página do contexto, preenchida
O desenho ocupa metade da página. Esta é a outra metade, para a rede Bem-te-vi. Tudo é fictício.

**Contexto: Atendimento.** A linha verde mostra o que o time de atendimento mantém. As setas mostram dependência. Conferido em 12 de março por Cida e Lourdes; próxima conferência em junho.

| Vizinho | O que troca | Marca | Quem conserta | Quem cobra |
|---|---|---|---|---|
| Cliente | Abre reclamação | não se aplica | não se aplica | não se aplica |
| Agente | Resolve casos | não se aplica | não se aplica | não se aplica |
| Pedidos | O Atendimento consulta a compra | D | Plantão de vendas | Téo |
| Plataforma de Chamados | O Atendimento registra o chamado | P | Suporte do contrato, em até 4 horas | Compras |
| Login da empresa | O Atendimento confere a identidade | P | Plantão de infraestrutura | Cida |
| Auditoria | Recebe resumo no dia 5 | N | Time de atendimento | Lourdes |
| Prefeitura | Recebe resumo mensal | N | (em branco; Cida pergunta até sexta) | (em branco) |

**Vizinho de vizinho que importa:** a mesma nuvem sustenta a Plataforma de Chamados e a telefonia. O telefone não serve de reserva para a plataforma. Decisão pendente.

**Afetados que não interagem:** quem perdeu o comprovante; o entregador que recebe a coleta remarcada; a loja que aceita a devolução.

**Fora deste desenho:** a Transportadora, que está no contexto de Pedidos, com Téo.

Os brancos ficam visíveis de propósito. Quem recebe a página sabe o que ainda não se sabe.

## Exercícios
::: exercicio 1. Entra ou não entra?
O sistema em foco é a Marcação de Consultas de uma clínica. Decida e justifique: (a) a paciente; (b) o banco de dados de horários; (c) o plano de saúde que autoriza a consulta; (d) o laboratório que recebe o pedido de exame **do prontuário**, que é outro sistema; (e) a filha que marca a consulta da mãe; (f) o serviço que envia mensagens de texto; (g) a pessoa que faltou à vaga porque ninguém avisou que ela existia.
:::

::: solucao
(a) Entra, como pessoa. (b) Não: está dentro; vai para os contêineres. (c) Entra, como sistema externo, se a Marcação fala com ele. (d) Não: é vizinho do prontuário. (e) Entra, e é um papel próprio. Ela tem outra pergunta ("posso marcar por outra pessoa?") e outra permissão. Juntá-la com a paciente esconde uma regra sobre dados de saúde. (f) Entra, como sistema externo. (g) Não entra na figura e entra na lista de afetados. Não há troca nenhuma, e é exatamente esse o problema dela.
:::

::: exercicio 2. Quantos faltam?
Três pessoas listaram vizinhos. Ana listou 10; Beto, 10; Caio, 6. Ana e Beto têm 9 em comum. Ana e Caio têm 3 em comum. (a) Calcule as duas estimativas simples. (b) Por que diferem tanto? (c) Em qual confiar?
:::

::: solucao
(a) Ana e Beto: $10 \times 10 / 9 \approx 11{,}1$. Ana e Caio: $10 \times 6 / 3 = 20$. (b) Ana e Beto lembram das mesmas coisas; provavelmente têm o mesmo trabalho. Pelo teorema do piso, memórias parecidas puxam a estimativa para baixo. (c) A segunda é mais informativa sobre o que falta, e também mais instável, porque se apoia em só 3 itens comuns. A resposta útil não é um número: há bem mais do que 11, e Caio sabe onde. Sente-se com ele.
:::

::: exercicio 3. A reserva que não reserva
Um serviço tem dois provedores de mensagem, cada um fora do ar 1% do tempo. A equipe estima que 20% das paradas de cada um vêm de uma operadora comum. (a) Quantas horas por ano os dois ficam fora juntos? (b) Quanto seria com paradas independentes? (c) O que vale mais: baixar a parada de cada um de 1% para 0,5%, mantendo a parte comum em 20%, ou baixar a parte comum de 20% para 5%?
:::

::: solucao
(a) $0{,}2 \times 0{,}01 + (0{,}8 \times 0{,}01)^2 = 0{,}002 + 0{,}000064 = 0{,}002064$. Vezes 8.760, são 18,1 horas. (b) $0{,}0001 \times 8.760 = 0{,}9$ hora. (c) Primeira opção: $0{,}2 \times 0{,}005 + (0{,}8 \times 0{,}005)^2 = 0{,}001016$, ou 8,9 horas. Segunda: $0{,}05 \times 0{,}01 + (0{,}95 \times 0{,}01)^2 = 0{,}00059$, ou 5,2 horas. Reduzir o que é comum ganha. Fornecedores melhores com a mesma raiz continuam caindo juntos.
:::

::: exercicio 4. Prova: a porta única
Mostre que, se um sistema $S$ tem um único vizinho direto $v$, então toda parada de $v$ isola $S$ do resto do mundo. Depois, dê um exemplo em que isso é bom.
:::

::: solucao
Seja $x \ne v$ um ponto fora de $S$. Pelo primeiro teorema, todo caminho de $x$ a $S$ passa por $V(S) = \{v\}$. Sem $v$, não sobra caminho. Como $x$ é qualquer, $S$ fica isolado.

É bom quando isolar é o que se quer. Um sistema que guarda chaves de criptografia com uma porta só tem um lugar para vigiar, um para registrar e um para fechar. A mesma propriedade que assusta no exemplo do provedor de julho de 2025 protege aqui. O desenho não diz se a porta única é um defeito. Ele mostra que ela existe.
:::

## Um caso de qualificação: o benefício que atrasou
O município fictício de Serra Clara paga um auxílio mensal a 12 mil famílias. O sistema se chama Benefício. Em março, 640 famílias não receberam. A prefeita quer um diagrama de contexto e "o culpado". Você recebe estes fatos.

1. O contexto oficial, de dois anos atrás, tem quatro vizinhos: Família, Assistente Social, Cadastro Federal e Banco Pagador.
2. O time do Benefício afirma: "Nosso sistema não falhou. Enviamos os 12 mil pagamentos no dia 1º".
3. O Banco Pagador afirma: "Recebemos 11.360 ordens. Rejeitamos nenhuma".
4. Uma servidora da Fazenda, Neide, conta: "O arquivo passa por mim. Eu tiro quem está com pendência na prefeitura e mando para o banco. Faço assim desde 2023, foi pedido do secretário anterior".
5. Das 640 famílias, a assistência social ouviu 50. Nenhuma sabia de pendência. Em 31 casos, a pendência era de um parente com o mesmo sobrenome no endereço.
6. A lei municipal do auxílio não prevê corte por dívida.

Escreva uma página: o contexto corrigido, a resposta sobre o culpado, o que fazer esta semana e o que mudar no desenho para que isso não se repita.

::: solucao
**O contexto corrigido.** Falta uma pessoa. Entre o Benefício e o Banco Pagador há Neide, que recebe o arquivo, consulta uma lista de dívidas da Fazenda e envia outro arquivo. A seta "Benefício envia pagamentos ao Banco" é falsa. São duas setas, com uma decisão no meio, e um vizinho a mais: a lista de dívidas.

**"O culpado."** A pergunta está mal posta, e a página precisa dizer isso com respeito. Neide cumpriu um pedido e não o escondeu. O pedido veio de quem tinha cargo, sem registro e sem apoio na lei. O time do Benefício disse a verdade e não conferiu a chegada: a ficha da seta não tinha o campo "como saberíamos". O banco também disse a verdade. Doze mil saíram, 11.360 chegaram, e **ninguém tinha o trabalho de comparar os dois números**. Esse é o buraco.

**Esta semana.** (a) Pagar as 640 famílias, sem exigir que cada uma prove nada. A lei não prevê o corte, e o ônus é do município; a procuradoria confirma a forma. (b) Suspender o filtro. (c) Verificar os meses desde 2023: março foi o mês em que alguém reclamou, e nada diz que foi o primeiro. (d) Avisar as famílias em linguagem clara, com um telefone que atende. (e) Proteger Neide de virar bode expiatório, por escrito.

**No desenho.** Neide entra enquanto o passo existir. Se ele for abolido, ela sai, e a data fica registrada. Cada seta de pagamento ganha o par de conferência: quantos saíram, quantos chegaram, quem compara e em que hora. A lista de afetados passa a ter uma linha: "família que deixa de receber e não sabe por quê".

**O que não se sabe.** Os 31 casos vêm de 50 famílias ouvidas, e não sabemos como foram escolhidas. Se forem uma amostra ao acaso, algo entre metade e três quartos dos cortes podem ter atingido a pessoa errada. Mesmo que fosse zero, o corte continuaria sem base na lei. O número ajuda a dimensionar, e não decide.

**Respostas defensáveis que divergem.** Desenhar Neide como parte do Benefício, e não como vizinha, é aceitável se a resposta disser que ela passa a responder ao mesmo time. Recomendar a automação da conferência também. Automatizar o **filtro** não é: seria dar velocidade a uma regra ilegal.

**Critérios de correção (10 pontos).** Acha o elo humano e separa as duas setas: 2. Recusa a busca de culpado sem apagar responsabilidades: 2. Nota que ninguém comparava os totais: 2. Põe o pagamento às famílias em primeiro lugar e sem exigir prova: 2. Pergunta pelos meses anteriores: 1. Trata os 31 casos com o cuidado da amostra: 1. Perde 3 pontos quem propuser um contexto novo sem Neide.
:::

## Para usar na segunda-feira: seis perguntas
1. Qual linha o nosso desenho usa: responsabilidade, experiência ou dado?
2. Quem começa a conversa e nós nunca listamos?
3. Dois vizinhos nossos dependem da mesma coisa?
4. Quem consegue mudar o comportamento do nosso sistema sem nos pedir?
5. O nome ao lado de cada caixa atende no sábado?
6. Quem é afetado e não tem seta?

## Uma pesquisa pequena e viável
**Pergunta.** Duas listas feitas em separado revelam vizinhos que a reunião conjunta não revela?

**Método.** Em doze sistemas de uma organização, sorteie seis para a reunião de costume e seis para o roteiro com listas em silêncio. Depois, monte para cada sistema uma lista de referência a partir do que se pode observar: chamadas registradas na rede, contratos, arquivos trocados e uma entrevista com quem fica de plantão.

**Dado.** A proporção da lista de referência encontrada por cada grupo, o tempo gasto e a diferença entre a estimativa de faltantes e a falta real.

**Ameaças.** A lista de referência também esquece o que é feito em papel ou por telefone, e favorece quem lembra de máquinas. Doze sistemas são poucos para um efeito pequeno. As pessoas do segundo grupo sabem que participam de algo novo e podem se esforçar mais.

**O que daria para concluir.** Se a estimativa errar sempre para menos, o teorema do piso está se mostrando na prática, e o tamanho do erro vira um fator de correção para aquela organização. Se as listas não acharem nada a mais, o roteiro é uma hora perdida, e a reunião de costume serve.

# lembrar
## O debate por trás de uma caixa só
**A fronteira existe ou é traçada?** Para quem opera, ela existe: há um portão, um contrato, um telefone. Para Ulrich, ela é sempre um julgamento de alguém, com ganhadores e perdedores [@ulrich2005]. As duas posições se encontram em um ponto prático. Mesmo quem acredita que a linha é um fato precisa escrever qual linha usou. E mesmo quem acredita que ela é uma escolha precisa de um telefone que atenda no sábado.

**Um passo ou mais?** O C4 para nos vizinhos diretos, para que a conversa caiba em uma página. A pesquisa sobre dependências na internet mostra que o segundo passo muda o tamanho do estrago [@kashaf2018]. O regulador financeiro pede notícia do subcontratado. Três exceções escritas, como as desta aula, são um acordo entre a clareza e o risco. Outra equipe pode traçar o acordo em outro lugar.

**Desenhar ou extrair?** Registros de rede e catálogos de sistemas podem gerar parte do contexto sozinhos, e o próprio autor do C4 cita catálogos como fonte [@c4dfaq]. O que sai daí é o que as máquinas trocam. Neide, do caso de Serra Clara, não aparece em registro de rede nenhum.

## O que está em aberto
**Quanto do contexto real as equipes conhecem?** Não encontramos, nesta busca, estudo que compare o contexto desenhado por equipes com o observado. *Como investigar:* a pesquisa pequena da parte anterior, em mais de uma organização. *Ameaça:* só se observa o que deixa rastro.

**Escrever quem responde encurta a parada?** É a recomendação central, e falta medida. *Como investigar:* compare o tempo entre a detecção e o primeiro contato certo, antes e depois de publicar a página, em muitos incidentes. *Ameaça:* a equipe que publica a página já é mais organizada, e o ganho pode vir disso.

**Como mostrar dependência comum sem encher a figura?** Uma caixa tracejada resolve um caso. Com oito vizinhos e quatro nuvens, a figura some. *Como investigar:* dê a pessoas do plantão a mesma informação em figura, em tabela e nas duas, e meça quem acha primeiro o ponto comum.

## O que faria esta aula mudar de conselho
- Um estudo que mostrasse equipes com contexto desenhado demorando o mesmo, ou mais, para achar o responsável em uma parada tiraria força da recomendação central.
- Se a norma do Banco Central mudar o que se exige sobre subcontratados, a segunda exceção muda com ela. A versão lida é a vigente em 29 de dezembro de 2026.
- Se as listas independentes não revelarem vizinhos novos em organizações de verdade, a conta dos que faltam vira curiosidade.

## Se você guardar quatro frases
1. A linha em volta da caixa diz quem responde; escreva isso embaixo dela.
2. Vizinho direto é suficiente para saber por onde o problema entra, e insuficiente para saber o que cai junto.
3. O defeito mais comum é esquecer: duas listas em silêncio, de pessoas diferentes, contam quantos faltam.
4. Quem é afetado e não tem seta também entra na página.
