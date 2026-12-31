# ideia
## Uma fase que pergunta como o trabalho anda antes de perguntar com que sistema
A primeira passada seguiu um pedido por cinco dias e achou uma hora de trabalho. A fase B começa aí, e tem mais a fazer do que cronometrar. Ela precisa descrever **como o negócio funciona hoje, como precisaria funcionar para cumprir a promessa da fase A, e o que falta entre os dois**. Só depois a conversa passa para dados, sistemas e máquinas.

A ordem parece burocracia de método. A primeira passada mostrou a razão dela. Caio chegou com um projeto que mexia em 30 minutos de um prazo de 2.400. Se a reunião tivesse começado pelo sistema, ninguém teria descoberto isso, porque a pergunta "qual sistema?" já supõe que o tempo se perde dentro dele.

::: definicao Arquitetura de negócio, nesta aula
Uma descrição do trabalho da organização feita para sustentar uma decisão. Ela responde a cinco perguntas: o **que** precisa ser feito; em que **ordem** isso chega a quem pediu; **quem** faz e quem decide; o que **passa** de uma pessoa para outra; e quanto **tempo** cada coisa espera. A definição é nossa. Uma descrição que não muda nenhuma decisão é documentação, e pode ficar para depois.
:::

O padrão TOGAF é do The Open Group, com direitos reservados. Em 29 de dezembro de 2026, tentamos abrir o capítulo da fase B, e a página pediu cadastro. Por isso não citamos o que ele diz, nem listamos os seus passos. É pública a página do guia de fluxos de valor, que trata esse conceito como peça da arquitetura de negócio, em um documento que também pede cadastro [@g178]. E há a leitura de quem estudou uma edição anterior: uma dissertação da UFRJ resume a fase B como o mapeamento dos processos de negócio e das pessoas, das relações entre eles e o ambiente, e dos princípios que governam a sua evolução [@fagundes2011, p. 35].

## Quatro mapas do mesmo banco, e cada um esconde uma perda diferente
Quando alguém diz "vamos mapear o negócio", quatro desenhos diferentes podem sair dali. Eles não competem. Cada um responde a uma pergunta e fica cego para as outras.

| Mapa | Pergunta | No Banco Alameda | A perda que ele não mostra |
|---|---|---|---|
| **Capacidades** | O que o banco sabe fazer? | "Verificar identidade", "avaliar risco" | Quanto tempo o pedido espera entre duas delas |
| **Fluxo de valor** | O que a pessoa recebe, e em que ordem? | Pedido, conferência, análise, conta, aviso | Quem manda em cada passagem |
| **Processo** | Quais tarefas, com que regras? | "Se a foto estiver ilegível, devolver" | Se a tarefa precisava existir |
| **Organização** | Quem responde a quem? | Davi em operações, Rita no risco | O pedido inteiro, que não responde a ninguém |

A última linha é a mais importante desta aula. Cada área do organograma tem chefe, orçamento e meta. O caminho do pedido atravessa quatro áreas, e nenhuma linha do organograma passa por ele. As perdas moram no cruzamento: a capacidade está boa, a tarefa está certa, a pessoa trabalha bem, e o pedido está parado em uma mesa que não é de ninguém.

Capacidade tem aula própria, em [aula:capacidade]. A arte de desenhar e medir o fluxo está em [aula:vsm]. Aqui interessa o que acontece quando os quatro mapas são postos um sobre o outro.

## "Perder tempo" quer dizer três coisas, e a sala mistura as três
Davi, Rita e a pessoa que pediu a conta concordam que "a operação perde tempo". Cada um fala de um relógio.

- **O tempo de quem espera.** São os 2.400 minutos. É o que a promessa da fase A mede.
- **O tempo de quem trabalha.** São as horas da equipe gastas em algo que não precisava ser feito, como a verificação repetida que aparece no desafio da primeira passada.
- **O tempo da máquina de atender.** É a capacidade que existe e não é usada, ou a que falta quando todo mundo chega junto.

As três perdas podem andar em direções opostas. Uma equipe sem nenhuma folga aproveita cada minuto do seu tempo, e é exatamente a que faz os outros esperarem mais. Uma analista que para tudo para abrir cada pedido na hora em que ele chega encurta a espera e pode perder o fio do próprio trabalho. Quando alguém disser "aqui se perde tempo", a primeira pergunta é: tempo de quem?

## A maior espera e o gargalo podem não ser o mesmo lugar
A primeira passada mandou começar pela maior espera que possa ser reduzida. O conselho serve bem. Ele não acha o gargalo, e as duas palavras são usadas como se fossem uma.

Na engenharia de produção, o **gargalo** é a estação mais **ocupada**: aquela em que a chegada mais se aproxima do que as pessoas conseguem fazer. É ela que fixa quanto o conjunto consegue entregar por dia [@tue2018, p. 52]. A maior espera é outra coisa: é o trecho em que um pedido fica mais tempo parado, por qualquer motivo.

| | Maior espera | Gargalo |
|---|---|---|
| Mede | Minutos parados por pedido | Parte do tempo em que as pessoas estão ocupadas |
| Causa comum | Combinados, lotes, turnos, avisos que ninguém dá | Mais pedidos do que mãos |
| Remédio | Mudar a regra da passagem | Mais gente, menos trabalho por pedido, menos retrabalho |
| Se você atacar o errado | O prazo não muda | A quantidade entregue não muda |

Um lugar pode ser os dois ao mesmo tempo. Também pode ter uma espera enorme com as pessoas folgadas. A seção "Veja acontecer" faz essa conta para as quatro etapas do Banco Alameda, e o resultado muda a conversa com Davi, que jura que falta gente.

## Dividir o trabalho criou as passagens, e a teoria explica por quê
Por que quatro equipes para abrir uma conta? A resposta costuma ser ligada a Adam Smith e tem mais de dois séculos: dividir uma tarefa em partes deixa cada pessoa mais rápida na sua. O ganho é real, e a seção "Veja acontecer" traz uma medida dele em um banco. O preço aparece em outro lugar. Cada divisão cria uma fronteira, e cada fronteira pede uma caixa de entrada, uma caixa de saída e um jeito de avisar o próximo. Quem divide enxerga o ganho dentro da sua parte. O custo cai no intervalo, que ninguém mede.

Thomas Malone e Kevin Crowston deram a isso uma linguagem geral. **Coordenar é administrar dependências entre atividades**, e tipos diferentes de dependência pedem jeitos diferentes de coordenar: dividir algo que todos usam, passar o que um faz para quem precisa, fazer duas coisas ao mesmo tempo [@malone1994]. Lemos o resumo do trabalho. A ideia permite uma pergunta melhor do que "como acelerar esta etapa?". A pergunta é: **que dependência existe aqui, e este é o jeito mais barato de cuidar dela?**

O lote de fim de expediente é uma resposta a uma dependência. Alguém, há anos, decidiu que passar pedidos um a um interrompia demais. Era uma boa resposta para o volume daquela época. Hoje ela custa dias, e continua ali porque ninguém é dono dela.

## O que fica com as aulas vizinhas
Desenhar o fluxo, contar casos e calcular teto de ganho são de [aula:vsm]. Fila, estoque e a divisão que liga os dois são de [aula:littleproc]. A influência do desenho dos times sobre os sistemas está em [aula:conway]. A promessa que estamos tentando cumprir foi negociada em [aula:fasea], e os dados e sistemas que ela pede são de [aula:fasec] e [aula:fasecapp].

Ficam aqui quatro assuntos: **separar a espera que vem da falta de gente da que vem de um combinado; achar o dono de cada passagem; escolher uma mudança sabendo o que ela piora; e entregar às fases seguintes uma lista de lacunas em que nem tudo vira sistema**.

```svg alt="Quatro áreas lado a lado, cada uma com o seu passo, e uma linha que atravessa todas; antes de cada passo há uma interrogação" legenda="Em cima, o organograma. Embaixo, o caminho do pedido. As perdas moram nas interrogações, que não pertencem a nenhuma caixa azul."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Áreas: cada uma com chefe e meta</text><rect x="8" y="38" width="90" height="104" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="53" y="60" font-size="15" text-anchor="middle" fill="#6aaeff">Operações</text><rect x="21" y="86" width="64" height="32" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="53" y="107" font-size="15" text-anchor="middle" fill="#e6edf3">conferir</text><rect x="106" y="38" width="90" height="104" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="151" y="60" font-size="15" text-anchor="middle" fill="#6aaeff">Risco</text><rect x="119" y="86" width="64" height="32" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="151" y="107" font-size="15" text-anchor="middle" fill="#e6edf3">analisar</text><rect x="204" y="38" width="90" height="104" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="249" y="60" font-size="15" text-anchor="middle" fill="#6aaeff">Cadastro</text><rect x="217" y="86" width="64" height="32" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="249" y="107" font-size="15" text-anchor="middle" fill="#e6edf3">criar</text><rect x="302" y="38" width="90" height="104" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="347" y="60" font-size="15" text-anchor="middle" fill="#6aaeff">Atendimento</text><rect x="315" y="86" width="64" height="32" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="347" y="107" font-size="15" text-anchor="middle" fill="#e6edf3">avisar</text><path d="M8 168H392" stroke="#34d399" stroke-width="3"/><circle cx="20" cy="168" r="12" fill="#3f2529" stroke="#fb8b8b" stroke-width="3"/><text x="20" y="173" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="102" cy="168" r="12" fill="#3f2529" stroke="#fb8b8b" stroke-width="3"/><text x="102" y="173" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="200" cy="168" r="12" fill="#3f2529" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="173" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="298" cy="168" r="12" fill="#3f2529" stroke="#fb8b8b" stroke-width="3"/><text x="298" y="173" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M8 168H392"/></circle><text x="200" y="206" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">O pedido atravessa quatro áreas</text><text x="200" y="230" font-size="15" text-anchor="middle" fill="#fb8b8b">? = passagem sem dono</text></svg>
```

# imagine
## O que a sapataria mostra e o que ela não tem como mostrar
**Onde acerta.** Vinte minutos de cola e quatro dias de prateleira. A proporção é a de um escritório, e quem já esperou por um conserto não precisa de aula para entender que a prensa mais rápida não resolve.

**Onde engana.** Na sapataria, a mesma pessoa cola, guarda e telefona. A prateleira é dela. Se ela decidir ligar assim que o sapato ficar pronto, a espera acaba no mesmo dia. No banco, a prateleira fica **entre** duas pessoas que têm chefes diferentes. Encurtá-la exige um acordo, e acordo não se compra.

**O que esconde.** Um dos quatro dias foi a dona do sapato que demorou a aprovar o orçamento. Esse dia é de quem? Se a sapataria o contar como atraso seu, vai apressar a cliente. Se não o contar, vai anunciar "conserto em três dias" para quem esperou quatro. A pergunta volta mais adiante com números de um banco e de um governo.

E há uma prateleira que serve para alguma coisa. A cola precisa de uma noite para secar. Quem corta essa espera entrega um sapato que descola na chuva. Nem toda demora é desperdício, e o mapa, sozinho, não sabe dizer qual é qual.

# preveja
## Três equipes leram o mesmo registro e acharam três culpados
Antes de medir, cada pessoa na sala do Banco Alameda culpava um lugar. Seria de esperar que os dados encerrassem a discussão. Existe um caso público em que eles não encerraram.

