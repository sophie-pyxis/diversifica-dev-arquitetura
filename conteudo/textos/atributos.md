# ideia
## Um requisito é uma régua que separa desenhos
A primeira passada usou um teste prático: um requisito muda a arquitetura quando escolhe entre dois desenhos. Dá para dizer isso com exatidão, e a exatidão resolve várias discussões de reunião.

Junte em um conjunto $D$ os desenhos que a equipe leva a sério. Um requisito $r$ divide esse conjunto em dois: os que o cumprem, $S(r)$, e os que não cumprem.

::: definicao Requisito que escolhe
O requisito $r$ **escolhe** dentro de $D$ quando $S(r)$ não é vazio nem é $D$ inteiro. Se todos os desenhos o cumprem, ele é verdadeiro e não ajuda a decidir. Se nenhum cumpre, ele avisa que faltam desenhos ou que o pedido precisa mudar.
:::

Três consequências saem dessa definição.

**Escolher depende da lista de candidatos.** "Confirmar em até um dia" não escolhe entre a fila e a gravação direta de Serra Clara, porque as duas cumprem. Passa a escolher se alguém propuser receber as matrículas em papel. A pergunta "este requisito é arquitetural?" está incompleta. Falta dizer: diante de quais desenhos?

**O adjetivo não divide nada.** "Rápido" não define um $S(r)$. Cada pessoa da sala define o seu, em silêncio, e a reunião termina em acordo porque ninguém comparou as listas.

**Um requisito importante pode não escolher.** Que a matrícula fique guardada é essencial, e todo desenho sério guarda. Importância e poder de escolha são medidas diferentes. O texto de arquitetura precisa registrar as duas coisas, em listas separadas.

## A palavra "não funcional" nasceu sem definição combinada
Durante décadas, os livros separaram o que o sistema faz do quanto ele faz bem. A primeira parte virou "requisito funcional". A segunda ficou com um nome feito de negação.

Martin Glinz, da Universidade de Zurique, reuniu em 2007 as definições em circulação e encontrou três problemas [@glinz2007, p. 1-4]. O de **definição**: os autores usavam palavras como propriedade, atributo, qualidade e restrição, sem concordar sobre o que cada uma queria dizer. O de **classificação**: as subdivisões eram diferentes de autor para autor. E o de **representação**, que é o mais interessante.

Ele dá um exemplo de segurança. "O sistema deve impedir acesso não autorizado aos dados do cliente" parece não funcional. "A chance de uma pessoa não autorizada acessar os dados deve ser menor que 1 em 100 mil" também. Agora escreva: "o banco só mostra os dados a quem entrou com usuário e senha". Virou função. A preocupação é a mesma. Mudou o modo de escrever.

Glinz tira daí uma regra útil para esta aula: é a **representação** que determina como o requisito será verificado. O que está escrito em números se mede. O que está escrito como operação se testa. O que está em palavras de qualidade depende da opinião de alguém [@glinz2007, p. 4]. Ele propõe chamar de atributo o que trata de desempenho ou de uma qualidade específica, e de restrição o que limita as soluções além do necessário para isso.

Nove anos depois, Jonas Eckhardt, Andreas Vogelsang e Daniel Méndez Fernández foram olhar documentos de verdade. Classificaram 530 requisitos chamados de não funcionais, de 11 especificações industriais. Três quartos deles, 74,7%, descreviam comportamento do sistema, visível de fora ou interno [@eckhardt2016, p. 6]. A conclusão está no título em forma de pergunta: talvez os requisitos não funcionais não sejam não funcionais.

A consequência prática é boa. Se a maioria descreve comportamento, a maioria pode ser escrita como situação e resposta, e conferida. É o que o cenário faz.

## Noventa pessoas descrevem o que faz um requisito pesar
A expressão que o mercado usa é **requisito significativo para a arquitetura**. Lianping Chen, Muhammad Ali Babar e Bashar Nuseibeh, citados na primeira passada, montaram o quadro mais conhecido sobre ela a partir de entrevistas com 90 profissionais, que somavam mais de mil e quatrocentos anos de experiência em mais de 500 organizações [@chen2013]. O estudo descreve como essas pessoas reconhecem um requisito desses. Ele não mede se elas acertam.

A definição por conjuntos e a descrição por entrevistas se completam. A primeira diz **o que é** pesar na escolha, e só funciona com os desenhos na mesa. A segunda ajuda antes disso, quando ainda não há desenho: a experiência aponta os suspeitos. Uma lista de suspeitos usual, que é desta aula:

- fala de um pico, de uma falha ou de um prazo que vem de fora;
- alcança muitas partes do sistema ao mesmo tempo, como registrar quem viu cada dado;
- contraria um hábito da casa, como funcionar sem rede;
- veio com a palavra "nunca" ou "sempre";
- ninguém na sala sabe como testaria.

O último é o mais confiável. Se a equipe não imagina o teste, não entendeu a resposta esperada, e está prestes a escolher um desenho no escuro.

## De onde vem o cenário de seis partes
O formato da primeira passada tem autoria conhecida. Mario Barbacci e colegas, do Instituto de Engenharia de Software da Universidade Carnegie Mellon, publicaram em 2003 a terceira edição de uma oficina para descobrir atributos de qualidade **antes** de existir uma arquitetura. O motivo aparece logo no começo: os atributos costumam faltar no documento de requisitos, ou estar lá de forma vaga [@barbacci2003, p. 1].

Um cenário precisa ter, no mínimo, um estímulo e uma resposta. Os autores insistem na **medida** da resposta com um argumento de bom senso: com tempo e dinheiro suficientes, qualquer mudança é possível. Dizer que o sistema "permite trocar uma peça" não exclui nada. Dizer que a troca leva menos de duas semanas de uma pessoa obriga a arquitetura a ser de um certo jeito [@barbacci2003, p. 4]. No último passo da oficina, os cenários mais votados são detalhados em seis partes [@barbacci2003, p. 11].

| Parte | Pergunta | Em Serra Clara |
|---|---|---|
| Fonte do estímulo | Quem ou o que provoca? | Famílias com vaga a pedir |
| Estímulo | O que acontece? | Envio do formulário |
| Ambiente | Em que situação? | Dia da abertura, 4 mil envios em 5 minutos |
| Artefato | Que parte é atingida? | Recebimento de matrículas |
| Resposta | O que o sistema faz? | Guarda o pedido e devolve um número |
| Medida | Como sabemos que foi bom? | 95% em até 3 segundos, contados do toque ao número na tela |

Compare com a versão falada na primeira reunião da prefeitura: "a matrícula tem que ser rápida mesmo quando todo mundo entrar junto". Três partes estavam ali, escondidas. As outras três ninguém percebeu que faltavam.

O **ambiente** é a parte mais esquecida. Uma resposta fácil em um dia comum pode ser difícil no pico, e uma resposta aceitável na manutenção pode ser inaceitável na abertura. O mesmo requisito, em dois ambientes, são dois requisitos.

## O caminho inverso: partir de um catálogo
A oficina parte das pessoas e chega às qualidades. Existe a direção contrária: partir de uma lista de qualidades conhecidas e perguntar por cada uma. As normas internacionais de qualidade de software têm listas assim, e há quem as adapte a um tipo de sistema.

Joyce França fez isso no doutorado, na Universidade Federal de Uberlândia. Construiu um modelo de qualidade para aplicações orientadas a serviços, com base na norma ISO/IEC 25010, e o usou para guiar as decisões de arquitetura de um prontuário eletrônico para um hospital público. Especialistas avaliaram o processo, e profissionais de saúde avaliaram a ferramenta [@franca2017, p. 151-152].

Os dois caminhos erram para lados diferentes. O catálogo garante que ninguém esqueça a segurança, e convida a preencher campos sem convicção. A oficina traz a dor real de quem usa, e esquece o que ninguém na sala viveu. Na prática, use o catálogo **depois** da conversa, como quem confere a mala antes de fechar: percorra a lista e pergunte se o silêncio sobre cada item é escolha ou esquecimento.

## O nome do atributo importa pouco; o tipo de situação importa muito
Reuniões sobre qualidade costumam gastar a primeira hora com vocabulário. Uma queda por excesso de carga é problema de desempenho, de disponibilidade ou de segurança? Quem conduziu dezenas dessas oficinas dá um conselho seco: não importa como se chama o atributo, desde que haja um cenário dizendo o que ele significa [@barbacci2003, p. 10]. Escreva a situação e siga.

O mesmo texto separa os cenários em três tipos, e essa separação, sim, muda a conversa [@barbacci2003, p. 10].

- **De uso:** o que se espera que aconteça. "4 mil envios às 8h do primeiro dia."
- **De crescimento:** o que se espera que mude. "Em dois anos, a rede vizinha passa a usar o mesmo sistema."
- **De exploração:** o que ninguém espera, usado para achar onde o desenho quebra. "E se 40 mil pessoas entrarem, porque uma mensagem falsa disse que as vagas acabam hoje?"

As listas que as equipes trazem têm quase só o primeiro tipo. O segundo decide quanto custará mudar. O terceiro não vira promessa a ninguém, e é o que mais ensina: ele mostra de que jeito o sistema falha. Falhar devolvendo "volte às 10h" é muito diferente de falhar perdendo pedidos.

## Uma teoria rival: talvez não existam requisitos
Paul Ralph defende uma ideia incômoda com um argumento curto. Chame de requisito uma característica **necessária** para atingir um objetivo. Se há várias soluções possíveis, só é necessária a característica presente em todas elas. Então o conjunto de requisitos é a interseção das soluções. E a interseção pode ser vazia [@ralph2013, p. 2-3].

O exemplo dele: uma empresa quer se proteger de programas maliciosos e escreve a especificação de um antivírus sofisticado. Alguém pergunta por que não trocar o sistema operacional. De repente, os "requisitos" eram características de uma das soluções.

Volte a Serra Clara. "O sistema aguenta 4 mil envios em 5 minutos" parece um requisito. O objetivo da secretaria é que toda criança tenha vaga e que nenhuma família perca a noite. Abrir as inscrições por bairro, em dias diferentes, atinge o objetivo sem que ninguém aguente 4 mil envios. Sortear a ordem em vez de premiar quem chega primeiro acaba com a corrida das 8h.

