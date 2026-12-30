# ideia
## Quatro coisas diferentes atendem pelo nome de banco
"Vários tipos de banco" parece uma contagem, e contagem pede unidade. Na reunião em que alguém defende um banco de grafos e outra pessoa responde que "o relacional também faz isso", as duas costumam estar contando coisas distintas.

::: definicao As quatro camadas de uma tecnologia de dados
- **Modelo:** a forma em que o dado aparece para quem programa. Tabela, documento, par de chave e valor, grafo, texto indexado.
- **Motor:** como o dado é guardado e buscado por dentro. Linha ou coluna, árvore B ou arquivos ordenados que se fundem.
- **Produto:** o programa com nome, versão, licença e fornecedor.
- **Instalação:** o que está ligado agora, com endereço, cópia de segurança, alarme e alguém de plantão.
:::

A separação é da aula. Ela serve para pôr o custo no lugar certo. As 35 horas por mês da primeira passada não vêm do modelo: ninguém acorda às três da manhã por causa de "grafo". Elas vêm do produto, que precisa ser conhecido, e da instalação, que precisa ser mantida. Já o ganho vem do modelo e do motor. **Quem propõe fala das duas camadas de cima. Quem opera responde pelas duas de baixo.** É por isso que a conversa não se encontra.

```svg alt="Quatro caixas empilhadas: modelo, motor, produto e instalação. Uma chave marca as duas de cima como o lugar do ganho, e outra marca as duas de baixo como o lugar do custo" legenda="Leia de cima para baixo. As propostas descrevem as duas primeiras caixas. A equipe de operação vive nas duas últimas."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><rect x="14" y="14" width="236" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="132" y="36" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Modelo</text><text x="132" y="56" font-size="15" text-anchor="middle" fill="#a9b7c6">tabela, documento, grafo</text><rect x="14" y="80" width="236" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="132" y="102" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Motor</text><text x="132" y="122" font-size="15" text-anchor="middle" fill="#a9b7c6">linha, coluna, árvore B</text><rect x="14" y="146" width="236" height="54" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="132" y="168" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Produto</text><text x="132" y="188" font-size="15" text-anchor="middle" fill="#a9b7c6">nome, versão, licença</text><rect x="14" y="212" width="236" height="54" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="132" y="234" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Instalação</text><text x="132" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">endereço, cópia, plantão</text><path d="M262 14h12v120h-12" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="286" y="70" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">o ganho</text><text x="286" y="91" font-size="15" text-anchor="start" fill="#a9b7c6">mora aqui</text><path d="M262 146h12v120h-12" fill="none" stroke="#facc15" stroke-width="2.5"/><text x="286" y="202" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">o custo</text><text x="286" y="223" font-size="15" text-anchor="start" fill="#a9b7c6">mora aqui</text></svg>
```

As camadas se movem separadas. Um mesmo produto pode oferecer três modelos: um banco relacional com coluna de documento e busca por texto. Um mesmo modelo pode trocar de motor sem que o programa perceba. E dois serviços podem usar o mesmo produto em duas instalações, o que é assunto de [aula:bancoserv]. **Persistência poliglota**, nesta aula, é ter mais de um **produto** guardando dado da mesma organização. É a camada em que um saber novo passa a ser necessário.

## A expressão nasceu com uma advertência que quase ninguém repete
Em 2006, Neal Ford falou em programação poliglota: aplicações escritas em várias linguagens, cada uma para o tipo de problema que resolve melhor. Martin Fowler levou a ideia para os dados em um texto curto de novembro de 2011 e atribui a primeira aparição do termo a Scott Leberknight [@fowler2011]. A previsão central era que toda empresa de bom tamanho teria uma variedade de tecnologias, e que a pergunta passaria a ser como se quer manipular o dado, para só depois escolher a ferramenta.

O mesmo texto traz três freios. Cada mecanismo novo é uma interface a aprender. O armazenamento costuma ser o gargalo, então não dá para usá-lo sem entendê-lo por dentro. E a opinião final é que muitos projetos, **provavelmente a maioria**, ficam melhor na ortodoxia relacional [@fowler2011]. Três meses depois, em uma apresentação com Pramod Sadalage, o aviso ficou mais duro: projetos utilitários, que não decidem a vantagem da empresa, não deveriam assumir o risco nem a exigência de equipe que a persistência poliglota traz [@fowlersadalage2012, p. 10]. O slide que abre o assunto das dificuldades põe "oportunidades" ao lado de "problemas", e um dos quatro problemas é a mudança na organização [@fowlersadalage2012, p. 9].

O que circulou foi o desenho com sete bancos em uma loja inventada. Os autores escreveram embaixo dele que o exemplo era muito hipotético e que não recomendariam tecnologia sem mais contexto [@fowlersadalage2012, p. 8]. O desenho viajou sem a legenda.

## A pesquisa deu um número para o ganho: dez vezes
A primeira passada cita o artigo de 2005 em que Michael Stonebraker e Uğur Çetintemel anunciaram o fim do banco único. Dois anos depois veio a parte com medidas, e ela contém algo mais útil que o anúncio: um **limiar**.

Os autores definem que uma arquitetura "supera dramaticamente" outra quando ganha por um fator de pelo menos 10 em equipamento comparável. E explicam por que não 2 ou 3: nesse caso, espera-se um ou dois anos pela próxima geração de máquinas ou aumenta-se o orçamento de equipamento [@stonebraker2007, p. 2]. É um critério econômico disfarçado de critério técnico. Um ganho que o tempo entrega de graça não paga uma mudança de tecnologia.

Eles encontram o fator em quatro mercados: texto, armazém de dados, fluxo de mensagens e computação científica. No caso do fluxo, por exemplo, a mesma conta sobre preços de ações rendeu 333 mil mensagens por segundo no motor especializado e 12.640 em um procedimento armazenado no relacional [@stonebraker2007, p. 5-6].

::: limite Quem mediu também vendia
Entre os dez autores há pessoas da Vertica e da StreamBase, e os motores vencedores dos testes comerciais são o da Vertica e o da StreamBase [@stonebraker2007, p. 1-6]. O texto não esconde a filiação. Isso não invalida a medida. Pede que alguém sem interesse a repita com a **sua** carga antes de ela virar argumento na sua reunião.
:::

A própria defesa do banco único, contada por eles, é uma lista de custos de quem vende: manter várias bases de código multiplica engenharia, treino de vendas e explicação de mercado [@stonebraker2007, p. 1]. Leia de novo trocando o fornecedor pela sua empresa. Quem adota cinco produtos herda a mesma lista, do outro lado do balcão.

## O mesmo autor, dezenove anos depois, defende o relacional
Em 2024, Stonebraker e Andrew Pavlo publicaram uma revisão de vinte anos de modelos de dados. A tese: o relacional continua dominante, e a SQL absorveu as boas ideias dos rivais [@stonebraker2024, p. 1]. Bancos de documento estariam em rota de colisão com os relacionais, com diferenças que tendem a sumir, e os de chave e valor poderiam em geral ser igualados ou vencidos por relacionais modernos [@stonebraker2024, p. 7].

Mudou de ideia? As quatro camadas resolvem a contradição aparente. Em 2007 ele falava de **motor**: a mesma forma de tabela, guardada por coluna, fica dez vezes mais rápida para análise. Em 2024 ele fala de **modelo**: trocar a tabela por outra forma quase nunca se sustenta. As duas afirmações podem ser verdadeiras juntas. O armazém de dados do primeiro artigo era relacional.

Uma terceira obra completa o arco. Em 2005, com Joseph Hellerstein, Stonebraker resumiu 35 anos de propostas de modelo de dados em lições. Uma delas: sem uma grande vantagem de desempenho ou de função, construções novas não vão a lugar nenhum [@stonebrakerhellerstein, p. 18]. Outra: debates técnicos costumam ser decididos pelos grandes do mercado, por razões que pouco têm a ver com a tecnologia [@stonebrakerhellerstein, p. 14]. Vale lembrar da segunda ao ler qualquer uma das três, inclusive as dele.

Do lado oposto está Werner Vogels, diretor de tecnologia da Amazon. O texto dele de 2018 diz no título que um banco para tudo não serve a ninguém. O argumento de origem é uma observação medida em casa: cerca de 70% das operações eram buscas por chave que devolviam uma linha só, sem necessidade de junção nem de transação [@vogels2018]. É um bom argumento para a Amazon. O texto também apresenta seis categorias de banco que a empresa vende.

## Um jornal aparece como prova dos dois lados
O texto de 2011 de Fowler dá um exemplo público de acerto: o Guardian, jornal britânico, que sentia um ganho claro de produtividade com o MongoDB em lugar da opção relacional anterior [@fowler2011]. A apresentação de 2012 repete o caso [@fowlersadalage2012, p. 5].

Em novembro de 2018, a equipe do mesmo jornal contou como desligou o MongoDB e foi para o PostgreSQL. O relato é específico. Duas interrupções importantes por problema de banco, cada uma impedindo a publicação no site por pelo menos uma hora. Atualizações que exigiam conhecimento especializado. **Ao menos dois meses de engenharia por ano** gastos em administrar o banco. E uma frase de conclusão que serve de epígrafe para esta aula: administrar banco é importante e difícil, e eles preferiam não fazer isso [@guardian2018].

```svg alt="Linha do tempo de 2011 a 2018 com três marcas: ganho de produtividade para quem programa, dois meses por ano de administração para quem opera e dez meses de migração na saída" legenda="O mesmo banco, na mesma empresa, em três momentos. A data em que alguém perguntou decide que resposta ouviu."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><path d="M28 128H372" stroke="#a9b7c6" stroke-width="4"/><circle cx="52" cy="128" r="9" fill="#34d399"/><text x="52" y="158" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">2011</text><circle cx="200" cy="128" r="9" fill="#fb8b8b"/><text x="200" y="158" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">2015</text><circle cx="344" cy="128" r="9" fill="#6aaeff"/><text x="344" y="158" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">2018</text><rect x="10" y="18" width="176" height="66" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="98" y="46" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">quem programa:</text><text x="98" y="66" font-size="15" text-anchor="middle" fill="#a9b7c6">ganho de produtividade</text><path d="M52 84V117" stroke="#34d399" stroke-width="2.5"/><rect x="214" y="18" width="176" height="66" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="302" y="46" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">a saída:</text><text x="302" y="66" font-size="15" text-anchor="middle" fill="#a9b7c6">dez meses de migração</text><path d="M344 84V117" stroke="#6aaeff" stroke-width="2.5"/><rect x="82" y="184" width="236" height="66" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="212" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">quem opera:</text><text x="200" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">dois meses por ano no banco</text><path d="M200 164V184" stroke="#fb8b8b" stroke-width="2.5"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M28 128H372"/></circle></svg>
```

Os dois relatos são compatíveis, e essa é a lição. O ganho de 2011 era real e aparecia **na mão de quem programa, no primeiro ano**. O custo de 2015 a 2018 era real e aparecia **na mão de quem opera, nos anos seguintes**. Quem coleta depoimentos no começo encontra sucesso. Quem coleta no fim encontra migração.

Dois detalhes evitam a leitura preguiçosa. O jornal não voltou atrás no modelo: guardou os documentos em uma coluna `JSONB` do PostgreSQL. Trocou produto e instalação, e manteve o modelo. E a volta também custou caro: dez meses, 2,4 milhões de itens migrados, uma interrupção de alguns minutos e mais duas de cerca de dois minutos durante a transição [@guardian2018].