Em 2017, um banco holandês que preferiu não dizer o nome abriu o registro dos seus pedidos de empréstimo do ano anterior, e um concurso internacional convidou quem quisesse a analisá-lo [@bpic2017]. Eram 31.509 pedidos e mais de um milhão de eventos com hora marcada [@vanderham2017, p. 4]. A primeira pergunta do banco era direta: quanto do prazo é o **banco** que demora, e quanto é a **pessoa** que pediu? Três das equipes responderam assim:

| Quem analisou | Prazo médio | Resposta |
|---|---|---|
| Consultoria KPMG, vencedora entre profissionais | cerca de 22 dias | Metade é tempo de trabalho do banco; metade é espera pela pessoa [@kpmg2017, p. 2] |
| Ube van der Ham, consultor | cerca de 21 dias | Trabalho: 0,05 dia. Banco parado: 3,55 dias. Pessoa: 17,56 dias [@vanderham2017, p. 9] |
| PUC-Rio, vencedora entre universidades | 21,8 dias | A maior parte dos gargalos está ligada à demora de quem pediu [@pucrio2017, p. 1, 24] |

```svg alt="KPMG divide o prazo em metade do banco e metade da pessoa; van der Ham, em 17% e 83%; a equipe da PUC-Rio liga os gargalos a quem pediu" legenda="Compare o tamanho do azul nas duas barras. O registro não mudou; mudou o que cada equipe chamou de tempo do banco."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Mesmo registro, duas partilhas</text><text x="14" y="56" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">KPMG</text><text x="386" y="56" font-size="15" text-anchor="end" fill="#a9b7c6">metade e metade</text><rect x="14" y="64" width="184" height="28" rx="6" fill="#6aaeff"/><rect x="200" y="64" width="184" height="28" rx="6" fill="#facc15"/><text x="14" y="130" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">van der Ham</text><text x="386" y="130" font-size="15" text-anchor="end" fill="#a9b7c6">17% e 83%</text><rect x="14" y="138" width="61" height="28" rx="6" fill="#6aaeff"/><rect x="77" y="138" width="307" height="28" rx="6" fill="#facc15"/><rect x="14" y="196" width="18" height="16" rx="3" fill="#6aaeff"/><text x="40" y="209" font-size="15" text-anchor="start" fill="#6aaeff">tempo do banco</text><rect x="206" y="196" width="18" height="16" rx="3" fill="#facc15"/><text x="232" y="209" font-size="15" text-anchor="start" fill="#facc15">tempo da pessoa</text><text x="14" y="240" font-size="15" text-anchor="start" fill="#a9b7c6">PUC-Rio não partilhou em porcentagem:</text><text x="14" y="260" font-size="15" text-anchor="start" fill="#a9b7c6">gargalos ligados a quem pediu</text></svg>
```

O registro é o mesmo. A diferença está em uma decisão tomada antes da conta: o que chamar de trabalho. A KPMG contou como tempo do banco todo o período em que um item estava aberto na tela de alguém. Van der Ham separou os trechos em que havia alguém trabalhando dos trechos em que o item estava aberto e parado, e estudou só os empréstimos para carro. A equipe do Rio de Janeiro classificou cada passagem por uma suposição escrita: se o próximo passo depende de algo que a pessoa precisa mandar, a espera é dela [@pucrio2017, p. 24-25].

Nenhuma errou a soma. Para quem prevê o resultado de uma medição, a lição é incômoda: **a definição escolhe o culpado antes de o relógio começar**. No Banco Alameda, vale escrever na parede, antes da primeira anotação, o que conta como "alguém trabalhando nele".

## A conta do cliente corre à noite e no domingo
A primeira passada achou 2,5% de trabalho. Van der Ham achou 78 minutos em 21 dias, ou 0,26%. O banco holandês é dez vezes pior?

Não dá para dizer. O nosso relógio só anda no expediente: um dia vale 480 minutos. O dele anda o tempo todo: um dia vale 1.440. Os 17 dias da pessoa também estão na conta dele, e não estão na nossa, porque o relógio do Banco Alameda começa no pedido completo. Se tirarmos a espera da pessoa, os 78 minutos dele são 1,5% do que sobra.

| Relógio | O que ele mostra bem | O que ele esconde |
|---|---|---|
| Minutos de expediente | O que a equipe pode mudar | Que cinco dias úteis são uma semana inteira na vida de quem espera |
| Tempo corrido | O que a pessoa vive | Que parte da demora é noite e fim de semana |

Mostre os dois. Só não compare a porcentagem de um com a do outro, nem use a do vizinho para se sentir melhor.

## "A equipe está ocupada" não quer dizer "o pedido está andando"
Davi jurava que o pedido tomava um dia inteiro de trabalho. É a previsão natural de quem passa o dia trabalhando sem parar. O erro está em trocar o ponto de vista: a equipe tem sempre um pedido na mão, e cada pedido quase nunca tem alguém da equipe.

A troca explica por que duas propostas vencem quase todas as reuniões. Uma é contratar. A outra é comprar uma ferramenta que acelera a tarefa. As duas atacam o que se vê: gente ocupada. A espera não aparece em nenhuma mesa, porque ninguém está fazendo nada com aquele pedido.

Um trabalho de conclusão de curso da Universidade Federal de Uberlândia testou a intuição de mexer nas pessoas. Isadora Gallo e João Paulo Ciabati simularam a retaguarda de uma empresa de crédito imobiliário, com 12 pessoas e 2.037 propostas por ano. Passar uma pessoa de um grupo para o outro não mudou **nada**: 1.485 propostas concluídas antes, 1.485 depois, repetição por repetição [@gallo2026, p. 51]. As duas pontas da troca tinham folga. A seção "Quebre de propósito" volta a esse caso, porque ele guarda uma armadilha melhor ainda.

## Um pedido "típico" costuma ser o que mais marcou
Nina escolheu um pedido típico. Típico segundo quem? Quem trabalha com pedidos lembra dos que deram trabalho. Quem atende o telefone lembra dos que atrasaram. O caso que vem à cabeça primeiro quase nunca está no meio.

Guarde essa desconfiança para a próxima seção. Os 960 minutos de espera antes do risco vieram de **um** pedido. Vamos descobrir, só com a regra que a equipe descreveu, se ele era o do meio.

# rodar
## Quanto da espera se explica por falta de gente?
A folha de Nina tem 2.340 minutos de espera. Davi diz que falta gente. Rita fala do lote. Dá para separar os dois com uma conta, sem medir mais nada.

A pergunta é esta: **se os pedidos passassem de uma mesa para outra na hora, quanto eles ainda esperariam só porque as pessoas estão ocupadas?** O que passar disso não é culpa da quantidade de gente.

Vamos precisar de números que a primeira passada não deu. São inventados, como todos do Banco Alameda. Chegam 24 pedidos por dia. Já contamos as duas pessoas que as agências emprestaram no acordo de [aula:fasea], e a análise dos casos comuns tem agora duas pessoas, com 450 minutos úteis cada uma. As outras etapas usam o dia inteiro, de 480.

| Etapa | Trabalho por pedido | Pessoas | Parte do tempo ocupada |
|---|---|---|---|
| Conferir documentos | 20 min | 2 | 50% |
| Analisar o risco | 30 min | 2 | 80% |
| Criar a conta | 5 min | 1 | 25% |
| Avisar a pessoa | 5 min | 1 | 25% |

A ocupação da análise sai de $24 \times 30 = 720$ minutos de trabalho por dia, divididos por $2 \times 450 = 900$ minutos disponíveis. Ela é a mais ocupada das quatro, e portanto o gargalo.

A teoria das filas diz quanto se espera em uma mesa com $m$ pessoas, trabalho médio $t$ e ocupação $u$, quando chegadas e durações variam bastante, do jeito que o acaso varia [@tue2018, p. 73-74]:

$$ \text{espera} = \frac{Q}{1-u} \times \frac{t}{m} $$

$Q$ é a chance de encontrar todo mundo ocupado. Com duas pessoas, $Q = 2u^2/(1+u)$. Para a análise, $Q = 1{,}28/1{,}8 = 0{,}71$, e a espera é $0{,}71/0{,}20 \times 15 = 53$ minutos.

| Etapa | Espera medida | Espera que a ocupação explica | O resto |
|---|---|---|---|
| Conferir documentos | 600 | 7 | 593 |
| Analisar o risco | 960 | 53 | 907 |
| Criar a conta | 480 | 2 | 478 |
| Avisar a pessoa | 300 | 2 | 298 |
| **Total** | **2.340** | **63** | **2.277** |

```svg alt="Espera medida de 600, 960, 480 e 300 minutos; a falta de gente explica 7, 53, 2 e 2" legenda="A barra tracejada é a espera medida. A faixa verde, na mesma escala, é a parte que existiria só porque as pessoas estão ocupadas."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Minutos de espera antes de cada etapa</text><text x="14" y="54" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Conferir</text><rect x="14" y="60" width="174.0" height="22" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><rect x="14" y="60" width="3" height="22" rx="2" fill="#34d399"/><text x="196.0" y="77" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">600</text><text x="386" y="54" font-size="15" text-anchor="end" fill="#34d399">7 por falta de gente</text><text x="14" y="106" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Analisar</text><rect x="14" y="112" width="278.4" height="22" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><rect x="14" y="112" width="15.37" height="22" rx="2" fill="#34d399"/><text x="300.4" y="129" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">960</text><text x="386" y="106" font-size="15" text-anchor="end" fill="#34d399">53 por falta de gente</text><text x="14" y="158" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Criar a conta</text><rect x="14" y="164" width="139.2" height="22" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><rect x="14" y="164" width="3" height="22" rx="2" fill="#34d399"/><text x="161.2" y="181" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">480</text><text x="386" y="158" font-size="15" text-anchor="end" fill="#34d399">2 por falta de gente</text><text x="14" y="210" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Avisar</text><rect x="14" y="216" width="87.0" height="22" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><rect x="14" y="216" width="3" height="22" rx="2" fill="#34d399"/><text x="109.0" y="233" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">300</text><text x="386" y="210" font-size="15" text-anchor="end" fill="#34d399">2 por falta de gente</text></svg>
```

**Menos de 3% da espera vem de falta de mãos.** Os outros 97% vêm de combinados: quando se junta, quando se abre, quem avisa quem. Contratar mais uma pessoa para a análise, com o lote no lugar, reduziria uma parte dos 53 minutos e não tocaria nos 907.

É também por isso que a decisão da primeira passada supôs que restariam uns 60 minutos de espera depois de acabar com o lote. Aquele resto é a fila que nenhuma reorganização elimina com essa equipe e esse volume.

::: limite O que esta conta supõe
Que as pessoas só fazem isso, que os pedidos chegam um a um ao longo do dia e que as durações variam muito. Se a mesma pessoa também atende telefone, a ocupação verdadeira é maior, e a parte explicada cresce. Pergunte antes de apresentar o número. A conta serve para saber em que direção olhar, e não para prometer 53 minutos a ninguém.
:::

