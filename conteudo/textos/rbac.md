# ideia
## Um papel liga duas listas, e um grupo só tem uma
Quando Davi escreve "secretaria" no sistema, ele cria uma coisa com dois lados. De um lado ficam as pessoas. Do outro, as permissões. Ravi Sandhu e colegas, no artigo de 1996 que organizou o assunto, usam essa diferença para separar o papel do **grupo**. O grupo costuma ser uma lista de pessoas, e o que ele pode fazer está espalhado pelos arquivos e tabelas do sistema. O papel junta as duas listas em um lugar só [@sandhu1996, p. 5 da cópia do NIST].

A diferença parece de vocabulário até o dia da auditoria. Helena pergunta "o que esta função pode fazer?". Com papel, a resposta está em uma página. Com grupo, alguém percorre o sistema inteiro para montá-la.

::: definicao Estado de um controle por papéis
Quatro conjuntos e duas ligações. $U$ são as pessoas, $R$ os papéis, $P$ as permissões e $S$ as sessões. A ligação $UA \subseteq U \times R$ diz quem tem qual papel. A ligação $PA \subseteq P \times R$ diz o que cada papel pode. Uma pessoa $u$ alcança a permissão $p$ quando existe um papel $r$ com $(u,r) \in UA$ e $(p,r) \in PA$.
:::

As **sessões** são a peça que quase todo mundo esquece. No modelo, quem tem três papéis entra no sistema e ativa os que precisa naquela hora [@sandhu1996, p. 7 da cópia do NIST]. Muitos sistemas pularam essa parte: a pessoa entra e leva tudo de uma vez. Guarde o detalhe. Ele volta quando falarmos de férias e de substituições.

O nome é dos anos 1990, e a prática chegou antes do nome. O Dresdner Bank pôs no ar em 1990 um sistema próprio em que o acesso vinha da combinação de cargo e função, porque não achou nada pronto para comprar [@schaad2001, p. 2 da cópia do autor]. A academia encontrou o banco onze anos depois e escreveu o caso. É um dos poucos retratos de um sistema grande, com números, e vamos usá-lo a aula inteira.

## Um atributo é um dado que alguém prometeu manter certo
No ABAC, a decisão sai da comparação de dados: sobre a pessoa, sobre o objeto e sobre a situação. O guia do NIST define assim, e acrescenta uma frase que costuma ser lida depressa: o papel e o grupo também são atributos, só que escolhidos de antemão [@nist800162, p. vii]. Nesse sentido, o RBAC é um ABAC com um atributo só, chamado papel.

O que muda, então, é de onde vem a confiança. Em um papel, alguém tomou uma decisão: "Rute entra na secretaria". Em um atributo, alguém registrou um fato para outro fim: o RH anotou o campus de Rute para pagar o vale-transporte. Cinco anos depois, uma regra passa a usar aquele campo para abrir a tabela de notas. A pessoa do RH não sabe que virou porteira.

O próprio NIST escreveu um segundo guia, só sobre isso. A frase central é seca: se alguém recebe um valor errado, "por complacência, erro, atraso ou malícia, o resultado é o mesmo", um acesso indevido [@nist800205, p. 1, tradução nossa]. A regra pode estar perfeita.

::: definicao Atributo de acesso
Um par de nome e valor sobre uma pessoa, um objeto ou uma situação, com três promessas junto: **quem** o mantém, **em quanto tempo** ele acompanha a realidade e **o que fazer** quando ele falta.
:::

As três promessas são desta aula. Sem elas, o que se tem é um campo de cadastro.

## Nenhum dos dois diz mais do que o outro
Existe um argumento comum em reunião: "RBAC não consegue expressar isso". Em um instante parado no tempo, ele é falso, e a prova é curta.

::: teorema Em uma foto, os dois dizem o mesmo
Dado um conjunto finito de pessoas e permissões, toda situação de acesso que se escreve com papéis se escreve com atributos, e o contrário também vale.
:::

::: demonstracao
De papéis para atributos: dê a cada pessoa um atributo cujo valor é o conjunto dos papéis dela, e a cada permissão o conjunto dos papéis que a contêm. A regra "os dois conjuntos têm um elemento em comum" devolve exatamente o acesso original.

De atributos para papéis: fixe o instante, com os valores daquele momento. Para cada pessoa $u$, calcule o conjunto $P_u$ das permissões que a regra lhe dá. Crie um papel para cada conjunto diferente que apareceu e ponha cada pessoa no seu. O acesso é o mesmo. O número de papéis é, no máximo, o número de pessoas.
:::

Leia o que a prova deixa de fora. Ela congela o tempo. Os papéis que ela cria não têm nome, e ninguém saberia explicá-los a Helena. No dia seguinte alguém muda de campus, e a tradução precisa ser refeita.

A escolha entre os dois, portanto, não é sobre o que se consegue dizer. É sobre **três custos**: o de mudar, o de explicar e o de errar. Todo o resto da aula mede esses três.

| quando... | com papéis | com atributos |
|---|---|---|
| abre um campus | alguém cria e revisa papéis | alguém cadastra um valor |
| a auditoria pergunta o que uma função pode | lê a lista | calcula, para uma pessoa, um objeto e uma hora |
| uma pessoa muda de lugar | alguém troca o papel dela | ninguém faz nada, se o cadastro acompanhar |
| o cadastro está errado | o papel continua certo | a porta abre ou fecha para a pessoa errada |

## Há uma terceira família, e ela responde a outra pergunta
"Quem pode ver este documento? Quem o dono convidou." Não há papel nem atributo nessa frase. Há uma **relação** entre uma pessoa e uma coisa.

Esse é o desenho do Zanzibar, o sistema de autorização que o Google descreveu em 2019. Ele guarda frases curtas do tipo "a pessoa 11 é membro do grupo de engenharia" e "membros da engenharia leem o documento tal". Eram mais de dois trilhões delas, com milhões de perguntas por segundo [@pang2019, p. 1 e 3]. O nome da família é controle por relações.

Para a universidade de Davi, a relação aparece onde o professor só lança nota **das turmas dele**. Criar um papel por turma seria absurdo. Um atributo "turmas" na ficha da professora funciona, e já é uma lista de relações com outro nome. Quando a pergunta natural é "o que esta pessoa é **desta** coisa?", pense em relação.

As linguagens recentes juntaram as três. Cedar, publicada em 2024 por pesquisadores da Amazon e de universidades, escreve papel, atributo e relação na mesma regra [@cutler2024, p. 4]. A briga entre famílias está virando, na prática, uma pergunta de desenho: qual fato mora onde?

## Às vezes o direito depende do que você já leu
Falta um caso em que nem papel, nem atributo, nem relação bastam sozinhos. David Brewer e Michael Nash o descreveram em 1989, a partir das firmas que analisam empresas para o mercado financeiro. Uma analista pode estudar qualquer companhia de petróleo. Depois de ler os dados internos de uma, não pode mais ler os da concorrente. A permissão de hoje depende do **histórico** dela [@brewer1989]. Chamaram isso de política da muralha.

Duas analistas com o mesmo papel, o mesmo setor e a mesma hora recebem respostas diferentes. Dá para escrever isso com um atributo, "empresas já consultadas", desde que alguém o atualize a cada leitura. É um atributo que o próprio acesso modifica, e por isso a tabela do dicionário precisa de mais cuidado com ele.

Na universidade, o caso existe em ponto pequeno. Quem participa da banca que julga um recurso não deveria ter lançado a nota em discussão. Ninguém no papel "banca" está errado. O que está errado é a combinação com o passado. Quando um pedido trouxer a palavra "já", como em "quem já avaliou não reavalia", procure o histórico antes de criar um papel.

## Quem estuda o assunto discorda sobre o destino
Três posições, com bons autores em cada uma.

**Papel no centro, atributo para apertar.** Richard Kuhn, um dos pais do RBAC, com Edward Coyne e Timothy Weil. O papel dá o teto do que se pode, e os atributos só tiram. Perde-se flexibilidade e ganha-se a resposta à pergunta de Helena [@kuhn2010, p. 3 da cópia do NIST]. É a escolha da universidade no caso da aula.

**Atributo no centro.** O guia do NIST de 2014 descreve o controle por identidade e por papéis como trabalhoso, e insuficiente para políticas do mundo real, sobretudo quando se partilha dado entre organizações [@nist800162, p. vii]. O mesmo guia avisa que não compara custo com os outros modelos, e que desenvolver e manter ABAC pode custar mais do que rende no longo prazo [@nist800162, p. vii e 19].

**Muitos papéis, e tudo bem.** Aaron Elliott e Scott Knight acham o ABAC insuficiente sozinho, porque fica muito difícil dizer o que uma pessoa pode. E acham o medo da explosão exagerado: com boa estrutura, ter mais papéis do que gente é administrável [@elliott2015, p. 2 e 3].

Repare que a discordância entre a primeira e a terceira é sobre **quantidade**, e a segunda parte de outra cena: organizações que não conhecem as pessoas umas das outras. Pergunte sempre de que cena o autor está falando.

