# ideia
## Dono é quem pode mudar o dado, o formato e o fim dele
A primeira passada disse que cada serviço é o único que lê e grava as próprias tabelas. A palavra **dono** carrega mais do que parece. Vale separar os três direitos que ela reúne.

::: definicao Dono de um dado
O serviço que decide, sozinho: (1) que valores o dado pode ter e quando ele muda; (2) como ele fica guardado, com que nomes e tipos; (3) quando ele deixa de existir. Os outros só conhecem o dado pelo que o dono conta.
:::

A definição é da aula. O padrão que ela descreve foi escrito por Chris Richardson: os dados de um serviço são privados, acessíveis só pela interface dele, e as transações do serviço envolvem apenas o banco dele. O banco passa a ser parte da **implementação**, como uma variável que ninguém de fora enxerga [@richardson].

Os três direitos falham separados. A equipe de clientes da Pedal Livre perdeu o segundo quando viagens leu a tabela dela: já não podia trocar o nome de uma coluna. Se viagens também gravasse ali, o primeiro iria embora. E o terceiro some em silêncio quando outro serviço guarda o código de uma pessoa que foi apagada. Esse último é o menos lembrado, e a parte "Linha a linha" trata dele.

## Três pessoas que parecem donas e não são
Na reunião em que se pergunta "de quem é esta tabela?", três respostas aparecem primeiro. Todas confundem dono com vizinho do dado.

**Quem digita.** O atendente cadastra o plano no balcão, e a tela do balcão pertence a outra equipe. Quem digita fornece o valor. Dono é quem diz se "anual" ainda é um plano válido.

**Quem cuida da máquina.** A equipe de banco de dados faz cópias, ajusta índices e atende de madrugada. Ela guarda o dado e não sabe se um cliente pode ter dois planos.

**Quem mais usa.** Viagens lê o plano 100 mil vezes por mês, e clientes o muda 7 mil. O uso cria interesse, e interesse merece ser ouvido. Só que, se o dono for quem mais lê, a posse muda de mãos cada vez que nasce um leitor maior.

Um teste rápido: imagine que o valor está errado e uma pessoa foi prejudicada. Quem tem o poder e o dever de dizer qual é o certo? Se a resposta for "depende do campo", a tabela provavelmente guarda dois assuntos. A conversa sobre dono costuma ser o lugar em que isso aparece, e [aula:donos] trata do assunto fora do código.

## O padrão junta duas descentralizações
James Lewis e Martin Fowler, no texto de 2014 que popularizou os microsserviços, falam de descentralizar dados em dois sentidos. O primeiro é o **modelo**: a área de vendas e a de suporte enxergam clientes diferentes, e cada uma pode ter o seu. O segundo é o **armazenamento**: cada serviço cuida do próprio banco. Eles notam que muitas empresas preferem um banco só para várias aplicações, e que boa parte dessa preferência vem do jeito como os fornecedores cobram licenças [@lewis2014].

As duas costumam ir juntas e não são a mesma coisa. Dá para separar os bancos e continuar com um modelo só, copiado em dez lugares. É o pior dos dois mundos: o custo da distância e o acoplamento do significado. E dá para ter modelos bem separados dentro de um banco só, com um esquema para cada um. Se você tiver de escolher por onde começar, comece pelo modelo. Quando ele está separado, o banco se separa com muito menos dor.

## Do lado de dentro é agora, do lado de fora é passado
Pat Helland, então na Microsoft, escreveu em 2005 o texto que melhor explica por que a fronteira muda a natureza do dado. Dentro de um serviço, uma transação vê um presente bem definido: tudo o que terminou antes dela, e nada do que está pela metade. Quando o dado sai em uma mensagem, a trava já foi solta. Quem recebe está olhando para o **passado** [@helland2005, p. 3].

Ele compara com a luz de uma estrela distante. Quando você a vê, ela já pode ter mudado. Não existe "ao mesmo tempo" entre dois serviços [@helland2005, p. 3].

Leia de novo a tela da aula com essa lente. "Clientes diz anual, viagens diz avulso" não é um defeito a consertar. É a distância entre dois serviços, tornada visível. O projeto não elimina essa distância. Ele decide quanto dela cada decisão aguenta.

Helland descreve também a solução que a Pedal Livre usa, e a chama de coleção compartilhada. Muitos sistemas querem ver e mudar o cadastro de clientes. Um serviço especial fica com a versão que vale, publica versões de tempos em tempos e recebe **pedidos** de mudança dos outros. Quem decide se o pedido é aceito é ele [@helland2005, p. 6].

## Três cercas, da mais barata à mais cara
Separar bancos não quer dizer comprar servidores. Richardson lista três formas, e a escolha entre elas costuma ser pulada [@richardson].

| Cerca | O que separa | O que continua junto | Quando começa a doer |
|---|---|---|---|
| Tabelas de cada um, no mesmo esquema | O combinado | Tudo o mais | No primeiro atalho |
| Um esquema e uma credencial por serviço | Quem pode ler e gravar | Máquina, memória, cópia de segurança, manutenção | Quando um vizinho pesa no outro |
| Um servidor por serviço | Também a máquina e a falha | A rede e as pessoas | Na conta e no plantão |

A segunda cerca é a escolhida na aula. No PostgreSQL ela é quase o comportamento de fábrica: quem não é dono de um esquema não acessa nada dentro dele até o dono conceder o uso [@pgschemas]. Richardson avisa que sem uma barreira dessas a tentação de pular a interface sempre vence [@richardson]. Como medir quem já pulou é assunto de [aula:bancocomum].

O que a segunda cerca **não** compra costuma surpreender. Uma consulta pesada de um serviço ainda atrasa o outro. Uma parada do servidor para os dois. Em troca, ela guarda uma vantagem discreta: a cópia de segurança dos dois é feita junto, no mesmo instante. Quem vai para servidores separados perde isso, e [aula:poliglota] mostra o tamanho da perda.

A terceira cerca tem um preço que a conta da nuvem mostra bem. Em um estudo de caso na Ericsson, a licença e o suporte do banco relacional eram cerca de 10% do custo dos sistemas pequenos e mais de 25% nos grandes, porque a licença acompanha o número de processadores da máquina. A mesma empresa mantinha a maior parte dos serviços separada por **esquemas privados** no mesmo banco, e um número grande de serviços não significou um número grande de servidores [@sundelin2025, p. 23-24]. Se a sua licença é por máquina, conte antes de multiplicar.

## Quantas equipes fazem isso? Três pesquisas, três retratos
| Estudo | Quem respondeu | O que encontrou |
|---|---|---|
| Laigner e colegas, 2021 | Mais de 120 profissionais | Servidor próprio para cada serviço em 43% das respostas |
| Xiang e colegas, 2021 | 51 profissionais | 14 sistemas sem banco compartilhado, 30 com algum, 7 com um banco central |
| Nogueira e colegas, 2024 | 53 profissionais, de vários países | 58% com banco dedicado, 19% com banco central |

Fontes: [@laigner2021, p. 4], [@xiang2021, p. 6] e [@nogueira2024, p. 7].

Os números parecem brigar. Parte da briga é de definição. Xiang e colegas avisam que contaram como compartilhado o uso do **mesmo servidor** [@xiang2021, p. 12]. Pela régua deles, a Pedal Livre, com esquema e credencial próprios, estaria entre os que compartilham. Pela de Richardson, ela separa. Antes de comparar a sua empresa com uma pesquisa, pergunte qual cerca a pesquisa contou.

A outra parte é de quem responde. São convites a profissionais, e não sorteios. As porcentagens descrevem os grupos ouvidos, e não o mercado.

Os motivos para não separar são parecidos nas duas que perguntaram. O primeiro é que as regras do negócio estão presas umas às outras. Depois vêm a facilidade de sincronizar e juntar dados [@xiang2021, p. 6], o custo de licença de cada banco novo e o costume. Uma das pessoas ouvidas resume o costume: o dado está "a um join de distância" [@nogueira2024, p. 8].

## Cinco vizinhos que dividem este assunto
| Pergunta | Onde está |
|---|---|
| Como medir e desfazer um banco já compartilhado? | [aula:bancocomum] |
| Cada serviço pode usar um tipo de banco diferente? | [aula:poliglota] |
| Como juntar respostas com prazo e resultado parcial? | [aula:comporapi] |
| Como fazer a cópia chegar sem perder nem inverter eventos? | [aula:eventos] e [aula:outbox] |
| Como desfazer uma operação que passou por vários donos? | [aula:saga] |

Esta aula fica com o que sobra no centro: o que a fronteira protege, o que ela tira de você e como decidir, dado por dado, entre perguntar e copiar.

# imagine
## A vizinha acerta no pedido e esconde a mudança dela
**Onde acerta.** Você pede ovos, e não acesso à geladeira. A vizinha pode dizer "hoje não tenho", e essa resposta também é útil. Quem entra com a própria chave encontra a prateleira vazia e não sabe se acabou, se mudou de lugar ou se errou de casa.

**Onde engana.** Ovos emprestados saem de lá e passam a ser seus. Um dado copiado continua sendo dela. Se a receita mudar, os ovos na sua mesa não mudam; o plano da pessoa 9 muda, e a sua cópia precisa saber.

**O que esconde.** Um dia a vizinha se muda. O número da casa que você anotou passa a apontar para outra pessoa, ou para ninguém. Ninguém tocou a sua campainha para avisar. No banco único, uma regra impediria isso. Entre duas casas, alguém precisa inventar o aviso. É a falta mais silenciosa de quem separa bancos, e ela tem prova e programa em "Linha a linha".

# preveja
## O erro médio é minúsculo, e cai sobre quem acabou de mudar
A cópia atrasa. Quantas viagens serão cobradas pelo plano errado? A conta mais comum dá um número tranquilizador, e errado.

Ela supõe que mudar de plano e pegar a bicicleta são acontecimentos sem relação. Se uma pessoa muda de plano $\lambda$ vezes por segundo, em média, e a cópia atrasa $d$ segundos, a chance de uma viagem qualquer encontrar a cópia velha é perto de $\lambda d$. Com quatro mudanças por ano e cinco segundos de atraso, dá menos de uma em um milhão.

Agora pense em quem muda de plano. Muitas vezes a pessoa muda **porque** vai pedalar. Está na frente da estação, vê o preço, compra o plano anual e destrava a bicicleta. O programa compara as duas hipóteses. Os números são inventados: 20 mil pessoas, 100 mil viagens por mês, e 30% das mudanças seguidas de uma viagem em até um minuto.