## A explicação de Rita não fecha, e a aritmética percebe
Rita contou que recebe tudo no fim do expediente e abre na manhã seguinte. Todo mundo aceitou. Iara, a arquiteta, testa a frase com números.

Suponha que os 24 pedidos do dia fiquem em um maço, entregue às 17 h. Na manhã seguinte, duas pessoas abrem um pedido cada, a cada meia hora. O último par começa 330 minutos depois da abertura. Qual é a **pior** espera possível? A do pedido que ficou pronto às 9 h da véspera, esperou as 8 horas do dia e ainda foi o último a ser aberto: $480 + 330 = 810$ minutos.

O pedido de Nina esperou 960. **Nem o caso mais azarado da regra contada por Rita chega lá.** Faltam 150 minutos. Alguém esqueceu de contar alguma coisa.

Nina volta à sala do risco, desta vez sem perguntar "por que demora?". Ela pede: "me mostre o que acontece com um pedido que fica pronto às três da tarde". Descobre duas regras que ninguém tinha mencionado, porque ninguém as considera regras.

- **O maço fecha às 14h30.** O sistema gera a lista nesse horário. O que chegar depois entra no maço do dia seguinte.
- **O maço é aberto de cima para baixo.** Quem chegou por último está em cima. Quem chegou primeiro fica no fundo.

Agora a conta fecha. Um pedido que fica pronto logo depois das 14h30 espera 150 minutos até o fim do dia, mais as 8 horas do dia seguinte, e vai para o fundo do maço: $150 + 480 + 330 = 960$.

::: exemplo O que Iara fez, em uma regra
Quando alguém explicar uma demora, calcule o **pior caso** que a explicação permite. Se o que você mediu for maior, falta uma causa. Se for menor, a explicação pode estar certa, e ainda não está provada.
:::

## O pedido "típico" era o pior de todos
Com a regra completa na mão, dá para calcular a espera de **todos** os pedidos de um maço, e não só a do que Nina seguiu. Suponha chegadas espalhadas por igual ao longo do dia.

| Ordem de abrir o maço | Menor espera | Média | Maior espera | Esperam até um dia útil |
|---|---|---|---|---|
| De cima para baixo, como hoje | 160 | **555** | 950 | 10 de 24 |
| Por ordem de chegada | 490 | **555** | 620 | nenhum |

```svg alt="Espera de 24 pedidos: por ordem de chegada, todos entre 490 e 620 minutos; de cima para baixo, de 950 para o primeiro a 160 para o último" legenda="Cada posição é um pedido do maço, em minutos. A linha verde é um dia útil. As duas ordens têm a mesma média, de 555."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M46 206H392" stroke="#2a3441" stroke-width="1" /><text x="40" y="211.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><path d="M46 124H392" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="40" y="129.39999999999998" font-size="15" text-anchor="end" fill="#34d399">480</text><path d="M46 43H392" stroke="#2a3441" stroke-width="1" /><text x="40" y="47.79999999999998" font-size="15" text-anchor="end" fill="#a9b7c6">960</text><rect x="50.0" y="100.6" width="10" height="105.4" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="55.0" cy="44.5" r="4.5" fill="#facc15"/><rect x="64.4" y="104.0" width="10" height="102.0" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="69.4" cy="47.9" r="4.5" fill="#facc15"/><rect x="78.8" y="102.3" width="10" height="103.7" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="83.8" cy="56.4" r="4.5" fill="#facc15"/><rect x="93.2" y="105.7" width="10" height="100.3" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="98.2" cy="59.8" r="4.5" fill="#facc15"/><rect x="107.6" y="104.0" width="10" height="102.0" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="112.6" cy="68.3" r="4.5" fill="#facc15"/><rect x="122.0" y="107.4" width="10" height="98.6" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="127.0" cy="71.7" r="4.5" fill="#facc15"/><rect x="136.4" y="105.7" width="10" height="100.3" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="141.4" cy="80.2" r="4.5" fill="#facc15"/><rect x="150.8" y="109.1" width="10" height="96.9" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="155.8" cy="83.6" r="4.5" fill="#facc15"/><rect x="165.2" y="107.4" width="10" height="98.6" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="170.2" cy="92.1" r="4.5" fill="#facc15"/><rect x="179.6" y="110.8" width="10" height="95.2" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="184.6" cy="95.5" r="4.5" fill="#facc15"/><rect x="194.0" y="109.1" width="10" height="96.9" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="199.0" cy="104.0" r="4.5" fill="#facc15"/><rect x="208.4" y="112.5" width="10" height="93.5" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="213.4" cy="107.4" r="4.5" fill="#facc15"/><rect x="222.8" y="110.8" width="10" height="95.2" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="227.8" cy="115.9" r="4.5" fill="#facc15"/><rect x="237.2" y="114.2" width="10" height="91.8" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="242.2" cy="119.3" r="4.5" fill="#facc15"/><rect x="251.6" y="112.5" width="10" height="93.5" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="256.6" cy="127.8" r="4.5" fill="#facc15"/><rect x="266.0" y="115.9" width="10" height="90.1" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="271.0" cy="131.2" r="4.5" fill="#facc15"/><rect x="280.4" y="114.2" width="10" height="91.8" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="285.4" cy="139.7" r="4.5" fill="#facc15"/><rect x="294.8" y="117.6" width="10" height="88.4" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="299.8" cy="143.1" r="4.5" fill="#facc15"/><rect x="309.2" y="115.9" width="10" height="90.1" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="314.2" cy="151.6" r="4.5" fill="#facc15"/><rect x="323.6" y="119.3" width="10" height="86.7" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="328.6" cy="155.0" r="4.5" fill="#facc15"/><rect x="338.0" y="117.6" width="10" height="88.4" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="343.0" cy="163.5" r="4.5" fill="#facc15"/><rect x="352.4" y="121.0" width="10" height="85.0" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="357.4" cy="166.9" r="4.5" fill="#facc15"/><rect x="366.8" y="119.3" width="10" height="86.7" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="371.8" cy="175.4" r="4.5" fill="#facc15"/><rect x="381.2" y="122.7" width="10" height="83.3" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="386.2" cy="178.8" r="4.5" fill="#facc15"/><text x="50" y="228" font-size="15" text-anchor="start" fill="#a9b7c6">chegou primeiro</text><text x="392" y="228" font-size="15" text-anchor="end" fill="#a9b7c6">chegou por último</text><circle cx="22" cy="250" r="5" fill="#facc15"/><text x="34" y="255" font-size="15" text-anchor="start" fill="#facc15">de cima para baixo</text><rect x="206" y="242" width="10" height="14" fill="none" stroke="#6aaeff" stroke-width="1.5"/><text x="224" y="255" font-size="15" text-anchor="start" fill="#6aaeff">por ordem de chegada</text></svg>
```

Três coisas saem desta tabela, e nenhuma estava na folha original.

**O pedido de Nina não era típico.** Era o mais azarado do maço. A média é de 555 minutos. Por isso, acabar com o lote tira perto de 900 minutos **daquele** pedido e uns 500 do pedido médio. A primeira passada calculou o ganho com o caso que tinha. Para prometer a alguém, use a média de muitos e a parte que passa do limite.

**Mudar a ordem não muda a média.** O maço tem o mesmo trabalho e as mesmas duas pessoas. A ordem só decide como a demora se reparte. De cima para baixo, quem dá sorte espera menos de três horas, e quem não dá espera dois dias.

**A meta por porcentagem prefere a ordem injusta.** Se a promessa for "até um dia nesta etapa", abrir de cima para baixo cumpre em 10 de 24. Abrir pela ordem de chegada, que parece mais justo, não cumpre em nenhum. Alguém que precise melhorar a porcentagem sem mexer no lote vai descobrir isso depressa. É mais um motivo para o relatório trazer a maior espera ao lado da taxa.

Isso acontece em bancos de verdade? No registro holandês, van der Ham notou que os pedidos da noite e do domingo demoravam mais do que as horas fechadas explicavam, e que a equipe parecia atender primeiro os que chegavam por último [@vanderham2017, p. 10]. Ele inferiu isso dos horários, sem falar com a equipe.

## Depois que o lote acaba, Davi passa a ter razão
O banco muda a passagem. Cada pedido conferido segue na hora. O gargalo, que estava escondido atrás do combinado, aparece.

Veja a espera na análise conforme o volume cresce, com as mesmas duas pessoas:

| Pedidos por dia | Ocupação | Espera média | Esperam até 420 minutos |
|---|---|---|---|
| 24 | 80% | 53 min | 99,7% |
| 26 | 87% | 91 min | 98% |
| 27 | 90% | 128 min | 95% |
| 28 | 93% | 203 min | 86% |
| 29 | 97% | 428 min | 63% |
| 30 | 100% | cresce sem parar | |

```svg alt="Curva da espera na análise: 53 minutos com 24 pedidos por dia, 128 com 27 e mais de 400 com 29; a linha vermelha marca 30" legenda="Na altura, a espera média em minutos, já sem o maço. A curva parece mansa até 26 e muda de temperamento logo depois."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M52 214H382" stroke="#2a3441" stroke-width="1"/><text x="46" y="219.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><path d="M52 134H382" stroke="#2a3441" stroke-width="1"/><text x="46" y="139.0" font-size="15" text-anchor="end" fill="#a9b7c6">200</text><path d="M52 54H382" stroke="#2a3441" stroke-width="1"/><text x="46" y="59.0" font-size="15" text-anchor="end" fill="#a9b7c6">400</text><path d="M52.0 204.4 L55.3 204.2 L58.6 204.0 L61.9 203.9 L65.2 203.7 L68.5 203.5 L71.8 203.3 L75.1 203.1 L78.4 202.9 L81.7 202.7 L85.0 202.5 L88.3 202.3 L91.6 202.0 L94.9 201.8 L98.2 201.6 L101.5 201.3 L104.8 201.1 L108.1 200.8 L111.4 200.6 L114.7 200.3 L118.0 200.0 L121.3 199.8 L124.6 199.5 L127.9 199.2 L131.2 198.9 L134.5 198.6 L137.8 198.3 L141.1 197.9 L144.4 197.6 L147.7 197.2 L151.0 196.9 L154.3 196.5 L157.6 196.1 L160.9 195.8 L164.2 195.4 L167.5 194.9 L170.8 194.5 L174.1 194.1 L177.4 193.6 L180.7 193.2 L184.0 192.7 L187.3 192.2 L190.6 191.6 L193.9 191.1 L197.2 190.5 L200.5 190.0 L203.8 189.4 L207.1 188.7 L210.4 188.1 L213.7 187.4 L217.0 186.7 L220.3 186.0 L223.6 185.2 L226.9 184.4 L230.2 183.6 L233.5 182.8 L236.8 181.9 L240.1 180.9 L243.4 179.9 L246.7 178.9 L250.0 177.8 L253.3 176.6 L256.6 175.4 L259.9 174.2 L263.2 172.8 L266.5 171.4 L269.8 169.9 L273.1 168.3 L276.4 166.6 L279.7 164.8 L283.0 162.8 L286.3 160.8 L289.6 158.6 L292.9 156.2 L296.2 153.6 L299.5 150.9 L302.8 147.9 L306.1 144.6 L309.4 141.1 L312.7 137.2 L316.0 132.9 L319.3 128.2 L322.6 122.9 L325.9 117.0 L329.2 110.4 L332.5 102.9 L335.8 94.4 L339.1 84.5 L342.4 72.9 L345.7 59.3 L349.0 42.9" fill="none" stroke="#facc15" stroke-width="3"/><path d="M382 30V214" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="52" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="118" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">22</text><text x="184" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="250" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">26</text><text x="316" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">28</text><text x="382" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="217" y="256" font-size="15" text-anchor="middle" fill="#e6edf3">pedidos por dia</text><circle cx="184" cy="193" r="6" fill="#34d399"/><text x="178" y="178.66666666666666" font-size="15" text-anchor="end" fill="#34d399">hoje: 53 min</text><circle cx="283" cy="163" r="6" fill="#6aaeff"/><text x="273" y="150.84210526315786" font-size="15" text-anchor="end" fill="#6aaeff">último que cumpre 90%</text><text x="372" y="24" font-size="15" text-anchor="end" fill="#fb8b8b">duas pessoas não passam de 30</text></svg>
```

