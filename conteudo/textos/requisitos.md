# ideia
## A frase escrita é a menor parte do requisito
"A conta é aberta em um dia útil." Na primeira passada, essa frase ganhou um número, R1, e algumas ligações. Olhe agora para o que muda quando Helena pede para contar desde o primeiro envio. A frase continua idêntica. O que mudou foi o sentido de "um dia", e com ele o trabalho de duas equipes e o número que a diretoria publica.

Um requisito, portanto, tem mais peças do que o texto. Nesta aula ele é um conjunto de cinco, e a mudança pode entrar por qualquer uma.

::: definicao Requisito vivo
Um requisito é formado por um **enunciado** (o que deve ser verdade), um **critério** (como se confere), uma **versão com data** (desde quando este é o sentido), uma **autoridade** (quem pode mudar) e suas **ligações** (o que foi construído e testado por causa dele). Ele está vivo enquanto alguém responde pelas cinco peças.
:::

A definição é da aula. Ela serve para achar o que falta. R2, "a regra usada fica gravada", tinha enunciado e ligação com um desenho. Faltava o critério, e por isso ninguém percebeu a ausência do teste: não havia uma frase dizendo como se confere.

Com as cinco peças à vista, "o requisito mudou" deixa de ser uma notícia só.

| o que mudou | exemplo no Alameda | quem precisa saber primeiro |
|---|---|---|
| enunciado | um dia útil vira dois | quem prometeu e quem recebe a promessa |
| critério | conta-se do primeiro envio | quem mede e quem publica |
| autoridade | a regra passa a ser do risco | quem aprovava antes |
| ligação | o relógio virou um serviço à parte | quem testa |
| situação | R1 deixou de valer | todos os que ainda constroem por causa dele |

A segunda linha é a mais traiçoeira. Ela não altera uma palavra do texto, e muda todos os números que saem dele.

## O que o TOGAF põe no centro do ciclo
No desenho do ADM, a gestão de requisitos fica no meio, ligada a todas as fases. A parte pública de conceitos do padrão a descreve em uma linha: ela conduz o tratamento dos requisitos de arquitetura ao longo de todo o ciclo [@togaf10, seção 3.4]. Os passos detalhados estão em outro volume, que não foi lido para esta aula.

Há uma segunda menção, mais útil do que parece. Entre as gavetas do repositório de arquitetura existe uma só para requisitos, com a visão dos que foram **autorizados** e combinados com o fórum de arquitetura [@togaf10, seção 3.11]. O adjetivo carrega uma ideia política: um pedido e um requisito são coisas diferentes, e o que separa um do outro é uma autorização.

Daí sai uma sequência de situações, montada pela aula:

1. **Pedido.** Alguém quer algo. Ainda não obriga ninguém.
2. **Autorizado.** Quem tem alçada disse sim, com critério de conferência.
3. **Em mudança.** Há uma versão nova em análise. A antiga ainda vale.
4. **Atendido.** Existe prova, e alguém assinou.
5. **Retirado.** Deixou de valer, com data e motivo.

A frase de Helena no corredor é um pedido. Se uma pessoa da equipe a ouvir e começar a mexer no relógio, o banco terá um requisito que ninguém autorizou. Se Iara a tratar como barulho de corredor, terá perdido um pedido legítimo de quem patrocina o trabalho. O número, a data e a situação servem para que nenhuma das duas coisas aconteça em silêncio.

## Meta, requisito e decisão se misturam até na mão de especialistas
Wilco Engelsman e Roel Wieringa testaram uma linguagem que ligava metas de negócio a peças de arquitetura. No primeiro caso, os arquitetos de uma organização de 3.000 pessoas usaram bem as ideias de interessado, meta e decomposição. A ideia de requisito, não. Eles escreviam como requisito coisas que eram metas, como melhorar o uso de técnicas de marketing [@engelsman2012, p. 314]. A dupla acabou retirando a distinção da linguagem: requisito passou a ser uma meta **atribuída a uma peça** da arquitetura [@engelsman2012, p. 316].

São dois casos, e um dos autores criou a linguagem que estava sendo avaliada. Ainda assim, a solução é boa para usar em reunião. Diante de uma frase da lista, pergunte: *que peça responde por isto?*

- "Abrir contas mais depressa" não aponta peça nenhuma. É uma meta.
- "O relógio conta desde o primeiro envio" aponta uma peça e se confere. É um requisito.
- "Usaremos o calendário do Banco Central para saber o que é dia útil" é uma decisão. Ela atende ao requisito e poderia ser outra. O lugar dela é um registro, como em [aula:adr].

Misturar as três encarece a mudança. Se a escolha do calendário estiver escrita como requisito, trocá-la vai exigir a assinatura da patrocinadora. Se a promessa ao cliente estiver escrita como decisão técnica, a equipe vai se sentir livre para alterá-la.

## O requisito também é um lugar de poder
Uma tradição inteira da área trata requisitos como algo a **descobrir**: estão lá fora, e o trabalho é perguntar bem. Outra tradição discorda desde cedo. Em 1998, Stephen Andriole escreveu que a gestão de requisitos é um processo político, e não técnico. Ela serve para controlar expectativas e para espalhar ou concentrar a culpa pelo que der errado [@andriole1998]. É um texto de opinião, de três páginas, e foi lido aqui só no resumo.

Alastair Milne e Neil Maiden deram forma à ideia. Para eles, poder é uma relação, e não uma posse. Vale por três caminhos: vencer uma disputa aberta, decidir **o que entra na pauta** e moldar o que as pessoas consideram normal querer [@milne2011]. O segundo caminho tem uma origem conhecida. Peter Bachrach e Morton Baratz mostraram, em 1962, que quem estuda só as decisões tomadas deixa de ver as que foram impedidas de aparecer. Criar ou reforçar barreiras para que um conflito não venha a público também é exercer poder [@bachrach1962, seção III].

Aplique os três à folha de Iara.

| caminho | como aparece em requisitos | sinal na folha |
|---|---|---|
| vencer a disputa | duas áreas querem coisas opostas, e uma leva | uma versão nova com assinatura |
| controlar a pauta | o pedido de uma área "ainda não foi analisado" há quatro meses | pedidos parados, sem resposta e sem dono |
| moldar o normal | ninguém pergunta quanto tempo a pessoa espera para juntar documentos | nada. O assunto não aparece |

A terceira linha é a mais difícil, porque uma folha só mostra o que alguém escreveu. A espera antes do pedido completo durou três dias no caso da primeira passada, e nenhum requisito falava dela. Ninguém a escondeu de propósito. O modo de medir já vinha pronto, e quem mede do pedido completo não vê o que acontece antes.

Milne e Maiden acrescentam um incômodo para quem faz arquitetura: a pessoa que analisa requisitos costuma se imaginar neutra, fora da disputa. Ela responde a alguém, e o tamanho do trabalho dela foi definido por alguém [@milne2011]. Iara foi contratada pela área de Helena. Quando ela diz "é só uma análise de impacto", as operações escutam "a área de Helena está medindo o nosso trabalho". A folha não resolve isso. O que ajuda é deixar visível a regra: todo pedido recebe a mesma análise, inclusive os de quem paga o salário da arquiteta.

## O que fica com as aulas vizinhas
- **O elo entre tarefa, código e teste.** O caminho fino, da necessidade à linha de código, é de [aula:rastrearmudanca]. Lá estão também os estudos sobre quanto a rastreabilidade ajuda. Aqui o assunto é o requisito que muda e quem decide sobre ele.
- **Escrever um bom critério.** Os cenários com número estão em [aula:atributos].
- **A primeira promessa.** Como negociar escopo e relógio antes de assinar é de [aula:fasea].
- **Conferir o que foi construído.** A verificação e o aceite com evidência são de [aula:faseg].
- **Decidir entre ajuste e ciclo novo.** É a pergunta de [aula:faseh]. Muitas mudanças de requisito a acionam.
- **Guardar as versões e achar a que valia no dia.** É o tema da próxima aula, [aula:repositorio].

# imagine
## O que a porta ensina e o que ela esconde
A marceneira acerta em seguir o caminho. A medida nova entra por uma ponta, e desenho, corte e teste são revistos em ordem. Acerta também na dúvida sobre a dobradiça: ela só sabe responder se tiver anotado de onde veio cada peça.

A imagem esconde três coisas.

**O momento.** Antes do corte, mudar de 80 para 90 custa um traço de lápis. Depois, custa uma folha de madeira. Na vida de um requisito existe um dia assim, e quase nunca ele é anunciado. Vale perguntar em voz alta: *a partir de quando isto deixa de ser lápis?*

**Quem ligou.** A marceneira atende uma pessoa só. No banco, quem liga para mudar a medida pode não ser quem mora na casa, nem quem paga, nem quem vai passar pela porta com uma cadeira de rodas. As três têm razão para telefonar, e só uma pode autorizar.

**A versão da medida.** Se a pessoa ligar e o ajudante anotar 90 em um papel, o bilhete com 80 continua na bancada. Os dois são verdadeiros, cada um no seu dia. A porta sai errada quando duas mãos trabalham com bilhetes diferentes, e ninguém errou a conta. É a falha que a primeira passada mostrou com o canal e o painel.

# preveja
## "Quanto os requisitos mudam?" tem três respostas certas
A pergunta da folha era sobre quatro itens. Antes dela existe outra, que aparece em todo começo de projeto: quanto isto vai mudar? Dois estudos detalhados respondem, e à primeira vista se contradizem.

Nurie Nurmuliani, Didar Zowghi e uma colega acompanharam uma versão de um produto por 16 meses. Foram 78 pedidos de mudança, dos quais 42 alteravam requisitos. A taxa média ficou em 6%, que a equipe considerou tolerável, com um pico de 16,85% em maio, quando as revisões do texto estavam terminando [@nurmuliani2004, p. 32-33].