## A palavra "papel" chegou carregada
Antes de ser uma tabela, papel foi uma ideia da sociologia. Bruce Biddle, em uma revisão de 1986, conta ao menos cinco correntes que usam a palavra. Elas concordam em pouco: há posições sociais, e há expectativas sobre quem as ocupa [@biddle1986]. Um dos quatro temas que ele destaca é o **conflito de papéis**, quando a mesma pessoa recebe expectativas que não cabem juntas.

O sistema de acesso pega só um pedaço disso. Ele guarda a posição e esquece a expectativa. Quando Vera, coordenadora, cobre a colega da tesouraria por duas semanas, a organização espera duas coisas dela ao mesmo tempo. O sistema soma as permissões e não percebe que ela agora pode lançar um desconto e aprová-lo.

Fica uma regra de leitura. No organograma, papel é o que se **espera** de alguém. No sistema, papel é o que se **permite**. Quem copia um para o outro sem pensar dá à diretora a chave do cofre, porque "ela é a chefe".

## O que fica com as vizinhas
Como escrever a frase da política e testá-la: [aula:politicaacesso]. Como reduzir uma permissão que já é ampla: [aula:menorpriv]. Como a rede e o aparelho entram na conta: [aula:zerotrust]. Papéis em um cluster de contêineres: [aula:rbac8s]. Quem responde pelo dado: [aula:donos]. Aqui a pergunta é uma só: diante de uma organização que cresce, **que parte do acesso vira papel, que parte vira atributo e quem paga por cada uma**.

# imagine
## A pulseira e o crachá contam a história de quem está na porta
**Onde acerta.** A pulseira resolve a decisão antes da festa, e a porta só olha a cor. O crachá deixa a decisão para a porta, que precisa comparar. É a troca central da aula: um gasta trabalho na preparação, o outro gasta na hora.

**Onde engana.** No festival, o crachá foi impresso ontem, para aquela festa. Na empresa, o "crachá" é o cadastro do RH, impresso há três anos para outra finalidade. E a pessoa da porta vê o rosto de quem chega. A regra só vê o campo.

**O que esconde.** Alguém decidiu que haveria três cores e quem usaria cada uma. Essa conversa foi a parte difícil, e a pulseira não a mostra. O crachá também não: ele dá a impressão de que ninguém decidiu nada, de que "é a regra". Alguém escolheu quais dados contam.

Uma pergunta para levar do festival: se a pulseira azul rasgar às 22h, com quem a pessoa fala? No sistema de acesso, essa pergunta tem de ter nome e telefone.

# preveja
## Prevemos muito mais gente do que papéis
Pergunte a alguém quantos papéis uma organização de 1.000 pessoas tem. A imagem que vem é a da agência bancária: centenas de caixas, um papel de caixa. A resposta costuma sair entre 10 e 100.

Há poucas medidas publicadas, e elas se contradizem de um jeito instrutivo.

| organização | pessoas | papéis | papéis por 100 pessoas |
|---|---|---|---|
| Dresdner Bank, 2001 [@schaad2001, p. 3 da cópia do autor] | cerca de 40.000 | cerca de 1.300 | 3 |
| uma universidade, com nome trocado, 2015 [@elliott2015, p. 5 e 11] | o artigo dá só a proporção | idem | 160 |

O banco confirmava uma estimativa dita em voz alta em um congresso do ano anterior: de 3% a 4%. O número virou referência. Quinze anos depois, Elliott e Knight abriram o sistema de uma universidade e acharam 160%, mais papéis do que gente, com pessoas que acumulavam mais de cem. E notaram uma ironia: os exemplos de livro dos artigos que supunham 3% ou 10% também davam 160% quando alguém contava os papéis do desenho.

Não há contradição, há dois mundos. No banco, muita gente fazia o mesmo trabalho. Na universidade, cada curso, cada projeto e cada comissão pede uma combinação própria. **Antes de prever o número de papéis, pergunte quantas pessoas fazem exatamente o mesmo trabalho.** Na universidade de Davi, a conta de 216 papéis para 900 pessoas dá 24 por 100: no meio do caminho.

::: limite Duas medidas não são uma lei
São dois sistemas, contados por critérios diferentes. O do banco exclui temporários e consultores, administrados à parte [@schaad2001, p. 3 da cópia do autor]. O da universidade inclui papéis técnicos que nenhuma pessoa vê. Não encontramos nesta busca uma amostra com dezenas de organizações.
:::

## Prevemos o produto inteiro, e ele quase nunca acontece
O outro erro é o contrário: multiplicar e se assustar. No banco havia 65 cargos e 368 funções. O produto dá 23.920 papéis possíveis. Existiam cerca de 1.300, porque ninguém é secretária e membro do conselho [@schaad2001, p. 3 da cópia do autor]. É 5,4% do teto.

A conta da parte curta, 6 × 12 × 3 = 216, é um teto pelo mesmo motivo. Se só duas funções mexem com sigilo alto, o número real cai. Antes de levar "a explosão" a uma reunião, conte as combinações que **têm alguém dentro**. Se forem 70, o argumento muda, e Davi evita ouvir de Helena que o susto era de papel.

## Prevemos que quem manda mais deveria poder mais
Parece lógico: a gerente herda tudo o que a equipe pode, e mais um pouco. O modelo acadêmico tem até um mecanismo para isso, a **hierarquia de papéis**, em que o papel de cima recebe as permissões dos de baixo.

O banco não tinha herança nenhuma. Schaad, Moffett e Jacob examinaram se deveria ter. A economia de escrita seria real. Mas a herança pode dar ao chefe um acesso de que ele não precisa, e pode juntar em uma pessoa as duas metades de uma tarefa que foi dividida de propósito. O exemplo deles é o de uma empresa de software: o gerente do projeto não deveria herdar da programadora sênior o acesso ao código ainda não liberado, porque poderia mandar entregá-lo antes da hora [@schaad2001, p. 5 e 6 da cópia do autor].

Quem chefia precisa de **autoridade** sobre o trabalho, e não de acesso ao dado do trabalho. A diretora pode mandar corrigir uma nota. Para isso não precisa de um botão que corrige notas. Volte a esta frase quando alguém da diretoria pedir "acesso a tudo, para acompanhar".

## Prevemos que um dia tudo caberá em papéis
Quem começa um projeto desses imagina o fim: todo acesso da casa passando por papéis. A mesma pesquisa americana que veremos a seguir perguntou a quem já tinha tentado. Em sistemas de contabilidade, metade usava papéis como mecanismo principal. Em serviços na internet, 20%. Atributos apareciam como mecanismo principal entre 2% e 7% dos casos, conforme o tipo de sistema [@oconnor2010, p. ES-7].

Três barreiras se repetiram nas respostas: combinações de pessoa e trabalho que não formam papel nenhum; sistemas antigos sem divisão fina de direitos; e o tamanho do investimento, que disputa gente com outros projetos [@oconnor2010, p. ES-7 e ES-8]. Os autores concluem que sempre haverá uma parte dos acessos para a qual definir e manter papéis custa demais.

Os números são de 2010 e envelheceram, sobretudo os de atributos. O que não envelheceu foi a forma da resposta. **Planeje a parte que ficará de fora.** Um projeto que promete 100% gasta o segundo ano brigando com os últimos 15%. Um que promete 80%, com o resto listado e com data de revisão, termina.

## Prevemos que a economia está em criar acesso mais depressa
Um projeto de RBAC costuma ser vendido com a imagem de menos chamados na fila. Alan O'Connor e Ross Loomis estudaram a economia do RBAC a pedido do NIST, com questionário a empresas americanas de mais de 500 pessoas, em 2010. Para uma empresa financeira hipotética de 10.000 pessoas, o ganho por ano ficou assim [@oconnor2010, p. ES-8]:

| de onde vem o ganho | por ano |
|---|---|
| menos horas de quem administra o acesso | US\$ 23.800 |
| menos horas de gente parada esperando acesso | US\$ 298.000 |
| menos horas para manter e **revisar** a política | US\$ 1.107.400 |

O que se vende é a primeira linha, com menos de 2% do total. O grosso está na revisão. A frase que resume é de quem respondeu à pesquisa: a vantagem foi ligar o acesso a papéis de negócio que quem autoriza consegue entender [@oconnor2010, p. ES-9].

Isso muda o critério de escolha. Se o maior ganho do papel é ser **legível**, um sistema de 216 papéis que ninguém lê já perdeu quase tudo o que o RBAC prometia. E um ABAC sem uma forma de responder a Helena joga fora a mesma coisa por outro caminho.

::: limite O que esse número é
A pesquisa mediu quem adotou e quis responder. As empresas ouvidas somavam 2 milhões de empregados, 4,5% do total do porte estudado [@oconnor2010, p. ES-5]. O estudo foi pago pelo órgão que ajudou a criar o padrão, e os autores dizem isso. Use a **proporção** entre as linhas, e não os dólares.
:::