Por que 420? A promessa é de um dia útil, 480 minutos, e o trabalho consome 60. Sobram 420 para todas as esperas. Supondo que as outras três etapas fiquem perto de zero, a análise pode usar quase tudo.

Leia a tabela com a folha da fase A do lado. A promessa é de 90%. Com 27 pedidos por dia, ela se sustenta. Com 28, não, embora a **média**, de 203 minutos, ainda pareça ótima. E o piloto foi assinado com até 10 pedidos novos por dia, o que levaria o total a 34. Duas pessoas conseguem 30.

**O limite negociado na fase A não cabe.** Cabem três pedidos novos por dia, e não dez. Com uma terceira pessoa na análise, 34 por dia dariam 76% de ocupação e espera média de 24 minutos, e a promessa voltaria a caber.

Davi dizia que faltava gente, e a conta da primeira tabela o desmentiu. Agora ele está certo. As duas afirmações eram sobre momentos diferentes: **enquanto o lote existe, mais gente não ajuda; quando ele acaba, a gente passa a ser o limite**. Iara leva a linha de volta à mesa que assinou a promessa. É para isso que o ciclo permite voltar, como mostra [aula:iteracao]: a fase B não obedece à fase A em silêncio. Ela confere.

## A média do dia esconde a hora em que a fila nasce
A tabela supõe que os pedidos chegam espalhados. Quase nunca é assim, e uma dissertação da Universidade Federal de Itajubá mostra o efeito em uma agência bancária de verdade.

Fabiano Leal mapeou e simulou o atendimento de uma agência da Caixa Econômica Federal, com dados colhidos durante dois meses. A fila nascia logo na abertura, e em alguns casos não era absorvida até a porta fechar para novos clientes. A conclusão dele sobre gente é precisa: **não eram necessários caixas extras o dia todo**. Eram necessários no começo, e depois essas pessoas podiam voltar a outras tarefas [@leal2003, p. 200]. Para quem ia receber um benefício, o tempo de atendimento era menos de 5% do tempo total na agência [@leal2003, p. 200].

Leve isso para o Banco Alameda. Se metade dos 24 pedidos chegar entre 9 h e 11 h, a ocupação média continua em 80%, e a do começo da manhã passa de 100%. A resposta deixa de ser "mais uma pessoa" e vira "duas horas de mais uma pessoa". É mais barato, e só aparece para quem mede por hora.

## A manhã de Rita também entra na conta
Falta ouvir a objeção de Rita: com pedidos chegando o dia todo, ela perde a manhã silenciosa dos casos difíceis. A primeira passada resolveu com um horário protegido. A pesquisa ajuda a desenhar esse horário, e não confirma a versão fácil de nenhum dos lados.

Bradley Staats e Francesca Gino analisaram dois anos e meio de transações na linha que processa pedidos de crédito habitacional de um banco japonês. **Dentro de um dia**, repetir a mesma tarefa andava junto com mais produtividade. **Ao longo de vários dias**, quem variava de tarefa rendia melhor [@staats2012]. Rita tem razão sobre a manhã, e não necessariamente sobre o mês.

Maria Ibanez e colegas olharam 2,4 milhões de laudos de radiologia. Médicas e médicos mudavam a ordem da fila por conta própria, juntando exames parecidos ou adiantando os curtos. Isso **reduziu** a produtividade: escolher também custa tempo. Só que, quando os parecidos já chegavam juntos, sem ninguém escolher, havia ganho [@ibanez2018]. Lemos o resumo dos dois trabalhos.

Juntas, as duas pesquisas sugerem um desenho, que é inferência nossa: **o agrupamento deve vir pronto na fila, e não ser garimpado por quem atende**. No Banco Alameda, o sistema separa os casos difíceis na chegada e os entrega a Rita em bloco, das 9 h às 10h30, sem telefone. Os comuns fluem o dia todo para as duas analistas, por ordem de chegada. Rita mantém o silêncio, o maço acaba, e ninguém gasta a manhã escolhendo.

## Uma fila para todos ou uma fila para cada pessoa?
Se são duas analistas, cada uma deve ter os seus pedidos ou as duas puxam da mesma fila? A fórmula responde sem hesitar. Com 12 pedidos por dia para cada uma, em filas separadas, a espera média seria de 120 minutos. Na fila única, 53. Juntar evita que uma fique parada enquanto a outra acumula.

Hummy Song, Anita Tucker e Karen Murrell encontraram o contrário em um pronto-socorro. Quando cada médico tinha os próprios pacientes, a permanência média foi 17% **menor** do que com a fila comum. As entrevistas sugerem o motivo: quem é dono do paciente cuida do caminho dele, cobra o exame, libera o leito [@song2015].

A fórmula errou? Ela supõe que o trabalho por pedido é o mesmo nos dois arranjos. No hospital, ter dono mudou o próprio trabalho. No Banco Alameda, a tarefa de analisar é bem delimitada, e a fila única deve ganhar. A tarefa de **levar o pedido até o fim** não é de ninguém, e ali um dono pode valer mais do que qualquer fórmula. É a próxima pergunta.

# linhas
## Linha 1: a régua decide o que pode ser visto
"Um dia útil tem 480 minutos de expediente." A frase parece um detalhe de conversão. Ela tira da conta a noite, o domingo e o feriado. É uma boa escolha para quem vai mudar a operação, porque ninguém no banco vai trabalhar às três da manhã.

A mesma escolha seria ruim no cartaz. Cinco dias úteis, a partir de uma quinta-feira, terminam na quinta seguinte. A pessoa conta sete dias, e está certa. Uma folha de fase B deveria trazer as duas colunas: **minutos de expediente**, para achar a causa, e **dias corridos**, para lembrar de quem.

## Linhas 2 a 5: cada espera tem um tipo, e o tipo aponta quem precisa estar na sala
Katsiaryna Lashkevich e colegas propõem cinco causas para a espera entre duas atividades e um método para encontrá-las no registro. Quando duas causas aparecem no mesmo intervalo, só a dominante é contada, e o lote vem primeiro: se a pessoa está ausente **e** o maço não fechou, a espera é do maço, porque nada começaria de qualquer jeito [@lashkevich2022, p. 6].

A descrição das causas está em [aula:vsm]. Para a fase B, interessa a coluna que o artigo não traz, e que é nossa: quem pode mudar cada uma.

| Causa | No Banco Alameda | Quem pode mudar | Precisa de sistema? |
|---|---|---|---|
| Lote | Maço das 14h30 | As duas equipes, juntas | Talvez, para mudar a hora da lista |
| Disputa pela mesma pessoa | Os 53 minutos da análise | Quem controla o quadro de pessoal | Não |
| Prioridade | O maço aberto de cima para baixo | Quem define a ordem | Não |
| Pessoa fora do horário | Conta criada só por uma pessoa, até as 16 h | Quem define os turnos | Não |
| Fora do registro | Foto ilegível devolvida por e-mail | Ninguém sabe ainda | Primeiro, perguntar |

A coluna da direita costuma surpreender a sala. Das cinco causas, três se resolvem sem tocar em tecnologia.

No registro real em que o método foi testado, de uma fábrica com 225 casos, a espera se dividiu assim: 57% porque a pessoa estava fora do horário, 22% por lote, 9% por prioridade, 8% por fatores externos e **4% por disputa** pela mesma pessoa [@lashkevich2022, p. 13]. É um caso só, de outro setor, e a proporção não se transporta. O que se transporta é a pergunta: a parte da espera que mais gente resolveria pode ser a menor de todas.

## Linha 6: a anotação de Davi é uma decisão sem dono
"Os pedidos vão para a análise em lote, no fim do expediente." Leia a frase procurando o sujeito. Quem decidiu? Desde quando? Quem poderia desfazer? A voz da frase é a de um fenômeno da natureza, como a maré.

Toda passagem entre equipes contém uma decisão, e quase sempre ela está escrita desse jeito, quando está escrita. A ficha abaixo obriga a frase a ganhar sujeito.

| Pergunta | Passagem da conferência para a análise, hoje | Como vai ficar |
|---|---|---|
| O que passa? | O pedido e um campo "observações" livre | O pedido e três marcas fixas: completo, foto legível, caso comum |
| Quando passa? | Às 14h30, em maço | Assim que a conferência termina |
| Quem entrega? | Ninguém: a lista sai sozinha | Quem conferiu |
| Quem recebe, e como sabe? | Quem abrir a lista de manhã | A fila mostra a chegada; nada fica mais de uma hora sem aceite |
| O que volta, e por quê? | "Está faltando coisa", por mensagem | Só por um dos três motivos fixos, contado toda semana |
| Quem decide mudar a regra? | Não se sabe | Davi e Rita, juntos; Iara registra |

```svg alt="Conferência entrega o pedido, análise aceita em até uma hora; a volta só acontece por um de três motivos contados; Davi e Rita são donos da regra" legenda="Leia a seta amarela pelos dois lados: entregar e aceitar. A tracejada é a devolução, que também precisa de regra."
<svg viewBox="0 0 400 204" font-family="system-ui"><rect width="400" height="204" fill="#0f1419"/><rect x="10" y="48" width="112" height="74" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="66" y="80" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Conferência</text><text x="66" y="102" font-size="15" text-anchor="middle" fill="#e6edf3">entrega</text><rect x="278" y="48" width="112" height="74" rx="6" fill="#2b2140" stroke="#c084fc" stroke-width="2"/><text x="334" y="80" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">Análise</text><text x="334" y="102" font-size="15" text-anchor="middle" fill="#e6edf3">aceita</text><path d="M122 85H268" stroke="#facc15" stroke-width="3"/><path d="M278 85l-14 -7v14z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M122 85H266"/></circle><text x="200" y="70" font-size="15" text-anchor="middle" fill="#facc15">em até 1 hora</text><text x="200" y="28" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Donos da regra: Davi e Rita</text><path d="M334 122V164H66V132" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M66 122l-7 14h14z" fill="#fb8b8b"/><text x="200" y="186" font-size="15" text-anchor="middle" fill="#fb8b8b">volta por um de três motivos, contados</text></svg>
```

A quarta linha merece atenção. Uma passagem tem dois lados: **entregar** e **aceitar**. Quando só existe o primeiro, o pedido pode ficar em um lugar em que a conferência acredita que já passou e a análise não sabe que chegou. Nenhuma das duas está errada, e ele não é de ninguém.