Sharon McGee e Des Greer acompanharam um sistema para um órgão público, também por 16 meses. Registraram 282 mudanças em 240 requisitos. **Só 40 requisitos chegaram ao fim sem nenhuma** [@mcgee2012, p. 142, 146]. O trabalho com as mudanças somou 2.405,5 dias, de um total de 4.222: 57%.

Seis por cento em um, 83% no outro. Os projetos são diferentes, e a conta também. O primeiro divide as mudanças do período pelo total de requisitos daquele período e tira uma média. O segundo olha o projeto inteiro e pergunta quantos requisitos foram tocados ao menos uma vez.

::: exemplo Um projeto, três medidas
Vinte requisitos, dez meses. Um deles muda todo mês, e os outros 19 ficam parados. A média mensal é de 1 em 20, ou 5%. No projeto todo, foram 10 mudanças para 20 requisitos, 50%. E foi tocado 1 requisito em 20, de novo 5%, por outro motivo. Agora suponha que cada mudança caia em um requisito diferente. As duas primeiras medidas não se mexem. A terceira vai a 50%.
:::

A terceira medida separa duas situações que pedem reações opostas. Dez mudanças no mesmo lugar dizem que **aquela** promessa nunca foi entendida, e a saída é parar e conversar. Dez mudanças espalhadas dizem que o assunto todo ainda está sendo aprendido, e a saída é entregar em pedaços menores. Quem leva à diretoria só "tivemos dez mudanças" esconde a diferença.

## Onde a mudança custa mais, e quem a pede
A intuição costuma culpar o cliente indeciso. Os dados de McGee e Greer mostram um retrato menos cômodo. Eles separaram as mudanças pela origem.

| origem | mudanças | dias de trabalho, no total | custo mediano |
|---|---|---|---|
| a organização mudou | 27 | 702 | o maior |
| a visão do produto mudou | 24 | 436 | o segundo |
| o requisito estava mal especificado | 182 | 1.156,5 | menor |
| a solução técnica mudou | 36 | 81 | o menor |

Os totais vêm da tabela dos autores [@mcgee2012, p. 143, 145]. Leia com cuidado: as mudanças vindas da organização eram poucas, caras e valiosas. As que nasceram de especificação eram muitas, baratas uma a uma, e somaram quase a metade dos dias. Metade de todas as mudanças teve valor muito baixo para o cliente [@mcgee2012, p. 144].

Há um número que muda a conversa sobre culpa. Quando uma mudança envolvia um só grupo, o custo mediano era de 2 dias. Com dois grupos, 4. Com três ou mais, 10 [@mcgee2012, p. 145]. O estudo não prova que as pessoas a mais causem o custo; mudanças grandes naturalmente atraem mais gente. Serve de aviso mesmo assim: **o número de assinaturas necessárias já é uma estimativa grosseira do tamanho.**

E mais uma previsão que falha. Pergunte a uma equipe que requisitos vão mudar mais, e ela apontará os complicados e os novos. Naquele projeto, complexidade e novidade não previram nada de modo consistente. O que acompanhou a mudança foi a **dependência**, isto é, com quantos outros o requisito se ligava, com correlação de 0,587 [@mcgee2012, p. 147]. É um projeto só, medido por quem trabalhava nele. A pista combina com a folha de Iara: os requisitos com mais ligações merecem mais cuidado antes de assinar, porque vão mudar mais e arrastar mais.

## Riscar da lista não tira da cabeça
Helena cancela um requisito. Alguém escreve "não fazer" ao lado e deixa a linha na folha, para memória. Parece inofensivo.

Lucas Gren e Richard Berntsson Svensson montaram seis experimentos sobre isso. Um grupo estimou quatro requisitos. Outro estimou cinco. O terceiro recebeu os mesmos cinco, com o aviso de que o último **não deveria** ser feito. O terceiro grupo tinha o mesmo trabalho do primeiro. Nas turmas de estudantes, a média do primeiro ficou em 4,4 semanas, a do segundo em 5,9 e a do terceiro em 9,4 [@gren2021, p. 19-20]. O requisito cancelado pesou mais do que um requisito de verdade.

Com gente experiente o efeito apareceu e foi menor. Os autores resumem: o excesso ficou por volta do dobro da proporção de itens obsoletos, com margem larga de incerteza [@gren2021, p. 1]. [aula:impactoesforco] usa o mesmo estudo para falar de notas.

O resultado parece contrariar o conselho da primeira passada, de guardar a versão 1. Não contraria, mas obriga a ser mais preciso. A versão antiga precisa existir, e precisa estar **em outro lugar** na hora de estimar. Quem calcula o impacto recebe a lista do que vale. Quem investiga o passado abre o histórico.

# rodar
## O que a análise de impacto consegue ver
Iara segue as ligações com o dedo: R1, depois D1 e D2, depois T1 e T2. Escreva isso como regra. Chame de **alcance** de um requisito tudo a que se chega andando pelas ligações, um passo depois do outro.

::: definicao Alcance e omissão
O **alcance registrado** de um requisito é o conjunto de itens a que se chega pelas ligações da folha. O **alcance real** é o conjunto de itens que precisam ser revistos quando ele muda. Uma **omissão** é um item do alcance real que não está no registrado.
:::

::: teorema Uma ligação perdida esconde tudo o que vinha depois dela
Suponha que cada item só tenha um caminho até o requisito. Se a ligação que chega a um item não foi anotada, esse item e todos os que dependem dele somem do alcance registrado.
:::

::: demonstracao
Um item está no alcance registrado quando existe um caminho todo anotado do requisito até ele. Se o caminho é único e uma de suas ligações falta, nenhum caminho completo existe para o que vem depois dela. Logo, nenhum desses itens é alcançado.
:::

A consequência prática está na ordem em que se confere uma folha. A ligação R1 para D1 sustenta dois itens, D1 e T1. A ligação D1 para T1 sustenta um. **Comece a conferir pelas ligações mais perto do requisito.** Um erro ali custa mais.

Quanto custa um pouco de descuido? Suponha que cada ligação tenha sido anotada com a mesma chance, sem que uma influencie a outra. D1 é achado com chance $p$, e T1 só com $p \times p$, porque depende das duas. Somando os dois ramos, o número esperado de itens achados é $2p + 2p^2$, e a chance de achar os quatro é $p^4$.

| ligações anotadas | itens achados, de 4 | chance de achar todos |
|---|---|---|
| 100% | 4,0 | 100% |
| 95% | 3,7 | 81% |
| 90% | 3,4 | 66% |
| 80% | 2,9 | 41% |

Uma folha com 90% das ligações certas parece ótima. Em uma de cada três mudanças, ela deixa algo para trás. O modelo é otimista em um ponto: na vida real as falhas andam juntas, porque a mesma semana corrida produz várias. Ele é pessimista em outro: alguém pode lembrar o que a folha esqueceu. [aula:rastrearmudanca] faz a conta para uma cadeia comprida.

```svg alt="R1 no alto ligado a D1 e depois a T1; a ligação de R1 a D2 está tracejada em vermelho, e D2 e T2 aparecem apagados" legenda="Uma ligação não anotada, perto do requisito, esconde dois itens. A ligação de D2 para T2 está certa e não ajuda ninguém."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M110 66L110.0 89.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M110 98L105.0 89.0L115.0 89.0z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M110 66L110 98"/></circle><path d="M110 146L110.0 169.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M110 178L105.0 169.0L115.0 169.0z" fill="#a9bdd3"/><path d="M290 66L290.0 89.0" stroke="#fb8b8b" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/><path d="M290 98L285.0 89.0L295.0 89.0z" fill="#fb8b8b"/><path d="M290 146L290.0 169.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M290 178L285.0 169.0L295.0 169.0z" fill="#a9bdd3"/><rect x="40" y="18" width="320" height="48" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200.0" y="47.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">R1, versão 1</text><rect x="40" y="98" width="140" height="48" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="110.0" y="127.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">D1 relógio</text><rect x="220" y="98" width="140" height="48" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 5"/><text x="290.0" y="127.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">D2 status</text><rect x="40" y="178" width="140" height="48" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="110.0" y="207.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">T1 feriado</text><rect x="220" y="178" width="140" height="48" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 5"/><text x="290.0" y="207.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">T2 atraso</text><text x="302" y="88" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">faltou</text><text x="110" y="254" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">aparecem na análise</text><text x="290" y="254" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">somem os dois</text></svg>
```

## A mudança não para onde a folha termina
A folha mostra as ligações entre um requisito e as peças. Faltam as ligações entre requisitos. Mudar R1 para contar do primeiro envio mexe em um acordo de atendimento que supõe um dia, em um painel de outra área e, talvez, em R2, porque a regra gravada agora precisa incluir a data do primeiro envio.

A engenharia mediu esse contágio em grande escala. Monica Giffin e colegas examinaram 41.500 pedidos de mudança feitos em oito anos de projeto de um sistema de sensores. Só 48,2% dos pedidos propostos foram de fato realizados. As áreas do sistema tinham temperamentos diferentes: algumas absorviam mudanças, outras as **multiplicavam**. O pico de atividade veio tarde, puxado pelo retrabalho descoberto na integração e nos testes [@giffin2009].

Só o resumo foi lido, e é um projeto. Ele traz duas perguntas prontas para a folha. A primeira: que peça nossa multiplica? No Alameda, o candidato é o relógio, porque atendimento, painel, avisos e relatórios contam a partir dele. A segunda: quantos pedidos nossos **não** foram feitos? Se mais da metade dos pedidos de um projeto real morre no caminho, uma folha em que todo pedido foi aceito conta uma história incompleta. Os recusados estão em algum lugar, talvez na memória de quem ouviu um não.