## O que as equipes fazem de fato
Três pesquisas permitem sair da opinião. Elas medem coisas próximas, com métodos diferentes.

| Estudo | O que olhou | O que achou |
|---|---|---|
| Laigner e outros, 2021 | Questionário com profissionais, revisão e projetos abertos | 47,97% usam ao menos um relacional junto com MongoDB; 15% usam a pilha relacional, Redis, MongoDB e Elasticsearch [@laigner2021, p. 4] |
| André e outros, 2025 | 1.005 repositórios de microsserviços no GitHub | Metade dos repositórios fica em uma tecnologia só; 33,53% têm só bancos relacionais [@andre2025, p. 8] |
| Paiva e outros, 2026 | 362 projetos Java abertos e populares | 130 projetos usam relacional e não relacional, 55,6% dos que usam algum banco pesquisado [@paiva2026, p. 30] |

A coincidência em torno da metade impressiona, e nos dois lados: **metade mistura, metade não**. Nenhuma das duas é exótica. A pesquisa brasileira, da Universidade Federal Fluminense com parceiros, acrescenta a direção do tempo: o número de sistemas usados em combinação foi de 10 no início da história dos projetos para 23 no meio e 31 no fim [@paiva2026, p. 40 e 46]. Bancos se acumulam. Redis e MongoDB, depois de entrar, foram trocados em só 7,8% dos projetos que os usaram [@paiva2026, p. 4].

O dado mais surpreendente é outro. Laigner e colegas perguntaram por que os profissionais adotam microsserviços, do ponto de vista dos dados. Escalar por função liderou, com 35,71% das respostas. Persistência poliglota ficou com **9 respostas, 5,84%** [@laigner2021, p. 3]. O motivo que enfeita os livros quase não aparece entre os motivos de quem faz.

::: limite Três cuidados com estes números
**Declarado não é usado.** André e colegas contam bancos que aparecem em arquivos do Docker Compose e avisam que alguns podem estar lá sem uso [@andre2025, p. 12].

**O resumo e o corpo diferem.** O resumo do mesmo artigo diz que 52% combinam várias **categorias**. O corpo diz que 52% declaram duas **tecnologias** e que 47% têm duas categorias [@andre2025, p. 1 e 8]. Usamos o corpo.

**Código aberto não é a sua empresa.** Um projeto Java público pode oferecer suporte a cinco bancos para agradar a cinco clientes, e nenhuma instalação ter mais de um. Isso infla a contagem de Paiva como medida de operação. A ressalva é da aula.
:::

## Vizinhas que dividem o assunto
**[aula:bancoserv]** decide se cada serviço tem o seu banco. Dez serviços com dez bancos do mesmo produto não são poliglotas. **[aula:comporapi]** junta os dados que ficaram espalhados. **[aula:leituramodelo]** mantém a cópia de leitura em dia, e o índice de busca desta aula é uma delas. **[aula:oltp]** e **[aula:colunar]** explicam por que linha e coluna são motores diferentes. **[aula:lockin]** cuida do custo de sair, e **[aula:tco]** do custo total.

Aqui fica a pergunta que vem antes: vale a pena esta organização, com esta equipe, manter mais um produto que guarda dado?

# imagine
## O que a garagem ensina e o que ela esconde
**Onde acerta.** O custo de um veículo parado continua. Seguro, documento e bateria não dependem de quantas vezes ele saiu. Uma tecnologia de dados é igual: a versão vence, o certificado expira e a cópia precisa de teste, com uma consulta por dia ou um milhão.

**Onde engana.** Trator e caminhão não dividem carga. Se a moto quebra, o caminhão não fica sabendo. Bancos em uma mesma organização dividem **o mesmo fato**. A carta de 1901 está no acervo e no índice, e alguém precisa manter as duas cópias de acordo. O terceiro veículo não acrescenta trabalho aos dois primeiros. O terceiro banco pode acrescentar.

**O que esconde.** A família também pode alugar o caminhão no dia da feira, com motorista e mecânico incluídos. É o serviço gerenciado. Ele tira a oficina da conta e deixa três coisas: aprender a dirigir, pagar o aluguel e aceitar as regras de quem aluga. Volto a isso adiante.

## As companhias aéreas fizeram esta conta com aviões
A comparação com frotas é mais que figura. Companhias aéreas discutem há décadas se vale ter um só modelo de avião. Um modelo só simplifica peça, treino e escala de tripulação. Vários modelos ajustam o tamanho do avião a cada rota. É a nossa discussão, com asas.

Alexander Brüggen e Levin Klose analisaram 28 companhias de baixo custo e encontraram associação positiva entre frota padronizada e desempenho operacional. O tamanho da frota reforça a associação; a variação no comprimento das rotas, não [@bruggen2010]. Lemos só o resumo, e ele fala em associação, não em causa. Também é um grupo escolhido: empresas de baixo custo vivem de repetir a mesma operação.

A pergunta que a comparação deixa é boa. Suas "rotas" são parecidas, com variações de tamanho? Então um modelo só pode servir a todas. Ou uma delas é um voo de carga no meio de voos de passageiro? Aí o avião comum não faz o serviço, por mais padronizada que fique a oficina.

# preveja
## Decidir pedido por pedido é prever que eles não se cruzam
A primeira passada comparou cada pedido com o custo, um por vez. É como a maioria das empresas decide: chega um pedido, faz-se a conta, aprova-se ou não. A regra só garante a melhor resposta em uma condição, que costuma passar sem ser dita.

::: teorema Quando a decisão isolada é a melhor decisão
Seja $T$ o conjunto de tecnologias candidatas, $c_t$ o custo mensal de $t$ e $g_{t,u}$ o ganho dela no uso $u$. Escolher um conjunto $S \subseteq T$ vale
$$ V(S) = \sum_{u} \max_{t \in S} g_{t,u} - \sum_{t \in S} c_t , $$
com o máximo valendo zero quando $S$ é vazio. Se cada uso tem ganho com **uma só** candidata, então aprovar exatamente as $t$ com $\sum_u g_{t,u} > c_t$ maximiza $V$.
:::

::: demonstracao
Se cada uso $u$ tem ganho com uma candidata só, chame-a de $t(u)$. O máximo da fórmula vale $g_{t(u),u}$ quando $t(u) \in S$ e zero quando não. Então $V(S) = \sum_{t \in S} \big( \sum_{u : t(u) = t} g_{t,u} - c_t \big)$. A soma se parte em parcelas, uma por tecnologia, e a parcela de $t$ não depende de quem mais está em $S$. Uma soma de parcelas independentes é máxima quando entram as positivas e ficam fora as negativas. $\blacksquare$
:::

A condição falha de duas maneiras, e as duas são comuns. Na **sobreposição**, dois pedidos aprovados resolvem o mesmo uso. Na **complementaridade**, uma tecnologia atende um pouco de vários usos e nenhum pedido isolado a justifica. O Arquivo de Vila Nova tem as duas. A primeira passada deixou de fora duas opções: ligar a busca por texto que já vem no banco relacional, por 400 mensais de cuidado extra, e um banco de documentos, que serviria mais ou menos bem à sessão e ao parentesco. Os números continuam inventados.

```python rodar
from itertools import combinations

USOS = ("busca", "sessão", "parentesco")


def montar(busca_no_relacional):
    return {
        "índice de busca": ({"busca": 9000}, 4200),
        "chave e valor": ({"sessão": 1500}, 4200),
        "grafo": ({"parentesco": 3800}, 4200),
        "documento": ({"sessão": 1300, "parentesco": 3100}, 4200),
        "extensão": ({"busca": busca_no_relacional}, 400),
    }


def saldo(grupo, t):
    ganho = 0
    for uso in USOS:
        opcoes = [t[n][0].get(uso, 0) for n in grupo]
        ganho += max(opcoes, default=0)
    return ganho - sum(t[n][1] for n in grupo)


def estudar(busca_no_relacional):
    t = montar(busca_no_relacional)
    grupos = [g for n in range(6) for g in combinations(t, n)]
    um_a_um = tuple(n for n in t if saldo((n,), t) > 0)
    melhor = max(grupos, key=lambda g: saldo(g, t))
    print(f"extensão recupera {busca_no_relacional}")
    for nome, g in ("um a um", um_a_um), ("conjunto", melhor):
        print(f"  {nome}: {', '.join(g)} = {saldo(g, t)}")


estudar(4000)
estudar(6500)
```

Leia o primeiro bloco. Um a um, três pedidos passam, e o saldo é 4.600. O melhor conjunto tem dois, e o saldo é 5.000. A extensão entrou porque se paga sozinha, só que o índice de busca já fazia o serviço dela. **Aprovar tudo o que se paga pode render menos do que aprovar menos.**

No segundo bloco mudou um número: quanto a busca do próprio relacional recupera. Com 6.500 em lugar de 4.000, o índice de busca sai do melhor conjunto. O ponto de virada sai da conta: o índice vale $9{.}000 - 4{.}200 = 4{.}800$, a extensão vale o que recuperar menos 400, e as duas empatam em **5.200**, ou 58% do ganho. A decisão da primeira passada, portanto, depende de um número que ninguém no Arquivo mediu. Uma tarde com cem buscas reais nas duas opções responde.

O banco de documentos entrou nos dois melhores conjuntos com folga de 200 por mês. Com ganhos estimados por alto, 200 é zero. E há a restrição que o saldo não vê: duas pessoas. Ela aparece mais adiante.

## "Dado em forma de grafo pede banco de grafo"
É a previsão mais intuitiva do assunto. Uma árvore de parentesco **é** um grafo. Anil Pacaci e colegas, da Universidade de Waterloo, testaram a intuição em 2017 com uma carga de rede social que mistura leitura e gravação. Compararam bancos de grafo, bancos de triplas e relacionais. Não encontraram desempenho claramente melhor nos especializados, e relacionais tiveram o melhor resultado geral [@pacaci2017, p. 1 e 6].

Encerrado? Um teste de 2026, da Universidade de Wuhan, tem resposta mais fina. Zepeng Liu e colegas usaram dados reais de publicações científicas, com consultas que misturam tabela e grafo, e conferiram que todos os sistemas davam a mesma resposta. O vencedor mudou com a **forma da pergunta** [@liu2026, p. 12]:

```svg alt="Duas barras. Quando a consulta parte de um item exato, sistemas de grafo lideram 51 de 54 casos. Quando parte de um prefixo, relacionais lideram os 18 de 18" legenda="Cada barra soma todas as consultas daquele tipo. Mesmos dados e mesmas máquinas; mudou o ponto de partida da pergunta."
<svg viewBox="0 0 400 212" font-family="system-ui"><rect width="400" height="212" fill="#0f1419"/><text x="14" y="32" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Parte de um item exato</text><text x="386" y="32" font-size="15" text-anchor="end" fill="#a9b7c6">54 consultas</text><rect x="14" y="46" width="351" height="40" rx="4" fill="#34d399"/><text x="26" y="72" font-size="16" text-anchor="start" fill="#0f1419" font-weight="700">grafo: 51</text><rect x="367" y="46" width="19" height="40" fill="#a9b7c6"/><text x="386" y="106" font-size="15" text-anchor="end" fill="#a9b7c6">outros: 3</text><text x="14" y="140" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Parte de um prefixo</text><text x="386" y="140" font-size="15" text-anchor="end" fill="#a9b7c6">18 consultas</text><rect x="14" y="154" width="372" height="40" rx="4" fill="#6aaeff"/><text x="26" y="180" font-size="16" text-anchor="start" fill="#0f1419" font-weight="700">relacional: 18</text></svg>
```

