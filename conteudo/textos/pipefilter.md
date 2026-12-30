# ideia
## A mangueira veio oito anos antes do cano
Em 11 de outubro de 1964, Doug McIlroy fechou um memorando interno dos Bell Labs com um resumo de quatro pontos. O primeiro pedia um jeito de ligar programas como quem rosqueia mais um pedaço de mangueira de jardim, quando for preciso trabalhar os dados de outra forma [@mcilroy1964]. O Unix ainda não existia. O trabalho corria em lotes, com cartões e fitas levados de uma máquina a outra.

Os canos só apareceram no Unix em 1972. Dennis Ritchie conta a demora sem se poupar. McIlroy desenhou a ideia em um quadro-negro, e ela intrigou o grupo sem levar ninguém a agir. As objeções parecem razoáveis até hoje: a notação era estranha, não estava claro como separar parâmetro de arquivo, e um modelo com uma entrada e uma saída soava apertado demais. Ritchie chama isso, anos depois, de falta de imaginação [@ritchie1984].

A primeira notação reaproveitou o sinal de desvio para arquivo:

```text
sort input >pr>opr>
```

Ela durou alguns meses. Para passar um parâmetro ao `pr` era preciso pôr aspas, e a mesma linha podia ser escrita de vários jeitos. Veio então um sinal só para separar etapas [@ritchie1984]. McIlroy acrescenta uma medida do ganho: a explicação ocupava quase uma página do manual na terceira edição e coube em quatro frases na quarta [@mcilroy1987, p. 8 do PDF].

A implantação foi rápida. McIlroy relata que Ken Thompson escreveu a chamada de sistema, mudou o interpretador de comandos e adaptou vários utilitários em uma noite, e que o dia seguinte foi de euforia com programas de uma linha [@mcilroy1987, p. 9 do PDF]. O cano era barato porque o trabalho caro já estava feito: entrada e saída podiam ser trocadas por fora, sem o programa saber.

::: limite Quem conta esta história
As duas fontes são de participantes, escritas anos depois. Elas concordam no essencial. Nenhuma é um estudo independente, e o próprio Ritchie registra um precedente que o grupo desconhecia: os arquivos de comunicação do sistema de Dartmouth faziam quase o mesmo [@ritchie1984].
:::

A lição para arquitetura está em uma comparação que Ritchie faz com o Multics. Lá também se podia encaixar um módulo no caminho dos dados, mas o módulo tinha de ser escrito de um jeito especial e não servia para mais nada. No Unix, a sequência é montada com **os mesmos comandos** que as pessoas já usavam sozinhos [@ritchie1984]. O estilo não venceu por ter canos. Venceu porque a peça comum já cabia neles.

## A forma já tinha sido descrita em um compilador
Em 1963, Melvin Conway publicou o desenho de um compilador de COBOL feito para caber em memórias de poucos milhares de palavras. Ele chama um programa de **separável** quando os módulos obedecem a três restrições: só trocam itens discretos de informação; cada item segue um caminho fixo e de mão única; e o programa inteiro pode ser desenhado da esquerda para a direita, com a entrada em uma ponta e a saída na outra [@conway1963, p. 396].

Nessas condições, diz ele, cada módulo pode ser escrito como se fosse o programa principal, tratando os vizinhos como rotinas de leitura e de escrita. Nenhum manda nos outros. Conway deu a isso o nome de **corrotina** e registrou que Joel Erdwinn chegou à mesma ideia na mesma época [@conway1963, p. 396].

Ritchie faz a ligação: para ele, a sequência de comandos é uma forma particular de corrotina, e McIlroy defendia havia muito esse controle sem hierarquia [@ritchie1984]. Se você viu a aula [aula:gerador], já usou a versão dela dentro de um único programa: cada gerador faz uma pausa e continua quando alguém pede o próximo valor.

Repare no motivo de Conway. Ele não falava de reúso nem de equipes. Falava de **memória**: um programa separável pode rodar inteiro de uma vez ou em várias passadas, com o resultado parcial guardado em fita, sem mudar os módulos. Escolher quantas peças ficam ativas ao mesmo tempo vira uma decisão de instalação. Essa liberdade continua sendo o benefício menos lembrado do estilo.

## Duas proibições fazem o estilo
Nos anos 1990, David Garlan e Mary Shaw puseram o arranjo em um catálogo de estilos. A definição deles tem uma parte que todo mundo lembra e duas proibições que quase ninguém confere.

::: definicao Pipe-and-filter, segundo Garlan e Shaw
Cada componente, o **filtro**, lê fluxos de dados nas entradas e produz fluxos nas saídas, em geral transformando aos poucos, de modo que a saída começa antes de a entrada acabar. Cada conector, o **cano**, leva a saída de um filtro à entrada de outro. Duas condições precisam valer: os filtros não compartilham estado entre si, e nenhum filtro conhece a identidade dos vizinhos. Além disso, o resultado não deve depender da ordem em que os filtros executam seus passos [@garlanshaw1994, p. 6].
:::

A frase final é a mais forte. Ela promete que duas execuções dão o mesmo resultado, mesmo com máquinas de velocidades diferentes. Isso não é automático: depende do que cada filtro pode fazer com as suas entradas. A parte de funcionamento por dentro traz a prova e um contraexemplo.

Os autores nomeiam três variantes. A **linha reta** permite um só caminho. O **cano com limite** restringe quanto pode esperar em cada passagem. O **cano com tipo** exige um formato definido dos dados [@garlanshaw1994, p. 6]. Quase todo sistema de produção usa as três restrições ao mesmo tempo, e muitos desenhos esquecem de dizer.

Eles também separam um caso que se parece com o estilo e não é: quando cada etapa processa a entrada inteira antes de passar qualquer coisa adiante, o cano perde a função, e o sistema é um **lote em sequência** [@garlanshaw1994, p. 7]. O desenho no quadro é idêntico. O comportamento é outro.

```svg alt="Duas linhas do tempo com quatro cartas e três etapas. No lote, cada etapa trata as quatro antes de passar adiante e termina no tempo 12. No fluxo, as etapas se sobrepõem e terminam no tempo 6" legenda="Cada quadrado é uma carta em uma etapa, por uma unidade de tempo. A linha tracejada marca a primeira carta pronta. As caixas e as setas do desenho de arquitetura seriam iguais nos dois casos."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="12" y="24" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">lote em sequência</text><text x="12" y="54" font-size="15" fill="#a9b7c6" text-anchor="start">limpar</text><rect x="88" y="36" width="22" height="24" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><text x="99" y="53" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="112" y="36" width="22" height="24" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="1.5"/><text x="123" y="53" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="136" y="36" width="22" height="24" rx="3" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="147" y="53" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="160" y="36" width="22" height="24" rx="3" fill="#3a3312" stroke="#facc15" stroke-width="1.5"/><text x="171" y="53" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><text x="12" y="82" font-size="15" fill="#a9b7c6" text-anchor="start">filtrar</text><rect x="184" y="64" width="22" height="24" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><text x="195" y="81" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="208" y="64" width="22" height="24" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="1.5"/><text x="219" y="81" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="232" y="64" width="22" height="24" rx="3" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="243" y="81" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="256" y="64" width="22" height="24" rx="3" fill="#3a3312" stroke="#facc15" stroke-width="1.5"/><text x="267" y="81" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><text x="12" y="110" font-size="15" fill="#a9b7c6" text-anchor="start">numerar</text><rect x="280" y="92" width="22" height="24" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><text x="291" y="109" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="304" y="92" width="22" height="24" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="1.5"/><text x="315" y="109" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="328" y="92" width="22" height="24" rx="3" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="339" y="109" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="352" y="92" width="22" height="24" rx="3" fill="#3a3312" stroke="#facc15" stroke-width="1.5"/><text x="363" y="109" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><path d="M303 32V122" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="12" y="142" font-size="15" fill="#e6edf3" text-anchor="start">1ª carta pronta no tempo 9; última, no 12</text><text x="12" y="178" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">fluxo de filtros</text><text x="12" y="208" font-size="15" fill="#a9b7c6" text-anchor="start">limpar</text><rect x="88" y="190" width="22" height="24" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><text x="99" y="207" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="112" y="190" width="22" height="24" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="1.5"/><text x="123" y="207" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="136" y="190" width="22" height="24" rx="3" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="147" y="207" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="160" y="190" width="22" height="24" rx="3" fill="#3a3312" stroke="#facc15" stroke-width="1.5"/><text x="171" y="207" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><text x="12" y="236" font-size="15" fill="#a9b7c6" text-anchor="start">filtrar</text><rect x="112" y="218" width="22" height="24" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><text x="123" y="235" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="136" y="218" width="22" height="24" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="1.5"/><text x="147" y="235" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="160" y="218" width="22" height="24" rx="3" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="171" y="235" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="184" y="218" width="22" height="24" rx="3" fill="#3a3312" stroke="#facc15" stroke-width="1.5"/><text x="195" y="235" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><text x="12" y="264" font-size="15" fill="#a9b7c6" text-anchor="start">numerar</text><rect x="136" y="246" width="22" height="24" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><text x="147" y="263" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="160" y="246" width="22" height="24" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="1.5"/><text x="171" y="263" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="184" y="246" width="22" height="24" rx="3" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="195" y="263" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="208" y="246" width="22" height="24" rx="3" fill="#3a3312" stroke="#facc15" stroke-width="1.5"/><text x="219" y="263" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><path d="M159 186V276" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="12" y="296" font-size="15" fill="#e6edf3" text-anchor="start">1ª carta pronta no tempo 3; última, no 6</text></svg>
```

## O que muda de autor para autor
| Quem | O que é a peça | O que ela exige | O que não exige |
|---|---|---|---|
| Conway, 1963 | Módulo de um programa | Itens discretos, mão única | Processos separados |
| Unix, 1972 | Processo do sistema | Ler da entrada e escrever na saída padrão | Formato combinado: o cano só leva bytes |
| Garlan e Shaw, 1994 | Componente abstrato | Sem estado comum, sem conhecer vizinhos | Tecnologia ou máquina |
| Hohpe e Woolf | Passo sobre mensagens | Mesma interface de entrada e saída | Que as etapas estejam no ar juntas |
| Guia da Microsoft, 2026 | Etapa implantada | Contrato de entrada e saída, repetição segura | Que haja uma máquina por etapa |

A última linha mostra quanto a palavra andou. O guia da Azure discute falha parcial, mensagem repetida, identidade de rastreio e etapas que desfazem outras [@azurepipes]. Nada disso existia no cano do Unix, em que todos os processos nascem juntos, na mesma máquina, e morrem juntos. Quando alguém disser "é só um pipeline", pergunte de qual linha da tabela está falando. O custo muda muito.

A versão de Hohpe e Woolf usa canais de mensagem no lugar de canos e chama de **porta** a ligação entre filtro e canal. O que se ganha é poder acrescentar, retirar ou reordenar etapas sem mexer nas outras, desde que todas falem a mesma interface [@hohpewoolf2003, p. 71-72]. O que se paga é a operação dos canais, assunto da aula [aula:fila].

O livro também limita o próprio conselho. Cada canal cobra memória, processador e a conversão do dado na ida e na volta. Se as etapas moram na mesma máquina, uma fila em memória serve melhor. Daí a recomendação de programar o filtro contra um cano abstrato e escolher o cano real depois [@hohpewoolf2003, p. 72]. É a liberdade de Conway outra vez, com quarenta anos a mais.