## Os quatro mapas, um sobre o outro, em uma tabela
A seção "A ideia" prometeu sobrepor os mapas. Isso cabe em uma matriz. Cada linha é um passo que a pessoa vive, e as colunas trazem o que os outros três mapas dizem dele.

| Passo | Capacidade usada | Quem faz | Quem decide a regra | Quem responde pela espera **antes** dele |
|---|---|---|---|---|
| Conferir documentos | Receber e validar | Operações | Risco | Ninguém |
| Analisar o risco | Avaliar risco | Risco | Risco | Ninguém |
| Criar a conta | Registrar conta | Cadastro | Tecnologia | Ninguém |
| Avisar a pessoa | Comunicar | Atendimento | Comercial | Ninguém |

Leia a última coluna de cima para baixo. O banco tem dona ou dono para cada passo e para nenhum intervalo. Os 2.340 minutos cabem inteiros nessa coluna.

A quarta coluna conta outra coisa. Em três dos quatro passos, quem faz não é quem decide a regra. Operações confere segundo um critério do risco e só descobre que ele mudou quando os pedidos começam a voltar. Uma regra alheia é uma passagem também: o que passa é uma instrução, e ela pode ficar parada no caminho tanto quanto um pedido.

Preencher essa matriz leva uma tarde. Quando duas pessoas põem nomes diferentes na mesma casa, você achou uma disputa que já existia e ninguém tinha visto.

## Nenhum par de mudanças cumpre a promessa
A primeira passada comparou três mudanças, uma de cada vez. Nenhuma chegava a um dia útil. E duas juntas?

| Mudanças, no melhor caso | Prazo que sobra | Cabe em 480? |
|---|---|---|
| Passar na hora | 1.500 | não |
| Passar na hora e automatizar conta e aviso | 720 | não |
| Passar na hora e receber o pedido já conferido | 900 | não |
| Automatizar conta e aviso e receber conferido | 1.020 | não |
| As três | 120 | **sim** |

A conta usa o pedido de Nina. É a primeira notícia séria que a fase B leva de volta: a promessa de um dia não custa **um** projeto. Custa três, e o ganho só aparece para a pessoa que espera quando o terceiro termina. Quem aprovar o primeiro precisa saber disso no dia da aprovação.

Vale repetir a tabela com a **média** de muitos pedidos antes de desistir da promessa ou de confirmá-la. Um caso azarado exagera o tamanho de cada pedaço. A conclusão pode mudar de "três mudanças" para "duas", e a diferença é um orçamento inteiro.

## Trinta jeitos conhecidos de mudar um processo, e o que cada um estraga
Redesenhar não começa do zero. Selma Limam Mansar, Farhi Marir e Hajo Reijers reuniram trinta práticas que consultores e pesquisadores já usavam, e as organizaram pelo que cada uma mexe: a pessoa atendida, as tarefas, a ordem, a organização, a informação, a tecnologia, o mundo de fora [@limam2003, p. 118]. Os mesmos autores usam uma ideia de outra dupla, o **quadrilátero** de tempo, custo, qualidade e flexibilidade: em geral, melhorar um lado enfraquece outro [@limam2003, p. 119].

Oito das trinta servem ao caso. Os nomes em português e as duas últimas colunas são nossos.

| Prática | No Banco Alameda | O que melhora | O que pode piorar |
|---|---|---|---|
| Eliminar tarefa | Tirar a segunda verificação do mesmo dado | Tempo e custo | Qualidade, se a primeira falhar |
| Juntar tarefas | Quem confere também cria a conta | Uma passagem a menos | Erro de quem ainda não aprendeu |
| Separar por tipo | Casos comuns e difíceis em filas distintas | Tempo dos comuns | Os difíceis viram segunda classe |
| Fazer ao lado | Preparar a conta durante a análise | Tempo | Trabalho jogado fora se o pedido for recusado |
| Trocar a ordem | Fazer primeiro a verificação que mais recusa | Trabalho das etapas seguintes | A pessoa ouve o não antes de ser conhecida |
| Dar um dono ao caso | Uma pessoa acompanha o pedido até o aviso | A pessoa sabe a quem perguntar | Férias, e carga desigual |
| Levar o controle para o começo | O formulário recusa foto ilegível | Menos devolução | Trava quem tem celular simples |
| Automatizar | Conta e aviso criados pelo sistema | Tempo e erro de digitação | O caso estranho fica sem ninguém |

A última coluna não é motivo para não agir. É o que deve estar escrito ao lado da decisão, com o nome de quem vai olhar.

Os autores oferecem as práticas como repertório para lembrar soluções de casos parecidos, e não como lista ordenada por eficácia. Eles próprios registram que, no campo, o redesenho costuma sair da experiência de especialistas, e não de um método que calcule a melhor opção [@limam2003, p. 116]. Trate a tabela como cardápio.

## Um dono para o caso inteiro: o que se ganha e até onde a ideia escorrega
A sexta linha tem história. Nos anos 1990, ela foi a bandeira de quem queria acabar com a linha de montagem de papel: em vez de várias mesas, uma pessoa ou um time pequeno cuida do pedido até o fim. No Banco Alameda, o ganho aparece rápido. A pessoa que pediu a conta sabe com quem falar, e alguém percebe quando o pedido para.

Hans Pruijt, sociólogo, reconta um dos exemplos preferidos dos autores que lançaram a reengenharia, o de uma empresa de telefonia dos Estados Unidos que ligava clientes a operadoras de longa distância. O plano tinha três passos. Primeiro, um time cuidaria do caso inteiro. Depois, uma pessoa só, com tecnologia nova. Por fim, um sistema em que **o próprio cliente faria o trabalho**. A redução esperada no custo de mão de obra era de 93% [@pruijt1998, p. 263].

Leia os três passos como arquiteta. O primeiro acaba com passagens. O segundo concentra a carga em alguém. O terceiro não acaba com a tarefa: muda quem a faz, e a tira do relógio da empresa. Cada passo pode ser uma boa decisão. O que não pode é a sala aprovar o primeiro sem saber que existe um plano para o terceiro.

| Desenho | Passagens | Quem carrega o peso | Pergunta antes de aprovar |
|---|---|---|---|
| Quatro equipes, como hoje | Quatro | Quem espera | Quem responde pelos intervalos? |
| Time do caso inteiro | Nenhuma dentro do time | O time, que precisa aprender tudo | Quem não couber no cargo novo vai para onde? |
| Uma pessoa dona do caso | Nenhuma | Uma pessoa | O que acontece nas férias dela? |
| Dona do **acompanhamento**, com as quatro equipes | Quatro, vigiadas | Pouco peso novo | Ela pode cobrar as equipes, ou só avisar? |

No Banco Alameda, a quarta linha é a mais barata de testar. Ninguém muda de cargo. Uma pessoa por semana recebe a lista do que está parado há mais de uma hora em uma passagem e tem o direito de ligar para quem recebe. Se a lista ficar curta em um mês, o cargo novo nem precisa existir.

O argumento a favor de ter dono vem do pronto-socorro da seção anterior, e lá o dono era quem fazia o trabalho [@song2015]. Se vale para quem só acompanha, não sabemos. É uma das perguntas abertas do fim desta aula.

## O que a fase B entrega: uma lista em que nem tudo é sistema
A saída da fase B é a diferença entre o hoje e o necessário, com nome e destino. Esta é a do Banco Alameda.

| Lacuna | Hoje | Necessário | Quem fecha | Vai para |
|---|---|---|---|---|
| Passagem para a análise | Maço às 14h30 | Na hora, com aceite | Davi e Rita | Regra nova, já nesta semana |
| Ordem de abertura | De cima para baixo | Por chegada | Rita | Regra nova, já nesta semana |
| Capacidade com o piloto | 30 por dia | 34 por dia | Quem aprova o quadro de pessoal | Volta à fase A |
| Pedido completo na entrada | Conferido por uma pessoa | Conferido no envio, com saída humana | Produto digital | Dados e aplicações |
| Conta e aviso | Dois passos manuais | Sem espera | Tecnologia | Aplicações |
| Relógio da passagem | Não existe | Hora de entrega e de aceite, gravadas | Nina e tecnologia | Dados |
| Verificação repetida | Duas equipes, mesmo dado | Uma, com registro que a outra aceite | Risco e operações | Dados |

São sete lacunas. Duas fecham com uma conversa. Uma devolve uma decisão a quem assinou a promessa. Quatro descem para as fases de dados e aplicações, e chegam lá com um **porquê**.

Compare com o começo da história. Caio tinha um projeto pronto: trocar o sistema de análise. Ele não aparece em linha nenhuma. O trabalho de tecnologia que apareceu é menor, está em outro lugar e tem a quem servir.

# quebre
## O gargalo que só existia no modelo
A primeira passada quebrou por otimizar a parte errada. Aqui o erro é anterior: achar um gargalo que não existe.

No estudo de Uberlândia sobre a retaguarda de crédito imobiliário, a primeira versão da simulação mostrou um problema evidente. Mais de 500 propostas se acumulavam na conferência de documentos, e só 1.142 terminavam no ano [@gallo2026, p. 39]. Quem visse aquele painel contrataria gente para a conferência no mesmo dia.

A fila era falsa. O programa de simulação, quando ninguém diz quantas propostas uma etapa atende ao mesmo tempo, supõe **uma**. A etapa tinha quatro pessoas, e o modelo mantinha três paradas. Com o valor corrigido, a fila sumiu, sem que nenhum dado mudasse [@gallo2026, p. 39-40].

Os autores descobriram porque **compararam o modelo com a operação** antes de tirar conclusões. A empresa não tinha aquele acúmulo. É a mesma atitude de Iara com a explicação de Rita: quando a conta e o mundo discordam, uma das duas está incompleta.

Corrigido o modelo, apareceu o que importava. No fim do ano, 554 propostas continuavam abertas, e 552 delas estavam na vistoria do imóvel ou no jurídico, etapas **feitas por terceiros** [@gallo2026, p. 19, 41-43]. Dentro de casa, a espera média na conferência era de um segundo e meio [@gallo2026, p. 60]. Reduzir a papelada devolvida à metade poupou 259 horas de trabalho por ano e não aumentou em nada o número de propostas concluídas [@gallo2026, p. 8, 60].

| Pergunta | Resposta fácil | O que o estudo mostra |
|---|---|---|
| Onde está a fila? | Na conferência, que vive cheia de trabalho | Fora da empresa |
| Remanejar gente ajuda? | Claro | Nada mudou |
| Reduzir devolução ajuda? | Vai acelerar tudo | Poupa trabalho, e não encurta o prazo |

::: limite O que este estudo permite dizer
É um trabalho de conclusão de curso, com uma empresa, dentro de uma simulação. O modelo foi ajustado até reproduzir os números de um artigo anterior sobre o mesmo processo, que ainda estava para ser publicado. Atividades como tirar dúvidas de clientes ficaram fora, e os autores avisam que a baixa ocupação de um dos grupos não autoriza cortar ninguém [@gallo2026, p. 74].
:::