Quando a consulta parte de um item exato, dois sistemas de grafo ficaram com o menor tempo em 51 de 54 casos. Quando parte de um prefixo, que obriga a filtrar muitos itens antes, dois relacionais ganharam os 18 de 18. E a distância cresce com o volume: em um grupo de consultas de ponto de partida fixo, a vantagem de um dos sistemas de grafo sobre o PostgreSQL foi de 15 vezes em uma base e de 285 em outra mil vezes maior [@liu2026, p. 11-12].

Note o que o par de estudos ensina a prever. "O dado tem forma de grafo?" é uma pergunta fraca. "A consulta começa em um ponto e anda poucos passos, em uma base muito grande?" é uma pergunta forte. O parentesco do Arquivo começa em uma pessoa e anda. A base tem milhares de registros, e não bilhões. O estudo ainda não passou por revisão publicada quando o lemos, exclui cargas com muita gravação concorrente e trata de um só domínio [@liu2026, p. 3].

## "Está medido, então está decidido"
Dois testes comparam PostgreSQL e MongoDB. O da empresa OnGres, com PostgreSQL 11 e MongoDB 4.0, concluiu que o PostgreSQL foi mais rápido em quase tudo, por 2 a 3 vezes com o dado na memória e por 25 a 40 com o dado maior que ela [@ongres, p. 5-6]. A dissertação de Daniel Santos, na Universidade Federal da Paraíba, comparou os dois com notas fiscais eletrônicas e concluiu o oposto: o MongoDB foi mais rápido em **todos** os operadores [@santos2021, p. 61-62].

Os dois podem ter medido direito. Veja o que muda.

| | OnGres | Santos, 2021 |
|---|---|---|
| Quem fez | Empresa especialista em PostgreSQL, paga pela EnterpriseDB, que vende PostgreSQL | Mestrando, sem vínculo declarado com fornecedor |
| Dado | 4 GB e 2 TB de carga sintética; 200 milhões de documentos na análise | 50 mil e 100 mil notas |
| Máquina | 16 núcleos virtuais e 64 GB de memória [@ongres, p. 10] | Máquina virtual de dois núcleos e **1 GB** de memória [@santos2021, p. 41] |
| Modelo no PostgreSQL | Documento em `jsonb` na parte de análise | Nota repartida em várias tabelas |

Uma nota fiscal guardada inteira, lida inteira, em uma máquina com 1 GB: o documento evita as junções e ganha. É uma conclusão sobre aquele dado, aquela forma e aquela máquina. A OnGres declara a patrocinadora e a própria especialidade, e publica o código [@ongres, p. 3-4]. É a conduta certa, e o leitor continua precisando descontar.

Um detalhe da página 10 mostra por quê. O PostgreSQL recebeu uma lista de ajustes e um gerente de conexões. Do MongoDB mudou-se só a pasta dos dados, com a explicação de que ele em geral não precisa de muito ajuste [@ongres, p. 10-11]. Pode ser verdade. Também é a frase que o outro lado contestaria primeiro.

Mark Raasveldt e colegas, do instituto holandês CWI, explicam o mecanismo. Quem compara o próprio sistema com o alheio tem pouco motivo para configurar bem o alheio, e quanto pior o rival, melhor parece o seu [@raasveldt2018, p. 3]. Eles montaram testes de mentira que mostram grandes diferenças onde não deveria haver nenhuma [@raasveldt2018, p. 1]. Pedro Onofre Santos chegou perto disso na Universidade Federal de Minas Gerais, comparando relacional, documento e grafo para dados geográficos em celulares: uma comparação justa pede uma carga específica para cada função do aplicativo, o que as ferramentas padrão não entregavam [@onofre2015].

A previsão que sobrevive é modesta: **o teste de outra pessoa diz o que é possível, e o seu diz o que é provável.**

# rodar
## O teto do ganho está no tamanho da parcela, e não na velocidade do banco novo
De onde veio o "ganha 9.000 por mês"? Quase sempre de uma frase como "a consulta fica cem vezes mais rápida". A velocidade é real e o ganho pode ser pequeno. Falta saber quanto da espera **era** a consulta.

::: teorema O ganho não passa da parcela
Uma jornada gasta $H$ horas por mês, das quais uma parte $f$ está na consulta que vai acelerar, e o resto não muda. Se a consulta ficar $s$ vezes mais rápida, as horas poupadas são
$$ P = H f \left( 1 - \frac{1}{s} \right) \;<\; H f . $$
:::

::: demonstracao
Antes, a jornada gasta $H(1 - f) + Hf$. Depois, $H(1 - f) + Hf/s$. A diferença é $Hf - Hf/s = Hf(1 - 1/s)$. Como $1/s > 0$, o fator entre parênteses é menor que 1, para qualquer $s$. $\blacksquare$
:::

É o raciocínio conhecido como lei de Amdahl, usado aqui com horas de gente em lugar de tempo de processador. Ponha números. A equipe do Arquivo gasta 400 horas por mês atendendo pedidos de pesquisa.

```python rodar
def horas_poupadas(horas, parte, vezes):
    return horas * parte * (1 - 1 / vezes)


horas = 400
for parte in (0.05, 0.20, 0.80):
    teto = horas * parte
    print(f"consulta = {parte:.0%} da espera, teto {teto:.0f} h")
    for vezes in (2, 10, 100):
        h = horas_poupadas(horas, parte, vezes)
        print(f"   {vezes:3} vezes mais rápida: poupa {h:.0f} h")
```

Com a consulta em 5% da espera, um banco cem vezes mais rápido poupa 20 horas arredondadas, contra 10 de um que dobra a velocidade. Os outros 95% são ler a letra antiga, abrir a caixa, escrever a resposta. Com a consulta em 80%, dobrar a velocidade já devolve 160 horas.

Daí sai a primeira pergunta para quem propõe: **qual parcela da espera é o banco?** Quem não sabe ainda não tem ganho para comparar com custo. O programa também mostra por que o segundo salto rende pouco. De 2 para 10 vezes, a jornada de 80% ganha 128 horas. De 10 para 100, ganha 29. Se o banco atual, com um índice bem escolhido, chega a 10 vezes, o especializado disputa o resto.

## O custo tem uma parte que já foi paga e outra que chega toda de uma vez
A primeira passada usou 35 horas por tecnologia, iguais e somáveis. É uma boa primeira aproximação. Olhe por dentro e aparecem três tipos de custo.

1. **O que cresce com cada produto.** Cópia testada, atualização, permissões, painéis, formação. São as 35 horas.
2. **O que cresce com cada par de produtos que dividem um fato.** O índice precisa acompanhar o acervo. Três produtos ligados à mesma fonte dão duas ligações. Três produtos que se alimentam entre si podem dar três, e quatro podem dar seis. A regra "uma fonte, e o resto deriva dela" existe em parte para manter esse número baixo.
3. **O que chega inteiro no primeiro dia.** A escala de plantão é o caso típico. Se tudo o que existia podia esperar a manhã seguinte, o primeiro banco que não pode esperar inaugura a escala.

**De onde tirar as 35 horas?** Números públicos são raros. O Guardian informa um: ao menos dois meses de engenharia por ano para cuidar do MongoDB em máquinas próprias [@guardian2018]. Com 160 horas por mês, são 320 horas por ano, perto de **27 por mês**. A conversão é da aula, e o jornal diz "ao menos". As 35 inventadas para o Arquivo não estão longe. O melhor número continua sendo o seu. Durante um trimestre, marque no registro de trabalho toda hora gasta com o banco que você já tem: cópia, atualização, permissão, incidente, dúvida de colega. Um produto que a equipe domina custa menos do que o próximo vai custar, então o resultado serve de piso.

O terceiro costuma ficar fora da planilha, e no Brasil ele tem conta própria. A CLT define o **sobreaviso**, criado para ferroviários: a pessoa fica em casa à espera do chamado, em escalas de até 24 horas, e recebe um terço do salário normal por essas horas [@clt1943, art. 244, § 2º]. A Súmula 428 do Tribunal Superior do Trabalho trata do caso em que a empresa controla a pessoa à distância, por celular ou computador, em regime de plantão [@tst428].

Suponha que uma pessoa fique de sobreaviso em todas as horas fora do expediente. Um mês de 30 dias tem 720 horas. Com 22 dias de 8 horas trabalhadas, sobram 544. A um terço de 120, são 40 por hora:

$$ 544 \times 40 = 21{.}760 \ \text{por mês} $$

Cinco vezes as 4.200 da tecnologia inteira, e com duas pessoas revezando semana sim, semana não, para sempre. A conta é ilustrativa. Servidor público segue o próprio estatuto, e o valor certo depende de contrato e acordo coletivo: é conversa para o RH e o jurídico. A forma da conta, porém, muda a pergunta. **"Este banco pode ficar fora do ar até as oito da manhã?"** vale mais, em dinheiro, do que a escolha do produto.

O índice de busca do Arquivo pode. Se ele cair à noite, a tela diz que a busca volta de manhã, e a consulta por número de documento continua. Foi isso que manteve o preço em 4.200. Se a decisão fosse pôr a sessão de visita em um banco separado, a queda dele derrubaria a entrada no site inteiro, e o preço seria outro.

## Um motor só, três modelos: o que o banco atual já faz
Dan McKinley, que trabalhou na loja virtual Etsy, propõe um exercício antes de qualquer adoção: **como resolveríamos este problema sem acrescentar nada?** A resposta, diz ele, quase nunca é "não dá"; costuma ficar entre "dá" e "daria trabalho demais" [@mckinley2015]. Faça o exercício com os três pedidos do Arquivo, em um motor que cabe em um arquivo e vem com o Python.

```python rodar
import sqlite3

b = sqlite3.connect(":memory:")
b.executescript("""
create virtual table carta using fts5(texto);
insert into carta values
 ('recibo de venda do engenho'),
 ('carta de alforria registrada no cartório'),
 ('mapa do rio e do engenho novo');
create table sessao(chave text primary key, valor text);
insert into sessao values ('v-81', '{"lingua": "pt"}');
create table filho(mae text, nome text);
insert into filho values
 ('Rosa', 'Inês'), ('Inês', 'Bento'), ('Bento', 'Luzia');
""")
print(
    "busca:",
    b.execute("select rowid from carta where carta match 'engenho' order by rowid").fetchall(),
)
print("sessão:", b.execute("select valor from sessao where chave = 'v-81'").fetchone())
print(
    "parentesco:",
    b.execute("""
with recursive d(nome, grau) as (
  select nome, 1 from filho where mae = 'Rosa'
  union all
  select f.nome, grau + 1
  from filho f join d on f.mae = d.nome
) select nome, grau from d order by grau""").fetchall(),
)
```

Texto, chave e valor, e árvore de descendentes, em um produto só. A busca encontrou os documentos 1 e 3. A sessão voltou por uma chave. A consulta recursiva desceu três gerações a partir de Rosa.

O programa prova que **funciona**. Ele não prova que serve. A busca aqui não entende "engenhos" no plural nem grafia antiga, não corrige erro de digitação e foi testada com três frases. É o ponto exato em que um índice especializado pode começar a valer, e agora existe uma régua. Rode cem buscas de pessoas reais nas duas opções e conte quantas acharam o documento.

