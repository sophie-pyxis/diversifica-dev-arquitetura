# ideia
## Uma réplica é livre para mudar, e só o que cresce pode ser juntado sem combinar

A primeira passada disse que um CRDT é um dado cuja união dá sempre o mesmo resultado. Falta dizer o que conta como dado, o que conta como união e o que a promessa deixa de fora. O artigo que deu nome à ideia faz isso com um objeto de cinco peças: um conjunto de estados possíveis, um estado inicial, consultas que só leem, atualizações que mudam a cópia local e uma função que junta o estado de outra cópia ao meu [@shapiro2011]. Cada **réplica** (cada cópia do dado) atende a pessoa na hora, sem perguntar nada a ninguém. A conversa com as outras acontece depois, quando der.

O que torna essa liberdade segura é uma ordem. Imagine que os estados possíveis estejam arrumados de modo que, para alguns pares, se possa dizer "este sabe tudo o que aquele sabe, e talvez mais". Escrevemos $x \sqsubseteq y$. Nem todo par é comparável: se Ana anotou adubo e Beto anotou semente, nenhum dos dois sabe tudo o que o outro sabe. Essa arrumação se chama **ordem parcial**.

::: definicao Semirreticulado com junção
Uma ordem parcial $(S, \sqsubseteq)$ é um semirreticulado com junção quando todo par $x, y$ tem um **menor limite superior** $x \sqcup y$: um estado que sabe tudo o que $x$ e $y$ sabem, e que é menor ou igual a qualquer outro estado com essa qualidade. Dessa definição saem três leis:
$$ x \sqcup y = y \sqcup x \qquad (x \sqcup y) \sqcup z = x \sqcup (y \sqcup z) \qquad x \sqcup x = x $$
São as três propriedades da aula: a ordem, o agrupamento e a repetição não importam.
:::

**O caminho de volta também existe.** Se alguém entrega uma função que obedece às três leis, a ordem aparece sozinha: diga que $x \sqsubseteq y$ quando $x \sqcup y = y$. Por isso é indiferente começar desenhando a ordem ou a função de união. Na prática, começar pela ordem ajuda mais, porque obriga a responder à pergunta certa: *o que significa uma cópia saber mais do que outra?*

::: definicao CRDT baseado em estado
Um objeto replicado é um CRDT baseado em estado quando três condições valem juntas: os estados formam um semirreticulado com junção; a função que junta calcula exatamente $x \sqcup y$; e toda atualização $u$ só faz o estado subir, isto é, $x \sqsubseteq u(x)$ [@shapiro2011, definição 4].
:::

**A terceira condição é a que mais gente esquece.** Ela explica por que "tirar a luva" precisa ser escrito como acréscimo. Uma retirada que apagasse a palavra faria o estado descer, e a próxima união o empurraria de volta para cima.

```svg alt="Diagrama com três níveis: vazio embaixo, depois só adubo e só semente lado a lado, e no alto os dois juntos; linhas sobem de cada lado até o topo" legenda="Leia de baixo para cima. Cada linha é um ganho de conhecimento. Os dois estados do meio não se comparam, e a união é o primeiro ponto acima dos dois."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M176 222 L112 164M224 222 L288 164M112 124 L176 66M288 124 L224 66" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M112 124 L176 66"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M288 124 L224 66"/></circle><rect x="130" y="222" width="140" height="36" rx="8" fill="#222c38"/><text x="200" y="246" font-size="16" fill="#e6edf3" text-anchor="middle">nada escrito</text><rect x="30" y="126" width="140" height="38" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="100" y="151" font-size="16" fill="#e6edf3" text-anchor="middle">Ana: adubo</text><rect x="230" y="126" width="140" height="38" rx="8" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="300" y="151" font-size="16" fill="#e6edf3" text-anchor="middle">Beto: semente</text><rect x="110" y="26" width="180" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="52" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">adubo e semente</text><text x="200" y="110" font-size="15" fill="#34d399" text-anchor="middle">união</text><text x="200" y="184" font-size="15" fill="#a9b7c6" text-anchor="middle">não se</text><text x="200" y="202" font-size="15" fill="#a9b7c6" text-anchor="middle">comparam</text></svg>
```

## A promessa tem nome, e o nome engana

O que essas condições compram se chama **consistência eventual forte**. A definição tem duas partes. A primeira é de entrega: uma mudança conhecida por uma cópia que continua funcionando acaba conhecida por todas. A segunda é de convergência: duas cópias que receberam o mesmo conjunto de mudanças estão em estados equivalentes, já, sem esperar mais nada e sem depender da ordem em que receberam [@shapiro2011, definições 2 e 3].

Compare com a consistência eventual comum, na formulação do mesmo artigo: cópias que receberam as mesmas mudanças *acabam* chegando ao mesmo estado. Entre receber e concordar pode haver um tempo em que o sistema descobre um conflito, volta atrás e refaz. A versão forte elimina esse intervalo.

::: debate A palavra "forte" ajuda ou atrapalha?
Paulo Sérgio Almeida, coautor de várias das variantes que veremos, considera o termo uma escolha infeliz. A palavra "forte" lembra modelos como a linearizabilidade, em que o sistema se comporta como se houvesse uma cópia só, e a consistência eventual forte não chega perto disso. Ele também lembra que a definição original de consistência eventual, do sistema Bayou, já exigia que servidores com o mesmo conjunto de escritas tivessem o mesmo conteúdo; o sentido frouxo, "um dia converge se pararem de escrever", teria vindo depois [@almeida2024, p. 5].

Os criadores do termo queriam marcar outra coisa: a ausência de volta atrás e de consenso [@shapiro2011]. As duas leituras são compatíveis quanto ao mecanismo e divergem quanto à história. Para quem projeta, a consequência é uma só: ao ler "forte" em um folheto de produto, pergunte forte em relação a quê.
:::

**O que a promessa não diz é mais longo do que o que ela diz.** Não diz quando as cópias se encontram. Não diz que o valor lido agora está atualizado. Não diz que o resultado agrada a alguém. E não diz que uma regra que envolva todas as cópias será respeitada. Cada um desses silêncios vira um tipo de falha na parte em que quebramos o código.

## A ideia tem meio século, e o que mudou foi quem escreve a união

Em janeiro de 1975, dois pesquisadores da BBN descreveram em um RFC como manter cópias de um cadastro de usuários em vários computadores da ARPANET. Cada entrada levava um par de carimbo: a hora e o identificador da máquina que fez a mudança. Entre duas gravações, ganhava a de carimbo maior, e a máquina de origem desempatava [@johnson1975, p. 5]. É o que hoje se chama registro em que a última gravação vence, e é um semirreticulado: o conjunto dos pares (carimbo, valor), com o maior carimbo como união.

O mesmo documento já traz o problema da luva. Se uma máquina apaga uma entrada e outra a modifica sem saber, a entrada pode renascer na terceira. A solução proposta foi marcar a entrada como apagada em vez de removê-la, e só descartar a marca depois de ter certeza de que todas as máquinas souberam da retirada [@johnson1975, p. 6-8]. O texto termina com uma confissão honesta: com relógios fora de compasso, alguém pode gravar um valor, gravar outro mais tarde e descobrir que ficou o primeiro. Vamos reproduzir isso.

Três passos separam 1975 de hoje:

- **Fazer a pessoa programadora escrever a união.** O Dynamo, da Amazon, guardava versões divergentes do carrinho de compras e deixava a aplicação juntá-las. A união adotada nunca perdia um "adicionar ao carrinho", mas itens retirados podiam reaparecer, e o próprio artigo avisa disso [@decandia2007, p. 6].
- **Dizer quais uniões são seguras.** Em 2011, Shapiro, Preguiça, Baquero e Zawirski deram as condições acima e mostraram que contadores, conjuntos e grafos cabem nelas [@shapiro2011].
- **Embrulhar a união em um tipo de dado.** Quem usa chama `adicionar` e `tirar`, como em um conjunto comum, e a política de conflito vem de fábrica. Almeida vê aí a novidade principal: o conflito passa a ser resolvido por uma especificação que faz parte do tipo, e o esforço de quem programa vira escolher o tipo certo [@almeida2024, p. 6].

## A mesma pergunta admite respostas diferentes, e todas convergem

Ana tira a luva e, ao mesmo tempo, Beto acrescenta a luva. "Ao mesmo tempo" tem sentido preciso: nenhum dos dois sabia da ação do outro. Dizemos que as operações são **concorrentes**. Se uma tivesse visto a outra, haveria uma relação de **aconteceu antes**, escrita $a \prec b$ (a aula sobre relógios mostra como registrá-la).

Um conjunto comum não tem resposta para o caso concorrente, porque nele nada acontece ao mesmo tempo. Quem projeta o CRDT precisa inventar uma. Bieniusa e colegas propõem um princípio para limitar a invenção: se todas as ordens possíveis de executar as operações dão o mesmo estado, a execução concorrente também deve dar esse estado [@bieniusa2012, p. 3]. O princípio decide quase tudo em um conjunto. O único par que ele deixa em aberto é acrescentar e tirar o *mesmo* item, e aí cabem pelo menos quatro políticas: vence quem acrescenta, vence quem tira, vence o carimbo maior, ou o item fica marcado como em conflito.

| Tipo | Regra para acrescentar e tirar em concorrência | Serve quando | Incomoda quando |
|---|---|---|---|
| Conjunto de duas fases | Tirar vence, e para sempre | O item nunca volta, como um convite cancelado | A luva precisa voltar à lista |
| Acrescentar vence | Tirar só alcança o que foi visto | Perder um acréscimo é pior do que ver um item a mais | Retirar é um ato de segurança, como revogar acesso |
| Tirar vence | Um acréscimo concorrente é cancelado | A retirada protege alguém | Some trabalho de quem não sabia da retirada |
| Última gravação vence | O carimbo decide | O valor antigo não interessa | Os relógios erram ou as duas mudanças importam |

Todas essas opções convergem. Nenhuma é a certa. Preguiça dá um exemplo em que nem uma só regra resolve: em uma sala de conversa, se a conexão cai enquanto a pessoa se reconecta por outro servidor, ela deve continuar na sala; se ela pediu para sair, deve sair mesmo que haja uma reconexão perdida no caminho. A proposta que ele descreve usa duas operações de retirada, uma fraca e uma forte, e o autor trata a generalização disso como problema de pesquisa em aberto [@preguica2018, p. 16].

```svg alt="Uma linha do tempo com Ana tirando a luva e Beto pondo a luva sem se ver; à direita três resultados: acrescentar vence mostra luva, tirar vence não mostra, última gravação depende da hora" legenda="As duas ações do lado esquerdo são as mesmas nas três respostas. O que muda é a regra embutida no tipo."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="16" y="60" font-size="16" fill="#6aaeff" font-weight="700">Ana</text><path d="M16 78H176" stroke="#6aaeff" stroke-width="3"/><circle cx="110" cy="78" r="8" fill="#fb8b8b"/><text x="110" y="108" font-size="15" fill="#e6edf3" text-anchor="middle">tira a luva</text><text x="16" y="160" font-size="16" fill="#facc15" font-weight="700">Beto</text><path d="M16 178H176" stroke="#facc15" stroke-width="3"/><circle cx="96" cy="178" r="8" fill="#34d399"/><text x="96" y="208" font-size="15" fill="#e6edf3" text-anchor="middle">põe a luva</text><path d="M180 78 L212 118M180 178 L212 138" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M180 78 L212 118"/></circle><rect x="218" y="24" width="170" height="60" rx="8" fill="#173a30"/><text x="303" y="48" font-size="15" fill="#a9b7c6" text-anchor="middle">acrescentar vence</text><text x="303" y="72" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">com luva</text><rect x="218" y="98" width="170" height="60" rx="8" fill="#43262a"/><text x="303" y="122" font-size="15" fill="#a9b7c6" text-anchor="middle">tirar vence</text><text x="303" y="146" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">sem luva</text><rect x="218" y="172" width="170" height="60" rx="8" fill="#222c38"/><text x="303" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">último carimbo vence</text><text x="303" y="220" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">depende da hora</text></svg>
```

Há um detalhe que surpreende quem vem de bancos de dados. Suponha que Ana ponha adubo e tire semente, enquanto Beto põe semente e tira adubo. Com a regra "acrescentar vence", os dois itens ficam. Nenhuma ordem de execução, uma ação depois da outra, produz esse resultado, porque a última ação da fila seria uma retirada. O artigo fundador usa um cenário assim para provar que a consistência eventual forte não é uma versão mais fraca da consistência sequencial: cada uma permite coisas que a outra proíbe [@shapiro2011, seção 3.3]. Para uma lista de compras, o resultado é ótimo. Para um raciocínio do tipo "a última linha do registro diz como ficou", ele é uma armadilha.