A pergunta que fica para a fase B: **o seu mapa termina na porta da empresa?** Se a maior espera estiver depois dela, o assunto é contrato e acordo com terceiros, e nenhuma reorganização interna vai alcançá-la.

## Um país mede a abertura de empresas, e a régua não vê quem espera
O governo federal publica quanto tempo leva para abrir uma empresa no Brasil. O número caiu muito: 5 dias e 9 horas em janeiro de 2019, 1 dia e 16 horas em abril de 2022 [@mapa2022, p. 19]. É uma mudança de processo de verdade, com análise automática de nome e de endereço no lugar de gente lendo pedidos.

O manual do painel, atualizado em junho de 2026, explica o que o relógio conta. Ele soma a análise do endereço e do nome com a análise do registro. **Não entram** os períodos em que a pessoa reúne documentos, corrige um erro ou cumpre uma exigência. Sábados, domingos e feriados nacionais também ficam fora [@mapamanual, p. 3]. O manual diz com todas as letras que o resultado não corresponde à jornada inteira de quem abre a empresa.

O número é honesto, porque vem com a definição ao lado. O risco está em quem o repete sem ela. Suponha um caso inventado: a exigência está mal escrita, a pessoa leva nove dias para entender o que falta, e o relógio registra poucas horas. A demora foi causada pelo órgão e aparece, se aparecer, como demora do cidadão. Nenhum painel vai denunciar um formulário confuso. É preciso medir também **quantas vezes o pedido volta, e por qual motivo**.

A média nacional também escondia lugares. Entre o fim de 2022 e abril de 2023, o tempo do país subiu 6 horas, para 1 dia e 6 horas. São Paulo dobrou, de 1 dia e 1 hora para 2 dias e 2 horas, enquanto Sergipe registrava 7 horas [@mapa2023, p. 1, 25].

E a régua mudou. A partir de dezembro de 2025, um passo de informação tributária passou a acontecer **antes** da emissão do número da empresa. Os tempos medidos subiram, e o próprio manual avisa que a série precisa ser lida com essa quebra [@mapamanual, p. 3]. Mover uma tarefa para dentro ou para fora do trecho medido muda o número sem que a vida de ninguém mude na mesma proporção. No seu banco, antes de comemorar uma queda, pergunte o que saiu do trecho.

## Controlar mais também é uma passagem
O banco holandês já tinha aberto os seus registros uma vez, com dados de 2011 e 2012. A comparação traz uma surpresa. O prazo médio subiu de **8 para 22 dias** [@vanderham2017, p. 7]. Entre um registro e outro, o processo ganhou eventos novos de suspender, retomar e interromper, sinal de um sistema de acompanhamento que não existia. O trabalho sobre os empréstimos continuou o mesmo [@vanderham2017, p. 5].

Seria tentador concluir que o controle atrasou tudo. O autor não vai tão longe, e nós também não: o volume cresceu muito no período, os tipos de empréstimo podem ter mudado, e ele mesmo diz que uma comparação justa pediria ajustes. O que se pode afirmar é mais modesto. **Um sistema feito para acompanhar o trabalho não encurtou o prazo por existir.** Medir a passagem, como a nossa folha pede, custa um registro a mais. Se ninguém usar esse registro para mudar uma regra, ele será só mais uma etapa.

## Dois relógios certos que, juntos, erram por dois dias
Marcio Romero, em uma tese da Universidade Nove de Julho, usou arquitetura corporativa, desenho de processos e mineração de registros em empresas brasileiras. Um dos casos parece escrito para esta aula.

Clientes que já tinham pagado continuavam aparecendo como devedores. O sistema financeiro processava os pagamentos. O sistema de atendimento recebia os dados do financeiro. Cada um tinha a sua rotina, e as duas funcionavam. Só que a baixa do pagamento era sincronizada **depois** do ciclo que atualizava o atendimento. O que deveria ser visto em 24 horas aparecia em 48, e a resposta à pessoa podia chegar em 72 [@romero2021, p. 148].

É o maço das 14h30 com máquinas no lugar de gente. Quem olhasse cada sistema veria tudo verde. A espera morava na ordem entre os dois. Automatizar a passagem, portanto, não acaba com o lote: pode escondê-lo em um horário de rotina que ninguém da operação sabe que existe.

A tese relata que o método combinado reduziu em 60% o tempo de mapeamento. O autor pede cautela com esse número, porque parte do levantamento já estava pronta quando a comparação foi feita [@romero2021, p. 148]. É o tipo de aviso que some quando alguém copia o resumo.

## Metade a setenta por cento falham, segundo quem vendia
A ideia de redesenhar processos teve um nome barulhento nos anos 1990: reengenharia. Vale conhecer o que deu errado, porque a fase B caminha no mesmo terreno.

Hans Pruijt, sociólogo da Universidade Erasmus de Roterdã, separou quatro coisas que circulavam com esse nome: uma moda de consultoria; uma versão nova da gestão que decide tudo de cima; um apelido educado para demissão; e uma prática séria de olhar o trabalho pelo caminho do cliente [@pruijt1998, p. 260-264]. As três primeiras estragaram a quarta. Quando a palavra passou a significar corte, as pessoas deixaram de contar como o trabalho acontecia, e sem isso não há mapa que preste.

O número mais repetido dessa época é que de 50% a 70% dos projetos falhavam. Pruijt lembra de onde ele veio: é uma **estimativa dos próprios autores** do livro que lançou a moda [@pruijt1998, p. 260]. Não é resultado de levantamento. Se você ouvir "70% das transformações falham" em uma reunião, pergunte quem contou, e o que contou como falha.

Ele traz ainda um caso de entregas. Uma empresa acelerou as rotas e apertou a supervisão. Descobriu depois que as pessoas atendidas se importavam menos com o horário exato do que com a conversa com quem entregava, e recuou [@pruijt1998, p. 266]. O exemplo é contado de segunda mão, sem dados. A pergunta que ele deixa é boa: **o que a operação faz hoje, sem constar em nenhum processo, que vai sumir quando o processo ficar enxuto?**

No Banco Alameda, a resposta estava com Davi. A equipe dele telefona para quem parece perdido. Leva seis minutos e não está em nenhuma folha. Nina não anotou, porque não era uma etapa. Se a fase B não escrever essa linha, a próxima versão do processo vai cortá-la sem perceber.

## O mapa apontou um lugar, e alguém leu um nome
Os registros holandeses identificavam cada pessoa por um número. Mais de uma equipe usou esses números. Van der Ham escreveu que alguns usuários "podem ser gargalos" e sugeriu verificar se estavam sobrecarregados [@vanderham2017, p. 12-14]. A equipe do Rio listou pessoas com pouca participação e sugeriu que o trabalho delas, visto como de pouco valor, fosse passado a outras. Na mesma página, em nota de rodapé, reconheceu que algumas dessas pessoas tinham saído ou entrado no meio do período [@pucrio2017, p. 14].

São dois jeitos de ler o mesmo desenho. O primeiro pergunta o que está acontecendo com aquela pessoa. O segundo já traz a sentença. E nenhuma das equipes pôde perguntar a ninguém, porque só tinha o registro.

Uma regra para a folha da fase B: **o mapa traz funções e passagens, nunca nomes ligados a tempos**. Quando a fila de alguém estiver grande, a primeira hipótese é que mandam coisa demais para lá. Como evitar que o mapa de pedidos vire mapa de pessoas é assunto de [aula:vsm].

## "Este mapa não é para cortar ninguém"
Aurélio, arquiteto principal de uma seguradora agrícola fictícia, disse essa frase a 14 peritos, em um galpão, antes da primeira entrevista. Eles visitam lavouras perdidas por granizo e geada. Um pedido de indenização leva 31 dias, e a promessa da fase A é de 15.

A frase funcionou. Zilda, a perita mais antiga, contou o que nenhum sistema registrava: um pedido em cada quatro exige uma segunda viagem, porque a cooperativa manda a foto errada. Outros completaram. Somando a estrada, cada perito perde perto de 6 horas por semana.

O mapa ficou ótimo. São 14 × 6 = 84 horas semanais que uma lista de fotos devolveria. Heitor, o diretor financeiro, leu a folha no mesmo dia e escreveu na margem: "84 ÷ 40 = 2 vagas".

**Ninguém traiu ninguém, e a promessa já estava quebrada.** Aurélio foi sincero e prometeu algo que não era dele. Um arquiteto decide o que entra no mapa. Não decide o que a empresa faz com ele. Heitor fez a conta que se espera do cargo: o prêmio do seguro subiu 18% em dois anos, e há produtor desistindo de segurar a safra. Zilda só sabe que falou a verdade, e que a verdade cabe em uma divisão.

### O caso em que a melhoria levou à demissão
John Sterman, Nelson Repenning e Fred Kofman estudaram a Analog Devices, fabricante de circuitos nos Estados Unidos. Um programa de qualidade cortou os defeitos por dez e o tempo de produção pela metade. A empresa ficou com capacidade sobrando antes de ter produtos novos para ocupá-la. Em 1990, fez a primeira demissão da sua história e reduziu o quadro em quase 12%. Até ali, o número de equipes de melhoria crescia. Depois, o programa parou. O responsável explicou: as pessoas não queriam melhorar tanto que o próprio emprego sumisse [@sterman1994, seção 2].

Seria cômodo parar aqui. Os autores também simularam a promessa de nunca demitir. O compromisso das pessoas se mantinha, e o resultado financeiro de curto prazo ficava **pior**, com risco de a empresa ser comprada antes de colher o ganho [@sterman1994, seção 6]. É um caso e um modelo. Ele não diz "nunca corte". Diz que o ganho de produtividade chega primeiro, o destino da folga precisa ser decidido antes, e quem não decide descobre o destino pela margem de uma folha.

### Três coisas que Aurélio podia fazer
**Esconder a conta.** Tirar as 84 horas da folha protege os peritos por um mês. Protege também a segunda viagem, que é de quem espera.

**Dizer que o uso do mapa não é com ele.** É verdade, e o próximo mapa será feito com gente calada.

**Voltar aos dois.** Foi o que ele fez, e começou por Heitor, com outra conta. Na safra, a empresa contrata 3 peritos temporários por 4 meses, o que dá 12 meses de trabalho, ou uma vaga por ano. E um perito se aposenta em março. As duas coisas somam as duas vagas, sem dispensar ninguém que estava no galpão. O dinheiro aparece ao longo de doze meses, e não neste trimestre. Heitor aceitou, com data para conferir.

Depois, Aurélio voltou ao galpão, e essa foi a conversa difícil:

"Eu disse que este mapa não era para cortar ninguém. Eu não tinha poder para prometer isso. O que tenho agora está assinado por Heitor: até março do ano que vem, nenhuma dispensa sai deste mapa. Os temporários da próxima safra não serão chamados, e isso atinge gente que vocês conhecem. Depois de março, eu não sei. Quando souber, venho dizer aqui."

**O preço.** Três temporários perderam quatro meses de renda, e nenhum estava no galpão. Heitor vai explicar ao conselho uma economia que demora um ano. E Zilda ouviu tudo e não respondeu. Na semana seguinte, contou menos.