McKinley também conta o outro lado, e é honesto que ele o faça. Na Etsy, montaram o painel de atividades com o que já tinham, dando mais trabalho do que daria com Redis. O uso cresceu 20 vezes enquanto ninguém olhava, e nada quebrou. Já a busca com filtros combinados não era prática na linguagem que usavam, e a empresa adotou o Solr [@mckinley2015]. O critério não proíbe a tecnologia nova. Pede que ela resolva o que o conjunto atual não resolve.

A mesma volta aconteceu em outras casas, com números. A 37signals trocou o Redis por banco relacional na guarda temporária de páginas do Basecamp. As leituras ficaram cerca de 40% **mais lentas**. Mas o espaço ficou seis vezes maior, em armazenamento 80% mais barato, e o tempo no percentil 95 dos pedidos caiu de 375 para 225 milissegundos, porque a página guardada passou a estar lá quando alguém pedia [@solidcache2023]. A medida da peça piorou e a medida da pessoa melhorou. É o teorema desta seção visto pelo avesso: a leitura era uma parcela pequena da espera, e a falta da página era uma parcela grande.

# linhas
## Quantas pessoas precisam saber cada banco
A frase da terceira pergunta de entrevista, "quem sabe restaurar cada um às três da manhã", pode virar conta. Ela tem uma resposta exata, e quase sempre maior do que se imagina.

::: teorema Cobertura do plantão
Uma equipe de $p$ pessoas mantém $r$ delas de plantão por vez, e qualquer grupo de $r$ pode calhar de estar na escala. Para que sempre haja no plantão alguém que sabe operar o banco $b$, é necessário e suficiente que pelo menos
$$ m = p - r + 1 $$
pessoas saibam operá-lo.
:::

::: demonstracao
**Necessário.** Suponha que só $k \le p - r$ pessoas saibam. Então $p - k \ge r$ pessoas não sabem, e dá para formar uma escala inteira com elas. Nessa noite, ninguém sabe.

**Suficiente.** Suponha que $m = p - r + 1$ saibam. Então as que não sabem são $p - m = r - 1$. Uma escala tem $r$ pessoas, uma a mais do que isso. Pelo menos uma delas sabe. $\blacksquare$
:::

O programa confere a fórmula à força, montando todas as escalas possíveis.

```python rodar
from itertools import combinations, product


def cobre(sabem, pessoas, plantao):
    escalas = combinations(range(pessoas), plantao)
    return all(set(e) & set(sabem) for e in escalas)


def minimo(pessoas, plantao):
    for n in range(1, pessoas + 1):
        for sabem in combinations(range(pessoas), n):
            if cobre(sabem, pessoas, plantao):
                return n


print("pessoas, de plantão: quantas precisam saber cada banco")
for p, r in product((2, 4, 8), (1, 2)):
    n = minimo(p, r)
    print(f"{p}, {r}: {n} por banco; em 3 bancos, {3 * n} ao todo")
```

Com uma pessoa de plantão por vez, a fórmula dá $m = p$: **todo mundo precisa saber todos os bancos**. No Arquivo, duas pessoas e três bancos novos são seis formações, três para cada uma, além do relacional que já existe. Com duas de plantão, uma equipe de quatro ainda precisa de três pessoas por banco.

```svg alt="Grade com quatro pessoas e três bancos. O banco A é conhecido por três pessoas e está coberto. O B é conhecido por duas e falha quando Dora e Edu estão juntas de plantão. O C é conhecido pelas quatro, com uma de sobra" legenda="Cada marca é uma pessoa que sabe operar aquele banco. O número que cobre é 4 menos 2 mais 1, ou seja, 3."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="14" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">4 pessoas, 2 de plantão por vez</text><text x="128" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">Bia</text><text x="180" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">Caio</text><text x="232" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">Dora</text><text x="284" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">Edu</text><text x="14" y="95" font-size="15" text-anchor="start" fill="#e6edf3">banco A</text><rect x="108" y="72" width="40" height="34" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M119 90l7 8 12 -16" fill="none" stroke="#34d399" stroke-width="3.5"/><rect x="160" y="72" width="40" height="34" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M171 90l7 8 12 -16" fill="none" stroke="#34d399" stroke-width="3.5"/><rect x="212" y="72" width="40" height="34" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M223 90l7 8 12 -16" fill="none" stroke="#34d399" stroke-width="3.5"/><rect x="264" y="72" width="40" height="34" rx="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2" stroke-dasharray='5 4'/><text x="320" y="95" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">cobre</text><text x="14" y="141" font-size="15" text-anchor="start" fill="#e6edf3">banco B</text><rect x="108" y="118" width="40" height="34" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M119 136l7 8 12 -16" fill="none" stroke="#34d399" stroke-width="3.5"/><rect x="160" y="118" width="40" height="34" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M171 136l7 8 12 -16" fill="none" stroke="#34d399" stroke-width="3.5"/><rect x="212" y="118" width="40" height="34" rx="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2" stroke-dasharray='5 4'/><rect x="264" y="118" width="40" height="34" rx="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2" stroke-dasharray='5 4'/><text x="320" y="141" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">falha</text><text x="14" y="187" font-size="15" text-anchor="start" fill="#e6edf3">banco C</text><rect x="108" y="164" width="40" height="34" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M119 182l7 8 12 -16" fill="none" stroke="#34d399" stroke-width="3.5"/><rect x="160" y="164" width="40" height="34" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M171 182l7 8 12 -16" fill="none" stroke="#34d399" stroke-width="3.5"/><rect x="212" y="164" width="40" height="34" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M223 182l7 8 12 -16" fill="none" stroke="#34d399" stroke-width="3.5"/><rect x="264" y="164" width="40" height="34" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M275 182l7 8 12 -16" fill="none" stroke="#34d399" stroke-width="3.5"/><text x="320" y="187" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">sobra 1</text><rect x="206" y="112" width="100" height="46" rx="8" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="14" y="234" font-size="15" text-anchor="start" fill="#fb8b8b">Dora e Edu de plantão: ninguém sabe o B.</text></svg>
```

Repare no que não ajuda. Contratar mais gente **aumenta** o número total de formações, porque cada pessoa nova também entra na escala. O que ajuda é ter mais gente por turno, ter menos produtos ou criar uma segunda linha, uma pessoa por banco que pode ser acordada. A segunda linha é a saída comum, e ela transforma uma especialista em plantonista permanente. Esse arranjo tem nome e estudo próprios em [aula:heroi] e [aula:pessoachave].

O Google publica o seu tamanho mínimo: oito pessoas para uma equipe em um só lugar, com duas de plantão por vez, para que ninguém passe mais de um quarto do tempo na escala [@spadaccini2016]. São duas pessoas a cuidar do Arquivo. A distância entre oito e duas não proíbe plantão. Ela diz que o Arquivo não deve prometer nada que dependa dele.

## Quem não pratica esquece, e bancos demais diluem a prática
A formação não se compra uma vez. Tatel e Ackerman reuniram 457 relatos e 1.344 medidas sobre habilidades de procedimento que deixam de ser usadas. Metade do que se ganhou no treino se perdeu em cerca de **6,5 meses** quando a medida era acertar, e em cerca de 13 quando era velocidade [@tatel2025]. A revisão trata de habilidades com componente motor. Restaurar um banco pelo terminal não é igual a operar uma máquina, e o número entra aqui como ordem de grandeza, por conta da aula. Lemos o resumo.

Junte isso com a frequência dos incidentes. Se um banco tem $\lambda$ incidentes por ano, repartidos ao acaso entre $p$ pessoas, a chance de alguém passar $m$ meses sem ver nenhum é, no modelo de Poisson, $e^{-\lambda m / (12 p)}$.

```python rodar
from math import exp


def sem_ver(incidentes_ano, pessoas, meses):
    return exp(-incidentes_ano / pessoas * meses / 12)


print("chance de passar 6,5 meses sem atender um banco")
print("12 incidentes por ano, repartidos entre os bancos")
for bancos in (1, 2, 4):
    linha = []
    for pessoas in (2, 4, 8):
        linha.append(f"{sem_ver(12 / bancos, pessoas, 6.5):.0%}")
    print(f"{bancos} banco(s), equipes de 2, 4 e 8:", *linha)
```

A mesma dúzia de incidentes por ano, com um banco e quatro pessoas, deixa 20% de chance de alguém passar 6,5 meses sem prática. Repartida entre quatro bancos, 67%. **Ninguém ficou menos competente. A prática foi fatiada.**

A leitura tem um lado incômodo. Um banco que quase não dá problema é uma bênção e também uma armadilha: quando falhar, ninguém lembra o procedimento. O Google chama isso de subcarga operacional e recomenda dimensionar a equipe para que cada pessoa fique de plantão ao menos uma ou duas vezes por trimestre, com simulações para completar [@spadaccini2016]. Para o Arquivo, a tradução é barata: um ensaio de restauração por trimestre, por produto, feito por quem **não** fez o último. Três produtos são doze ensaios por ano. Esse número pertence à conta das 35 horas.

A evidência contrária também existe e precisa entrar. Sriram Narayanan e colegas acompanharam 88 pessoas em 5.711 tarefas de manutenção de software. Especializar-se aumentou a produtividade. A variedade também influiu, de forma não linear: **variedade demais** atrapalha o aprendizado, e o melhor resultado veio do equilíbrio. E quando alguém deixava o grupo, perder a experiência variada dessa pessoa pesava mais do que perder a especializada [@narayanan2009]. Dois ou três produtos podem formar profissionais melhores do que um. O estudo não diz onde fica o ponto no caso de bancos, e a aula também não sabe.

## "Se ela sempre atende, então está coberto"
A fórmula pede que todas as pessoas da escala saibam cada banco. Na prática, a conta costuma fechar de outro jeito: alguém atende fora da escala, e o painel fica verde. A empresa de guinchos desta cena, com pessoas e números, é fictícia.

A frase do título é de Adalberto, que coordena cinco pessoas. A empresa socorre carros parados na estrada, 24 horas por dia. Há vinte meses, um banco de grafos escolhe o guincho que chega primeiro. Só Ligiane sabe consertá-lo. A conversa foi assim:

**Ligiane:** Quero três semanas de férias em maio. E quero deixar de ser a única.

**Adalberto:** As férias, sim. O resto está coberto, você sempre atende em dez minutos. Consigo um extra de 1.500 por mês.

**Ligiane:** O extra é bom, e eu quase aceitei. Ele me paga para continuar sendo a única.

**Adalberto:** São poucas chamadas. Uma por mês.

**Ligiane:** Foram 23 noites em vinte meses. Em 19, eu não estava na escala.

Adalberto olha os registros. No papel, cada pessoa cobre uma semana em cinco. Para esse banco, Ligiane cobre as 52 do ano. Ela não viaja para onde não há sinal. Dorme com o volume alto.

### O que ela demorou a dizer
Ligiane não esconde a outra metade. Gosta de ser quem resolve. O diretor a conhece pelo nome por causa daquelas noites, e ela não sabe quanto disso sobra depois de ensinar os outros.

Os colegas também têm uma razão. Quem aprende entra na lista de quem é acordado. Dois já disseram, meio a sério: "melhor eu não saber". E Abelardo, que propôs o banco, foi promovido e está em outra área. O projeto dele terminou no dia em que entrou no ar.