## Durante a troca, o número publicado mede a troca
Volte ao erro da primeira passada: o canal com a versão 2 e o painel com a 1. Agora suponha que ninguém tenha errado. O banco trocou a definição aos poucos, uma agência por vez, como costuma ser. O painel mostra a média de todas.

Na versão 1, o prazo médio é de 1 dia. Na versão 2, começa em 4. Enquanto a troca avança, a equipe também melhora o serviço de verdade, ajudando as pessoas a completar o pedido. Os números são inventados.

| mês | pedidos já contados pela versão 2 | prazo real pela versão 2 | número no painel |
|---|---|---|---|
| março | 0% | 4,0 | 1,0 |
| abril | 25% | 3,7 | 1,7 |
| maio | 60% | 3,3 | 2,4 |
| junho | 100% | 3,0 | 3,0 |

A espera das pessoas caiu um dia inteiro. O painel triplicou. Quem olhar só a última coluna vai pedir explicações à equipe que acabou de fazer um bom trabalho.

A conta de cada linha é uma mistura: em maio, $0{,}40 \times 1 + 0{,}60 \times 3{,}3 = 2{,}38$. A mistura depende de duas coisas, do serviço e da fração já trocada. Com um número só, é impossível separá-las.

```svg alt="Duas linhas de março a junho: a espera real desce de 4 para 3 dias; o número no painel sobe de 1 para 3. As duas se encontram em junho" legenda="Números inventados. Enquanto a definição é trocada aos poucos, a linha tracejada sobe por causa da troca, e a cheia desce por causa do trabalho."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M44 40V220H380" fill="none" stroke="#64748b" stroke-width="1.5"/><text x="34" y="183" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><path d="M44 178H380" stroke="#334155" stroke-width="1"/><text x="34" y="141" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><path d="M44 136H380" stroke="#334155" stroke-width="1"/><text x="34" y="99" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><path d="M44 94H380" stroke="#334155" stroke-width="1"/><text x="34" y="57" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><path d="M44 52H380" stroke="#334155" stroke-width="1"/><path d="M70 52 L160 65 L250 81 L340 94" fill="none" stroke="#34d399" stroke-width="3.5"/><circle cx="70" cy="52" r="5" fill="#34d399"/><circle cx="160" cy="65" r="5" fill="#34d399"/><circle cx="250" cy="81" r="5" fill="#34d399"/><circle cx="340" cy="94" r="5" fill="#34d399"/><path d="M70 178 L160 149 L250 119 L340 94" fill="none" stroke="#facc15" stroke-width="3.5" stroke-dasharray="8 5"/><circle cx="70" cy="178" r="5" fill="#facc15"/><circle cx="160" cy="149" r="5" fill="#facc15"/><circle cx="250" cy="119" r="5" fill="#facc15"/><circle cx="340" cy="94" r="5" fill="#facc15"/><text x="70" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">mar</text><text x="160" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">abr</text><text x="250" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">mai</text><text x="340" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">jun</text><text x="72" y="36" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">espera real, em dias</text><text x="116" y="196" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">número no painel</text></svg>
```

Há duas saídas honestas. **Trocar tudo em uma data**, e desenhar um risco no gráfico naquele dia. Ou **publicar as duas séries** pelo tempo da troca, cada uma com a sua versão no título. A segunda custa mais e permite recalcular o passado: se os pedidos antigos guardam a data do primeiro envio, dá para saber quanto seria a versão 2 em março. Sem esse dado, não há série antiga para comparar, e o banco precisa dizer isso.

O problema não é de principiante. Em ensaios clínicos, a regra do estudo muda no meio e precisa ser aprovada de novo em cada lugar. Kenneth Getz e colegas reuniram dados de 950 protocolos e 2.188 mudanças. Entre a primeira e a última aprovação de uma mesma mudança, os centros trabalharam com **versões diferentes por 215 dias**, em média, e por 140 na mediana [@getz2023, p. 11]. São empresas que vivem de cumprir protocolo. Na média, nem elas trocam tudo no mesmo dia.

## O pedido que ninguém faz porque custa pedir
Imagine agora que o relógio foi feito por uma empresa contratada. Mudar R1 vale 100 para o banco, em alguma unidade de dinheiro. O trabalho custa 40 à empresa. O ganho conjunto é de 60, e a mudança deveria sair.

Antes da assinatura, três empresas disputariam o serviço, e o preço ficaria perto de 40. Depois, só uma pode fazer. O preço será decidido na conversa, em algum ponto entre 40 e 100. Até aqui, é uma briga sobre quem fica com o ganho. Falta o atrito: pareceres, reuniões, aditivo, semanas de espera. Chame de $k$ esse custo somado dos dois lados.

::: lema O atrito mata as mudanças pequenas e boas
Seja $v$ o valor da mudança, $c$ o custo de fazê-la e $k$ o custo de combiná-la. Se as duas partes só aceitam o que não as deixa pior, a mudança acontece quando $v \ge c + k$. Toda mudança com valor entre $c$ e $c + k$ criaria riqueza e não acontece.
:::

::: demonstracao
O que há para dividir é $v - c - k$. Se isso é negativo, qualquer preço deixa ao menos uma das partes pior do que se nada mudasse, e ela recusa. Se é zero ou positivo, existe um preço que serve às duas. Entre $c$ e $c+k$, o ganho antes do atrito, $v - c$, é positivo, e depois dele, negativo.
:::

Com $c = 40$ e $k = 25$, uma melhoria que vale 60 fica de fora. Ninguém a recusou em reunião. Ela nem virou pedido, porque quem a imaginou já sabia que não compensava. Somadas, essas ausências não aparecem em relatório nenhum.

O atrito foi medido em estradas. Patrick Bajari, Stephanie Houghton e Steven Tadelis estudaram contratos de pavimentação que precisaram ser renegociados depois de assinados. O custo de adaptação ficou entre **7,5% e 14% do lance vencedor**, bem mais do que a margem de lucro atribuída a informação privada e a poder de mercado [@bajari2014]. É uma estimativa por modelo, para um tipo de obra, e foi lida só no resumo. Ela sugere onde procurar: muita gente negocia com empenho o preço do que está no contrato e esquece de negociar **como se muda** o contrato.

Dentro de uma empresa também há $k$. Ele se paga em formulários, comitês e humilhações pequenas. Quando uma área para de pedir, a paz pode ser só isso.

Daí nasce uma escolha que parece jurídica e é de arquitetura. Bajari e Tadelis mostraram, em um modelo de contratos de obra, que quem compra paga para detalhar o projeto e escolhe entre duas coisas boas: dar ao fornecedor o incentivo de economizar ou gastar menos com renegociação depois. A conclusão deles é que, **quanto mais complexo o projeto, mais o contrato por custo reembolsado ganha do preço fechado** [@bajari2001]. Só o resumo foi lido. A tradução para requisitos é da aula: preço fechado supõe requisito fechado. Contratar por preço fechado algo que ninguém sabe descrever é comprar uma disputa para daqui a seis meses.

## Analisar um pedido por vez ou juntar vários?
Cada análise de impacto tem um custo de abertura: reunir gente, lembrar onde tudo está, abrir a folha. Se os pedidos chegam um a um, a equipe vive interrompida. Se esperam a reunião do trimestre, envelhecem.

Suponha 4 pedidos por mês. Abrir uma rodada custa 6 horas, qualquer que seja o número de pedidos. Cada pedido parado custa 3 horas por mês, em trabalho feito sobre algo que vai mudar. Com uma rodada a cada $T$ meses, um pedido espera em média $T/2$. O custo mensal é $6/T + 4 \times 3 \times T/2$.

| uma rodada a cada | abertura, em horas por mês | espera, em horas por mês | total |
|---|---|---|---|
| semana (0,25 mês) | 24 | 1,5 | 25,5 |
| quinzena (0,5) | 12 | 3 | 15 |
| mês (1) | 6 | 6 | 12 |
| dois meses (2) | 3 | 12 | 15 |
| trimestre (3) | 2 | 18 | 20 |

O ponto mais baixo é o mês, onde as duas parcelas se igualam. É a mesma conta de raiz quadrada de [aula:adrvivo], e a curva é larga no fundo: quinzena e dois meses empatam. Os números são inventados. O que se aproveita é o método, e um atalho: **se a espera custa muito mais do que a abertura, você está juntando demais.** Pedidos que mexem em algo prestes a virar corte saem da fila e são vistos no dia.

## Quem perde e quem ganha com uma mudança de relógio
O mesmo pedido, olhado por quatro pessoas. O caso é fictício.

- **Helena, patrocínio.** Quer mostrar a espera inteira, porque recebe as reclamações. Se o número piorar no trimestre da avaliação dela, terá de explicar.
- **Nádia, equipe.** Aprovaria a ideia em outro mês. A conta chega com o time comprometido até junho.
- **Rita, risco.** Prefere qualquer relógio, desde que seja um. Dois números para o mesmo prazo são o que uma auditoria acha primeiro.
- **Osvaldo, operações.** A bonificação da área depende do prazo medido. Com a versão 2, a meta passa a incluir dias em que o pedido está nas mãos do cliente.

Ninguém mentiu, e ninguém é vilão. Osvaldo vai dizer, na reunião, que "a versão 2 é tecnicamente arriscada". É possível que acredite nisso. Se Iara responder com argumentos técnicos, vai ganhar a discussão e perder a mudança, porque a objeção verdadeira continua sem nome.

A saída é escrever a consequência na própria análise: "a meta de operações usa este relógio; mudar o relógio sem mudar a meta cobra da área uma espera que ela não controla". A frase não acusa. Ela leva à mesa um interesse legítimo, com o mesmo tamanho de letra dos itens técnicos. A decisão passa a ter duas partes, o relógio e a meta, e as duas têm dono.

# linhas
## Seis linhas, lidas por quem vai assinar
A primeira passada comentou a folha linha a linha, pensando em quem constrói. Leia de novo com os olhos de quem assina o aceite.