```python rodar
PESSOAS = 20_000
MUDANCAS_ANO = 4
VIAGENS_MES = 100_000
SEGUNDOS_ANO = 365 * 24 * 3600

mudancas_mes = PESSOAS * MUDANCAS_ANO / 12


def sorteadas(atraso):
    chance = MUDANCAS_ANO * atraso / SEGUNDOS_ANO
    return VIAGENS_MES * chance


def logo_depois(atraso, parte=0.3, janela=60):
    return mudancas_mes * parte * min(atraso / janela, 1)


print(f"mudanças de plano por mês: {mudancas_mes:.0f}")
for atraso in (1, 5, 30, 60):
    a = sorteadas(atraso)
    b = logo_depois(atraso)
    print(f"{atraso:2} s: ao acaso {a:4.2f}", end="")
    print(f" | logo após mudar {b:5.0f}")
```

Com o mesmo atraso de cinco segundos, a primeira conta prevê uma viagem errada a cada um ano e quatro meses. A segunda, 167 por mês. **O atraso não se espalha por todos: ele escolhe quem acabou de agir.** E essa é a pessoa que mais vai reparar, porque acabou de pagar pelo plano.

A lição para o projeto: não pergunte "qual é o atraso médio?". Pergunte "quem lê logo depois de escrever?". Para essa pessoa existe um conserto que não depende de acelerar a fila. O aplicativo já sabe a versão do plano que ela comprou. Ele a manda junto com o pedido de destravar, e viagens compara. Se a cópia for mais velha que isso, viagens espera um instante ou pergunta ao dono, só nesse caso. As formas de fazer isso estão em [aula:lerescrita].

::: limite O que a conta supõe
O atraso é fixo, e a viagem cai em qualquer ponto do minuto com a mesma chance. Na vida real o atraso varia, e uma parada da fila conta mais do que os dias normais, como mostra [aula:sincassinc]. A parcela de 30% é o número a medir na sua empresa: conte quantas leituras chegam até um minuto depois de uma escrita da mesma pessoa.
:::

## O dono caiu, e a cópia segue: por quanto tempo ela presta?
A outra previsão comum é otimista: "com a cópia, tanto faz se clientes cair". Vale até certo ponto. Enquanto o dono está fora, ninguém muda de plano por ele, e a cópia continua certa. O problema é a fila parada com o dono no ar: as mudanças acontecem, e os avisos não chegam.

São $6\,667$ mudanças por mês, ou umas 9 por hora. Depois de duas horas de fila parada, cerca de 18 pessoas têm plano velho na cópia. Depois de um dia, 219. Parece pouco em 20 mil. Só que, dessas, 30% vão pedalar em seguida, e o erro delas é certo.

Duas quedas com o mesmo nome no painel, "integração fora do ar", pedem reações opostas. Com o dono fora, espere. Com a fila parada, decida: depois de quanto tempo viagens deixa de confiar na cópia e passa a perguntar? O número entra na ficha da cópia, em "Agora você".

## Três palpites que costumam falhar
**"Separar banco é comprar servidor."** A tabela das três cercas mostra que a fronteira começa na permissão. Dá para separar sem trocar de máquina.

**"Se cada um tem o seu banco, ninguém trava ninguém."** A trava muda de lugar. Se viagens pergunta o plano a cada destravamento, uma queda de clientes para as bicicletas. Os dois bancos estão separados, e os dois serviços estão presos um ao outro. Laigner e colegas viram isso com surpresa: serviços que deveriam funcionar sozinhos acabam dependendo do estado uns dos outros [@laigner2021, p. 2].

**"A dificuldade vai ser a consulta."** A consulta que junta dados incomoda no primeiro mês, e tem várias saídas conhecidas. O que as pessoas relatam como mais duro é outra coisa. Em um levantamento de 2018 com 122 profissionais, conduzido por pesquisadores de Minas Gerais e da França, as transações que atravessam serviços foram o desafio que mais gente marcou como muito importante, 32,8%. Chamadas de rede caras, tão citadas nos livros, foram consideradas pouco importantes [@viggiato2018, p. 6].

# rodar
## O plano de hoje ou o plano daquela hora?
As duas linhas da tela mostram a cópia alcançando o dono. Falta uma pergunta que a cópia de um valor só não responde. A pessoa 9 saiu às 10h com o plano avulso, comprou o anual às 10h05 no meio do passeio e devolveu às 10h20. Quanto custa a viagem?

A resposta depende da regra, e não da tecnologia. Se vale o plano da **saída**, ela paga. Se vale o da **volta**, não. O que o projeto precisa garantir é que a resposta seja a mesma amanhã, quando ela reclamar. Para isso, a cópia guarda a história, e não só o último valor. O tempo do programa está em minutos desde a meia-noite, e o preço, em centavos por minuto.

```python rodar
from bisect import bisect_right

planos = {9: [(0, "avulso"), (605, "anual")]}
viagens = [(9, 590, 12), (9, 600, 20), (9, 610, 8)]
preco = {"avulso": 50, "anual": 0}


def plano_em(pessoa, minuto):
    historia = planos[pessoa]
    inicios = [desde for desde, _ in historia]
    return historia[bisect_right(inicios, minuto) - 1][1]


for pessoa, saida, duracao in viagens:
    na_saida = plano_em(pessoa, saida)
    na_volta = plano_em(pessoa, saida + duracao)
    a = preco[na_saida] * duracao
    b = preco[na_volta] * duracao
    print(f"saída {saida}: {na_saida} {a}", end="")
    print(f" | na volta: {na_volta} {b} centavos")
```

A viagem do meio é a única em que as duas regras discordam: 10 reais ou nada. Se viagens guardasse só o valor atual, a cobrança dependeria da hora em que o programa de cobrança rodou. Um atraso de um dia no processamento mudaria o preço de viagens antigas.

Repare no que isso faz com o atraso. Quando o evento traz a hora em que o plano começou a valer, uma cópia atrasada pode **corrigir** a conta depois: o evento chega, viagens refaz as cobranças feitas depois daquela hora e devolve o dinheiro. Sem a hora no evento, a informação para corrigir não existe. É um campo a mais, e decide se o erro é reparável.

::: exemplo O que gravar junto da cobrança
Na linha da cobrança, grave o plano usado e a versão dele: "avulso, versão 3". Quando alguém perguntar por que pagou, a resposta está ali, mesmo que o plano tenha mudado dez vezes. Essa cópia **não** deve ser atualizada: ela é o registro de uma decisão. Helland chama registros assim de artefatos históricos, e o extrato bancário é o exemplo dele [@helland2005, p. 6].
:::

## Perguntar, copiar ou registrar: decida por decisão, e não por dado
O mesmo plano pode ser consultado de três jeitos, no mesmo dia, pelo mesmo serviço. O que muda é a decisão que depende dele.

| Decisão | O que ela precisa | Caminho | Se o dono cair |
|---|---|---|---|
| Destravar a bicicleta | Resposta em um instante, sempre | Copiar | Continua |
| Cancelar o plano com devolução | O valor de agora, sem dúvida | Perguntar | Espera, e a pessoa é avisada |
| Explicar uma cobrança antiga | O que valia naquela hora | Registrar na própria cobrança | Continua |
| Somar o ano por plano | Todos os dados, com um dia de atraso | Plataforma de dados | Nada muda |

```svg alt="Três caixas com setas: perguntar leva a cancelar com devolução; copiar leva a destravar a bicicleta; registrar leva a explicar uma conta antiga" legenda="À esquerda, o caminho. À direita, a decisão que o pede. O dado é o mesmo plano nos três casos."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="14" y="14" width="150" height="74" rx="8" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="89" y="46" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">perguntar</text><text x="89" y="70" font-size="15" text-anchor="middle" fill="#e6edf3">ao dono, agora</text><path d="M168 51H206" stroke="#6aaeff" stroke-width="2.5"/><path d="M216 51l-10 -6v12z" fill="#6aaeff"/><text x="226" y="46" font-size="15" text-anchor="start" fill="#e6edf3">cancelar com</text><text x="226" y="68" font-size="15" text-anchor="start" fill="#a9b7c6">devolução</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M168 51H214"/></circle><rect x="14" y="106" width="150" height="74" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="89" y="138" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">copiar</text><text x="89" y="162" font-size="15" text-anchor="middle" fill="#e6edf3">e aceitar atraso</text><path d="M168 143H206" stroke="#34d399" stroke-width="2.5"/><path d="M216 143l-10 -6v12z" fill="#34d399"/><text x="226" y="138" font-size="15" text-anchor="start" fill="#e6edf3">destravar a</text><text x="226" y="160" font-size="15" text-anchor="start" fill="#a9b7c6">bicicleta</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M168 143H214"/></circle><rect x="14" y="198" width="150" height="74" rx="8" fill="#2a1f3d" stroke="#c084fc" stroke-width="2"/><text x="89" y="230" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">registrar</text><text x="89" y="254" font-size="15" text-anchor="middle" fill="#e6edf3">o que foi usado</text><path d="M168 235H206" stroke="#c084fc" stroke-width="2.5"/><path d="M216 235l-10 -6v12z" fill="#c084fc"/><text x="226" y="230" font-size="15" text-anchor="start" fill="#e6edf3">explicar uma</text><text x="226" y="252" font-size="15" text-anchor="start" fill="#a9b7c6">conta antiga</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M168 235H214"/></circle></svg>
```

A tabela responde a uma confusão frequente. "Vamos copiar ou chamar?" é uma pergunta sem resposta enquanto não se diz **para decidir o quê**. Uma equipe que escolhe um caminho só para o dado inteiro vai sofrer em pelo menos uma das linhas.

## O dado que todos usam e quase nunca muda
Feriados, lista de estações, tipos de bicicleta. Todos os serviços precisam deles, e eles mudam algumas vezes por ano. Criar um serviço de feriados e perguntar a ele em cada viagem é pagar rede e risco por uma resposta que é a mesma desde janeiro.

Helland chama isso de dado de referência. Um serviço o publica em **versões** numeradas, e cada versão, depois de publicada, não muda mais [@helland2005, p. 5]. Os outros guardam a versão inteira. É a cópia mais segura que existe, porque uma versão nunca fica errada. Ela só fica antiga.

Três cuidados completam o desenho. A versão nova é publicada **antes** de valer, com a data em que começa. Cada decisão registra a versão que usou. E alguém é dono da lista, mesmo que ela pareça de todos. Uma lista de feriados sem dono falha em um feriado municipal, no dia em que a cobrança dobra.

## Quando o relatório pede tudo junto
A linha dos relatórios merece uma conta, porque é por ela que muita fronteira cai. O financeiro quer os minutos por plano no mês: 100 mil viagens.