### Uma chamada por mês é pouco?
Eva Bamberg e colegas acompanharam 31 pessoas de uma empresa de serviços de informática, quatro dias em plantão e quatro fora dele. No plantão havia mais irritação, humor pior e menos vida social e tarefas de casa. Quem foi chamado e quem **não** foi chamado não diferiram de modo significativo. O cortisol, uma medida do corpo ligada ao estresse, não mudou [@bamberg2012]. É um grupo pequeno, e lemos o resumo.

Carla Ziebertz e colegas chegaram perto disso com 157 trabalhadores holandeses. O cansaço se ligava ao estresse de não saber se o telefone vai tocar, e não às horas de plantão nem ao número de chamadas. É um retrato de um momento só, e as autoras e os autores avisam que ele não prova causa [@ziebertz2015]. Os dois estudos respondem a Adalberto: diminuir as chamadas pode não devolver a noite a Ligiane. O que a prende é a possibilidade.

### A madrugada pode ficar um pouco pior
Eles põem os caminhos na mesma folha.

- **Pagar o extra.** São 18 mil por ano, e em maio ninguém sabe consertar nada.
- **Ensinar os outros quatro.** São 120 horas, fora os ensaios. Resolve no papel e espalha a noite ruim por cinco casas.
- **Tirar o banco da madrugada.** Se ele cair entre 22h e 6h, o sistema escolhe o guincho pela distância em linha reta, com o relacional que todos conhecem. Ninguém é acordado. Num teste com noites passadas, a espera média foi de 31 para 38 minutos.
- **Voltar ao relacional de vez.** São 900 horas, e a perda dos sete minutos fica para sempre.

Escolhem o terceiro, com duas pessoas treinadas para o conserto de dia. O custo cai em alguém que não está na sala. Numa noite de queda, são uns 22 chamados. Somados, dão 154 minutos a mais de espera no acostamento. Por isso Adalberto não decide sozinho. Leva o número ao diretor, com uma exceção já escrita: criança, pessoa ferida ou pista sem acostamento sai da fila automática e vai para um atendente. As noites que Ligiane já fez são outra conversa, com o RH e o jurídico, e ela tem o registro das 19.

::: exercicio Peça para deixar de ser a única
Só você sabe operar uma peça que falha de noite. Escreva o pedido à sua chefia, em até seis frases.
:::
::: solucao
Uma versão: "Em vinte meses fui chamada 23 noites para o banco de rotas, e em 19 eu não estava na escala. A partir de 1º de maio não atendo mais fora da minha semana, e quero que a passagem esteja pronta antes disso. Proponho que, de madrugada, o sistema use a regra da distância, e que duas pessoas aprendam o conserto comigo, 30 horas cada uma, em abril. Isso atrasa o relatório de frota em umas duas semanas; prefere atrasar ele ou outra entrega? O que muda para o cliente são sete minutos a mais nas noites de queda, e essa decisão não é minha nem sua. Podemos levá-la ao diretor até o dia 10?"

**Correção, de 0 a 5.** Traz o número de noites fora da escala (1). Põe um limite com data, sem ameaça (1). Oferece um caminho para a passagem, com as horas dela (1). Diz o que atrasa ou piora (1). Leva a decisão a quem pode tomá-la (1). Pedir desculpas por ter férias custa um ponto.
:::

**Um degrau acima.** Uma principal pergunta, para cada produto, quantas vezes foi chamado alguém que não estava na escala. O diretor, Marcolino, aprovou o banco em quarenta minutos, em uma demonstração às três da tarde, e ninguém falou das três da manhã. Promoveu quem entregou e não perguntou quem ficaria. Na avaliação de Ligiane, escreveu "indispensável", como elogio. Lida de novo, a palavra descreve um risco que ele assumiu em nome dela.

## Escolher o melhor conjunto é um problema difícil, e a sua empresa é pequena o bastante para resolvê-lo
A escolha de tecnologias com ganho repartido tem uma estrutura conhecida: abrir unidades com custo fixo para atender clientes com ganho. É o problema clássico de localização de instalações. Existe uma razão para ninguém achar uma regra curta que sempre acerte.

::: teorema A melhor carteira é difícil no caso geral
Decidir se existe um conjunto $S$ com $V(S) \ge v$ é NP-completo.
:::

::: demonstracao
**Está em NP:** dado $S$, calcular $V(S)$ leva tempo proporcional ao tamanho da tabela.

**É tão difícil quanto cobertura de conjuntos.** Nesse problema, há $n$ elementos, uma família de conjuntos $A_1, \dots, A_q$ e a pergunta é se $k$ deles, com $k \le q$, cobrem todos os elementos. Construa uma candidata $t_i$ para cada conjunto, com $c_{t_i} = 1$. Construa um uso para cada elemento, com $g_{t_i, u} = q + 1$ se $u \in A_i$ e zero se não. Peça $v = n(q+1) - k$.

Se $k$ conjuntos cobrem tudo, escolher as candidatas deles dá $V \ge n(q+1) - k$. No outro sentido, suponha $V(S) \ge n(q+1) - k$. Se algum uso ficasse descoberto, o ganho seria no máximo $(n-1)(q+1)$, e $V(S) \le n(q+1) - (q+1) < n(q+1) - k$, pois $k \le q$. Contradição. Logo tudo está coberto, o ganho é $n(q+1)$ e $|S| \le k$. A construção leva tempo polinomial, e cobertura de conjuntos é NP-completo. $\blacksquare$
:::

Uriel Feige mostrou que nem a aproximação ajuda muito: cobrir com um fator melhor que o logaritmo do número de elementos é inviável, sob uma hipótese padrão da teoria da complexidade [@feige1998].

Agora a parte prática. A dificuldade é do caso geral, que cresce. Com 8 candidatas há 256 conjuntos, e uma planilha examina todos. **O resultado não serve para desistir. Serve para desconfiar da regra de bolso**, como "aprove o que se paga" ou "comece pelo de maior ganho". Elas são atalhos para um problema em que atalho pode errar, e no seu tamanho não é preciso atalho.

## Quanto vale medir antes de escolher
A conta da carteira mostrou que a decisão vira quando a busca do próprio relacional recupera mais de 5.200. Ninguém sabe esse número. Dá para dizer quanto vale descobri-lo, com uma ideia que Ronald Howard formalizou em 1966: o valor de uma informação junta as probabilidades e o efeito da decisão que ela pode mudar [@howard1966].

Suponha que a equipe, antes de testar, acredite em três cenários: 3.000 com 30% de chance, 5.000 com 40% e 7.000 com 30%.

```python rodar
cenarios = [(0.3, 3000), (0.4, 5000), (0.3, 7000)]
indice = 9000 - 4200


def extensao(recupera):
    return recupera - 400


media = sum(p * extensao(r) for p, r in cenarios)
sem_teste = max(indice, media)
com_teste = 0
for p, r in cenarios:
    com_teste += p * max(indice, extensao(r))
print(f"índice {indice}, extensão em média {media:.0f}")
print(f"decidir agora: {sem_teste:.0f} por mês")
print(f"decidir depois do teste: {com_teste:.0f} por mês")
extra = com_teste - sem_teste
print(f"o teste vale até {12 * extra:.0f} por ano")
```

Decidindo agora, o índice ganha por pouco: 4.800 contra 4.600 em média. Fazendo o teste antes, a equipe troca de opção no cenário bom e fica com 5.340 em média. A diferença, 540 por mês, é o máximo que vale pagar pela resposta. Em um ano são 6.480. Uma tarde com cem buscas custa muito menos.

O limite também aparece. Se os três cenários ficassem abaixo de 5.200, o teste valeria **zero**: qualquer resultado levaria ao índice. **Meça o que pode mudar a decisão, e pare de medir o resto.** Boa parte dos testes de desempenho feitos antes de uma escolha não passa nessa régua. Eles comparam duas opções que já se sabe que são rápidas o suficiente, e deixam de fora a hora de restaurar.

## Cópias de segurança de dois bancos não formam uma cópia dos dois
Guy Pardon, Cesare Pautasso e Olaf Zimmermann fizeram em 2018 uma pergunta desconfortável. Copiar um banco é um comando. Como se copia uma aplicação que está em vários? Se cada um é copiado no seu horário, sem parar os outros, o conjunto restaurado pode não corresponder a momento nenhum que tenha existido. Eles formulam a escolha com três letras: cópia, disponibilidade e consistência, das quais só duas convivem [@pardon2018, p. 1]. E catalogam os estragos: referência quebrada, estado órfão e estado que falta [@pardon2018, p. 4-5].

Eles falam de microsserviços, e a parte sobre serviços é de [aula:bancoserv]. O problema já existe com uma aplicação só e dois produtos. Veja o Arquivo, em que cada cópia lembra o mundo até um certo fato.

```python rodar
fatos = [
    ("grava", 1, "carta"),
    ("grava", 2, "ficha"),
    ("apaga", 2, None),
    ("grava", 3, "mapa"),
]


def acervo(ate):
    docs = {}
    for acao, n, tipo in fatos[:ate]:
        if acao == "grava":
            docs[n] = tipo
        else:
            docs.pop(n)
    return docs


def indexar(docs):
    return {tipo: n for n, tipo in docs.items()}


def conferir(nome, docs, indice):
    fantasma = [n for n in indice.values() if n not in docs]
    mudo = [n for n in docs if n not in indice.values()]
    print(f"{nome}: fantasmas {fantasma}, sem busca {mudo}")


conferir("horas diferentes", acervo(4), indexar(acervo(2)))
conferir("índice mais novo", acervo(2), indexar(acervo(4)))
conferir("índice refeito", acervo(2), indexar(acervo(2)))
```

Restaurar o acervo de hoje com o índice de ontem produz as duas falhas de uma vez. Há um fantasma: a ficha apagada volta à busca. E há um mudo: o mapa existe e ninguém o encontra. Restaurar o índice **mais novo** que o acervo não é melhor. A terceira linha não tem defeito, e o motivo é uma propriedade que se escolhe no desenho.

::: teorema Uma fonte, uma cópia
Suponha que todo o conteúdo do banco derivado seja $I = \varphi(A)$, em que $A$ é o estado da fonte e $\varphi$ é uma função fixa. Então, restaurando a fonte para um estado $A'$ que existiu e recalculando $I' = \varphi(A')$, o par $(A', I')$ é igual ao que o sistema teria com a fonte em $A'$ e o derivado em dia.
:::

::: demonstracao
Com a fonte em $A'$ e o derivado em dia, o conteúdo do derivado é $\varphi(A')$, por hipótese. É o que foi recalculado. $\blacksquare$
:::

A prova tem uma linha porque a hipótese faz todo o trabalho. O que a quebra é qualquer coisa que more **só** no derivado: a nota de relevância que a equipe ajustou à mão no índice, a sessão que nunca passou pelo relacional, o apelido que alguém gravou no banco de documentos. No primeiro dado sem outra casa, o derivado virou fonte. Ele passa a precisar de cópia própria, combinada com a outra, e o preço salta de categoria.