# rodar
## Quantos papéis são precisos, no mínimo?
Davi herda uma organização em que cada pessoa recebeu permissões uma a uma. Ele quer trocar tudo por papéis, sem mudar o que ninguém pode. Qual é o menor número de papéis que faz isso?

O programa resolve o caso de quatro pessoas. Ele monta os conjuntos de permissões que alguém tem em comum e procura a menor coleção que reconstrói todo mundo.

```python rodar
from itertools import combinations

tem = {
    "Rute": {"ler nota", "corrigir nota"},
    "Iago": {"ler nota", "ler boleto"},
    "Vera": {"ler nota", "corrigir nota", "ler boleto"},
    "Luan": {"ler boleto", "dar baixa"},
}


def candidatos():
    grupos = set()
    nomes = list(tem)
    for k in range(1, len(nomes) + 1):
        for g in combinations(nomes, k):
            comum = frozenset.intersection(*(frozenset(tem[n]) for n in g))
            if comum:
                grupos.add(comum)
    return sorted(grupos, key=lambda p: (len(p), sorted(p)))


def serve(papeis):
    for direitos in tem.values():
        cabe = [p for p in papeis if p <= direitos]
        if set().union(*cabe) != direitos:
            return False
    return True


def menor():
    todos = candidatos()
    for k in range(1, len(todos) + 1):
        for papeis in combinations(todos, k):
            if serve(papeis):
                return papeis


for papel in menor():
    quem = [n for n in tem if papel <= tem[n]]
    print(sorted(papel), "->", ", ".join(quem))
```

Quatro pessoas, três papéis, e o de Vera sumiu: ela é a soma de dois. Isso já ensina algo. O papel certo raramente é "o que a Vera faz". É uma parte que se repete.

Três é mesmo o mínimo? Dá para provar sem testar todas as coleções.

::: teorema Pares que não se juntam contam papéis
Escolha $k$ pares de pessoa e permissão, todos concedidos, tais que, para cada dois pares $(u,p)$ e $(v,q)$, ao menos uma das trocas $(u,q)$ ou $(v,p)$ **não** é concedida. Então qualquer sistema de papéis que reproduza o acesso tem ao menos $k$ papéis.
:::

::: demonstracao
Cada par concedido $(u,p)$ existe por causa de algum papel que $u$ tem e que contém $p$. Suponha que o mesmo papel servisse a dois pares, $(u,p)$ e $(v,q)$. Então $u$ e $v$ têm esse papel, e ele contém $p$ e $q$. Logo $u$ alcança $q$ e $v$ alcança $p$, as duas trocas seriam concedidas, e isso contraria a escolha. Portanto pares diferentes usam papéis diferentes, e são ao menos $k$.
:::

```svg alt="Uma grade de três por três. Rute corrige nota, Iago lê boleto, Luan dá baixa. Para cada dois pares destacados, ao menos uma casa cruzada diz não" legenda="Escolha duas casas amarelas e olhe os dois cantos que completam o retângulo. Um deles sempre diz não. Um papel só não poderia conter os dois pares, então são precisos ao menos três papéis."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Três pessoas que ninguém junta</text><text x="160" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">corrigir</text><text x="256" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">ler boleto</text><text x="352" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">dar baixa</text><text x="20" y="101" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Rute</text><rect x="116" y="74" width="88" height="40" rx="8" fill="#3a3214" stroke="#facc15" stroke-width="3"/><text x="160" y="100" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">sim</text><rect x="212" y="74" width="88" height="40" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><text x="256" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="308" y="74" width="88" height="40" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><text x="352" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><text x="20" y="149" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Iago</text><rect x="116" y="122" width="88" height="40" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><text x="160" y="148" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="212" y="122" width="88" height="40" rx="8" fill="#3a3214" stroke="#facc15" stroke-width="3"/><text x="256" y="148" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">sim</text><rect x="308" y="122" width="88" height="40" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><text x="352" y="148" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><text x="20" y="197" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Luan</text><rect x="116" y="170" width="88" height="40" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><text x="160" y="196" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="212" y="170" width="88" height="40" rx="8" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="256" y="196" font-size="15" text-anchor="middle" fill="#34d399">sim</text><rect x="308" y="170" width="88" height="40" rx="8" fill="#3a3214" stroke="#facc15" stroke-width="3"/><text x="352" y="196" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">sim</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#e6edf3">Quaisquer dois pares amarelos</text><text x="200" y="268" font-size="15" text-anchor="middle" fill="#e6edf3">têm um “não” em um dos cantos.</text></svg>
```

A prova dá um truque de reunião. Quando alguém disser "dá para resolver com dois papéis", procure três pessoas que não se misturam. Achou, acabou a discussão.

Achar o mínimo em geral é outra história. Jaideep Vaidya, Vijayalakshmi Atluri e Qi Guo mostraram que o problema é NP-completo [@vaidya2007]: ninguém conhece um método que resolva todos os casos grandes em tempo razoável. Um ano depois, Alina Ene e colegas acharam as más e as boas notícias juntas. Até a aproximação é difícil no pior caso, e mesmo assim os exemplos que aparecem na prática se resolveram em minutos, com um método rápido que usava em média 2% mais papéis que o ótimo [@ene2008].

::: limite O menor não é o melhor
O programa devolve `ler boleto` com `ler nota` como um papel. É uma coincidência de Iago e Vera, e não um trabalho que alguém reconheça. Se amanhã Iago trocar de função, o papel perde o sentido. A mineração de papéis acha **candidatos**. Quem dá nome, e recusa o que não tem nome, é gente que conhece o serviço.
:::

## O papel como teto: a garantia que faz Helena dormir
A universidade escolheu "papel para a função, atributo para o alcance". Kuhn e colegas descrevem a forma exata disso: a permissão final é a **interseção** entre o que o papel dá e o que a regra deixa [@kuhn2010, p. 3 da cópia do NIST]. A interseção traz uma garantia que cabe em três linhas.

::: teorema Condição sobre papel só corta
Se o acesso de uma pessoa é $P \cap A$, em que $P$ vem dos papéis e $A$ da regra de atributos, então, para qualquer valor dos atributos, certo ou errado, o acesso está dentro de $P$.
:::

::: demonstracao
Todo elemento de $P \cap A$ pertence a $P$, seja qual for $A$. Como os atributos só entram em $A$, nenhum valor deles acrescenta algo a $P$.
:::

```svg alt="Três caixas, uma dentro da outra: o papel secretaria por fora, mesmo campus dentro dele, etiqueta ao alcance no centro" legenda="Leia de fora para dentro. Quem audita a caixa de fora já sabe o máximo que pode acontecer, mesmo sem conhecer os atributos do dia."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">O papel é o teto</text><rect x="20" y="44" width="360" height="176" rx="12" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="36" y="70" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">papel secretaria: ler e corrigir</text><rect x="52" y="86" width="296" height="118" rx="12" fill="#3a3214" stroke="#facc15" stroke-width="2.5"/><text x="68" y="112" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">mesmo campus</text><rect x="92" y="128" width="216" height="60" rx="12" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="200" y="154" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">etiqueta ao alcance</text><text x="200" y="175" font-size="15" text-anchor="middle" fill="#e6edf3">o que Rute pode agora</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">Cada condição corta. Nenhuma soma.</text></svg>
```

Helena pode ler seis papéis e assinar uma frase forte: "nenhuma secretária apaga nota, nem que o cadastro esteja errado". O que ela **não** pode assinar é "nenhuma secretária do Sul lê nota do Norte". Isso depende do atributo.

Compare com a forma em que papel e atributo entram na mesma regra, lado a lado, como iguais. A garantia some, porque uma regra pode dar acesso sem papel. Kuhn, Coyne e Weil põem o preço nisso: a cada atributo que entra, a administração fica menos simples, e fica difícil dizer a que uma função está exposta [@kuhn2010, p. 3 da cópia do NIST].

## O caminho do meio, em números
Os mesmos autores fazem uma conta que vale repetir. Dez condições de sim ou não. Quatro quase nunca mudam, como cargo e local de trabalho. Seis mudam o tempo todo, como hora e aparelho. Só com papéis, seriam até $2^{10} = 1.024$ papéis. Só com regras, até 1.024 casos a considerar. Pondo as quatro paradas em papéis e as seis móveis em regras, sobram até $2^4 = 16$ papéis e $2^6 = 64$ casos [@kuhn2010, p. 3 da cópia do NIST].

Por que a queda é tão grande? Porque $2^{4+6} = 2^4 \times 2^6$. Dividir transforma um produto em uma soma: 16 + 64 = 80. É a mesma razão pela qual a conta da parte curta foi de 216 para 21. **O ganho não é do atributo. É de separar o que muda devagar do que muda depressa.**

São limites superiores, os três. Já vimos que o real costuma ficar longe do teto. A proporção é que interessa.

## Quando o atributo se paga
Volte aos números do caso: 18 horas de papéis por campus novo; ou 10 horas para escrever a regra, uma vez, e 5 horas de etiquetas por campus. O atributo ganha já no primeiro campus, por 15 a 18. Fácil demais. Falta um custo que ninguém orçou: **consertar cadastro**.