**"R1, conta em um dia útil: deu origem aos desenhos D1, relógio, e D2, status."** Falta a versão. "R1" sozinho é um endereço que aponta para coisas diferentes conforme o dia. "R1, versão 1, desde 10 de janeiro" aponta para uma. O número do requisito nunca é reaproveitado, nem quando ele morre: um R1 novo com outro sentido faria todo documento antigo mentir.

**"R2, a regra usada fica gravada: deu origem ao desenho D3, arquivo."** O verbo "fica gravada" esconde três perguntas. Por quanto tempo? Quem consegue ler? Serve para provar o quê? Sem isso, D3 pode atender ao texto e não servir para nada. Um requisito sem critério passa em qualquer conferência.

**"D1, relógio: conferido pelo teste T1, pedido feito em feriado."** Um teste cobre um pedaço. T1 prova o feriado. Não prova fim de semana, virada de ano nem pedido feito às 23h59. A ligação "conferido por" deveria dizer que parte do requisito ficou coberta.

**"D2, status: conferido pelo teste T2, confirmação que chega atrasada."** Esta é a linha que Nádia usou para defender a folha. Lida de trás para a frente, ela diz o que se perde ao cortar um teste. Em semana de aperto, alguém vai propor o corte. A resposta sai em uma frase, sem drama: "este é o único que prova o prazo quando a confirmação atrasa".

**"D3, arquivo: nenhum teste anotado."** Há duas leituras: ninguém testou, ou alguém testou e não anotou. A folha não distingue. Trate as duas como ausência até aparecer o resultado. E escreva quem vai atrás.

**"Aceite: vai assinado com os resultados de T1 e T2."** A assinatura cobre o que está na folha. Uma forma honesta seria: "aceito R1, versão 1, com as provas T1 e T2. **R2 está sem prova.** Prazo para o teste: dia 20, com Nádia. Quem assume o risco até lá: Rita." O aceite com ressalva é um documento melhor do que o aceite limpo que esconde um buraco.

## Que tipo de mudança é esta?
No estudo de Nurmuliani, dos 42 pedidos que mexiam em requisitos, 37 faziam uma coisa só: 21 acrescentavam, 8 retiravam e 8 reescreviam [@nurmuliani2004, p. 34-35]. Os outros 5 misturavam. A maioria das reescritas servia para esclarecer o texto, sem mudar o sentido.

Um esclarecimento e uma mudança de sentido chegam com a mesma cara: alguém editou a frase. O tratamento precisa ser diferente.

| tipo | pergunta que o identifica | o que acontece com a versão | quem decide |
|---|---|---|---|
| esclarecimento | alguém que já atendia continua atendendo? | a mesma, com nota e data | quem cuida da lista |
| mudança de critério | o mesmo caso agora dá outro número? | nova | a autoridade do requisito, com quem publica o número |
| acréscimo | existe caso que antes não era tratado? | requisito novo, com número próprio | quem autoriza escopo e verba |
| retirada | alguém deixa de receber algo? | encerrada, com motivo | quem autorizou a entrada |

Teste a primeira pergunta com o pedido de Helena. A pessoa que esperou de 1 a 5 era atendida em 1 dia. Pela regra nova, levou 4 e ficou fora do prazo. Quem atendia deixou de atender. **É uma mudança de critério, mesmo que o texto continue igual.**

A quarta linha costuma ser pulada. Retirar parece dar menos trabalho e tem dois custos escondidos. Alguém contava com aquilo, e ninguém perguntou. E as peças construídas para atendê-lo continuam lá, sendo mantidas por causa de um requisito que morreu. Toda retirada pede a mesma pergunta do dedo na folha: o que nasceu daqui, e o que fazemos com isso?

## A ficha de mudança, com o que a pressa costuma pular
O grupo de Nurmuliani olhou também o processo da empresa. Os formulários tinham falhas repetidas: faltava o motivo da mudança, a análise de impacto ficava incompleta, e a execução era controlada à mão [@nurmuliani2004, p. 31-32]. São exatamente os três campos que ninguém cobra na hora do pedido.

A ficha de Iara, preenchida:

| campo | conteúdo |
|---|---|
| pedido | contar R1 desde o primeiro envio. Helena, 3 de abril |
| motivo | reclamações sobre a espera antes do pedido completo: 41 em março |
| tipo | mudança de critério |
| muda | D1, D2, T1, T2, o texto do aplicativo, o painel da diretoria |
| não muda | R2, D3 |
| não sabemos | se o acordo com o parceiro usa o mesmo relógio. Bento confere até dia 7 |
| esforço | 8 a 13 dias de trabalho, com as férias de maio no meio |
| quem é afetado sem estar na sala | operações, cuja meta usa este prazo; o parceiro |
| opções | contar do primeiro envio; publicar os dois números; ajudar antes do envio |
| se nada for feito | a promessa segue verdadeira e a reclamação segue chegando |
| decide | Helena, com operações e risco ouvidos, até dia 10 |

Três linhas fazem o trabalho político da folha. **"Não sabemos"** impede que a ausência de informação passe por ausência de impacto. **"Afetado sem estar na sala"** é o antídoto para o segundo caminho do poder, o de manter o assunto fora da pauta. **"Se nada for feito"** obriga a comparar com o presente, e não com um mundo ideal. Os números são inventados.

## Quem pede, quem avalia, quem decide, quem assina
Quatro verbos, e a tentação é dar os quatro à mesma pessoa.

- **Pedir** é de qualquer um. Um processo em que só chefes podem pedir recebe os problemas dos chefes.
- **Avaliar** é de quem conhece a peça. Quem avalia diz quanto custa e o que quebra. Não diz se vale a pena.
- **Decidir** é de quem responde pelo resultado e tem a verba. Uma pessoa, com nome.
- **Assinar o aceite** é de quem vai conviver com o que foi entregue.

O cuidado principal é separar o primeiro do terceiro. Quando Helena pede e decide, a análise vira formalidade. Isso não a desqualifica: ela pode ter alçada para as duas coisas. Exige apenas que o registro mostre que operações e risco foram ouvidos **antes**, e o que disseram. O desenho completo das alçadas está em [aula:alcada], e o do fórum, em [aula:board].

```svg alt="Quatro caixas em sequência: pedir, qualquer pessoa; avaliar, quem conhece a peça; decidir, uma pessoa com nome; assinar, quem vai conviver. Uma linha vermelha tracejada une pedir e decidir" legenda="Leia de cima para baixo. A linha vermelha marca o par que mais atrapalha quando fica com uma pessoa só. Se ficar, o registro mostra quem foi ouvido antes."
<svg viewBox="0 0 400 308" font-family="system-ui"><rect width="400" height="308" fill="#0f1419"/><rect x="20" y="16" width="110" height="46" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="75.0" y="44.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">pedir</text><text x="146" y="45" font-size="15" text-anchor="start" fill="#e6edf3">qualquer pessoa</text><path d="M75 62L75.0 73.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M75 82L70.0 73.0L80.0 73.0z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M75 62L75 82"/></circle><rect x="20" y="82" width="110" height="46" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="75.0" y="110.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">avaliar</text><text x="146" y="111" font-size="15" text-anchor="start" fill="#e6edf3">quem conhece a peça</text><path d="M75 128L75.0 139.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M75 148L70.0 139.0L80.0 139.0z" fill="#a9bdd3"/><rect x="20" y="148" width="110" height="46" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="75.0" y="176.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">decidir</text><text x="146" y="177" font-size="15" text-anchor="start" fill="#e6edf3">uma pessoa, com nome</text><path d="M75 194L75.0 205.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M75 214L70.0 205.0L80.0 205.0z" fill="#a9bdd3"/><rect x="20" y="214" width="110" height="46" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="75.0" y="242.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">assinar</text><text x="146" y="243" font-size="15" text-anchor="start" fill="#e6edf3">quem vai conviver</text><path d="M330 39H372V171H330" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="292" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">pedir e decidir: evite a mesma mão</text></svg>
```

Repare em quem controla a fila. A pessoa que organiza a pauta do fórum decide, sem voto, que pedidos envelhecem. Uma defesa simples contra esse poder discreto é publicar a fila com três colunas: pedido, dias de espera, próxima data. O mesmo prazo de resposta vale para o pedido da diretoria e para o do atendimento.

## Quando o requisito está em um contrato público
No Brasil, a lei de licitações trata da mudança de requisito com uma clareza que falta a muita empresa. Ela separa quem muda e por quê.

A administração pode alterar o contrato **sozinha** quando modifica o projeto ou as especificações para adequá-lo melhor ao objetivo, ou quando muda a quantidade [@lei14133, art. 124, I]. O contratado é obrigado a aceitar acréscimos e cortes de até **25%** do valor inicial atualizado. Em reforma de edifício ou de equipamento, o limite para acréscimos sobe a 50% [@lei14133, art. 125]. E existe uma fronteira que nenhuma porcentagem autoriza a cruzar: a alteração não pode **transfigurar o objeto** [@lei14133, art. 126].

Três ideias servem fora do setor público.

1. **Um teto combinado antes.** Até 25%, a conversa é sobre como. Acima disso, sobre se.
2. **Um limite de natureza, além do limite de tamanho.** Trocar a cor da porta e trocar a porta por uma janela podem custar o mesmo. A segunda é outro projeto.
3. **A causa importa.** Quando a mudança vem de falha de projeto em obras e serviços de engenharia, a lei manda apurar a responsabilidade técnica [@lei14133, art. 124, § 1º]. Uma empresa pode copiar a pergunta sem copiar o tom: esta mudança nasceu do mundo ou de uma falha nossa ao perguntar?