```svg alt="O acervo alimenta um índice tracejado, que só deriva, e outro banco que sabe algo sozinho. Uma cópia do acervo serve ao par com o índice; o outro banco precisa de uma segunda cópia, combinada no tempo" legenda="A caixa tracejada pode ser apagada. A vermelha não pode, e por isso traz uma cópia própria e a obrigação de combinar os horários."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><rect x="14" y="54" width="140" height="74" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="84" y="86" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Acervo</text><text x="84" y="106" font-size="15" text-anchor="middle" fill="#a9b7c6">a fonte</text><rect x="246" y="14" width="140" height="62" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><text x="316" y="40" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Índice</text><text x="316" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">só deriva</text><rect x="246" y="118" width="140" height="62" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="316" y="144" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">Outro banco</text><text x="316" y="164" font-size="15" text-anchor="middle" fill="#a9b7c6">sabe algo sozinho</text><path d="M154 80L236 52" stroke="#6aaeff" stroke-width="2.5"/><path d="M246 48l-14 -2 5 13z" fill="#6aaeff"/><path d="M154 104L236 138" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M246 143l-14 1 5 -13z" fill="#a9b7c6"/><path d="M84 128V175" stroke="#34d399" stroke-width="2.5"/><path d="M84 184l-7 -12h14z" fill="#34d399"/><rect x="14" y="184" width="140" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="84" y="207" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Uma cópia</text><text x="84" y="227" font-size="15" text-anchor="middle" fill="#a9b7c6">serve aos dois</text><path d="M316 180V213" stroke="#fb8b8b" stroke-width="2.5"/><path d="M316 222l-7 -12h14z" fill="#fb8b8b"/><rect x="226" y="222" width="164" height="56" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="308" y="245" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">Outra cópia,</text><text x="308" y="265" font-size="15" text-anchor="middle" fill="#a9b7c6">combinada no tempo</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M154 80L240 51"/></circle></svg>
```

Isso dá um critério de compra que não depende de marca. **Um banco a mais que só deriva custa bem menos que um banco a mais que sabe algo sozinho.** Quando puder escolher, faça o segundo produto ser descartável, como a primeira passada fez com o índice. A aula [aula:leituramodelo] trata da atualização contínua e do tempo de refazer.

## O calendário de cada fornecedor passa a mandar no seu
Um produto traz junto uma agenda. As políticas abaixo foram lidas em 29 de dezembro de 2026.

| Produto | Janela de suporte de uma versão principal | O que isso obriga |
|---|---|---|
| PostgreSQL | 5 anos; versão nova por ano; correções ao menos a cada dois meses [@pgversao2026] | Uma troca grande a cada 5 anos, no máximo |
| MongoDB, no serviço dedicado | A 5.0 durou de julho de 2021 a outubro de 2024; a 8.0 vai de outubro de 2024 a outubro de 2029 [@mongociclo2026] | A janela mudou de tamanho entre versões |
| Elasticsearch | O maior prazo entre 30 meses do lançamento e 18 meses da versão seguinte [@elasticciclo2026] | O fim depende da data de uma versão que ainda não saiu |

Em dez anos, uma janela de cinco obriga a pelo menos duas trocas grandes por produto. Três produtos são seis projetos. Cada um tem teste, janela de manutenção e chance de surpresa. E a agenda de um esbarra na do outro, porque a biblioteca que liga os dois também tem versões suportadas.

A licença é outra parte da agenda. O Redis era distribuído sob uma licença permissiva até a versão 7.2. Da 7.4 à 7.8, passou a duas licenças que a própria empresa diz não serem de código aberto. Da 8 em diante, quem usa escolhe entre três, e uma delas é aberta [@redislicenca2026]. Quem tinha Redis em casa precisou parar, ler e decidir, sem ter pedido nada. **Cada produto é também um lugar de onde uma decisão alheia pode chegar.** O que fazer com essa dependência é assunto de [aula:lockin].

# quebre
## Quatro empresas, quatro direções
Relatos de engenharia são escritos por quem ficou, sobre o que deu certo. Lidos em conjunto, ainda ensinam, porque apontam para lados diferentes.

| Quem | De onde para onde | O motivo declarado | O que o relato não mede |
|---|---|---|---|
| Facebook Messenger | HBase para MySQL com motor novo | O armazenamento passou a ser memória flash, e o HBase esgotava o processador antes de usar o espaço [@matsunobu2020, p. 3227] | Quanto custou construir o motor |
| Auth0 | Busca do Elasticsearch para PostgreSQL | Centenas de milhares de campos distintos por cliente; até 10 milhões de gravações por minuto em lote, contra 300 mil, com custo parecido e menos operação [@auth02018] | Se outro desenho de índice resolveria |
| Discord | Cassandra para ScyllaDB | Plantão acionado com frequência e manutenção cara; de 177 para 72 máquinas [@discord2023] | Quanto veio da camada nova que agrupa pedidos |
| 37signals | Fila no Redis para banco relacional | Sete bibliotecas para rodar tarefas; depuração mais fácil com tudo em um lugar [@solidqueue2023] | Efeito de longo prazo; o texto tem semanas de uso |

Três observações que nenhum dos relatos faz.

**Três foram de um especializado para um relacional, e uma foi de um especializado para outro.** O Discord não concluiu que especializado é ruim. Trilhões de mensagens gravadas por canal são o tipo de carga para a qual aquele motor existe. A 37signals tem milhões de tarefas por dia, e um relacional dá conta.

**O equipamento mudou o vencedor.** Em 2010, o HBase era boa escolha para o Messenger porque a carga era de escrita e o disco girava. Anos depois, com memória flash, deixou de ser. A decisão não estava errada: **venceu**. Os autores comentam que a volta da NoSQL para a SQL por desempenho pode surpreender, e que arquitetura, modelagem e a capacidade de ajustar pesaram mais do que o custo de interpretar SQL [@matsunobu2020, p. 3227].

**Existe uma terceira porta entre ficar e trocar.** No banco principal do Facebook, a equipe manteve o MySQL e trocou o **motor** por baixo dele. O motivo foi explícito: reescrever os programas para um banco novo levaria anos [@matsunobu2020, p. 3217]. O espaço caiu de 2.187,4 para 824,4 GB em uma instância, 62% a menos [@matsunobu2020, p. 3227]. A camada de motor mudou, e as de modelo e de produto ficaram. É a versão mais barata de especializar, quando o produto a oferece.

## O nome da garantia não é a garantia
Trocar de produto troca o significado de palavras que parecem iguais. Kyle Kingsbury, que testa bancos com o projeto Jepsen, examinou o MongoDB 4.2.6 em 2020, quando a página do produto anunciava transações completas. Mesmo nos níveis mais fortes de leitura e gravação, ele observou violações da garantia prometida. Os padrões de fábrica permitiam perder gravações, e uma transação podia rebaixar em silêncio o nível de segurança que a pessoa tinha pedido na coleção [@kingsbury2020]. A empresa atribuiu as anomalias a um defeito no mecanismo de repetição e marcou correção para a 4.2.8 [@kingsbury2020]. O teste é de uma versão antiga e não descreve o produto de hoje.

A lição que fica é sobre equipes. Quem passou dez anos em um relacional lê "transação" e supõe o que aprendeu lá. O detalhe que o desmente está na documentação, em uma página que ninguém abriu porque a palavra era conhecida. **Um produto novo pede que se desconfie primeiro dos termos familiares.**

A diferença de sentido chega até a SQL, que todo mundo acha que conhece. Faça quatro perguntas iguais a dois relacionais de verdade.

```python rodar
import sqlite3

import duckdb

perguntas = {
    "7 / 2": "select 7 / 2",
    "'ANA' like 'ana'": "select 'ANA' like 'ana'",
    "nulo na ordem": "select x from t order by x",
    "soma de nada": "select sum(x) from t where x > 9",
}
montar = """create table t(x integer);
insert into t values (1), (null);"""

a = sqlite3.connect(":memory:")
a.executescript(montar)
b = duckdb.connect()
b.execute(montar)
for nome, sql in perguntas.items():
    um = [r[0] for r in a.execute(sql).fetchall()]
    dois = [r[0] for r in b.execute(sql).fetchall()]
    print(f"{nome}: SQLite {um}, DuckDB {dois}")
```

Sete dividido por dois dá 3 em um e 3,5 no outro. Um acha "ANA" quando se procura "ana"; o outro, não. O valor desconhecido aparece primeiro em um e por último no outro. Só a soma de nada concorda. **Nenhum dos dois está com defeito.** Cada um tem a sua regra, e as regras estão documentadas. O defeito nasce quando o mesmo fato mora nos dois e alguém compara as telas. Uma média calculada no banco dos relatórios não bate com a do atendimento, e a equipe passa dias procurando uma perda de dados que não existiu. Gashi e colegas encontraram o problema quando quiseram executar o mesmo roteiro em quatro produtos: até onde a norma é comum, a sintaxe muda, e cada um oferece recursos fora dela [@gashi2007, p. 4].

A suposição errada também pode estar na porta de entrada. Ferrari e colegas examinaram 67.725.641 endereços de internet entre outubro de 2019 e março de 2020 e acharam **12.276** bancos não relacionais mal configurados, acessíveis sem senha. Em 742 sites, quem não tinha se identificado podia gravar [@ferrari2020]. O resumo atribui parte do problema à configuração de fábrica, que não exigia autenticação. A equipe não precisa ser descuidada para cair nisso. Precisa ter trazido, do banco que conhece, a suposição de que senha vem ligada.

## O pedido para apagar precisa achar todas as cópias
A cópia que virou verdade, da primeira passada, tem um lado jurídico. A Lei Geral de Proteção de Dados dá à pessoa o direito de pedir a eliminação dos dados tratados com o seu consentimento, com exceções [@lgpd2018, art. 18, VI]. E obriga quem trata a adotar medidas de segurança desde a concepção do serviço [@lgpd2018, art. 46]. A lei fala de dados. Não faz diferença entre a tabela, o índice, a sessão e a cópia de anteontem.

Cada produto apaga do seu jeito. Um marca a linha e limpa depois. Outro grava um aviso de que aquilo morreu e só libera o espaço na próxima fusão de arquivos. Um índice pode guardar a palavra depois de perder o documento. Com um banco, a pergunta "isso foi apagado?" tem um dono e um procedimento. Com quatro, tem quatro, e a resposta honesta é a do mais lento.

Para um arquivo público, há ainda a obrigação oposta. A Lei 8.159, de 1991, diz que documentos de valor permanente são inalienáveis e imprescritíveis, e prevê responsabilidade penal, civil e administrativa para quem os destruir [@arquivos1991, art. 10 e 25]. O Arquivo de Vila Nova precisa **garantir que apagou** alguns dados e **garantir que não apagou** outros. A separação entre fonte e derivado ajuda nas duas: a guarda permanente mora no acervo, e o resto pode ser destruído e refeito. Qual documento cai em qual regra é pergunta para a pessoa arquivista e para o jurídico.

## Quando ter um banco só é o erro
Até aqui a aula empurrou para poucos produtos. É preciso dizer quando essa direção falha, com o mesmo rigor.

**Quando a diferença passa de dez vezes e a parcela é grande.** O critério de Stonebraker e colegas continua útil. Uma análise que lê 7 colunas de uma tabela com 212 move quase duas ordens de grandeza menos dado em um motor por coluna [@stonebraker2007, p. 3]. Nenhum índice transforma um motor por linha nisso. Forçar o relacional de transações a fazer o trabalho do analítico é economia que se paga todo dia.

**Quando um uso prejudica o outro.** Uma busca pesada e o atendimento no mesmo servidor disputam memória e disco. Aí o ganho de separar é **isolar**, e não acelerar. Uma segunda instalação do mesmo produto pode resolver, sem saber novo. Teste essa saída antes.