::: exercicio Reescreva a promessa
Você vai entrevistar oito pessoas do almoxarifado. A chefe delas pergunta, na porta: "isto vai dar em corte?". Você não sabe. Escreva a resposta, em até cinco frases, e diga a quem perguntaria antes de começar.
:::
::: solucao
Uma versão: "Não sei, e não sou eu quem decide. Perguntei à diretora de operações, e ela me autorizou a dizer que nenhuma decisão sobre pessoas sai deste trabalho antes de junho. O mapa mostra tarefas e passagens, sem nomes. Vocês leem primeiro e corrigem. Se a resposta da diretora mudar, eu aviso no mesmo dia". A pergunta à diretora vem **antes** da primeira entrevista, por escrito: "o que faremos com o tempo que sobrar?".

**Correção, de 0 a 5.** Não promete o que não controla (2). Traz a palavra de quem controla, com data (1). Diz o que o mapa mostra e o que não mostra (1). Combina como avisará se algo mudar (1). "Fiquem tranquilos" zera a questão.
:::

**Um degrau acima.** Como principal, Aurélio acrescenta uma linha à folha da fase B, acima do gargalo: "o que será feito com o tempo que este trabalho libera, e quem assinou". A presidente da seguradora encontra a origem mais atrás. A meta que ela deu a Heitor conta cabeças, e a meta que deu a Aurélio conta dias. Enquanto as duas forem de pessoas diferentes, toda melhoria chegará ao campo com cara de aviso prévio.

## Há esperas que são de quem espera
No banco holandês, a maior parte do prazo ficava depois da oferta: a pessoa recebia a proposta e levava, em média, 12 dias para responder [@vanderham2017, p. 10]. Uma leitura apressada chama isso de desperdício. O relatório da KPMG recomenda contato mais rápido e mais frequente depois da oferta, e também avisa que excesso de ligação pode ser invasivo [@kpmg2017, p. 3-4].

Pense em quem está do outro lado. A pessoa compara com outro banco, conversa em casa, refaz a conta do mês. São doze dias de um trabalho que o registro não vê, e que protege a pessoa de um contrato ruim. Apertar esse trecho melhora o prazo médio do banco e pode piorar a decisão de quem assina.

| Espera | Para que serve | O que fazer |
|---|---|---|
| Pessoa decidindo | Comparar e pensar | Não apressar; dizer até quando vale a oferta |
| Checagem de fraude | Proteger as duas partes | Avisar que existe e quanto leva |
| Prazo legal | Direito de alguém | Cumprir, e não esconder dentro de "análise" |
| Maço das 14h30 | Já serviu para algo; hoje, não se sabe | Investigar e, se não servir, acabar com ela |

A fase B erra quando trata as quatro linhas como iguais. O critério não é o tamanho da espera. É quem perde se ela sumir.

::: debate Descrever primeiro ou mudar primeiro?
**A favor de descrever tudo antes:** sem o hoje escrito, a mudança repete o defeito em outro lugar. E ninguém prova que melhorou.

**A favor de mudar antes:** o maço das 14h30 podia acabar na segunda-feira. Três meses de mapas custam três meses de gente esperando, e boa parte do desenho envelhece antes de ser lida.

**Onde cada lado tem razão:** descreva em detalhe o trecho em que uma decisão cara será tomada. No resto, uma linha por etapa. E, se a mudança se desfaz em um dia, faça o teste no lugar do mapa, com o relógio ligado antes e depois.
:::

# agora
## A folha da fase B do Banco Alameda, preenchida
Uma página. Ela responde à folha da fase A, linha por linha, e devolve o que não coube.

| Parte | Texto |
|---|---|
| Promessa que estamos servindo | 90 em cada 100 pedidos elegíveis em um dia útil |
| Trecho observado | Do pedido completo ao primeiro acesso, casos comuns do aplicativo |
| O que conta como trabalho | Alguém com o pedido aberto e agindo sobre ele |
| Hoje | 2.400 minutos no caso seguido; 60 de trabalho. Média de muitos casos: em medição, pronta no dia 30 |
| Gargalo | Análise de risco, 80% ocupada com 24 pedidos por dia |
| Maior espera | Antes da análise. Causa: maço das 14h30, aberto de cima para baixo |
| Espera que a falta de gente explica | 63 de 2.340 minutos |
| Passagens sem dono | Quatro. Fichas anexas |
| Mudanças necessárias | Três, e nenhum par chega a um dia |
| Volta à fase A | O limite de 10 pedidos novos por dia não cabe com duas pessoas. Cabem 3. Com uma terceira pessoa, cabem os 10 |
| Desce para dados e aplicações | Hora de entrega e de aceite; conferência no envio; conta e aviso; verificação única |
| Quem perde com isto | Rita, a manhã livre; quem tem celular simples, o envio sem ajuda |
| O que a operação faz e não está no processo | O telefonema de Davi. Fica |
| Conferimos de novo em | 30 dias |

Os números são inventados. A linha "quem perde com isto" raramente aparece em documentos de arquitetura. Escrevê-la custa um minuto e evita que a pessoa descubra na reunião de lançamento.

## Dois dias para fazer a primeira versão
Este roteiro é sugestão da aula, para um processo com até meia dúzia de etapas.

1. **Primeira hora: escreva a régua.** O que é trabalho, o que é espera, quando o relógio começa e quando para. Duas pessoas leem e dizem o que entenderam.
2. **Manhã do primeiro dia: siga cinco pedidos.** Escolha por sorteio, e não por fama. Inclua um que ainda não terminou.
3. **Tarde do primeiro dia: visite as passagens.** Para cada uma, a pergunta é "me mostre o que acontece com um pedido que chega às três da tarde".
4. **Manhã do segundo dia: faça as duas contas.** Quanto da espera a ocupação explica? O pior caso de cada explicação alcança o que foi medido?
5. **Depois do almoço: leia a folha para quem faz.** Pergunte o que falta, e quem perde.
6. **Última hora: separe a lista.** O que fecha com uma conversa, o que volta para quem prometeu, o que desce para dados e sistemas.

## Um minuto para contar isto à diretoria
Quem aprova o dinheiro não vai ler a folha inteira. Estas cinco frases cabem em um minuto, e cada uma aguenta uma pergunta.

1. "Um pedido leva cinco dias úteis, e uma hora disso é trabalho."
2. "Falta de gente explica menos de 3% da espera. O resto são combinados entre equipes."
3. "Dois deles mudam nesta semana, sem custo de sistema."
4. "Para prometer um dia, são três mudanças. Duas não chegam."
5. "O limite que assinamos, de dez pedidos novos por dia, só cabe com mais uma pessoa na análise. Precisamos decidir isso hoje."

Repare na ordem. A boa notícia vem antes do pedido, e o pedido é um só. A frase 5 é a mais desconfortável, porque corrige algo que a própria diretoria assinou. Dita agora, custa uma decisão. Dita depois do lançamento, custa a promessa.

Prepare a resposta para a pergunta que sempre vem: "e se a gente comprar o sistema de análise?". Resposta: "ele mexe em 30 minutos de 2.400. Volto a olhar para ele quando a análise passar de 90% de ocupação".

## Como pedir a alguém que abra mão da própria manhã
Rita não estava errada. O maço resolvia um problema real dela. Três frases que respeitam isso, e três que o ignoram.

| Diga | Evite |
|---|---|
| "O que esse maço resolve para você, e que eu não estou vendo?" | "Por que vocês seguram os pedidos?" |
| "Se os difíceis chegarem em bloco às 9 h, o que ainda faltaria?" | "Agora vai ser em tempo real." |
| "Vamos testar por duas semanas. O que faria você querer voltar atrás?" | "É uma decisão da diretoria." |

A terceira frase do lado esquerdo é a mais útil. Quem diz em voz alta o que a faria desistir está ajudando a desenhar o teste.

## Exercícios, do reconhecimento à prova
::: exercicio 1. Tempo de quem?
Diga se a perda é do tempo de quem espera, do tempo de quem trabalha ou da capacidade de atender: (a) Três técnicas digitam o mesmo endereço em três telas. (b) O laudo fica pronto às 10 h e é entregue às 17 h. (c) A sala de exames fica vazia das 7 h às 9 h, e ao meio-dia há vinte pessoas na porta. (d) A médica refaz uma receita porque o modelo mudou e ninguém avisou.
:::

::: solucao
(a) Tempo de quem trabalha. (b) Tempo de quem espera: ninguém está fazendo nada com o laudo. (c) Capacidade: existe às 7 h e falta ao meio-dia; quem espera também perde, como consequência. (d) Tempo de quem trabalha, e também de quem espera pela receita. A causa é uma passagem: alguém mudou o modelo e não o entregou a quem usa.
:::

::: exercicio 2. A explicação alcança?
Uma equipe diz: "aprovamos duas vezes por dia, às 10 h e às 16 h; a aprovação leva poucos minutos". O expediente vai das 8 h às 18 h, dez horas por dia. Você mediu um pedido que esperou 19 horas de expediente. A explicação alcança esse número?
:::

::: solucao
Pela regra contada, a pior espera é a do pedido que fica pronto logo depois das 16 h: 2 horas até o fim do dia e mais 2 na manhã seguinte, ou 4 horas. Quem perde a rodada das 10 h espera 6 horas. O pior caso é 6, e você mediu 19. Falta uma causa. Hipóteses para levar à sala: o pedido foi devolvido sem registro, a aprovação exige duas pessoas, ou ele perdeu várias rodadas porque entrou em uma lista que ninguém olha. Não escreva nenhuma delas na folha antes de perguntar.
:::

::: exercicio 3. Mais uma pessoa resolve?
Uma mesa recebe 18 casos por dia. Cada caso leva 20 minutos, e há uma pessoa com 400 minutos úteis. Para uma pessoa só, $Q = u$. Calcule a ocupação e a espera média. Depois diga o que muda se a espera medida for de 185 minutos e se for de 900.
:::

::: solucao
Ocupação: $18 \times 20 / 400 = 90\%$. Espera: $\frac{0{,}9}{0{,}1} \times 20 = 180$ minutos. Se você mediu 185, a ocupação explica quase tudo, e falta mão: uma segunda pessoa, ou menos trabalho por caso, vai encurtar a fila. Se você mediu 900, a ocupação explica um quinto. Contratar melhora esse pedaço e deixa 720 minutos intactos. A mesma mesa pede remédios opostos conforme o número medido, e por isso a conta vem antes da proposta.
:::

::: exercicio 4. O par que quase chega
No caso do Banco Alameda, suponha que a espera antes da análise, na média de muitos pedidos, seja de 555 minutos, e não de 960, e que as outras fiquem iguais. Qual é o prazo médio de hoje? Alguma dupla de mudanças chega a um dia? Suponha que passar na hora deixe 53 minutos de espera.
:::

::: solucao
Hoje: $60 + 600 + 555 + 480 + 300 = 1.995$ minutos, ou 4,2 dias. Passar na hora tira $555 - 53 = 502$. Automatizar conta e aviso tira 780. Receber conferido tira 600. Passar na hora e automatizar deixa 713. Passar na hora e receber conferido deixa 893. Automatizar e receber conferido deixa 615. Nenhuma chega a 480. As três deixam 113.