A terceira ideia tem um risco. Se toda mudança por falha virar processo contra alguém, as pessoas passarão a registrar todas como "necessidade nova". Nos dados de McGee e Greer, houve casos em que cliente e fornecedor não chegaram a acordo sobre o que era oportunidade e o que era defeito, e o grupo registrou "indefinido" [@mcgee2012, p. 144]. Vale manter essa opção na ficha. Uma palavra honesta de dúvida informa mais do que uma categoria escolhida para proteger alguém.

O texto da lei foi lido em 30 de dezembro de 2026. Como aplicá-lo a um contrato real é assunto para a área jurídica.

## Quando o dono do requisito está fora da casa
R2 veio de uma regra de risco. Suponha que tenha vindo de uma norma. A folha muda em três pontos.

**A autoridade passa a ser de fora.** Ninguém no banco pode alterar R2, nem Helena. O que a casa decide é a **interpretação**: o que "ficar gravada" quer dizer aqui, por quanto tempo e com que prova. Escreva as duas coisas em linhas separadas, o texto da norma com data de leitura e a leitura da casa com nome de quem a fez. Quando alguém disser "a norma não deixa", será possível perguntar qual das duas linhas não deixa.

**A interpretação tem versão própria.** A norma pode continuar igual, e a casa passar a lê-la de outro modo, porque houve uma fiscalização ou um parecer. É uma mudança de critério como qualquer outra. Quem procura só alterações no diário oficial não a vê.

**A retirada muda de sentido.** Um requisito de casa sai quando deixa de compensar. Um que veio de norma só sai quando a norma cai ou quando a atividade termina.

A separação protege contra um uso comum da palavra "obrigatório". Áreas de controle às vezes apresentam a própria preferência como exigência legal, sem perceber que somaram as duas. A pergunta "esta parte está na norma ou é a nossa leitura?" é respeitosa e devolve a escolha à mesa. Ligar norma, controle e prova é o assunto de [aula:controleevidencia].

## O dia em que o lápis vira corte
Cada requisito tem um ponto a partir do qual mudar fica muito mais caro. Encontre-o com uma pergunta por ligação: *o que já foi feito por causa deste item que não dá para desfazer?*

| ligação | reversível até | depois disso |
|---|---|---|
| R1 → texto do aplicativo | a publicação | exige versão nova e aviso |
| R1 → painel da diretoria | o primeiro relatório enviado | dois números na mão de alguém |
| R1 → meta de operações | o começo do trimestre | muda a regra com o jogo andando |
| R1 → acordo com o parceiro | a assinatura | vira aditivo |

O ponto sem volta do requisito é o **primeiro** da coluna do meio, no calendário. Depois dele, a mudança continua possível, só que com pessoas de fora envolvidas. Escreva essa data ao lado de R1. Ela transforma "avisem se quiserem mudar" em "até 28 de abril, mudar custa dois dias; depois, custa um aditivo". Quem recebe a segunda frase consegue escolher.

# quebre
## Um programa de 8,6 bilhões que não conseguia mostrar para que servia cada parte
O departamento que cuida de veteranos nos Estados Unidos está trocando um sistema financeiro com mais de 30 anos. A estimativa de custo do programa chegou a 8,6 bilhões de dólares em 2024, cerca de 942 milhões acima da do ano anterior. O órgão de controle do Congresso, o GAO, examinou como o programa tratava os requisitos e publicou o resultado em fevereiro de 2025 [@gao2025].

Das oito práticas avaliadas, cinco estavam cumpridas por inteiro ou em boa parte. Refinar requisitos e testar durante a construção iam bem. As três que ficaram pela metade são as desta aula: garantir que o requisito seja completo e verificável, manter as ligações e equilibrar as necessidades de quem usa.

O detalhe instrui mais do que a nota. O programa **tinha** matrizes de ligação. O que faltava era regularidade: as ligações entre listas de histórias, filas de trabalho e matrizes apareciam em uns lugares e em outros não. O programa **tinha** definições de "pronto". Elas não constavam das listas de modo consistente. Os responsáveis disseram que eram usadas mesmo quando não estavam escritas, e não apresentaram documento que mostrasse isso.

A consequência apontada pelos auditores é direta: sem conseguir ligar uma história ao requisito de cima, o programa não consegue demonstrar que está cumprindo o que prometeu a quem o fiscaliza. É a R2 da folha de Iara, em outra escala. Talvez o trabalho esteja certo. Ninguém consegue mostrar.

Sobre a causa, os responsáveis citaram restrição de orçamento. O argumento merece respeito e uma pergunta. Manter ligações custa. Em um programa desse tamanho, quanto custa não saber se uma parte ainda é necessária? O relatório não mede. Ele também não diz que o programa vai fracassar: a revisão independente de 2024 indicava 93% dos achados resolvidos, contra 27% em 2020. É um retrato com partes boas e uma falha específica, escrito por quem tem o trabalho de achar falhas.

## Cento e cinquenta e uma obras, e quase todas mudaram
Henrique Santos levantou todas as obras de edificações que uma autarquia municipal concluiu entre 2009 e 2014. Foram 151. O prazo foi alterado por aditivo em 96% delas, e o valor em 72%. O acréscimo médio de valor foi de 16%. O de prazo, 109%: as obras levaram, em média, mais que o dobro do previsto [@santos2015, p. 98-99].

Ele entrevistou quem projetava, quem fiscalizava e quem construía. As causas de custo mais apontadas foram serviços que não estavam no orçamento e quantidades subestimadas. Mudança de escopo ou de projeto durante a obra veio em quinto [@santos2015, p. 126-127]. A maior parte do que se chama de "mudança", ali, era algo que **já era necessário** e não tinha sido escrito.

Duas observações dos profissionais ajudam a entender por quê. A escolha de projetos pelo menor preço afastava os melhores escritórios. E o tempo entre o fim do projeto e o começo da obra fazia o papel envelhecer: o lugar mudava, e o desenho não [@santos2015, p. 105].

Traga para um banco. Um requisito aprovado em janeiro e construído em setembro não é o mesmo requisito, ainda que ninguém tenha tocado nele. Coloque uma linha na ficha: *aprovado há quantos dias, e o que mudou à volta desde então?*

A dissertação trata de uma autarquia, e as causas vêm da opinião de trinta pessoas que participaram das obras. [aula:atraso] usa o mesmo trabalho para falar de prazos.

```svg alt="Barras: 96% das obras tiveram aditivo de prazo e 72% de valor; o acréscimo médio foi de 109% no prazo e 16% no valor" legenda="151 obras de uma autarquia municipal, concluídas de 2009 a 2014. Quase todas mudaram, e o tempo mudou muito mais do que o dinheiro."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="20" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">obras com aditivo</text><text x="20" y="60" font-size="15" text-anchor="start" fill="#e6edf3">de prazo</text><rect x="100" y="42" width="230" height="24" rx="4" fill="#1f2a36"/><rect x="100" y="42" width="221" height="24" rx="4" fill="#facc15"/><text x="338" y="60" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">96%</text><text x="20" y="96" font-size="15" text-anchor="start" fill="#e6edf3">de valor</text><rect x="100" y="78" width="230" height="24" rx="4" fill="#1f2a36"/><rect x="100" y="78" width="166" height="24" rx="4" fill="#6aaeff"/><text x="338" y="96" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">72%</text><text x="20" y="146" font-size="15" text-anchor="start" fill="#a9b7c6">acréscimo médio, sobre o previsto</text><text x="20" y="178" font-size="15" text-anchor="start" fill="#e6edf3">no prazo</text><rect x="100" y="160" width="218" height="24" rx="4" fill="#facc15"/><text x="326.0" y="178" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">+109%</text><text x="20" y="214" font-size="15" text-anchor="start" fill="#e6edf3">no valor</text><rect x="100" y="196" width="32" height="24" rx="4" fill="#6aaeff"/><text x="140.0" y="214" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">+16%</text></svg>
```

## Quem conferia não ficou sabendo
Elizabeth Bjarnason e um grupo de pesquisa entrevistaram 30 profissionais de seis empresas para entender por que requisitos e testes se desencontram. O caso mais comum tem três atos. Uma mudança é combinada. Os testadores não são chamados. O texto não é atualizado. O resultado são dois erros ao mesmo tempo: a novidade fica sem teste, e a regra velha continua sendo cobrada de quem já fez certo [@bjarnason2013, p. 2].

Uma pessoa da área de testes contou o que acontece quando a ligação se desgasta: não se acha o requisito, e em algum momento a equipe começa a adivinhar [@bjarnason2013, p. 17]. Outra lembrou que ferramenta não resolve sozinha, porque alguém precisa ser responsável por conferir as ligações quando algo muda [@bjarnason2013, p. 16]. As páginas são as da versão aberta.

Um segundo grupo, na Finlândia, ouviu quinze pessoas de uma empresa sobre o efeito das mudanças na arquitetura. As causas incluíam distorção: a informação passava por várias áreas entre o cliente e a equipe, e perdia um pouco em cada passagem [@dasanayake2019, p. 10]. Um plano feito para o trimestre valia por umas duas semanas [@dasanayake2019, p. 11]. E alguém resumiu o que se perde no registro: "não documentamos o porquê, documentamos o quê" [@dasanayake2019, p. 12].

Junte os dois estudos e aparece um desenho. A mudança viaja bem **para baixo**, de quem decide para quem constrói, porque há interesse em que ela aconteça. Viaja mal **para os lados**, até quem testa, atende e publica números. São 45 entrevistas em sete empresas, quase todas do norte da Europa. Servem para explicar um mecanismo, e não para dizer com que frequência ele ocorre.

## "Inevitável" é uma palavra confortável
Nos ensaios clínicos, as empresas classificaram as próprias mudanças de protocolo. Em 2015, 45% foram consideradas evitáveis. Em 2022, 23% [@getz2023, p. 11]. No mesmo período, a parte dos protocolos com ao menos uma mudança subiu de 57% para 76%, e a média por protocolo passou de 2,1 para 3,3 [@getz2023, p. 9].