| Jeito | Chamadas | Tempo só de rede, a 20 ms |
|---|---|---|
| Uma pergunta por viagem | 100.000 | 33 minutos |
| Uma pergunta por lote de 500 pessoas | 40 | 0,8 segundo |
| Cópia do plano já em viagens | 0 | 0 |

A segunda linha supõe 20 mil pessoas e que o dono aceite perguntas em lote. Ela mostra que o defeito costuma ser o formato da pergunta, e não a fronteira. A terceira usa o que viagens já tem, e responde com o plano de cada hora se a história foi guardada.

Nenhuma das três serve quando o pedido vira "todos os dados, dos últimos três anos, por qualquer recorte". Aí a resposta é a plataforma de dados. O erro que se repete é usar o relatório como argumento para voltar ao banco único: abre-se uma porta para todos, todos os dias, por causa de uma pergunta mensal.

## Quanto custa cada caminho em um mês ruim
Compare com números. Clientes fica fora do ar 0,5% do tempo, em horas sorteadas. São 100 mil viagens por mês.

| Caminho | Viagens que não saem | Viagens com plano velho |
|---|---|---|
| Perguntar sempre | $100\,000 \times 0{,}005 = 500$ | 0 |
| Copiar, atraso de 5 s | 0 | 167 |
| Copiar, com a versão no pedido | menos de 1 | 0 |

Na terceira linha, viagens só pergunta quando percebe que está atrasada, o que acontece 167 vezes. Dessas, 0,5% encontram o dono fora do ar: $167 \times 0{,}005 \approx 0{,}8$. A combinação dos dois caminhos é melhor que cada um sozinho, e custa um número a mais na mensagem.

As duas primeiras linhas mostram a troca verdadeira. Uma pessoa sem bicicleta na chuva e uma pessoa cobrada em alguns reais a mais não são o mesmo erro. A segunda pode ser devolvida. **Quando a falta se conserta depois, copie. Quando não se conserta, pergunte.** É uma regra da aula, e a restrição da Pedal Livre já apontava para ela.

# linhas
## O aviso da linha 7 também precisa contar que alguém foi embora
No programa da aula, o evento diz "a pessoa 9 agora tem o plano tal". Ele não sabe dizer "a pessoa 9 não existe mais". Em um banco só, uma **chave estrangeira** cuida disso: o banco recusa uma viagem de pessoa inexistente e recusa apagar uma pessoa que tem viagens. Entre dois bancos, ela não funciona. A documentação do GitLab diz isso com todas as letras sobre o PostgreSQL, ao explicar o que teve de construir no lugar [@gitlabfk].

O que exatamente se perde? Menos do que parece, e dá para dizer com precisão. Peter Bailis e colegas estudaram que regras sobrevivem quando duas cópias trabalham sem conversar e depois juntam o resultado. Para a chave estrangeira, a resposta depende da operação [@bailis2014, p. 7]:

| Operação | Sobrevive sem conversa? |
|---|---|
| Incluir uma viagem de pessoa que existe | Sim |
| Apagar uma pessoa | **Não** |
| Apagar uma pessoa e, junto, tudo o que aponta para ela | Sim |

A tradução para dois serviços é desta aula. Ela merece uma prova, porque a segunda linha é a origem de um defeito que quase todo sistema separado tem.

::: definicao Referência inteira
O conjunto de pessoas $P$ e o de viagens $V$ estão inteiros quando toda viagem de $V$ aponta para uma pessoa de $P$.
:::

::: teorema Incluir é seguro, apagar não é
Os dois serviços partem de um estado inteiro e trabalham sem se falar. **(a)** Se clientes só inclui pessoas, e viagens só inclui viagens de pessoas que já viu em $P$, o estado conjunto continua inteiro. **(b)** Se clientes também pode apagar, existe uma execução em que cada serviço agiu certo pelo que sabia e o estado conjunto não é inteiro.
:::

::: demonstracao
**(a)** Tome uma viagem $v$ do estado final. Se ela já existia, a pessoa dela estava em $P$ no início. Se é nova, a pessoa foi vista em $P$ em algum momento. Como nada sai de $P$, a pessoa continua lá.

**(b)** Comece com $P = \{9\}$ e $V = \emptyset$. Viagens confere que 9 existe. Clientes confere, do lado dele, o que souber conferir, e apaga 9. Viagens inclui a viagem de 9. Os dois passos eram válidos no estado que cada um conhecia. No fim, $P = \emptyset$ e a viagem aponta para ninguém.
:::

Conferir antes não resolve, porque a resposta envelhece no caminho. Conferir duas vezes também não: a exclusão pode vir depois da segunda. A saída não é conferir melhor. É mudar a operação, da segunda linha da tabela para a terceira: quem apaga **avisa**, e quem recebe limpa o que apontava.

O programa usa dois bancos SQLite de verdade, um para cada serviço. Um gatilho anota cada exclusão na mesma transação em que ela acontece. Uma limpeza lê as anotações depois.

```python rodar
import sqlite3

clientes = sqlite3.connect(":memory:")
viagens = sqlite3.connect(":memory:")
clientes.executescript("""
CREATE TABLE pessoa (id INTEGER PRIMARY KEY);
CREATE TABLE apagadas (id INTEGER);
CREATE TRIGGER anota AFTER DELETE ON pessoa
BEGIN INSERT INTO apagadas VALUES (old.id); END;
INSERT INTO pessoa VALUES (7), (9);
""")
viagens.executescript("""
CREATE TABLE viagem (
  id INTEGER PRIMARY KEY, pessoa INTEGER);
INSERT INTO viagem VALUES (1, 7), (2, 9);
""")


def orfas():
    linhas = clientes.execute("SELECT id FROM pessoa")
    vivas = {i for (i,) in linhas}
    todas = viagens.execute("SELECT id, pessoa FROM viagem")
    return [v for v, p in todas if p not in vivas]


existe = clientes.execute("SELECT 1 FROM pessoa WHERE id = 9")
achou = existe.fetchone() is not None
print("viagens perguntou, 9 existe:", achou)
clientes.execute("DELETE FROM pessoa WHERE id = 9")
viagens.execute("INSERT INTO viagem VALUES (3, 9)")
print("órfãs antes da limpeza:", orfas())

for (pessoa,) in clientes.execute("SELECT id FROM apagadas"):
    viagens.execute(
        "UPDATE viagem SET pessoa = NULL WHERE pessoa = ?",
        (pessoa,),
    )
sem_dono = viagens.execute("SELECT count(*) FROM viagem WHERE pessoa IS NULL")
print("depois: viagens sem pessoa =", sem_dono.fetchone()[0])
```

A primeira linha mostra a conferência que deu certo. A segunda mostra duas viagens apontando para ninguém: a antiga, que já existia, e a que entrou depois da conferência. A limpeza alcança as duas, porque roda **depois** e procura por código, e não por hora.

É o desenho que o GitLab adotou com o nome de chave estrangeira frouxa. Um gatilho anota as exclusões em uma tabela, e um trabalho que roda a cada um ou dois minutos apaga ou esvazia os registros ligados, em lotes [@gitlabfk]. A equipe preferiu o gatilho a um aviso escrito no código da aplicação, porque código pode ser pulado, por engano ou de propósito [@gitlab2022a].

::: exemplo Apagar ou esvaziar: a pergunta é de negócio
No programa, a viagem fica e perde a pessoa. A contabilidade precisa dos minutos rodados, e não de saber quem rodou. Em outro caso, como um carrinho de compras, apagar tudo é o certo. Escreva a escolha para cada ligação que atravessa a fronteira. Se a pessoa pediu a exclusão dos próprios dados, a limpeza deixa de ser capricho e vira obrigação com prazo; a lei e o aviso aos destinatários estão em [aula:eventos].
:::

```svg alt="Duas linhas do tempo. Viagens confere que a pessoa existe; clientes apaga a pessoa e anota; viagens inclui a viagem; uma seta roxa leva a anotação até a limpeza; entre a inclusão e a limpeza a viagem fica órfã" legenda="O tempo corre para a direita. A conferência estava certa quando foi feita. A faixa vermelha é o intervalo que nenhuma conferência fecha e que a limpeza encerra."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><text x="14" y="28" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">clientes</text><text x="14" y="118" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">viagens</text><path d="M20 58H384" stroke="#6aaeff" stroke-width="3"/><path d="M20 148H384" stroke="#34d399" stroke-width="3"/><circle cx="104" cy="148" r="8" fill="#34d399"/><path d="M104 140V70" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><path d="M104 62l-6 10h12z" fill="#a9b7c6"/><text x="76" y="178" font-size="15" text-anchor="middle" fill="#e6edf3">confere: existe</text><circle cx="196" cy="58" r="8" fill="#fb8b8b"/><text x="200" y="86" font-size="15" text-anchor="middle" fill="#fb8b8b">apaga 9 e anota</text><circle cx="250" cy="148" r="8" fill="#facc15"/><text x="232" y="178" font-size="15" text-anchor="middle" fill="#facc15">inclui viagem</text><path d="M204 62C280 74 334 90 344 134" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M345 141l-7 -10h13z" fill="#c084fc"/><text x="346" y="178" font-size="15" text-anchor="middle" fill="#c084fc">limpa</text><path d="M250 192H344" stroke="#fb8b8b" stroke-width="4"/><text x="297" y="214" font-size="15" text-anchor="middle" fill="#fb8b8b">órfã por um tempo</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M204 62C280 74 334 90 344 134"/></circle></svg>
```

## Dois níveis para a mesma exclusão, e a escolha é sua
A tese de Rodrigo Laigner, defendida em Copenhague em 2025, trata de outra escolha, a do momento, e a escreve como especificação. No mercado virtual que ele criou para testar sistemas, a regra é que o estoque sempre aponte para um produto que existe. E ela vem em dois níveis [@laigner2025, p. 74-75].

| Nível | Quando a exclusão está concluída | O que se perde |
|---|---|---|
| Disponível | Assim que o serviço de produtos responde | Por um tempo, ainda se reserva um produto apagado |
| Consistente | Só depois que o estoque também a aplicou | A exclusão espera, e falha se o estoque estiver fora |

O nome dos níveis importa menos do que haver uma linha para preencher. Na Pedal Livre, as duas respostas cabem no mesmo sistema. A pessoa que cancela a conta pode ouvir "pronto" na hora, com a limpeza em até um dia. Uma bicicleta retirada por defeito nos freios é outro caso: até viagens saber, alguém pode sair com ela. Ali, a resposta certa é esperar.

A pergunta que separa os dois casos é a mesma de perguntar ou copiar. O que acontece com alguém durante o intervalo?