```python rodar
def so_papeis(campi):
    return 18 * campi


def papel_e_atributo(campi, minutos=3, correcao=0):
    return 10 + campi * (100 * minutos / 60 + correcao)


for correcao in [0, 10, 14]:
    vira = next((n for n in range(1, 201) if papel_e_atributo(n, 3, correcao) < so_papeis(n)), None)
    fim = f"compensa a partir de {vira}" if vira else "não compensa"
    print(f"{correcao:2} h de correção por campus:", fim)
```

Sem conserto, compensa no primeiro campus. Com dez horas de conserto por campus, a virada vai para o quarto. Com quatorze, o atributo nunca alcança o papel, com qualquer número de campi. Quatorze horas são menos de dois dias de alguém perguntando "Rute ainda é do Norte?".

A conclusão não é "não use atributo". É que o projeto de ABAC tem duas metades: a regra, que aparece no orçamento, e o cadastro, que não aparece. Quem apresenta só a primeira metade vai ouvir, um ano depois, que "a ferramenta não funcionou".

## Fechar na dúvida muda o que as pessoas escrevem na etiqueta
A regra nova fecha a tabela sem etiqueta. É o padrão certo, e ele tem um efeito que ninguém desenha: agora existe um motivo para etiquetar **depressa**, e não para etiquetar **bem**.

Ponha-se no lugar de quem publica um resumo às 17h de sexta. Se marcar "alto", metade dos colegas não abre, e o telefone toca. Se marcar "baixo", todos abrem. Chame de $c$ o incômodo de marcar certo, de $q$ a chance de alguém conferir e de $F$ o custo de ser corrigido.

::: teorema Quando compensa etiquetar para baixo
Quem só olha o próprio incômodo marca "baixo" um dado que é "alto" sempre que $c > qF$.
:::

::: demonstracao
Marcar certo custa $c$. Marcar errado custa $F$ com chance $q$, ou $qF$ em média. A pessoa compara os dois e escolhe o menor.
:::

Com $c$ de duas horas de telefonemas e $F$ de uma hora de conversa constrangida, nem conferir tudo resolve: $qF$ não passa de 1. Aumentar a punição é a saída que ocorre primeiro, e é a pior: a pessoa passa a esconder o resumo em uma planilha. Mexa no $c$. A etiqueta herdada da origem chega pronta, com custo zero. O pedido de exceção respondido em uma hora faz o "alto" doer menos. E uma conferência de vinte tabelas por mês, sorteadas, mostra se a parcela de "baixo" está crescendo desde que a regra entrou.

É um modelo de brinquedo. Muita gente etiqueta certo porque é o certo. Ele serve para achar onde você está pedindo heroísmo.

## Quantas pessoas estão com o campus errado agora?
Dá para estimar sem auditoria. Se 180 pessoas mudam de campus por ano, e o cadastro leva $L$ dias para acompanhar, o número médio de pessoas com o campo errado em um dia qualquer é $180 \times L / 365$. É a lei de Little, a mesma das filas de [aula:little]: quantos chegam por dia, vezes quanto tempo cada um fica.

```python rodar
pessoas = 900
mudam_por_ano = 180

casos = [("ninguém avisa", 180), ("revisão mensal", 15), ("RH avisa no dia", 1)]
for nome, dias in casos:
    erradas = mudam_por_ano * dias / 365
    chance = 1 - (1 - erradas / pessoas) ** 20
    print(
        f"{nome:16} {erradas:5.1f} pessoas com campus errado;"
        f" chance de haver uma em 20: {chance:.0%}"
    )
```

A última coluna é a que se leva para a reunião. Sorteie vinte pessoas e pergunte onde elas trabalham. Se o cadastro anda seis meses atrasado, a chance de achar ao menos uma errada é de 87%. Quem duvida pode fazer o teste ali mesmo, com a lista de presença.

::: experimento O teste das vinte pessoas
Escolha um atributo que abre porta. Sorteie vinte pessoas e pergunte **a elas** o valor certo. Zero erros em vinte ainda é compatível com até 14% de erro, porque $0{,}86^{20} \approx 0{,}05$. Um erro já justifica olhar o processo. Não use a lista para cobrar de quem respondeu: o erro é do caminho entre os sistemas.
:::

O FUB, do Dresdner, resolvia isso com uma carga que rodava toda noite do RH para o acesso [@schaad2001, p. 2 da cópia do autor]. O atraso era de um dia. Quem saía da empresa perdia tudo na mesma noite. A arquitetura mais eficaz daquele sistema não era o modelo de papéis. Era a **ligação com quem sabia primeiro**.

# linhas
## Seis funções, e três donos diferentes para cada linha
A linha 2 do caso diz que o papel junta função, campus e sigilo. A parte que a linha não diz é **quem escreve cada pedaço**. No FUB, três áreas escreviam, e nenhuma via o conjunto inteiro [@schaad2001, p. 4 da cópia do autor]:

1. **RH** criava pessoas, cargos e funções, e ligava uma coisa à outra.
2. **A administração de cada aplicação** definia os direitos dentro dela, com duas pessoas: uma altera, a outra confirma.
3. **A administração do FUB** ligava papel a aplicação. Via números, como "direito 203", e não sabia o que eles significavam.

É um desenho cuidadoso. Para dar acesso indevido a alguém seria preciso combinar três áreas. E ele tinha um furo que os autores apontam sem rodeio: consultores e temporários não estavam no RH, eram centenas, e quem os cadastrava era a própria administração do FUB. Para esse grupo, as três mãos viravam uma [@schaad2001, p. 3 e 4 da cópia do autor].

Procure o equivalente na sua casa. Quase sempre existe um grupo que não passa pelo caminho bonito: estagiários, terceiros, contas de sistema, a empresa recém-comprada. O desenho de acesso é tão bom quanto o caminho **deles**.

## Uma ficha de papel que Helena assina
Seis papéis só valem se cada um couber em uma ficha. Esta é a da secretaria.

| campo | secretaria |
|---|---|
| para que existe | registrar matrícula e corrigir nota a pedido de quem deu a nota |
| pode | ler e corrigir notas; ler matrícula |
| **não pode, e por quê** | apagar nota, porque a correção precisa deixar rastro |
| nunca junto com | tesouraria, porque quem lança desconto não aprova desconto |
| limitado por | campus e sigilo, pela regra 1 |
| quem decide quem entra | a coordenação do campus |
| quem decide o que ele pode | a Pró-Reitoria de Ensino |
| pessoas hoje | 74 |
| última revisão, e o que mudou | março; saiu "exportar lista completa" |

Duas linhas costumam faltar nas fichas que existem. A do "não pode" impede que alguém acrescente a permissão no ano seguinte achando que foi esquecimento. A do "o que mudou" mostra se a revisão pensou ou carimbou. Se em três anos nada mudou, desconfie da revisão, e não se orgulhe do papel.

## O dicionário de atributos, uma linha por promessa
O NIST organiza a confiança em um atributo em cinco preocupações: preparo, veracidade, segurança, prontidão e gestão [@nist800205, p. iv e v]. Na prática, elas cabem em uma tabela que alguém consegue manter.

| atributo | vem de | quem responde | atraso aceito | se faltar | quem é avisado |
|---|---|---|---|---|---|
| campus onde atua | escala do campus | coordenação | 1 dia | recusa | a pessoa e a coordenação |
| sigilo da tabela | formulário de publicação | quem publica | na hora | recusa | quem publicou |
| fim do treinamento | sistema de cursos | RH | 1 dia | recusa | a pessoa, 15 dias antes |
| hora do pedido | relógio do servidor | infraestrutura | segundos | recusa | plantão |

A coluna "se faltar" parece repetida, e é a mais importante. Campo vazio é um caso **normal**, e não raro. Jason Crampton, Charles Morisset e Nicola Zannone estudaram o que as linguagens de política fazem quando um atributo não chega, e argumentam que a decisão produzida nem sempre corresponde ao que poderia acontecer se o valor aparecesse [@crampton2015]. Ou seja: se você não escrever o que fazer com o vazio, a ferramenta escolherá por você, e talvez não do jeito que você imagina.

Foi o que aconteceu na parte "Quebre de propósito" da aula. "Sem etiqueta" virou "sem sigilo", e ninguém tinha decidido isso.

## Quem pode mudar quem pode
Toda ficha tem duas perguntas escondidas: quem põe gente no papel, e quem muda o papel. Se for Davi para tudo, treze campi esperam por uma pessoa. Se for qualquer coordenação para tudo, em seis meses há papéis novos com nome de gente.

A literatura chama isso de administração de papéis, e existe um exercício público que mostra o tamanho da tarefa. Karthick Jayaraman e colegas partiram da agência do caso alemão e desenharam a administração de um banco fictício com 18 agências. São 33 papéis por agência, 594 no total. Cada área tem cinco papéis operacionais, e a regra de separação diz que ninguém acumula mais de três deles [@jayaraman2011, p. 1 a 3]. Escrever quem pode dar qual papel a quem, sem furar essa regra, tomou páginas de condições. O estudo é um desenho, e não um banco observado.