Dois livros de arquitetura discordam sobre o que esse estilo aguenta. Para Hohpe e Woolf, cada filtro pode ter processo próprio, e o mais lento ganha cópias [@hohpewoolf2003, p. 73-74]. Mark Richards e Neal Ford, em 2020, dão ao estilo a nota mínima em escala e elasticidade e dizem que ele não tolera falhas, porque supõem tudo implantado em um programa só [@richardsford2020, p. 146-148]. A nota avalia a **implantação** suposta, e não a forma. O exemplo deles, que lê de um Kafka, já deixa ver que o cano pode sair do processo [@richardsford2020, p. 145-146]. Antes de usar uma tabela de notas por estilo, pergunte como ele foi implantado.

## Quatro vizinhos que se confundem com ele
**Camadas.** Também são etapas empilhadas, mas a conversa vai e volta: a de cima chama e espera resposta. No fluxo de filtros, quem entrega não espera resposta nenhuma.

**Eventos.** Quem publica não sabe quem ouve, como aqui. A diferença é o papel do que passa: um evento anuncia um fato e pode ter muitos ouvintes; o item no cano é matéria-prima, consumida uma vez. A aula [aula:eventos] cuida do primeiro.

**Orquestração.** Em um grafo de tarefas, um agendador conhece todas as etapas, decide quando cada uma começa e guarda a situação de cada execução. A dependência é de **término**, e não de fluxo. É o assunto da aula [aula:dag].

**Processamento de fluxos.** Motores como Flink e Kafka Streams executam grafos de filtros com estado, janelas e recuperação. São herdeiros diretos, com problemas próprios, tratados a partir da aula [aula:lote].

Um teste rápido separa os quatro: pergunte o que acontece quando a segunda etapa recebe o primeiro item. Se a primeira ainda está trabalhando nos seguintes, há um fluxo. Se já terminou tudo, há um lote. Se está esperando a resposta, há uma chamada.

## Um problema clássico, quatro soluções
O catálogo fica concreto com um exemplo que Garlan e Shaw reaproveitam de David Parnas: um índice que lê linhas, gera todas as rotações das palavras de cada uma e imprime tudo em ordem alfabética. Eles comparam quatro soluções. A de filtros tem quatro peças: ler, rodar, ordenar e escrever [@garlanshaw1994, p. 20].

Na avaliação deles, ela aceita bem uma mudança de algoritmo, uma função nova e o reúso. Vai mal quando muda a **representação dos dados**, porque todos os filtros a conhecem, e gasta mais espaço, porque cada um copia tudo para a saída. E uma edição interativa, como apagar uma linha, é quase impossível sem criar um lugar comum de dados, o que quebra a regra do estilo [@garlanshaw1994, p. 21-22].

A comparação é um julgamento de especialistas, resumido em uma tabela de mais e menos. Não houve medição. Mesmo assim, ela aponta algo que o entusiasmo esconde: o filtro não elimina o acoplamento. Ele o **muda de lugar**, da chamada para o formato. A aula [aula:modular] trata da pergunta de Parnas, que é qual decisão cada peça esconde. No museu da aula, a decisão que nenhuma etapa esconde é que a unidade é uma linha de texto.

# imagine
## O que a lavanderia mostra e o que ela esconde
A lavanderia acerta em dois pontos. Quem dobra não sabe qual máquina lavou, e a pilha cresce antes da etapa lenta. São a segunda proibição de Garlan e Shaw e a regra da vazão, em roupa.

Ela esconde três coisas.

A primeira é o **tamanho da unidade**. A lavadora trabalha com um cesto, e não com uma meia. Nenhuma camisa começa a secar enquanto o cesto inteiro não terminou de lavar. A lavanderia é, portanto, um lote em sequência com lotes pequenos. Diminuir o cesto faz a primeira camisa sair antes e gasta mais água por peça. A conta dessa troca aparece adiante.

A segunda é a **ordem**. Trocar secar por dobrar é absurdo e ninguém tenta. Em software, a troca errada roda sem reclamar e entrega um resultado diferente.

A terceira é a **mistura**. Se duas secadoras trabalham lado a lado, as roupas de duas famílias voltam embaralhadas, a não ser que alguém tenha etiquetado os cestos. Replicar uma etapa exige um jeito de remontar a ordem ou a prova de que a ordem não importa.

# preveja
## Dois palpites que as contas desmentem
Não encontramos, nas buscas desta aula, um experimento que meça como as pessoas erram ao prever um fluxo de etapas. O que segue são dois palpites frequentes e a resposta que se pode verificar.

**Palpite 1: "são três etapas de 10 segundos no total, então mil itens levam dez mil segundos".** Isso vale se uma pessoa carrega cada item do começo ao fim. Com as etapas trabalhando ao mesmo tempo, o tempo por item, depois do primeiro, é o da etapa mais lenta. A seção seguinte prova a conta: com 2, 5 e 3 segundos, mil itens levam 5.005 segundos.

**Palpite 2: "se uma etapa falhar, a sequência falha".** Tente prever o que aparece aqui antes de ler a saída. O arquivo pedido não existe.

```shell rodar
cat nao-existe.txt 2> erro.txt | wc -l | xargs echo "linhas:"
echo "situacao do conjunto: $?"
echo "o que foi para o canto: $(wc -l < erro.txt | xargs) aviso"
```

O número 0 em situação significa sucesso. A leitura falhou, a contagem funcionou, e o conjunto herdou a situação da **última** etapa. A norma do sistema define assim: sem uma opção especial, o resultado da sequência é o do último comando [@posix2024, seção 2.9.2].

É o mesmo desastre do voluntário que guardou as linhas na gaveta, sem ninguém para culpar. O zero final é honesto: recebeu nada, contou nada. A mentira está em chamar o conjunto de bem-sucedido.

## Por que o palpite sobre a ordem engana
A palavra "independente" convida a um terceiro erro: se os filtros são independentes, a ordem não importa. Independência, aqui, quer dizer que um filtro não **conhece** o outro. Não quer dizer que as transformações comutam.

Duas etapas podem trocar de lugar quando dão o mesmo resultado nas duas ordens. Isso depende de cada par. Tirar as linhas vazias e passar tudo para minúsculas podem trocar, porque mudar a letra não cria nem apaga uma linha vazia. Numerar e tirar vazias não podem, como a aula mostrou. A parte de funcionamento por dentro dá uma regra para decidir sem testar todos os casos.

# rodar
## Quanto tempo leva, com prova
Chame de $t_1,\dots,t_k$ o tempo que cada etapa gasta com um item, sempre o mesmo. Cada etapa trata um item por vez, na ordem de chegada, em um lugar só dela, e há espaço à vontade entre as etapas. O item $n$ começa na etapa $j$ quando duas coisas aconteceram: ele saiu da etapa anterior, e o item $n-1$ liberou a etapa $j$. Seja $F(n,j)$ o instante em que ele termina ali:

$$ F(n,j)=\max\{F(n,j-1),\,F(n-1,j)\}+t_j $$

com $F(n,0)=0$ e $F(0,j)=0$.

::: teorema O tempo total de uma sequência de etapas
Com $n$ itens prontos desde o início, a última etapa termina em $\sum_j t_j+(n-1)\max_j t_j$, qualquer que seja a ordem das etapas.
:::

::: demonstracao
Mostramos por indução que $F(n,j)=S_j+(n-1)M_j$, onde $S_j=t_1+\dots+t_j$ e $M_j$ é o maior tempo entre as $j$ primeiras etapas.

Para $n=1$, ninguém está na frente, e $F(1,j)=S_j$. Para $j=1$, os itens passam um atrás do outro, e $F(n,1)=n\,t_1=S_1+(n-1)M_1$.

No caso geral, com $n,j\ge2$, as duas parcelas do máximo são $A=S_{j-1}+(n-1)M_{j-1}$ e $B=S_j+(n-2)M_j$.

Se $t_j\le M_{j-1}$, então $M_j=M_{j-1}$, e $A-B=M_j-t_j\ge0$. O máximo é $A$, e $A+t_j=S_j+(n-1)M_j$.

Se $t_j>M_{j-1}$, então $M_j=t_j$, e $B-A=t_j+(n-2)t_j-(n-1)M_{j-1}=(n-1)(t_j-M_{j-1})>0$. O máximo é $B$, e $B+t_j=S_j+(n-1)M_j$.
:::

O programa refaz a conta evento por evento e compara com a fórmula.

```python rodar
def fim(tempos, itens):
    livre = [0] * len(tempos)
    for _ in range(itens):
        pronto = 0
        for e, t in enumerate(tempos):
            comeca = max(pronto, livre[e])
            pronto = livre[e] = comeca + t
    return pronto


etapas = [2, 5, 3]
for n in (1, 2, 10, 1000):
    formula = sum(etapas) + (n - 1) * max(etapas)
    um_por_vez = n * sum(etapas)
    print(n, "itens:", fim(etapas, n), formula, "| sem sobrepor:", um_por_vez)
for ordem in ([5, 2, 3], [2, 3, 5]):
    print("ordem", ordem, "com 10 itens:", fim(ordem, 10))
```

```svg alt="Linha do tempo de três itens em três etapas de 2, 5 e 3 segundos. As saídas acontecem nos segundos 10, 15 e 20" legenda="Leia cada linha como a agenda de uma etapa. A etapa B não tem buraco entre os itens; A e C têm folga. Depois da primeira saída, o intervalo é sempre o da etapa B."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><text x="12" y="24" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">a etapa de 5 segundos marca o ritmo</text><text x="12" y="64" font-size="15" fill="#a9b7c6" text-anchor="start">A: 2 s</text><text x="12" y="108" font-size="15" fill="#a9b7c6" text-anchor="start">B: 5 s</text><text x="12" y="152" font-size="15" fill="#a9b7c6" text-anchor="start">C: 3 s</text><rect x="76" y="44" width="28" height="30" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><text x="90.0" y="64" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="106" y="88" width="73" height="30" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><text x="142.5" y="108" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="181" y="132" width="43" height="30" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><text x="202.5" y="152" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="106" y="44" width="28" height="30" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="1.5"/><text x="120.0" y="64" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="181" y="88" width="73" height="30" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="1.5"/><text x="217.5" y="108" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="256" y="132" width="43" height="30" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="1.5"/><text x="277.5" y="152" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="136" y="44" width="28" height="30" rx="3" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="150.0" y="64" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="256" y="88" width="73" height="30" rx="3" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="292.5" y="108" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="331" y="132" width="43" height="30" rx="3" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="352.5" y="152" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><path d="M225 40V176" stroke="#fb8b8b" stroke-width="1.5" stroke-dasharray="4 4"/><text x="225" y="194" font-size="15" fill="#fb8b8b" text-anchor="middle">10</text><path d="M300 40V176" stroke="#fb8b8b" stroke-width="1.5" stroke-dasharray="4 4"/><text x="300" y="194" font-size="15" fill="#fb8b8b" text-anchor="middle">15</text><path d="M375 40V176" stroke="#fb8b8b" stroke-width="1.5" stroke-dasharray="4 4"/><text x="375" y="194" font-size="15" fill="#fb8b8b" text-anchor="middle">20</text><text x="200" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">as saídas acontecem a cada 5 segundos</text></svg>
```

Três consequências saem da fórmula, e todas valem dinheiro.

**A vazão é a da etapa mais lenta.** Divida $n$ pelo tempo total e faça $n$ crescer: o quociente tende a $1/\max_j t_j$. As outras etapas somem da conta. A aula [aula:restricao] explora o que fazer com isso em uma organização inteira.

**O ganho máximo da sobreposição é $\sum t_j/\max t_j$.** Com 2, 5 e 3, é 2. Cortar o trabalho em três pedaços não dá três vezes a velocidade. Só daria se os pedaços fossem iguais. Uma etapa de 5 dividida em 2,5 e 2,5 faz o ganho passar para $10/3$.

**A ordem não muda o tempo, neste modelo.** Muda onde a pilha aparece. Com a etapa lenta no começo, quase nada espera no meio. Com ela no fim, tudo o que foi feito antes fica parado à frente dela. Quando o que espera ocupa memória ou envelhece, essa diferença decide o desenho.