Uma leitura: o mundo ficou mais difícil. Houve pandemia, e os pedidos de agências reguladoras e as mudanças de estratégia lideram as causas de 2022. Outra leitura: quem julga se a mudança era evitável é quem a causou. Os dados não permitem escolher. Permitem uma cautela para a sua ficha: **a coluna "evitável?" precisa ser preenchida por alguém de fora do pedido**, ou então não deve existir. "Mudança de estratégia", olhada de perto, às vezes quer dizer "decidimos antes de saber".

## A reunião do relógio
Voltemos ao Alameda, em um momento ruim. Estão na sala Helena, Osvaldo, das operações, Nádia, Rita e Iara. Helena abre: "a decisão já está tomada, viemos ver o cronograma". Osvaldo responde que a versão 2 é arriscada e pede um estudo técnico. Nádia diz que com cinco pessoas não dá. Rita pergunta qual é o prazo que está no contrato com o cliente. Ninguém responde.

Vale separar três coisas que chegaram misturadas.

**O que cada um está protegendo.** Helena, a promessa que fez em público de olhar para a espera inteira. Osvaldo, a bonificação de quarenta pessoas que trabalham com ele. Nádia, a palavra dada a outros dois projetos. Rita, a chance de defender um número único. Os quatro interesses são legítimos. A explicação mais simples para o "risco técnico" de Osvaldo não é má-fé. É que dizer "isto mexe no nosso bônus" soa feio em uma sala daquelas, e ele procurou uma palavra que soasse bem.

**Quem definiu a pauta.** "A decisão já está tomada" é um uso do segundo caminho do poder. Retira da mesa a pergunta sobre *se* e deixa a pergunta sobre *quando*. Pode ser verdade que Helena tem a alçada. Se tem, dizer isso com franqueza é melhor do que fingir uma consulta. Pessoas que descobrem no meio da conversa que a opinião delas não contava aprendem a não dar opinião.

**O que Iara é ali.** Ela preparou a análise, conhece o interesse de todos e foi contratada pela área de Helena. Milne e Maiden diriam que a neutralidade dela é uma ficção útil a alguém [@milne2011].

Duas condutas são razoáveis.

*Falar na sala.* Iara diz: "há um ponto que não é técnico e está na ficha. A meta de operações usa este relógio. Mudar um sem o outro cobra da área uma espera que ela não controla. Proponho decidir as duas coisas juntas." O ganho é que o assunto verdadeiro entra na pauta com um texto neutro. O preço é que Osvaldo pode se sentir exposto diante de Helena, e Helena pode sentir que a própria arquiteta a contrariou em público.

*Falar antes, com cada um.* Ela conversa com Osvaldo na véspera, pergunta como a meta é calculada e combina com ele quem levanta o ponto. Depois avisa Helena de que o ponto vai aparecer. O ganho é que ninguém é surpreendido, e a proposta pode sair da boca de quem tem o interesse. O preço é tempo e um risco: decisões costuradas em conversas particulares podem deixar de fora Nádia e Rita, que só saberão o resultado.

A aula prefere a segunda, com uma condição: **o que foi combinado antes é dito em voz alta na reunião e escrito na ficha.** Conversar antes é cuidado. Decidir antes e encenar depois é outra coisa, e os ausentes percebem.

Há ainda uma terceira conduta, que se vê muito: Iara nota tudo, não diz nada, e no corredor comenta que "a objeção do Osvaldo é política". Essa sai barata no dia. Custa a confiança dos dois lados, porque a frase chega aos ouvidos dele antes do fim da semana.

*Um degrau acima.* Uma diretora leria a mesma cena como falha de desenho, e não de pessoas. A meta de uma área está presa a um relógio que outra área pode mudar. Enquanto for assim, toda melhoria na medida vai parecer um ataque. O trabalho dela não é arbitrar esta reunião. É separar quem define a medida de quem é pago por ela.

## A patrocinadora saiu, e o requisito ficou órfão
Seis meses depois, Helena muda de empresa. R1, versão 2, está no ar. A nova diretora, Lívia, vê o prazo de 3 dias em um relatório e pergunta: "por que prometemos isto?". Ninguém na sala participou da escolha.

O requisito órfão tem um comportamento conhecido. Ninguém o defende, porque ninguém o pediu. Ninguém o retira, porque pode ser importante. Cada área passa a usá-lo a favor de si. Osvaldo lembra que era contra. Nádia lembra do trabalho que deu. A história começa a ser recontada por quem ficou.

Aqui se vê para que serve o campo do motivo. Se a ficha disser "reclamações sobre a espera antes do pedido completo: 41 em março", Lívia pode fazer a pergunta certa: *quantas são agora?* Se disser "solicitação da diretoria", resta adivinhar.

Há uma escolha a fazer nos primeiros dias da nova diretora, e as duas respostas têm preço.

*Levar a lista a ela e pedir que confirme cada requisito.* Ela passa a ser dona de verdade, com direito a mudar. O preço é abrir, de uma vez, todas as brigas encerradas. Quem perdeu uma disputa com Helena vai tentar de novo.

*Avisar que tudo continua até segunda ordem.* O trabalho não para. O preço é que ela herda promessas que não fez, e a primeira que falhar será descoberta em público.

A aula sugere um meio com critério: levar os **três requisitos que ela vai ter de defender em voz alta** nos próximos noventa dias, com motivo, custo e quem ficou descontente. Os demais seguem, com a data em que serão vistos. Quem ficou descontente entra na lista porque Lívia vai ouvir de qualquer jeito, e é melhor que ouça com contexto.

*Um degrau acima.* Para quem dirige, a autoridade de um requisito deveria pertencer a um **cargo**, e o motivo, a um papel que qualquer pessoa possa ler. Quando a promessa depende da pessoa, a troca de liderança vira um risco de arquitetura. Vale pôr essa linha na passagem de cargo, ao lado do orçamento.

## Desenhar o poder em um documento é outra decisão
Se a política importa, por que não mapeá-la? Um grupo da Universidade de Hertfordshire propôs anotar relações de poder nos próprios diagramas de requisitos, com pequenos símbolos de humor, para que qualquer pessoa nova soubesse quem influencia quem [@siadati2017, p. 3]. É uma proposta curta, sem teste com equipes.

A intenção é boa, e o risco é grande. Um diagrama circula. A anotação "este gerente segue o que aquela analista diz" vira, em outra mão, uma humilhação ou uma arma. E congela uma impressão: a relação muda, e o desenho não.

A regra da aula tem duas partes. **Registre interesses e consequências, com palavras que a pessoa assinaria embaixo.** "A meta de operações depende deste prazo" passa no teste. **Não registre julgamentos sobre pessoas.** "Osvaldo resiste a mudanças" não passa. O que Iara pensa sobre influência pode guiar as conversas dela e não vai para nenhum arquivo. Como preparar esse raciocínio está em [aula:stake].

## Quem paga pela mudança dos outros
- **Quem já cumpriu.** A equipe que entregou pela versão 1 vê o trabalho virar "errado" sem ter errado. Escreva na ficha que o anterior estava certo para a versão em vigor.
- **Quem atende.** O aplicativo diz uma coisa, o cliente leu outra na semana passada, e quem está ao telefone precisa das duas versões na ponta da língua.
- **Quem mantém as ligações.** É um trabalho que ninguém vê quando está bem feito. Se não estiver na carga de alguém, vira favor, e favores acabam.
- **Quem pediu e não teve resposta.** Um "não" com motivo encerra o assunto. O silêncio ensina a não pedir. A próxima informação importante dessa pessoa talvez não chegue.
- **O cliente entre duas versões.** Alguém fez o pedido em março e recebeu a conta em abril. Que relógio vale para ele? A ficha precisa responder. Em geral, a versão do dia em que a promessa foi feita.

## Quando não montar nada disso
Uma equipe pequena que fala todo dia com quem usa o sistema não precisa de cinco situações e ficha de onze campos. Uma lista com data, dono e versão resolve.

Também não vale montar a folha para impressionar uma auditoria. Uma ligação que ninguém consulta envelhece como qualquer papel, e a pesquisa sobre rastreabilidade, reunida em [aula:rastrearmudanca], mostra ganhos em tarefas de verdade, não na existência da matriz.

E há o caso em que o cuidado vira freio. Se registrar uma mudança leva mais tempo do que fazê-la, as pessoas farão sem registrar. O resultado é o pior dos dois mundos: um processo caro e uma folha que mente. O sinal cabe em uma pergunta à equipe: quantas mudanças da última semana não estão na folha? Se a resposta vier com um sorriso, simplifique antes de cobrar.

::: limite O que esta parte sustenta
Os estudos mostram que requisitos mudam muito, que a mudança chega mal a quem testa e que combinar mudanças custa caro em contratos. Nenhum compara, com sorteio, organizações que usam e que não usam uma ficha como a de Iara. O programa americano e a autarquia são casos. A ligação entre as três formas de poder e a folha de requisitos é leitura da aula, apoiada em autores que propuseram a ideia e não a testaram.
:::

# agora
## Para segunda-feira: uma folha em uma hora
Faça com um trabalho que já está andando. Vinte minutos sozinha e quarenta com duas pessoas.

1. **Escolha três requisitos.** Um que sustenta a promessa principal, um que vem de norma e o que mais mudou até hoje.
2. **Escreva as cinco peças de cada um.** Enunciado, critério, versão com data, autoridade, ligações. Deixe um traço onde não souber.
3. **Siga as ligações com o dedo**, começando pelas mais perto do requisito. Marque onde o caminho para.
4. **Leve os traços a quem constrói e a quem testa.** Pergunte: "isto existe e não está anotado, ou não existe?".
5. **Ache o dia do corte.** Para cada um, a primeira coisa que não dá mais para desfazer.
6. **Pergunte quem publica número com base nele.** É a ligação que mais falta.
7. **Pare.** Três requisitos bem ligados valem mais do que trinta pela metade.