Para a universidade, a divisão que se sustenta é esta. **A coordenação do campus põe e tira pessoas** dos papéis que existem: ela sabe quem chegou e quem saiu. **A Pró-Reitoria dona do dado muda o que o papel pode**: ela responde pela nota. **Davi não faz nenhuma das duas**. Ele mantém o caminho funcionando e guarda o registro de quem mudou o quê. E ninguém dá um papel a si mesmo, nem Davi.

## Papel, atributo, relação ou proibição: quatro perguntas em ordem
Diante de um pedido novo, faça as perguntas nesta ordem e pare na primeira que servir.

1. **É uma proibição?** "Quem lança não aprova." Isso não é papel nem atributo: é uma restrição entre papéis, e vale mais do que qualquer permissão.
2. **Depende de o que a pessoa é desta coisa?** "A professora da turma." Relação.
3. **Muda várias vezes por ano, ou depende da hora?** Atributo, com linha no dicionário.
4. **Descreve um trabalho estável, com nome que todos usam?** Papel, com ficha.

Se nada servir, é uma exceção: tem nome, motivo e data para acabar. Se três exceções iguais aparecerem, volte à pergunta 1.

## Separar funções dentro do modelo
A linha "nunca junto com" tem uma teoria por trás. David Clark e David Wilson escreveram, em 1987, que o mundo comercial se protege de fraude e de erro por meios diferentes dos militares, e que o centro é a integridade do dado, e não o segredo [@clark1987]. Separar quem lança de quem aprova vem dessa tradição, que é a da contabilidade.

No RBAC, a separação vira uma lista de pares proibidos. Parece pouca coisa, até contar. Seis papéis formam $6 \times 5 / 2 = 15$ pares. Duzentos e dezesseis papéis formam $216 \times 215 / 2 = 23.220$. Ninguém revisa 23 mil pares. **É uma das melhores razões para ter poucos papéis**, e quase nunca aparece no projeto.

Ninghui Li, Mahesh Tripunitara e Ziad Bizri foram ao fundo da questão. Conferir se um sistema respeita uma lista de pares proibidos é rápido. Conferir se aquela lista **garante** a política que se queria, como "ninguém sozinho completa a tarefa", é intratável no caso geral [@li2007]. Fica o aviso para quem audita: "não há pares proibidos ativos" é uma frase sobre a lista. "Ninguém consegue pagar a si mesmo" é uma frase sobre o mundo, e precisa de alguém seguindo o caminho do dinheiro.

E há as férias. O FUB permitia até quatro papéis por pessoa, para cobrir quem adoecia, e não tinha sessões: quem entrava recebia tudo de uma vez [@schaad2001, p. 2 e 3 da cópia do autor]. Os próprios autores ligam isso a problemas com a separação. A substituição é o dia em que o seu desenho é testado. Escreva a regra antes: quem cobre recebe o papel **no lugar** do seu, e não **além** do seu, com data de volta.

## A regra, escrita em uma linguagem de política
Esta é a regra da universidade em Cedar. Ela não é executada aqui: serve para leitura.

```cedar
// 1. O papel diz a ação; os atributos limitam o alcance.
permit (
  principal in Papel::"secretaria",
  action in [Acao::"ler", Acao::"corrigir"],
  resource
) when {
  resource has sigilo &&
  resource.campus == principal.campus &&
  resource.sigilo <= principal.alcance
};

// 2. A proibição vence, mesmo que outra regra permita.
forbid (principal, action == Acao::"corrigir", resource)
when { resource.aluno == principal };
```

Três detalhes merecem atenção. A linha `resource has sigilo` pergunta se a etiqueta **existe** antes de usá-la. Sem nenhuma regra que permita, o pedido é negado. E uma regra `forbid` vence qualquer `permit`; por isso a segunda serve de guarda-corpo, como os autores descrevem [@cutler2024, p. 5]. Ela impede que uma secretária que também é aluna corrija a própria nota.

A mesma publicação leva a sério a pergunta de Helena. As regras foram feitas para poder ser traduzidas para a lógica e verificadas por um programa, que responde, por exemplo, se uma reescrita mudou algum acesso [@cutler2024, p. 1 e 3]. A falta de análise sempre foi a crítica mais justa ao ABAC. Para as linguagens com essa propriedade, ela está ficando menor.

## Mostrar a diferença, e não a regra
Enquanto isso não chega à sua ferramenta, existe um recurso modesto que funciona hoje. Para poucas dimensões, liste **todos** os pedidos possíveis e compare a regra velha com a nova. Kathi Fisler e colegas chamaram isso de análise do impacto da mudança, em um trabalho de 2005 [@fisler2005]. O programa faz a versão de papel.

```python rodar
from itertools import product

papel = {"secretaria": {"ler", "corrigir"}, "visita": {"ler"}}
nivel = {"baixo": 0, "médio": 1, "alto": 2}
alcance = {"secretaria": 2, "visita": 0}


def antes(funcao, acao, mesmo_campus, sigilo):
    barrado = funcao == "visita" and sigilo == "alto"
    return acao in papel[funcao] and mesmo_campus and not barrado


def depois(funcao, acao, mesmo_campus, sigilo):
    return (
        acao in papel[funcao]
        and mesmo_campus
        and sigilo is not None
        and nivel[sigilo] <= alcance[funcao]
    )


acoes = ["ler", "corrigir", "apagar"]
sigilos = ["baixo", "médio", "alto", None]
casos = list(product(papel, acoes, [True, False], sigilos))
print(len(casos), "pedidos possíveis")
for caso in casos:
    a, d = antes(*caso), depois(*caso)
    if a != d:
        print("ABRE " if d else "FECHA", caso[0], caso[1], "| sigilo:", caso[3])
```

De 48 pedidos, quatro mudam. Três eram a intenção: sem etiqueta, ninguém lê. O outro, uma visitante lendo sigilo **médio**, ninguém pediu. A regra nova comparou níveis e fechou uma porta que a antiga deixava aberta. Talvez seja um acerto. Talvez pare o balcão de informações na segunda-feira. O programa não sabe. Ele só garante que a pergunta seja feita antes.

Leve essa lista a Helena no lugar da regra. Ela não precisa aprender uma linguagem de política para dizer "esta linha eu não entendi".

## Migrar sem um domingo de virada
1. **Congele os papéis novos.** A partir de uma data, nenhum papel com nome de campus.
2. **Ligue a regra em modo de aviso**, ao lado dos papéis. Ela decide, anota e não barra.
3. **Leia as diferenças toda semana**, com quem atende o balcão. Cada uma é erro de etiqueta, de cadastro ou de regra, e cada tipo tem um dono.
4. **Vire um campus por vez**, começando por um que queira, e não pelo menor.
5. **Apague os papéis antigos** com data marcada no primeiro dia. Sem o passo 5, a universidade fica com os dois sistemas e com o trabalho dos dois.

# quebre
## Duas mãos no mesmo papel, e um banco de mais de 230 anos
Em fevereiro de 1995, o Barings, um banco de Londres, quebrou por causa de negócios feitos em uma subsidiária de Singapura. O custo total chegou a 927 milhões de libras, segundo o resumo do Banco Central da Austrália sobre o relatório oficial britânico [@rba1995].

A causa técnica cabe em uma linha da ficha de papel. O gerente da subsidiária controlava **os dois lados**: a mesa que negociava e a retaguarda que registrava. Podia operar sem autorização e depois mexer no registro. As duas metades que deveriam se conferir tinham a mesma chave.

O resto da história é o que faz dela um caso de arquitetura, e não de um culpado.

- **Alguém tinha visto.** Uma auditoria interna de agosto de 1994 apontou muitas dessas fraquezas. As recomendações não foram atendidas a tempo, ou não foram atendidas.
- **Ninguém era dono da pergunta.** Ele respondia a chefias diferentes por linhas diferentes. Com a responsabilidade dividida, cada uma podia supor que a outra olhava.
- **O resultado bom calou a dúvida.** O lucro declarado era alto demais para uma atividade de risco baixo, e a direção não perguntou por quê.

A lição que o relatório tirou é seca: separar funções com clareza é fundamental para qualquer sistema de controle [@rba1995]. A da aula é um pouco diferente. O papel duplo não nasceu de um erro de cadastro. Nasceu de uma filial pequena, em que era prático que a mesma pessoa cuidasse de tudo. Toda organização tem uma filial assim. A sua tem nome?

::: limite O que lemos
O relatório oficial de 1995 está publicado como imagem, e não o lemos. A fonte aqui é o resumo publicado naquele ano pelo banco central australiano. Ele não descreve permissões de sistema. A ligação com a ficha de papel é desta aula.
:::

## Quando a exceção vira o caminho
Hospital não pode deixar uma médica do lado de fora. Por isso muitos sistemas têm um botão de exceção: ela declara o motivo e entra. Lillian Røstad e Ole Edsberg estudaram os registros de um hospital que usava bastante esse recurso. As exceções eram frequentes e espalhadas demais para merecer o nome. O registro ficou tão grande, com motivos tão vagos, que auditá-lo à procura de abuso era inviável [@rostad2006].