## Quando as cartas chegam aos poucos
O teorema supôs todos os itens prontos no começo. No dia a dia, eles chegam ao acaso, e o que a pessoa sente é o tempo de **uma** carta, com a espera incluída.

Paul Burke provou em 1956 um resultado que torna a conta possível. Se as chegadas são ao acaso, no modelo de Poisson, e o atendimento tem duração exponencial, as **saídas** da etapa têm, em equilíbrio, a mesma distribuição das chegadas [@burke1956]. A etapa seguinte recebe, portanto, um fluxo do mesmo tipo. Com espaço à vontade entre elas, cada etapa pode ser calculada sozinha, e os tempos médios se somam. Uma etapa que atende $\mu$ por minuto e recebe $\lambda$ leva em média $1/(\mu-\lambda)$ minutos por item, contando a fila, como mostra a aula [aula:little].

```python rodar
etapas = {"digitalizar": 50, "ler": 8, "revisar": 30}
print("chegam   digitalizar    ler  revisar    total (segundos)")
for chegam in (1, 4, 6, 7, 7.8):
    tempos = [60 / (atende - chegam) for atende in etapas.values()]
    linha = "".join(f"{t:9.1f}" for t in tempos)
    print(f"{chegam:6}{linha}{sum(tempos):9.1f}")
```

Uma carta sozinha levava 10,7 segundos. Com 7 por minuto, dentro da capacidade, ela leva mais de um minuto, e 94% desse tempo está na leitura. Com 7,8, são cinco minutos. A etapa mais lenta manda na vazão **e** na demora, e manda cada vez mais perto do limite.

Repare no que não funciona: acelerar a revisão de 30 para 60 por minuto, com 7 chegando, tira 1,5 segundo de 64. E no que funciona: levar a leitura de 8 para 10 tira 40.

As hipóteses são fortes. Tempos de máquina variam menos que o modelo supõe, e cartas chegam em caixas, e não ao acaso. O modelo serve para achar onde o tempo mora, e não para prometer um prazo.

## As hipóteses que a máquina desobedece
O teorema supõe quatro coisas, e vale a pena escrevê-las, porque cada defeito de desempenho é a queda de uma delas.

1. **Cada etapa tem o seu próprio recurso.** Três processos em um processador só não se sobrepõem.
2. **Passar adiante não custa.** Entre processos, cada travessia copia dados e pode trocar quem está no processador.
3. **O tempo por item é constante.** Uma carta com letra ruim leva mais.
4. **Nenhuma etapa precisa ver tudo antes de responder.** Ordenar precisa.

A quarta merece um nome. Um filtro é **bloqueante** quando não pode emitir nada antes do fim da entrada. O exemplo clássico é o comando `sort`: a menor linha pode ser a última a chegar [@vasilakis2021, p. 4]. Uma etapa dessas corta o fluxo em dois. O que vem depois só começa quando ela terminou de ler tudo, e o ganho da sobreposição some entre os dois lados.

## Uma sequência de verdade, na sua máquina
Aqui estão cinco etapas que respondem a uma pergunta do museu: qual linha aparece mais vezes na carta?

```shell rodar
printf 'a rua\no rio\na casa\no mar\na rua\n' > carta.txt
sort carta.txt | uniq -c | sort -rn | head -n 1 | xargs
```

Leia da esquerda para a direita. `sort` junta as linhas iguais. `uniq -c` troca cada grupo por uma linha com a contagem. O segundo `sort` ordena pela contagem, da maior para a menor. `head` fica com a primeira. `xargs`, no fim, tira os espaços que sobram. Ninguém escreveu um programa para achar a linha mais repetida.

Esse modo de resolver problemas tem uma cena famosa. Em 1986, a coluna de Jon Bentley na revista da ACM publicou um programa literário de Donald Knuth acompanhado de uma resenha de McIlroy [@bentley1986]. Greenberg, Kallas e Vasilakis citam a parte de McIlroy como exemplo marcante do poder do interpretador de comandos, e somam outro: mais de cem linhas de Java para uma análise de temperaturas viram quatro etapas e 48 caracteres, com desempenho comparável [@greenberg2021, p. 105]. Quem conta são pessoas que defendem a ferramenta. O programa de Java foi escrito como material de ensino de outro sistema, e não como o menor possível. Guarde a direção do exemplo, e não a razão entre os números.

Para ver o que passa em cada cano, ponha um **medidor** no meio, sem mudar nada em volta:

```shell rodar
printf 'Querida Ana\n   \nVolto em maio\n' > carta.txt
sed 's/^ *//; s/ *$//' carta.txt | tee entrou.txt \
  | grep -v '^$' | tee ficou.txt | cat -n | sed 's/^ *//' > saida.txt
for f in entrou ficou saida; do echo "$f: $(wc -l < $f.txt | xargs)"; done
cut -f1 saida.txt | xargs echo "numeros:"
```

`tee` é o voluntário corrigido da aula: copia o que passa e entrega adiante. O par **entrou 3, ficou 2** é a medida mais barata que uma sequência pode ter. Quando o segundo número cai sem explicação, você já sabe entre quais etapas procurar.

## Medir a vazão, e desconfiar da medida
O modelo manda fazer duas medidas: cada etapa sozinha, com a entrada pronta em arquivo, e depois a sequência. O roteiro abaixo é para leitura; ele não roda aqui, porque o resultado muda em cada computador.

```shell
time tr A-Z a-z < texto.txt > t1.txt
time gzip -c < t1.txt > t2.gz
time gzip -dc < t2.gz > /dev/null
time (tr A-Z a-z < texto.txt | gzip -c | gzip -dc > /dev/null)
```

Fizemos o teste no computador em que a aula foi escrita, com dez núcleos e um arquivo de 63 milhões de bytes, cinco repetições de cada comando. Sozinhas, as etapas levaram 1,92, 1,37 e 0,17 segundo, na mediana. O modelo prevê algo perto de 1,92 para a sequência. Ela levou **6,73**.

Minutos depois, repetimos os mesmos comandos. A primeira etapa sozinha levou 3,57 segundos, e a sequência inteira, **2,44**. O sistema informava, na hora da repetição, uma carga média de 49 tarefas para dez núcleos: outros programas disputavam a máquina.

Publicamos o fracasso porque ele ensina mais que um número bonito. A primeira hipótese do teorema, um recurso para cada etapa, estava violada. Medidas de relógio em máquina disputada não servem nem para confirmar nem para refutar o modelo. Para usar o roteiro com proveito:

- meça com a máquina quieta e anote a carga junto do resultado;
- repita ao menos cinco vezes e guarde a menor, a mediana e a maior;
- meça também o tempo de processador, que o comando `time` separa em `user` e `sys`;
- alterne a ordem das medidas, para o aquecimento do disco não favorecer sempre a última;
- só então compare com a etapa mais lenta.

Se, com a máquina quieta, a sequência ficar muito acima da etapa mais lenta, o custo está na travessia ou em um filtro bloqueante. Se ficar perto da soma, as etapas não estão se sobrepondo.

# linhas
## O que o sistema faz quando você escreve o sinal
A última linha da folha do museu diz que em toda etapa entra uma linha de texto e sai uma linha de texto. O cano do sistema operacional promete **menos** que isso, e a diferença explica muitos defeitos.

Ao ler a sequência, o interpretador cria um processo para cada etapa e um cano entre cada par de vizinhos. O cano é um trecho de memória do sistema com duas pontas. Uma leitura espera quando ele está vazio. Uma escrita espera quando ele está cheio. No Linux, a capacidade usual é de 65.536 bytes desde a versão 2.6.11, e o manual pede que nenhum programa conte com um valor específico [@pipe7]. Essa espera é uma contrapressão pronta: ninguém a programou, e ela impede que a etapa rápida encha a memória. A aula [aula:pressao] explica por que isso funciona e quando falha.

O cano leva uma **sequência de bytes**, sem fronteira entre mensagens [@pipe7]. Duas escritas podem chegar em uma leitura só, e uma escrita pode chegar em duas.

```python rodar
import os

le, escreve = os.pipe()
os.write(escreve, b"carta 1\ncar")
os.write(escreve, b"ta 2\n")
print("uma leitura trouxe:", os.read(le, 100))
os.close(escreve)
print("depois de fechar:", os.read(le, 100))
```

A palavra "carta" foi partida entre duas escritas e voltou inteira por sorte do momento. Quem lê precisa juntar bytes até encontrar o fim da linha. Esse acordo, "a unidade termina na quebra de linha", mora nos programas, e não no cano. Hohpe e Woolf mudam justamente isso ao trocar canos por canais de mensagem: a unidade passa a ser responsabilidade do meio.

A última saída, vazia, é o sinal de fim. O leitor só o recebe quando **todas** as pontas de escrita foram fechadas [@pipe7]. Um processo que herdou uma ponta e esqueceu de fechá-la faz a etapa seguinte esperar para sempre, com tudo parado e nenhum erro na tela.

## O aviso que corre na direção contrária
Se a etapa da frente já tem o que precisa, o que acontece com a de trás? O comando `yes` escreve a mesma palavra sem parar. `head -n 2` fica com duas linhas e sai.

```shell rodar
echo "chegou: $(yes carta | head -n 2 | xargs)"
yes carta | head -n 2 > /dev/null
echo "situacao de cada etapa: ${PIPESTATUS[*]}"
```

A produtora infinita terminou. Quando não sobra ninguém para ler, uma nova escrita provoca o sinal `SIGPIPE`, que por padrão encerra quem escreve [@pipe7]. O 141 é 128 mais 13, o número desse sinal.

Vasilakis e colegas observam que esse tratamento é incomum entre os erros do sistema, e que existe porque canos estão no centro do Unix [@vasilakis2021, p. 9]. Para a arquitetura, ele mostra que uma sequência tem **dois** fluxos: dados para a frente e desistência para trás. Em um pipeline com filas entre serviços, o segundo não vem de graça. Se a etapa final desiste de um pedido, as anteriores continuam gastando máquina com ele, a menos que você projete o cancelamento.

## Por que a pressa das máquinas não muda o resultado
Garlan e Shaw exigem que o resultado não dependa da ordem de execução. Gilles Kahn deu a esse requisito uma base matemática em 1974. Lemos a teoria dele por Edward Lee e Thomas Parks, que a apresentam com provas [@leeparks1995, p. 4-7].

O modelo tem três regras. Processos só conversam por canais de mão única, em que os itens saem na ordem em que entraram. Escrever nunca espera. Ler de um canal vazio **espera**, e um processo não pode perguntar se há algo ali.

Escreva $X\sqsubseteq Y$ quando a sequência $X$ é um começo de $Y$. Por exemplo, $[a,b]\sqsubseteq[a,b,c]$.

::: definicao Filtro monótono
Um filtro que transforma a sequência de entrada $X$ na sequência de saída $f(X)$ é monótono quando $X\sqsubseteq Y$ implica $f(X)\sqsubseteq f(Y)$. Em palavras: receber mais entrada pode acrescentar saída e nunca desmente a que já saiu.
:::

Tirar vazias é monótono. Numerar também. "Devolver a última linha recebida" não é, se o filtro responder antes do fim: com $[a]$ ele diz $a$, e com $[a,b]$ teria de desdizer.

::: teorema Uma sequência de filtros monótonos tem um só resultado
Sejam $f_1,\dots,f_k$ filtros monótonos ligados em linha, com canos que preservam a ordem. Suponha que todo item produzido seja lido em algum momento e que cada filtro emita tudo o que a entrada recebida permite. Então a saída final para a entrada $X$ é $f_k(\cdots f_1(X)\cdots)$, seja qual for a velocidade de cada etapa e o tamanho das porções lidas.
:::