## Dentro do mesmo servidor, a chave entre dois esquemas ainda funciona. Usar?
A Pedal Livre tem dois esquemas no mesmo banco. O banco aceita uma chave estrangeira de um para o outro. A tentação é boa, e as respostas honestas são duas.

**A favor.** Ela elimina o órfão a custo quase zero. Enquanto os serviços dividem o servidor, jogar fora essa garantia por princípio é trocar uma proteção real por uma pureza que ninguém vai medir.

**Contra.** Laigner observa que a chave cria uma dependência de esquema e de falha entre os dois [@laigner2025, p. 52]. Clientes já não apaga uma pessoa sem que viagens esteja de acordo. E, no dia de separar os servidores, ela terá de sair, com o tratamento de órfãos feito às pressas.

A recomendação da aula depende do plano. Se não há data para separar, **mantenha a chave** e escreva na ficha que ela existe. Se há data, troque-a antes pelo aviso e pela limpeza, com a chave ainda lá para acusar o que a limpeza deixou passar. Quando ela ficar um mês sem reclamar, pode sair.

## Um código não pode ter dois donos na vida
Há uma variação cruel do órfão. A pessoa 9 foi apagada, e meses depois o sistema de clientes dá o número 9 a alguém que acabou de chegar. As viagens antigas continuam apontando para 9. Agora elas têm dona, e é a pessoa errada.

Nenhuma verificação acha isso. A referência está inteira, no sentido da definição. A pessoa nova abre o aplicativo e vê os trajetos de outra. Se os trajetos mostram onde alguém mora, o defeito deixou de ser técnico.

O conselho de Helland tem uma linha: não reaproveite códigos de clientes. Ele o tira de um princípio maior. Um dado que sai do serviço precisa querer dizer a mesma coisa em qualquer lugar e em qualquer hora [@helland2005, p. 5]. Um código reutilizado quer dizer uma pessoa em março e outra em setembro.

Na prática: o código é gerado por um só dono, nunca volta ao estoque e não carrega significado, como a cidade ou o tipo de cliente. E documentos pessoais, como o CPF, são um atributo da pessoa, e não a chave que se espalha por dez bancos.

## Onde passar a fronteira: conte o que atravessa
O programa da aula começa com a fronteira pronta. Alguém a escolheu. Um jeito de escolher com dados é contar, no registro de consultas, quantas vezes duas tabelas são usadas juntas e quantas escritas cada uma recebe. O bom corte move bastante carga e atravessa pouca conversa.

O programa testa todos os grupos de até quatro tabelas da Pedal Livre. Os números são inventados: escritas em porcentagem e usos conjuntos por minuto.

```python rodar
from itertools import combinations

escritas = {
    "viagem": 40,
    "parada": 35,
    "cobranca": 10,
    "bicicleta": 8,
    "pessoa": 3,
    "plano": 2,
    "oficina": 2,
}
juntas = {
    ("viagem", "parada"): 90,
    ("viagem", "bicicleta"): 25,
    ("viagem", "cobranca"): 12,
    ("viagem", "plano"): 8,
    ("pessoa", "plano"): 60,
    ("pessoa", "cobranca"): 15,
    ("bicicleta", "oficina"): 30,
}


def avalia(grupo):
    move = sum(escritas[t] for t in grupo)
    corta = sum(n for (a, b), n in juntas.items() if (a in grupo) != (b in grupo))
    return corta, move, " + ".join(grupo)


grupos = [avalia(g) for k in range(1, 5) for g in combinations(escritas, k)]
print("menos travessias, qualquer tamanho:", min(grupos))
uteis = [g for g in grupos if 40 <= g[1] <= 90]
for corta, move, nome in sorted(uteis)[:3]:
    print(f"{corta:3} travessias, {move}% das escritas: {nome}")
```

A primeira linha e a segunda são **o mesmo corte**, visto de cada lado: de um, o que é da pessoa e do dinheiro; do outro, o que é da rua. Ninguém disse ao programa o que significa cada tabela, e ele achou a divisão que a equipe reconheceria. Nem sempre acontece. Quando o número e a conversa discordam, o número mostra como o código **está**, e a conversa mostra como o negócio **é**.

O segundo corte, só viagem e parada, alivia quase a mesma carga e atravessa mais que o dobro. Seria a escolha de quem olha apenas o tamanho das tabelas.

Uma ressalva importante: a conta trata toda travessia como igual. Uma consulta que junta nomes para uma tela é barata de refazer. Uma transação que grava nos dois lados pode ser impossível. Holger Knoche e Wilhelm Hasselbring, ao apoiar a divisão do sistema de uma seguradora alemã, tratam as duas coisas em separado: o custo das chamadas e as transações que ficariam cortadas [@knoche2025, p. 1-2]. Conte as transações à parte e comece por elas. O limite das fronteiras pela linguagem está em [aula:contexto2].

## Uma regra com dois donos não tem dono
A chave estrangeira é um caso de um problema maior. Suponha a regra "ninguém destrava uma bicicleta devendo mais de 50 reais". A dívida está em **cobrança**, e o destravamento, em **viagens**. Quem garante?

::: teorema Dois serviços que não se falam não garantem um limite comum
Cobrança e viagens podem, cada um, aumentar o que a pessoa deve, em $x$ e em $y$. A regra é $x + y \le L$. Se os dois sempre aceitam uma operação que, pelo que sabem, respeita a regra, e respondem sem esperar o outro, existe uma execução em que ela é violada.
:::

::: demonstracao
Comece com $x = y = 0$. Chega em cobrança um lançamento de valor $L$ e, ao mesmo tempo, em viagens, outro de valor $L$. Cobrança conhece $x = 0$ e o último valor de $y$ que recebeu, 0. Aceita, porque $L + 0 \le L$. Viagens raciocina do mesmo jeito e aceita. O total é $2L > L$.
:::

A prova diz o que é preciso abandonar. Há três saídas, e cada uma larga uma das hipóteses.

**Deixar um só dono da regra.** Mover o que a regra precisa para um serviço. Se quase toda operação de um consulta o outro, talvez fossem um serviço desde o começo.

**Esperar a resposta.** Viagens pergunta a cobrança antes de destravar. A regra vale, e cobrança passa a poder parar as bicicletas.

**Repartir o limite.** Cobrança fica com 30 dos 50 reais e viagens com 20. Cada um cuida da sua parte sem perguntar. Se $x \le 30$ e $y \le 20$, então $x + y \le 50$, sempre. O preço aparece nas beiradas: alguém com 25 reais em viagens é barrado, embora o total fosse permitido. De tempos em tempos, os dois acertam a divisão. A pesquisa de bancos chama isso de método da reserva, *escrow*, e Bailis comenta que os participantes podem reequilibrar as partes dois a dois, sem reunir todo mundo [@bailis2015tese, p. 191].

E existe a quarta saída, que é a mais usada e a menos escrita: **aceitar o estouro e tratá-lo depois**. Se a regra é de negócio e o excesso médio é de 8 reais, uma mensagem cobrando na manhã seguinte custa menos do que qualquer mecanismo. O que não pode é ninguém ter decidido isso. A forma de desfazer com vários passos é assunto de [aula:saga].

## Depois de uma cópia de segurança, os dois lados contam histórias diferentes
A aula [aula:poliglota] mostra por que cópias de segurança tiradas em horas diferentes não formam um retrato único. Aqui interessa o dia seguinte. Clientes perdeu o disco e voltou ao estado das 2h da manhã. Viagens está no presente. O que cada um encontra?

Guy Pardon, Cesare Pautasso e Olaf Zimmermann classificam os restos em três tipos [@pardon2018, p. 4-6]:

| Resto | Na Pedal Livre | O que dá para fazer |
|---|---|---|
| Ligação quebrada | Viagem de quem se cadastrou às 9h; clientes não a conhece mais | Pedir o cadastro de novo, ou recriar a partir do que viagens guarda |
| Estado órfão | Pessoa apagada às 8h que voltou a existir | Reaplicar as exclusões anotadas |
| Estado que falta | Mudanças de plano da manhã | Pedir de volta a quem as recebeu |

A terceira linha traz uma ironia útil. A cópia em viagens é mais **nova** que o dono. Por algumas horas, ela é a melhor fonte que existe. Os autores apontam caminhos assim: usar o que o outro guardou, repetir eventos, perguntar à pessoa ou aceitar a perda, com registro [@pardon2018, p. 7-8].

A segunda linha é a que ninguém ensaia. Quem pediu para ser apagado às 8h reaparece às 10h. Guarde as exclusões em um lugar que **não** volte junto com o banco, e refaça-as antes de abrir as portas.

Três perguntas para o próximo ensaio de recuperação: se só este serviço voltar no tempo, quem precisa saber? Que versão mais alta os vizinhos já viram? E o dono, ao voltar, vai emitir versões que já foram usadas? Se vai, os vizinhos ignorarão mudanças verdadeiras, por parecerem antigas.

## A porta da frente trancada, e outras quatro abertas
A credencial do serviço de viagens já não lê `clientes`. A fronteira está fechada? Confira as entradas que as equipes esquecem.

**O esquema de todos.** No PostgreSQL existe um esquema chamado `public`, e por padrão todo mundo pode usá-lo [@pgschemas]. Uma tabela criada sem dizer o esquema tende a cair ali. Um ano depois, metade do sistema mora no único cômodo sem dono.

**A conta que vê tudo.** Rotinas de manutenção, relatórios e painéis costumam usar uma conta com acesso geral. Se um serviço a pega emprestada "só por hoje", a fronteira acabou.

**A réplica de leitura.** Ela copia o banco inteiro. Quem tem acesso à réplica lê os esquemas de todos, se as permissões não forem pensadas para isso também.

**A ferramenta de consulta.** Pessoas com acesso direto montam planilhas que viram processo. Ninguém procura essas dependências, porque não há código para ler.

O objetivo não é proibir tudo. É que cada entrada tenha nome, motivo e responsável. E há um ganho que não aparece nos textos de arquitetura: quando uma credencial vaza, o estrago fica do tamanho do que ela alcança. Uma senha por serviço transforma um vazamento de tudo em um vazamento de uma parte. Para dados pessoais, essa diferença muda quantas pessoas precisam ser avisadas.

## O que a cópia leva, e o que ela deixa
A linha 2 do programa guarda só o plano. Três perguntas decidem o que entra em uma cópia.

1. **Que decisão usa este campo?** Sem decisão, ele fica com o dono.
2. **Quem corrige se ele estiver errado?** Se a resposta for "a equipe da cópia", ela virou dona de algo que não controla.
3. **O que acontece quando a pessoa pede para apagar?** Cada cópia é mais um lugar para limpar.