A parte boa costuma ser esquecida. Os motivos **bem escritos** serviram de ponto de partida para descobrir que acesso faltava. A exceção é uma pesquisa de campo de graça.

No Brasil, dois trabalhos partiram da mesma tensão. Na USP, Gustavo Motta propôs papéis com autorização contextual para o prontuário do Instituto do Coração, onde cerca de 2.000 pessoas o usavam no dia a dia [@motta2004]. Na UFSM, Gerson Soares, olhando para o hospital universitário de Santa Maria, defendeu que o acesso considere, no mínimo, a troca frequente de turno e de função [@soares2007, p. 14 e 15]. Os dois chegaram perto do desenho desta aula por necessidade: em hospital, o papel não muda às 19h, e o direito muda.

## O grupo que ninguém sabe mais o que é
Diana Smetters e Nathan Good olharam mais de dez anos de uso de um sistema de documentos em um centro de pesquisa. As pessoas mexiam pouco nas permissões: 95% dos objetos ficaram com as que herdaram da pasta. Mas, quando mexiam, as regras que criavam eram complicadas [@smetters2009, p. 1 e 9].

Havia grupos vazios, grupos com nomes errados dentro, e um cujo nome só fazia sentido para os próprios membros. Isso tem consequência dupla. Quem concede coloca a pessoa no grupo errado. Quem usa libera o documento para gente que não imagina.

Procure no seu sistema três sinais: papel com nome de pessoa que já saiu, papel com "temp" ou "novo" no nome, e dois papéis iguais com nomes diferentes. Cada um é uma decisão que perdeu o dono.

## A briga pelo campo "campus"
Rute mudou do Norte para o Sul em maio. Em junho, a regra nova entrou no Litoral, com o campo `campus` do cadastro do RH. Em julho, ela perdeu acesso às notas do Sul, onde trabalha, e manteve o das do Norte, de onde saiu. Davi abriu um chamado. Três semanas depois, havia uma reunião.

```svg alt="O campo campus, no alto, se divide em três caixas: folha, onde o contrato foi assinado; escala, onde Rute está na semana; acesso, de quem são as notas que ela cuida" legenda="A briga entre as áreas começou aqui. Cada uma estava certa sobre a própria caixa, e a regra lia a caixa errada."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Um campo, três significados</text><rect x="130" y="42" width="140" height="42" rx="9" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="200.0" y="68.0" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">campus</text><path d="M200 84L69 122" stroke="#6aaeff" stroke-width="2.5"/><rect x="8" y="124" width="122" height="92" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="69" y="150" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">folha</text><text x="69" y="176" font-size="15" text-anchor="middle" fill="#e6edf3">onde o contrato</text><text x="69" y="197" font-size="15" text-anchor="middle" fill="#e6edf3">foi assinado</text><path d="M200 84L200 122" stroke="#34d399" stroke-width="2.5"/><rect x="139" y="124" width="122" height="92" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="150" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">escala</text><text x="200" y="176" font-size="15" text-anchor="middle" fill="#e6edf3">onde Rute</text><text x="200" y="197" font-size="15" text-anchor="middle" fill="#e6edf3">está na semana</text><path d="M200 84L331 122" stroke="#f472b6" stroke-width="2.5"/><rect x="270" y="124" width="122" height="92" rx="10" fill="#3d2033" stroke="#f472b6" stroke-width="2"/><text x="331" y="150" font-size="16" text-anchor="middle" fill="#f472b6" font-weight="700">acesso</text><text x="331" y="176" font-size="15" text-anchor="middle" fill="#e6edf3">de quem são as</text><text x="331" y="197" font-size="15" text-anchor="middle" fill="#e6edf3">notas que cuida</text><text x="200" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">A mesma palavra em três sistemas.</text></svg>
```

Nivaldo, do RH, chega com o texto da regra trabalhista impresso. O campus dele é o do contrato, e só muda com aditivo. "Eu não posso escrever Sul se o papel diz Norte. A folha sai desse campo."

Cleide coordena a secretaria do Sul e tem fila na porta. "Então o seu campo está errado, porque ela está sentada do meu lado."

Quirino, da Pró-Reitoria de Finanças, que pagou a ferramenta, quer que o RH responda por tudo: "é a base oficial de pessoas". Amália, da Pró-Reitoria de Ensino, quer que a decisão seja dela, porque a nota é dela.

Ninguém ali está sendo pequeno. Nivaldo ouviu, em outras palavras, que qualquer atraso dele vai abrir uma porta e que a culpa terá o nome dele. Ele não recebeu uma pessoa a mais por isso. Cleide responde pela fila. Quirino precisa mostrar que a compra serviu. Amália perdeu, no ano anterior, a definição de "aluno ativo" para Finanças, e lembra disso.

Davi tinha preparado um slide sobre RBAC e ABAC. Ele não o abre. Escreve no quadro uma pergunta: **"esse campo é sobre o quê?"**. Em dez minutos aparecem três respostas: onde o contrato foi assinado, onde a pessoa está na semana, de quem são as notas que ela cuida. Era uma palavra só, em três sistemas. Cada área estava certa sobre a própria caixa.

A partir daí há pelo menos duas saídas honestas.

**Criar um campo novo, "campus onde atua", mantido pela coordenação.** Nivaldo respira, e Cleide passa a responder por algo que era dos outros: se ela esquecer de tirar alguém, a porta fica aberta. Custa treinar treze coordenações, e alguma vai atrasar.

**Manter o campo do RH e abrir exceção para quem está deslocado.** Não cria trabalho novo para ninguém nesta semana. Em um ano, a lista de deslocados será maior que o cadastro, e ninguém vai lembrar por quê.

Eles escolhem a primeira, com um pedido de Cleide que Davi não esperava: que o sistema mande a **ela**, toda segunda, a lista das pessoas do Sul, com um botão de "não está mais aqui". E um pedido de Nivaldo: que o documento diga, por escrito, que o RH não responde por esse campo. Quirino não gosta. A ferramenta dele não tinha esse cadastro, e o custo sai do orçamento de Ensino. Amália aceita pagar, e leva a decisão sobre as notas. Quirino sai com a tarefa de medir quantos chamados caem.

O que a pesquisa diz sobre reuniões assim? Lujo Bauer e colegas entrevistaram treze pessoas que administravam acesso em organizações grandes. Três coisas apareceram que as ferramentas ignoravam: a política é feita por **várias** pessoas; quem decide não é quem executa; e nem sempre o sistema consegue fazer o que se decidiu [@bauer2009]. São treze entrevistas, e lemos só o resumo. A cena acima é inventada e tem as três.

::: exercicio A mensagem para Nivaldo
Na véspera da reunião, Nivaldo escreve a Davi: "Se colocarem o meu campo na regra de segurança, eu quero isso assinado pelo reitor". Escreva a resposta de Davi, em até cinco frases. Diga depois o que você **não** escreveu, e por quê.
:::
::: solucao
Uma resposta possível: "Nivaldo, você tem razão em querer isso por escrito. Eu usei o seu campo sem perguntar para que ele serve, e foi erro meu. Acho que ele nem é o dado certo: o seu diz onde está o contrato, e a regra precisa saber onde a pessoa trabalha. Você me ajuda amanhã a mostrar essa diferença? Se no fim alguém tiver de responder por um campo que abre porta, isso vai ao documento com o nome da área e com a hora de trabalho que custa."

O que ficou de fora: que Rute está há três semanas sem acesso. É verdade, e na véspera soaria como cobrança. Cabe na reunião, dita como fato.

**Correção, de 0 a 5.** Reconhece o risco dele como real (1). Assume o que foi de Davi (1). Põe a diferença de significado no centro, e não a disputa (1). Convida para um papel na reunião (1). Promete algo que Davi pode cumprir (1). Tire um ponto se a resposta citar o apoio de Quirino como argumento: ganha a frase e perde a pessoa.
:::

**Quem é principal** ouve "quem é o dono do campo?" e percebe que a pergunta vem cedo demais. Primeiro, o significado. Dono de palavra ambígua vira culpado de plantão. **Quem dirige** a universidade tem algo mais incômodo a notar: a ferramenta foi comprada por uma pró-reitoria, a regra foi escrita por um analista e o risco caiu em quem não estava em nenhuma das duas conversas. O orçamento tinha a licença. Não tinha as horas de Cleide.

## A diretora que precisa "ver tudo"
Há um pedido que chega em toda implantação, em geral por telefone. A nova pró-reitora quer acesso de leitura a tudo, "para acompanhar". Quem recebe pensa em duas respostas, e as duas são ruins. Dar, porque ela é a chefe. Ou citar o manual.