::: demonstracao
Olhe uma etapa só; a conclusão se repete de $f_1$ a $f_k$, porque a saída completa de uma é a entrada completa da próxima.

A etapa $f$ recebe a entrada em porções. Depois da porção $m$, ela viu um começo $X_m$, com $X_1\sqsubseteq X_2\sqsubseteq\dots$, e já emitiu $f(X_m)$. Como $f$ é monótono, $f(X_m)\sqsubseteq f(X_{m+1})$. O que já saiu continua valendo, e a etapa só precisa acrescentar o que falta. Outra divisão em porções passa por outros começos, mas termina no mesmo $X$, porque todo item é lido e a entrada é finita. Quando $X_m=X$, a saída acumulada é $f(X)$. Nada na conta mencionou o relógio.
:::

A prova é nossa, para o caso em linha e com entrada finita. Kahn trata redes com vários canais, ciclos e sequências infinitas, em que é preciso uma condição mais forte, a continuidade [@leeparks1995, p. 5-6]. A tese de Parks parte do mesmo resultado, o de que a história dos canais não depende da ordem de execução, e lembra como perdê-lo: variáveis compartilhadas por fora dos canais [@parks1995, p. 3]. É a primeira proibição de Garlan e Shaw, agora com o motivo.

## Um conjunto de filtros é um filtro
Do teorema sai uma propriedade que muda o jeito de testar. Se $f$ e $g$ são monótonos, aplicar um depois do outro também é: de $X\sqsubseteq Y$ vem $f(X)\sqsubseteq f(Y)$, e daí $g(f(X))\sqsubseteq g(f(Y))$. A sequência inteira cabe em uma caixa só, vista de fora como mais um filtro.

Gregory Abowd, Robert Allen e David Garlan provaram uma versão geral disso em um modelo formal do estilo: para qualquer conjunto de filtros ligados existe um filtro único com o mesmo comportamento visível. Eles mostraram também condições que bastam para trocar canos infinitos por canos com limite [@abowd1995]. É o que permite desenhar uma sequência dentro de uma caixa de outra, sem abrir exceção no estilo.

Para quem testa, a consequência tem três níveis. Um filtro se testa com uma lista na entrada e uma lista na saída, sem rede e sem os vizinhos. Um par de vizinhos se testa com o **formato**: tudo o que o primeiro consegue produzir precisa ser aceito pelo segundo. E a sequência inteira se testa com poucos casos, porque o resto já foi coberto. A inversão mais cara é testar só a sequência inteira: cada falha manda você procurar em todas as etapas.

O modelo tem um limite que vale repetir. "Comportamento visível" é o que passa pelos canos. Um filtro que grava em um banco, consulta a hora ou chama outro serviço tem comportamento fora deles, e a caixa única já não o descreve.

## Onde a garantia acaba: juntar por ordem de chegada
Ponha duas máquinas para ler cartas e uma etapa que junta os resultados. O jeito mais natural é entregar o que chegar primeiro. Esse filtro pergunta "há algo aqui?" antes de ler, o que o modelo proíbe. O programa percorre **todas** as ordens de chegada possíveis de dois itens de cada lado.

```python rodar
def escolhas(a, b):
    n = len(a) + len(b)
    for bits in range(2**n):
        if bin(bits).count("1") == len(a):
            yield [bits >> k & 1 for k in range(n)]


def quem_chegou(a, b, ordem):
    a, b = list(a), list(b)
    return "".join((a if x else b).pop(0) for x in ordem)


def alternada(a, b, ordem):
    fila_a, fila_b, saida = [], [], ""
    a, b, vez = list(a), list(b), 0
    for x in ordem:
        (fila_a if x else fila_b).append((a if x else b).pop(0))
        while (fila_a, fila_b)[vez]:
            saida += (fila_a, fila_b)[vez].pop(0)
            vez = 1 - vez
    return saida


for nome, junta in [("quem chegou", quem_chegou), ("alternada", alternada)]:
    vistas = {junta("AB", "xy", o) for o in escolhas("AB", "xy")}
    print(nome, len(vistas), sorted(vistas))
```

A junção por chegada tem seis resultados para a mesma entrada. A alternada, que espera a vez de cada lado, tem um. O preço dela é visível: se uma das máquinas atrasa, a outra espera.

Lee e Parks aconselham não banir o não determinismo, e sim usá-lo só quando o problema pede [@leeparks1995, p. 7]. Um painel que mostra avisos de várias fontes **deve** mostrar o que chegou primeiro. Uma transcrição de cartas não. Um meio-termo comum é deixar a junção livre e levar o número original em cada item, para ordenar no fim. Foi o que Zuri e Joaquim decidiram.

## Que filtro pode ter cópias
Se a etapa lenta aceitar $c$ cópias, o tempo efetivo dela cai para cerca de $t/c$, e a vazão sobe até a próxima etapa mais lenta. A pergunta é quando a cópia preserva o resultado. Vasilakis e colegas classificaram os comandos do padrão POSIX e do GNU para responder a isso [@vasilakis2021, p. 4].

| Classe | O que guarda entre itens | Como paralelizar | Exemplo |
|---|---|---|---|
| Sem estado | Nada | Dividir a entrada e emendar as saídas em ordem | `grep`, `tr` |
| Pura e divisível | Um estado que se combina | Dividir e juntar com uma regra própria | `sort`, `wc` |
| Pura e indivisível | Um estado que depende de todo o passado | Só entre arquivos diferentes | `sha1sum` |
| Com efeito externo | Mexe em algo fora do fluxo | Não paralelizar sem outro controle | `env`, `cp` |

A última classe é a maior: 70,4% dos comandos do POSIX que eles analisaram [@vasilakis2021, p. 4]. Muitos desses nem leem uma entrada. O número não diz que sete em cada dez etapas da **sua** sequência são assim; diz que saber usar um comando em um cano ainda não diz se ele aceita cópias.

A etapa que elimina repetidas mostra o valor da classe do meio. Hohpe e Woolf avisam que ela não aceita cópias sem cuidado, porque precisa lembrar de tudo o que já viu [@hohpewoolf2003, p. 74]. O cuidado é repartir por chave: se toda carta de mesmo número vai sempre para a mesma cópia, cada cópia lembra só da sua parte, e nenhuma repetida escapa. É a divisão que os logs particionados fazem, com um limite: não há mais trabalhadores úteis que partições [@kleppmann2017, p. 448-449].

A segunda linha guarda uma armadilha. Ordenar duas metades e emendar parece funcionar.

```shell rodar
printf 'b 2\na 1\nd 4\nc 3\na 5\n' > tudo.txt
sed -n '1,3p' tudo.txt | sort > parte1; sed -n '4,5p' tudo.txt | sort > parte2
echo "uma etapa so: $(sort tudo.txt | xargs)"
echo "emendadas:    $(cat parte1 parte2 | xargs)"
echo "intercaladas: $(sort -m parte1 parte2 | xargs)"
```

As duas primeiras linhas diferem, e nenhum programa reclamou. Na avaliação do PaSh, espalhar cópias por um programa inteiro com uma ferramenta comum deu 3,2 vezes de ganho e **92% da saída diferente** da original [@vasilakis2021, p. 13]. Velocidade com resultado errado é um defeito mais rápido.

Handa e colegas transformaram essas regras em um modelo que leva em conta a ordem em que cada etapa lê as suas entradas, com prova de que as transformações preservam o resultado. Em 47 sequências, o ganho médio foi de 6,16 vezes, e de 2,26 sem uma das transformações [@handa2021, p. 2 e 22]. O alcance é limitado pela informação que alguém escreveu sobre cada comando: a prova parte dela.

Há mais uma boa notícia medida. Em 65 programas de áudio, vídeo e sinais escritos em uma linguagem própria para fluxos, só um quarto precisava de algum filtro com estado que obrigasse a execução em série [@thies2010, p. 2]. Eram programas escolhidos para um banco de testes, em um domínio favorável. Em sistemas de negócio, em que saldo e estoque dependem do que veio antes, espere menos.

## Duas regras para a ordem das etapas
**A primeira decide se a troca é permitida.** Escreva $\mathrm{map}\,f$ para a etapa que aplica $f$ a cada item e $\mathrm{filtra}\,p$ para a que deixa passar os itens em que $p$ é verdade.

::: teorema Quando transformar e filtrar trocam de lugar
Para toda sequência, filtrar com $p$ depois de aplicar $f$ é o mesmo que filtrar com a pergunta "$p(f(x))$ é verdade?" e depois aplicar $f$. Se $p(f(x))=p(x)$ para todo $x$, as duas etapas originais podem trocar de lugar.
:::

::: demonstracao
Olhe um item $x$ de cada vez, já que nenhuma das etapas guarda memória. No primeiro caso, sai $f(x)$ se $p(f(x))$, e nada se não. No segundo, $x$ passa se $p(f(x))$, e então vira $f(x)$. É a mesma saída para cada item, e as duas ordens mantêm a sequência. Se $p(f(x))=p(x)$, a pergunta nova é a antiga.
:::

A hipótese "nenhuma guarda memória" é onde o museu tropeça. Numerar guarda uma contagem. O número que um item recebe depende de quantos passaram antes, e filtrar muda exatamente isso. Regra prática: **uma etapa com contador, acumulado ou "anterior" fica presa ao lugar dela** até alguém provar o contrário.

**A segunda decide qual ordem é mais barata.** Suponha filtros que só deixam passar ou retêm, todos com troca permitida. O filtro $i$ custa $c_i$ por item e deixa passar uma fração $s_i<1$, sem que a passagem por um altere a fração do outro.

::: teorema A ordem mais barata para uma série de filtros [@hellerstein1993]
O custo médio por item é mínimo quando os filtros estão em ordem crescente de $c_i/(1-s_i)$.
:::

::: demonstracao
Tome dois vizinhos, $i$ antes de $j$, aos quais chega uma fração $q$ dos itens. O par custa $q(c_i+s_ic_j)$ nessa ordem e $q(c_j+s_jc_i)$ na outra. O que vem antes não muda, e o que vem depois recebe $q\,s_is_j$ nos dois casos. A primeira ordem é pelo menos tão boa quando $c_i+s_ic_j\le c_j+s_jc_i$, ou seja, $c_i(1-s_j)\le c_j(1-s_i)$, que é $c_i/(1-s_i)\le c_j/(1-s_j)$. Uma ordem fora do critério tem dois vizinhos invertidos; trocá-los não piora o custo. Repetindo a troca, chega-se à ordem crescente sem nunca piorar.
:::

Joseph Hellerstein e Michael Stonebraker usaram o resultado dentro de um banco de dados e o atribuem a um trabalho de W. E. Smith, de 1956, sobre sequência de tarefas em máquinas [@hellerstein1993, lema 1]. A prova acima é nossa, pelo argumento de troca. O programa confere todas as ordens de três filtros com números inventados.

```python rodar
from itertools import permutations

filtros = {"idioma": (1, 0.9), "data": (2, 0.5), "assinatura": (20, 0.1)}


def custo(ordem):
    chegam, total = 1.0, 0.0
    for nome in ordem:
        preco, passa = filtros[nome]
        total += chegam * preco
        chegam *= passa
    return total


for ordem in sorted(permutations(filtros), key=custo):
    print(f"{custo(ordem):6.2f}  {' > '.join(ordem)}")
nota = {n: c / (1 - s) for n, (c, s) in filtros.items()}
print({n: round(v, 1) for n, v in nota.items()})
```

A intuição "o mais barato primeiro" perde aqui: idioma custa 1 e quase não retém. A outra intuição, "o que mais retém primeiro", perde feio: a assinatura retém 90% e custa 20. O critério junta as duas. Ele também tem limite: se as frações dependem umas das outras, como idioma e país de origem, a conta por pares deixa de garantir o melhor.