## Quem escolheu que acrescentar vence?
A tabela acima parece um cardápio. Em muitos projetos, ninguém chega a lê-lo: a regra vem dentro da biblioteca. A rede de creches, as pessoas e os números desta cena são fictícios.

Cada creche tem uma lista de adultos autorizados a buscar cada criança, em tablets que trabalham sem internet. Numa quinta, às 14h05, uma mãe entrega um pedido por escrito: o tio não pode mais buscar a filha. Marlúcia, da secretaria, tira o nome. Às 14h07, no tablet do portão, ainda sem ligação, Benta corrige o telefone do mesmo tio. O programa grava a correção como "tirar o antigo, pôr o novo".

Às 15h, os dois tablets se encontram. O acréscimo de Benta é um ponto novo, que a retirada de Marlúcia não tinha visto. Vence quem acrescenta. O tio está de volta à lista, em todas as cópias, e nenhuma tela avisa nada.

Às 17h20 ele aparece no portão. Benta confere o nome, está lá, e só não entrega a criança porque ela mesma fala da mudança. Ninguém agiu errado, e o sistema também não: ele cumpriu a regra. Tobias, que o construiu, nunca tinha lido que havia uma.

### Trocar a regra muda quem espera
A primeira reação foi pedir "tirar vence". Tobias contou três meses de histórico antes de responder.

| Se a regra for | O que ela faz de errado | Vezes em três meses |
|---|---|---|
| Acrescentar vence | devolve à lista alguém retirado por **proteção** | 3 |
| Tirar vence | apaga um acréscimo feito ao mesmo tempo que uma arrumação da lista | 14 |

Marlúcia olha para a primeira linha: três vezes é três vezes demais. Benta olha para a segunda. São catorze pessoas barradas no portão, como uma avó que a mãe acabou de incluir. Cerca de 25 minutos cada, com uma criança que vê os outros irem embora e uma professora que já deveria ter saído. As duas defendem a mesma criança, em horas diferentes do dia.

Comparar 3 com 14 seria um erro, porque os danos não têm o mesmo tamanho. Mas chamar a segunda linha de "detalhe" também seria. Quem diz isso não fica no portão.

### O que já vem escolhido raramente é revisto
Tianyin Xu e colegas examinaram configurações reais e pedidos de ajuda de quatro sistemas. Entre os erros de configuração, de 17,5% a 53,3%, conforme o programa, vinham de deixar o valor de fábrica onde ele não servia [@xu2015, p. 311 e 312]. Muitas pessoas não mexiam porque não sabiam o que aquilo fazia [@xu2015, p. 311].

São opções de bancos, servidores e armazenamento, relatadas por quem pediu socorro, e a política de um CRDT nem sempre aparece como opção. O próprio artigo avisa que não mostrou que menos opções dariam menos erros [@xu2015, p. 312]. Para esta aula, serve um aviso modesto: um padrão silencioso não é uma decisão que alguém tomou, e quem o usa costuma achar que é.

### Duas retiradas, com dois nomes
A saída lembra a da sala de conversa de Preguiça, logo acima. A tela passou a ter dois gestos. **Arrumar a lista** é fraco: qualquer acréscimo concorrente vence. **Proibir** é forte: vence tudo, hoje e depois, até que a secretaria o desfaça com a família presente.

Isso cobra o seu preço. No primeiro mês, alguém usou "proibir" para limpar um nome repetido, e uma avó precisou ir à secretaria. E nenhuma regra de união resolve o tablet que **ainda não recebeu** a proibição. Entre 14h05 e 15h, o portão não tinha como saber. Por isso a lista agora diz "recebida às 11h10". Se tiver mais de duas horas, Benta liga para a secretaria antes de entregar a criança. São umas quatro ligações por dia, no pior horário, e ela aceitou porque ajudou a escolher o número.

Marlúcia queria que toda retirada fosse forte. Cedeu quando viu as 14. Benta queria nenhuma ligação. Cedeu quando soube das três.

::: exercicio Mostre o caso a quem usa
Um galpão guarda ferramentas perigosas. Uma lista em tablets diz quem pode retirá-las. A coordenadora tira o nome de uma pessoa ao mesmo tempo que o almoxarife atualiza o treinamento dela. Escreva a pergunta que você faria **aos dois**, sem falar em CRDT, em até cinco frases.
:::
::: solucao
Uma versão: "Às vezes vocês dois vão mexer no mesmo nome sem ver um ao outro. Suponham que a coordenação tirou a Lia da lista e, no mesmo minuto, o almoxarifado registrou o curso dela. Quando os tablets se juntarem, ela deve poder pegar a serra ou não? Muda alguma coisa se ela saiu da lista por ter trocado de setor, e não por risco? E, na dúvida, vocês preferem barrar quem podia ou liberar quem não podia?"

**Correção, de 0 a 5.** Conta um caso com pessoas e hora (1). Faz os dois responderem à mesma pergunta (1). Procura se existe mais de um motivo para retirar (2). Mostra que cada resposta erra para um lado (1). Perguntar "qual política vocês querem?" vale zero: devolve a eles o seu trabalho.
:::

**Um degrau acima.** Uma principal inclui, na escolha de qualquer biblioteca de sincronização, uma linha obrigatória: "em caso de choque, ganha X, e quem aprovou foi Y". Uma diretora relê o edital que ela assinou. Ele exigia "funcionar sem internet e nunca perder dados". Ninguém disse a Tobias que esquecer uma autorização, às vezes, é a função do sistema.

## Autores diferentes, objetos diferentes

A sigla aparece em textos que não falam da mesma coisa. Vale saber de qual lente vem cada afirmação.

| Quem | O que é um CRDT | O que essa lente enxerga bem | O que ela esconde |
|---|---|---|---|
| Shapiro e outros, 2011 | Um objeto que satisfaz condições suficientes de convergência | Quando a igualdade das cópias está garantida | O custo e o sentido do resultado |
| Burckhardt e outros, 2014 | Uma especificação sobre eventos visíveis, separada do código | Se a implementação cumpre a política prometida | A rede e a distribuição na prática |
| Almeida, 2024 | Um tipo de dado com semântica própria para concorrência | Por que operações que não comutam também cabem | O que fazer com regras entre objetos |
| Laddad e outros, 2022 | Um semirreticulado ao qual alguém faz perguntas | Que a leitura pode errar mesmo com a união certa | O conforto de uma biblioteca pronta |
| Sun e outros, 2018 | Uma forma indireta de transformar posições de texto | O trabalho escondido de traduzir identidade em posição | Usos que não são texto |

As fontes são, na ordem, [@shapiro2011; @burckhardt2014; @almeida2024; @laddad2022; @sun2018]. A segunda linha merece um comentário. Burckhardt, Gotsman, Yang e Zawirski descrevem um tipo replicado por uma função que recebe os eventos visíveis e a relação entre eles, e devolve a resposta da consulta. Isso separa duas perguntas que costumam vir coladas: *que resposta queremos?* e *que estado guardamos para dar essa resposta?* A separação permite provar que uma estrutura cumpre a política e, como veremos, que nenhuma estrutura menor cumpriria.

Um engano comum, que Almeida corrige, é definir CRDT como "tipo cujas operações comutam". A vantagem sobre os trabalhos anteriores foi justamente aceitar operações que **não** comutam, como acrescentar e tirar [@almeida2024, p. 2]. O que comuta é o *efeito* de operações concorrentes, depois que o projeto lhes deu informação suficiente.

## O que parece CRDT e não é

**Consenso.** Um grupo de máquinas que vota antes de aceitar cada mudança também mantém cópias iguais. A diferença está em quem espera. No consenso, uma minoria isolada para. No CRDT, até uma cópia sozinha continua aceitando mudanças, e por isso ninguém pode prometer a ela que a mudança respeita uma regra global.

**A junção do Git.** O Git junta históricos e, quando duas pessoas mexem na mesma linha, para e pergunta. Um CRDT nunca pergunta. Ele responde sempre, com uma regra decidida antes. Kleppmann e colegas comparam as duas famílias ao discutir programas que funcionam primeiro no aparelho da pessoa, e lembram que as ferramentas de junção foram pensadas para arquivos de texto em linhas e servem mal a outros formatos [@kleppmann2019local, p. 4-5].

**Um registro de eventos.** Guardar todos os eventos e reproduzi-los é outra técnica, assunto de uma aula adiante. Um conjunto de eventos que só cresce é um CRDT; o valor calculado a partir dele só será igual em todo lugar se a função de reprodução não depender da ordem de chegada.

**Transformação operacional.** A OT chega à mesma igualdade por outro caminho. Em vez de escolher um estado que aceite qualquer ordem, ela reescreve cada operação para o contexto em que será aplicada. As duas famílias se tocam mais do que os nomes sugerem: Weidner, Miller e Meiklejohn mostram uma forma de compor CRDTs, o produto semidireto, em que uma operação age sobre as concorrentes antes de aplicá-las, e a descrevem como um tipo restrito de transformação operacional [@weidner2020, p. 1]. A próxima aula trata do texto, em que essa fronteira é mais disputada.

# imagine
## O papel das irmãs acerta na união e engana no riscado

A analogia dos dois papéis acerta no essencial. Juntar listas é uma operação que não liga para quem leu primeiro, e a palavra riscada precisa continuar visível para que o risco sobreviva.

Ela engana em três pontos. O primeiro é a **identidade**. No papel, "sal" riscado em uma folha e "sal" escrito na outra parecem a mesma palavra, e uma pessoa olharia para as duas irmãs e perguntaria: você riscou o sal de ontem ou o de hoje? O programa não pergunta. Ou ele trata a palavra como a identidade, e o sal nunca mais volta, ou dá um número a cada vez que alguém escreve sal, e aí sabe qual delas foi riscada.

O segundo é o **crescimento**. O papel do mercado vai para o lixo no sábado. A lista digital de um mutirão dura anos, e os riscos se acumulam.

O terceiro é o **fim da conversa**. As irmãs sabem que são duas. Quando as duas folhas foram juntadas, acabou. Em um sistema aberto, ninguém sabe se existe uma terceira folha em uma gaveta, com um sal que nunca foi riscado. É por isso que jogar fora os riscos é a parte difícil, e não juntá-los.

# preveja
## O erro mais comum é achar que a ordem é o único perigo

Quem ouve "CRDT" costuma guardar uma palavra: comutativa. Então confere se trocar a ordem muda o resultado, vê que não muda e aprova a função. O programa abaixo testa as três leis para seis candidatas, em todos os casos de um universo pequeno.

```python rodar
from itertools import product

estados = {
    "soma": (range(4), lambda a, b: a + b),
    "média": (range(4), lambda a, b: (a + b) / 2),
    "maior": (range(4), max),
    "união": ([frozenset(c) for c in ("", "a", "b", "ab")], lambda a, b: a | b),
    "última, sem desempate": (list(product((1, 2), "xy")), lambda a, b: b if b[0] >= a[0] else a),
    "última, com desempate": (list(product((1, 2), "xy")), max),
}
for nome, (E, f) in estados.items():
    troca = all(f(a, b) == f(b, a) for a, b in product(E, E))
    grupo = all(f(a, f(b, c)) == f(f(a, b), c) for a, b, c in product(E, E, E))
    repete = all(f(a, a) == a for a in E)
    print(f"{nome:<22} ordem {troca!s:<6} grupo {grupo!s:<6} repetição {repete}")
```

Cada reprovada falha de um jeito diferente. A soma falha só na repetição, e foi o caso das mudas. A média falha só no agrupamento: a média de 0 e 0, depois com 3, dá 1,5; a média de 0 com a média de 0 e 3 dá 0,75. Quem testar a média com duas cópias nunca verá o defeito, porque agrupar só faz sentido a partir de três. A última gravação sem desempate falha só na ordem, e só quando dois carimbos são iguais, o que em um teste manual quase nunca acontece.

O teste é uma prova para esses estados pequenos e um indício para os maiores. Ele também não verifica a terceira condição da definição, a de que as atualizações só subam. `max` passa nas três leis e mesmo assim não serve para contar mudas.

## Subir não é o mesmo que preservar a ordem

Um segundo engano aparece até em textos técnicos: dizer que as atualizações precisam ser funções *monotônicas*. Almeida mostra que o termo está errado [@almeida2024, p. 18]. Uma função é monotônica quando preserva comparações: se $x \sqsubseteq y$, então $f(x) \sqsubseteq f(y)$. O que se exige é outra coisa, que a função seja uma **inflação**: $x \sqsubseteq f(x)$. Tirar 1 de um número preserva comparações e nunca sobe. É monotônica e proibida. O que fica monotônico é a história de cada réplica, que só anda para cima.