Olhe o que ela quer. Quase nunca é ler a nota de um aluno. Costuma ser não depender de ninguém para responder ao reitor. Um painel com totais por campus, que ela abre sozinha às sete da noite, resolve isso melhor do que a tabela. Ofereça **primeiro o que resolve**, e só depois diga o limite: "a nota com nome fica com quem corrige nota. Eu mesmo não tenho".

A última frase importa. Uma regra que Davi também cumpre soa como regra. Se ele tiver acesso geral "porque administra o sistema", a conversa acaba ali. E, se ela insistir depois de ouvir, a decisão tem um caminho que não é o corredor: quem decide sobre a nota é a Pró-Reitoria de Ensino, por escrito, com prazo. Davi não precisa vencer. Precisa que o pedido tenha **o mesmo tratamento** que teria se viesse da portaria.

## Quem cria o papel não paga pelo papel
Se todo mundo sabe que papéis demais atrapalham, por que eles se multiplicam? Porque cada um, sozinho, foi uma boa decisão.

Faça a conta do ponto de vista de quem pede. Um papel novo, sob medida, resolve o problema dela em uma hora. Adaptar o papel que existe exige falar com outras duas áreas, e leva três dias. Ela pede o novo. O papel fica. A cada ano, Helena gasta uns dez minutos com ele, e mais algum tempo quando ele aparece em uma investigação. Em dez anos, uma hora de alívio custou quase duas de revisão, pagas por outra pessoa. E a revisão atrasada é paga por todos.

Economistas chamam de externalidade o custo que cai em quem não participou da escolha. O nome ajuda porque aponta o conserto. Discursos sobre disciplina não mudam a conta de quem pede. Mudam a conta:

- **um prazo**: papel novo nasce com data para acabar, e renovar exige uma frase;
- **um dono que aparece na lista**: a revisão começa por quem pediu, e não por Helena;
- **um caminho mais curto para o certo**: se ajustar o papel existente levar um dia, muita gente deixa de pedir outro.

Repare que Davi participou de cada criação e nunca foi cobrado por isso. A meta dele era fechar chamados. Quem escreveu a meta fez uma parte dos 216 papéis.

## O atributo que ninguém pode contestar
O papel tem uma vantagem moral discreta: a pessoa sabe que o tem. Pode ler a lista, estranhar, reclamar. Com atributos, ela é recusada por um campo que não vê, mantido por uma área que não conhece, com um valor que talvez esteja errado há dois anos.

Três cuidados devolvem a voz:

- **Diga o motivo da recusa** e a quem pedir a correção. A solução do exercício da aula faz isso com Rute.
- **Deixe a pessoa ver os próprios atributos.** É também um modo barato de achar erro: ninguém confere melhor o campus de Rute do que Rute.
- **Recuse atributo que não tem a ver com o trabalho.** Idade, bairro, religião, estado de saúde, nota de desempenho. Se um campo desses entrar em uma regra "porque estava disponível", pare e chame a pessoa encarregada de proteção de dados. O acesso não é o lugar de julgar ninguém. A lei está em [aula:lgpd].

## Quando não usar atributos
**A organização cabe em uma sala.** Vinte pessoas e quatro papéis. Uma regra com atributos é mais uma coisa para quebrar.

**O cadastro não tem dono, e não vai ter.** Sem alguém que mantenha o campo, papel atribuído à mão erra menos do que atributo automático com dado velho.

**Ninguém sabe responder a Helena.** Se a ferramenta não permite listar o que uma pessoa pode, resolva isso antes de ligar a regra.

**Os papéis já funcionam.** Setenta papéis lidos em uma tarde são um sucesso. Mudar de modelo porque o outro é mais novo é gastar a paciência das pessoas em um problema que elas não têm.

# agora
## Noventa minutos na segunda-feira
1. **Conte.** Pessoas, papéis e quantos papéis têm menos de três pessoas. Dez minutos.
2. **Escolha os cinco papéis com mais gente** e peça a duas pessoas que digam, sem olhar, para que serve cada um. Onde discordarem, comece por ali.
3. **Procure três nomes estranhos.** Papel com nome de quem saiu, com "temp", com nome quase igual a outro.
4. **Faça o teste das vinte pessoas** com um campo do cadastro que abre porta.
5. **Pergunte pelo grupo que não passa pelo caminho bonito.** Terceiros, estagiários, contas de sistema.
6. **Escreva uma ficha de papel**, só uma, com a linha do "não pode, e por quê".
7. **Mostre a ficha a quem audita** e pergunte: "o que você ainda precisaria me perguntar?".

::: exemplo O recado que Davi mandou depois
"Contei: 216 papéis, 70 com alguém dentro. Em 20 pessoas sorteadas, 3 estavam com o campus errado, e nenhuma por culpa delas. Proponho três coisas: seis papéis com ficha, um campo novo mantido pela coordenação e uma lista toda segunda para cada campus conferir. Custo: 15 horas minhas e meia hora por mês de cada coordenação. O que eu não sei: se o Litoral representa os outros. Digo em 30 dias."
:::

## Exercícios
::: exercicio 1. Papel, atributo, relação ou proibição
Classifique e justifique em uma linha. (a) O médico vê o prontuário dos pacientes que está atendendo. (b) Quem cadastra fornecedor não aprova pagamento. (c) Estagiários só entram em dias úteis. (d) O caixa registra venda. (e) A autora de um relatório pode convidar leitores.
:::
::: solucao
(a) Relação: "está atendendo" liga uma pessoa a outra e muda a cada consulta. (b) Proibição entre dois papéis. (c) Atributos: tipo de vínculo e dia. (d) Papel: trabalho estável, com nome conhecido. (e) Relação: autoria. Em (a), quem respondeu "papel médico" deu ao hospital inteiro acesso a todos os prontuários; é o erro mais caro da lista.
:::

::: exercicio 2. O teto e o real
Uma rede tem 8 cargos, 30 lojas e 4 linhas de produto. (a) Qual é o teto de papéis? (b) Existem 240 combinações com alguém dentro. Que parte do teto é isso? (c) Com atributos, quantos valores a cadastrar? (d) Abre uma loja. O que cresce em cada desenho?
:::
::: solucao
(a) $8 \times 30 \times 4 = 960$. (b) $240/960 = 25\%$. (c) $8 + 30 + 4 = 42$. (d) No teto, $8 \times 4 = 32$ papéis; no real, só os que tiverem gente, talvez uns 8, se a loja repetir a média de $240/30$. Nos atributos, um valor. O argumento honesto em uma reunião usa 8, e não 32.
:::

::: exercicio 3. Ache os três que não se misturam
Ana lê e aprova pedidos. Bento lê pedidos e cadastra preço. Cida cadastra preço e emite nota. Mostre que dois papéis não bastam, usando o teorema dos pares.
:::
::: solucao
Tome os pares (Ana, aprovar), (Bento, ler) e (Cida, emitir). Ana com Bento: Bento não aprova. Ana com Cida: Cida não aprova. Bento com Cida: Cida não lê pedidos. Em cada dupla há uma troca negada, então são precisos ao menos três papéis. E três bastam: {ler, aprovar}, {ler, cadastrar preço}, {cadastrar preço, emitir}. Confira que ninguém ganhou nada novo.
:::

::: exercicio 4. Prove o limite do teto
A garantia "o acesso está dentro do papel" vale para $P \cap A$. (a) Mostre com um exemplo que ela cai se o atributo também puder **escolher** o papel, como em "quem está de plantão recebe o papel plantonista". (b) Que frase Helena ainda pode assinar nesse desenho?
:::
::: solucao
(a) Seja Rute com papel secretaria. O campo "de plantão" é marcado por engano, e a regra lhe dá o papel plantonista, que apaga registros. Agora $P$ depende do atributo, e o acesso saiu de {ler, corrigir}. (b) "O acesso de qualquer pessoa está dentro da **união** dos papéis que a regra pode lhe dar". É mais fraca, e continua útil se a lista de papéis alcançáveis for curta e escrita. Kuhn e colegas chamam esse desenho de papéis dinâmicos [@kuhn2010, p. 2 da cópia do NIST].
:::

::: exercicio 5. O preço da substituição
Em uma equipe de seis funções, há quatro pares proibidos. Nas férias, uma pessoa recebe um segundo papel, sorteado entre os outros cinco. (a) Qual é a chance de cair em um par proibido? (b) Em oito substituições por ano, qual a chance de acontecer ao menos uma vez? (c) O que muda se a regra for "no lugar", e não "além"?
:::
::: solucao
(a) Sorteando a pessoa e o segundo papel, cada um dos 15 pares é igualmente provável: $4/15 \approx 27\%$. (b) $1 - (11/15)^8 \approx 92\%$. (c) A chance de **acumular** os dois papéis cai a zero. Resta o risco de a mesma pessoa ter lançado algo na semana passada e aprovar nesta. Um par proibido por papel não vê isso; uma regra sobre o **pedido** ("quem lançou este não aprova este") vê.
:::