## Quanto a variação rouba
Uma carta fácil leva pouco, uma difícil leva muito. Com tempos variáveis e pouco espaço entre as etapas, aparece uma perda que o teorema do tempo constante não via. A etapa de trás termina e não tem onde pousar o item: fica **bloqueada**. A da frente termina e não tem o que pegar: fica **sem trabalho**.

Gordon Hunt analisou esses casos em 1956, com atendimento de duração exponencial e espaço infinito, nulo ou limitado entre as estações [@hunt1956]. Lemos o resumo dele e fizemos a conta de um caso pequeno.

::: teorema Duas etapas iguais com espaço limitado
Duas etapas levam, em média, uma unidade de tempo por item, com duração exponencial. A primeira nunca fica sem trabalho, e cabem $b$ itens entre elas. Se a primeira segura o item pronto quando não há vaga, a vazão é $\dfrac{b+2}{b+3}$ itens por unidade de tempo.
:::

::: demonstracao
Conte os itens que já saíram do trabalho da primeira etapa e ainda não terminaram na segunda. O número vai de 0 a $b+2$: um na segunda etapa, $b$ no espaço e um preso na primeira. Ele sobe 1 quando a primeira termina, o que ocorre com taxa 1 enquanto ela não está presa. Desce 1 quando a segunda termina, com taxa 1 enquanto há itens. Subida e descida têm a mesma taxa, então, a longo prazo, os $b+3$ valores são igualmente frequentes. A segunda etapa só para no valor 0, que ocupa $1/(b+3)$ do tempo. No resto, ela entrega com taxa 1.
:::

```python rodar
import random


def ritmo(etapas, vagas, itens=6000):
    sorteio, lugares = random.Random(7), vagas + 2
    saiu = [[0.0] * lugares for _ in range(etapas)]
    for n in range(itens):
        pronto = 0.0
        for e in range(etapas):
            comeca = max(pronto, saiu[e][(n - 1) % lugares])
            pronto = comeca + sorteio.expovariate(1)
            if e < etapas - 1:
                vaga = saiu[e + 1][(n - vagas - 1) % lugares]
                pronto = max(pronto, vaga)
            saiu[e][n % lugares] = pronto
    return itens / pronto


print("vagas   2 etapas   conta   5 etapas")
for vagas in (0, 1, 4, 16):
    print(
        f"{vagas:5}{ritmo(2, vagas):10.2f}{(vagas + 2) / (vagas + 3):9.2f}{ritmo(5, vagas):10.2f}"
    )
```

```svg alt="Barras da vazão com 0, 1, 4 e 16 vagas. Duas etapas: 67, 75, 86 e 95 por cento. Cinco etapas: 49, 61, 77 e 92 por cento" legenda="Compare a altura com a linha tracejada, a capacidade de cada etapa. As primeiras vagas recuperam muito. A linha mais longa perde mais. Resultado da simulação acima."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">vazão, em % da capacidade</text><path d="M20 214H388" stroke="#a9b7c6" stroke-width="2"/><path d="M20 54H388" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="5 5"/><text x="388" y="48" font-size="15" fill="#94a3b8" text-anchor="end">100</text><rect x="30" y="106.8" width="32" height="107.2" fill="#6aaeff"/><text x="46" y="126.8" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">67</text><rect x="66" y="135.6" width="32" height="78.4" fill="#f472b6"/><text x="82" y="155.6" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">49</text><text x="64" y="234" font-size="15" fill="#e6edf3" text-anchor="middle">0</text><rect x="122" y="94.0" width="32" height="120.0" fill="#6aaeff"/><text x="138" y="114.0" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">75</text><rect x="158" y="116.39999999999999" width="32" height="97.60000000000001" fill="#f472b6"/><text x="174" y="136.39999999999998" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">61</text><text x="156" y="234" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="214" y="76.4" width="32" height="137.6" fill="#6aaeff"/><text x="230" y="96.4" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">86</text><rect x="250" y="90.8" width="32" height="123.2" fill="#f472b6"/><text x="266" y="110.8" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">77</text><text x="248" y="234" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><rect x="306" y="62.0" width="32" height="152.0" fill="#6aaeff"/><text x="322" y="82.0" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">95</text><rect x="342" y="66.79999999999998" width="32" height="147.20000000000002" fill="#f472b6"/><text x="358" y="86.79999999999998" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">92</text><text x="340" y="234" font-size="15" fill="#e6edf3" text-anchor="middle">16</text><text x="200" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">vagas entre as etapas</text><rect x="70" y="268" width="14" height="14" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="1.5"/><text x="90" y="281" font-size="15" fill="#e6edf3" text-anchor="start">2 etapas</text><rect x="220" y="268" width="14" height="14" rx="3" fill="#f472b6" stroke="#f472b6" stroke-width="1.5"/><text x="240" y="281" font-size="15" fill="#e6edf3" text-anchor="start">5 etapas</text></svg>
```

Sem espaço entre elas, duas etapas perfeitamente equilibradas perdem um terço da capacidade. Cinco perdem metade. Nenhuma está quebrada, e nenhuma é mais lenta que as outras. **Equilibrar os tempos médios não elimina o gargalo; ele passa a mudar de lugar a cada instante.**

Os primeiros lugares valem muito, e os últimos, pouco. De 0 para 1 vaga, a dupla ganha 8 pontos; de 4 para 16, ganha 9, com doze vagas. Onde pôr as vagas em uma linha longa virou uma área de pesquisa própria. Weiss, Schwarz e Stolletz revisaram os trabalhos sobre essa alocação, em geral motivados por fábricas de carros e de alimentos, e apontam falta de estudos com linhas realistas [@weiss2018].

Duração exponencial é uma variação grande. Com tempos mais regulares, a perda encolhe, até sumir no caso constante. Use a tabela como aviso, e não como previsão do seu sistema.

## Quanto custa atravessar
A segunda hipótese do teorema era passar adiante de graça. Suponha que cada item exija um trabalho $c$ e que cada **travessia** custe $h$, levando um lote de $B$ itens por vez. O custo por item é $c+h/B$. Em troca, o primeiro item do lote espera os outros $B-1$ chegarem.

```python rodar
def por_segundo(lote, travessia=20, trabalho=2):
    return 1_000_000 / (trabalho + travessia / lote)


print("lote   itens por segundo   espera para encher (ms)")
for lote in (1, 10, 100, 1000, 10_000):
    espera = (lote - 1) / 50_000 * 1000
    print(f"{lote:6}{por_segundo(lote):14,.0f}{espera:18.2f}")
```

Os tempos são inventados: 20 microssegundos por travessia, 2 por item, chegando 50 mil por segundo. O formato da curva é o que se repete em sistemas reais. O lote de 1 não acompanha a chegada. O de 100 resolve quase tudo. O de 10 mil ganha 10% a mais e faz o primeiro item esperar um quinto de segundo.

Peter Boncz, Marcin Zukowski e Niels Nes mediram essa curva em um banco de dados, onde cada operador puxa linhas do anterior. Passar uma linha por vez gastava quase todo o esforço na travessia. Guardar colunas inteiras entre operadores gastava memória demais. No teste deles, vetores de cerca de mil valores foram os melhores, e qualquer tamanho entre 128 e 8 mil funcionava bem, enquanto os vetores coubessem na memória rápida do processador [@boncz2005, p. 1 e 11]. Os autores construíram o sistema que avaliam, e a máquina é de 2005. O mecanismo, porém, é o da nossa conta.

Há outra saída: apagar o cano. Duas etapas sem estado podem ser fundidas em uma só na hora de instalar, desde que o código continue separado. O desenho tem três filtros, a execução tem um processo. O guia da Microsoft recomenda agrupar no mesmo processo os filtros que crescem juntos [@azurepipes]. **O número de filtros é uma decisão de quem lê o código. O número de processos é uma decisão de quem paga a máquina.** Conway já separava as duas em 1963.

# quebre
## Quatro anotações, e qual delas o sistema mostra
No museu, todas as etapas anotaram "tudo certo". No terminal, só uma anotação chega a quem chamou: a da última etapa. Durante décadas, os interpretadores ofereceram saídas próprias para isso. A edição de 2024 da norma POSIX descreve a opção `pipefail`: com ela ligada, o conjunto devolve a situação da etapa mais à direita que falhou, ou zero se todas deram certo [@posix2024, seção 2.9.2].

```shell rodar
set -o pipefail
cat nao-existe.txt 2> erro.txt | wc -l | xargs echo "linhas:"
echo "com pipefail: $?"
yes carta | head -n 1
echo "pipefail com head: $?"
```

```svg alt="Três etapas em sequência. A primeira falhou com situação 1, e as outras duas terminaram com 0. Sem a opção, o conjunto devolve 0. Com pipefail, devolve 1" legenda="Siga as duas linhas que saem das caixas: uma vem da última etapa, a outra vem da etapa que falhou. A opção muda o aviso, e não o conteúdo que já foi produzido."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><rect x="14" y="20" width="108" height="58" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="68" y="44" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">ler</text><text x="68" y="66" font-size="15" fill="#fb8b8b" text-anchor="middle">falhou: 1</text><path d="M124 49h14" stroke="#a9bdd3" stroke-width="2.5"/><path d="M142 49l-8 -5v10z" fill="#a9bdd3"/><rect x="144" y="20" width="108" height="58" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="198" y="44" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">contar</text><text x="198" y="66" font-size="15" fill="#34d399" text-anchor="middle">certo: 0</text><path d="M254 49h14" stroke="#a9bdd3" stroke-width="2.5"/><path d="M272 49l-8 -5v10z" fill="#a9bdd3"/><rect x="274" y="20" width="108" height="58" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="328" y="44" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">mostrar</text><text x="328" y="66" font-size="15" fill="#34d399" text-anchor="middle">certo: 0</text><path d="M328 80V112H262" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M254 112l10 -6v12z" fill="#34d399"/><text x="34" y="118" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">sem a opção: devolve 0</text><path d="M34 80V96" stroke="none"/><path d="M68 80V96H20V152" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M20 160l-6 -10h12z" fill="#fb8b8b"/><text x="14" y="182" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">com pipefail: devolve 1</text><text x="14" y="214" font-size="15" fill="#e6edf3" text-anchor="start">nos dois casos, o arquivo final diz</text><text x="14" y="236" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">“linhas: 0”</text></svg>
```

A opção pega o erro que escapava. E cria outro: na segunda sequência nada deu errado. `head` leu o que queria e saiu, `yes` recebeu o aviso de desistência, e o conjunto passou a constar como falha 141. Ligar `pipefail` em todos os scripts antigos, sem olhar, troca silêncio por alarme falso.

A saída de projeto é perguntar a cada etapa duas coisas, e não uma: **você terminou bem?** e **quantos itens entraram e saíram?** A primeira pega a queda. A segunda pega o filtro que bebeu o fluxo e disse que estava tudo certo, caso em que nenhuma situação de saída ajuda.

## O aviso que virou dado
Os canos criaram um problema que levou anos para ser resolvido. McIlroy conta que, no começo, todos os programas escreviam os avisos de erro na saída padrão. Em um arquivo, isso incomodava. Entregue a outro processo que não esperava, ficou intolerável. O grupo conviveu com o defeito até a sexta edição, por não querer estragar o modelo de uma entrada e uma saída. Depois dela, Ritchie criou um terceiro caminho, a saída de erros [@mcilroy1987, p. 9 do PDF].

Nem assim acabou. Com várias etapas rodando juntas, um aviso sem assinatura não diz de onde veio, e os programas tiveram de aprender a se identificar.

A história descreve um pipeline moderno. Uma etapa que devolve "não encontrado" no campo do nome, ou uma página de erro no lugar do arquivo, faz o mesmo que aqueles programas. Mantenha **três** saídas separadas em cada filtro: o que segue adiante, o que foi recusado com o motivo, e os avisos para quem opera. O que foi recusado é assunto da aula [aula:dlq].