O cenário das 8h, portanto, carrega uma decisão de política: a de que a ordem de chegada importa. Quem escreve cenários toma decisões assim sem ver. A defesa é perguntar, para cada um, **que objetivo ele serve, e se existe outro jeito de servi-lo**. Se existir, o cenário é uma escolha, e o texto precisa dizer isso.

::: debate Quem tem razão?
Barbacci e colegas tratam o cenário como descoberta: as pessoas interessadas sabem o que precisam, e a oficina extrai. Ralph o trata como invenção que se apresenta como descoberta. As duas posições têm lugar. Um limite que vem de fora, como o prazo de uma lei, é descoberto. Um "95% em até 3 segundos" é combinado. O problema aparece quando o segundo tipo é tratado como o primeiro.
:::

## O que fica com as aulas vizinhas
Esta aula cuida de escrever o cenário e de saber se ele foi cumprido. O que fazer quando dois cenários puxam para lados opostos é assunto de [aula:tradeoff]. Transformar o cenário em meta de operação, com orçamento de erro, é o de [aula:slo]. Entender por que os tempos mais longos crescem com o número de chamadas é o de [aula:cauda]. Fazer o computador conferir a regra a cada mudança é o de [aula:fitness]. E escrever o que o sistema não fará é o de [aula:naoescopo].

# imagine
## A ponte ensina a pedir, e esconde quem mede
**Onde acerta.** "Dois caminhões carregados, lado a lado, com vento" é um cenário completo. Tem carga, situação e uma parte da obra. Antes de construir, a engenharia pode calcular. Depois, pode testar com caminhões de verdade.

**Onde engana.** O peso de um caminhão não muda porque a ponte abriu. O uso de um sistema muda. Uma página de matrícula que funciona bem atrai quem antes ia ao balcão, e a carga cresce por causa da qualidade. O cenário de software tem data de validade, e a ponte não avisa disso.

Há outra diferença. A ponte responde sim ou não: ela aguenta ou cai. O sistema responde com uma **distribuição**. Alguns envios levam meio segundo, outros nove. Por isso o cenário de software precisa de uma proporção, e a ponte não.

**O que esconde.** Na história, alguém disse "dois caminhões". Quem? Se a prefeitura perguntasse às pessoas que atravessam a pé, o cenário teria calçada, corrimão e luz. O cenário registra a necessidade de quem estava na sala quando ele foi escrito.

# preveja
## Olhamos para o mais rápido e chamamos de melhor
O primeiro desenho tem os sete tempos mais curtos, e muita gente aposta nele. A aposta segue uma regra razoável: na maioria dos envios, ele ganha. O cenário pergunta outra coisa. Ele não quer saber quem vence mais vezes, e sim quantas famílias ficam dentro do limite.

As duas perguntas têm respostas opostas nesse ensaio, e as duas estão certas. Antes de prever o vencedor, leia a medida em voz alta.

## O primeiro número da conversa puxa todos os outros
A aula recomenda propor um número e perguntar se está errado. Funciona, e tem um efeito colateral conhecido. Amos Tversky e Daniel Kahneman descreveram em 1974 a **ancoragem**: quando um valor aparece antes da estimativa, as pessoas ajustam a partir dele e ajustam pouco [@tversky1974].

Se você diz "3 segundos?", a secretaria responde "ah, 4 está bom". Se você diz "10 segundos?", ela responde "melhor uns 8". Os dois números parecem vir dela.

Três cuidados reduzem o problema. Eles são recomendação desta aula, apoiada nesse mecanismo.

- Peça primeiro a **história**: "conte a última vez em que a espera foi ruim; o que a pessoa fez?".
- Peça depois os **dois extremos**: "a partir de quanto ninguém nota a melhora? A partir de quanto as pessoas desistem?".
- Só então proponha o número, e diga de onde ele veio.

Os extremos não foram escolhidos por acaso. Björn Regnell, Richard Berntsson Svensson e Thomas Olsson organizaram um método inteiro em torno deles. A pergunta de partida é se um desempenho um pouco melhor valeria muito mais, e se um muito melhor custaria só um pouco mais [@regnell2008]. A leitura desta aula é que o valor sobe em degraus: entre um degrau e outro, melhorar quase não muda nada para quem usa.

## Cinco em cem parece pouco, até contar por pessoa
"95%" soa como quase todos. Duas contas corrigem a impressão.

A primeira troca o percentual por gente: 5% de 4 mil são 200 famílias, o bastante para encher quatro ônibus. A segunda troca o envio pela pessoa que envia várias vezes. Se cada envio tem 5% de chance de demorar, sem relação entre eles, uma família com três crianças tem $1 - 0{,}95^3 \approx 14\%$ de chance de passar por pelo menos uma demora. Quem usa um sistema vinte vezes por mês tem 64%.

O percentual por **envio** descreve o sistema. O percentual por **pessoa** descreve a vida de quem usa. Uma meta de 95% por envio em algo usado o dia inteiro promete, na prática, que quase todo mundo terá uma experiência ruim por mês. Isso pode ser aceitável. Precisa ser dito.

## A solução costuma chegar vestida de requisito
Outra previsão que falha: a de que toda frase com "deve" é um requisito. "O sistema deve usar uma fila." "Deve rodar em duas regiões." "Deve ter tela de administração." São desenhos. Alguém resolveu um problema em silêncio e entregou só a resposta.

O sinal é que a frase fala de uma **peça**, e não de uma situação. O conserto é uma pergunta: "o que aconteceria de ruim sem isso?". Da resposta costuma sair o cenário. "Se uma região cair, a matrícula para" vira "com uma região fora do ar, os envios voltam em até 15 minutos". Agora duas regiões são uma opção entre outras.

Há exceção. Às vezes a peça é mesmo uma obrigação, porque o contrato, a lei ou a equipe que opera a impõe. Glinz chama isso de restrição, algo que limita o espaço de soluções além do necessário para o resto [@glinz2007, p. 4-5]. Restrição é legítima. Ela só precisa aparecer com esse nome e com quem a impôs, para que alguém possa perguntar, um dia, se ainda vale.

## De onde saem os segundos
Quem escreve "até 3 segundos" costuma sentir que existe um padrão universal. Não existe um número, existe um contexto.

Fiona Nah estudou quanto tempo as pessoas aceitam esperar por uma página ao buscar informação. O resultado ficou em torno de 2 segundos. E mostrar que algo está acontecendo prolongou a espera tolerada [@nah2004]. A segunda metade vale mais para a arquitetura do que a primeira: dar retorno muda o requisito.

O experimento é de 2004, sobre busca de informação. Uma mãe que tenta garantir a vaga do filho não abandona a página em 2 segundos. Ela espera, angustiada, e abre outras três abas, o que aumenta a carga. Tolerância e dano são coisas diferentes. Use estudos assim para levantar perguntas, e o seu próprio ensaio para responder.

## O que falta em um documento real quase nunca é percebido
Volte aos 530 requisitos de Eckhardt. Entre os que descreviam comportamento, 13,6% falavam de tempo. Apenas 4,6% usavam alguma noção de **probabilidade**, com ou sem tempo [@eckhardt2016, p. 7]. São 18 requisitos em 396.

Isso quer dizer que frases como "95% dos envios" são raras em documentos industriais. O comum é "o sistema responde em até 3 segundos", sem dizer em que proporção. Lida ao pé da letra, a frase exige 100%, e nenhum sistema a cumpre. Lida com boa vontade, cada pessoa entende uma proporção diferente.

A mesma amostra traz outro dado para esta aula: 21,5% dos requisitos de comportamento tratavam da arquitetura, e a maior parte, 68,9%, do que aparece na interface [@eckhardt2016, p. 7]. Um requisito que muda a estrutura muitas vezes chega vestido de detalhe de tela.

::: limite O que esses percentuais permitem dizer
São 11 especificações de algumas empresas, e as autorias avisam que os dados podem refletir os ramos escolhidos. Não é um retrato de todos os documentos do mundo. É um motivo para abrir os seus e contar.
:::

## Cada pessoa acha que as outras entenderam o mesmo
Colin Werner, Ze Shi Li, Neil Ernst e Daniela Damian acompanharam três organizações pequenas que ampliavam a prática de entregar software continuamente. Encontraram 41 tarefas refeitas porque as pessoas não entendiam do mesmo jeito um requisito de qualidade. Em 78% delas, a falta de entendimento era evitável [@werner2020, p. 1]. Entre as causas mais citadas estavam o ritmo acelerado, em 33 das 41 tarefas, e a falta de conhecimento do negócio, em 29 [@werner2020, p. 4-5].

As outras 22% ensinam também. Em parte dos casos, ninguém tinha como saber antes. O entendimento surgiu quando a primeira versão foi usada. Um cenário escrito cedo é uma hipótese, e o texto deve permitir que ela seja corrigida.

# rodar
## O número só importa quando passa por um desenho
Equipes gastam reuniões para decidir entre 3 e 4 segundos. Uma propriedade da régua mostra quando essa discussão vale a pena.

Suponha que o requisito tenha a forma "a medida fica em até $L$", e que cada desenho $d$ tenha um valor medido $v_d$. Então $S(L) = \{\, d : v_d \le L \,\}$.

::: teorema Entre dois desenhos vizinhos, o limite não muda nada
Ordene os valores medidos: $v_1 \le v_2 \le \dots \le v_n$. Se $L$ e $L'$ estão no mesmo intervalo $[v_i, v_{i+1})$, então $S(L) = S(L')$.
:::

::: demonstracao
Tome um desenho $d$. Se $v_d \le v_i$, então $v_d \le L$ e $v_d \le L'$, porque os dois limites são maiores ou iguais a $v_i$. Se $v_d \ge v_{i+1}$, então $v_d > L$ e $v_d > L'$, porque os dois são menores que $v_{i+1}$. Como não há valor entre $v_i$ e $v_{i+1}$, todo desenho cai em um dos dois casos. Os conjuntos são iguais.
:::

Aplique ao ensaio. Com dez envios, 95% exige que os dez caibam. A fila tem o pior tempo em 2,7 segundos, e a gravação direta, em 9,0. Qualquer limite de 2,7 até pouco menos de 9 segundos escolhe a fila. Discutir se o combinado será 3 ou 5 não muda o desenho. Muda a promessa feita às famílias, e isso merece conversa, com outra pauta e outras pessoas.