Dois campos quase sempre merecem entrar, embora ninguém os peça: a **versão** e a **hora em que passou a valer**. A versão impede que um evento atrasado desfaça um novo; a prova está em [aula:eventos]. A hora permite corrigir o passado, como vimos.

E um campo nunca deveria entrar sem nome diferente: o que a cópia **calcula**. Se viagens deduz que a pessoa é "frequente", isso é um dado de viagens. Chamá-lo de "plano sugerido" e guardá-lo ao lado do plano é o começo de duas verdades.

## Pedir não é gravar de longe
A linha 5 diz que só o dono muda o plano. Viagens pode **pedir**: "esta pessoa ganhou um mês do anual". A diferença entre pedir e gravar está no que o dono pode responder.

Helland dá o exemplo do endereço de um cliente. Parece uma troca de texto. Para o dono, trocar o endereço pode mudar o imposto, o vendedor responsável e o destino de um pacote que já saiu. Ele também não apaga o endereço antigo: guarda o período em que ele valeu [@helland2005, p. 6]. Quem grava direto na tabela pula tudo isso, e o pacote vai para o lugar errado sem que uma linha de código tenha falhado.

Um bom teste para a interface do dono: ela tem alguma operação que ele às vezes **recusa**? Se tudo o que ela oferece é "grave este valor", a tabela continua compartilhada, agora com um passo a mais no caminho.

# quebre
## O que se acha quando alguém abre o código
A Pedal Livre quebrou por um atalho visível: uma consulta direta à tabela do outro. Quem respeita a fronteira quebra de um jeito mais discreto. Rodrigo Laigner e colegas, entre eles Marcos Kalinowski, da PUC-Rio, leram nove aplicações abertas de microsserviços, revisaram dez artigos e ouviram mais de 120 profissionais [@laigner2021, p. 2]. Três achados tocam nesta aula.

**A ligação existe e ninguém a declara.** Um produto é apagado em um serviço. O carrinho, em outro, continua com ele. A chave estrangeira que haveria em um banco só virou uma suposição, e os autores não encontraram código que a garantisse. Eles dizem que, na maior parte dos casos, a equipe ignora a consequência ou não sabe dela [@laigner2021, p. 7].

**A conferência que não segura.** Antes de fechar a compra, o carrinho pergunta ao estoque se há produto. Quando o pedido é processado, o produto pode já ter acabado [@laigner2021, p. 7]. É a primeira linha do nosso programa, em outra loja.

**A cópia feita à mão.** Sete das nove aplicações copiam dados entre serviços por eventos sem garantir a ordem entre objetos diferentes [@laigner2021, p. 6]. Quem lê as cópias pode ver o pedido novo com o cliente antigo.

As nove aplicações são exemplos públicos, várias feitas para ensinar. Os autores cruzaram o que viram com as respostas dos profissionais, e elas apontam para o mesmo lado: conferir regras no código e corrigir inconsistências aparecem entre as maiores dores [@laigner2021, p. 9].

## A regra escrita no código foi posta à prova
Alguém pode pensar: "nós conferimos no código, então está seguro". Bailis e colegas testaram essa frase com um único banco, que é o caso mais favorável. Em um ambiente popular de desenvolvimento web, a regra "todo usuário pertence a um departamento que existe" foi escrita na aplicação. Então apagaram cada departamento enquanto 64 pedidos simultâneos incluíam usuários nele.

Sem regra nenhuma, sobraram 6.400 usuários sem departamento. Com a regra no código e 64 processos em paralelo, ela foi "quase inútil". Com a chave estrangeira no banco, nenhum [@bailis2015feral, p. 9]. É um teste de esforço, desenhado para provocar o problema. Com carga comum, o mesmo estudo encontrou poucos casos ou nenhum [@bailis2015feral, p. 9-10].

As duas metades importam. A regra no código falha pouco, e por isso passa nos testes. Entre dois bancos, a opção que zerava o problema não existe mais. Sobra a limpeza, e a disciplina de medir quantas órfãs há **antes** dela.

## GitLab: um ano para tirar uma parte de um banco
O GitLab guardava quase tudo em um PostgreSQL só. Em 2021 ele era fonte frequente de incidentes e se aproximava do limite de uma máquina com 96 processadores virtuais. A empresa contou a separação em três textos. É o relato de quem fez, com a franqueza de quem mantém o projeto aberto [@gitlab2022a].

**Escolheram o corte pela medida.** Mediram tamanho, leituras e escritas por grupo de tabelas. As de integração contínua faziam 48,98% das escritas. Separá-las dividia a carga ao meio [@gitlab2022a].

**O trabalho estava no código.** As mudanças para a aplicação aceitar dois bancos levaram quase um ano, com pelo menos 193 tarefas. Primeiro criaram detectores: um para consultas que juntavam os dois lados, outro para transações que atravessavam. O que já existia entrou em uma lista de exceções. O que era novo era recusado. A lista só podia diminuir [@gitlab2022a].

**Copiaram o mínimo.** Esperavam precisar de cópias em vários lugares. No fim, **duas tabelas** foram espelhadas; as outras junções se resolveram reescrevendo o código. E o espelho tem um conferente que passa por ele em lotes, compara com a origem e agenda o conserto das diferenças [@gitlab2022a].

**A troca foi curta porque foi ensaiada.** Desistiram de fazer tudo sem parada, porque voltar atrás ficaria difícil. Ensaiaram sete vezes, com volta, e uma última. No dia, a migração levou 93 minutos [@gitlab2022b]. Ainda assim apareceram surpresas que o ensaio não tinha mostrado, como uma rotina agendada em uma máquina esquecida [@gitlab2022c].

Meses depois, a empresa relatou pouco ou nenhum efeito na produtividade de quem programa, porque o ambiente de desenvolvimento esconde quase toda a diferença [@gitlab2022c]. O texto não traz a medida. E repare no que eles **não** fizeram: o GitLab continuou sendo uma aplicação só. Dar banco próprio a uma parte não obriga a criar um serviço.

## GitHub: a fronteira antes da mudança
O GitHub enfrentou o mesmo em 2019, com um banco principal que respondia 950 mil consultas por segundo. A ordem que eles seguiram é a parte mais copiável: primeiro a fronteira **virtual**, depois a física [@github2021].

Agruparam as tabelas em domínios, em um arquivo de texto. Um verificador, ligado no desenvolvimento e nos testes, recusa consulta que junta domínios diferentes. Outro observa em produção, por amostra, as transações que atravessam. Cada violação antiga recebe uma anotação no próprio SQL, e o conjunto delas é a lista de trabalho. Um domínio sem violações está pronto para mudar de máquina [@github2021].

A mudança física de 130 tabelas muito usadas pôde então ser feita com uma pausa de dezenas de milissegundos nas escritas. Dois anos depois, com mais consultas no total, a carga média por máquina tinha caído pela metade [@github2021].

```svg alt="Três estágios: seis tabelas ligadas em um banco; as mesmas tabelas com uma linha tracejada separando dois grupos; os dois grupos em bancos diferentes" legenda="As tabelas são as mesmas nos três quadros. Do primeiro para o segundo muda só o código. Do segundo para o terceiro muda só o lugar."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="14" y="32" font-size="16" text-anchor="start" fill="#94a3b8" font-weight="700">1. Tudo junto</text><text x="14" y="54" font-size="15" text-anchor="start" fill="#e6edf3">consultas misturam</text><rect x="236" y="14" width="150" height="72" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="246" y="24" width="34" height="22" rx="4" fill="#6aaeff"/><rect x="292" y="24" width="34" height="22" rx="4" fill="#6aaeff"/><rect x="338" y="24" width="34" height="22" rx="4" fill="#c084fc"/><rect x="246" y="52" width="34" height="22" rx="4" fill="#6aaeff"/><rect x="292" y="52" width="34" height="22" rx="4" fill="#c084fc"/><rect x="338" y="52" width="34" height="22" rx="4" fill="#c084fc"/><path d="M280 35H292M280 63H292M326 35H338M326 63H338" stroke="#fb8b8b" stroke-width="3"/><text x="14" y="128" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">2. Fronteira virtual</text><text x="14" y="150" font-size="15" text-anchor="start" fill="#e6edf3">um verificador recusa</text><rect x="236" y="110" width="150" height="72" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="246" y="120" width="34" height="22" rx="4" fill="#6aaeff"/><rect x="292" y="120" width="34" height="22" rx="4" fill="#6aaeff"/><rect x="338" y="120" width="34" height="22" rx="4" fill="#c084fc"/><rect x="246" y="148" width="34" height="22" rx="4" fill="#6aaeff"/><rect x="292" y="148" width="34" height="22" rx="4" fill="#c084fc"/><rect x="338" y="148" width="34" height="22" rx="4" fill="#c084fc"/><path d="M331 113V144H286V179" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><text x="14" y="224" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">3. Fronteira física</text><text x="14" y="246" font-size="15" text-anchor="start" fill="#e6edf3">cada um na sua máquina</text><rect x="244" y="216" width="22" height="22" rx="4" fill="#6aaeff"/><rect x="276" y="216" width="22" height="22" rx="4" fill="#6aaeff"/><rect x="360" y="216" width="22" height="22" rx="4" fill="#c084fc"/><rect x="244" y="244" width="22" height="22" rx="4" fill="#6aaeff"/><rect x="328" y="244" width="22" height="22" rx="4" fill="#c084fc"/><rect x="360" y="244" width="22" height="22" rx="4" fill="#c084fc"/><rect x="236" y="206" width="70" height="72" rx="8" fill="none" stroke="#6aaeff" stroke-width="2"/><rect x="320" y="206" width="70" height="72" rx="8" fill="none" stroke="#c084fc" stroke-width="2"/></svg>
```

Um detalhe merece ser lembrado na sua próxima revisão. Quando uma transação precisava mesmo ser única, eles não inventaram um protocolo entre bancos. Mudaram o **desenho das tabelas**, para que os dados dela ficassem no mesmo domínio [@github2021].

## Carbon Health: 107 incidentes e uma lição que não estava no plano
Uma empresa americana de clínicas publicou os seus próprios tropeços. Dois engenheiros classificaram 107 incidentes, de junho de 2020 a fevereiro de 2025, período em que mais de 20 serviços, cada um com seu banco, saíram de uma aplicação central [@eldenk2025, p. 1-2].

| O que aconteceu | Incidentes por ano, de 2020 a 2024 |
|---|---|
| Banco de dados: travas, consultas lentas | 2, 14, 9, 4, 0 |
| Buscar dados demais | 1, 7, 11, 4, 0 |
| Mudar código de lugar | 0, 0, 13, 7, 3 |