## Nem especialistas preveem bem

Em 2020, Martin Kleppmann, que projeta esses algoritmos há anos, escreveu um mapa replicado de 24 linhas para uma aula e não teve dúvida de que estava certo. Só ao tentar provar descobriu que não era. Publicou o pseudocódigo e desafiou quem o seguia a achar o defeito. Em onze horas, 16 pessoas responderam com tentativas, muitas delas engenheiras de software em atividade. A primeira resposta certa veio de Sreeja Nair, e outra pessoa chegou perto; as duas faziam doutorado em tipos replicados [@kleppmann2022bug, p. 3-8].

A tabela de respostas desse relatório é um retrato das intuições erradas. O palpite mais frequente foi que faltavam marcas de retirada, e a versão corrigida não usa nenhuma. Outros suspeitaram da entrega das mensagens, que estava certa. Quase todo mundo procurou o problema em *uma* operação. Ele só aparece quando três operações se combinam.

Antes de seguir, tente. O mapa guarda, para cada chave, uma tripla com carimbo e valor. Gravar manda `(grava, carimbo, valor)` e quem recebe só aceita se o carimbo for maior que o guardado. Apagar manda `(apaga, carimbo)`, com o carimbo do valor que a pessoa viu, e quem recebe remove a tripla com esse carimbo. As mensagens chegam uma única vez e nunca antes das que as causaram. Onde duas cópias podem ficar diferentes? A resposta está na parte em que quebramos o código.

::: limite O que esse caso prova
É um relato de um episódio em uma rede social, com quem quis responder, sem grupo de comparação nem medida de tempo individual. O próprio autor o chama de experimento informal. Ele mostra que o erro é possível entre gente experiente; não mede com que frequência acontece.
:::

# rodar
## O preço da união é pago na rede

As três linhas iguais da primeira passada escondem uma pergunta de custo: quanto dado viajou para elas ficarem iguais? Há três formas de levar uma mudança de uma cópia a outra, e a escolha pesa mais no dia a dia do que a escolha do tipo.

- **Mandar o estado inteiro.** Aguenta perda, repetição e troca de ordem, porque o estado seguinte contém tudo o que o anterior continha. Fica caro à medida que o dado cresce.
- **Mandar a operação.** É pequena, mas precisa chegar exatamente uma vez e, em geral, depois das que a causaram. Alguém tem de garantir isso.
- **Mandar um delta.** É um pedaço de estado, do mesmo tipo que o estado inteiro, que se junta com a mesma função. Almeida, Shoker e Baquero o definem pela igualdade $m(x) = x \sqcup m^{\delta}(x)$: juntar o delta à cópia dá o mesmo que executar a mudança [@almeida2018].

O experimento põe dez cópias em círculo. Cada uma conversa só com as duas vizinhas e acrescenta um item por rodada, durante vinte rodadas. Contamos quantos itens atravessam a rede, somando repetições. A segunda metade perde cerca de 30% das cartas, com sorteio de semente fixa.

```python rodar
import random


def rodada(modo, perda, semente, n=10, novos=20):
    r = random.Random(semente)
    estado = [set() for _ in range(n)]
    caixa = [set() for _ in range(n)]
    enviados = rodadas = 0
    while rodadas < novos or len({frozenset(e) for e in estado}) > 1:
        for i in range(n):
            if rodadas < novos:
                estado[i].add((i, rodadas))
                caixa[i].add((i, rodadas))
        cartas = []
        for i in range(n):
            for j in ((i - 1) % n, (i + 1) % n):
                carga = {"estado": estado[i], "delta": caixa[i]}[modo]
                enviados += len(carga)
                if r.random() >= perda:
                    cartas += [(j, frozenset(carga))]
        if modo == "delta":
            caixa = [set() for _ in range(n)]
        r.shuffle(cartas)
        for j, carga in cartas:
            caixa[j] |= carga - estado[j]
            estado[j] |= carga
        rodadas += 1
        if rodadas > 200:
            return enviados, "não igualou"
    return enviados, f"igualou na rodada {rodadas}"


for perda in (0.0, 0.3):
    for modo in ("estado", "delta"):
        print(f"perda {perda:.0%} {modo:<7}", *rodada(modo, perda, 7))
```

Sem perda, o número do delta tem uma explicação exata. São 200 itens. Cada cópia repassa às duas vizinhas todo item que aprende, uma vez: $200 \times 10 \times 2 = 4000$. Os dez últimos itens aprendidos na rodada final não chegaram a ser repassados, e dariam 20 envios. Sobram 3980. O mínimo concebível seria 1800, um envio de cada item para cada uma das nove cópias que não o tinham. A diferença entre 1800 e 3980 é o preço de não saber o que a vizinha já sabe.

O estado inteiro custou doze vezes mais. A causa é que a carta da rodada $t$ leva de novo tudo o que foi escrito até ali. Se $u$ é o número de itens novos por rodada, no sistema todo, $n$ o número de cópias, $g$ o de vizinhas e $T$ o de rodadas, o total cresce perto de
$$ n\,g \sum_{t=1}^{T} u\,t \;\approx\; \frac{n\,g\,u\,T^2}{2} $$
Dobrar o tempo de uso quadruplica a conta. No delta, ela cresce em proporção ao que foi escrito.

A última linha é a mais importante. Com perda, **o delta nunca igualou**. O programa esvazia a caixa de saída depois de enviar, sem esperar confirmação. Uma carta perdida leva embora um item que ninguém mais vai repetir. O estado inteiro sobreviveu à mesma rede porque a rodada seguinte conserta a anterior. A tolerância a falhas não veio da união. Veio de repetir.

```svg alt="Barras horizontais: estado inteiro 48000 itens, delta 3980 itens, mínimo concebível 1800 itens; aviso de que com perda o delta sem confirmação não iguala" legenda="Itens que atravessaram a rede no experimento sem perda. A barra de baixo é o piso: cada item chega uma vez a quem não o tinha."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="20" y="34" font-size="16" fill="#e6edf3">estado inteiro</text><rect x="20" y="42" width="360" height="26" rx="4" fill="#fb8b8b"/><text x="370" y="61" font-size="16" fill="#14181d" text-anchor="end" font-weight="700">48 000</text><text x="20" y="98" font-size="16" fill="#e6edf3">delta</text><rect x="20" y="106" width="30" height="26" rx="4" fill="#34d399"/><text x="60" y="125" font-size="16" fill="#34d399" font-weight="700">3 980</text><text x="20" y="162" font-size="16" fill="#e6edf3">mínimo concebível</text><rect x="20" y="170" width="13.5" height="26" rx="4" fill="#6aaeff"/><text x="44" y="189" font-size="16" fill="#6aaeff" font-weight="700">1 800</text><text x="380" y="226" font-size="15" fill="#facc15" text-anchor="end">com cartas perdidas, o delta sem recibo não iguala</text></svg>
```

## O que os experimentos publicados encontraram

O defeito do nosso delta tem conserto conhecido: numerar os deltas, guardar cada um até a vizinha confirmar e recorrer ao estado inteiro quando ela ficou longe demais. O algoritmo de Almeida, Shoker e Baquero vai um passo além e exige que um intervalo de deltas só seja juntado a uma cópia que já conhece tudo o que veio antes dele. Com essa condição, a troca de deltas preserva a consistência causal da troca de estados [@almeida2018, p. 10-11].

Há um segundo defeito, menos visível, que nosso programa já evita. Repare na linha `caixa[j] |= carga - estado[j]`: só entra na caixa o que era novidade. Enes, Almeida, Baquero e Leitão observaram que os algoritmos publicados repassavam o pacote recebido inteiro sempre que *alguma* parte dele fosse nova. Em uma rede com ciclos, quase sempre há alguma parte nova. O resultado foi que, em 15 máquinas ligadas em malha parcial, a troca por deltas transmitia tanto quanto a troca de estados, e ainda gastava mais processador [@enes2019, p. 1-7]. Com duas correções (não devolver a quem mandou e retirar do pacote o que já se sabe), os deltas voltaram a valer a pena.

O mesmo estudo mede o que se costuma esquecer, os **metadados**: relógios, números de sequência, identificadores. Com 32 máquinas, eles eram 97% do que a versão por operações transmitia, contra 7,7% nos deltas corrigidos [@enes2019, p. 8]. Leia com cuidado: as operações do teste eram minúsculas, um incremento ou um item. Quanto maior o conteúdo, menor a fatia dos metadados.

Na Unioeste, em Cascavel, Leonardo Galesky atacou outro lado do problema: nem toda cópia precisa de todos os dados. Sua dissertação propõe o VCube-Sync, que organiza as máquinas em um hipercubo virtual e envia cada mudança só a quem assinou o assunto. Com um único publicador e 200 nós, a latência média foi de 270 ms, contra 854 ms do protocolo comparado. Quando todos os nós publicavam, a vantagem de latência continuou, 272 ms contra 426 ms, mas o tráfego total ficou 7,39% *maior*, por causa dos metadados que registram as causas de cada mensagem [@galesky2023, p. 41-45 do arquivo]. É um bom exemplo de resultado honesto: a técnica ganha em um eixo e paga em outro.

Trabalhos recentes voltam ao caso do nosso círculo, em que ninguém sabe o que a vizinha sabe. O ConflictSync trata a sincronização como o problema de achar a diferença entre dois conjuntos trocando resumos, sem guardar histórico por vizinha. Os autores relatam até 18 vezes menos dados do que o envio do estado inteiro, e avisam que a vantagem depende de quanto as cópias se parecem [@gomes2025sync, p. 1-2].

| Forma | O que a rede precisa garantir | Depois de uma semana sem ligação | Custo que cresce |
|---|---|---|---|
| Estado inteiro | Que alguma carta chegue de vez em quando | Uma carta resolve | Tamanho do dado, a cada envio |
| Operações | Cada uma exatamente uma vez, causas antes de efeitos | Reenviar tudo o que ficou na fila | Fila guardada para quem está ausente |
| Deltas | Recibo, ou estado inteiro como reserva | Provavelmente estado inteiro | Memória por vizinha |
| Resumos | Algumas idas e voltas | Troca proporcional à diferença | Cálculo para achar a diferença |

Almeida resume a escolha assim: operações para um grupo conhecido e bem conectado; estados para grupos abertos, redes ruins e longos períodos de separação [@almeida2024, p. 27].

## Quanto pesa guardar os riscos: uma conta para o mutirão

"CRDT ocupa muito espaço" e "hoje isso não é problema" são frases sem número. Façamos a conta com valores inventados para a aula. O mutirão tem 40 pessoas e cria 60 itens por dia durante três anos. Em qualquer momento, uns 150 itens estão vivos. Cada ponto ocupa 20 bytes: 16 do identificador do aparelho e 4 do contador. Cada pessoa troca, reinstala ou restaura o aparelho três vezes, e cada vez ganha identidade nova.

```python rodar
pessoas, dias, itens_por_dia, vivos = 40, 3 * 365, 60, 150
bytes_ponto = 16 + 4
identidades = pessoas * 3
criados = dias * itens_por_dia

marcas = criados * bytes_ponto
vetor = (vivos + identidades) * bytes_ponto
print("itens criados em três anos:", criados)
print("uma marca por item criado: ", round(marcas / 1e6, 2), "MB")
print("vivos e vetor de vistos:   ", round(vetor / 1e3, 1), "kB")
print("uma sincronização por hora, estado inteiro, 40 aparelhos, 1 dia:")
for nome, tamanho in (("com marcas", marcas), ("com vetor", vetor)):
    print(f"  {nome}: {tamanho * 24 * 40 / 1e6:.1f} MB")
```

Um megabyte e pouco de marcas cabe em qualquer tablet. O problema está na última conta: quem manda o estado inteiro paga por esse megabyte a cada conversa, e a marca de um item de três anos atrás viaja mais do que o item jamais viajou. Com o vetor, a mesma conversa cabe em uma conexão ruim. A conta também mostra o que vigiar. No vetor, o que cresce são as identidades. Um aplicativo web que cria uma identidade nova a cada aba aberta teria milhares por mês, e a vantagem encolheria até sumir.

## A mesma união cabe em uma consulta SQL

O contador que consertou as mudas não precisa de biblioteca. Guarde cada informe recebido como uma linha e deixe `max` fazer a união.