```svg alt="Régua de tempo com a fila em 2,7 segundos e a gravação direta em 9 segundos; a faixa entre os dois está marcada como mesma escolha" legenda="O círculo é o pior tempo da fila, e o triângulo, o da gravação direta. A barra amarela é o limite do requisito. Enquanto ela anda dentro da faixa verde, o desenho escolhido não muda."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><path d="M24 120H384" stroke="#64748b" stroke-width="3"/><rect x="121" y="96" width="227" height="48" fill="#12302a" stroke="#34d399" stroke-width="2" stroke-dasharray="7 5"/><path d="M24 120H384" stroke="#64748b" stroke-width="3"/><circle cx="121" cy="120" r="9" fill="#6aaeff"/><path d="M348 109l11 20h-22z" fill="#fb8b8b"/><text x="121.2" y="82" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">fila</text><text x="121.2" y="62" font-size="15" text-anchor="middle" fill="#6aaeff">2,7 s</text><text x="358" y="82" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">direto</text><text x="348" y="62" font-size="15" text-anchor="middle" fill="#fb8b8b">9,0 s</text><path class="move" d="M132 150V172" stroke="#facc15" stroke-width="4"><animateTransform attributeName="transform" type="translate" values="0 0;200 0;0 0" dur="6s" repeatCount="indefinite"/></path><text x="222" y="113" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">mesma escolha</text><text x="24" y="166" font-size="15" text-anchor="start" fill="#a9b7c6">0 s</text><text x="200" y="196" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">o limite pode andar por aqui</text><text x="200" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">e a fila continua sendo a única que cumpre</text></svg>
```

A regra prática: antes de refinar o número, meça os candidatos. Se nenhum está perto do limite, feche a reunião. Se um está em 2,9 e o limite é 3, aí sim, cada décimo importa.

## Uma palavra que falta muda a espera de zero para quatro minutos
"Quatro mil famílias entram juntas." Quanto dura "juntas"? A pergunta parece implicância. Faça a conta com quatro janelas. A capacidade de gravação, 13 por segundo, é inventada.

Em 4 minutos há 240 segundos, e o banco grava $13 \times 240 = 3120$ envios. Faltam $4000 - 3120 = 880$, que levam mais $880 / 13 = 68$ segundos. É a espera da última pessoa.

| Janela | Chegam por segundo | A última pessoa espera |
|---|---|---|
| 10 minutos | 6,7 | 0 segundos |
| 5 minutos | 13,3 | 8 segundos |
| 4 minutos | 16,7 | 68 segundos |
| 1 minuto | 66,7 | 248 segundos |

O modelo é o mais simples possível: as chegadas são uniformes, o banco grava em ritmo constante, e a fila cresce quando chega mais do que sai. Com as mesmas 4 mil famílias e o mesmo banco, a última pessoa espera nada, 8 segundos ou mais de quatro minutos. O número de famílias sozinho não descrevia a carga.

Repare em 10 e 5 minutos. A janela caiu pela metade, e o sistema passou de folgado a insuficiente. Perto da capacidade, pequenas mudanças na chegada têm efeito grande. É por isso que o ambiente do cenário precisa de **quantidade e tempo**.

::: limite Onde o modelo falha
Famílias não chegam em ritmo uniforme. Uma parte espera o relógio virar e chega no primeiro segundo. Quem não recebe resposta tenta de novo e vira carga. Com chegada irregular, a espera real é pior do que a da tabela. Use a conta para achar perguntas, e um ensaio de carga para achar respostas.
:::

## A fila cumpriu o cenário mudando o que é "terminar"
Há algo escondido na comparação da primeira passada. A fila não deixou o banco mais rápido. As mesmas 4 mil gravações continuam levando $4000/13 \approx 308$ segundos. O que mudou foi o momento em que o relógio para. No primeiro desenho, ele para com a matrícula gravada. No segundo, para com o pedido recebido.

Isso é trapaça? Depende do que foi combinado. Se a família precisa saber que o pedido chegou, a fila cumpre com honestidade. Se ela precisa saber que **tem vaga**, a fila adiou a resposta e passou no teste.