## O formato comum é o contrato que ninguém assinou
Texto foi uma escolha fértil. Qualquer programa lê texto. Garlan e Shaw apontam o custo: o formato vira o menor denominador comum, e cada filtro gasta trabalho para interpretar e montar de novo os dados [@garlanshaw1994, p. 8]. O custo maior é outro: cada etapa interpreta **do seu jeito**.

```shell rodar
printf 'Ana,Recife,12\n"Souza, Rita",Belem,30\n' > pessoas.csv
echo "cortando na virgula:"
cut -d, -f2 pessoas.csv
echo "com leitor de CSV:"
python3 -c 'import csv; [print(r[1]) for r in csv.reader(open("pessoas.csv"))]'
```

A etapa que corta na vírgula acertou a cidade de Ana e deu a Rita a cidade " Rita"". Tudo terminou bem, duas linhas entraram, duas saíram. A contagem por etapa não pega este erro. É preciso uma regra sobre o **conteúdo**: a cidade está na lista de cidades?

Há medida de quanto isso pesa. Harald Foidl e colegas partiram de 600 relatos de 11 projetos no GitHub e analisaram à mão 100 problemas ligados a dados em pipelines. A causa mais comum foi o tipo do dado, com 33%. Símbolos e caracteres responderam por 17%. A etapa em que mais problemas apareceram foi a de limpeza, com 35% [@foidl2024, p. 3 e 23 do manuscrito]. Os autores notam que o tipo errado às vezes só apaga informação, sem erro nenhum.

Leia os números com o cuidado que o desenho pede. São projetos abertos, em sua maioria bibliotecas, e problemas que alguém percebeu e relatou. Os silenciosos, por definição, ficaram de fora.

Yiwen Dong e colegas olharam para outro lado, com mais de um milhão de scripts Bash públicos e análise automática. Os problemas mais comuns envolviam aspas, gestão de recursos, opções de comando, permissões e tratamento de erro, e scripts maiores tendiam a ter mais deles [@dong2023]. Só lemos o resumo. Ele fala de alertas de uma ferramenta, e não de falhas em produção.

O remédio do estilo tem nome desde 1994: cano com tipo. Combine por escrito os campos, os tipos, o que fazer com o inválido e quem avisa quem antes de mudar. A aula [aula:contrato] mostra como testar isso.

## Um osciloscópio que quase coube no estilo
O melhor caso documentado de pipe-and-filter fora do Unix é um aparelho. A Tektronix queria uma arquitetura reutilizável para osciloscópios, que medem sinais elétricos e os mostram na tela. O trabalho juntou várias divisões e o laboratório de pesquisa da empresa, por três anos. Garlan e Shaw contam as quatro tentativas [@garlanshaw1994, p. 22-26].

**Primeira tentativa, objetos.** Os tipos de dados ficaram claros, e ninguém sabia dizer onde cada função deveria morar.

**Segunda, camadas.** A separação parecia lógica, mas quem usa o aparelho mexe em todas as camadas: escolhe a atenuação do sinal lá embaixo e a escala da tela lá em cima.

**Terceira, filtros.** O sinal vira onda, a onda vira traço, o traço vai para a tela. O desenho batia com o jeito de pensar de quem projeta esses circuitos. Faltava dizer por onde a pessoa mexe, já que uma sequência só tem gente nas pontas.

**Quarta, filtros com botões.** Cada filtro ganhou uma segunda interface, só para ajustes. Os dados continuaram correndo em linha, e os parâmetros entram pelo lado.

E então o desempenho falhou. Uma onda ocupa muita memória, e copiá-la em cada etapa era inviável. Os filtros tinham velocidades muito diferentes, e não fazia sentido um esperar pelo outro. A equipe criou canos de várias "cores": uns passavam os dados sem copiar, outros deixavam um filtro lento **ignorar** o que chegasse enquanto estava ocupado [@garlanshaw1994, p. 25].

Os autores concluem que o estilo puro quase sempre precisa ser adaptado ao domínio. Vale notar o que se pagou. Um cano que passa dados sem copiar volta a compartilhar memória. Um cano que pula itens faz o resultado depender da velocidade, e lá se vai o teorema do resultado único. Em uma tela que se redesenha sozinha, perder um quadro não importa. Em cartas de um museu, importa.

::: debate O caso prova que o estilo funciona?
Ele mostra que uma empresa experiente precisou de quatro tentativas, e que a versão final é uma mistura. O relato diz que ela serviu de base para a geração seguinte de aparelhos [@garlanshaw1994, p. 22-23]. Quem conta são os autores do catálogo de estilos. Não há grupo de comparação nem número de custo publicado ali. O valor do caso está nas razões de cada recusa, e não em uma prova de superioridade.
:::

## Cinquenta etapas no lugar de cinco
Há um caso em que o medo do desempenho foi medido. Um compilador é a sequência clássica: texto, símbolos, árvore, código. Poucas etapas grandes parecem mais rápidas, porque cada passagem percorre o programa inteiro de novo.

Andrew Keep e Kent Dybvig trocaram a parte final de um compilador comercial de Scheme. O original tinha dez passagens; as cinco últimas viraram cerca de cinquenta, cada uma com uma tarefa só. Entre elas circulam linguagens intermediárias com gramática declarada, e a ferramenta confere se o que uma etapa produz é válido para a seguinte [@keep2013, p. 1-2]. É um cano com tipo levado a sério.

O compilador novo ficou, em média, bem abaixo do dobro do tempo do antigo. O código que ele gera ficou de 15% a 27% mais rápido, por causa de um algoritmo melhor e mais lento em uma das etapas e de otimizações revistas [@keep2013, p. 1]. O texto lido é a versão preliminar publicada por um dos autores.

Três cuidados. Quem mede é quem construiu. O ganho do código gerado vem das otimizações, e não da divisão em etapas; a divisão, dizem eles, ajudou a escrever e ajudará a manter, e isso é relato, sem medida. E as cinquenta etapas rodam **em um processo só**, com os dados na memória. O caso apoia filtros pequenos. Não diz nada a favor de cinquenta serviços.

## Peças boas que não se encaixam
O próprio Garlan viveu o lado ruim da promessa de reúso. Com Robert Allen e John Ockerbloom, ele montou um ambiente de projeto a partir de peças prontas, um banco de objetos, um kit de interface, um sistema de mensagens. As dificuldades não vieram de linguagem nem de formato. Vieram de **suposições** que cada peça fazia sobre o resto: quem manda no laço principal, que forma têm os dados, que infraestrutura existe ao redor. Três das peças traziam, cada uma, o seu próprio laço de eventos, incompatível com os outros. Foi preciso desmontar um deles por engenharia reversa [@garlan1995, p. 4-5 do PDF].

Compare com o cano. Um filtro do Unix faz pouquíssimas suposições: há uma entrada, há uma saída, o fim é um sinal. É por isso que peças de autores que nunca se falaram se encaixam. Quando você acrescenta ao seu filtro "só roda dentro deste motor" ou "precisa deste serviço de configuração", cada acréscimo é uma suposição nova, e o reúso cai na mesma medida. A comparação é da aula; o artigo não trata do Unix como contraste.

## Quando a linha quebra no meio
Um cano do sistema não guarda nada depois que os processos morrem. Se a etapa 3 cai na carta 700, a sequência recomeça da carta 1. Para textos pequenos, isso é uma virtude: nada a limpar, nada a retomar. Para dias de trabalho, não serve.

Lucas Machado Alf, em dissertação na PUCRS, construiu uma biblioteca em C++ que dá recuperação a sequências de etapas distribuídas, com fotos periódicas do estado. Os testes dele mostram os dois lados da frequência. Com uma etapa que guarda 100 MB, tirar foto a cada 15 segundos custou 8,17% da vazão, sem falha nenhuma. Em outro teste, com falhas provocadas, fotografar a cada 60 segundos não ajudou: a queda chegava antes de a foto terminar, e tudo recomeçava do zero [@alf2025, p. 81 e 83-84]. São experimentos do próprio autor, com programas pequenos e quedas simuladas.

A regra que se tira é de projeto: **o intervalo entre fotos tem de ser menor que o tempo entre falhas, com folga para a foto terminar**. E, ao voltar da foto, os itens depois dela passam de novo. Cada filtro com efeito externo, como gravar, cobrar ou enviar, precisa reconhecer a repetição. É o assunto das aulas [aula:idem] e [aula:exatofluxo]. O guia da Microsoft traz o caso de bolso: aplicar a marca d'água duas vezes na mesma imagem [@azurepipes].

## Onde o estilo não cabe
**Quando há volta.** Leonardo Gibrowski Faé, também na PUCRS, criou uma linguagem em Rust para escrever sequências em linha reta e rodá-las em vários núcleos, em várias máquinas ou em placa de vídeo. Dois dos sete programas de teste tinham um ciclo: repetiam a sequência inteira muitas vezes. A conclusão dele põe esses casos como a principal limitação do trabalho [@fae2025, p. 78 e 93]. O estilo serve ao que anda para a frente.

**Quando a pessoa está no meio.** Edição, conversa e busca com resposta imediata pedem ida e volta. O osciloscópio precisou de uma segunda interface por isso.

**Quando duas etapas têm de valer juntas.** O próprio guia da Microsoft desaconselha o padrão quando é preciso uma transação única entre filtros [@azurepipes].

**Quando todos precisam do mesmo retrato.** Garlan e Shaw lembram que, nos compiladores, sempre houve uma tabela de símbolos fora do fluxo, lida e escrita por várias fases. O desenho em linha reta era um retrato incompleto [@garlanshaw1994, p. 26]. Se três etapas suas consultam o mesmo cadastro que muda durante o dia, a sua linha também tem uma tabela lateral. Desenhe-a, e diga de que horário é o cadastro que cada etapa lê.

## A tentação de um processo por caixa
Matt Welsh, David Culler e Eric Brewer levaram a ideia a servidores de internet em 2001. Cada pedido atravessa etapas ligadas por filas visíveis, e cada etapa tem um controle próprio de quantas tarefas trata por vez [@welsh2001]. O ganho que eles destacam é poder ver **qual** etapa está saturada. Em um servidor comum, só se sabe que as threads acabaram [@welsh2001, p. 3 do PDF].

A visibilidade é real, e pode ser obtida sem separar processos: um contador e um cronômetro em cada fronteira já mostram a etapa lenta. Antes de transformar cada caixa em um serviço, compare o que se ganha com o que a travessia custa. Com os números da seção anterior, uma travessia de rede de 500 microssegundos para um trabalho de 2 exige lotes de centenas de itens para não dominar a conta.

## Quando separar em processos, e quando juntar
Reunindo as contas e os casos, a decisão cabe em cinco perguntas. A tabela é da aula.

| Pergunta | Se sim, separe | Se não, junte |
|---|---|---|
| As etapas pedem máquinas diferentes? | A cara fica só com quem precisa dela | Dividir a mesma máquina custa menos |
| Uma etapa cai e as outras devem seguir? | Com um lugar durável entre elas | A queda conjunta é mais fácil de entender |
| Equipes diferentes mudam cada etapa? | O contrato vira a fronteira entre elas | Uma equipe muda as duas de uma vez |
| Outro sistema vai usar uma etapa sozinha? | Ela já é um produto | Evite adivinhar o reúso |
| O trabalho por item é bem maior que a travessia? | O custo some | A travessia domina a conta |

Uma resposta "sim" não obriga a separar tudo. Ela aponta **uma** fronteira. O erro comum é responder à primeira pergunta e abrir quatro.