Fonte: [@eldenk2025, p. 3]. Um incidente pode estar em mais de uma categoria.

Leia as linhas em ordem. Os problemas de banco caíram depois de 2021. No mesmo período, subiram os de buscar demais e os de reorganizar o código. Quando proibiram junções entre domínios, o trabalho saiu do banco, que tem um planejador de consultas, e foi para a aplicação, que não tem. Depois, com prática, os dois caíram [@eldenk2025, p. 3].

A conclusão dos autores surpreende em um texto sobre microsserviços: o fator que mais ajudou foi **organizar o programa central em módulos**, e não tirar pedaços dele. Eles sugerem começar por aí [@eldenk2025, p. 4]. E avisam dos limites: uma empresa, uma pandemia no meio, a equipe subindo de 10 para 100 pessoas e voltando a 30, e relatórios menos detalhados a partir de 2024.

## O ganho veio de separar o quê?
Um experimento publicado como texto preliminar em 2026 ajuda a não confundir as coisas. Swayam Katole construiu a mesma loja de dois jeitos, em um programa só e em serviços, e deixou os **dois com o mesmo banco compartilhado**. Com 100 usuários simulados, a versão em serviços atendeu 5,4% mais pedidos, e o tempo dos 5% mais lentos caiu 39%. Com 50 usuários, ficaram parecidas [@katole2026, p. 1].

O resultado é modesto: uma loja de teste, rodadas de um minuto, um autor. Ele serve para uma pergunta. Se apareceu ganho **sem** separar o banco, quem atribui à separação dos dados todo benefício dos serviços está somando duas coisas. Quando alguém lhe mostrar um antes e depois, pergunte o que mais mudou naquele mês.

## O que a pesquisa brasileira acrescenta
Daniel Krug, na PUC do Rio Grande do Sul, reuniu desvantagens de microsserviços em artigos, textos da prática e entrevistas. A consistência dos dados aparece entre as três mais citadas nos artigos, atrás da complexidade de operar e do custo inicial [@krug2024, p. 31-32]. A recomendação dele repete, com palavras próprias, a tese desta aula: limitar o escopo de dados de cada serviço, com um único responsável por dado [@krug2024, p. 57].

Taylor Lopes, na Universidade de Brasília, registra a distância entre a recomendação e a prática. O ideal é cada serviço com seu banco, e isso nem sempre é viável. Ele cita um estudo em que a maioria migrou **mantendo** a ligação com o banco antigo, sabendo que isso reduziria parte dos benefícios. O banco pode ficar para depois, resume, mas não para sempre [@lopes2021, p. 32-33].

São dissertações de mestrado, com amostras pequenas. O valor delas está em mostrar que a dificuldade não é um problema de quem fez errado. Ela é o caminho comum.

## Quando separar foi o erro
O padrão tem partidários, e o conselho contrário também tem dados. Uma das pessoas ouvidas por Laigner descreve a origem do problema dela: separou-se código que não deveria ter sido separado, só por causa do **tamanho**, e a consistência eventual se espalhou por toda parte [@laigner2021, p. 10].

Quatro sinais de que a fronteira está no lugar errado:

- Os dois serviços mudam sempre na mesma semana.
- Quase toda operação de um pergunta ao outro.
- A cópia de um tem quase todos os campos do outro.
- Existe uma regra que os dois precisam conferir juntos, várias vezes por minuto.

Um sinal sozinho pede atenção. Três pedem uma conversa sobre juntar. Voltar a ser um serviço é uma decisão técnica, e costuma ser tratada como derrota. Trate como devolução: o que foi comprado não servia.

::: debate Compartilhar o banco é sempre um defeito?
**Taibi, Lenarduzzi e Pahl** perguntaram a 27 profissionais experientes que práticas fazem mal. Dez apontaram o dado compartilhado, com dano mediano de 6,05 em uma escala até 10. Fronteiras no lugar errado ficaram acima, com 8 [@taibi2019, p. 8].

**Xiang e colegas** encontraram o compartilhamento em 37 de 51 sistemas, com motivos que as equipes sabem explicar [@xiang2021, p. 6].

**A leitura da aula:** os dois resultados combinam. Compartilhar incomoda, e cortar errado incomoda mais. Se você não sabe onde cortar, fique com esquemas separados no mesmo servidor, que são baratos de mover, até a fronteira parar de mudar.
:::

## "Eventual" precisa de um número
Consistência eventual quer dizer que, se as mudanças pararem, as cópias acabam iguais. A definição não diz quando. No levantamento de Laigner, 15,68% das respostas sobre dificuldades citam esse ponto. O problema descrito é de raciocínio: não se sabe se a cópia já chegou, nem se um processo que passou por vários serviços terminou [@laigner2021, p. 10].

A palavra vira desculpa quando ninguém completa a frase. "É eventual" encerra a conversa sobre um defeito que dura desde terça. "É eventual, e 95% chegam em 5 segundos; acima de um minuto, alguém é acordado" abre a conversa certa. A primeira frase descreve uma propriedade. A segunda descreve um serviço.

## Quem paga pelo intervalo
Os estudos contam incidentes, consultas e tarefas. A pessoa que comprou o plano na frente da estação e foi cobrada mesmo assim não aparece em nenhum. Para ela, o sistema mentiu: ele acabou de confirmar a compra.

Três cuidados custam pouco. **Diga o estado na tela:** "plano confirmado; pode levar alguns segundos para valer na estação". **Corrija sem esperar reclamação:** se o evento chegou depois da viagem, devolva o valor e avise. Quem não reclama é, muitas vezes, quem tem menos tempo e menos informação para isso. **Dê ao atendimento os dois lados:** quem atende precisa ver o que cada serviço sabia, e quando. Sem isso, a pessoa é tratada como se estivesse enganada.

# agora
## Um roteiro para a segunda-feira
Escolha **dois** serviços ou módulos que hoje se misturam. O roteiro segue a ordem que funcionou para GitHub e GitLab, em tamanho pequeno.

1. **Faça a lista de tabelas e escreva um dono ao lado de cada uma.** Onde aparecerem dois nomes, pare e converse. Essa conversa é o passo mais valioso.
2. **Ache o que atravessa.** Consultas que juntam tabelas dos dois lados e transações que gravam nos dois. Guarde em um arquivo.
3. **Impeça que a lista cresça.** Um verificador nos testes recusa novidades. O que já existe fica anotado como exceção.
4. **Classifique cada travessia.** Perguntar, copiar, registrar na decisão ou levar para a plataforma de dados.
5. **Resolva as da maior classe primeiro.** Ganha-se prática com casos repetidos.
6. **Troque a credencial.** Só quando a lista estiver vazia. É o que torna a fronteira verdadeira.
7. **Meça a separação física.** Mude de servidor se um lado atrapalhar o outro. Se não atrapalhar, você terminou.

Muitos times podem parar no passo 6 e ficar bem por anos.

## A ficha de uma cópia
Toda cópia precisa caber em uma ficha. Esta é a de viagens, preenchida.

| Item | Cópia do plano, em viagens |
|---|---|
| Dono | Clientes |
| Decisão que usa a cópia | Destravar e cobrar |
| Campos | Código da pessoa, plano, versão, início da validade |
| Atraso combinado | 95% dos eventos em até 5 segundos |
| Quem lê logo depois de escrever | Quem acabou de comprar: o pedido leva a versão |
| Se a pessoa não existir na cópia | Cobrar como avulso e marcar para revisão |
| Se o dono apagar a pessoa | Esvaziar o código em até 1 dia |
| Como conferir | 500 pessoas por minuto, comparadas com o dono |
| Quem acorda se atrasar | A equipe de viagens |
| O que ela **não** pode fazer | Mudar o plano |

Os valores são inventados. A linha mais discutida costuma ser a do meio, "se a pessoa não existir na cópia". Ela decide quem sofre com o atraso, e por isso não deveria ser escolhida por quem escreve o código às seis da tarde.

## Como falar com quem pegou o atalho
Quem leu a tabela do outro tinha pressa e um motivo. Se a conversa começar pela regra, o próximo atalho será escondido. Uma ordem que ajuda, sugerida pela aula:

- **"O que você precisava decidir?"** Leva a conversa da tabela para a decisão. Muitas vezes a pessoa precisa de menos do que copiou.
- **"Quanto atraso você aguenta?"** Se a resposta for "nenhum", pergunte o que acontece hoje, com o banco direto, quando a página fica aberta cinco minutos.
- **"O que nos impediu de oferecer isso antes?"** O dono que demora três meses para criar uma consulta fabrica atalhos.
- **"Em que dia você consegue trocar, e do que precisa?"** Uma data, um responsável e a consulta nova no ar **antes** de a permissão cair.

A credencial fecha a porta. Ela só é justa quando já existe outra porta aberta. Tirar a permissão primeiro e discutir depois ensina às equipes que a fronteira é um castigo.

### A planilha das 6h40
Às vezes o atalho tem três anos, e o que depende dele ninguém sabe dizer. As duas mensagens abaixo chegaram a Bertolina na mesma terça-feira, 10 de novembro. A fábrica de uniformes escolares, as pessoas e os números são fictícios.

**De Severino, da equipe de pedidos:** "Na semana passada, fechamos o acesso direto às nossas tabelas. Em setembro, trocar o nome de uma coluna levou três semanas, porque não sabíamos quem lia. Avisamos no canal técnico há um mês. Faz parte do plano que você aprovou."

**De Delfina, de compras:** "A minha planilha das 6h40 veio com zero pedidos novos, sem erro nenhum. Comprei tecido com base nela e faltaram 3.400 metros. A compra de urgência saiu 18% mais cara. Ninguém me avisou."

As duas dizem a verdade. O canal técnico existe, e Delfina não está nele. A planilha recebeu uma recusa do banco e a mostrou como zero. A cerca é boa, e fechou com alguém do lado de dentro. A 22 reais o metro, os 18% custaram 13.464 reais.

**O que nenhuma das duas mensagens conta.** Há dois anos, Delfina pediu à equipe de pedidos uma consulta para as compras. O pedido foi encerrado com "fora do escopo". Ela abriu a planilha, achou o endereço do banco com um colega e resolveu em uma tarde. O e-mail que ela manda às 7h, com o tecido da semana, é lido pela diretoria. É por ele que a conhecem. Se a equipe de pedidos publicar o mesmo número, ele deixa de ser dela.

Severino também tem algo a proteger. A fronteira fechada é a entrega que ele vai mostrar na avaliação do ano. Reabrir parece recuo.