**Quando o defeito é do próprio produto.** Há um argumento sério a favor da variedade, vindo da engenharia de confiabilidade. Ilir Gashi, Peter Popov e Lorenzo Strigini reuniram 181 relatos de defeito de quatro bancos SQL e executaram, quando possível, cada roteiro nos quatro. Poucos defeitos atingiam dois produtos, e **nenhum** atingia mais de dois [@gashi2007, p. 2 e 8]. Muitas falhas eram respostas erradas, sem mensagem nenhuma. Um segundo produto, comparando respostas, perceberia. Uma réplica do mesmo produto repetiria o erro com confiança.

::: debate Variedade protege ou expõe?
**Protege**, dizem Gashi e colegas: defeitos raramente coincidem entre produtos. **Expõe**, diz a prática de operação: cada produto é mais uma porta, mais uma agenda e mais um saber que se perde.

Os dois falam de arranjos diferentes. A variedade que protege é **redundante**: dois produtos fazem o mesmo trabalho, e um confere o outro. A persistência poliglota comum é **repartida**: cada produto faz um trabalho, e nenhum confere ninguém. Nela, o sistema tem os defeitos de todos e a proteção de nenhum. Quem cita diversidade para defender cinco bancos, um para cada uso, está usando o argumento do outro arranjo. Os próprios autores ressalvam que a amostra é de defeitos relatados, e não de frequência de falhas, e que o resultado não é prova definitiva [@gashi2007, p. 11]. A distinção entre os dois arranjos é da aula.
:::

## Sair custa, e a maior parte do custo não é copiar dado
Uma proposta de entrada raramente traz o preço da saída. O relato do Guardian permite montar a lista, porque a equipe contou os tropeços [@guardian2018].

- **Uma segunda versão do programa.** O código antigo tinha detalhes do MongoDB até na camada de controle. Foi mais seguro duplicar a interface inteira do que adaptar.
- **Um intermediário temporário** que mandava cada pedido às duas versões e comparava respostas. Ele achou diferenças sutis. Também caiu, mais de uma vez, porque foi feito às pressas para durar pouco.
- **Um roteiro que recomeça de onde parou** e confere item por item. A cópia de mais de 2 milhões de itens levava mais que um dia de trabalho.
- **O resto que ninguém lembrou.** No fim, ao apagar o código antigo, descobriram que os testes de integração ainda usavam a versão velha.

A cópia dos dados foi uma linha da lista. O Facebook descreve algo parecido na saída do HBase: escrita e leitura duplas durante a transição, junto com uma reforma do aplicativo [@matsunobu2020, p. 3227]. As técnicas são de [aula:migrarbanco] e [aula:dualrun]. Para a decisão de entrada, uma regra curta ajuda: **divida o custo estimado de sair pelos anos que você espera ficar e some à conta mensal.** Uma saída de 1.200 horas, com cinco anos de uso, acrescenta 20 horas por mês às 35. O grafo do Arquivo, que perdia por pouco, passa a perder por muito. O índice de busca, que só deriva do acervo, tem saída barata: desliga-se, e a tela volta a buscar do jeito antigo.

É mais um motivo para o segundo produto ser descartável. O que não guarda nada sozinho não precisa ser migrado.

## Alugar com mecânico incluído
"Usamos o serviço gerenciado, então o custo sumiu." Quanto some? A Amazon relatou que, ao tirar a sua área de varejo do Oracle, quase 7.500 bancos e 75 petabytes, a carga administrativa caiu 70% [@awsoracle2019]. O relato é do fornecedor sobre o próprio produto, e compara bancos comerciais antigos com serviços da casa. Tome 70% como o teto de um caso favorável.

Aplique ao Arquivo. Sobrariam 10,5 das 35 horas, ou 1.260 por mês, mais o aluguel. O grafo, que ganha 3.800, passaria a se pagar se o aluguel ficasse abaixo de 2.540. É o primeiro gatilho de revisão que a primeira passada escreveu, agora com número.

O que fica nas 10,5 horas? O que o fornecedor não tem como fazer: modelar, escolher índice, dar e tirar permissão, ler a conta, testar se a restauração traz de volta **o que você precisa**, manter o derivado em dia. O teorema da cobertura continua valendo para essa parte. E o Guardian mostra que o rótulo não garante: a ferramenta de gestão que compraram para ter administração sem trabalho exigiu, ela mesma, atualizações demoradas e conhecimento especializado [@guardian2018].

## Quem paga e não estava na reunião
O ganho de uma tecnologia nova costuma ir para quem a propõe: currículo, curiosidade, um problema bonito. McKinley é direto sobre isso. Se a pergunta "como faríamos sem nada novo?" revelar que o problema é a vontade de usar a tecnologia, pare ali [@mckinley2015]. A vontade é legítima e merece um lugar, como um protótipo com data para acabar. O lugar não é a produção.

O custo vai para quem atende. E, dentro desse grupo, pesa mais em quem tem menos folga: quem entrou depois da pessoa que escolheu, quem cuida de alguém à noite, quem não pode mudar de emprego por causa de uma escala. Uma proposta decente traz, na primeira página, **o nome de quem vai operar e a assinatura dessa pessoa**. Se quem assina é só quem vai programar, a conta está incompleta.

# agora
## Uma folha para o pedido de banco novo
Antes dos exercícios, a ferramenta. É uma página, preenchida por quem propõe e lida por quem opera. Cada linha vem de uma parte da aula. O exemplo é o do Arquivo.

| Pergunta | Resposta do Arquivo para o índice de busca |
|---|---|
| Que uso, e que parcela da espera ele é? | Achar documentos pelo texto; 60% das 400 horas mensais |
| O que o produto atual faz nesse uso? | Acha 41 de 100 buscas reais |
| E com a extensão que já existe? | Acha 58 de 100 |
| E com o produto novo? | Acha 87 de 100 |
| O dado novo existe em outro lugar? | Sim. O índice só deriva do acervo |
| Quanto tempo leva para refazer do zero? | 3 horas, medidas com o acervo inteiro |
| Pode ficar fora até as oito da manhã? | Sim |
| Quem vai operar, por nome, e aceitou? | As duas pessoas da equipe |
| Quem restaura, e quando ensaiou? | As duas; ensaio marcado para março |
| O que desligamos ou deixamos de fazer? | A planilha paralela de assuntos |
| Que número nos faria desistir em um ano? | Menos de 75 em 100 buscas, ou mais de 50 horas por mês |

Os valores são inventados. Duas linhas costumam vir em branco: a penúltima e a última. A penúltima pede uma troca, porque produtos se somam sozinhos e não se retiram sozinhos. A última escreve hoje a condição de saída, enquanto ninguém precisa defender o que escolheu. McKinley pede algo parecido quando a novidade substitui uma peça: compromisso e prazo para migrar o que era antigo [@mckinley2015].

Para o passo seguinte, o desenho dos dados em mais de um modelo, a dissertação de Cristofer Zdepski, na Universidade Tecnológica Federal do Paraná, propõe um método com subetapas que vai do projeto conceitual ao lógico, combinando relacional e modelos orientados a agregados. O ponto de partida dela foi a falta de método consolidado para isso [@zdepski2019].

## Exercícios
::: exercicio 1. Em que camada está a mudança?
Classifique cada mudança como de modelo, motor, produto ou instalação, e diga se ela cria um saber novo para quem opera: (a) guardar o endereço como documento em uma coluna do relacional; (b) uma segunda cópia do mesmo produto para os relatórios; (c) trocar a árvore B por arquivos que se fundem, dentro do mesmo produto; (d) mover as sessões para um banco de chave e valor.
:::
::: solucao
(a) **Modelo.** Muda a forma do dado e a maneira de consultar. A operação é a mesma. (b) **Instalação.** Nenhum produto novo; há mais uma máquina e um atraso para vigiar. (c) **Motor.** Os programas não mudam. Quem opera aprende sinais novos, como a fila de fusão de arquivos. É um saber intermediário. (d) **Produto**, e com ele instalação e quase sempre modelo. É a única que inaugura as 35 horas inteiras.
:::

::: exercicio 2. A parcela
A abertura do site leva 1.200 ms, dos quais 90 são a leitura da sessão. Um banco de chave e valor leria em 3 ms. Quanto a pessoa ganha, em milissegundos e em porcentagem? Que outra peça você olharia primeiro?
:::
::: solucao
Ganha $90 - 3 = 87$ ms. A nova espera é 1.113 ms, uma queda de $87/1{.}200 = 7{,}25\%$. O teto, com leitura instantânea, seria 7,5%. Os outros 1.110 ms valem a investigação. Antes de trocar de produto, veja também por que uma leitura por chave leva 90 ms no banco atual. Falta de índice é uma causa comum, e o conserto dela não acrescenta nada à garagem.
:::

::: exercicio 3. A escala
Uma equipe tem seis pessoas, com duas de plantão por vez, e três produtos. (a) Quantas pessoas precisam saber cada um? (b) Quantas formações ao todo? (c) A empresa aceita no máximo duas formações por pessoa. Quantos produtos cabem? (d) O que muda com três pessoas por turno?
:::
::: solucao
(a) $6 - 2 + 1 = 5$. (b) $3 \times 5 = 15$. (c) Há $6 \times 2 = 12$ vagas de formação, e cada produto usa 5. Cabem 2, com 2 vagas sobrando. (d) A cobertura cai para 4 por produto, e $12 / 4 = 3$ produtos cabem. O preço é cada pessoa ficar de plantão metade do tempo em vez de um terço. A vaga a mais foi paga com sono.
:::

::: exercicio 4. A carteira
Três usos: relatório, busca e mapa. Quatro candidatas, com ganhos mensais nessa ordem e custo: P (6.000, 0, 0; custo 4.000), Q (0, 5.000, 0; custo 4.500), R (5.000, 4.000, 0; custo 5.000), S (0, 0, 3.900; custo 4.000). (a) Quais passam na decisão isolada? (b) Qual é o melhor conjunto? (c) Quanto se perde seguindo a decisão isolada?
:::
::: solucao
(a) P ganha 2.000 líquidos, Q ganha 500, R ganha $9{.}000 - 5{.}000 = 4{.}000$ e S perde 100. Passam P, Q e R.

(b) Teste os conjuntos. {R} vale 4.000. {P, Q} vale $11{.}000 - 8{.}500 = 2{.}500$. {P, R} vale $6{.}000 + 4{.}000 - 9{.}000 = 1{.}000$. {Q, R} vale $5{.}000 + 5{.}000 - 9{.}500 = 500$. Acrescentar S tira 100 de qualquer um. O melhor é **{R}**, com 4.000.

(c) {P, Q, R} vale $11{.}000 - 13{.}500 = -2{.}500$. Aprovar tudo o que se paga dá prejuízo, e a distância até o melhor conjunto é de 6.500 por mês. R não é a melhor em nenhum uso. É a segunda em dois, e ganha por isso.
:::

::: exercicio 5. Fonte ou derivado?
Para cada dado, diga se o segundo banco continua descartável: (a) índice de busca alimentado pelo acervo; (b) o mesmo índice, com uma lista de sinônimos que a pessoa bibliotecária edita na tela dele; (c) contagem de acessos por documento, gravada só no banco de chave e valor; (d) cópia por coluna do acervo, refeita toda noite.
:::
::: solucao
(a) Sim. (b) Não mais. A lista de sinônimos mora só ali. O conserto é guardá-la no acervo e carregá-la no índice, e tudo volta a ser função da fonte. (c) Não. Ele virou fonte da contagem. Pergunte se perder a contagem importa: se não, é descartável por escolha, e isso precisa estar escrito. (d) Sim, com até um dia de atraso.
:::