## O estilo aplicado a gente
A aula põe pessoas em etapas, e a metáfora merece desconfiança. Dividir o trabalho para que cada pessoa conheça só a sua parte acelera o treino de quem chega. Também cria gente que não sabe para que serve o que faz, prende alguém à tarefa mais repetitiva e deixa a etapa lenta exposta, com nome e sobrenome.

As contas desta aula valem para máquinas, e três delas mudam quando a etapa é uma pessoa. O tempo dela varia mais e varia com o cansaço. Uma pilha crescente à frente de uma máquina é um dado; à frente de uma pessoa, é pressão. E uma pessoa que conhece duas etapas pode ir para onde a pilha está, o que nenhum filtro faz.

O que há de medido é sobre o cano entre pessoas. Em nove hospitais, um roteiro para a passagem de plantão, acompanhado de treino e observação, veio com 23% menos erros médicos em 10.740 internações, e a duração da passagem oral quase não mudou [@starmer2014]. Uma dissertação da USP testou o mesmo roteiro em uma enfermaria de pediatria no Brasil e registrou mais informações relevantes transmitidas [@soares2022]. Lemos os dois pelos resumos. São comparações de antes e depois, sem grupo sorteado, e o treino veio junto com o roteiro. Ainda assim, a direção combina com a aula: vale mais cuidar do **formato da entrega** do que apressar quem entrega. A aula [aula:interacao] volta a esse estudo.

O resto desta seção é argumento da aula. A consequência prática é curta: meça a etapa, e não quem está nela; ensine pelo menos duas etapas a cada pessoa; e deixe claro para todas o que acontece com a carta no fim.

## Quando segurar a fila faz alguém parecer parado
A seção anterior disse que uma pilha, à frente de uma pessoa, é pressão. Falta olhar para quem está atrás da pilha. A cena é inventada, em um estúdio de dublagem.

Um episódio passa por quatro etapas: tradução, adaptação da fala ao movimento da boca, gravação e mixagem. Benício adapta 620 falas por dia. Noêmia, que dirige a gravação, consegue 400. Os dois são bons no que fazem.

Benício recebe R\$ 0,50 por fala acima de 400. São R\$ 110 por dia. Noêmia recebe perguntas sobre o atraso.

Em uma máquina, esta aula já mostrou o remédio: um limite entre as etapas, que faz a de trás esperar. Veja o que ele faz em dez dias, com espaço para 800 falas entre os dois.

```python rodar
def dez_dias(limite):
    pilha = gravadas = nao_feitas = 0
    for dia in range(10):
        cabe = limite - pilha + 400
        entrou = min(620, cabe)
        nao_feitas += 620 - entrou
        pilha += entrou - 400
        gravadas += 400
    return pilha, gravadas, nao_feitas


for nome, limite in [("sem limite", 10**9), ("limite de 800", 800)]:
    pilha, gravadas, nao_feitas = dez_dias(limite)
    print(f"{nome:<14} gravadas {gravadas}  pilha {pilha}  não adaptadas {nao_feitas}")
```

As falas gravadas são as mesmas. A pilha cai de 2.200 para 800. E aparece um número novo: 1.400 falas que Benício poderia ter adaptado e não adaptou. **O limite não criou essa folga. Ele a tirou da pilha e a pôs em cima de uma pessoa.**

### Por que a pilha era confortável
A pilha escondia a diferença entre os dois, e isso servia a quase todos. Benício tinha o bônus. A produtora executiva, Rosane, via "adaptação 55% acima da meta" no painel e mostrava ao cliente. Só Noêmia perdia, e a reclamação dela soava como desculpa.

O conforto acabou quando o cliente trocou o nome de uma personagem. Das falas na pilha, 900 precisaram ser refeitas. Benício refez, sem receber por elas, e ficou furioso com razão: ele tinha feito exatamente o que lhe pagavam para fazer.

### A fábrica que testou isso com gente
Kenneth Doerr e colegas examinaram uma linha de produção manual com duas formas de passar o trabalho. Na que **empurra**, cada pessoa trabalha no próprio ritmo e passa adiante. Na que **puxa**, só passa quando a etapa seguinte precisa. Cruzaram isso com metas: nenhuma, individual ou do grupo. Puxar com meta do grupo produziu cerca de 25% mais do que empurrar sem meta [@doerr1996].

Antes de copiar, leia o que veio junto. As metas estavam misturadas com dinheiro e com retorno sobre o resultado, e o número compara dois pacotes inteiros. Não dá para dizer que o limite, sozinho, vale 25%. Lemos o resumo. O que ele permite dizer é que a forma de passar o trabalho e a forma de pagar foram pensadas **juntas**. No estúdio, alguém ia mudar a primeira e esquecer a segunda.

### Três combinados, nenhum de graça
**Pôr o limite e manter o bônus.** Benício perde R\$ 110 por dia por uma decisão que não tomou, e vai descobrir um jeito de contornar o limite.

**Manter tudo e cobrar Noêmia.** Ela pode gravar mais depressa. O ouvido do público nota antes do painel.

**Pôr o limite e pagar por episódio pronto, aos quatro.** É o pacote mais parecido com o do estudo. Benício deixa de depender só de si, e isso pesa para quem é rápido. Na primeira semana ele disse: "agora ganho conforme a pressa dos outros".

Ficaram com o terceiro, com duas garantias: nos três primeiros meses, ninguém receberia menos do que a própria média anterior, e o tempo livre de Benício não seria preenchido às pressas. Metade dele foi para dentro do estúdio de gravação, ajustando falas que a atriz não conseguia encaixar. A gravação subiu para 450 por dia. A outra metade ficou vazia de propósito, e foi essa a parte mais difícil de explicar a Rosane.

Três meses de garantia custaram dinheiro, e o painel dela perdeu o número mais bonito.

::: exercicio Explique a pessoa parada
Uma cozinha de marmitas pôs um limite de 60 pratos entre a montagem e a embalagem. Agora Dário, da montagem, para vinte minutos por turno. O dono passa e pergunta: "estou pagando para ele olhar?". Escreva a resposta, em até cinco frases, com Dário ouvindo.
:::
::: solucao
Uma versão: "Dário para porque o limite está funcionando: a embalagem fecha 60 pratos por vez, e o que ele montasse a mais esfriaria na bancada. A parada mostra que a embalagem é o ponto que segura o turno. Saem os mesmos pratos de antes, e ontem não jogamos nenhum fora. Combinei com ele que parte desse tempo vai para aprender a seladora, e o resto fica livre para quando chegar um pedido grande. Se o senhor quer mais pratos por turno, a conversa é sobre uma segunda seladora."

**Correção, de 0 a 5.** Atribui a parada ao desenho, e não à pessoa (1). Aponta a etapa que limita, sem acusar quem está nela (1). Mostra o resultado do conjunto (1). Diz o que se faz com o tempo, sem inventar ocupação (1). Aponta a decisão que cabe ao dono (1).
:::

**Um degrau acima.** Uma principal, antes de propor um limite entre equipes, pergunta como cada uma é paga e avaliada, porque o limite vai aparecer lá. Uma diretora faz a pergunta de Rosane a si mesma. Se ela só elogia painel cheio, ninguém vai lhe mostrar uma folga, e as pilhas voltarão com outro nome.

# agora
## Exercícios com solução

::: exercicio Aquecimento: a conta do museu com fila
As etapas fazem 50, 8 e 30 páginas por minuto. Chegam 240 páginas de uma vez, e há espaço à vontade entre as etapas. Em quanto tempo sai a última? Quantas páginas estão esperando a leitura no momento em que a digitalização termina?
:::

::: solucao
Em segundos por página: 1,2, 7,5 e 2. A soma é 10,7, e o maior é 7,5. O tempo total é $10{,}7+239\times7{,}5=1.803{,}2$ segundos, pouco mais de 30 minutos.

A digitalização termina em $240\times1{,}2=288$ segundos. A leitura começou em 1,2 segundo, e até ali terminou $\lfloor286{,}8/7{,}5\rfloor=38$ páginas, com mais uma em trabalho. Esperam $240-39=201$ páginas. A digitalização acabou em 5 minutos, e a mesa dela parece livre por mais 25. Quem olha só essa mesa conclui que o museu está adiantado.
:::

::: exercicio Dividir a etapa certa
A leitura de 7,5 segundos pode ser partida em duas etapas de 3,75, ou ganhar uma segunda máquina igual. As duas opções custam o mesmo. Qual rende mais? O que muda para uma carta sozinha e para a ordem das cartas?
:::

::: solucao
As duas dobram a capacidade da leitura para 16 por minuto. A etapa mais lenta continua sendo ela, com 3,75 segundos por página. A vazão é a mesma.

Para uma carta sozinha, nada melhora: $3{,}75+3{,}75$ é o mesmo 7,5 de antes, e a segunda máquina não ajuda quem está só.

A ordem é a diferença. Em duas etapas, as páginas saem na sequência em que entraram. Com duas máquinas lado a lado, uma página difícil é ultrapassada pela seguinte. É preciso levar o número original e reordenar, o que exige guardar as adiantadas. Há também a queda: se uma das máquinas quebra, a outra segue com metade do ritmo; se uma das duas etapas quebra, tudo para. A escolha depende de o museu temer mais a desordem ou a parada.
:::

::: exercicio Demonstração: a ordem crescente de uma etapa bloqueante
Um filtro lê tudo antes de emitir, em $a$ segundos por item na leitura e $e$ por item na emissão. Antes dele há uma etapa de $t$ segundos por item, e depois outra de $u$. Todas têm espaço à vontade. Mostre que o tempo total para $n$ itens, com $n$ grande, é próximo de $n\,[\max(t,a)+\max(e,u)]$, e compare com a mesma sequência sem bloqueio.
:::

::: solucao
Até o último item ser lido, só as duas primeiras partes trabalham. Pelo teorema do tempo total, isso leva $t+a+(n-1)\max(t,a)$. A emissão não pode começar antes. A partir dali, são duas etapas, com $e+u+(n-1)\max(e,u)$. Somando e desprezando o que não cresce com $n$, vem $n\,[\max(t,a)+\max(e,u)]$.

Sem bloqueio, a etapa do meio gastaria $a+e$ por item, e o total seria próximo de $n\max(t,a+e,u)$. Como $\max(t,a)+\max(e,u)$ é pelo menos cada um dos três, o bloqueio nunca ajuda. Com $t=a=e=u=1$ são $2n$ nos dois casos. Com $t=u=4$ e $a=e=1$, são $8n$ contra $4n$: o bloqueio dobra o tempo sem que a etapa bloqueante seja a mais lenta.
:::

::: exercicio Monótono ou não
Para cada filtro, diga se ele é monótono e se aceita cópias: (a) somar tudo e escrever o total no fim; (b) escrever a soma parcial a cada item; (c) tirar linhas repetidas, mantendo a primeira; (d) escrever as linhas que aparecem uma única vez, assim que chegam.
:::

::: solucao
**(a)** Se a saída só existe no fim, com uma marca de fim na entrada, é monótono: antes da marca não sai nada, e depois dela nada muda. Aceita cópias, porque somas parciais se somam.

**(b)** É monótono: cada item novo acrescenta um número, e os anteriores ficam. Não aceita cópias pela emenda das saídas, porque cada número depende de todo o passado. É possível em duas passadas, somando o total das partes anteriores a cada parte.

**(c)** É monótono. A primeira ocorrência já saiu, e as seguintes são ignoradas. Aceita cópias com uma regra de junção: tirar repetidas de novo entre as partes, na ordem.

**(d)** Não é. Com $[a]$ ele escreveria $a$, e com $[a,a]$ não deveria ter escrito. Só fica correto se esperar o fim. Um filtro assim em um fluxo sem fim precisa de um prazo, e aceita errar depois dele.
:::