Uma hora depois, você tem três coisas: uma prova que falta, uma data que ninguém sabia e o nome de alguém que deveria ter sido avisado. Se não tiver nenhuma das três, a sua equipe já faz isso bem, e a folha pode ficar pequena.

## O que dizer quando pedem "só um ajuste"
**No corredor.** "Anotei. Preciso de um dia para ver o que isso alcança. Se for urgente, me diga o que acontece se esperar até quinta."

**Quando a pessoa insiste que é pequeno.** "Pode ser. O que eu ainda não sei é se o painel de outra área usa este número. Você quer que eu confira antes ou assume que não usa?"

**Quando a decisão já veio pronta.** "Entendi que está decidido, e que a decisão é sua. Vou registrar assim, com o que muda para operações. Quer falar com eles antes de o registro sair?"

**Para dizer não.** "Não entra nesta versão. O motivo é a data do parceiro. Volta em julho, e a análise já está feita. Se algo mudar antes, me procure com o fato novo."

**Para quem foi pego de surpresa.** "Você tem razão, e o erro foi do nosso processo: a mudança não chegou até você. A versão 1 valia quando você entregou, e está escrito. O que falta agora é isto."

Nenhuma dessas frases discute intenção. Todas dizem o que se sabe, o que falta e até quando.

## A fila de pedidos em uma página
A defesa mais simples contra a pauta escondida é uma fila que todos veem. A do Alameda, fictícia, em 15 de abril:

| pedido | de quem | dias na fila | situação | próxima data |
|---|---|---|---|---|
| contar do primeiro envio | patrocínio | 12 | decidido: versão 2, em 1º de junho, com a meta de operações revista | 1º jun. |
| avisar quando faltar documento | atendimento | 41 | sem análise | não há |
| gravar também quem consultou a regra | risco | 9 | em análise | 22 abr. |
| retirar o aviso por carta | tecnologia | 20 | recusado: 310 clientes ainda dependem dele. Rever em outubro | out. |

Leia a coluna dos dias junto com a segunda. O pedido do patrocínio foi resolvido em 12 dias. O do atendimento espera há 41 e nem foi analisado. Pode haver um bom motivo. Pode ser que ninguém tenha notado que se escuta mais depressa quem está mais alto. A tabela não acusa. Ela faz a pergunta aparecer toda semana, na mesma linha, até alguém responder.

E há uma ironia que só a fila mostra. O pedido parado de Ana, do atendimento, ataca a mesma espera que Helena quer medir. **Um muda o número, o outro encurta a fila de verdade.** Vistos lado a lado, os dois deveriam ser decididos juntos.

Três regras mantêm a página viva. Toda linha tem próxima data, inclusive as recusadas. Recusa tem motivo que a pessoa consegue contestar. E a fila é lida em voz alta por alguém que não pediu nada naquela semana.

## O aceite com ressalva, preenchido
**Aceite de R1 e R2, Banco Alameda, 10 de abril de 2026** (fictício)

- **Aceito:** R1, versão 1, prazo contado do pedido completo. Provas: T1, feriado; T2, confirmação atrasada. As duas rodaram em 7 de abril, na versão que vai ao ar.
- **Não coberto pelas provas:** fim de semana e virada de ano.
- **Aceito com ressalva:** R2. O desenho existe e não há teste. Nádia entrega até 20 de abril. Até lá, uma conferência manual de dez casos por semana, com Bento.
- **Quem assume o risco da ressalva:** Rita. Ela pode suspender se a conferência achar um caso sem registro.
- **Em análise, fora deste aceite:** o pedido de contar do primeiro envio, feito em 3 de abril.
- **Assinam:** Helena, pelo patrocínio; Osvaldo, por quem vai operar.

O último item merece uma linha de explicação. Quem opera assina porque vai conviver com o que foi entregue. Um aceite só do patrocínio deixa de fora a pessoa que acorda quando falha.

## Exercícios
::: exercicio Básico: pedido, meta, requisito ou decisão
Classifique. (a) "Queremos ser o banco mais rápido da cidade." (b) "O aplicativo mostra o estado do pedido em até um minuto após a mudança." (c) "Vamos guardar os estados em uma tabela." (d) "Ana, do atendimento, sugeriu avisar por mensagem quando faltar um documento."
:::
::: solucao
(a) Meta. Nenhuma peça responde por ela sozinha, e "mais rápido" precisa de comparação. (b) Requisito: aponta uma peça e se confere. Falta dizer em que condições o minuto vale. (c) Decisão. Atende ao requisito e poderia ser outra. (d) Pedido. Tem autora e ainda não tem autorização. A resposta que mais falha é (d), porque a ideia é boa. Uma ideia boa sem autorização continua sendo um pedido, e Ana merece resposta com data.
:::

::: exercicio Básico: que mudança é esta?
Para cada caso, diga o tipo e se a versão muda. (1) "Dia útil" ganha uma nota: "conforme o calendário do Banco Central, como já era feito". (2) Pedidos feitos depois das 22h passam a contar do dia seguinte. (3) O requisito de aviso por carta sai. (4) Contas de menores de idade, que antes não eram aceitas, passam a ser.
:::
::: solucao
(1) Esclarecimento, se "como já era feito" for verdade. Confirme com dois casos reais antes de manter a versão. (2) Mudança de critério: um pedido das 23h que falhava pode passar a cumprir. Versão nova. (3) Retirada. Pergunte quem ainda recebe carta: talvez a pessoa sem celular. (4) Acréscimo, com requisito próprio, porque traz regras que R1 não tinha, como a assinatura de responsável. Escrever a quarta como "R1, versão 3" esconderia um projeto inteiro dentro de um número.
:::

::: exercicio Intermediário: três medidas para a mesma história
Um projeto teve 25 requisitos em cinco meses. As mudanças por mês foram 2, 5, 3, 1 e 4. Ao todo, 6 requisitos diferentes foram tocados, e um deles sozinho recebeu 8 das mudanças. (1) Calcule a taxa média mensal, as mudanças por requisito e a parte dos requisitos tocada. (2) Qual das três você levaria à diretoria, e com que frase?
:::
::: solucao
Total: $2+5+3+1+4 = 15$. Taxa média mensal: $15 / 5 / 25 = 12\%$. Mudanças por requisito no projeto: $15 / 25 = 60\%$. Requisitos tocados: $6 / 25 = 24\%$. O requisito campeão concentra $8/15$, ou 53% das mudanças.

A frase útil junta a terceira medida com a concentração: "três em cada quatro requisitos ficaram parados; mais da metade das mudanças veio de um só, e a causa é que duas áreas ainda não combinaram o que ele quer dizer". As outras duas são verdadeiras e levam à conclusão errada de que o projeto inteiro é instável.
:::

::: exercicio Avançado: os 36 pedidos, com o mundo se mexendo
No exercício da primeira passada, 36 pedidos precisavam de nova verificação, e a equipe fazia 6 por dia em 5 dias úteis. (1) A equipe diz que faz "entre 5 e 7". Algum desses ritmos resolve em 5 dias? (2) Enquanto ela trabalha, outros pedidos completam 30 dias: 2 por dia útil. Em quantos dias a fila acaba no ritmo de 6? (3) O que muda na proposta que você leva a quem decide?
:::
::: solucao
(1) Não. No melhor ritmo, $5 \times 7 = 35$, e falta um. No pior, $5 \times 5 = 25$, e faltam 11. A discussão sobre o ritmo exato pode acabar: em toda a faixa, o prazo não fecha.

(2) A fila cai $6 - 2 = 4$ por dia. São $36 / 4 = 9$ dias úteis. Conferindo: em 9 dias entram 18, e $36 + 18 = 54 = 9 \times 6$.

(3) Muda o tipo de pedido. "Mais um dia" não resolve. A partir de agora há um trabalho permanente de 2 por dia, um terço da capacidade extra da equipe. A pergunta para quem decide deixa de ser "podemos atrasar?" e passa a ser "quem fica com essa carga todo mês?". A opção de aplicar a regra só aos pedidos novos continua com quem responde pela política, e vale perguntar se é permitida antes de oferecê-la.
:::

::: exercicio Qualificação: o almoço das onze
**O caso, fictício.** Uma cooperativa entrega refeições em 24 escolas de uma cidade, por contrato com a prefeitura. O requisito R7 diz: "a refeição chega até 11h30". Você acabou de assumir a coordenação e recebe:

1. A gravação de um evento, em maio. O secretário diz: "a partir de junho, a comida chega às onze".
2. Um e-mail da prefeitura, de 2 de junho: "favor ajustar o horário conforme combinado". Não diz com quem.
3. O painel da cooperativa: 94% das entregas de junho no prazo. O painel da prefeitura: 71%.
4. Um orçamento: chegar às 11h em todas as escolas pede dois veículos e aumenta o contrato em 18%.
5. Uma mensagem de uma cozinheira: "estão dizendo que vamos entrar às cinco. É verdade?".
6. Uma consulta às diretoras: em 6 escolas há uma turma que almoça às 11h10, e lá 11h30 é tarde. As outras 18 disseram que o horário atual serve.
7. O contrato: alterações por escrito, assinadas pela gestora do contrato, que não é o secretário.

A prefeitura quer resposta em dois dias. Escreva uma página: o que vale hoje, o que você propõe, com quem fala primeiro e o que pede.
:::
::: solucao
**O que vale hoje.** R7, versão 1, 11h30. A fala do secretário é um pedido, feito por alguém importante e sem a autoridade que o contrato exige. O e-mail pressupõe um combinado que ninguém localizou. Dizer isso pede tato: "não encontramos o registro; pode nos ajudar a achar?" funciona melhor do que "não há combinado".