::: exercicio 6. Uma prova curta
Mostre que, se cada candidata pode atender a vários usos com ganho repartido, a decisão isolada pode errar **só** aprovando demais, e nunca reprovando alguém que o melhor conjunto usa. Ou dê um contraexemplo.
:::
::: solucao
**É verdade.** Seja $S^*$ um melhor conjunto e $t \in S^*$. Tirar $t$ não pode aumentar o valor, então $V(S^*) - V(S^* \setminus \{t\}) \ge 0$. Essa diferença é $\sum_u \big( \max_{S^*} g_{\cdot,u} - \max_{S^* \setminus \{t\}} g_{\cdot,u} \big) - c_t$. Em cada uso, o que $t$ acrescenta ao máximo de um grupo não passa de $g_{t,u}$. Logo $\sum_u g_{t,u} - c_t \ge 0$: isolada, $t$ não dá prejuízo. Só fica de fora na decisão isolada quem empata, com saldo zero.

A consequência prática é boa. **A triagem um a um é um filtro válido**, desde que a conta some **todos** os usos da candidata. Quem ela reprova pode ser esquecido. Quem ela aprova ainda precisa disputar lugar no conjunto. O banco de documentos do Arquivo só passou porque a conta somou dois pedidos que chegaram separados.
:::

## Um caso de qualificação
::: exercicio 7. A cooperativa de crédito
A Cooperativa Serra Clara, fictícia, tem 40 mil associados, seis pessoas de engenharia e um relacional. Uma arquiteta propõe três produtos: um banco de grafos para achar fraude em rede de contas, um de chave e valor para a sessão do aplicativo e um colunar para relatórios.

Os dados disponíveis se contradizem:
- A fraude em rede custou 380 mil no ano passado. A área de risco diz que metade seria evitada com a consulta de vizinhança. A consulta equivalente no relacional leva 40 segundos, e o bloqueio precisa decidir em 2.
- Um consultor do fornecedor do grafo mostrou a consulta em 15 ms, em um teste dele, com dados dele.
- A sessão usa 4% da capacidade do banco. O time do aplicativo diz que ela "vai ser um problema".
- Os relatórios do fim do mês deixam o aplicativo lento por três horas.
- Quatro das seis pessoas já fazem plantão, uma por vez. Duas avisaram que não aceitam mais.
- A diretoria quer decidir hoje.

Escreva a recomendação em uma página.
:::
::: solucao
Não há resposta única. Uma boa resposta percorre estes pontos.

**Relatórios.** O dano é real e mensal. É conflito entre usos, e a primeira saída é separar **instalação**: uma réplica do mesmo produto para os relatórios. Nenhum saber novo, e dá para testar em dias. O colunar só volta à mesa se a réplica não bastar.

**Sessão.** 4% da capacidade não é problema medido. A resposta é um gatilho: rever se passar de 20%, ou se a leitura da sessão passar de certo tempo. Recusar com número é diferente de recusar.

**Fraude.** Aqui o ganho pode ser grande: metade de 380 mil é 190 mil por ano, quase 16 mil por mês. O "metade" é estimativa de uma área interessada, e um terço ainda daria mais de 10 mil. Os 15 ms do consultor valem como possibilidade. O caminho é um ensaio com prazo: um mês, dados da cooperativa anonimizados, três concorrentes (a consulta atual com índice refeito, a mesma consulta com profundidade limitada, o grafo) e a pergunta certa, "decide em 2 segundos com quantos acertos?". A vizinhança parte de **uma** conta, e é nessa forma de pergunta que o grafo tende a ganhar.

**Plantão.** Com uma pessoa por vez, todas da escala precisam saber cada produto. O bloqueio de fraude funciona de madrugada. Se o grafo entrar no caminho do bloqueio, a queda dele precisa de uma regra: liberar, segurar ou limitar o valor. Quem decide isso é o negócio, por escrito.

**Hoje.** Dá para decidir hoje a réplica, o gatilho da sessão e o ensaio. Decidir hoje a compra do grafo seria trocar um mês de ensaio por anos de operação.

**Critérios de correção.** Vale mais: separar as quatro camadas (2 pontos); tratar cada pedido com a sua evidência, sem aprovar ou recusar em bloco (2); usar a parcela ou o ganho líquido com conta refeita (2); incluir quem opera, com a escala (2); escrever gatilho e saída (1); dizer o que não se sabe (1). Perde pontos quem recomenda o grafo pelo teste do fornecedor e quem o recusa por princípio.
:::

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** Quantas horas por mês custa cada produto de dados na sua organização, e quem as gasta?

**Método.** Liste os produtos em produção que guardam dado. Durante oito semanas, peça a quem opera que marque, em blocos de meia hora, o produto e a atividade: cópia, atualização, permissão, incidente, sincronização, dúvida. No fim, entreviste cada pessoa por vinte minutos com uma pergunta só: "o que você evitou fazer porque não sabia?".

**Dado.** Horas por produto e por pessoa, e a lista do que foi evitado.

**O que o resultado permite.** Trocar as 35 horas inventadas por números seus, e ver se a prática está concentrada em uma pessoa.

**Ameaças à validade.** Oito semanas podem não pegar nenhuma atualização grande. Marcar horas muda o comportamento. E ninguém deve ser avaliado por esse registro: se virar cobrança, os números param de ser verdadeiros. Combine isso antes, por escrito.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Em que se apoia |
|---|---|
| O ganho não passa da parcela que a consulta ocupa | Provado nesta aula |
| Com uma pessoa de plantão por vez, todas da escala precisam saber cada produto | Provado nesta aula |
| Aprovar um a um pode dar prejuízo, e o que a triagem reprova pode ser esquecido | Provado nesta aula |
| Cerca de metade dos projetos abertos estudados mistura tipos de banco | Duas contagens independentes, com heurísticas [@andre2025; @paiva2026] |
| O desempenho entre grafo e relacional depende da forma da consulta | Experimentos, um deles ainda sem revisão publicada [@pacaci2017; @liu2026] |
| A operação custa mais a quem opera do que a proposta admite | Relatos de empresas, sem comparação controlada |
| Um produto a mais que só deriva custa bem menos que um que guarda algo sozinho | Argumento da aula |

## O debate de hoje: juntar tudo em um produto ou aprender a conviver
**Uma casa, vários modelos.** Jiaheng Lu e Irena Holubová revisaram em 2019 os bancos **multimodelo**, que oferecem documento, grafo e tabela em uma plataforma só [@lu2019]. É a promessa de ter os modelos sem os produtos. Stonebraker e Pavlo acham que os relacionais já estão fazendo isso [@stonebraker2024, p. 7].

**Várias casas, uma porta.** Vijay Gadepally e colegas propuseram o contrário: aceitar motores distintos e construir por cima uma camada que os consulta juntos, o **polystore**. O projeto deles foi montado sobre dados de terapia intensiva, com tabela, texto e sinais do corpo ao longo do tempo [@gadepally2016]. Entre os autores está o mesmo Stonebraker, que em 2007 tinha chamado a tradução entre sistemas de garantia de emprego para cientistas da computação, por ser um problema semântico que resistia havia uns trinta anos [@stonebraker2007, p. 11].

**Quem tem razão?** Depende de onde mora o seu custo. Se ele está na operação, a casa única ganha, desde que o modelo secundário seja bom o suficiente para o uso. Se está em cargas com exigências opostas e volume enorme, a convivência ganha. A maioria das organizações com que esta aula conversa tem o primeiro problema. Essa última frase é opinião.

A busca por semelhança com vetores, usada em aplicações de inteligência artificial, mostra o debate em tempo real. Zhang, Liu e Wang compararam um banco relacional estendido com um especialista em vetores. O estendido foi mais lento, como se esperava. A pergunta deles foi por quê: limite de fundo ou questão de implementação? Analisando o código, apontam causas e caminhos para aproximar os dois [@zhang2024]. Stonebraker e Pavlo observam que vários relacionais ganharam índices de vetor em menos de um ano, porque um índice é um recurso, e não uma arquitetura nova [@stonebraker2024, p. 6]. A escolha de um banco de vetores é de [aula:vetorbanco].

## Problemas em aberto
::: aberto Quanto custa, medido, cada produto a mais
As pesquisas contam **quais** bancos aparecem, e não quanto trabalho dão. André e colegas pedem estudos que confirmem o uso real dos bancos declarados [@andre2025, p. 12]. **Pergunta:** como as horas de operação crescem com o número de produtos, em linha reta ou mais depressa? **Método:** registro de horas em muitas equipes, com o número de produtos mudando no tempo dentro da mesma equipe. **Ameaça:** equipes com mais produtos também têm mais sistemas e mais gente.
:::
::: aberto Escolher o plano certo quando tabela e grafo se misturam
Liu e colegas listam como aberta a otimização conjunta das consultas que combinam os dois modelos, e a manutenção de consistência entre registros, estrutura do grafo e índices sem perder velocidade [@liu2026, p. 12]. **Por que importa aqui:** se for resolvido dentro do relacional, um dos melhores argumentos para um produto separado encolhe.
:::
::: aberto Quanto tempo dura o ganho
O caso do Messenger sugere que a vantagem de um motor vence quando o equipamento muda. **Pergunta:** qual é a vida média da razão que justificou um banco? **Método:** reler registros de decisão antigos e perguntar se o motivo ainda vale. **Ameaça:** só há registro onde alguém escreveu, e quem escreve decide melhor.
:::

Não encontramos nesta busca um estudo que acompanhe a mesma organização antes e depois de adotar um segundo produto, com horas medidas. A ausência na busca não prova que não exista.

## O que levar para a segunda-feira
1. Liste os **produtos** que guardam dado hoje. Ao lado de cada um, escreva quem sabe restaurá-lo. Um nome só é um alerta. Nenhum nome é uma tarefa para esta semana.
2. Para cada um, responda: ele deriva de outro ou sabe algo sozinho?
3. No próximo pedido, faça três perguntas antes de falar de produto. Qual parcela da espera é o banco? O que o atual faz, com índice e extensão? Pode ficar fora até de manhã?
4. Peça que a proposta venha assinada por quem vai operar.
5. Escreva a condição de saída no mesmo dia da entrada.
6. Marque o ensaio de restauração com a pessoa que nunca restaurou.

## O que faria esta aula mudar de opinião
Um estudo com horas medidas em várias empresas, mostrando que o quarto produto custa quase nada para quem já tem três, derrubaria o peso que a operação tem aqui. Automação que restaure, atualize e explique qualquer banco com a mesma interface teria o mesmo efeito, se fosse testada às três da manhã por quem não a construiu. No sentido oposto, se os relacionais absorverem grafo, texto e vetor com qualidade parecida, a pergunta desta aula fica rara, e o caso para um segundo produto passa a ser o isolamento, e não o modelo.

Enquanto nada disso chega, vale a regra da garagem, um pouco melhorada. Antes de comprar o terceiro veículo, veja se a estrada pede mesmo outro. Pergunte a quem conserta. E prefira o que pode quebrar sem levar a colheita junto.