::: exercicio Prometer um prazo
As etapas atendem 50, 8 e 30 páginas por minuto, e a chegada é ao acaso. A direção quer uma demora média de até 30 segundos por página. Qual é a maior chegada que cabe na promessa? E se a leitura passar a 12 por minuto?
:::

::: solucao
Use a soma $60/(50-\lambda)+60/(8-\lambda)+60/(30-\lambda)\le30$. Com $\lambda=5{,}6$ dá $1{,}4+25{,}0+2{,}5=28{,}8$; com $5{,}8$, $1{,}4+27{,}3+2{,}5=31{,}1$. O limite fica perto de **5,7 por minuto**, 71% da capacidade da leitura. Com a leitura em 12, o mesmo cálculo dá cerca de 9,6. A capacidade subiu 50%, e o que se pode prometer subiu quase 70%.

É a média. Quem cobra um prazo quer saber quantas páginas passam dele, e isso pede a distribuição, assunto da aula [aula:cauda].
:::

::: exercicio Achar o defeito pelo placar
Uma sequência com quatro etapas registra, em um dia: receber 10.000 e entregar 10.000; validar 10.000 e entregar 9.200; enriquecer 9.200 e entregar 9.350; gravar 9.350. Todas terminaram com sucesso. Que perguntas você faz, em ordem?
:::

::: solucao
Primeiro, o **enriquecer** entregou mais do que recebeu. Uma etapa que junta cada item a um cadastro deveria entregar no máximo um por um. As 150 a mais sugerem chaves repetidas no cadastro. Isso é provável duplicação de efeito, e já foi gravado: é a pergunta urgente.

Depois, as 800 recusas do **validar**. Foram para algum lugar, com o motivo? 8% é o normal deste dia da semana? Sem histórico, o número não diz se houve problema.

Por fim, o que o placar não vê: itens que passaram com conteúdo errado. A soma de um campo de valor na entrada e na saída, com as recusas descontadas, é a segunda medida a pedir. Contagem confere presença; soma confere conteúdo, em parte.
:::

::: exercicio Nível de qualificação: o arquivo público e as duas propostas
Um arquivo público fictício vai transcrever 2 milhões de páginas. Há quatro etapas: digitalizar, corrigir a imagem, ler a letra com um modelo e publicar. Números inventados, por página: 1, 0,5, 6 e 0,2 segundo.

A proposta A é um programa único, com as quatro etapas ligadas na memória, em 12 máquinas iguais, cada uma com um pedaço do acervo. A proposta B é um serviço por etapa, com filas entre eles, e 10 máquinas para a leitura e 2 para o resto. A equipe tem três pessoas. A direção quer poder trocar o modelo de leitura duas vezes por ano. O escâner é um só, e o material digitalizado não pode ser perdido, porque algumas páginas se desfazem ao toque.

Escolha, justifique com contas e diga que fato faria você mudar de ideia.
:::

::: solucao
**Tempo.** O escâner é comum às duas propostas: 2 milhões de páginas a 1 segundo são 23,1 dias sem parar. Ele é o teto. Na proposta A, cada máquina gasta 6,7 segundos por página nas outras etapas se fizer uma de cada vez; com 12, são 0,56 segundo por página no conjunto. Na B, a leitura com 10 máquinas dá 0,6, e as outras duas máquinas dão conta de 0,7 segundo de trabalho por página em 0,35. As duas acompanham o escâner, com folga de cerca de 40%. **O desempenho não decide.**

**Perda.** O ponto irreversível está entre o escâner e o resto. A imagem original precisa ser gravada em lugar durável, com cópia conferida, **antes** de a página voltar para a caixa. Isso vale para A e para B, e nenhuma das duas propostas disse. É a parte mais importante da resposta.

**Troca do modelo.** Trocar o modelo pede reler imagens já digitalizadas. Com os originais guardados, qualquer desenho permite. Reler tudo custa $2\times10^6\times6/10=1{,}2$ milhão de segundos em 10 máquinas, 13,9 dias. O contrato que importa é o formato da imagem corrigida e o da transcrição, com a versão do modelo escrita em cada página.

**Uma resposta defensável.** Dois programas, e não um nem quatro. O primeiro digitaliza, grava e confere. O segundo corrige, lê e publica, com as três etapas ligadas na memória e várias cópias, cada uma pegando páginas ainda sem transcrição daquela versão. Há uma só fronteira durável, no lugar em que perder seria definitivo. Três pessoas operam isso.

**Quando B ganha.** Se a leitura precisar de máquinas com placa de vídeo, muito mais caras, misturar etapas nelas é desperdício. Ou se outra instituição passar a usar só a leitura.

**Como corrigir.** Contas do teto e das duas propostas: 3 pontos. Achar a fronteira que não pode perder: 3. Tratar a releitura e a versão: 2. Dizer o que mudaria a escolha: 2. Quem escolher B com esses cuidados e uma conta de operação para três pessoas também recebe nota máxima.
:::

## Uma ficha para segunda-feira
Escolha uma sequência que já existe no seu trabalho. Preencha uma linha por etapa.

| Pergunta | Exemplo do museu, etapa "tirar vazias" |
|---|---|
| Qual é a unidade que entra? | Uma linha de texto, terminada por quebra |
| O que sai, e pode sair menos? | A mesma linha; sim, as vazias ficam |
| Guarda algo entre um item e outro? | Não |
| Precisa ver tudo antes de responder? | Não |
| Tempo por item, e o pior caso visto | Medir em um dia comum e em um dia cheio |
| Quantos entraram e saíram ontem? | 3 e 2 |
| Se rodar duas vezes, o que acontece? | Nada muda |
| Quem precisa saber se o formato mudar? | A etapa de numerar e a revisão |

Três respostas em branco já dizem por onde começar. Se a pergunta sobre rodar duas vezes assusta alguém, comece por ela.

## Um registro de decisão preenchido
O modelo abaixo usa o caso do museu. Copie a forma, e troque o conteúdo.

- **Decisão.** Três filtros em um programa só, ligados na memória: limpar, tirar vazias, numerar. A digitalização e a leitura ficam em máquinas próprias, com uma pasta entre elas.
- **Formato.** Uma linha de texto por item, em UTF-8, com o número da linha original e o código da carta. Quem mudar o formato avisa a revisão uma semana antes.
- **Onde nada pode se perder.** Na pasta das imagens. Ela tem cópia e guarda o dobro da maior pilha já vista.
- **O que medir.** Entraram, saíram e recusadas, por etapa e por dia. Alarme quando a diferença sem motivo passar de zero.
- **Repetição.** Rodar de novo sobre a mesma carta troca o arquivo inteiro. Não acrescenta linhas.
- **Recusadas.** Um serviço por etapa, porque são 200 cartas por semana. Uma etapa só, porque voluntárias novas não conseguiriam mudá-la.
- **Quando rever.** Se a leitura passar a usar uma máquina alugada por hora, ou se outra instituição pedir a etapa de limpeza.

## Um roteiro de pesquisa pequeno
**Pergunta.** Em sequências de dados de uma organização, que fração dos defeitos seria percebida com contagem de entrada e saída por etapa, e que fração exigiria conferir conteúdo?

**Método.** Reúna os incidentes de um ano. Duas pessoas classificam cada um, separadamente, em quatro grupos: queda visível, perda ou sobra de itens, conteúdo errado com contagem certa, atraso. Meça a concordância entre elas antes de discutir os casos em que divergem.

**Dado.** O registro de incidentes e o histórico de execução. Com 60 a 100 casos já é possível comparar com os grupos de Foidl e colegas.

**Ameaças à validade.** Defeito silencioso que ninguém percebeu não está no registro, e a fração dele é o que mais interessa. Uma saída é sortear dez dias sem incidente e conferir tudo à mão. Uma organização só não representa as outras.

**O que mudaria a prática.** Se a contagem pegar a maioria, instale contadores antes de comprar uma ferramenta de qualidade. Se não pegar, o investimento vai para regras de conteúdo.

# lembrar
## O que está em debate
**Texto ou dado com tipo?** A tradição do Unix aposta em um formato que qualquer programa lê. Garlan e Shaw já listavam o cano com tipo como variante em 1994. Os dados de Foidl e colegas, em que um terço dos problemas vem do tipo, dão força ao segundo lado. O argumento contrário também tem peso: cada tipo novo reduz o número de peças que se encaixam. Uma posição razoável é usar texto na exploração e tipo onde o resultado alimenta uma decisão. Essa posição é da aula, e não de um estudo.

**Linha ou grafo?** Ritchie reconhecia que o sinal do Unix é linear sem disfarce e que faltava uma boa notação para comparar as saídas de dois programas [@ritchie1984]. Diomidis Spinellis e Marios Fragkoulis propuseram um interpretador em que as etapas formam um grafo sem ciclos, com ferramentas adaptadas para várias entradas e saídas. O resumo relata mais expressividade e, em geral, mais vazão [@spinellis2017]. O uso comum continua linear. Se é por limite da notação, por hábito ou porque a linha resolve a maioria dos casos, não sabemos.

**Quem deve paralelizar?** PaSh parte de anotações escritas por quem conhece cada comando, e transforma o script antes de rodar. O ganho médio em 44 scripts foi de 6,7 vezes, com cinco deles sem ganho ou um pouco mais lentos [@vasilakis2021, p. 10]. Um trabalho seguinte decide durante a execução, quando já se conhecem os arquivos e as variáveis, e se comportou como o Bash em 406 de 408 testes aplicáveis da norma [@kallas2022, p. 770]. Médias assim escondem a distribuição: o programa que mais ganhou chegou a 61 vezes. As máquinas de teste tinham dezenas de núcleos, e quase todo mundo tem menos.

## Problemas em aberto
**Verificar uma sequência antes de rodar.** Greenberg, Kallas e Vasilakis explicam por que é difícil: o interpretador combina comandos escritos em qualquer linguagem, com comportamento desconhecido, e a proteção contra erros é fraca. Eles propõem uma agenda, com semântica formal, transformação durante a execução e ferramentas de apoio [@greenberg2021, p. 105-109]. *Como investigar:* tome cem sequências reais, anote à mão o formato esperado em cada cano e meça quantos erros um verificador de formatos acharia sem executar. *Ameaça:* quem anota conhece o erro.

**Refazer só o que mudou.** Os mesmos autores apontam que uma mudança pequena na entrada obriga a refazer tudo [@greenberg2021, p. 106]. Filtros sem estado permitiriam reaproveitar quase todo o trabalho; filtros bloqueantes, quase nada. *Como investigar:* classifique as etapas de um sistema real e estime, com o histórico de mudanças, quanto trabalho seria poupado.

**Saber o que custa a separação.** Não encontramos, nas buscas desta aula, um experimento controlado que compare o mesmo sistema como filtros em um processo, em vários processos e em vários serviços, com custo de operação medido junto. Isso não prova que ele não exista. Faé dá um passo, ao rodar a mesma sequência em núcleos, máquinas e placa de vídeo, com pouca mudança no código [@fae2025, p. 92]; a operação ficou fora do escopo dele.

## O que mudaria a conclusão desta aula
A aula defende etapas pequenas, com formato combinado, contadas na entrada e na saída, e fundidas em poucos processos até haver motivo para separar. Três achados pesariam contra. Um estudo que mostrasse que equipes entendem melhor um programa único do que a mesma lógica em etapas. Uma medida de que contadores por etapa não encurtam a busca de defeitos. Ou uma queda no custo de operar serviços que tornasse a separação quase gratuita.

Há um caminho para continuar. A mesma pergunta, que é onde pôr a fronteira, volta em [aula:micro] com o preço da rede, e em [aula:serverless] com etapas que só existem enquanto trabalham. A aula [aula:spacebased] faz o contrário: em vez de os dados viajarem até a etapa, as etapas vão para onde os dados já estão, na memória.