Os dois defendem um território, e isso é comum. Graham Brown, Craig Crossley e Sandra Robinson pediram a pessoas empregadas que falassem de algo importante no trabalho delas, e a um colega de cada uma que as avaliasse. Onde havia confiança, sentir-se dona da coisa levava menos a cercá-la. Mas, quando alguém a cercava assim mesmo, o colega via essa pessoa como **bem menos** colaborativa [@brown2013]. Lemos o resumo, e tabela de banco não estava na lista. Leve daí uma cautela para a fronteira desta aula. Ter um dono só é uma regra técnica. O jeito de fechar a porta diz às outras áreas o que o dono pensa delas.

**A escolha, em novembro.** O pico das escolas vai até o começo de fevereiro, e a pressa atrapalha os dois lados.

| Caminho | A favor | O preço |
|---|---|---|
| Manter fechado e montar um arquivo diário nesta semana | A fronteira fica de pé | Número novo, sem conferência, no mês em que errar custa mais |
| Reabrir tudo até fevereiro | Delfina volta a trabalhar amanhã | O "só por enquanto" que ninguém encerra |
| Reabrir três colunas, em uma visão só de leitura, com credencial no nome de Delfina e fim em 2 de fevereiro | Pouco exposto, com nome e data | 12 semanas sem poder mudar essas colunas; a equipe de pedidos passa a cuidar delas às 6h40 |

Severino escolhe a terceira linha, contrariado. Das 19 colunas que a planilha lia, só três entram na conta do tecido. Ele assume algo que não queria: se a visão falhar de madrugada, quem levanta é a equipe dele. Delfina refaz as fórmulas em dezembro, o pior mês, e aceita que o número passe a sair com o nome da equipe de pedidos. O e-mail das 7h continua sendo dela, com a parte que nenhuma tabela traz: que fornecedor atrasa e que escola sempre muda de ideia.

::: exercicio Escreva o aviso que alcança quem você não conhece
Você vai fechar um acesso direto e desconfia que existem leitores fora da sua lista. Escreva o aviso, em até cinco frases, e diga por onde ele vai.
:::
::: solucao
Uma versão: "Em 2 de fevereiro, as tabelas de pedidos deixam de aceitar leitura direta. Se você tem planilha, painel ou rotina que mostra pedidos, provavelmente é o seu caso, mesmo que nunca tenha falado conosco. Responda com o nome do arquivo e a decisão que depende dele, e montamos a consulta antes da data. No dia 12 de janeiro, das 9h às 11h, vamos fechar por duas horas, para ver o que para. Depois do fechamento, quem tentar ler recebe um **erro com este texto**, e nunca uma lista vazia."

**Por onde vai:** aos endereços que o registro de acesso do banco mostrou nas últimas quatro semanas, às chefias das áreas e ao canal técnico, nessa ordem.

**Correção, de 0 a 5.** Descreve o leitor pela situação dele, e não pelo nome da tabela (1). Oferece a porta nova antes de fechar a velha (1). Ensaia o corte (1). Garante que a falha faça barulho (1). Procura os leitores no registro, e não só em quem já está no canal (1).
:::

**Um degrau acima.** Uma principal lê o registro de acessos antes do plano e trata cada leitor escondido como um pedido que alguém recusou. Bertolina leu o e-mail das 7h durante três anos e elogiou a rapidez, sem perguntar de onde vinha. Também aprovou a fronteira sem perguntar quem estava do outro lado. E o "fora do escopo" de dois anos atrás respondia a uma meta que ela escreveu: a equipe de pedidos era medida por funções de venda. Atender compras não contava.

## Separar em etapas que têm volta
O GitLab dividiu a mudança em sete fases, e em seis delas voltar atrás era trivial [@gitlab2022a]. A ideia serve para qualquer tamanho. A tabela adapta as fases a uma equipe pequena.

| Etapa | O que muda | Como volta |
|---|---|---|
| 1. Anotar | O verificador lista as travessias | Desligar o verificador |
| 2. Zerar | O código deixa de atravessar | Reverter o código |
| 3. Fingir | Duas conexões, as duas para o mesmo banco | Apontar para uma só |
| 4. Trancar | Cada conexão com a sua permissão | Devolver a permissão |
| 5. Ler do novo | Leituras vão para uma réplica | Voltar as leituras |
| 6. Trocar | Escritas vão para o banco novo | Só com ensaio: aqui a volta custa |

A etapa 3 é a mais engenhosa. O programa se comporta como se já houvesse dois bancos, e nada ainda mudou de lugar. Todo defeito que aparecer ali aparece barato. E a tabela mostra onde uma equipe pode parar: quem só queria a fronteira termina na 4. A troca com o sistema no ar é assunto de [aula:migrarbanco].

## Conferir a cópia sem parar nada
Eventos se perdem, e códigos têm defeitos. A cópia que ninguém compara com a origem vai divergir, e a primeira notícia virá de um cliente. O conferente do GitLab passa em lotes, compara e agenda consertos [@gitlab2022a]. Este é o mesmo desenho, em miniatura.

```python rodar
dono = {i: "anual" if i % 3 else "avulso" for i in range(1, 21)}
copia = dict(dono)
copia[6] = "anual"
del copia[14]
copia[99] = "avulso"
LOTE = 5


def volta(dono, copia):
    codigos = sorted(dono.keys() | copia.keys())
    for i in range(0, len(codigos), LOTE):
        for c in codigos[i : i + LOTE]:
            if c not in copia:
                yield i // LOTE + 1, c, "falta na cópia"
            elif c not in dono:
                yield i // LOTE + 1, c, "sobra na cópia"
            elif dono[c] != copia[c]:
                yield i // LOTE + 1, c, "valor diferente"


for lote, codigo, problema in volta(dono, copia):
    print(f"lote {lote}, pessoa {codigo}: {problema}")
print("total igual não prova nada:", len(dono), len(copia))
```

Três defeitos diferentes, e a última linha explica por que somar não serve: a pessoa que falta e a que sobra se cancelam, e os totais são iguais. Compare registro a registro, ou por um resumo de cada lote.

Quanto tempo um defeito fica escondido? Com $N$ registros e lotes de $b$ por minuto, uma volta leva $N/b$ minutos. Um defeito que surge em hora qualquer espera, em média, meia volta. Com 20 mil pessoas e 500 por minuto, a volta leva 40 minutos, e a espera média é de 20.

::: limite O falso alarme do conferente
O conferente também lê duas coisas em horas diferentes. Se a pessoa mudou de plano há um segundo, ele verá uma diferença que não é defeito. Compare a versão, e só conte como erro o que continuar diferente depois do atraso combinado. E faça o conserto a partir do dono, nunca pela média dos dois.
:::

## Exercícios
::: exercicio 1. Que cerca é essa?
Um posto de saúde tem três serviços no mesmo servidor. Agenda e farmácia usam esquemas próprios, e todos usam a mesma senha. Prontuário tem esquema e senha próprios. Que serviços estão separados? O que você muda primeiro?
:::

::: solucao
Prontuário está protegido: quem não tem a senha dele não lê. Agenda e farmácia têm endereços separados e nenhuma cerca, porque a senha é a mesma. O esquema próprio ali é um combinado.

Mude primeiro a senha de agenda e farmácia, uma para cada. Antes de tirar permissões, registre por algumas semanas quem lê o quê, para não descobrir a dependência no dia da parada. Dado de saúde pede ainda a conferência de quem tem a senha do prontuário.
:::

::: exercicio 2. Perguntar, copiar ou registrar
Para cada caso, escolha um caminho e diga por quê: (a) a loja mostra o nome da vendedora na lista de pedidos; (b) o banco confere o saldo antes de um saque; (c) a escola imprime o boletim de um ano atrás com o nome que a turma tinha; (d) a diretoria quer a média de vendas por região nos últimos cinco anos.
:::

::: solucao
(a) Copiar: um nome com minutos de atraso não muda decisão nenhuma, e a lista não deve cair por causa do cadastro. (b) Perguntar, e mais: a conferência e o débito precisam ser uma operação só no dono do saldo. Perguntar o saldo e depois pedir o débito repete a conferência que não segura. (c) Registrar: o boletim é o retrato de uma decisão, com o nome daquele ano. (d) Plataforma de dados.

Se você respondeu "copiar" em (c), pense no que acontece quando a turma muda de nome e a cópia, corretamente, se atualiza.
:::

::: exercicio 3. A segunda conferência
Uma equipe propõe: "viagens confere que a pessoa existe, grava a viagem e confere de novo; se ela sumiu, apaga a viagem". Isso garante que não haja órfãs? Use o teorema.
:::

::: solucao
Não. A exclusão pode chegar depois da segunda conferência, e a viagem fica órfã. A proposta diminui a janela e não a fecha. Vale a pena? Ela dobra as chamadas ao dono e ainda exige a limpeza. Com a limpeza no lugar, nem a primeira conferência é necessária para a integridade. Ela continua útil para dar uma resposta boa a quem digitou um código errado.
:::

::: exercicio 4. Repartir o limite
O limite é de 50 reais, repartido em 30 para cobrança e 20 para viagens. Uma pessoa deve 5 em cobrança e 18 em viagens e começa um passeio que vai custar 6. O que acontece? Proponha uma repartição melhor para quem usa muito a bicicleta e pouco o resto, e diga o que ela arrisca.
:::

::: solucao
Viagens calcula $18 + 6 = 24 > 20$ e recusa. O total seria $5 + 24 = 29$, bem abaixo de 50. É o preço da independência: recusas desnecessárias.

Com 10 e 40, o passeio é aceito. O risco muda de lado: um lançamento de 12 em cobrança passa a ser recusado. Uma saída é começar de um jeito e deixar que os serviços transfiram folga entre si quando a parte de um passar de 80%. A transferência precisa ser combinada para que a folga saia de um **antes** de entrar no outro. Na ordem inversa, por um instante a soma dos limites passa de 50.
:::

::: exercicio 5. Leitura crítica
Um artigo na internet diz: "o GitLab separou o banco e ficou cinco vezes mais rápido, então vamos fazer o mesmo". O texto do GitLab fala em reduzir pelo menos cinco vezes a duração média das consultas de um conjunto de conexões assíncronas [@gitlab2022b]. O que há de errado na frase?
:::

::: solucao
**O alvo.** O número é de um conjunto de consultas de tarefas em segundo plano, e não do produto.

**A causa.** O próprio texto explica que a melhora veio quando aumentaram o limite de conexões, porque a folga nova permitiu isso. Antes, elas eram represadas para não derrubar o banco.

**A situação.** O GitLab se aproximava do limite de uma máquina muito grande. Quem usa 10% de uma máquina média não tem a mesma folga a ganhar.