A conclusão "são três mudanças" sobrevive à troca do caso azarado pela média, e agora é mais firme. A ordem de preferência, não: com a média, automatizar conta e aviso passa a ser o maior ganho de uma mudança só. A primeira passada escolheu passar na hora, e a escolha continua defensável por outro motivo: não exige compra e pode começar na segunda-feira.
:::

::: exercicio 5. Prove
Um maço tem $n$ pedidos que levam o mesmo tempo $t$. Uma pessoa os abre, um depois do outro. Mostre que a espera média dentro do maço é $(n-1)t/2$ em qualquer ordem. Depois diga o que muda quando as durações são diferentes.
:::

::: solucao
O pedido aberto na posição $k$ espera $(k-1)t$. A soma das esperas é $t\,(0 + 1 + \dots + (n-1)) = t\,n(n-1)/2$. Trocar a ordem muda **qual** pedido ocupa cada posição, e não muda a lista de posições. A soma é a mesma, e a média é $(n-1)t/2$.

Com durações $t_1, \dots, t_n$, na ordem em que são abertos, a soma das esperas é $\sum_{k=1}^{n} (n-k)\,t_k$: a duração do primeiro é contada $n-1$ vezes, e a do último, nenhuma. A soma fica menor quando os curtos vão na frente. Trocar dois vizinhos em que o mais longo está antes diminui a soma pela diferença das durações, e por isso a ordem crescente é a menor de todas. É a origem da tentação de deixar o difícil para o fim, e [aula:littleproc] mostra o preço que ela cobra.
:::

## Um caso de qualificação: o alvará de reforma
::: exercicio 6. Quarenta e seis dias
A prefeitura de Vila Serena, fictícia, leva em média 46 dias corridos para liberar uma reforma residencial. A prefeita quer 15. Você tem dez dias para escrever a folha da fase B. São cinco pedidos por dia útil. Cada pessoa tem seis horas úteis por dia.

**Urbanismo (Teresa).** Quatro analistas, três horas por pedido. "Estamos no limite. Preciso de mais duas pessoas." A pilha é aberta pelos casos mais simples.

**Meio ambiente (Ruan).** Uma engenheira, uma hora por pedido. Todos passam por ela. Três em cada dez precisavam passar.

**Gabinete.** A secretária assina às sextas-feiras.

**Atendimento (Celeste).** 45% dos pedidos voltam ao menos uma vez, e a pessoa leva em média 19 dias para corrigir. "Seis em cada dez voltam por planta fora de escala. O formulário não diz qual é a escala."

**Painel oficial.** Mostra 37 dias, "descontado o tempo do cidadão".

**Fornecedor.** Oferece análise automática que reduz as três horas do urbanismo para uma, com contrato de dois anos.

**Fato adicional.** Há 140 pedidos abertos há mais de 90 dias. Eles não entram na média de 46.

Trate de: (1) onde está o gargalo e onde não está; (2) o que a ocupação explica; (3) os 19 dias; (4) a proposta do fornecedor; (5) o que muda na semana que vem, o que desce para sistemas e o que você diz à prefeita.
:::

::: solucao Leitura dos dados
**Ocupação.** Urbanismo: $5 \times 3 = 15$ horas por dia, para $4 \times 6 = 24$ disponíveis, ou 63%. Meio ambiente: 5 horas para 6, ou 83%. O gargalo é a engenheira, e não a equipe de Teresa. Com uma pessoa, a espera explicada é $\frac{0{,}83}{0{,}17} \times 1 = 5$ horas, menos de um dia útil. No urbanismo, menos de uma hora. **Quase nada dos 46 dias vem de falta de mãos.**

**Teresa pode estar certa mesmo assim.** O dado de três horas é dela. Se cada pedido devolvido for lido de novo, o trabalho verdadeiro é maior. Pergunte antes de desmenti-la.

**O gargalo é criado por uma regra.** Se só três em cada dez passassem pela engenheira, a ocupação dela cairia para 25%.

**Os 19 dias.** Repartidos por todos os pedidos, dão $0{,}45 \times 19 = 8{,}6$ dias, a diferença entre 46 e 37. O painel os desconta como se fossem do cidadão. A maior parte das devoluções vem de um formulário que não diz a escala. São dias causados pela prefeitura e vividos por quem reforma.

**A média é otimista.** Os 140 pedidos parados não estão nela, e a ordem "simples primeiro" ajuda a explicar por que existem.

**A assinatura.** Um lote semanal custa em média 2 dias corridos, se os pedidos ficam prontos por igual de segunda a sexta. É pequeno, e acaba com uma delegação.
:::

::: solucao Duas respostas defensáveis
**Resposta 1: regras primeiro, sistema depois.** Na semana que vem: escala no formulário, com exemplo; triagem que manda ao meio ambiente só quem precisa; assinatura diária ou delegada; pilha por ordem de chegada. Medir por 30 dias. Recusar o contrato por ora: ele mexe na etapa que está 63% ocupada. **Preço:** a prefeita não terá 15 dias neste trimestre, e precisa ouvir isso agora. **Desce para sistemas:** a hora de entrada e de aceite em cada etapa, que hoje ninguém registra.

**Resposta 2: começar pelos 140.** As mesmas regras, e uma força-tarefa de três semanas com parte da folga do urbanismo para os pedidos mais velhos. O prazo **medido** vai subir, porque pedidos antigos vão entrar na média quando terminarem. A prefeita precisa saber antes, por escrito, que o número vai piorar por um bom motivo. **Preço:** explicar um gráfico que sobe. **Desce para sistemas:** um painel com a idade do que está aberto.

As duas falham em um ponto, e uma resposta excelente percebe: somando tudo o que o enunciado explica, 8,6 dias de devolução, 2 de assinatura e cerca de 1 de fila, faltam mais de 30 dias. **Ninguém sabe onde eles estão.** A folha deve dizer isso com essas palavras e pedir que alguém siga dez pedidos. Uma resposta que distribua os 30 dias entre as equipes por palpite não se sustenta.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Gargalo | Aceita que é o urbanismo | Calcula as duas ocupações | Mostra que uma regra fabrica o gargalo |
| Os 19 dias | Culpa o cidadão | Aponta o formulário | Questiona o painel que os desconta |
| Fornecedor | Compra porque é três vezes mais rápido | Recusa com a conta | Diz em que condição aceitaria depois |
| O que falta | Fecha a conta à força | Percebe que não fecha | Diz quantos dias faltam e como achá-los |
| Pessoas | Não aparecem | Ouve Teresa | Protege Teresa e a engenheira do painel de culpas |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em processos de escritório, que parte da espera a ocupação das pessoas explica?

**Método.** Escolha três processos de organizações diferentes, com registro de hora em cada etapa. Para cada etapa, estime a ocupação com entrevistas e calcule a espera prevista pela fórmula. Compare com a espera medida. Depois visite as passagens com maior diferença e classifique a causa.

**Dado.** Para cada etapa, espera medida, espera explicada e causa encontrada na visita. Duas pessoas classificam as causas sem conversar.

**Ameaças à validade.** A mesma pessoa trabalha em vários processos, e a ocupação declarada pode estar errada nos dois sentidos. A fórmula supõe chegadas ao acaso, e escritórios têm picos às segundas-feiras. Organizações que aceitam participar talvez sejam as mais arrumadas.

**O que o resultado permite dizer.** Três processos não representam o país. Permitem saber se a distância entre medido e explicado é grande o bastante para merecer um estudo maior, e quais causas aparecem mais de uma vez.

**Ética.** Combine por escrito que tempos por pessoa não serão entregues à chefia, e apresente os resultados primeiro a quem foi observado.

# lembrar
## O que está firme e o que é aposta
**Firme, porque dá para provar.** Mudar a ordem de um maço de tarefas iguais não muda a espera média. O pior caso de uma explicação tem de alcançar o que foi medido. Acelerar uma etapa não encurta o prazo mais do que o tempo que ela gasta.

**Firme, dentro das suposições.** A espera por falta de gente cresce devagar até uns 80% de ocupação e dispara perto de 100% [@tue2018, p. 73-74]. Por isso uma equipe sem folga é uma promessa quebrada com data marcada.

**Razoável, com pesquisa ao lado.** Escolher a ordem por conta própria custa produtividade [@ibanez2018]. Ter dono do caso pode valer mais do que a fila única, quando o dono muda o trabalho [@song2015].

**Aposta desta aula.** Que a conta de "quanto a ocupação explica", feita antes de qualquer proposta, evite contratações e compras inúteis. Ela é barata, e não encontramos estudo que a tenha testado como prática de arquitetura.

## Três perguntas abertas
::: aberto Fazer a fase B muda o resultado, ou só a conversa?
**Por que está aberta:** a tese de Romero mede tempo de mapeamento e promete avaliar o efeito do redesenho seis meses depois [@romero2021, p. 146]. Não achamos essa avaliação.
**Método:** acompanhar por um ano redesenhos com e sem arquitetura de negócio escrita, em organizações parecidas.
**Dado:** prazo, devoluções e trabalho por caso, antes e depois, e quantas lacunas da lista foram fechadas.
**Ameaça:** quem escreve a folha costuma ter mais apoio da direção.
**O que mudaria a conclusão:** se os dois grupos melhorarem igual, o ganho vem da atenção, e a folha pode encolher.
:::

::: aberto Quem deve ser dono do que fica entre as equipes?
**Por que está aberta:** os casos famosos de dono único foram contados por quem vendia a ideia [@pruijt1998, p. 263-264], e a melhor evidência com comparação que lemos é de um pronto-socorro [@song2015], bem diferente de um escritório.
**Método:** revezar, por sorteio de semanas, a passagem com dono e a passagem com regra de aceite, sem dono.
**Dado:** espera na passagem, devoluções, e a carga de quem virou dono.
**Ameaça:** as pessoas se esforçam mais quando sabem do teste.
**O que mudaria a conclusão:** se a regra de aceite bastar, o dono é um custo sem retorno.
:::

::: aberto Um registro consegue dizer de quem é a espera?
**Por que está aberta:** três equipes competentes deram respostas diferentes para o mesmo banco. O método que classifica causas reúne em um grupo só tudo o que o registro não explica [@lashkevich2022, p. 10].
**Método:** pedir a várias equipes que classifiquem o mesmo registro e comparar com a observação direta de uma amostra.
**Dado:** concordância entre as equipes, e entre elas e quem observou.
**Ameaça:** ser observado muda o comportamento.
**O que mudaria a conclusão:** se a concordância for alta depois de uma definição comum, o problema é de combinado, e não de método.
:::

## Leve isto para a segunda-feira
1. Quando dizemos que aqui se perde tempo, é tempo de quem?
2. Quanto da maior espera a falta de gente explica? Alguém fez a conta?
3. O pior caso da explicação que nos deram alcança o que medimos?
4. Quem decide a regra de cada passagem, e quem pode desfazê-la?
5. O nosso mapa termina na porta da empresa? E a espera?
6. O que fazemos todos os dias que não está em processo nenhum e não pode sumir?

**Quando não usar.** Se o processo cabe em uma equipe e uma conversa, converse. Se a causa já é conhecida e a mudança se desfaz em um dia, mude e meça. E se a decisão de cortar gente já foi tomada, não chame de arquitetura de negócio o desenho que vem depois: as pessoas vão perceber, e a próxima pergunta honesta que você fizer ficará sem resposta.