::: exercicio 6. Responda a quem quer comprar
Um fornecedor diz: "com a nossa plataforma, vocês eliminam os papéis e a auditoria fica automática". Escreva quatro perguntas, em ordem de importância, e diga que resposta faria você desistir.
:::
::: solucao
(1) "Mostre, agora, a lista de tudo o que Rute pode e a de todos que podem ler esta tabela." Se só responder a um pedido por vez, desista: sem isso, não há auditoria. (2) "O que acontece quando um atributo falta?" Se a resposta for "depende", peça para ver a configuração. (3) "De onde vêm os atributos, e quem os conserta?" Se for "do seu RH", peça o custo do conserto na proposta. (4) "Como comparo a regra nova com a antiga antes de ligar?" A quinta, para você e não para eles: quem vai ler essa lista?

**Correção, de 0 a 4.** Um ponto por pergunta que trate de listar acessos, de falta de dado, de dono do cadastro e de mudança. Pergunta sobre preço não pontua aqui: é necessária e não separa um bom desenho de um ruim.
:::

## Um caso de qualificação: dois hospitais viram um
::: exercicio 7. Quem pode o quê na manhã da fusão?
O Hospital Serra e o Hospital Porto, fictícios, vão funcionar como um só em 90 dias. Os fatos:

1. O Serra tem 1.100 pessoas e 60 papéis, com ficha. A última revisão tirou 9 permissões.
2. O Porto tem 700 pessoas e uma regra de atributos sobre setor, turno e vínculo. Ninguém consegue listar o que uma pessoa pode; o fornecedor promete isso "na próxima versão".
3. No Porto, 38% dos acessos a prontuário do último mês usaram o botão de emergência. No Serra, 2%.
4. O Porto atende o pronto-socorro da região. O Serra é de cirurgias marcadas.
5. A diretora clínica do Porto diz que papéis "matam gente". O chefe de segurança do Serra diz que os 38% são "uma vergonha".
6. O RH unificado começa em 60 dias. Até lá, os dois cadastros chamam de "setor" coisas diferentes.
7. Há uma arquiteta, você, e duas pessoas por hospital, meio período.

Escreva uma página para a direção: o que vale no dia 1, o que não será unificado ainda, que número precisa ser investigado antes de virar argumento e o que você diria, em separado, à diretora clínica e ao chefe de segurança.
:::
::: solucao
**O que um bom texto percebe.** Os 38% e os 2% não se comparam. Pronto-socorro atende quem não estava marcado, e a regra do Porto depende de turno e setor, que mudam no meio da noite. O número pode dizer que a regra está errada, que o cadastro atrasa, que o trabalho é de emergência ou que há abuso. São quatro consertos diferentes, e só os motivos escritos no botão separam um do outro.

**Uma página defensável.** *Dia 1:* cada prédio mantém o seu desenho para os próprios pacientes. Quem trabalha nos dois recebe um conjunto pequeno de papéis comuns, com ficha, talvez cinco. O botão de emergência passa a existir nos dois, com motivo curto e leitura semanal. *O que espera:* a regra única, até existir uma definição única de "setor". Unificar no dia 60 sobre um campo com dois sentidos repete a história de Rute, com gente doente. *A investigar:* cem usos do botão no Porto, sorteados, lidos por uma pessoa da clínica e uma de segurança **juntas**.

**À diretora clínica:** "O botão fica. Quero que ele apareça menos porque a porta certa abriu, e não porque alguém ficou com medo de usá-lo. Pode me emprestar quem trabalha à noite por duas horas?" **Ao chefe de segurança:** "Os 38% me preocupam também. Se eu os levar à direção como falta de disciplina e forem um cadastro atrasado, perdemos a clínica por um ano. Leia cem comigo antes."

**Outra resposta também defensável.** Levar os papéis do Serra ao Porto no dia 1, com o botão aberto, por serem os únicos que se consegue auditar. Ganha legibilidade. Paga com um mês de exceções altíssimas, e precisa dizer isso à direção **antes**.

**Critérios, de 0 a 10.** Recusa comparar 38% com 2% sem contexto (2). Propõe ler motivos, com as duas áreas (2). Mantém o cuidado do paciente fora de risco no dia 1 (2). Vê o problema da palavra "setor" (1). Usa a ficha e a lista como condição, por escrito, para o fornecedor (1). Fala com cada pessoa a partir do que ela teme perder (1). Diz o que não sabe (1). Escolher um modelo "porque é o mais moderno" ou "porque é o padrão" não pontua.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Mostrar à pessoa os seus próprios atributos de acesso reduz o tempo em que eles ficam errados?

**Método.** Em uma organização que aceite, divida as unidades por sorteio. Em metade, cada pessoa recebe por mês uma mensagem curta: "o sistema acha que você trabalha em X; está certo?". Na outra metade, nada muda. Meça, por amostra sorteada nas duas, a parcela de valores errados no início e após quatro meses.

**Dado.** Cerca de 40 unidades, com 25 pessoas sorteadas em cada medida. O sorteio é por unidade, porque pessoas da mesma sala conversam.

**Ameaças.** A medida depende de perguntar, e perguntar já corrige. Use pessoas diferentes em cada rodada. A mensagem pode cansar e deixar de ser lida; registre quem abriu. Combine antes que nenhum resultado será usado para avaliar pessoas ou setores.

# lembrar
## O que está firme e o que é aposta
**Firme.** Em um instante parado, papéis e atributos dizem o mesmo: há prova, curta. Condição sobre papel só corta, nunca soma: há prova. Achar o menor conjunto de papéis é NP-completo [@vaidya2007]. Conferir se uma lista de pares proibidos garante a separação é intratável em geral [@li2007].

**Medido, em poucos lugares.** A proporção entre papéis e pessoas vai de 3% a 160% conforme a organização [@schaad2001; @elliott2015]. O ganho econômico do RBAC está mais na revisão do que na criação de acesso, em um estudo encomendado pelo NIST [@oconnor2010].

**Escolha da aula.** Papel para a função e atributo para o alcance. Bons autores defendem outras ordens. O limite de cinco condições por regra também é nosso.

**Até onde lemos.** Das 27 obras desta aula, 13 foram lidas só no resumo, entre elas os dois resultados de complexidade e o estudo do hospital. O que dizemos delas não passa do que o resumo diz.

## A briga de hoje: legível para gente ou verificável por máquina?
Durante vinte anos, o melhor argumento a favor dos papéis foi este: uma pessoa consegue lê-los. Linguagens novas trazem outro: um **programa** consegue provar propriedades da regra inteira [@cutler2024]. Se der certo, a pergunta "quem pode ler esta tabela?" terá resposta exata mesmo com mil atributos.

São duas confianças diferentes. A prova garante que a regra faz o que está escrito. Não garante que o que está escrito é o que a universidade queria, nem que o campo `campus` está certo. Helena continua necessária. O trabalho dela muda: de ler papéis para escrever, em português claro, as frases que nunca podem ser falsas. "Ninguém corrige a própria nota" é uma ótima primeira frase.

## Problemas em aberto
- **Quantos papéis as organizações têm, afinal?** Conhecemos dois retratos publicados com proporção medida. Uma amostra de trinta organizações, com o mesmo critério de contagem, mudaria a conversa. A dificuldade é o segredo: ninguém gosta de publicar isso.
- **Como descrever a regra que ninguém escreveu.** Zhongyuan Xu e Scott Stoller propuseram um método para extrair regras de atributos a partir dos acessos que já existem, e mostraram que o problema também é difícil no caso geral [@xu2015, p. 1 e 3]. Os testes usaram políticas pequenas escritas à mão e dados gerados. Falta saber o que acontece com vinte anos de exceções reais.
- **Com a regra parada, dá para prever aonde ela chega?** Um resultado de 1976 mostrou que, em um modelo geral em que as permissões podem criar outras permissões, não existe procedimento que sempre diga se alguém pode vir a obter um direito [@harrison1976]. Os modelos usados na prática fogem disso limitando o que se pode delegar. No Brasil, Eduardo Ueda atacou uma versão do problema para papéis, simulando políticas com redes de Petri [@ueda2012]. Quanto se pode delegar sem perder a previsão continua sendo uma escolha de desenho.
- **O que a recusa faz com o trabalho.** Sabemos contar acessos indevidos. Quase não achamos medida de quanto trabalho legítimo deixa de ser feito porque pedir acesso cansa.

## O que faria esta aula mudar de conselho
Uma ferramenta que listasse, na hora e em linguagem comum, tudo o que uma pessoa pode sob regras de atributos, testada com auditores. Aí o papel perderia a sua maior vantagem. Ou um estudo com muitas organizações mostrando que muitos papéis pequenos erram **menos** do que poucos papéis com regra. Elliott e Knight apostam em algo próximo disso, com uma universidade como prova.

## Para levar
- Papel guarda uma **decisão**. Atributo reaproveita um **fato**. Pergunte quem sustenta cada um.
- Separe o que muda devagar do que muda depressa. É daí que vem a economia.
- O maior ganho de um papel é ser lido. Papel que ninguém lê já perdeu a graça.
- Antes do dono do campo, combine o **significado** do campo.
- Sem etiqueta, ninguém entra. Com recusa, alguém explica.