**Os dois painéis.** Provavelmente medem versões diferentes. Se a prefeitura já conta às 11h, 71% e 94% podem estar certos ao mesmo tempo. É uma hipótese, e se confere em uma ligação: "que horário o seu painel usa?". Até conferir, não acuse ninguém nem aceite multa sobre os 71%.

**O que propor.** O problema verdadeiro está em 6 escolas. Uma versão 2 de R7 poderia dizer: "até 11h nas escolas da lista A; até 11h30 nas demais". O custo precisa ser refeito para 6 escolas, e deve ficar bem abaixo dos 18%. É uma proposta melhor do que as duas da mesa, "todas" e "nenhuma", e nasceu da informação que as diretoras tinham e ninguém havia pedido.

**Com quem falar primeiro.** Com as cozinheiras, no mesmo dia. A mensagem mostra que a mudança já anda pela cooperativa sem ter sido decidida. "Não há decisão. Existe um pedido em análise. Se afetar o horário de vocês, vamos conversar antes de responder à prefeitura." Horário de trabalho tem regra, e a área que cuida disso precisa participar.

**O limite legal.** Se a prefeitura quiser mudar sozinha, 18% ficam dentro do teto de 25% da lei [@lei14133, art. 125]. O teto não dispensa o ato escrito, com justificativa. Confirme com a área jurídica, sem usar a lei como ameaça.

**O que pedir em dois dias.** À gestora do contrato: que relógio o painel usa e se há pedido formal. Ao secretário, por meio dela: se atender às 6 escolas resolve o que o preocupava.

**Duas conclusões são defensáveis.** Propor a versão 2 para as 6 escolas; ou manter R7 e pedir formalização antes de qualquer proposta, se a relação com a prefeitura já tiver histórico de promessas verbais cobradas depois. A segunda protege mais e resolve menos. Não se sustentam: começar às 11h em junho por causa do discurso, ou responder só com a cláusula.

**Correção, de 0 a 10.** Dois pontos por separar pedido de requisito autorizado. Dois pela hipótese das duas versões nos painéis, dita como hipótese. Dois por achar as 6 escolas. Dois por falar com as cozinheiras antes de responder. Um pelo uso correto da lei. Um pelo tom com o secretário. Perde pontos quem trata a fala pública como má-fé: ele pode ter ouvido uma diretora e prometido de boa vontade.
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** Quando um requisito muda, quanto tempo leva para a mudança chegar a quem testa e a quem publica números?

**Método.** Em uma organização, tome as últimas 40 mudanças autorizadas. Para cada uma, registre quatro datas: autorização, primeira menção no trabalho de quem constrói, primeira menção em teste e primeira atualização de painel ou texto ao público. Entreviste seis pessoas sobre os casos mais lentos.

**Dado.** A mediana de cada atraso e a parte das mudanças que **nunca** chegou a cada destino. A hipótese, tirada dos estudos desta aula: para baixo chega em dias; para os lados, em semanas.

**Ameaças.** Menção escrita não é conhecimento: alguém pode ter sido avisado no café. Mudanças que ninguém registrou ficam fora, e são as mais interessantes. Quarenta casos dão ideia de ordem de grandeza, e não de porcentagem fina. Combine antes, com a organização, que o estudo não serve para avaliar pessoas.

**O que mudaria a prática.** Se quase todo o atraso estiver em um destino, o remédio é um nome na lista de avisos, e não uma ferramenta.

# lembrar
## O que está firme e o que é aposta
| afirmação | em que se apoia |
|---|---|
| Uma ligação perdida esconde tudo o que depende dela | prova da aula, para ligações sem caminho alternativo |
| Requisitos mudam muito, e a medida escolhida muda a história | dois estudos de caso detalhados, com contas diferentes |
| Combinar uma mudança contratada custa caro | estimativa por modelo em obras de estrada |
| Um requisito cancelado e visível distorce estimativas | seis experimentos, efeito menor com profissionais |
| Requisito instável anda junto com atraso | uma pesquisa por questionário, com 52 respostas |
| A folha de cinco peças melhora decisões | aposta da aula, coerente com o resto e sem teste |

## Congelar ou deixar mudar?
::: debate Duas respostas à mesma tabela
**Congelar.** Didar Zowghi e Nurie Nurmuliani ouviram empresas australianas sobre projetos recentes. Quanto mais instáveis os requisitos, menor a chance de terminar no prazo, com correlação de −0,41, e dentro do orçamento, −0,31 [@zowghi2003, p. 8]. A lição parece clara: feche a lista cedo.

**Deixar mudar.** McGee e Greer viram que as mudanças mais caras, vindas da organização e da visão do produto, eram também as de maior valor para o cliente [@mcgee2012, p. 144]. Proibi-las entregaria no prazo algo que ninguém queria mais.

**Em que condição cada um tem razão.** Os dois estudos medem coisas diferentes. O primeiro conta prazo e orçamento, e quem congela sai bem nessa régua por definição. São 52 respostas dadas de memória por pessoas em cargo de chefia, e a associação não diz o que causa o quê: um projeto mal conduzido produz atraso e mudança ao mesmo tempo. O segundo olha valor, em um projeto só. A pergunta útil fica no meio: *que mudanças queremos que cheguem cedo?* As de especificação, mais de metade das quais só apareceram no teste de aceite [@mcgee2012, p. 145], eram evitáveis em boa medida. As da organização viriam de qualquer jeito.
:::

A mesma pesquisa australiana traz um par de resultados que vale guardar. Projetos em que cliente e equipe conversavam com mais frequência tinham requisitos mais estáveis. Projetos com **mais representantes** dos usuários tinham requisitos mais instáveis [@zowghi2003, p. 8-9]. Conversar mais com poucas pessoas, ou ouvir muitas de vez em quando? Os autores deixam a questão em aberto. Do ponto de vista desta aula, a instabilidade do segundo grupo pode ser informação: mais vozes trazem conflitos que já existiam.

## Uma máquina pode seguir as ligações?
Em 2025 e 2026 apareceram ferramentas com modelos de linguagem que recebem um pedido de mudança e apontam os requisitos afetados. Em um conjunto de dados da indústria que o sistema não conhecia, uma delas encontrou 85,7% dos afetados e pediu à pessoa que revisasse só 3% da lista. Com documentos do domínio à disposição, chegou a 95,8% [@etezadi2026, p. 1]. Outra, do mesmo grupo com gente da indústria automotiva, achou em média 87,1%, com 76,3% de acerto entre os apontados [@drils2026, p. 1].

Os números animam e pedem duas ressalvas. Achar 86 de cada 100 deixa 14 para trás, e a pessoa que confia na lista não os procura. A segunda é mais funda. Essas ferramentas procuram ligações **entre textos**. A meta de Osvaldo não estava em texto nenhum da folha. O que a máquina faz bem é o primeiro parágrafo da análise; o campo "afetado sem estar na sala" continua com você.

Um uso honesto: peça a lista à máquina **depois** de fazer a sua, compare as duas e investigue as diferenças. Quem lê a da máquina antes tende a completá-la em vez de pensar.

## Problemas em aberto
::: aberto Quanto vale registrar os pedidos recusados?
**Pergunta.** No projeto de Giffin e colegas, mais da metade dos pedidos propostos não foi realizada [@giffin2009]. Organizações que guardam a recusa com motivo recebem menos pedidos repetidos? Não encontramos estudo que responda.
**Como investigar.** Comparar, em uma mesma empresa, os pedidos repetidos antes e depois de publicar as recusas. **Ameaça.** Publicar recusas pode desencorajar pedidos bons. É preciso contar os dois efeitos. **Mudaria a conclusão** cair o número de pedidos vindos de quem tem menos poder: a transparência teria virado intimidação.
:::

::: aberto Dá para medir o que não virou pedido?
**Pergunta.** O lema da parte "Veja acontecer" diz que o atrito elimina mudanças boas antes de elas serem ditas. Quantas? Milne e Maiden notam que poder e política costumam ficar escondidos, e que entrevista e documento talvez não os alcancem [@milne2011].
**Como investigar.** Acompanhar uma área por algumas semanas e anotar os "seria bom se" ditos em conversa. Depois, ver quantos viraram pedido. **Ameaça.** A presença de quem observa muda a conversa, e registrar queixas de pessoas exige consentimento e anonimato. **Mudaria a conclusão** encontrar a mesma taxa de silêncio em áreas com processo leve e com processo pesado.
:::

::: aberto As três formas de poder aparecem mesmo nas folhas?
**Pergunta.** A leitura política de requisitos foi proposta há mais de vinte anos e continua apoiada em poucos casos, como os próprios autores reconhecem [@milne2011]. É possível ver, nos dados de uma fila de pedidos, quem controla a pauta?
**Como investigar.** Medir o tempo até a primeira resposta por área de origem, comparando pedidos de tamanho parecido. **Ameaça.** Áreas poderosas podem pedir melhor, com mais dados, e ser atendidas por isso. **Mudaria a conclusão** o tempo de resposta não variar com a área: o poder, naquela casa, estaria em outro lugar.
:::

## O que levar daqui
Um requisito é uma frase com data, dono, prova e consequências. A frase é a parte que todos leem. As outras quatro decidem se a mudança vai ser uma conversa de dez minutos ou uma briga de três meses.

Leve três hábitos. **Confira as ligações a partir do requisito, porque é ali que um buraco esconde mais.** **Troque a definição em um dia marcado, ou publique as duas versões com nome.** **Escreva quem é afetado e não está na sala.**

E lembre a cena do corredor. "É só mudar de onde o prazo começa a contar, não é?" Iara pediu dez minutos. Neles, achou quatro itens, um teste que não existia e uma meta que ninguém tinha mencionado. **O valor da folha esteve em dar a ela o direito de pedir dez minutos.**