```sql rodar
create table recebido (tablet text, quem text, mudas int);
insert into recebido values
  ('ana', 'ana', 5), ('ana', 'beto', 0),
  ('beto', 'ana', 0), ('beto', 'beto', 3), ('beto', 'beto', 3);
with unido as (
  select quem, max(mudas) as mudas from recebido group by quem
)
select sum(mudas) as total from unido;
```

A linha repetida de Beto não alterou a resposta. `max`, `min`, `bool_or` e a união de conjuntos são agregações que formam semirreticulados: dá para calculá-las por pedaços, em qualquer ordem, com repetição. `sum` e `count` não são, e por isso processos que reprocessam arquivos somam em dobro. Quem já consertou uma tabela duplicada com "fique com a linha mais recente de cada chave" escreveu, sem usar o nome, um registro em que a última gravação vence.

# linhas
## Por que a união iguala as cópias: a prova

A quinta linha do programa faz a união. Vamos provar que as três condições da definição garantem a igualdade para qualquer tipo, e não só para conjuntos. O resultado é o teorema 1 de Shapiro e colegas, que remetem a prova a um relatório [@shapiro2011]; a demonstração a seguir é desta aula.

Chame de $c_i$ o conjunto de atualizações que a cópia $i$ já conhece: as que ela mesma executou e as que vieram embutidas nos estados recebidos. Para cada atualização $u$, chame de $r(u)$ o estado da cópia onde ela nasceu, logo depois de executá-la.

::: teorema Convergência por estado
Se os estados formam um semirreticulado com junção, se juntar calcula $\sqcup$ e se toda atualização é uma inflação, então duas cópias que conhecem o mesmo conjunto de atualizações estão no mesmo estado.
:::

::: demonstracao
Mostramos, por indução no número de passos, que o estado $s_i$ da cópia $i$ é sempre
$$ s_i = s_0 \sqcup \bigsqcup_{u \in c_i} r(u) $$
*Início.* Nada foi feito, $c_i$ é vazio e $s_i = s_0$.

*A cópia executa $u$.* O novo estado é $r(u)$, por definição. O lado direito passa a ser $s_i \sqcup r(u)$. Como a atualização é uma inflação, $s_i \sqsubseteq r(u)$, e portanto $s_i \sqcup r(u) = r(u)$. Os dois lados coincidem.

*A cópia junta o estado de $j$.* O novo estado é $s_i \sqcup s_j$. Pela hipótese, isso é a junção de $s_0$ com todos os $r(u)$ de $c_i$ e todos os de $c_j$. A associatividade e a comutatividade permitem reagrupar; a idempotência elimina os repetidos, inclusive o segundo $s_0$. Sobra a junção sobre $c_i \cup c_j$, que é o novo conjunto conhecido.

Assim, $s_i$ depende só de $c_i$. Se $c_i = c_j$, então $s_i = s_j$.
:::

**A prova mostra onde cada lei trabalha.** A inflação é usada quando a própria cópia muda. A comutatividade e a associatividade, quando estados se encontram. A idempotência, quando dois estados que se encontram têm uma parte em comum, o que em uma rede real é o caso normal e não a exceção. Ela mostra também que a prova não fala de tempo: se uma atualização nunca sai do tablet, ela nunca entra em $c_j$, e o teorema continua verdadeiro e inútil.

## Por que a versão por operações também iguala

Quando viajam operações, não há junção para absorver problemas. A exigência muda de lugar: operações concorrentes precisam comutar, e a rede precisa respeitar causas. O projeto divide cada mudança em duas fases. A **preparação** roda uma vez, na cópia de origem, olha o estado e monta a mensagem. O **efeito** roda em todas as cópias [@shapiro2011, seção 2.4].

::: teorema Convergência por operações
Suponha que cada cópia aplique cada operação uma única vez, em uma ordem que respeita $\prec$, e que os efeitos de operações concorrentes comutem em qualquer estado alcançável. Então duas cópias que aplicaram o mesmo conjunto de operações estão no mesmo estado.
:::

::: demonstracao
Sejam $X$ e $Y$ as duas ordens de aplicação, com as mesmas operações. Indução no tamanho. Se são vazias, nada a provar.

Seja $y$ a primeira operação de $Y$. Ela aparece em algum lugar de $X$. Tome qualquer operação $x$ que venha antes dela em $X$. Não pode ser $x \prec y$, porque então $x$ viria antes de $y$ também em $Y$, e $y$ é a primeira. Não pode ser $y \prec x$, porque então $y$ viria antes de $x$ em $X$. Logo $x$ e $y$ são concorrentes, e seus efeitos comutam.

Podemos, portanto, trocar $y$ de lugar com a vizinha da esquerda, uma de cada vez, até levá-la ao começo de $X$, sem mudar o estado final. As duas ordens agora começam igual, e o que resta de cada uma tem uma operação a menos e continua respeitando $\prec$. A hipótese de indução termina.
:::

**O argumento parece curto demais para esconder erros, e é aí que mora o perigo.** Gomes, Kleppmann, Mulligan e Beresford o verificaram com um assistente de provas e notam uma sutileza: uma operação pode funcionar em um estado e falhar em outro, como apagar um item que ainda não existe [@gomes2017, p. 9]. A palavra "alcançável" no enunciado carrega esse peso. Por isso eles incluíram um modelo da rede na prova, em vez de supor que a rede faz a coisa certa. Provas anteriores de algoritmos de edição, algumas conferidas por máquina, caíram porque partiam de suposições falsas sobre o ambiente [@gomes2017, p. 22-23].

## O conjunto que esquece a palavra e lembra o risco

A lista do mutirão guarda a luva para sempre. Dá para fazer melhor. O conjunto "acrescentar vence" pode ser construído assim: cada vez que alguém põe um item, cria um **ponto**, um par formado por quem pôs e um contador dessa pessoa. O estado tem duas partes: os pontos vivos, cada um com seu item, e os **vistos**, todos os pontos de que esta cópia já ouviu falar. Tirar remove o ponto dos vivos e o deixa nos vistos.