Um bom cenário diz onde o relógio começa e onde ele para. O Brasil tem um exemplo público. O Manual de Tempos do Pix define, para a experiência de quem paga, um percentil e um tempo: 50% das transações em até 6 segundos e 99% em até 10. E define os dois instantes, com nome: quando quem paga é uma pessoa física, o relógio parte de $t_{0'}$, o momento em que a instituição recebe a confirmação para enviar a ordem, antes das verificações de segurança. Ele para em $t_{6a}$, quando ela avisa o resultado [@bcbpix, p. 9 e 11].

```svg alt="Linha do tempo com três pontos: toque no botão, recebido e vaga confirmada; o relógio da fila vai até recebido, e o da família, até a vaga confirmada" legenda="Leia da esquerda para a direita. A barra verde cheia é o tempo que a fila encurtou. A vermelha tracejada é o tempo que a família vive, e a fila não o encurtou."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M30 110H372" stroke="#64748b" stroke-width="4"/><circle cx="44" cy="110" r="9" fill="#6aaeff"/><circle cx="150" cy="110" r="9" fill="#facc15"/><circle cx="356" cy="110" r="9" fill="#c084fc"/><text x="30" y="60" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">toque no botão</text><text x="150" y="84" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">recebido</text><text x="376" y="60" font-size="15" text-anchor="end" fill="#c084fc" font-weight="700">vaga confirmada</text><path d="M44 68V98M356 68V98" stroke="#475569" stroke-width="2"/><path d="M44 146H150" stroke="#34d399" stroke-width="6"/><path d="M44 200H356" stroke="#fb8b8b" stroke-width="6" stroke-dasharray="12 5"/><text x="160" y="151" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">relógio da fila</text><text x="200" y="188" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">relógio da família</text><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M44 110H356"/></circle><text x="200" y="238" font-size="15" text-anchor="middle" fill="#e6edf3">Os dois relógios começam juntos.</text><text x="200" y="264" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Um cenário precisa dizer qual deles vale.</text></svg>
```

Leia o detalhe "antes das verificações de segurança". Sem ele, uma instituição poderia fazer uma checagem lenta, só então ligar o relógio e declarar 3 segundos. O manual também diz quais transações ficam fora da conta, como as agendadas. Para empresas, o começo é outro, depois das verificações, e está escrito também. Um cenário sério define o começo, o fim, a proporção e as exclusões.

Para Serra Clara, a saída são dois cenários:

1. 95% dos envios recebem um número de protocolo em até 3 segundos, contados do toque no botão ao número na tela.
2. 99% das famílias recebem a resposta sobre a vaga até as 18h do mesmo dia.

O segundo pertence à fila tanto quanto o primeiro. Quem escreve só o primeiro deixa a parte difícil sem dono.

## Por que a média deixa passar, e o que o percentil também esconde
O desafio da primeira passada mostrou que os dois desenhos têm média abaixo de 3 segundos. Uma desigualdade antiga, atribuída a Markov, diz o tamanho máximo do estrago que uma média esconde.

::: teorema Quanta gente pode esperar muito sem estragar a média
Se os tempos não são negativos e a média é $\mu$, a parte dos envios que leva $t$ ou mais é no máximo $\mu/t$. E esse máximo pode ser atingido.
:::

::: demonstracao
Seja $f$ a parte dos envios com tempo de pelo menos $t$. Esses envios contribuem com pelo menos $f\,t$ para a média, e os outros com zero ou mais. Logo $\mu \ge f\,t$, ou $f \le \mu/t$. O máximo acontece quando uma parte $\mu/t$ leva exatamente $t$ e o resto leva zero.
:::

Com média de 3 segundos, até 10% das famílias poderiam esperar 30 segundos. São 400 pessoas em 4 mil, e o relatório diria "dentro da meta". A média serve para calcular quantas máquinas comprar. Para descrever o que as pessoas vivem, ela falha.

O percentil corrige isso e abre outro buraco. "95% em até 3 segundos" não diz **nada** sobre os outros 5%. Eles podem levar 4 segundos ou quatro horas. É por isso que o Banco Central usou dois pontos para o Pix, a metade e os 99%, além de um limite duro: passados 40 segundos no canal principal, a transação é rejeitada [@bcbpix, p. 3]. O desenho dos três números é uma lição. O primeiro descreve o comum, o segundo limita a cauda, e o terceiro diz o que acontece com quem passou de tudo.

Para Serra Clara, o terceiro número seria: "nenhum envio fica mais de 30 segundos sem resposta; passado isso, a tela diz que o pedido não foi recebido e como tentar de novo". Um limite duro com saída digna vale mais do que outro nove depois da vírgula.

## Quanto vale passar de 95% para 99%
"Por que não 99%?" é a pergunta que sempre aparece. Ela tem resposta em dinheiro e em dano, e convém fazer as duas contas.

Em dinheiro, com números inventados: cada família que espera demais liga para a secretaria, e a ligação custa 12 reais de atendimento. Com 95%, são 200 famílias e 2.400 reais. Com 99%, são 40 famílias e 480 reais. O ganho é de 1.920 reais por ano, porque a matrícula acontece uma vez. Se a capacidade extra custar 5 mil reais, não compensa **por esse motivo**.

Em dano, a conta muda de unidade. Se esperar significasse perder a vaga, 160 crianças a menos fora da escola não se comparam com 5 mil reais. Por isso, no diálogo da próxima parte, Tomé pergunta o que acontece com quem fica nos 5%. A resposta de Noêmia, "ela tenta de novo e não perde a vaga", é o que permite usar a conta em dinheiro. Com outra resposta, a proporção deixaria de ser uma escolha de custo.

A ordem certa é esta: primeiro mude o desenho para que ficar de fora seja **barato** para a pessoa. Depois discuta quantas ficam de fora. Guardar o pedido e a hora de chegada transforma uma espera injusta em uma espera chata, e isso vale mais do que quatro pontos de percentual.

## Repartir o limite entre as peças exige mais de cada uma
Um cenário fala da viagem inteira. A equipe precisa dizer a cada parte quanto ela pode gastar. O manual do Pix faz isso: além da experiência de quem paga, há um limite para a instituição que inicia, 1,5 segundo em 95% dos casos, e outro para a que recebe e autoriza, 2,3 segundos em 95% [@bcbpix, p. 10].

É tentador somar: se cada parte cumpre 95% do seu pedaço, o todo cumpre 95% da soma. Não cumpre, necessariamente.

::: teorema O que se pode garantir para a soma
Uma viagem passa por $k$ partes. A parte $i$ fica dentro do seu limite $L_i$ em pelo menos uma proporção $1-m_i$ das vezes. Então a viagem fica dentro de $L_1 + \dots + L_k$ em pelo menos

$$ 1 - (m_1 + m_2 + \dots + m_k) $$

das vezes, sem supor nada sobre a relação entre as partes.
:::

::: demonstracao
Se todas as partes ficam dentro dos seus limites, a soma dos tempos fica dentro da soma dos limites. Logo, a viagem só pode estourar quando ao menos uma parte estoura. A chance de ao menos uma estourar é no máximo a soma das chances de cada uma. Portanto a viagem estoura em no máximo $m_1 + \dots + m_k$ das vezes.
:::

Com duas partes a 95%, a garantia para a soma cai para 90%. Com cinco partes, para 75%. Lida ao contrário, a conta diz o que pedir: para garantir 95% na viagem com cinco partes, sem saber como elas se relacionam, peça 99% de cada uma.

A garantia é pessimista, porque uma parte rápida costuma compensar outra lenta. A equipe pode medir a viagem inteira e descobrir folga. O erro caro é o contrário: distribuir limites de 95%, receber cinco relatórios verdes e não entender por que as famílias reclamam.

## Dez envios dentro do limite provam pouco
No ensaio, os dez envios da fila couberam em 3 segundos. O cenário fala em 95%. Podemos dizer que foi cumprido?

Suponha que a proporção real seja exatamente 95%. A chance de dez envios seguidos darem certo é $0{,}95^{10} \approx 0{,}60$. Um sistema no limite passaria nesse ensaio em seis de cada dez tentativas. E mesmo um sistema bem pior passaria às vezes. Com dez acertos em dez, a afirmação que se sustenta com 95% de confiança é modesta: a proporção real é de pelo menos 74%.

::: teorema Quantos envios sem nenhuma falha são necessários
Se todos os $n$ envios independentes ficam no limite, podemos afirmar com confiança $1-\alpha$ que a proporção dentro do limite é de pelo menos $q$ quando

$$ n \ge \frac{\ln \alpha}{\ln q} $$
:::

::: demonstracao
Se a proporção real fosse $p < q$, a chance de ver $n$ acertos em $n$ seria $p^n < q^n$. Pedir que essa chance seja no máximo $\alpha$ para todo $p < q$ equivale a pedir $q^n \le \alpha$. Tirando o logaritmo, $n \ln q \le \ln \alpha$. Como $\ln q < 0$, dividir inverte a desigualdade: $n \ge \ln \alpha / \ln q$.
:::

Para $q = 0{,}95$ e $\alpha = 0{,}05$, dá 58,4. São 59 envios, todos dentro do limite. A mesma conta, feita com a distribuição binomial, diz o que acontece quando se aceita alguma falha. Ela mostra um lado que quase ninguém olha: a chance de **reprovar um sistema bom**.

A primeira linha sai de uma calculadora. Se o sistema cumpre 98% das vezes, a chance de 59 envios seguidos dentro do limite é $0{,}98^{59} = 30\%$. Se cumpre 99%, é $0{,}99^{59} = 55\%$.

| Lentos aceitos | Envios | Passa, se cumpre 98% | Passa, se cumpre 99% |
|---|---|---|---|
| 0 | 59 | 30% | 55% |
| 1 | 93 | 44% | 76% |
| 3 | 153 | 63% | 93% |
| 10 | 336 | 92% | 100% |
| 38 | 991 | 100% | 100% |

E o ensaio da aula, com 10 de 10? Um sistema que cumpre exatamente 95% passaria nele em $0{,}95^{10} = 60\%$ das vezes.

Com 59 envios e nenhuma falha aceita, um sistema que cumpre 99% das vezes é reprovado em quase metade dos ensaios. O teste protege contra o sistema ruim e castiga o bom. Com 991 envios e até 38 lentos, os dois erros ficam raros. Um ensaio pequeno não é uma versão barata do grande. Ele responde a uma pergunta mais fraca.

```svg alt="Gráfico da chance de aprovar conforme a proporção real: a curva de 59 envios sobe devagar, e a de 991 envios sobe quase como um degrau logo depois de 95 por cento" legenda="Na horizontal, o quanto o sistema cumpre de verdade. Na vertical, a chance de o ensaio aprová-lo. A linha azul cheia, com 59 envios, só aprova com folga quem beira a perfeição. A verde tracejada separa bem quem cumpre de quem não cumpre."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M56 30V220H386" fill="none" stroke="#64748b" stroke-width="2"/><polyline points="56,220 64,220 72,220 80,219 88,219 96,219 104,219 112,219 120,219 128,218 136,218 144,218 152,218 160,217 168,217 176,216 184,215 192,215 200,214 208,213 216,211 224,210 232,208 240,206 248,204 256,201 264,198 272,194 280,190 288,185 296,180 304,173 312,165 320,156 328,146 336,134 344,121 352,105 360,86 368,65 376,40" fill="none" stroke="#6aaeff" stroke-width="4"/><polyline points="56,220 64,220 72,220 80,220 88,220 96,220 104,220 112,220 120,220 128,220 136,220 144,220 152,220 160,220 168,220 176,220 184,220 192,219 200,218 208,216 216,211 224,202 232,188 240,168 248,141 256,112 264,85 272,64 280,50 288,43 296,41 304,40 312,40 320,40 328,40 336,40 344,40 352,40 360,40 368,40 376,40" fill="none" stroke="#34d399" stroke-width="4" stroke-dasharray="10 5"/><path d="M216 34V220" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 5"/><text x="209.99999999999977" y="48" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">combinado: 95%</text><text x="384" y="206" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">59 envios</text><text x="209.99999999999977" y="86" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">991 envios</text><text x="50" y="46" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><text x="50" y="225" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="56.0" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">90%</text><text x="215.99999999999977" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">95%</text><text x="372" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><text x="216" y="262" font-size="15" text-anchor="middle" fill="#e6edf3">proporção real dentro do limite</text><text x="200" y="288" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">O ensaio pequeno reprova até quem é bom.</text></svg>
```

::: experimento Faça com a sua última medição
Pegue um requisito com percentual e um relatório de teste. Conte os envios medidos e os que passaram do limite. Uma planilha tem a distribuição binomial acumulada pronta: informe quantos passaram do limite, quantos foram medidos e a parte que o requisito tolera, como 0,05. Se o resultado for maior que 0,05, o ensaio não provou o que o relatório diz. Repita com o dobro de envios.
:::

A conta supõe envios **independentes**, e essa é a suposição mais frágil. Mil envios feitos em um mesmo minuto, na mesma máquina, compartilham o mesmo soluço da rede. Valem bem menos do que mil envios espalhados em dez ensaios, em dias diferentes. Diga sempre quantos ensaios foram feitos, além de quantos envios.

# linhas
## Um cenário montado peça por peça
Os livros mostram o cenário pronto. O trabalho está em chegar a ele. Este é um diálogo fictício entre Noêmia, da secretaria de Serra Clara, e Tomé, da equipe técnica. À direita, o que cada resposta acrescentou.

| Tomé pergunta | Noêmia responde | O que o cenário ganhou |
|---|---|---|
| Conte a última vez que deu errado | No ano passado travou às 8h, e teve mãe que chorou no telefone | Ambiente e dano |
| O que a pessoa estava tentando fazer? | Enviar o formulário já preenchido | Estímulo e artefato |
| Quantas, em quanto tempo? | Umas 4 mil. Quase todas nos primeiros cinco minutos | Carga com janela |
| De onde vem esse número? | Do total de vagas; o horário eu chutei pelas ligações | O que é medida e o que é palpite |
| O que ela precisa ver para sossegar? | Que chegou. A vaga pode sair depois | Resposta em dois tempos |
| Depois de quanto tempo ela desiste ou liga? | Uns dez segundos | O extremo ruim |
| Se 1 em cada 20 esperar mais, o que acontece com ela? | Ela tenta de novo. Não perde a vaga | O preço de não ser 100% |
| E se ela estiver no celular, em um lugar com sinal ruim? | Ah. São muitas assim | Quem está nos 5% |

A quarta pergunta e a última são as que mais faltam. Uma separa dado de palpite. A outra abre a seção seguinte.

## Os 5% que ficam de fora têm nome e endereço
"95% dos envios em até 3 segundos" autoriza 5% a esperar mais. Com 4 mil famílias, são 200. A frase não diz **quais**.

::: teorema O percentual geral pode esconder um grupo inteiro
Se uma parte $m$ dos casos pode ficar fora do limite e um grupo representa a parte $g$ do total, a proporção de pessoas desse grupo fora do limite pode chegar a

$$ \min\!\left(1, \frac{m}{g}\right) $$

sem que o cenário geral seja descumprido.
:::

::: demonstracao
No pior caso, todos os lentos pertencem ao grupo. Os lentos são a parte $m$ do total, e o grupo é a parte $g$. Dentro do grupo, isso dá $m/g$, se $m \le g$. Se $m > g$, há lentos suficientes para cobrir o grupo inteiro, e a proporção chega a 1. O total de lentos continua sendo $m$, então o cenário geral está cumprido.
:::

Faça a conta. Se 20% das famílias usam uma conexão ruim, até 25% delas podem ficar de fora com o cenário cumprido. Se um grupo é 5% do total, ele pode ficar **inteiro** de fora.

```svg alt="Duas barras: no total, 5 por cento fora do limite; ampliando as 800 famílias com conexão ruim, 25 por cento fora" legenda="A barra de cima é o total. A de baixo amplia o último quinto dela, as famílias com conexão ruim, no pior caso. O vermelho é o mesmo conjunto de pessoas nas duas."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="14" y="30" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Todas as 4 mil famílias</text><rect x="14" y="42" width="372" height="34" rx="5" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="367" y="42" width="19" height="34" fill="#fb8b8b"/><text x="190" y="65" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">95% dentro do limite</text><path d="M312 76L14 132M386 76V132" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 5"/><rect x="14" y="134" width="372" height="44" rx="5" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="293" y="134" width="93" height="44" fill="#fb8b8b"/><text x="150" y="161" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">75% dentro</text><text x="339" y="161" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">25%</text><text x="200" y="204" font-size="15" text-anchor="middle" fill="#e6edf3">as 800 com conexão ruim</text><text x="200" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">A parte de fora pode estar toda no mesmo grupo.</text><text x="200" y="256" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Meça também por grupo.</text></svg>
```

Isso deixa de ser hipótese quando se olha para o Brasil. Na pesquisa TIC Domicílios de 2025, 65% das pessoas que usam internet acessam somente pelo celular. Nas classes D e E são 87%, e na classe A, 5%. Na área rural são 83%, e na urbana, 62% [@cetic2025]. Uma equipe que ensaia a matrícula em computadores, na rede do escritório, mede o serviço que a classe A recebe.

Lembre que lentidão não é sorteada. Ela se concentra em quem tem aparelho antigo, sinal fraco e pouco crédito de dados, que muitas vezes é quem mais depende do serviço público. O remédio é pequeno e muda o ensaio: **repita a medida por grupo**. "95% dos envios em até 3 segundos, no total e também entre os envios feitos por celular em rede móvel."

## Nem tudo se mede em segundos
Tempo domina os exemplos porque é barato de medir. O formato serve para qualquer qualidade, desde que alguém invente a medida. Sete cenários curtos, todos fictícios, mostram o tipo de medida que cada uma pede.

| Qualidade | Situação | Resposta e medida |
|---|---|---|
| Recuperação | Uma máquina para às 8h03 | Nenhum protocolo já mostrado some; o serviço volta em 5 minutos |
| Mudança | A secretaria cria um tipo de vaga | Uma pessoa publica em 3 dias, sem parar o serviço |
| Segurança | Alguém tenta ver a matrícula de outra criança | O acesso é negado e a tentativa aparece para a equipe em 10 minutos |
| Privacidade | Uma família pede a exclusão após a mudança de cidade | Em 15 dias, só resta o que a lei manda guardar, com lista do que ficou |
| Uso | Uma pessoa que usa leitor de tela envia o formulário | Termina sem ajuda, em até o dobro do tempo mediano |
| Operação | Um alerta toca de madrugada | Quem está de plantão acha a causa em 15 minutos, só com o painel |
| Custo | O número de escolas dobra | O gasto mensal cresce no máximo 1,5 vez |

Duas observações sobre a tabela. A medida de **mudança** é tempo de gente, e não de máquina. É a forma usada no exemplo da oficina de 2003, em semanas de uma pessoa [@barbacci2003, p. 4]. E as linhas de segurança e privacidade falam do que **não** pode acontecer. Nelas, um ensaio com zero ocorrências prova pouco, pelo teorema das amostras. O que se verifica é o mecanismo: existe a regra de acesso, ela é aplicada em todos os caminhos, alguém recebe o aviso.

## Escolher quais merecem trabalho
Uma oficina produz trinta cenários. Ninguém detalha trinta. O método de 2003 usa votos: cada pessoa recebe uma quantidade igual a 30% do número de cenários e distribui como quiser, em duas rodadas. Os quatro ou cinco mais votados são detalhados. Antes do voto, cenários muito parecidos são juntados, com a concordância de quem os propôs, porque dois quase iguais dividem os votos e podem cair os dois [@barbacci2003, p. 10-11].

O voto é rápido e tem um ponto cego que a aula de grupos já mostrou. Se doze pessoas votam e uma delas representa quem não tem celular, o cenário dela perde por onze a um. Votar mede quantas pessoas da sala se importam. Não mede a gravidade para quem está fora.

Um ajuste simples, que é desta aula: antes do voto, retire da disputa o que não se vota. Lei, segurança de pessoas e o que exclui um grupo inteiro vão direto para a lista a detalhar. Vote o resto. Depois, para cada escolhido, responda a duas perguntas: quanto dano há se falhar, e quanto o desenho atual sofre para cumprir? Comece pelos que são altos nas duas. Os de dano alto e esforço baixo viram verificação. Os de esforço alto e dano baixo merecem uma conversa sobre desistir.

## Um conjunto de cenários tem defeitos que nenhum deles tem sozinho
Cenários bons, somados, podem formar uma lista ruim. Quatro defeitos aparecem quando se lê o conjunto.

**O impossível.** Cada requisito acrescentado mantém ou diminui os desenhos que sobram, porque $S(r_1) \cap S(r_2) \subseteq S(r_1)$. Com cenários suficientes, a interseção fica vazia. Descubra isso no papel. Percorra a lista de desenhos e marque quem sobrevive a cada cenário.

**O inútil.** Um cenário que todos os desenhos cumprem ocupa espaço na reunião. Guarde-o como verificação para o futuro e tire-o da pauta da escolha.

**O repetido.** Três cenários de desempenho no pico e nenhum sobre voltar de uma falha. A oficina de 2003 já tratava disso: quem conduz confere se há ao menos um cenário para cada preocupação principal listada antes [@barbacci2003, p. 9].

**O conjunto que não acontece junto.** Um cenário para o pico, outro para um ataque e outro para uma peça quebrada. Ninguém escreveu o que acontece quando os três vêm na mesma noite. A parte sobre o que dá errado conta um caso assim.

Uma tabela resolve a leitura. Para Serra Clara, com três desenhos:

| Cenário | Gravar direto | Fila na entrada | Abertura por bairro |
|---|---|---|---|
| Protocolo em até 3 s, 95%, no pico | não | sim | sim |
| Resposta sobre a vaga até 18h | sim | sim | sim |
| Nenhum pedido recebido se perde se uma máquina parar | a confirmar | a confirmar | a confirmar |
| Pessoa sem celular consegue se inscrever no mesmo dia | não | não | não |

A linha dois é inútil para escolher e continua importante. A três mostra trabalho a fazer: ninguém perguntou. A quatro é a mais valiosa. Nenhum desenho cumpre, e a solução não está na lista. Está em um balcão com atendente.

## O que cada cenário puxa no desenho
Um cenário bem escrito aponta para famílias de solução. A tabela não é receita. Ela mostra que a mesma frase abre caminhos técnicos e um caminho que não é técnico, e este último é o que mais se esquece.

| O cenário fala de | Caminhos técnicos usuais | Caminho pela regra do negócio |
|---|---|---|
| Pico curto e previsível | Fila na entrada, mais máquinas naquela hora, sala de espera | Espalhar a abertura por dias ou bairros |
| Falha de uma máquina | Segunda máquina pronta, repetir o pedido sem duplicar | Aceitar protocolo em papel por uma hora |
| Mudança frequente | Regra em configuração, partes separadas por assunto | Reduzir os tipos de exceção |
| Consulta de muitos dados | Cópia preparada para leitura, resumo calculado antes | Mostrar o dado de ontem, com a hora escrita |
| Acesso indevido | Menos permissões, registro de cada consulta | Não coletar o dado |

A última linha merece ficar na parede. O dado que não foi coletado não vaza, não precisa de regra de acesso e não entra no pedido de exclusão. Nenhum controle técnico chega perto.

A coluna do meio pertence a outras aulas do curso, com o preço de cada caminho. O papel desta é garantir que a escolha entre elas parta de uma situação e de uma medida, e que a coluna da direita tenha sido lida em voz alta.

## Todo cenário vence
Um cenário descreve um futuro imaginado por alguém em uma data. Quatro acontecimentos o vencem, e vale escrevê-los no rodapé.

- **O volume passou do previsto.** Defina o gatilho em número: acima de 5 mil envios na abertura.
- **O ambiente mudou.** A soma dos votos saiu dos estados e foi para um lugar só, como na história contada adiante. A frase do requisito continuou igual.
- **O público mudou.** Uma escola de ensino para pessoas adultas entra na rede, e o pico passa das 8h para as 22h.
- **A medida virou rotina.** Todos os meses, 99,8%. Pergunte se o cenário ainda informa alguém ou se o dinheiro estaria melhor em outro.

Quando um cenário vence, guarde a versão antiga com a data. Ela explica por que o sistema é como é. A equipe que chegar em três anos vai achar a fila estranha, até ler que um dia 4 mil famílias entraram em cinco minutos.

## Quando o cenário vira cláusula
Um requisito também pode ser um contrato. A lei brasileira de licitações permite que a remuneração de quem é contratado varie com o desempenho, com base em metas, padrões de qualidade e prazos definidos no edital e no contrato [@lei14133, art. 144]. "Definidos" é a palavra que trabalha. Uma meta escrita como "atendimento ágil" não ajusta pagamento nenhum, porque as duas partes a leem de modos opostos no dia da cobrança.

Com dinheiro ligado à medida, quatro campos deixam de ser detalhe: quem mede, com que instrumento, em que período e o que fica de fora. O manual do Pix, visto antes, ocupa 35 páginas com esses campos. Não é excesso de zelo. Cada definição que falta é uma discussão futura.

Contrato e edital pedem a leitura de quem tem formação jurídica. A contribuição da arquitetura é garantir que a medida exista, possa ser coletada e signifique o que as pessoas pensam que significa.

### Como uma cláusula verdadeira esconde uma manhã perdida
"Disponibilidade mensal de 99,9%" é a frase mais comum em propostas. Um mês de trinta dias tem 43.200 minutos. Um milésimo disso são 43 minutos. Um sistema que cai às 8h do dia da matrícula e volta às 8h40 cumpriu a cláusula. Quase todas as famílias bateram em uma porta fechada.

O número está certo, e o ambiente está errado. A cláusula trata todos os minutos do mês como iguais, e a secretaria vive de cinco deles. Quatro perguntas desmontam o problema antes da assinatura.

| Pergunta | O que costuma estar escrito | O que Serra Clara precisa |
|---|---|---|
| Todo minuto vale o mesmo? | Média do mês | Meta própria para a semana da matrícula |
| Quem declara que caiu? | O painel do fornecedor | Um envio de teste por minuto, feito de fora |
| O que fica fora? | Manutenção programada, falha de terceiros | Nada fica fora naquela semana |
| O que acontece se falhar? | Desconto na próxima fatura | Reabrir as inscrições, e isso é da prefeitura |

A última linha é a mais séria. Nenhum desconto devolve a vaga. O contrato divide o prejuízo entre as empresas, e o plano de contingência cuida das pessoas. Um não substitui o outro.

### A promessa se testa no pior minuto da semana
Uma promessa de prazo pode ser verdadeira no meio da tarde e falsa no sábado à noite.

Depois da matrícula, Serra Clara recebe pedidos de troca de escola. Vera, da secretaria, disse no rádio: "resposta em até 5 horas". O programa que confere as vagas roda de segunda a sábado, às 8h, às 12h e às 16h, e leva 50 minutos.

A conta usa o pior momento, que é o minuto seguinte ao começo de uma rodada. O pedido perde aquela e espera a próxima inteira:

$$ \text{pior espera} = \text{maior intervalo entre rodadas} + \text{duração da rodada} $$

| o pedido chega logo depois das | resposta | espera |
|---|---|---|
| 8h de terça | 12h50 | 4 h 50 |
| 16h de terça | 8h50 de quarta | 16 h 50 |
| 16h de sábado | 8h50 de segunda | 40 h 50 |

Quem estuda sistemas que mandam atualizações chama isso de **idade da informação**. Ela cresce um segundo por segundo e só cai quando chega algo novo, em um desenho de dentes de serra. O pico fica no instante anterior à entrega [@yates2021, p. 2 e 3]. Quem mede às 13h vê o fundo do dente.

Tales mostra a tabela, e o clima pesa. "Eu já falei no rádio", diz Vera. Ela não errou a conta: ninguém lhe contou que havia uma conta. Tales sabia dos horários e ficou quieto quando ouviu a frase. Ruth, no balcão da escola, é quem recebe a família na segunda-feira.

| caminho | ganha | perde |
|---|---|---|
| rodar dia e noite, todos os dias | a frase do rádio vira verdade | gasto e plantão para horas quase sem pedido |
| reescrever a promessa | todos sabem o que esperar | Vera precisa se corrigir em público, e a frase fica mais longa |
| deixar como está | nada a fazer hoje | Ruth paga por ela, um sábado de cada vez |

A equipe reescreve: "Pedidos feitos de segunda a sábado, das 8h às 16h, têm resposta em até 5 horas. Fora desse horário, a resposta sai até as 9h da próxima manhã de atendimento". Antes de publicar, conferem com três horários escolhidos por Ruth, que sabe quando as pessoas aparecem.

Ayelet Gneezy e Nicholas Epley estudaram promessas hipotéticas, lembradas e reais. Quebrar uma promessa foi avaliado bem pior do que cumpri-la. Ir além dela quase não rendeu nada a mais [@gneezy2014]. A lição para um prazo é prudente: prometa o que se cumpre no pior caso. Entregar em uma hora o que foi prometido em cinco não compensa um sábado perdido. Lemos o resumo, e o estudo trata de promessas entre pessoas. Levar isso a um serviço público é leitura da aula.

Na prática da autora, **o ritmo e a promessa se decidem na mesma conversa**, com quem vai dizer a frase em voz alta. E a correção tem dona e tem companhia: Vera anuncia, e Tales escreve ao lado que a equipe sabia dos horários e não avisou.

::: exercicio Ache o pior minuto
Um programa roda de segunda a sexta, às 7h e às 14h, e leva 30 minutos. A área anunciou "atualizado em até 8 horas". Calcule o pior caso dentro do dia e o da semana. Depois escreva, em até três frases, como contar isso a quem fez o anúncio.
:::
::: solucao
Logo depois das 7h, a espera é de 7 h até as 14h, mais 30 minutos: 7 h 30, dentro da promessa. Logo depois das 14h de uma terça, a próxima rodada é às 7h: 17 h 30. Logo depois das 14h de sexta, são 65 horas até segunda às 7h, mais 30 minutos: 65 h 30.

Uma mensagem: "A frase das 8 horas vale para quem pede de manhã. À tarde e no fim de semana, não. Eu devia ter mostrado os horários antes; tenho duas versões da frase para você escolher".

**Correção, de 0 a 5.** As três contas (3). Conta o fato sem culpar quem anunciou (1). Leva uma saída, e não só o problema (1).
:::

**Um degrau acima.** Uma principal pergunta, a cada promessa pública, quem fez a conta do pior caso. Uma diretora cria o hábito que faltou aqui: antes de ir ao rádio, uma ligação de dois minutos para quem opera, e nenhuma punição para quem disser "essa frase não aguenta o sábado".

## Uma ficha preenchida
::: exemplo Cenário SC-04, matrícula no primeiro dia
**Objetivo que ele serve.** Nenhuma família perde a vaga nem a manhã por causa do sistema.

**Existe outro jeito de servir esse objetivo?** Abrir por bairro, em três dias. Recusado pela secretaria em 2026: exigiria mudar o edital. Voltar a perguntar em 2027.

**Fonte e estímulo.** Famílias enviam o formulário preenchido.

**Ambiente.** Primeiro dia, das 8h às 8h05, 4 mil envios. Sem falhas de máquina.

**Artefato.** Recebimento de matrículas.

**Resposta.** O pedido fica guardado e a pessoa vê um número de protocolo.

**Medida.** 95% em até 3 segundos, do toque no botão ao número na tela, no total e entre os envios por celular.

**De onde vem o número.** 4 mil: total de vagas de 2026. Cinco minutos: palpite, pelas ligações do ano passado. Três segundos: proposta da equipe, aceita pela secretaria.

**Como será conferido.** Três ensaios em dias diferentes, com 1.000 envios cada, a partir de rede móvel. Aceito com até 38 lentos em cada um.

**O que acontece com quem fica de fora.** Espera e recebe o protocolo. Não perde a vez.

**Dona e validade.** Noêmia. Rever quando a rede tiver escola nova ou quando o pico real passar de 5 mil.
:::

O campo **de onde vem o número** é o mais barato e o que mais protege. Quando o pico real for de 9 mil, a equipe saberá qual linha estava errada, em vez de procurar culpa.

# quebre
## Eleições de 2020: o ambiente mudou e o ensaio ficou para depois
Em 15 de novembro de 2020, o Brasil votou no primeiro turno das eleições municipais. A soma dos votos terminou às 23h55, com cerca de três horas de atraso. Segundo o Tribunal Superior Eleitoral, os dados dos tribunais regionais chegaram normalmente, e não houve risco à integridade dos resultados [@agenciabrasil2020].

O que mudou em relação às eleições anteriores? O **ambiente** do cenário. Antes, cada tribunal regional somava os votos do seu estado. Em 2020, por recomendação de segurança da Polícia Federal, a soma foi centralizada em Brasília [@agenciabrasil2020]. A mesma resposta esperada, resultado na noite da votação, passou a depender de uma máquina que recebia o país inteiro.

A nota do tribunal, relatada pela imprensa, explica o resto. O equipamento foi comprado em março e chegou em agosto, por causa da pandemia. De **cinco testes planejados, dois foram feitos**. No dia, o mecanismo que escolhe como executar as consultas ao banco não estava calibrado para aquele volume, e o processamento ficou lento. O tribunal afirmou que o problema não se repetiria no segundo turno, porque o mecanismo já estava calibrado [@tnh1tse2020].

Um jornal revelou que a comissão de avaliação da votação eletrônica tinha recomendado testar o sistema de totalização, em 2016 e outra vez na edição seguinte. O presidente do tribunal atribuiu a falta de testes à demora na entrega do equipamento. Sobre uma auditoria interna que listava problemas de desenvolvimento, o tribunal respondeu que ela tratava de sistemas administrativos, e não dos eleitorais [@agazeta2020].

Leia o caso com os termos desta aula. A resposta e a medida não mudaram. O artefato e o ambiente, sim. Quando isso acontece, o cenário antigo não vale como prova, por melhor que tenha sido o seu histórico.

::: limite O que esse caso não mostra
As fontes são notas oficiais e reportagens, e não uma perícia pública do sistema. Não sabemos o que os três testes não realizados teriam encontrado. Também não se deve tirar daí nada sobre a segurança do voto: atraso na soma e erro na soma são propriedades diferentes, e a segunda não foi apontada.
:::

O caso também mostra uma troca real. A centralização foi uma decisão de **segurança**. O preço apareceu em **desempenho**. Quem decidiu pela primeira não tinha, ao que as fontes mostram, um cenário ensaiado para a segunda.

## Censo australiano de 2016: cada peça tinha resposta, e a noite juntou todas
Em 9 de agosto de 2016, a Austrália recolhia pela internet as respostas do censo. O formulário saiu do ar às 19h45. A explicação oficial, dada no dia seguinte, descreve uma cadeia [@computerworld2016].

Houve uma tentativa de negação de serviço, no mesmo horário em que muita gente entrava para responder. Um bloqueio por região, criado para esse tipo de ataque, falhou. Um roteador ficou sobrecarregado. Um alarme falso no monitoramento sugeriu algo pior. O órgão decidiu desligar o formulário para proteger os dados já enviados. Segundo o governo, nenhum dado se perdeu.

O ministro responsável disse a frase que interessa a esta aula: se esses eventos tivessem ocorrido **isolados**, o sistema teria ficado no ar [@computerworld2016].

É o quarto defeito da lista, o conjunto que não acontece junto. Um cenário de carga, um de ataque e um de falha de equipamento, cada um com a sua resposta, não dizem nada sobre os três na mesma hora. E o pior momento para um ataque é justamente o pico, porque é quando ele causa mais dano.

A última peça da cadeia não era técnica. Diante de um alarme ambíguo, alguém precisou escolher entre ficar no ar e desligar. Isso também é um cenário de qualidade: "com indício de invasão e sem confirmação, em quanto tempo e por quem se decide desligar?". Raramente alguém o escreve.

::: limite Fonte e momento
O relato é de uma reportagem feita no dia seguinte, com declarações do governo, que tinha interesse em descartar uma invasão. Uma revisão independente veio depois. Não conseguimos abrir o texto completo dela, e por isso não a usamos aqui.
:::

## O ensaio passou, e a manhã de abertura não
Mesmo com cenário bom e amostra grande, o ensaio pode enganar. Cinco diferenças entre o ensaio e a rua explicam boa parte das surpresas.

- **Os dados são poucos.** O ensaio roda com mil matrículas no banco, e a rua, com as de dez anos. Uma consulta que lia tudo em um instante passa a ler tudo em muitos. O caso de 2020 tem esse desenho: o mecanismo não estava calibrado para o volume.
- **As pessoas insistem.** Um robô de teste envia uma vez e espera. Uma pessoa toca de novo depois de quatro segundos. Cada demora cria carga nova, justamente quando sobra menos capacidade.
- **Os vizinhos também acordam.** No mesmo minuto, o serviço de CEP, o de mensagens e o de autenticação recebem o seu pico. O ensaio costuma trocá-los por imitações que sempre respondem.
- **O começo é frio.** Às 8h, nada está na memória. O ensaio, que rodou aquecido desde as 7h30, mediu outro sistema.
- **O medidor para junto.** Se a ferramenta de teste espera a resposta para enviar o pedido seguinte, ela manda menos pedidos quando o sistema fica lento, e registra uma calma que não existe. A aula [aula:cauda] mostra esse efeito com números.

A lista não pede um ensaio perfeito, que custaria tanto quanto a rua. Pede uma linha honesta no relatório: **o que este ensaio não reproduz**. E pede um plano para a manhã de abertura que não dependa de o ensaio estar certo, como limitar a entrada, mostrar uma sala de espera com posição ou abrir para uma parte das escolas primeiro.

## O que a pesquisa sabe sobre usar cenários e métodos
Uma aula honesta diz o quanto do que recomenda foi testado. Thomas Olsson, Séverine Sentilles e Efi Papatheocharous revisaram os estudos empíricos sobre requisitos de qualidade. Partiram de 530 artigos e ficaram com 84 [@olsson2022, p. 1].

- Quase todos são pequenos, e o mais comum é o estudo de caso, com 43.
- **Não há nenhuma replicação.** Nenhum grupo repetiu o estudo de outro.
- Alguns métodos têm sinais positivos, em geral avaliados por quem os criou.
- Custos e efeitos de longo prazo não foram estudados.

Isso não prova que cenários não ajudam. Diz que a confiança nesta prática vem de argumento, experiência e casos, e não de experimento repetido. A própria revisão estranha que pessoas sem ligação com uma proposta quase nunca tentem aplicá-la [@olsson2022, p. 13].

No Brasil, Júlio da Silva entrevistou dezessete arquitetas e arquitetos para uma dissertação na Universidade Federal do Rio Grande do Norte. Pouco mais da metade, 52,9%, não conhecia nenhum método de avaliação de arquitetura, e 70,6% nunca tinham usado um. O que elas e eles usavam para buscar confiabilidade e desempenho eram testes automatizados, testes de carga e ferramentas de medição [@silva2016, p. 47-48]. A amostra é pequena e veio de indicações, como o autor reconhece. Ela sugere que a parte do cenário que já entrou no dia a dia é a medida. O que falta é a conversa que define o que medir.

Felipe Ramos partiu da mesma queixa: equipes ágeis cuidam bem das funções e deixam a qualidade para o fim. A tese dele, na Universidade Federal de Campina Grande, construiu um sistema que recomenda requisitos de qualidade a partir de projetos anteriores. Nos testes com dados de treze projetos de uma empresa, a medida que combina acertos e omissões chegou a 79%, e quatro equipes acharam a ferramenta útil [@ramos2019]. Recomendar o que outros projetos pediram combate o esquecimento. Não descobre o que só este projeto precisa.

## Quando escrever o requisito faz mal
**Quando fecha cedo demais.** Rahul Mohanani, Burak Turhan e Paul Ralph fizeram dois experimentos, com 42 e 34 participantes. Todos receberam a mesma lista de desejos para criar um produto. Para um grupo, a lista se chamava "ideias". Para outro, "requisitos". Quem leu "requisitos" criou projetos menos originais e mais práticos [@mohanani2019, p. 1 e 5]. O texto era o mesmo. A palavra mudou o que as pessoas se permitiram pensar. Se você ainda procura alternativas, chame a lista de ideias, e só mude o nome quando for hora de escolher.

**Quando o número vira o objetivo.** Uma meta de 3 segundos na tela pode ser cumprida mostrando a tela antes dos dados. A fila de Serra Clara poderia responder "recebido" sem guardar nada. O cenário precisa de um companheiro que torne a trapaça visível: o tempo até a vaga, os pedidos perdidos, as ligações para a secretaria.

**Quando a precisão esconde o palpite.** "99,95%" transmite certeza. Se ninguém sabe de onde veio, um "não sabemos, vamos medir em março" é mais honesto e leva a uma decisão melhor.

**Quando o que não se mede some.** Tempo de resposta é barato de medir. "A pessoa entendeu por que foi recusada?" é caro. Glinz observa que, para desempenho, há acordo sobre como medir, e que para outras qualidades é preciso construir esse acordo com as pessoas interessadas [@glinz2007, p. 5]. Uma lista só com cenários de tempo não prova que o resto vai bem. Prova que o resto não foi conversado.

**Quando a medida protege quem a escreveu.** Quem define a conta define o resultado. Um fornecedor propõe medir o tempo dentro do seu servidor, e a rede fica fora. Uma área conta só os pedidos concluídos, e os abandonados desaparecem, embora sejam os piores. Nada disso exige má-fé. Cada parte mede o que controla. Por isso o relógio de quem usa, do toque à resposta na tela, deve existir ao lado dos outros, mesmo que ninguém queira responder por ele sozinho.

**Quando a voz que falta é a de quem mais perde.** Oficinas reúnem quem tem agenda para ir a oficinas. Se ninguém que usa leitor de tela, ninguém que divide o celular com três filhos e ninguém do balcão foi ouvido, os cenários descrevem um público que já estava bem servido. Escreva ao lado da lista quem não estava na sala.

## Quando não escrever um cenário completo
Um protótipo que será jogado fora em duas semanas pede uma frase. Um requisito que todos os desenhos cumprem pede uma verificação. Uma regra legal pede obediência e um teste, sem negociar a medida. E quando a equipe ainda não sabe quem vai usar o sistema, seis campos preenchidos dão uma falsa sensação de conhecimento. Escreva a pergunta, a data em que haverá resposta e quem vai buscá-la.

# agora
## Na segunda-feira: noventa minutos para trocar três adjetivos
1. **Antes.** Escolha três requisitos do seu projeto que tenham um adjetivo e nenhum número. Convide duas pessoas que usam o sistema ou atendem quem usa, uma que opera, uma que decide o dinheiro.
2. **Histórias (20 min).** Para cada adjetivo, peça a última vez que ele fez falta. Anote situação, quantidade, duração e o que a pessoa fez depois.
3. **Extremos (10 min).** A partir de quanto ninguém nota? A partir de quanto o dano começa? Só depois sugira um número.
4. **Seis partes (25 min).** Preencha a tabela. Marque com um P cada número que é palpite.
5. **Relógio (5 min).** Onde a medida começa e onde termina? O que fica fora da conta?
6. **Quem fica de fora (10 min).** Quem está nos 5%? Há um grupo que merece a mesma medida em separado?
7. **Desenhos (15 min).** Liste as opções em discussão, inclusive "mudar a regra do negócio". Marque quem cumpre cada cenário. Risque da pauta os cenários que todas cumprem.
8. **Prova (5 min).** Quantos envios, em quantos dias, com quantos lentos aceitos? Quem faz, até quando?

Se sair com um cenário bom e dois adjetivos marcados como "ninguém aqui sabe", a reunião rendeu.

## Cinco frases difíceis e o que responder
**"Tem que ser 100%."** "Posso escrever 100%. Nenhum ensaio consegue demonstrar isso, e ninguém vai assinar. Me conte o que acontece com a pessoa que fica de fora. Se for grave, vamos mudar o desenho para que ela não perca nada, e depois escolher a proporção."

**"Igual ao do concorrente."** "O que nele você quer trazer? Vamos medir o deles às 8h, do mesmo celular, e usar esse número como ponto de partida."

**"Isso é detalhe técnico, vocês decidem."** "O número de segundos nós propomos. Quem fica nos 5% e se a abertura pode ser por bairro são decisões da secretaria. Preciso de dez minutos para essas duas."

**"Não temos esse dado."** "Então escrevo um palpite, marco como palpite e combino a data em que ele vira medida. Quem consegue contar as ligações do ano passado?"

**"Coloca aí que é rápido, depois a gente vê."** "Depois são três meses de obra. Se eu escolher a fila e você precisar da vaga na hora, refazemos. São seis perguntas."

O tom importa tanto quanto a frase. Quem recebe essas perguntas muitas vezes nunca foi consultado sobre número nenhum. A intenção é dividir uma decisão, e não mostrar que a pessoa não sabe.

## Exercícios
::: exercicio 1. O que falta?
Diga quais das seis partes faltam em cada frase e proponha a pergunta que as traria.

(a) "A busca deve responder em até 1 segundo." (b) "Se o servidor cair, o sistema volta em 15 minutos." (c) "O aplicativo deve ser acessível."
:::

::: solucao
(a) Tem resposta e uma medida incompleta, sem proporção. Faltam ambiente (quantas buscas ao mesmo tempo, sobre quantos registros) e o começo e o fim do relógio. Pergunta: "em que momento do dia uma busca lenta mais atrapalha alguém?".

(b) Tem estímulo e medida. Falta a resposta com precisão: volta com quais dados? Um sistema que retorna vazio em 15 minutos cumpre a frase. Falta o ambiente: às 3h da manhã, com quem de plantão? Pergunta: "quanto trabalho feito pouco antes da queda podemos perder?".

(c) Não tem nenhuma. Pergunta: "que tarefa, com que recurso de apoio, em quanto tempo?". Uma versão: "uma pessoa que usa leitor de tela conclui a matrícula sem ajuda, em até o dobro do tempo mediano". O número é palpite até que pessoas que usam leitor de tela façam o ensaio.
:::

::: exercicio 2. Vale discutir o número?
Três desenhos foram medidos no mesmo ensaio. O tempo que cobre 95% dos envios foi de 1,8 s no desenho A, 2,2 s no B e 7,5 s no C. A custa 9 mil reais por mês, B custa 4 mil e C custa mil. A diretoria discute se o limite será 3, 4 ou 5 segundos. O que você diz?
:::

::: solucao
Pelo teorema do limiar, 3, 4 e 5 estão no mesmo intervalo, entre 2,2 e 7,5. Os três limites aceitam A e B e recusam C. A escolha entre A e B não depende do limite, e B custa menos. A reunião pode terminar.

Duas perguntas valem o tempo que sobrou. Algum grupo de pessoas fica muito pior em B? E o que faríamos se o limite fosse 2 segundos, que é onde a resposta mudaria e custaria 5 mil reais a mais por mês?
:::

::: exercicio 3. O ensaio prova?
Uma equipe mediu 120 envios e encontrou 4 acima do limite. O cenário pede 95% dentro. (a) Qual é a proporção observada? (b) O ensaio demonstra o cenário com 95% de confiança? (c) O que você faria?
:::

::: solucao
(a) $116/120 \approx 96{,}7\%$.

(b) Não. Se a proporção real de lentos fosse 5%, a chance de ver 4 ou menos em 120 seria de cerca de 28%, bem acima de 5%. O maior percentual de lentos compatível com o resultado, com essa confiança, é de 7,5%. O sistema pode estar em 92,5%.

(c) Não reprovaria: o resultado também combina com um sistema bom. Faria mais envios, em outros dias. A tabela da aula indica 336 envios com até 10 lentos, ou 991 com até 38.
:::

::: exercicio 4. Prove
Mostre que acrescentar um cenário nunca aumenta o número de desenhos aceitos, e dê um exemplo em que dois cenários possíveis, cada um cumprido por algum desenho, formam um par impossível.
:::

::: solucao
Um desenho aceito pelos dois cenários é aceito pelo primeiro. Logo $S(r_1) \cap S(r_2) \subseteq S(r_1)$, e o número de elementos não cresce.

Exemplo: $D = \{\text{direto}, \text{fila}\}$. O cenário 1, "a vaga aparece confirmada na mesma tela", é cumprido só pelo direto. O cenário 2, "95% em até 3 segundos no pico", só pela fila. Cada um tem solução. Juntos, nenhum desenho serve. É preciso um desenho novo, um pico menor ou uma conversa sobre qual dos dois cede.
:::

::: exercicio 5. Reparta o tempo
Um pagamento passa por quatro etapas em sequência. O cenário pede 98% em até 4 segundos. (a) Que proporção pedir de cada etapa para garantir o total, sem supor nada sobre a relação entre elas? (b) A equipe repartiu 1 segundo e 98% para cada uma. O que está garantido? (c) Os quatro relatórios vieram verdes, e a medida ponta a ponta deu 96%. Alguém mentiu?
:::

::: solucao
(a) A soma das partes que estouram precisa caber em 2%. Dividindo por igual, cada etapa pode estourar em 0,5% das vezes: peça 99,5%.

(b) $1 - 4 \times 0{,}02 = 92\%$ em até 4 segundos.

(c) Não necessariamente. Qualquer resultado de 92% para cima é compatível com quatro relatórios verdadeiros. Também pode haver tempo **entre** as etapas, que nenhum relatório mede. Meça a viagem inteira antes de procurar culpa.
:::

## Uma questão no nível de qualificação
::: exercicio 6. O validador do ônibus
A cidade fictícia de Baía Mansa vai trocar os validadores de passagem dos ônibus. O contrato diz: "95% das validações em até 300 milissegundos". Tudo aqui é inventado.

- No ensaio, 120 validações: 4 passaram de 300 ms. As quatro mais lentas levaram cerca de 2 segundos.
- Das 120, 30 eram de gratuidade (pessoas idosas e pessoas com deficiência), que consultam um cadastro central. As 4 lentas estavam entre essas 30.
- A empresa diz que cumpriu: 96,7%.
- Motoristas dizem que 300 ms não importa. O que atrasa a linha é o leitor que não funciona no túnel.
- A secretaria quer assinar o aceite na sexta. O atraso no contrato custa 40 mil reais por semana.
- Uma associação de pessoas com deficiência pediu para participar e ainda não teve resposta.

Escreva um parecer de até uma página: aceitar, recusar ou aceitar com condição, com os cenários que faltam.
:::

::: solucao
Há mais de um parecer defensável. Os elementos que a banca procura:

**A leitura do número.** 116 de 120 é 96,7%, e não demonstra 95% com confiança: o limite inferior é de 92,5%, pela conta do exercício 4. A frase da empresa descreve a amostra, e não o sistema.

**O grupo.** Entre as gratuidades, 4 de 30 ficaram fora: 13,3%. Entre as demais, 0 de 90. Se a lentidão não tivesse relação com o tipo de passagem, a chance de as quatro caírem nesse grupo seria de cerca de 0,3%. O percentual geral está coberto pelas outras validações. Há uma causa provável, a consulta ao cadastro central, e portanto uma decisão de arquitetura: guardar uma cópia do cadastro no ônibus, com regra para atualizar.

**A medida errada.** O relato de quem dirige aponta um ambiente que o contrato não descreve, o túnel. Ali o validador não fica lento, ele para. Falta um cenário: "sem rede por até 10 minutos, o validador aceita a passagem e registra depois, com perda de no máximo tantas por dia". O número precisa vir de uma medida nos túneis.

**O dano.** Dois segundos não derrubam a viagem. Dois segundos com o validador recusando em voz alta, na frente da fila, constrangem uma pessoa idosa. O cenário deve falar da resposta visível, além do tempo.

**Pareceres defensáveis.** (1) Aceite condicionado: instalar nas linhas sem túnel, com novo ensaio de pelo menos 336 validações **só de gratuidade** e prazo para o modo sem rede. (2) Recusa com prazo curto, se o contrato permitir exigir a correção sem custo semanal. (3) Aceite pleno é difícil de defender: transforma o defeito em rotina e perde o poder de exigir conserto.

**Quem falta.** A associação entra antes do parecer, e não depois. Ela sabe em que momento o validador falha para quem embarca pela plataforma elevatória.

**Critérios (10 pontos).** Incerteza da amostra (2). Resultado por grupo, com causa (2). Cenário para o túnel, com ambiente e medida (2). Decisão reversível, com custo do atraso considerado (2). Inclusão de quem é afetado (1). Diz o que não sabe (1).

A parte contratual de um caso real pede análise jurídica.
:::

## Um projeto de pesquisa que cabe em quatro meses
**Pergunta.** Pedir a história e os extremos antes de propor um número muda o número combinado?

**Método.** Quarenta pessoas que usam um serviço conhecido, sorteadas em dois grupos. No primeiro, a entrevista abre com "3 segundos está bom?". No segundo, com a última espera ruim e os dois extremos. Todas terminam dizendo o limite que aceitariam.

**Medida.** A distância entre os limites dos dois grupos e a dispersão dentro de cada um. Como apoio, meça quanto tempo cada pessoa espera de fato em uma tarefa gravada, e compare com o que disse.

**Ameaças à validade.** Quem entrevista sabe a hipótese: use roteiro escrito e uma segunda pessoa para transcrever. O serviço escolhido tem expectativa própria. Quarenta pessoas só detectam diferenças grandes, então publique o intervalo, e não só o valor de $p$.

**Por que vale.** O conselho de propor um número está nesta aula e em muitas outras. Não encontramos, nas buscas feitas para ela, um teste com requisitos de qualidade.

# lembrar
## O debate que continua: precisão cedo ou aprendizado rápido
Uma tradição diz: descreva os atributos antes de desenhar, porque a estrutura errada custa caro. É a posição da oficina de 2003, criada para acontecer antes da arquitetura [@barbacci2003, p. 1]. Outra responde que parte do entendimento só nasce do uso, e que publicar cedo é o jeito de aprender. Werner e colegas mostram que as duas convivem na mesma empresa: a maioria das tarefas refeitas era evitável com conversa, e uma parte era o preço do aprendizado [@werner2020, p. 1].

A saída desta aula é separar pelos números da ficha. O que vem **de fora**, como prazo legal ou total de vagas, pode ser escrito cedo e com precisão. O que é **palpite** entra com data para virar medida. O que depende de **ver gente usando** vira experimento, e não requisito.

## Modelos de linguagem escrevem cenários; quem confere?
Um modelo de linguagem devolve vinte cenários em um minuto. O que se sabe sobre a utilidade disso ainda é pouco.

Rafael Capilla e colegas compararam o Copilot, da Microsoft, com turmas de graduação que analisavam cenários de qualidade em um exercício, e com a avaliação de pesquisadoras e pesquisadores. O modelo apontou mais riscos do que as turmas na maior parte dos casos, com gravidade variada. As autorias concluem que ele supera as pessoas em **gerar** candidatos a risco, e não necessariamente em **avaliar** [@capilla2026, p. 8]. Em algumas trocas, sugeriu qualidades que o exercício mandava ignorar.

É coerente com o que esta aula viu. Gerar uma lista combate o esquecimento, como fazia o sistema de recomendação de Campina Grande. O modelo não sabe que Noêmia chutou os cinco minutos, nem que o balcão atende quem não tem celular. Use-o para perguntar "que cenário falta?", e nunca para responder "que número serve?".

O comparador foram estudantes, em um exercício, com uma ferramenta. Não se deve levar o resultado para uma equipe experiente sem testar.

## O que está em aberto
**Cenários melhoram o sistema?** A revisão de 84 estudos não achou replicações nem acompanhamento de longo prazo [@olsson2022, p. 1]. Investigar: em uma organização com muitas equipes, sortear quem recebe a oficina e comparar, um ano depois, incidentes e retrabalho ligados a qualidade. Ameaça: equipes que passam pela oficina também recebem atenção, e a atenção sozinha pode explicar a melhora.

**Que proporção pedir, e para quem?** Não há acordo sobre quando 95% é pouco. Investigar: medir o dano por grupo, além do tempo, em um serviço público com pico. Ameaça: quem mais sofre desiste e desaparece dos registros.

**O nome muda o desenho em equipes reais?** Os experimentos sobre "ideias" e "requisitos" usaram tarefas curtas [@mohanani2019]. Investigar: repetir com equipes e problemas do próprio trabalho. Ameaça: poucas equipes, e a novidade da palavra passa.

**O que faria esta aula mudar de conselho.** Uma comparação controlada em que equipes com lista de adjetivos e ciclos semanais chegassem a sistemas tão bons quanto os de equipes com cenários. Nesse caso, o cenário completo ficaria reservado para o que vem de lei, de contrato ou de dano grave.

## Para levar
- Um requisito escolhe quando divide os desenhos em discussão. Pergunte sempre: diante de quais desenhos?
- Seis partes: fonte, estímulo, ambiente, artefato, resposta e medida. O ambiente precisa de quantidade **e** duração.
- Diga onde o relógio começa, onde para e o que fica fora da conta.
- Antes de discutir o número, meça os candidatos. Entre dois desenhos, o limite não muda nada.
- Dez envios bons provam pouco. Um ensaio pequeno também reprova sistemas bons.
- O percentual geral pode esconder um grupo inteiro. Meça por grupo.
- Escreva de onde veio cada número, e marque o que é palpite.
- Leia os cenários juntos: o pior dia mistura carga, falha e alarme falso.
- Todo cenário serve a um objetivo. Pergunte se mudar a regra do negócio não serviria melhor.