**O que dizer:** "o relato mostra que separar por carga funciona quando a carga é o problema. Qual é a nossa carga de escrita por grupo de tabelas?".
:::

::: exercicio 6. O banco que voltou no tempo
O serviço de clientes foi restaurado para as 2h. Agora são 10h. A maior versão de plano que clientes conhece para a pessoa 9 é a 3. Viagens tem a versão 5 dela. A pessoa abre o aplicativo e troca de plano. O que acontece se clientes emitir a versão 4? Proponha uma saída.
:::

::: solucao
Viagens recebe a versão 4, compara com a 5 que já tem e a descarta como antiga. A troca verdadeira some, e nenhum erro aparece.

Duas saídas defensáveis. **Recuperar antes de abrir:** clientes pergunta aos vizinhos a maior versão que cada um viu e recebe de volta as mudanças das 2h às 10h. **Pular adiante:** ao restaurar, clientes soma um salto grande às versões, como 1.000, de modo que a próxima seja maior que qualquer uma já emitida. O salto evita o descarte e não recupera as mudanças perdidas; é preciso fazer as duas coisas, ou avisar as pessoas afetadas.
:::

::: exercicio 7. Questão de qualificação: a cooperativa de entregas
A cooperativa fictícia Boa Rota tem uma aplicação só e um banco de 400 GB. A diretoria quer quatro serviços em seis meses: cooperados, entregas, pagamentos e avaliações. Uma medição mostra: 71% das escritas são de entregas; há 38 consultas que juntam entregas e cooperados, 24 que juntam entregas e pagamentos e 2 que envolvem avaliações. A regra "ninguém recebe pagamento por entrega contestada" é conferida em uma transação que grava em entregas e pagamentos. Um cooperado que se desliga tem os dados apagados hoje por chave estrangeira em cascata. São 7 pessoas na equipe. Houve duas paradas no ano, ambas por consultas de relatório. Escreva a recomendação em duas páginas, com o que faria você mudar de ideia.
:::

::: solucao
**Uma resposta defensável: tirar os relatórios do banco, criar fronteiras virtuais e separar fisicamente só avaliações, se houver motivo.**

*O que doeu.* As duas paradas vieram de relatórios. Uma réplica de leitura ou a plataforma de dados resolve a dor sem criar serviço nenhum. É o primeiro mês.

*Fronteiras virtuais.* Quatro esquemas, com credenciais e um verificador que recusa travessias novas. As 64 travessias viram lista de trabalho. São os meses 2 a 4.

*Entregas e pagamentos ficam juntos.* Há 24 consultas e uma regra que precisa de uma transação. Separá-los obrigaria a refazer essa regra com vários passos e compensação, em troca de um benefício que a medição não mostra.

*Avaliações.* Duas travessias apenas. É a candidata natural para aprender, se alguém precisar publicar avaliações em outro ritmo.

*Cooperado que se desliga.* Mesmo com esquemas no mesmo servidor, a chave entre eles ainda funciona, e deve ficar. Se um dia houver servidores separados, troque a cascata por exclusões anotadas e limpeza, com prazo escrito, porque são dados pessoais.

*Sete pessoas, quatro serviços.* Cada serviço pede plantão, monitoramento e publicação. A conta está em [aula:micro].

*O que me faria mudar de ideia.* Se as escritas de entregas estiverem perto do limite da máquina, elas são o corte certo, como foi no GitLab, e a regra do pagamento contestado terá de ser redesenhada. Se a cooperativa for dividir a equipe em duas, com calendários próprios, a fronteira entre elas passa a valer mais.

**Critérios de correção.** Ligar o remédio à dor medida (2 pontos). Tratar a transação entre entregas e pagamentos (2). Tratar a exclusão do cooperado (2). Usar as travessias para escolher o corte (2). Condição de mudança verificável (1). Plano que cabe em sete pessoas (1). Defender os quatro serviços é possível, desde que a resposta explique quem garante a regra do pagamento e o que acontece no intervalo.
:::

## Um projeto de pesquisa pequeno e viável
**Pergunta.** Que parte das leituras de uma cópia acontece logo depois de uma escrita da mesma pessoa?

**Por que vale.** O primeiro programa mostrou que o erro depende quase todo dessa parcela. Não encontramos nesta busca uma medida dela em sistemas de empresas.

**Método.** Em um serviço com cópia, registre por quatro semanas a hora de cada escrita no dono e de cada leitura na cópia, por pessoa, com o código trocado por um número sem significado. Calcule a distância entre cada leitura e a última escrita da mesma pessoa. Compare com o que se esperaria se as duas fossem independentes.

**Ameaças à validade.** A própria tela pode provocar a leitura, ao recarregar depois de salvar: separe leituras feitas pela pessoa das feitas pelo programa. Um serviço só não representa outros. Horário de pico aproxima leituras e escritas sem que uma cause a outra: compare dentro da mesma hora.

**O que mudaria uma decisão.** Se a parcela for menor que 1%, a cópia comum serve. Se passar de 10%, leve a versão no pedido.

# lembrar
## O que está firme e o que ainda se discute
| Afirmação | Que tipo de apoio existe |
|---|---|
| Incluir referências é seguro sem conversa; apagar não é | Demonstração, aqui e em Bailis e colegas |
| Dois serviços que não se falam não garantem um limite comum | Demonstração |
| Regras conferidas no código deixam passar violações em carga extrema | Medido em um ambiente de desenvolvimento |
| Ligações entre serviços costumam ficar sem garantia | Visto em nove aplicações abertas |
| Separar um banco grande alivia a carga | Relatos de duas empresas, com medida própria |
| Organizar em módulos antes reduz incidentes | Um relato de uma empresa |
| Um banco por serviço torna as equipes mais rápidas | Não encontramos medida que isole esse efeito |

A última linha é a promessa mais repetida do padrão. Ela pode ser verdadeira. As equipes que separam o banco mudam muitas outras coisas ao mesmo tempo, e nenhum dos estudos que lemos conseguiu separar uma da outra.

## O debate: o banco deveria ajudar?
Hoje, quem separa os dados reconstrói à mão boa parte do que o banco fazia. Há três respostas para isso.

**Mudar os bancos.** Laigner e colegas concluem que práticas de programação não bastam sozinhas. Eles pedem um sistema de dados que conheça os serviços e permita **declarar** as ligações entre eles, para que alguém as garanta [@laigner2021, p. 1, 11]. O mesmo grupo criou um teste comparativo, com um mercado virtual, para medir quanto custa cumprir essas garantias em plataformas atuais [@laigner2024].

A tese de um dos autores leva a ideia até um protótipo. Nele, cada serviço continua com os próprios dados, e o banco enxerga os eventos que passam entre eles, o que lhe permite garantir as transações [@laigner2025, p. ii-iii]. É um sistema de pesquisa. Ele responde a uma pergunta antiga, a de saber se quem trabalha com eventos está condenado à consistência eventual, com um "não necessariamente".

**Mudar a fronteira.** Os engenheiros da Carbon Health propõem módulos bem separados dentro de um programa só, e serviços apenas depois [@eldenk2025, p. 4]. A chave estrangeira continua valendo, e a disciplina vem do código. O caminho está em [aula:modular].

**Mudar a expectativa.** Helland aceita que cada serviço vive no próprio tempo e pede que o projeto fale disso abertamente. Uma loja que aceita o preço de ontem por alguns minutos depois da meia-noite não tem um defeito. Ela tem uma regra [@helland2005, p. 4].

As três não se excluem. Para uma equipe que decide hoje, a segunda e a terceira estão ao alcance. A primeira depende de produtos que ainda estão em teste.

Há um meio-termo em estudo. Pedro Pereira e António Rito Silva, da Universidade de Lisboa, testaram em um simulador uma garantia mais forte que a comum: quem lê de vários serviços recebe um conjunto de versões que combinam entre si. Em um sistema com muitas regras de negócio, eles relatam que o código ficou menos complexo [@pereira2022]. E no teste comparativo de Laigner, copiar respeitando causa e efeito custou pouco a mais que copiar de qualquer jeito, na configuração que mediram [@laigner2024, p. 13]. São protótipos em máquinas de laboratório. Mesmo assim, eles enfraquecem o argumento de que cuidar da ordem é caro demais.

## Problemas em aberto
**Como declarar uma ligação entre serviços e saber que ela foi violada?** Laigner e colegas listam isso entre os recursos que faltam [@laigner2021, p. 11]. *Como investigar:* escrever as ligações em um arquivo, gerar a limpeza e o conferente a partir dele e medir quanto tempo cada violação dura. *Ameaça:* só se medem as ligações que alguém lembrou de escrever.

**Quanto custa a consistência que se desiste de ter?** O teste comparativo mede a velocidade de garantir [@laigner2024]. Falta o outro lado: quanto custa, em atendimento e devoluções, **não** garantir. *Como investigar:* ligar os chamados de atendimento às diferenças que o conferente acha. *Ameaça:* muita gente prejudicada não reclama.

**Quando juntar de volta?** Não encontramos nesta busca um critério testado para desfazer uma separação. *Como investigar:* em empresas que voltaram atrás, comparar as travessias por dia antes e depois. *Ameaça:* só se conhece quem contou que voltou.

## Cinco perguntas para uma revisão de arquitetura
1. Para cada tabela, quem pode dizer que um valor está errado?
2. Que credencial cada serviço usa, e o que mais ela abre?
3. Que decisão usa cada cópia, e quanto atraso essa decisão aguenta?
4. Quando o dono apaga um registro, quem fica sabendo, e em quanto tempo?
5. Que regra precisa de dados de dois donos, e o que acontece quando ela falha?

A quarta é a que mais silencia uma sala. Se ninguém souber, comece por ela: peça uma contagem de órfãos. O número vale mais que a discussão.

## O que faria esta aula mudar de conselho
Se bancos comuns passassem a garantir ligações entre servidores separados com custo baixo, metade de "Linha a linha" viraria história. Se um estudo com várias equipes mostrasse que a fronteira por esquema não segura na prática, eu recomendaria ir direto ao servidor próprio. E se a maior parte das leituras nas cópias acontecesse longe das escritas, o cuidado com a versão no pedido seria exagero.

## Leve com você
- **Dono é quem muda, quem define e quem apaga.** Faltando um dos três, o dado está sem dono.
- **A cerca começa na permissão.** O servidor vem depois, se um lado pesar no outro.
- **O atraso escolhe quem acabou de agir.** Meça essa pessoa, e não a média.
- **Perguntar, copiar ou registrar** é uma escolha por decisão.
- **Quem apaga precisa avisar.** Incluir é seguro sem conversa; apagar não é.
- **Toda cópia tem ficha e tem conferente.**