Ao juntar, uma cópia que não tem um ponto entre os vivos sabe distinguir dois casos. Se o ponto está nos vistos, ela já o conheceu e alguém o tirou. Se não está, ele é novidade. A regra é
$$ V'' = (V \cap V') \cup (V \setminus S') \cup (V' \setminus S) \qquad S'' = S \cup S' $$
em que $V$ são os vivos e $S$ os vistos [@almeida2024, p. 21-22].

```python rodar
from functools import reduce


def unir(a, b):
    (va, sa), (vb, sb) = a, b
    vivos = (va & vb) | {p for p in va if p[1:] not in sb} | {p for p in vb if p[1:] not in sa}
    return frozenset(vivos), sa | sb


def por(estado, quem, item):
    vivos, vistos = estado
    n = 1 + max([k for q, k in vistos if q == quem], default=0)
    antigos = {p for p in vivos if p[0] == item}
    return (vivos - antigos) | {(item, quem, n)}, vistos | {(quem, n)}


def tirar(estado, item):
    vivos, vistos = estado
    return frozenset(p for p in vivos if p[0] != item), vistos


base = por((frozenset(), frozenset()), "ana", "luva")
ana = por(tirar(base, "luva"), "ana", "luva")
beto = tirar(base, "luva")
caio = base

for nome, ordem in (
    ("A B C", (ana, beto, caio)),
    ("C B A", (caio, beto, ana)),
    ("B C B A", (beto, caio, beto, ana)),
):
    vivos, vistos = reduce(unir, ordem)
    print(nome, sorted(vivos), "vistos:", sorted(vistos))
print("só B e C:", sorted(unir(beto, caio)[0]))
```

Ana tirou a luva e a pôs de volta. Beto tirou a luva antiga. Caio não soube de nada. Nas três ordens a luva fica, com o ponto novo de Ana: o risco de Beto alcançou só a luva que ele viu. Quando Ana não participa, a luva some, porque o ponto antigo está nos vistos de Beto.

A regra de união parece feita sob medida. É preciso provar que ela é uma junção.

::: lema O conjunto de pontos é uma união disfarçada
Associe a cada estado $(V, S)$ o par $(S, R)$, com $R = S \setminus V$: os pontos vistos e os retirados. Então a regra acima corresponde a unir os vistos com os vistos e os retirados com os retirados.
:::

::: demonstracao
Como $V \subseteq S$, o par $(S, R)$ determina $V = S \setminus R$, e nada se perde na troca. Falta ver que $V''= (S \cup S') \setminus (R \cup R')$. Tome um ponto $p$ de $S \cup S'$.

*Se $p$ está em $S$ e em $S'$*, ele fica fora de $R \cup R'$ exatamente quando está em $V$ e em $V'$. É o primeiro termo da regra. Os outros dois não o incluem.

*Se $p$ está só em $S$*, ele não está em $R'$, porque $R' \subseteq S'$. Fica fora de $R$ exatamente quando está em $V$. É o segundo termo.

*Se $p$ está só em $S'$*, vale o mesmo com os papéis trocados.

A união de pares de conjuntos é comutativa, associativa e idempotente, e a regra herda as três leis. Pôr aumenta $S$ e pode aumentar $R$; tirar aumenta $R$. As duas são inflações.
:::

**O lema revela que as marcas de retirada não sumiram.** Elas ficaram *implícitas* na diferença entre os vistos e os vivos. O ganho está na compressão: se Ana criou os pontos 1 a 4000 e a cópia viu todos, a parte de Ana em $S$ cabe em um número, 4000. Um vetor com um contador por pessoa substitui milhares de marcas. Essa é a otimização de Bieniusa e colegas, que eliminou as marcas explícitas do conjunto [@bieniusa2012]. O preço é que o tamanho passa a depender de quantas *pessoas* já escreveram, e não de quantos itens foram tirados.

```svg alt="Dois conjuntos de pontos vistos que se cruzam; na parte comum só sobrevive o que os dois têm vivo; nas partes exclusivas sobrevive o que estiver vivo de cada lado" legenda="Um ponto na faixa do meio foi visto pelas duas cópias: se uma o tirou, ele sai. Nas pontas, só uma cópia o conhece, e vale o que ela diz."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><rect x="16" y="50" width="250" height="140" rx="16" fill="#16273d" stroke="#6aaeff" stroke-width="2.5"/><rect x="134" y="50" width="250" height="140" rx="16" fill="#3a3213" fill-opacity=".55" stroke="#facc15" stroke-width="2.5" stroke-dasharray="8 5"/><text x="20" y="36" font-size="16" fill="#6aaeff" font-weight="700">vistos por Ana</text><text x="380" y="36" font-size="16" fill="#facc15" text-anchor="end" font-weight="700">vistos por Beto</text><circle cx="74" cy="100" r="13" fill="#34d399"/><text x="74" y="138" font-size="15" fill="#e6edf3" text-anchor="middle">novidade</text><text x="74" y="158" font-size="15" fill="#34d399" text-anchor="middle">fica</text><circle cx="326" cy="100" r="13" fill="#34d399"/><text x="326" y="138" font-size="15" fill="#e6edf3" text-anchor="middle">novidade</text><text x="326" y="158" font-size="15" fill="#34d399" text-anchor="middle">fica</text><circle cx="174" cy="92" r="13" fill="#34d399"/><text x="174" y="126" font-size="15" fill="#34d399" text-anchor="middle">vivo nos 2</text><text x="174" y="144" font-size="15" fill="#34d399" text-anchor="middle">fica</text><circle cx="234" cy="92" r="13" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M225 83L243 101M243 83L225 101" stroke="#fb8b8b" stroke-width="3"/><text x="226" y="164" font-size="15" fill="#fb8b8b" text-anchor="middle">um tirou:</text><text x="226" y="182" font-size="15" fill="#fb8b8b" text-anchor="middle">sai</text><text x="200" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">na faixa do meio, a ausência tem significado:</text><text x="200" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">eu conheci e não tenho mais</text></svg>
```

## Dá para gastar menos? Há um piso

Um contador que só cresce precisa mesmo de um número por pessoa? Parece desperdício. Burckhardt e colegas provaram que não há como escapar. O raciocínio merece ser visto, porque serve para qualquer tipo: se uma cópia precisa se comportar de modo diferente em $N$ situações, seu estado precisa ter pelo menos $N$ valores, e algum deles ocupa pelo menos $\log_2 N$ bits.

::: teorema Piso do contador por estado
Em um contador que troca estados por uma rede que pode perder, repetir e reordenar cartas, com $n$ cópias e até $k$ incrementos em cada uma das outras, alguma situação obriga uma cópia a guardar pelo menos $(n-1)\log_2 k$ bits [@burckhardt2014, teorema 15].
:::

::: demonstracao
Versão resumida da construção dos autores. As cópias $2$ a $n$ fazem $k$ incrementos cada e mandam uma carta depois de cada um. A cópia 1 recebe exatamente uma carta de cada: a de número $\alpha(r)$, vinda da cópia $r$. Há $k^{\,n-1}$ escolhas para $\alpha$.

Duas escolhas diferentes levam a estados diferentes. Para descobrir $\alpha(r)$, leia o valor da cópia 1, entregue a ela a *última* carta de $r$ e leia de novo. Um contador correto passa a contar os $k$ incrementos de $r$, dos quais já contava $\alpha(r)$. O valor sobe $k - \alpha(r)$, e a diferença revela $\alpha(r)$. Como o mesmo procedimento recupera cada $\alpha(r)$ a partir do estado, estados iguais teriam escolhas iguais.

Logo existem pelo menos $k^{\,n-1}$ estados distintos, e algum precisa de pelo menos $\log_2 k^{\,n-1} = (n-1)\log_2 k$ bits.
:::

```python rodar
from math import ceil, log2

print("cópias  soma até  bits do valor  bits do estado")
for n in (2, 5, 20, 100):
    maximo = 1000 * (n - 1)
    print(f"{n:>6} {maximo:>9} {ceil(log2(maximo + 1)):>14} {ceil((n - 1) * log2(1000)):>15}")
```

Com cem cópias, um valor que cabe em 17 bits obriga a guardar 987. O vetor com um número por pessoa é, na ordem de grandeza, o melhor que existe. O mesmo artigo mostra que o conjunto por pontos sem marcas também é ótimo no pior caso, na ordem de $n \log m$ para $m$ operações, enquanto a versão com marcas explícitas gasta na ordem de $m \log m$ [@burckhardt2014, figura 10].

Pisos dizem respeito às hipóteses. Este vale para trocas de estado em uma rede sem garantias. Quando alguém entrega cada operação exatamente uma vez, o contador volta a ser um número só, e o custo muda de endereço: passa a ser de quem garante a entrega. Quando existe um servidor que distribui e recolhe identificadores, o número de pessoas que conta é o das que estão ativas agora, e não o das que já passaram por ali [@almeida2024, p. 27-29].

## Um documento de verdade é um tipo dentro de outro

Ninguém replica um conjunto solto. Replica-se uma lista de tarefas em que cada tarefa tem título, responsável, situação e comentários. A boa notícia é que semirreticulados se compõem. O par de dois deles, juntado parte a parte, é outro. Um mapa que leva cada chave a um semirreticulado, juntado chave a chave, também [@almeida2024, p. 17]. Já usamos as duas construções: o contador é um mapa de pessoas para números, e o conjunto de pontos é um par de conjuntos.

A má notícia aparece quando se apaga uma chave que tem algo dentro. Ana marca a tarefa "comprar mangueira" como feita. Beto, sem saber, apaga a tarefa inteira. Preguiça descreve três respostas, todas convergentes [@preguica2018, p. 9-12]:

- **Apagar é zerar o que havia.** Some tudo o que Beto viu, e sobra só o que Ana fez em paralelo.
- **Apagar vence.** Nada sobra, nem o trabalho paralelo.
- **Mudar vence.** A mudança de Ana ressuscita a tarefa inteira.

A primeira é a mais comum em mapas aninhados e produz o resultado mais estranho. No tipo de dado JSON de Kleppmann e Beresford, uma tarefa apagada por um lado e marcada como feita pelo outro termina como um item que tem a marca "feita" e não tem título. Os autores reconhecem a surpresa e observam que talvez fosse melhor descartar uma das mudanças para preservar o formato esperado, algo que deixam para trabalho futuro [@kleppmann2017json, p. 6].

O programa reproduz o caso com a primeira política. Cada campo guarda seus pontos; apagar a tarefa retira os pontos vistos.

```python rodar
def unir(a, b):
    (va, sa), (vb, sb) = a, b
    vivos = {c for c in va | vb if (c in va or c[0] not in sa) and (c in vb or c[0] not in sb)}
    return vivos, sa | sb


def escrever(estado, ponto, campo, valor):
    vivos, vistos = estado
    return {c for c in vivos if c[1] != campo} | {(ponto, campo, valor)}, vistos | {ponto}


def ler(estado):
    return {campo: valor for _, campo, valor in sorted(estado[0])}


vazio = (set(), set())
tarefa = escrever(escrever(vazio, "caio1", "título", "comprar mangueira"), "caio2", "feita", "não")
ana = escrever(tarefa, "ana1", "feita", "sim")
beto = (set(), tarefa[1])
print("Ana vê: ", ler(ana))
print("Beto vê:", ler(beto))
print("juntas: ", ler(unir(ana, beto)))
```

O programa que lê essa tarefa precisa estar preparado para um título ausente, mesmo que nenhuma tela permita criar tarefa sem título. É a versão concreta de um aviso geral: **a composição preserva a convergência e não preserva o formato**. As saídas usuais são três. Marcar a tarefa como apagada em um campo próprio, em vez de removê-la. Tratar a tarefa inteira como um valor só, quando seus campos sempre mudam juntos. Ou validar na leitura e esconder o que estiver incompleto.

Por isso, a decisão que mais pesa ao adotar uma biblioteca é onde passam as fronteiras dos valores, e ela vem antes do algoritmo. Um endereço com rua, número e cidade em três campos independentes pode juntar a rua de uma pessoa com a cidade de outra. O mesmo endereço em um registro único perde uma das edições, mas nunca inventa um lugar que não existe.

## Onde isso já roda

O levantamento de Almeida lista bancos que oferecem esses tipos prontos, como Riak e Redis, a biblioteca Akka para sistemas de atores, o índice de eventos Roshi, da SoundCloud, e aplicações de jogos e apostas construídas sobre eles. Na edição de texto, cita Automerge e Yjs [@almeida2024, p. 29-31]. É um retrato da época do artigo, com produtos que podem ter mudado. Repare no padrão: quase sempre são contadores, conjuntos e mapas em bancos distribuídos entre regiões, ou documentos editados por pessoas. São os dois lugares em que esperar pela rede custa mais do que explicar uma política de conflito.

## Testar todas as conversas curtas

As provas falam do desenho. O código que você escreveu pode ser outro. Uma técnica barata compara a implementação com um **modelo ingênuo**: um segundo programa, lento e óbvio de conferir, que guarda todos os eventos e responde aplicando a especificação ao pé da letra. A especificação de "acrescentar vence" cabe em uma linha: o item está presente se existe um acréscimo conhecido que nenhuma retirada conhecida tinha visto [@preguica2018, p. 6].

O programa gera todos os roteiros de até cinco passos entre duas cópias, com três ações cada: pôr, tirar e juntar o estado da outra. Depois confere as duas implementações contra o modelo.

```python rodar
from itertools import product

acoes = [(quem, oque) for quem in "AB" for oque in ("pôr", "tirar", "juntar")]


def discorda(roteiro, usa_vistos):
    vivos = {"A": set(), "B": set()}
    vistos = {"A": set(), "B": set()}
    sabe = {"A": set(), "B": set()}
    eventos = {}
    for n, (eu, oque) in enumerate(roteiro):
        outra = "B" if eu == "A" else "A"
        if oque == "juntar":
            if usa_vistos:
                vivos[eu] = (
                    (vivos[eu] & vivos[outra])
                    | (vivos[eu] - vistos[outra])
                    | (vivos[outra] - vistos[eu])
                )
            else:
                vivos[eu] = vivos[eu] | vivos[outra]
            vistos[eu] = vistos[eu] | vistos[outra]
            sabe[eu] = sabe[eu] | sabe[outra]
        else:
            eventos[n] = (oque, set(sabe[eu]))
            sabe[eu] = sabe[eu] | {n}
            vivos[eu] = {n} if oque == "pôr" else set()
            vistos[eu] = vistos[eu] | ({n} if oque == "pôr" else set())
        retirados = {p for e in sabe[eu] if eventos[e][0] == "tirar" for p in eventos[e][1]}
        modelo = any(eventos[e][0] == "pôr" and e not in retirados for e in sabe[eu])
        if bool(vivos[eu]) != modelo:
            return True
    return False


def conferir(usa_vistos):
    total, achados = 0, []
    for tamanho in range(1, 6):
        for roteiro in product(acoes, repeat=tamanho):
            total += 1
            if discorda(roteiro, usa_vistos):
                achados.append(roteiro)
    return total, achados


for nome, usa_vistos in (("com vistos", True), ("só une os vivos", False)):
    total, achados = conferir(usa_vistos)
    print(f"{nome}: {len(achados)} de {total} roteiros discordam do modelo")
    if achados:
        print("  o mais curto:", ", ".join(f"{q} {a}" for q, a in achados[0]))
```

A implementação errada passa em mais de 98% dos roteiros, e é isso que a torna perigosa: um teste escrito à mão, com um exemplo bonito, provavelmente a aprovaria. O roteiro mais curto que a derruba é a história da luva. Em projetos maiores, bibliotecas de teste por propriedades sorteiam roteiros longos e encurtam sozinhas o que falhar. O princípio é o mesmo, e as ferramentas de prova que veremos adiante continuam de onde a enumeração para.

## Estado e operação são equivalentes, com letras pequenas

O artigo fundador mostra que cada forma pode imitar a outra [@shapiro2011, seção 3.2]. De estado para operação, a mensagem é o estado novo e o efeito é a junção. De operação para estado, o estado é o conjunto de operações conhecidas, e juntar é unir conjuntos e aplicar o que ficou pronto.

Por mais de uma década, isso foi citado para transportar provas de um lado a outro. Em 2025, Liittschwager, Castello, Tsampas e Kuper observaram que a palavra "imitar" nunca tinha sido definida com precisão nesse contexto, já que as duas formas pedem coisas diferentes da rede. Eles a formalizaram como uma simulação entre sistemas de transição e delimitaram quais propriedades passam de um lado para o outro [@liittschwager2025, p. 1]. Para quem escolhe uma biblioteca, a lição prática é que "equivalente" fala do que se observa ao consultar. Memória, tráfego e tolerância a mensagens perdidas não são preservados.

Entre os dois polos há ainda a forma puramente operacional, de Baquero, Almeida e Shoker. A mensagem leva só a operação, sem nada calculado a partir do estado, e a camada de entrega informa duas coisas: a relação de causa entre mensagens e quando uma mensagem se tornou **causalmente estável**, isto é, quando mais nada concorrente a ela pode chegar. Nesse momento, os carimbos dela podem ser descartados, e o dado vira um conjunto comum [@baquero2017, p. 8-9].

# quebre
## Cada parte respeita a regra, e a soma a viola

A soma em dobro das mudas é um defeito da união. O próximo não é. Aqui a união está perfeita, as cópias ficam iguais e o resultado é proibido.

A horta tem 10 sacos de adubo. Cada tablet confere o estoque antes de retirar 8.

```python rodar
def valor(e):
    return e["base"] + sum(e["mais"].values()) - sum(e["menos"].values())


def unir(a, b):
    lados = {c: {k: max(a[c][k], b[c][k]) for k in a[c]} for c in ("mais", "menos")}
    return {"base": a["base"], **lados}


def novo():
    return {"base": 10, "mais": {"A": 0, "B": 0}, "menos": {"A": 0, "B": 0}}


a, b = novo(), novo()
for estado, quem in ((a, "A"), (b, "B")):
    if valor(estado) >= 8:
        estado["menos"][quem] += 8
print("cada uma vê:", valor(a), valor(b), "| juntas:", valor(unir(a, b)))

cota = {"A": 5, "B": 5}
a, b = novo(), novo()
for pedido in (8, 4):
    for estado, quem in ((a, "A"), (b, "B")):
        pode = cota[quem] - estado["menos"][quem] >= pedido
        if pode:
            estado["menos"][quem] += pedido
        print(quem, pedido, "retirou" if pode else "recusou")
print("juntas:", valor(unir(a, b)))
```

Na primeira metade, os dois lados conferiram e os dois estavam certos com o que sabiam. O estoque foi a −6. Bailis e colegas deram nome à propriedade que faltou.

::: definicao Confluência com respeito a uma regra
Um conjunto de transações é confluente com respeito a uma regra $I$ quando, partindo de um estado comum que respeita $I$, quaisquer duas sequências de transações que mantêm $I$ em cada lado podem ser juntadas em um estado que também respeita $I$ [@bailis2014].
:::

::: teorema Sem confluência, alguém espera
Se um sistema aceita transações em cada cópia sem falar com as outras, converge e nunca mostra um estado que viole $I$, então as transações são confluentes com respeito a $I$. A recíproca também vale [@bailis2014, teorema 1].
:::

::: demonstracao
Mostramos a primeira direção pelo contrário. Suponha que não haja confluência: existem um estado inicial válido e duas sequências, $P$ e $Q$, válidas cada uma do seu lado, cuja junção viola $I$.

Coloque o estado inicial em duas cópias e corte a rede. Na primeira chegam os pedidos de $P$; na segunda, os de $Q$. O que a primeira cópia observa é idêntico ao que observaria se $Q$ nunca tivesse existido. Nesse outro mundo, aceitar $P$ é correto, e um sistema que não espera precisa aceitar. O mesmo vale para a segunda cópia. As duas aceitam.

Religue a rede. A convergência obriga as cópias a chegar à junção, e a junção viola $I$. Para evitar isso, uma das cópias teria de esperar, recusar um pedido válido ou nunca igualar.

Na outra direção, se há confluência, cada cópia confere a regra localmente e junta à vontade: por definição, nenhuma junção de estados válidos com origem comum é inválida.
:::

**O teorema é útil porque troca uma discussão vaga ("precisamos de consistência forte?") por uma conferência, regra a regra.** A tabela resume parte da classificação dos autores e acrescenta exemplos desta aula.

| Regra | Operação | Confluente? | Exemplo na horta |
|---|---|---|---|
| Valor único, escolhido pela pessoa | inserir | Não | Dois canteiros batizados de "Sol" |
| Valor único, gerado pelo sistema | inserir | Sim | Identificador com o nome do tablet |
| Numeração em sequência, sem buracos | inserir | Não | Recibos 1, 2, 3 |
| Referência a algo que existe | inserir | Sim | Tarefa ligada a um canteiro |
| Referência a algo que existe | apagar o alvo | Não | Apagar o canteiro enquanto alguém cria a tarefa |
| Saldo acima de um piso | aumentar | Sim | Chegou adubo |
| Saldo acima de um piso | diminuir | Não | Retirar adubo |

Os autores aplicaram a análise ao TPC-C, um teste padrão de bancos de dados. Dez das doze regras de consistência são confluentes. As duas que sobram pedem numeração em sequência [@bailis2014, seção 6]. O resultado enfraquece duas posições extremas: a de que todo sistema de negócio precisa coordenar tudo, e a de que CRDTs dispensam coordenação.

## Cotas compram autonomia com antecedência

A segunda metade do programa mostra a saída clássica para limites numéricos. Os 10 sacos viram direitos, repartidos antes: 5 para cada tablet. Cada um gasta só o que tem. O estoque nunca fica negativo, e ninguém precisou perguntar nada.

Repare no custo. Os dois tablets recusaram um pedido de 8 com 10 sacos no galpão. A regra está protegida, e uma venda possível foi perdida. Balegas e colegas transformaram a ideia em um CRDT, o contador limitado: uma matriz registra direitos criados e transferidos, um vetor registra direitos gastos, e a transferência acontece em segundo plano, fora do caminho do pedido [@balegas2015, p. 3-4]. A coordenação não desapareceu. Mudou para um momento em que ninguém está esperando.

```svg alt="Dez sacos divididos em dois grupos de cinco, um para cada tablet; cada tablet gasta os seus; uma seta entre os grupos mostra a transferência de direitos" legenda="Cada saco é um direito de retirar. A soma dos direitos nunca passa do estoque, então nenhuma combinação de retiradas o deixa negativo."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><rect x="16" y="40" width="164" height="112" rx="10" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><rect x="220" y="40" width="164" height="112" rx="10" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="98" y="30" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">tablet A: 5</text><text x="302" y="30" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">tablet B: 5</text><g fill="#34d399"><rect x="30" y="56" width="24" height="34" rx="6"/><rect x="60" y="56" width="24" height="34" rx="6"/><rect x="90" y="56" width="24" height="34" rx="6"/><rect x="120" y="56" width="24" height="34" rx="6"/></g><rect x="30" y="102" width="24" height="34" rx="6" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 3"/><text x="66" y="125" font-size="15" fill="#a9b7c6">gasto</text><g fill="#34d399"><rect x="234" y="56" width="24" height="34" rx="6"/><rect x="264" y="56" width="24" height="34" rx="6"/><rect x="294" y="56" width="24" height="34" rx="6"/><rect x="324" y="56" width="24" height="34" rx="6"/><rect x="234" y="102" width="24" height="34" rx="6"/></g><path d="M216 178 H184" stroke="#c084fc" stroke-width="3"/><path d="M184 178l10-6v12z" fill="#c084fc"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M216 178 H184"/></circle><text x="200" y="206" font-size="15" fill="#c084fc" text-anchor="middle">passar direitos: só isso pede conversa</text></svg>
```

## A união está certa e a pergunta foi feita cedo demais

Laddad e colegas contam o caso da batata e do carro. A pessoa põe uma batata e um carro esportivo no carrinho, tira o carro e fecha a compra. Os conjuntos de postos e tirados convergem sem falha. Se o fechamento chegar a uma cópia antes da retirada, a compra sai com o carro [@laddad2022, p. 1].

O programa percorre todas as ordens de chegada e procura respostas que o sistema precise desdizer.

```python rodar
from itertools import permutations

mensagens = [("pôs", "batata"), ("pôs", "carro"), ("tirou", "carro")]


def responder(chegou):
    postos = {item for tipo, item in chegou if tipo == "pôs"}
    tirados = {item for tipo, item in chegou if tipo == "tirou"}
    return postos - tirados, len(postos) + len(tirados) >= 2


desdiz_lista = desdiz_limite = 0
for ordem in permutations(mensagens):
    vistas = [responder(ordem[:k]) for k in range(4)]
    pares = list(zip(vistas, vistas[1:]))
    desdiz_lista += any(not antes[0] <= depois[0] for antes, depois in pares)
    desdiz_limite += any(antes[1] and not depois[1] for antes, depois in pares)
print("ordens em que a lista desdiz o que mostrou: ", desdiz_lista, "de 6")
print("ordens em que o limite desdiz o que mostrou:", desdiz_limite, "de 6")
```

A pergunta "o que está no carrinho?" usa uma subtração, e cada retirada nova pode encolher a resposta. A pergunta "já houve pelo menos duas ações?" só pode passar de não a sim. Nela, quem responde sim com informação parcial já está certo.

A diferença tem um teorema por trás. O CALM diz que um programa tem implementação distribuída consistente e sem coordenação se, e somente se, é monotônico: mais entrada nunca retira algo da saída [@hellerstein2020, p. 3]. Laddad e colegas o aplicam às leituras de CRDTs. Consultas monotônicas podem ser respondidas por qualquer cópia, na hora. As outras precisam coordenar ou aceitar uma resposta que talvez mude [@laddad2022, p. 3-4]. A frase que eles usam para resumir o estado atual é dura: a garantia vale enquanto ninguém olha.

Para o projeto, a consequência é separar o que se **mostra** do que se **decide**. Mostrar a lista com a última informação é ótimo. Emitir nota, cobrar cartão e liberar acesso são decisões, e pedem um ponto de fechamento: uma mensagem que diga "fechei tendo visto estas mudanças", ou um único lugar que feche.

## A última gravação vence, mas quem decide qual foi a última?

Beto lê "sábado", conversa com a equipe e corrige para domingo um minuto depois. O relógio do tablet dele está cinco minutos atrasado.

```python rodar
erro = {"ana": 0, "beto": -300}


def gravar(quem, segundo, valor):
    return (segundo + erro[quem], quem, valor)


def gravar_depois_de(visto, quem, segundo, valor):
    return (max(segundo + erro[quem], visto[0] + 1), quem, valor)


primeiro = gravar("ana", 1000, "mutirão no sábado")
print("só a hora:       ", max(primeiro, gravar("beto", 1060, "mutirão no domingo"))[2])
print(
    "hora e o que leu:",
    max(primeiro, gravar_depois_de(primeiro, "beto", 1060, "mutirão no domingo"))[2],
)
```

A correção de Beto sumiu, em silêncio, em todas as cópias. É a anomalia que o RFC de 1975 previu [@johnson1975, p. 9]. A segunda linha mostra a defesa: o carimbo novo é sempre maior do que qualquer carimbo já lido. Isso protege quem corrige algo que viu. Não protege duas gravações concorrentes, em que uma das duas é descartada mesmo com relógios perfeitos. Esse descarte é a política do tipo, e não um acidente. Se as duas importam, a escolha errada foi o tipo.

## O tablet restaurado conta de menos

Contadores e pontos dependem de um nome por cópia. O que acontece se o nome for reaproveitado?

```python rodar
def unir(a, b):
    return {k: max(a.get(k, 0), b.get(k, 0)) for k in a | b}


segunda = {"tablet1": 40, "tablet2": 12}
quarta = {"tablet1": 55, "tablet2": 20}

restaurado = dict(segunda)
restaurado["tablet1"] += 9
print("mesmo nome:", sum(unir(restaurado, quarta).values()))

restaurado = segunda | {"tablet1b": 9}
print("nome novo: ", sum(unir(restaurado, quarta).values()))
```

O tablet 1 quebrou e voltou com a cópia de segurança de segunda-feira. Ele contou mais 9 mudas sobre 40, chegou a 49 e encontrou na nuvem o próprio 55. O maior é 55, e as 9 mudas evaporaram. Com nome novo, o total é 84. A regra vale para qualquer CRDT que use nomes: restaurar um disco, clonar uma máquina virtual ou copiar a pasta do aplicativo para outro celular cria **duas cópias com a mesma identidade**. As provas supõem que isso não acontece. Quem opera precisa garantir: identidade nova a cada restauração.

## O mapa de 24 linhas

Voltemos ao desafio da parte de previsão. Duas gravações concorrentes na mesma chave, com carimbos 1 e 2. Uma pessoa vê a segunda e a apaga. O programa percorre as ordens que respeitam a causa: apagar 2 vem sempre depois de gravar 2.

```python rodar
from itertools import permutations


def antigo(estado, op):
    tipo, carimbo, valor, _ = op
    if tipo == "apaga":
        return {par for par in estado if par[0] != carimbo}
    if all(par[0] < carimbo for par in estado):
        return {(carimbo, valor)}
    return estado


def corrigido(estado, op):
    tipo, carimbo, valor, vistos = op
    fica = {par for par in estado if par[0] not in vistos}
    return fica | {(carimbo, valor)} if tipo == "grava" else fica


g1, g2 = ("grava", 1, "chá", set()), ("grava", 2, "café", set())
apaga = ("apaga", 2, None, {2})

for nome, efeito in (("antigo", antigo), ("corrigido", corrigido)):
    for ordem in permutations([g1, g2, apaga]):
        if ordem.index(apaga) > ordem.index(g2):
            estado = set()
            for op in ordem:
                estado = efeito(estado, op)
            print(f"{nome:<10}", " ".join(f"{o[0]}{o[1]}" for o in ordem), "->", sorted(estado))
```

No mapa antigo, a cópia que recebe `grava2` primeiro joga fora `grava1`, porque o carimbo é menor. Se a retirada de 2 chega antes de `grava1`, não há mais nada maior guardado, e o chá é aceito. Duas cópias com as mesmas três mensagens terminam diferentes, uma vazia e outra com chá.

O defeito está em **esquecer que se descartou**. A versão corrigida guarda as duas gravações concorrentes e mostra a maior; cada gravação leva a lista das que ela substitui [@kleppmann2022bug, p. 6]. Em sua tese, Kevin De Porre refez o caso com o VeriFx, uma linguagem que tenta provar a convergência e devolve um contraexemplo quando não consegue. A ferramenta achou o mesmo contraexemplo e provou a versão corrigida [@deporre2022, p. 190-191]. Ele também encontrou um conjunto publicado cuja definição estava incompleta: uma das duas leituras possíveis diverge [@deporre2022, p. 184-189]. Dos 37 tipos do estudo, só um ficou sem veredito automático, justamente uma sequência, por causa da inserção recursiva.

A lição de método é modesta e eficaz: antes de confiar em um tipo novo, escreva o programa que percorre todas as ordens de três ou quatro operações. Não prova nada para casos grandes. Teria achado este erro em um segundo.

## Mover é mais do que tirar e pôr

Ana move a pasta B para dentro de A. Ao mesmo tempo, Beto move A para dentro de B. Cada movimento é válido sozinho.

```python rodar
from itertools import permutations


def acima(pai, pasta):
    while pasta in pai:
        pasta = pai[pasta]
        yield pasta


def aplicar(movimentos, conferir):
    pai = {"A": "raiz", "B": "raiz"}
    for _, pasta, destino in movimentos:
        if not (conferir and (pasta == destino or pasta in acima(pai, destino))):
            pai[pasta] = destino
    return dict(sorted(pai.items()))


movimentos = (1, "B", "A"), (2, "A", "B")
for ordem in permutations(movimentos):
    print("sem conferir:   ", aplicar(ordem, False))
for ordem in permutations(movimentos):
    print("conferindo:     ", aplicar(ordem, True))
for ordem in permutations(movimentos):
    print("refaz em ordem: ", aplicar(sorted(ordem), True))
```

Sem conferir, A está em B e B está em A: um laço solto, fora da raiz. Conferindo na chegada, cada cópia recusa um movimento diferente, e elas divergem. A solução de Kleppmann, Mulligan, Gomes e Beresford é guardar um registro com carimbos: ao receber um movimento antigo, a cópia desfaz os mais novos, aplica o antigo e refaz os outros, recusando de novo os que criariam laço. O resultado é o mesmo que aplicar tudo na ordem dos carimbos [@kleppmann2022move, p. 5-6].

Os autores testaram o cenário em dois serviços comerciais de arquivos. Mover a mesma pasta para dois lugares fez um deles duplicá-la, e o cruzamento de A e B levou o outro a uma mensagem de erro [@kleppmann2022move, p. 2-3]. São testes de anos atrás em produtos que mudam; o que envelhece devagar é o tipo de defeito. A solução também tem preço: em três continentes, a replicação por máquina de estados teve cerca de quatro vezes mais vazão, enquanto o algoritmo tinha latência até cem mil vezes menor [@kleppmann2022move, p. 2].

## Duas versões do programa, duas uniões

Todas as provas desta aula supõem que as cópias executam **a mesma** função de juntar. Em aparelhos que passam semanas desligados, isso deixa de ser verdade no primeiro lançamento. Se a versão 2 trata prioridade como número e a versão 1 como texto, ou se a versão 2 muda a política de uma lista, duas cópias com as mesmas mudanças podem mostrar documentos diferentes sem que nenhuma mensagem tenha se perdido.

Litt, van Hardenberg e Henry estudaram o problema em um programa colaborativo de acompanhamento de tarefas e propõem lentes: traduções nos dois sentidos entre formatos, aplicadas na leitura, de modo que versões diferentes possam editar o mesmo documento [@litt2020]. Os autores apresentam o trabalho como protótipo de pesquisa. Enquanto a ideia amadurece, três regras reduzem o risco. Trate a função de juntar como formato de arquivo, que não muda sem número de versão. Acrescente campos em vez de mudar o tipo dos que existem. E faça a cópia antiga recusar com clareza um documento que não entende, em vez de juntá-lo pela metade.

## Duas mudanças que só fazem sentido juntas

Beto transfere 3 sacos do canteiro Norte para o Sul: diminui um contador e aumenta outro. Cada contador é um CRDT correto. Se uma cópia recebe só a primeira metade, ela mostra, por um tempo, 3 sacos a menos na horta.

A convergência não ajuda, porque trata de cada objeto. O que falta é **atomicidade**: ou aparecem as duas mudanças, ou nenhuma. O SwiftCloud, de Zawirski e colegas, mostra que isso é compatível com cópias que não esperam: transações leem de um retrato causalmente consistente, as mudanças de cada uma se tornam visíveis juntas, e as concorrentes são unidas em vez de abortadas [@zawirski2013, p. 3-6 do arquivo]. O sistema paga em atualidade. Para sobreviver à queda de um centro de dados, ele prefere servir uma versão um pouco antiga, já copiada em vários lugares, a uma nova que poderia sumir [@zawirski2013, p. 13-14 do arquivo].

Em uma biblioteca de documentos, a versão caseira é pôr no mesmo documento o que muda junto e aplicar as mudanças em um único bloco. Se as duas metades moram em documentos separados, a tela precisa admitir o intervalo. E atomicidade continua não sendo regra de negócio: duas transferências concorrentes podem esvaziar o canteiro Norte abaixo de zero, cada uma perfeitamente atômica.

## Quando é seguro jogar o risco fora

Marcas de retirada podem ser descartadas quando nenhuma mensagem anterior a elas ainda pode chegar. O RFC de 1975 já dava o método: cada máquina informa até onde ouviu cada uma das outras, e uma entrada apagada sai quando todas confirmaram algo mais novo [@johnson1975, p. 8]. É a mesma ideia da estabilidade causal.

O calcanhar é a palavra *todas*. Um tablet esquecido em uma gaveta impede o descarte para sempre. Shapiro e colegas notam que essa limpeza não precisa de consenso, mas só avança se nenhum processo tiver parado, e consideram isso aceitável porque a limpeza não afeta a correção [@shapiro2011, seção 4.2]. Na prática, alguém decide um prazo: depois de noventa dias, o tablet ausente é expulso e precisa recomeçar de uma cópia nova. Essa decisão é uma troca de garantia por espaço, e deve aparecer no projeto com nome e dono. Se o tablet expulso voltar e for aceito como se nada tivesse acontecido, a luva reaparece.

Jim Bauwens, em sua tese, aproveita as confirmações de entrega para descobrir mais cedo que uma operação ficou estável e adapta o mecanismo a redes em que cópias entram durante a execução [@bauwens2024, p. 4-5 do arquivo]. A saída de cópias ainda aparece ali como caso que pode pedir coordenação explícita [@bauwens2024, p. 170 do arquivo].

## Um participante que mente quebra a premissa

As provas supõem que todos seguem o protocolo. Uma cópia maliciosa, ou apenas com defeito, pode mandar duas mudanças diferentes com o mesmo identificador: uma para Ana, outra para Beto. Os vetores de versão das duas ficam idênticos, cada uma acha que já sabe tudo, e elas divergem sem nunca perceber [@kleppmann2022bft, p. 3].

A correção proposta por Kleppmann é identificar cada mudança pelo resumo criptográfico do seu conteúdo e das mudanças de que ela depende, como faz o Git. Mudar o conteúdo muda o nome. Com isso, a convergência se mantém com qualquer quantidade de participantes desonestos, ao contrário do consenso, que exige menos de um terço [@kleppmann2022bft, p. 1-5]. O autor apresenta a suficiência do método para CRDTs em geral como conjectura. Sanjuán e colegas chegam à mesma estrutura por outro caminho, o de sincronizar redes muito grandes e instáveis [@sanjuan2020].

Kleppmann e Howard fecham o círculo com a confluência. Um banco entre pares pode manter suas regras com qualquer número de participantes desonestos se, e somente se, as transações são confluentes com respeito a elas [@kleppmann2020bec, teorema 3.1]. A mesma propriedade separa o que dispensa espera e o que dispensa confiança. Uma moeda digital falha no teste, porque gastar não é confluente. E convergir com quem mente não significa obedecer a quem manda: controle de acesso continua sendo outro problema.

## Cópias iguais, texto sem sentido

Dois jardineiros reescrevem a mesma instrução. Um troca "regar de manhã" por "regar à noite"; outro acrescenta "antes do sol forte". As cópias convergem para uma frase que ninguém escreveu. Chamamos isso de **conflito semântico**: a estrutura está íntegra e o sentido não.

Há pouca medição disso. Um estudo recente pôs agentes de inteligência artificial para programar em paralelo sobre um documento CRDT, em 600 execuções de seis tarefas. Todas convergiram, e uma inspeção que o autor chama de preliminar sugere de 5% a 10% de conflitos semânticos [@pugachev2025, p. 1]. É um trabalho de um autor só, depositado sem revisão por pares, com qualidade avaliada por outro modelo e sem comparação humana. Serve para mostrar que o fenômeno existe mesmo com convergência total, e não para estimar sua frequência entre pessoas.

O projeto do produto responde melhor que o algoritmo: mostrar quem mais está editando, destacar o que mudou enquanto a pessoa estava fora, guardar versões. Um dado que nunca pede ajuda precisa de uma tela que conte o que ele decidiu.

# agora
## Exercícios, do aquecimento à prova de qualificação

::: exercicio Quais destas funções juntam cópias?
Para cada uma, diga quais das três leis valem e, se todas valerem, que atualizações seriam permitidas: (a) o menor de dois números; (b) a interseção de dois conjuntos; (c) colar um texto no fim do outro; (d) o "e" lógico; (e) o maior divisor comum de inteiros positivos.
:::

::: solucao
(a) Todas valem. "Saber mais" significa ser menor, e só se pode diminuir. Serve para "o menor preço já visto".

(b) Todas valem. Saber mais é ter menos itens. As atualizações só podem retirar. Serve para "horários em que todos ainda podem", desde que a lista inicial seja a mesma em todas as cópias.

(c) Só a associatividade. "ab" e "ba" diferem, e "aa" difere de "a".

(d) Todas valem. Falso está acima de verdadeiro, e a única mudança é de verdadeiro para falso. Serve para "ainda está válido".

(e) Todas valem. A ordem é a divisibilidade invertida: $x \sqsubseteq y$ quando $y$ divide $x$. As atualizações trocam o número por um divisor dele. Ninguém precisa disso na horta, e o exemplo lembra que semirreticulado não é sinônimo de conjunto.
:::

::: exercicio O contador que zera
O mutirão quer zerar a contagem no fim da semana, sem perder mudas plantadas por quem estava sem ligação. Por que zerar com um terceiro contador, "valor na hora de zerar", não funciona quando duas pessoas zeram ao mesmo tempo? Proponha um projeto que funcione.
:::

::: solucao
Suponha contagem 8. Ana e Beto zeram ao mesmo tempo, e cada um registra "descontar 8" na própria linha. Juntando, desconta-se 16, e a contagem vai a −8.

O desconto precisa dizer *o que* foi descontado, e não quanto. Dê um ponto a cada plantio e use a estrutura de vivos e vistos. Zerar remove dos vivos os pontos que a pessoa vê. Duas pessoas zerando removem os mesmos pontos, uma vez só. Um plantio feito longe tem um ponto que ninguém viu, e sobrevive.

```python rodar
def unir(a, b):
    (va, sa), (vb, sb) = a, b
    vivos = {
        p: q for p, q in (va | vb).items() if (p in va or p not in sa) and (p in vb or p not in sb)
    }
    return vivos, sa | sb


def plantar(estado, ponto, mudas):
    return estado[0] | {ponto: mudas}, estado[1] | {ponto}


def zerar(estado):
    return {}, estado[1]


inicio = plantar(plantar(({}, set()), ("ana", 1), 5), ("beto", 1), 3)
ana, beto = zerar(inicio), zerar(inicio)
caio = plantar(inicio, ("caio", 1), 4)
final = unir(unir(ana, beto), caio)
print("dois zeram, Caio plantou 4:", sum(final[0].values()))
```

Almeida chama essa semântica de cancelamento do observado, e aponta o zerar como o exemplo que melhor mostra seu valor: dá para colher a contagem de tempos em tempos sem perder nenhum incremento [@almeida2024, p. 9].
:::

::: exercicio Duas gravações com o mesmo carimbo
Mostre que os pares (carimbo, valor), com o maior par como junção, formam um semirreticulado quando os valores têm uma ordem total. Depois diga o que acontece quando dois aparelhos geram o mesmo carimbo com valores diferentes e o código compara só o carimbo.
:::

::: solucao
A comparação de pares pelo primeiro elemento e, no empate, pelo segundo é uma ordem total. Em uma ordem total, o menor limite superior de dois elementos é o maior deles, que sempre existe. Logo há junção.

Se o código compara só o carimbo, empates são resolvidos por quem chegou primeiro ou por último. Duas cópias que recebem os dois valores em ordens opostas ficam diferentes para sempre, porque nenhuma mensagem futura com aquele carimbo reabrirá a questão. É a quinta linha do teste das leis: ordem falsa, agrupamento e repetição verdadeiros. O identificador do aparelho no carimbo evita o empate.
:::

::: exercicio Regra a regra
Classifique cada regra como confluente ou não e proponha a coordenação mais barata para as que não forem: (a) todo canteiro tem ao menos uma pessoa responsável; (b) o orçamento do mês não passa de um teto; (c) nenhuma tarefa concluída volta a ficar aberta; (d) cada pessoa tem no máximo um armário; (e) toda foto pertence a um canteiro que já foi cadastrado, e canteiros nunca são apagados.
:::

::: solucao
(a) Não. Com duas responsáveis, cada cópia pode retirar uma diferente, vendo a outra. Coordenação barata: só o tablet que "guarda" o canteiro pode retirar a penúltima responsável.

(b) Não, pelo argumento do adubo. Cotas por aparelho, com transferência.

(c) Sim. Concluir é um "ou" lógico, que só sobe.

(d) Não, se cada cópia pode dar um armário. A versão confluente é trocar a regra: permitir dois e mostrar o excesso para alguém resolver. Muitas regras de negócio aceitam essa troca, quando existe um pedido de desculpas possível.

(e) Sim. Inserir com referência é confluente se nada é apagado, desde que a referência chegue junto ou depois do cadastro. A proibição de apagar fez todo o trabalho.
:::

::: exercicio O conjunto não volta ao começo
Prove: em qualquer conjunto "acrescentar vence" que troca estados, em uma rede que pode repetir e atrasar cartas, o estado depois de pôr e tirar um item é diferente do estado inicial. Conclua algo sobre memória.
:::

::: solucao
Seja $s_0$ o estado inicial e $x$ o estado de uma cópia que pôs a luva; ela mandou $x$ em uma carta. A mesma cópia tira a luva e fica em $s$. Suponha, por absurdo, $s = s_0$.

Entregue a carta atrasada $x$ a essa cópia. A especificação diz que a retirada viu o acréscimo, então a luva não deve aparecer. O estado é $\mathrm{juntar}(s, x)$.

Entregue a mesma carta a uma cópia nova, que nunca soube de nada. A especificação diz que ela deve mostrar a luva. O estado é $\mathrm{juntar}(s_0, x)$.

Se $s = s_0$, os dois estados são iguais e não podem dar respostas diferentes. Contradição.

Conclusão: o conjunto vazio de quem já teve itens carrega memória. Com $k$ acréscimos já vistos e retirados, o argumento se repete entregando cartas de históricos diferentes, e a quantidade de memória cresce ao menos como o logaritmo do número de históricos que precisam ser distinguidos. É a mesma técnica do piso do contador. O vetor de vistos é uma forma quase tão compacta quanto possível de pagar essa conta [@burckhardt2014].
:::

::: exercicio As cotas nunca furam (nível de prova de qualificação)
No contador limitado com piso $K$, a cópia $i$ mantém $R_{ii}$ (direitos que criou), $R_{ij}$ (direitos que passou a $j$) e $U_i$ (direitos que gastou). O valor é $K + \sum_i R_{ii} - \sum_i U_i$. Ela só gasta ou transfere $q$ direitos se o saldo calculado com o que conhece for pelo menos $q$. Prove que o valor nunca fica abaixo de $K$, considerando todas as operações executadas. Depois discuta o que uma cópia com informação parcial vê.
:::

::: solucao
Defina o saldo verdadeiro da cópia $i$:
$$ d_i = R_{ii} + \sum_{j \ne i} R_{ji} - \sum_{j \ne i} R_{ij} - U_i $$
*A soma dos saldos é a folga.* Em $\sum_i d_i$, cada transferência $R_{ij}$ aparece uma vez somando, em $d_j$, e uma vez subtraindo, em $d_i$. Elas se cancelam, e resta $\sum_i R_{ii} - \sum_i U_i$, que é o valor menos $K$. Falta provar que cada $d_i \ge 0$.

*O saldo conhecido é prudente.* Só a cópia $i$ escreve $R_{ii}$, $R_{ij}$ e $U_i$, então ela os conhece com exatidão. As entradas $R_{ji}$ são escritas por outras, só crescem, e $i$ pode estar desatualizada. O saldo que ela calcula é, portanto, menor ou igual a $d_i$.

*Nenhum passo deixa $d_i$ negativo.* Criar direitos aumenta $d_i$. Receber direitos aumenta $d_i$. Gastar ou passar $q$ exige saldo conhecido de pelo menos $q$, logo $d_i \ge q$ antes e $d_i \ge 0$ depois. Como os saldos começam em zero, todos ficam não negativos, e o valor nunca é menor que $K$.

*Informação parcial.* Uma cópia pode conhecer um gasto de $j$ sem conhecer a transferência que o financiou? Trocando estados completos, não: o estado em que $j$ gastou já continha a transferência recebida, e ele viaja inteiro. O que a cópia conhece é um conjunto fechado para trás na relação de causa, e o mesmo argumento, aplicado só às operações desse conjunto, dá valor maior ou igual a $K$. Se alguém trocar estados por deltas sem respeitar causas, essa segunda garantia cai, embora a primeira continue de pé.

*Hipótese escondida.* A prova supõe que duas operações da mesma cópia não rodem ao mesmo tempo sobre o mesmo saldo. Os autores exigem do banco exatamente isso: que cada cópia execute em série as operações de um contador [@balegas2015, p. 5].
:::

## Um roteiro de pesquisa que cabe em dois meses

**Pergunta.** Em listas compartilhadas, com que frequência a política escolhida (acrescentar vence, tirar vence, última gravação vence) muda o que a pessoa vê?

**Por que vale.** As políticas são discutidas por exemplos. Se elas quase nunca discordam, a escolha pode ser feita por simplicidade. Se discordam em situações reconhecíveis, a tela deveria avisar nessas situações.

**Método.** Escreva um gerador de históricos com três parâmetros: quantas pessoas, quanto tempo ficam sem ligação, com que frequência tiram algo que acabou de ser posto. Rode os mesmos históricos sob as três políticas e conte os itens em que elas divergem. Depois substitua o gerador por históricos reais de uma lista do seu grupo, com consentimento e sem nomes.

**Análise.** Decida antes de olhar os dados qual diferença você consideraria relevante. Informe a distribuição, e não só a média: é provável que poucas listas concentrem os casos.

**Ameaças à validade.** O gerador inventa o comportamento que mede. Uma lista de amigos não representa um estoque. E "as políticas discordam" não é "a pessoa ficou insatisfeita"; para isso, seria preciso perguntar.

**O que mudaria a conclusão.** Se a discordância com dados reais ficar fora da faixa obtida com o gerador, o modelo de comportamento está errado, e esse passa a ser o resultado interessante.

# lembrar
## CRDT e OT pagam a mesma conta em moedas diferentes

As duas famílias resolvem o mesmo problema: operações pensadas em um contexto precisam fazer sentido em outro. A diferença está em quando e onde o trabalho acontece.

| Pergunta | CRDT | OT |
|---|---|---|
| O que torna as cópias iguais? | O estado ou o efeito foi desenhado para aceitar qualquer ordem | A operação é reescrita para a ordem em que será aplicada |
| O que se guarda a mais? | Identidades, vetores, marcas, junto do dado | Operações recentes, até ninguém mais poder contradizê-las |
| Quem precisa estar presente? | Ninguém | Quase sempre um servidor que põe as operações em fila |
| Onde mora a dificuldade? | Projetar o tipo e conter os metadados | Escrever transformações corretas para cada par de operações |
| Quem lê o conteúdo? | Só as pontas, se quiser | Quem transforma |

Os defensores de cada lado olham para linhas diferentes. Sun e colegas argumentam que os CRDTs de texto também transformam, ao converter identidades em posições, e que muitas vantagens anunciadas não resistem ao exame dos sistemas reais [@sun2018, p. 1-3]. Gomes e colegas respondem com o histórico: várias transformações publicadas para uso sem servidor se mostraram erradas, inclusive algumas com prova [@gomes2017, p. 22]. As duas críticas acertam alvos distintos. A primeira fala de custo e de adoção; a segunda, de correção sem servidor. Um terceiro caminho apareceu em 2024: Gentle e Kleppmann guardam o histórico de operações com posições, como a OT, e montam uma estrutura de CRDT só na hora de juntar trechos concorrentes, descartando-a depois [@gentle2024, p. 2]. A próxima aula examina os três em um texto.

## O saldo da conta, com a resposta completa

A pergunta de entrevista da primeira passada pede três distinções. Registrar movimentos é confluente: cada lançamento tem identidade, e a união de lançamentos converge. Mostrar o saldo é uma leitura que pode mudar, e a tela deve dizer até quando está atualizada. Impedir que o saldo fique negativo não é confluente, e exige um lugar que decida, uma cota por canal ou a aceitação de que às vezes passa do limite, com uma regra para cobrar depois. Quem responde "CRDT não serve para banco" e quem responde "serve" estão falando de linhas diferentes dessa lista.

Seis perguntas ajudam a decidir antes de adotar um CRDT:

1. As pessoas precisam gravar enquanto estão separadas? Se não, uma versão por registro costuma ser mais barata.
2. Que política de conflito cada campo pede? Escreva o caso concorrente em uma frase e mostre a quem usa.
3. Que regras envolvem mais de uma cópia? Para cada uma, faça o teste da confluência.
4. Que leituras viram decisões? Elas precisam de um ponto de fechamento.
5. Quem cria identidades, e o que acontece ao restaurar uma cópia de segurança?
6. Quando uma cópia ausente é expulsa, e quem avisa a pessoa?

## Problemas em aberto, e como começar a investigá-los

::: aberto Descartar metadados em um grupo aberto
A limpeza segura depende de saber quem são todos. Em redes em que cópias entram e somem, não há essa lista. *Pergunta:* quanto de garantia se perde por megabyte economizado quando se expulsa por prazo? *Método:* simular entradas, saídas e retornos com distribuições medidas, e contar itens que ressuscitam ou trocas completas de estado. *Dado:* registros de presença de um aplicativo real. *Ameaça:* o padrão de ausência de um aplicativo não vale para outro. *Situação:* Bauwens deixa a coleta distribuída com sincronização em segundo plano como trabalho futuro [@bauwens2024, p. 172 do arquivo]; Gomes, Rodrigues e Baquero evitam o histórico por vizinha, com mais idas e voltas [@gomes2025sync]. *Mudaria a conclusão:* um algoritmo com memória limitada e sem lista de participantes, ou a prova de que ele não existe.
:::

::: aberto Leituras seguras que pessoas comuns consigam escrever
Sabe-se quais consultas dispensam coordenação, mas a biblioteca não avisa quando alguém escreve uma que não dispensa. *Pergunta:* uma ferramenta que marca consultas não monotônicas reduz decisões erradas? *Método:* experimento com dois grupos de pessoas programadoras, mesma tarefa, com e sem o aviso. *Dado:* defeitos plantados e encontrados. *Ameaça:* tarefa artificial e efeito de aprendizado. *Situação:* Laddad e colegas propõem a linguagem de consulta e a tratam como agenda de pesquisa [@laddad2022, p. 4-5]. *Mudaria a conclusão:* os dois grupos errarem igual.
:::

::: aberto Provar sem ser especialista
O VeriFx deu um veredito automático para 36 de 37 tipos e parou em uma sequência recursiva [@deporre2022, p. 184-185]. O Katara segue outra direção: recebe o tipo comum e uma regra para os conflitos, e sintetiza um CRDT já verificado [@katara2022, p. 1-2]. *Pergunta:* até onde vão a prova e a síntese automáticas quando há sequências e regras entre objetos? *Método:* ampliar uma coleção pública de tipos, incluindo versões com defeito. *Ameaça:* escolher só tipos que a ferramenta aceita. *Mudaria a conclusão:* prova automática de uma sequência completa sem ajuda humana.
:::

::: aberto Estabilidade e justiça
Se novas operações concorrentes continuam chegando, a ação de uma pessoa pode ser reordenada e perder o efeito repetidas vezes. Kuznetsov, Perion e Tucci-Piergiovanni formalizam esse risco e propõem funções de reconciliação em que um prefixo da história se estabiliza e ninguém fica para trás indefinidamente [@kuznetsov2025, p. 1]. *Pergunta:* quanto a justiça custa em espera, e quem percebe a falta dela? *Método:* medir, em históricos reais, quantas vezes a ação de cada pessoa é desfeita pela junção. *Ameaça:* confundir política ruim com azar. *Mudaria a conclusão:* encontrar que as perdas se distribuem por igual sem nenhum mecanismo.
:::

::: aberto Entender o que o tipo decidiu
Kleppmann diz não conhecer estudo controlado sobre a compreensão desses algoritmos [@kleppmann2022bug, p. 4]. Também falta saber se quem usa o produto prevê o resultado de uma junção. *Pergunta:* diante de uma edição concorrente, o que as pessoas esperam ver? *Método:* apresentar cenários curtos e pedir a previsão antes de mostrar o resultado, como nesta aula. *Dado:* respostas de públicos diferentes, incluindo quem usa leitor de tela. *Ameaça:* a forma de perguntar sugere a resposta. *Mudaria a conclusão:* uma expectativa quase unânime, que viraria requisito.
:::

**Se você guardar uma frase desta aula, que seja esta:** a união prova que as cópias ficarão iguais, e só o projeto pode prometer que elas ficarão certas.
