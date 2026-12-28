# ideia
## "De quem é?" junta três perguntas, e elas dão respostas diferentes
Em uma reunião de custos, a pergunta parece uma só. Repare no que acontece com quatro gastos comuns da rede Sabiá. Os casos são inventados.

| Gasto | Quem causou? | Quem controla? | Quem se beneficia? |
|---|---|---|---|
| máquina da agenda, ligada dia e noite | agenda | agenda | pacientes e recepção |
| cópia de segurança dos prontuários, guardada por anos | uma obrigação da rede | plataforma, que escolhe onde guardar | toda a rede |
| tráfego de saída das imagens de exame | médicos que abrem as imagens fora da rede | exames, que decide o tamanho do arquivo | o consultório do médico |
| teste esquecido, criado em um plantão | uma pessoa, em março | quem tiver a senha | ninguém |

Na primeira linha as três respostas quase coincidem. É por isso que a alocação parece uma tarefa de cadastro. Nas outras três elas se separam, e a mesma cobrança muda de dono conforme a pergunta que alguém tinha na cabeça.

A norma brasileira de custos no setor público dá nome a essa diferença. Ela chama de **custo controlável** aquele sobre cujo consumo o gestor exerce influência, e de não controlável o que não pode ser atribuído a um gestor daquele nível [@nbctsp34]. A FinOps Foundation fala em dividir a fatura entre os *responsáveis* por cada parte [@fofalocacao], sem dizer se responsável é quem causou, quem controla ou quem ganhou com aquilo.

::: definicao Alocação, para esta aula
Uma regra $a$ que leva cada cobrança $i$, de valor $v_i$, a exatamente um destino: um dono da lista $D$ ou o destino especial $\bot$, que se lê "sem dono". A regra é boa quando tem quatro propriedades:
1. **Fecha.** A soma dos destinos, com o "sem dono" incluído, é igual ao total cobrado.
2. **Repete.** Os mesmos dados e a mesma versão da regra dão o mesmo resultado para qualquer pessoa.
3. **Explica.** Cada linha diz por qual regra foi decidida.
4. **Declara a pergunta.** O relatório diz se dono quer dizer causa, controle ou benefício.
:::

A definição é da aula. A quarta propriedade é a que mais falta nos relatórios. Sem ela, duas pessoas discutem um número quando discordam de uma palavra.

Para FinOps, a pergunta mais útil costuma ser a do **controle**: quem consegue mudar este gasto amanhã? É ela que esta aula usa quando não diz outra coisa. Para formar preço, a pergunta é a da causa. Para dividir um custo que serve a todos, é a do benefício, e essa conversa está em [aula:showback].

## Direto e indireto descrevem a medição, e não a coisa
Um **custo direto** é identificado e atribuído de modo objetivo a um objeto de custo. Um **custo indireto** não pode ser, e precisa de um critério para chegar lá. **Objeto de custo** é aquilo cujo custo se quer saber: um sistema, um exame, um paciente, uma área [@nbctsp34].

A consequência passa despercebida. A mesma cobrança muda de natureza quando muda o objeto. Os 500 da conta da agenda são diretos se o objeto é o sistema de agenda. Se o objeto é cada consulta marcada, eles viram indiretos: nenhuma linha da fatura diz quanto custou marcar a consulta da Dona Celeste. A norma diz isso ao registrar que a escolha dos objetos afeta como os custos são atribuídos, e que as classificações dependem também do custo de coletar o dado [@nbctsp34].

Daí sai uma regra de projeto. **Antes de criar etiquetas, escreva a lista de objetos que alguém vai de fato consultar.** Cada objeto novo transforma uma parte do que era direto em algo que exige medição. Pedir custo por sistema, por ambiente, por projeto e por cliente ao mesmo tempo é pedir quatro medições, e a quarta raramente tem quem a leia.

```svg alt="Uma cobrança de 500 da conta da agenda. Uma seta cheia vai para o objeto sistema de agenda, direto. Uma seta tracejada passa por uma régua e chega ao objeto uma consulta, indireto" legenda="A cobrança é a mesma. Siga as duas setas. O que muda de um lado para o outro é a pergunta: para o sistema, a conta responde; para uma consulta, é preciso uma medida no caminho."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="16" y="98" width="112" height="70" rx="10" fill="#3b3413" stroke="#facc15" stroke-width="2.5"/><text x="72" y="128" font-size="20" text-anchor="middle" fill="#facc15" font-weight="700">500</text><text x="72" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">conta agenda</text><rect x="260" y="24" width="126" height="64" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="323" y="51" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">o sistema</text><text x="323" y="74" font-size="15" text-anchor="middle" fill="#34d399">custo direto</text><rect x="260" y="180" width="126" height="64" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><text x="323" y="207" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">uma consulta</text><text x="323" y="230" font-size="15" text-anchor="middle" fill="#6aaeff">custo indireto</text><path d="M128 118L252 62" stroke="#34d399" stroke-width="3" fill="none"/><path d="M247 57l12 2-7 10z" fill="#34d399"/><path d="M128 148L252 206" stroke="#6aaeff" stroke-width="3" fill="none" stroke-dasharray="7 5"/><path d="M252 199l8 11-13 1z" fill="#6aaeff"/><rect x="150" y="160" width="88" height="28" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="194" y="180" font-size="15" text-anchor="middle" fill="#e6edf3">medida?</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M128 118L252 62"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M128 148L252 206"/></circle></svg>
```

## A ordem das regras já estava escrita em uma norma contábil
A aula propõe conta primeiro, etiqueta depois e sobra com nome. A NBC TSP 34, aprovada pelo Conselho Federal de Contabilidade em 2021, manda atribuir custos em uma ordem de prioridade muito parecida, sempre que for possível e economicamente viável. Está no item 54. Ponha as duas lado a lado:

| Prioridade na norma | O equivalente na nuvem | O que sustenta a resposta |
|---|---|---|
| apropriar os custos diretos | conta própria do sistema | uma fronteira que não depende de memória |
| idem | etiqueta válida em recurso de um dono só | alguém escreveu, e a lista conferiu |
| alocar indiretos por direcionador, que é um indicador com relação de causa e efeito | horas, leituras ou gigabytes medidos por consumidor | uma medida de uso |
| alocar o que resta por uma base de rateio razoável e consistente | proporção combinada | um acordo |
| dispensar a alocação quando ela for arbitrária e não informar | linha "sem dono" ou orçamento central | a honestidade de parar |

A coluna do meio é leitura desta aula: a norma fala de órgãos públicos, e não de nuvem. A última linha merece atenção. O item 57 diz que a alocação de custos indiretos **deve ser dispensada** quando for arbitrária e o resultado não atender às qualidades exigidas da informação [@nbctsp34]. Uma norma contábil manda parar de dividir. Quem ouve que "cem por cento alocado" é a meta natural de qualquer empresa organizada pode mostrar esse item.

A norma traz outra distinção que FinOps costuma perder. O item 22 separa **custo** de **perda**, que é o consumo anormal e imprevisível, e deixa a perda fora dos objetos de custo. O teste esquecido em março está mais perto de perda do que de custo da agenda ou dos exames. Empurrá-lo para um dos dois encarece um serviço que não consumiu nada.

Ela vale para entidades do setor público desde 1º de janeiro de 2024. Em uma empresa, serve como referência de método, e não como obrigação. A leitura foi feita em 28 de dezembro de 2026, no texto publicado pelo Tesouro Nacional; confira se houve revisão antes de usá-la em um órgão.

## Um engenheiro de 1910 brigou com a média antes de você
Dar um lugar próprio a cada custo é uma ideia que tem mais de um século. Alexander Hamilton Church publicou em 1910 um livro contra o hábito de juntar todas as despesas gerais de uma fábrica em um bolo e espalhá-las como percentual sobre os salários [@church1910].

O argumento dele começa com um artesão sozinho. Enquanto paga aluguel da oficina e compra força motriz de uma companhia, ele conhece três custos separados: tempo, aluguel e força. Um dia ele instala um motor próprio. Passa a comprar gás, óleo e consertos. O costume manda somar tudo e dividir pelos salários. Church propõe outra coisa: que o artesão se trate como duas pessoas, a que produz e a que fornece força, e que a primeira continue comprando da segunda por unidade usada [@church1910, p. 25-27]. O custo volta a ser comparável com o de antes.

É o que se faz quando uma empresa cria uma plataforma interna. A equipe que mantém o banco de dados passa a ser a companhia de força. Os sistemas compram dela por consulta, e param de receber "8% do total de infraestrutura".

Church levou a ideia à fábrica inteira, dividida em **centros de produção**: uma máquina, uma bancada, um pedaço de chão. Cada um tinha a sua taxa. Ele percebeu também o que sobrava. Quando uma máquina fica parada, o custo dela não pertence a trabalho nenhum. Ele mandava esse valor para uma **taxa suplementar**, lida à parte, e escreveu que uma taxa alta representa oportunidade desperdiçada, um sinal de perigo [@church1910, p. 185]. Distribuí-la por trabalho seria possível, dizia ele, e não serviria para nada [@church1910, p. 154].

| Fábrica de Church, 1910 | Nuvem, hoje |
|---|---|
| bolo de despesas gerais sobre salários | total da fatura sobre número de pessoas ou receita |
| centro de produção com taxa própria | conta ou serviço com custo próprio |
| força motriz fornecida por uma parte da fábrica à outra | plataforma interna que mede o consumo |
| taxa suplementar das máquinas paradas | linhas "sem dono" e "ocioso" |

A linha "sem dono" de Marta é uma prima da taxa suplementar. As duas são medidas de um problema, e as duas perdem a função quando alguém as espalha.

E por que a ideia não venceu na época? Uma dissertação da UFSC conta, com apoio em Johnson e Kaplan, que os sistemas capazes de seguir custos por linha de produto, como o de Church, desapareceram depois de 1910, porque apurar os recursos de cada produto em fábricas complexas era caro demais para a tecnologia disponível [@gasparetto1999, p. 11]. O custeio por atividades dos anos 1980 retomou o fio quando o computador barateou a conta. A nuvem barateou mais uma vez: a fatura já vem com milhões de linhas. **O gargalo saiu do cálculo e foi para o acordo sobre nomes.**

## Vizinhos com quem a alocação se confunde
**Mostrar e cobrar.** Alocar diz de quem é. Mostrar ([aula:showback]) leva o número à pessoa. Cobrar move dinheiro entre orçamentos. Dá para alocar bem e não cobrar ninguém.

**Custo por unidade.** Alocar chega ao sistema ou ao time. Dividir pelo número de consultas marcadas é o passo seguinte, em [aula:unitario].

**Formato dos dados.** Um formato comum de fatura põe as etiquetas na mesma coluna para todos os fornecedores. Ele não inventa a etiqueta que falta. Está em [aula:focus].

**Inventário.** Saber que uma máquina existe, quem a corrige e quando ela sai de linha serve à segurança e à operação. O dono do inventário e o dono do custo costumam ser o mesmo, e vale guardar um cadastro só. Quando divergem, a divergência é informação.

**Responsabilidade por dados.** Quem responde pela definição de "paciente ativo" pode não ser quem paga pelo banco em que ela mora. Esse papel está em [aula:donos].

# imagine
## Onde a geladeira ajuda
A prateleira própria acerta no principal: a melhor etiqueta é a que ninguém precisa escrever. O lugar já responde. É a diferença entre um dono **por posição** e um dono **por declaração**.

Ela acerta também na hora em que o problema aparece. Ninguém discute o pote sem nome no dia em que ele entra. A discussão vem na sexta, com o cheiro. Um recurso sem etiqueta também só incomoda no fechamento do mês, quando quem o criou já esqueceu.

## O que ela esconde
**O pote cobra aluguel.** Comida esquecida ocupa espaço e para por aí. Um recurso esquecido custa todo dia, e o valor cresce em silêncio.

**A geladeira tem uma porta.** Todos passam por ela e veem os potes. Na nuvem, recursos nascem por programas, de madrugada, em regiões que ninguém abriu.

**Pote não muda de dono.** Sistemas mudam. A agenda pode passar de um time a outro no dia 16, e o mês fica com dois donos. A parte "Linha a linha" trata disso.

**Nenhum morador é avaliado pelo que guarda.** Em uma empresa, o nome escrito no recurso pode virar argumento contra uma pessoa. Por isso o rótulo leva o nome de um time.

# preveja
## Quem chuta 42% está contando etiquetas
A resposta 42% vem de olhar só para a coluna da etiqueta: 300 mais 120, em 1.000. Quem chega a ela supôs que rótulo e dono são a mesma coisa. Quem responde 92% corrigiu "Exame" de cabeça. São os dois erros de previsão mais comuns nesse assunto, e apontam para lados opostos: um ignora o que a conta já sabe, o outro acrescenta o que ninguém confirmou.

O segundo é mais perigoso, porque parece competência.

## Cobertura e acerto são duas medidas, e só uma aparece no painel
A cobertura responde "quanto do gasto tem dono". Ela não responde "quanto tem o dono certo". Chame de $c$ a cobertura e de $e$ a parte do gasto coberto que foi para o dono errado. O que está de fato certo é

$$ s = c\,(1 - e) $$

Compare duas empresas inventadas:

| | Cobertura $c$ | Erro no coberto $e$ | Certo de verdade $s$ |
|---|---|---|---|
| Empresa A, que aceita qualquer nome | 95% | 15% | 80,75% |
| Empresa B, com lista fechada | 85% | 2% | 83,3% |

A empresa A mostra um painel melhor e sabe menos. O problema é que $c$ sai do sistema sozinho e $e$ exige conferir. O que não se mede costuma ser tratado como zero.

Dá para medir $e$ sem conferir tudo. Sorteie cobranças com probabilidade proporcional ao valor, e pergunte a quem opera cada uma: "isto é seu?". Cada real tem a mesma chance de ser sorteado, então a fração de respostas "não" estima a fração do *dinheiro* mal atribuído, e não a fração das linhas.

::: demonstracao Por que o sorteio pelo valor mede dinheiro
Seja $V$ o total coberto e $w_i = 1$ se a cobrança $i$ está com o dono errado, 0 se não está. Sorteando a cobrança $i$ com probabilidade $v_i/V$, a chance de sair uma errada é $\sum_i (v_i/V)\,w_i$, que é a definição de $e$. A média das respostas de sorteios independentes tem, portanto, valor esperado $e$.
:::

E quantas perguntas são necessárias? Se 60 sorteios não encontram erro nenhum, ainda é possível, com 95% de confiança, que o erro chegue a perto de 5%. A conta é $1 - 0{,}05^{1/60} = 4{,}9\%$. Uma tarde de conversa por trimestre dá um limite que o painel nunca dará.

## Duas pessoas raramente escolhem a mesma palavra
Por que "exames", "Exame" e "exame" aparecem no mesmo mês? A explicação de costume é falta de cuidado. Há um resultado antigo que aponta para outro lugar.

Em 1987, Furnas e colegas pediram a pessoas que dessem nomes espontâneos a objetos em cinco áreas ligadas a computadores. Em todos os casos, a chance de duas pessoas preferirem o mesmo termo ficou **abaixo de 20%**. As simulações deles mostraram que adotar a palavra preferida de um projetista leva a taxas de falha de 80% a 90% em muitas situações comuns [@furnas1987].

Faça a conta para cinco times. Eles formam dez pares. Com 20% de chance por par, espere no máximo dois pares de acordo. A divergência é o comportamento normal de quem nomeia sozinho. Pedir "mais atenção" não muda esse número.

O estudo propõe como saída aceitar muitos apelidos para cada coisa. A tabela de apelidos da parte "Quebre de propósito" é isso. Só que o contexto muda uma peça. Furnas queria que a pessoa *encontrasse* um comando, e um apelido errado custava uma tentativa. Aqui um apelido errado cobra 120 da área errada. Por isso a tabela aceita apelidos **confirmados**, e a lista de nomes oficiais continua fechada.

Golder e Huberman, dos laboratórios da HP, estudaram etiquetas livres em um site de favoritos e listaram três dificuldades: a palavra com vários sentidos, os vários nomes para o mesmo sentido, e o nível de detalhe, em que uma pessoa escreve "gato" e outra, "siamês" [@golder2005, p. 2-3]. As três aparecem na fatura:

| Dificuldade | Na rede Sabiá | O que resolve |
|---|---|---|
| vários sentidos | "portal": o do paciente ou o do médico? | nome com um significado na lista, por escrito |
| vários nomes | exames, Exame, laboratório | tabela de apelidos confirmados |
| nível de detalhe | "exames" e "exames-raio-x" | uma chave por nível: área em uma, serviço em outra |

A terceira é a menos percebida. Quem mistura níveis na mesma etiqueta produz totais que não somam, porque parte de "exames" está escondida em "exames-raio-x".

O mesmo estudo traz um resultado a favor das etiquetas livres. Em cada endereço marcado, as proporções entre as palavras se estabilizavam com o tempo [@golder2005, p. 1]. Ou seja, a multidão converge para uma *mistura* estável. Para achar um favorito, uma mistura serve. Para fechar uma conta, é preciso um valor só.

## Erros de previsão que se repetem
**Achar que a sobra é pequena porque são poucos recursos.** O desafio desta aula mostra 10% dos recursos com 70% do dinheiro.

**Achar que a sobra se parece com o resto.** É a suposição escondida em todo rateio, e a parte "Linha a linha" calcula o preço dela.

**Achar que etiquetar é um projeto.** Projetos acabam. Times mudam de nome e sistemas trocam de mãos. Se 2% dos rótulos corretos ficam errados por mês, um número inventado, um ano depois sobram $0{,}98^{12} = 78\%$.

# rodar
## A regra inteira cabe em uma consulta, e a consulta é a ata da reunião
A reunião decidiu quatro cobranças em voz alta. No mês seguinte serão quarenta mil. A regra precisa ser escrita de um jeito que a máquina repita e que Marta consiga ler. Abaixo está o caso com duas linhas a mais: um teste de exames que rodou *dentro* da conta da agenda, por 60, e um relatório da agenda que rodou na conta comum, por 140. Tudo é inventado.

O programa está em SQL, a linguagem de consulta a tabelas. Se você nunca a leu, olhe para uma linha só: a que tem `coalesce`. Ela quer dizer "pegue o primeiro valor que existir, nesta ordem".

```sql rodar
CREATE TABLE cobrancas (id INT, conta TEXT, etiqueta TEXT, valor INT);
INSERT INTO cobrancas VALUES
  (1, 'agenda', NULL, 500), (2, 'comum', 'exames', 300),
  (3, 'comum', 'Exame', 120), (4, 'comum', NULL, 80),
  (5, 'agenda', 'exames', 60), (6, 'comum', 'agenda', 140);
CREATE TABLE contas (conta TEXT, dono TEXT);
INSERT INTO contas VALUES ('agenda', 'agenda');
CREATE TABLE nomes (texto TEXT, dono TEXT, conferido_por TEXT);
INSERT INTO nomes VALUES ('agenda', 'agenda', 'lista oficial'),
  ('exames', 'exames', 'lista oficial');

CREATE VIEW alocado AS
SELECT c.id, c.valor, k.dono AS pela_conta, n.dono AS pela_etiqueta,
       coalesce(k.dono, n.dono, 'sem dono') AS dono,
       CASE WHEN k.dono IS NOT NULL THEN 'conta'
            WHEN n.dono IS NOT NULL THEN 'etiqueta'
            ELSE 'nenhuma' END AS regra
FROM cobrancas c
LEFT JOIN contas k ON k.conta = c.conta
LEFT JOIN nomes n ON n.texto = c.etiqueta;

SELECT dono, regra, count(*) AS linhas, sum(valor) AS valor
FROM alocado GROUP BY dono, regra ORDER BY dono, regra;
```

Confira as quatro propriedades da definição. **Fecha:** as quatro linhas somam 1.200. **Repete:** nada depende de hora nem de quem executou. **Explica:** a coluna `regra` diz por que cada valor está ali. **Declara:** falta escrever no relatório que "dono" aqui é quem controla.

Dois detalhes evitam os erros mais caros. O `LEFT JOIN` guarda a cobrança que não achou par. Com um `JOIN` comum, os 200 sem dono desapareceriam e o relatório somaria 1.000, sem aviso. E a coluna `conferido_por` obriga alguém a assinar cada nome aceito.

Uma terceira armadilha não aparece aqui e aparece na vida real: um nome repetido na tabela `nomes`. A cobrança casaria com as duas linhas e seria contada duas vezes. Por isso a soma do alocado precisa ser comparada com a soma da fatura **toda vez**, por programa. É uma linha, e ela pega os dois erros.

## A ordem só importa onde as regras discordam
O teste de 60 tem duas respostas: a conta diz agenda, a etiqueta diz exames. Suponha que Enzo já confirmou o apelido "Exame" e rode as duas ordens.

```sql rodar
CREATE TABLE alocado (id INT, valor INT, pela_conta TEXT,
                      pela_etiqueta TEXT);
INSERT INTO alocado VALUES
  (1, 500, 'agenda', NULL), (2, 300, NULL, 'exames'),
  (3, 120, NULL, 'exames'), (4, 80, NULL, NULL),
  (5, 60, 'agenda', 'exames'), (6, 140, NULL, 'agenda');

SELECT 'conta primeiro' AS ordem,
  sum(valor) FILTER (coalesce(pela_conta, pela_etiqueta) = 'agenda')
    AS agenda,
  sum(valor) FILTER (coalesce(pela_conta, pela_etiqueta) = 'exames')
    AS exames,
  sum(valor) FILTER (coalesce(pela_conta, pela_etiqueta) IS NULL)
    AS sem_dono, sum(valor) AS total
FROM alocado
UNION ALL
SELECT 'etiqueta primeiro',
  sum(valor) FILTER (coalesce(pela_etiqueta, pela_conta) = 'agenda'),
  sum(valor) FILTER (coalesce(pela_etiqueta, pela_conta) = 'exames'),
  sum(valor) FILTER (coalesce(pela_etiqueta, pela_conta) IS NULL),
  sum(valor)
FROM alocado
ORDER BY ordem;
```

A diferença entre as duas linhas é de 60, exatamente o valor da cobrança em conflito. Isso é geral.

::: teorema O custo de trocar a ordem
Sejam duas regras parciais, $A$ e $B$, que respondem um dono ou nada. A alocação "A, senão B" e a alocação "B, senão A" só diferem nas cobranças em que as duas respondem e discordam. O dinheiro que muda de dono é a soma dos valores dessas cobranças.
:::

::: demonstracao
Tome uma cobrança. Se nenhuma regra responde, as duas ordens dão "sem dono". Se só uma responde, as duas ordens dão a resposta dela. Se as duas respondem igual, as duas ordens dão esse dono. Resta o caso em que as duas respondem e discordam, e aí cada ordem escolhe a sua. Some os valores desse último caso.
:::

O uso prático: **antes de discutir qual regra vem primeiro, liste os conflitos**. Se eles somam 60 em 1.200, a discussão vale 5% e talvez não valha uma reunião. Se somam um terço, há sistemas morando na conta errada, e mudar a ordem esconderia o fato. A lista de conflitos é um relatório melhor do que a escolha.

Repare que nenhuma ordem está certa por natureza. Conta primeiro responde bem a "quem controla", porque quem manda na conta pode desligar o teste. Etiqueta primeiro responde melhor a "quem causou".

## Quando um recurso serve a vários, três fórmulas dão três respostas
Até aqui cada cobrança era de um dono só. Muitas empresas põem dezenas de programas dentro das mesmas máquinas. A fatura cobra a máquina, e a etiqueta da máquina diz "plataforma". Para ir além é preciso medir por dentro.

Uma máquina custa 100 por mês e tem 10 unidades de capacidade. A agenda **reservou** 4 e usou 2. Exames reservou 2 e usou 3. Os números são inventados.

| Fórmula | Agenda | Exames | Parado |
|---|---|---|---|
| dividir tudo pelo uso, 2 para 3 | 40 | 60 | 0 |
| dividir tudo pela reserva, 4 para 2 | 66,7 | 33,3 | 0 |
| o maior entre reserva e uso, e o resto à parte | 40 | 30 | 30 |

A terceira linha segue a especificação OpenCost, mantida por praticantes de Kubernetes. Para processador e memória, ela atribui a cada carga o **maior** valor entre o que foi pedido e o que foi usado, e define o custo parado como a diferença entre o custo da máquina e o das cargas [@opencost].

Faz sentido. Quem reserva impede os outros de usar, então paga pela reserva. Quem usa acima do que pediu paga pelo uso. E os 30 que sobram continuam visíveis, como a taxa suplementar de Church.

```svg alt="Três barras de 100. Pelo uso, agenda 40 e exames 60. Pela reserva, agenda 67 e exames 33. Pelo maior dos dois, agenda 40, exames 30 e parado 30" legenda="A mesma máquina, no mesmo mês. Compare a parte tracejada: ela só existe na terceira barra. As duas primeiras fecham em 100 e escondem que quase um terço ficou parado."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M20 230H384" stroke="#64748b" stroke-width="2"/><rect x="36" y="150" width="84" height="80" fill="#6aaeff"/><rect x="36" y="30" width="84" height="120" fill="#34d399"/><rect x="158" y="96" width="84" height="134" fill="#6aaeff"/><rect x="158" y="30" width="84" height="66" fill="#34d399"/><rect x="280" y="150" width="84" height="80" fill="#6aaeff"/><rect x="280" y="90" width="84" height="60" fill="#34d399"/><rect x="280" y="30" width="84" height="60" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><g font-size="17" text-anchor="middle" font-weight="700" fill="#14181d"><text x="78" y="196">40</text><text x="78" y="96">60</text><text x="200" y="169">67</text><text x="200" y="69">33</text><text x="322" y="196">40</text><text x="322" y="126">30</text></g><text x="322" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">30</text><g font-size="15" text-anchor="middle" fill="#e6edf3"><text x="78" y="252">pelo uso</text><text x="200" y="252">pela reserva</text><text x="322" y="252">pelo maior</text></g><rect x="24" y="268" width="13" height="13" fill="#6aaeff"/><text x="43" y="280" font-size="15" fill="#e6edf3">agenda</text><rect x="142" y="268" width="13" height="13" fill="#34d399"/><text x="161" y="280" font-size="15" fill="#e6edf3">exames</text><rect x="262" y="268" width="13" height="13" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="281" y="280" font-size="15" fill="#e6edf3">parado</text></svg>
```

Cada fórmula também ensina um comportamento. Pelo uso, a agenda pode reservar 9 unidades sem pagar por isso. Pela reserva, exames aprende a pedir pouco e estourar. Pelo maior dos dois, os dois têm motivo para pedir o que usam. **Escolher a fórmula é escolher o hábito que se quer ver no mês seguinte.** Quem paga os 30 parados é outra pergunta, a de [aula:showback].

## Melhorar um pedaço pode piorar o total
Marta quer corrigir os erros um por um, do mais fácil ao mais difícil. A intuição garante que cada conserto aproxima o relatório da verdade. A intuição falha, e dá para ver com dois erros inventados. O custo verdadeiro é de 600 na agenda e 400 em exames.

| Situação | Agenda | Exames | Erro na agenda |
|---|---|---|---|
| dois erros: o teste de 60 está na agenda, e um banco dividido pôs em exames 50 que são da agenda | 610 | 390 | 10 |
| conserta-se só o banco | 660 | 340 | 60 |
| conserta-se também o teste | 600 | 400 | 0 |

No meio do caminho o relatório piorou seis vezes. Os dois erros tinham sinais opostos e se escondiam.

::: teorema Quando um conserto ajuda
Seja $S = e_1 + \dots + e_n$ o erro no custo de um dono, com $S \neq 0$. Consertar por completo a causa $j$ diminui o tamanho do erro se, e somente se, $e_j$ tem o mesmo sinal de $S$ e $|e_j| < 2|S|$.
:::

::: demonstracao
O novo erro é $S - e_j$. Ele é menor em tamanho quando $(S-e_j)^2 < S^2$, isto é, quando $e_j\,(e_j - 2S) < 0$. O produto é negativo exatamente quando $e_j$ está entre 0 e $2S$, que é a condição do enunciado.
:::

Aqui $S = 60 - 50 = 10$. O erro do banco é $-50$, de sinal oposto: consertá-lo sozinho piora.

A pesquisa em contabilidade de custos encontrou o fenômeno em escala. Labro e Vanhoucke simularam sistemas de custeio em dois estágios e relataram que uma melhora parcial *em geral* aumenta a precisão, com exceções quando erros de tipos diferentes se compensam [@labro2007]. Em 2025, Meyer e Schmidt repetiram um estudo clássico de simulação e acrescentaram uma estrutura de custos mais realista, em quatro níveis. Nela, um único critério para a fábrica inteira ganhava de sistemas com dois a quatro grupos de custo. Refinar aos poucos podia reduzir a precisão, e quem desenha o sistema ficava preso no meio do caminho [@meyer2025].

São simulações de fábricas, e não medições em nuvem. Há uma razão para simular: em uma empresa real, o custo verdadeiro nunca é visto por inteiro, e sem ele não se mede o erro [@schmidt2023]. A lição que se transporta é de método: **registre a direção de cada erro conhecido**, e não só a existência dele. Dois erros grandes de sinais opostos se consertam juntos, no mesmo fechamento, com um aviso.

# linhas
## Linha 1: o que a fronteira da conta compra, e o que ela cobra
"A conta própria decide primeiro." A conta ganha por três razões que se reforçam. Ela não depende de alguém lembrar. Ela cobre também o que não aceita etiqueta. E ela costuma coincidir com a fronteira de permissões: quem controla a conta consegue desligar o que está nela. Custo e controle andam juntos.

O preço aparece depois. Cada conta traz redes, acessos, limites e auditoria para manter. Criar cem contas para cem sistemas transfere o trabalho de escrever rótulos para o de administrar fronteiras. A pergunta que decide é: **este sistema precisaria de isolamento mesmo que ninguém olhasse o custo?** Se sim, a alocação sai de graça. Se não, a conta própria é uma etiqueta muito cara.

## Linha 2: a lista fechada precisa de um porteiro no lugar certo
"Donos aceitos: agenda e exames." Uma lista em uma planilha é uma intenção. Ela vira regra quando algo a compara com a realidade. Há três lugares para pôr o porteiro:

| Onde se confere | O que acontece com o nome errado | O que escapa |
|---|---|---|
| na criação do recurso | é recusado | o que nasce fora do caminho oficial |
| em uma varredura diária | alguém recebe um aviso | um dia de custo, e avisos ignorados |
| no fechamento do mês | vira "sem dono" | um mês de custo e a memória de quem criou |

Quanto mais cedo, mais barato e mais incômodo. Barrar a criação às três da manhã, durante um incidente, é o tipo de regra que faz uma equipe inventar um valor aceito qualquer. Deixe uma saída de emergência com prazo: o valor "provisório" é aceito e vence em sete dias. Como escrever essa regra em código está em [aula:custocodigo].

Barrar funciona? A medicina testou a pergunta em sistemas de prontuário, com avisos que impedem uma prescrição até que alguém corrija ou autorize. Uma revisão sistemática de 2018 reuniu 32 estudos. O processo melhorou em 88% dos que o mediram, e o bloqueio superou o aviso simples em três de quatro comparações diretas. Onze estudos relataram efeitos indesejados, entre eles **o desvio do caminho bloqueado** e atraso no cuidado. Os relatos de boa experiência citavam muita participação de quem usa e ajuste contínuo [@powers2018]. A leitura para etiquetas é por analogia: bloqueie poucas coisas, meça o desvio e deixe as equipes corrigirem a regra.

Leia o manual da sua ferramenta antes de confiar nela. As políticas de etiqueta da AWS, por exemplo, podem impedir uma operação que use um valor fora do padrão em tipos de recurso escolhidos. A mesma página avisa que **recursos sem etiqueta não são avaliados** por essa política [@awspolitica]. Ela barra "Exame" e deixa passar o vazio. Quem lê só o título acha que comprou as duas proteções. Para exigir que a etiqueta exista, é preciso outro controle. A leitura é de 28 de dezembro de 2026.

## Linhas 4 e 5: quem ganha quando a etiqueta vem de dois lugares
"Etiqueta exames" parece um fato. Em nuvens grandes ela é o *resultado* de uma disputa. A máquina pode ter um rótulo, o grupo dela outro, e a assinatura um terceiro. Alguém precisa escolher um valor só. A especificação FOCUS chama isso de etiqueta **finalizada**, e deixa o método para cada fornecedor documentar [@focustags].

O Azure oferece herança de etiquetas: o que está na assinatura ou no grupo desce para o registro de uso. Por padrão, a etiqueta do próprio recurso vence a herdada, e uma opção inverte isso [@azureheranca]. São duas políticas com efeitos opostos:

| Quem vence | Bom quando | Risco |
|---|---|---|
| o recurso | equipes cuidam bem dos próprios rótulos | um rótulo antigo copiado de outro projeto vence o cadastro certo |
| o grupo ou a assinatura | o cadastro central é mais confiável | um recurso emprestado a outra área fica invisível |

A segunda é "conta primeiro" com outro nome. Escolher aqui e escolher na consulta da parte anterior é a mesma decisão. Tome-a uma vez, em um lugar só. Se a nuvem e a consulta usam ordens diferentes, os conflitos somem antes de alguém poder listá-los.

## O rótulo tem data, e o passado muda quando ninguém avisa
A decisão da rede Sabiá diz que etiqueta esquecida não volta no tempo. Dois manuais mostram até onde isso vale.

Na AWS, uma etiqueta precisa ser **ativada** para aparecer nos relatórios de custo. É possível pedir o preenchimento retroativo de até doze meses. A página explica o alcance com um exemplo: se o recurso recebeu a etiqueta em junho e ela foi ativada em novembro, o pedido recupera de junho em diante. Os meses anteriores continuam sem valor, porque a etiqueta não existia no recurso [@awsretroativo]. Recupera-se o que foi escrito e não foi ligado. O que não foi escrito não volta.

No Azure, a herança vale para o mês corrente inteiro. Ligada no dia 20 de outubro, ela atualiza os registros desde o dia 1º **com as etiquetas que existiam no dia 20** [@azureheranca]. Pense no portal que mudou de time no dia 16. O sistema reescreve a primeira quinzena com o dono novo.

Isso obriga a escolher entre duas verdades:

| Relatório | Pergunta que responde | O portal, com 100 antes e 100 depois da troca |
|---|---|---|
| como era | quem respondia naquele dia? | 100 para o time antigo, 100 para o novo |
| como é | quanto custa o que hoje é de cada time? | 200 para o time novo |

As duas servem. A primeira fecha com o orçamento já cobrado. A segunda permite comparar a tendência depois de uma reorganização. O erro é trocar uma pela outra sem dizer. Um time que herda três sistemas parece ter triplicado o gasto na primeira leitura, e parece ter gastado muito desde janeiro na segunda.

Na prática, guarde cada linha da tabela de donos com **data de início e data de fim**, e nunca apague uma linha. Com isso, as duas leituras saem da mesma tabela. E um mês fechado fica fechado: correções entram no mês aberto, com a explicação ao lado.

## Linha 6: o que se sabe sobre o que não se sabe
"Conta comum, sem etiqueta: 80." A maior tentação é repartir a sobra na proporção do resto. Dá para calcular o que essa escolha supõe.

::: teorema O erro do rateio da sobra
Seja $U$ o valor sem dono. O rateio dá ao dono $k$ a parte $p_k$. A parte verdadeira, desconhecida, é $q_k$. O erro no custo de $k$ é $U(p_k - q_k)$. O rateio acerta para todos se, e somente se, $p = q$: a sobra tem a mesma composição do que já foi identificado.
:::

::: demonstracao
O relatório dá a $k$ o valor $x_k + U p_k$. O verdadeiro é $x_k + U q_k$. A diferença é $U(p_k - q_k)$, que é zero para todo $k$ exatamente quando $p_k = q_k$ para todo $k$.
:::

Na folha de Marta, $U = 200$ e o rateio pelo gasto usa $p = 62{,}5\%$ para a agenda. Se toda a sobra for de exames, a agenda paga 125 que não são dela. A hipótese $p = q$ é fraca justamente onde mais se usa. A sobra não é uma amostra ao acaso do gasto: ela reúne o que foi criado às pressas, por times novos, em testes. São as pessoas que **não** aparecem bem no resto.

Existe uma alternativa honesta que não exige descobrir nada. Mostre o intervalo.

| | Com dono | Pode chegar a |
|---|---|---|
| agenda | 500 | 700 |
| exames | 300 | 500 |

Cada linha diz: "gastou pelo menos isto, e no máximo aquilo". A largura do intervalo é a mesma para todos, $U$. Quando ela não muda decisão nenhuma, pare de investigar. O teste exato para a pergunta "quem gasta mais" está provado em [aula:crawl].

```svg alt="Duas faixas horizontais. Agenda vai de 500 a 700, exames vai de 300 a 500. A parte cheia tem dono e a tracejada é a sobra de 200. Um traço amarelo marca o rateio, 625 e 375" legenda="A parte cheia é certa. A tracejada é possível. O traço amarelo mostra onde o rateio põe cada área: um ponto escolhido dentro da dúvida, apresentado como se fosse medida."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><g stroke="#2b3a4a" stroke-width="1.5"><path d="M88 40V190M168 40V190M248 40V190M328 40V190"/></g><text x="80" y="82" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">agenda</text><text x="80" y="152" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">exames</text><rect x="88" y="58" width="200" height="36" fill="#6aaeff"/><rect x="288" y="58" width="80" height="36" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="6 5"/><rect x="88" y="128" width="120" height="36" fill="#34d399"/><rect x="208" y="128" width="80" height="36" fill="#17202c" stroke="#34d399" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M338 50V102M238 120V172" stroke="#facc15" stroke-width="4"/><text x="188" y="82" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">500</text><text x="148" y="152" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">300</text><text x="338" y="44" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">625</text><text x="238" y="114" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">375</text><g font-size="15" text-anchor="middle" fill="#a9b7c6"><text x="88" y="210">0</text><text x="168" y="210">200</text><text x="248" y="210">400</text><text x="328" y="210">600</text></g><text x="200" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">tracejado: a sobra de 200, sem dono</text></svg>
```

## A hipótese do rateio foi testada com 97 mil casos, fora da computação
A pergunta "a sobra se parece com o resto?" já foi respondida com dados, em um assunto muito mais grave. Todo país registra a causa de cada morte, e uma parte chega ao registro como mal definida. Para comparar regiões, é preciso fazer algo com ela. O costume era o de Marta: repartir na proporção das causas conhecidas.

No Brasil, em 2010, foram 97.314 mortes com causa mal definida, 8,6% do total. O Ministério da Saúde não se limitou a repartir. Equipes foram a prontuários e a famílias e investigaram 30,3% delas. Dois terços das investigadas ganharam uma causa. França e colegas compararam a composição desse grupo com a do restante [@franca2014]:

| Causa | Entre as definidas desde o início | Entre as mal definidas esclarecidas | Razão |
|---|---|---|---|
| tumores | 17,0% | 9,3% | 0,5 |
| externas, como acidente e violência | 13,6% | 9,3% | 0,7 |
| circulatórias | 30,6% | 42,4% | 1,4 |
| transtornos mentais | 1,1% | 6,4% | 5,8 |

As composições não se parecem. Quem repartiu pela proporção conhecida chegou a 12.549 mortes por transtornos mentais. Com a proporção *investigada*, a estimativa sobe para 17.655. O rateio comum tirava peso justamente do que o registro já via mal.

O motivo se transporta para a nuvem como hipótese, e não como prova. O que fica sem rótulo fica assim por uma razão, e a razão se concentra em alguns grupos.

O estudo ensina também um método melhor do que os dois que Marta discutiu. **Investigue uma amostra da sobra e use a composição da amostra para estimar o resto.** Se Marta sortear dez das cobranças sem dono, achar o dono de sete e seis forem de exames, terá uma razão para dizer que a sobra pende para exames. A ressalva é a dos próprios autores: supõe-se que os casos não esclarecidos se pareçam com os esclarecidos. Os que resistem à busca podem ser de outro tipo. Escreva "estimado por amostra" ao lado do número, e não cobre ninguém por ele.

## O custo que tem dono não é o custo que some com ele
Falta uma leitura errada da folha, talvez a mais cara. Exames aparece com 300. A direção conclui: "se fecharmos exames, economizamos 300".

Volte à máquina de 100 que serve a agenda e exames. Pela fórmula do maior valor, exames recebe 30. Se exames sair e a máquina precisar continuar ligada para a agenda, a economia é zero. Chame de **custo evitável** de um dono a diferença entre a conta com ele e a conta sem ele.

::: teorema A soma dos custos evitáveis perde a parte comum
Suponha que manter um grupo de donos $S$, não vazio, custe $C(S) = F + \sum_{k \in S} c_k$, onde $F$ é um custo comum, que existe enquanto houver alguém. Com dois ou mais donos, o custo evitável de cada um é $c_k$, e a soma deles é o total menos $F$.
:::

::: demonstracao
Com $N$ o conjunto de todos e pelo menos dois donos, retirar $k$ deixa um grupo não vazio. A diferença é $C(N) - C(N \setminus \{k\}) = c_k$, porque $F$ continua. Somando, $\sum_k c_k = C(N) - F$.
:::

Se $F$ é maior que zero, **nenhuma alocação que fecha pode ser, ao mesmo tempo, a economia de cada um**. Alguém recebe um pedaço de $F$ que não desapareceria com a saída dele. O modelo é reduzido de propósito. Na vida real a parte comum encolhe em degraus: saindo o terceiro consumidor, talvez se desligue uma máquina.

Guarde duas colunas para decisões de encerrar ou migrar: "custo alocado" e "custo que some em 90 dias". A segunda depende também de compromissos já assinados. O tema continua em [aula:compromisso] e em [aula:cortar].

## Quanto vale achar o dono de uma cobrança
Procurar o dono custa tempo de gente. A cobrança de 80 merece uma tarde? Seja $v$ o valor por mês, $p$ a chance de achar o dono, $b$ a parte do gasto que ele corta ao se ver responsável, $h$ os meses em que o recurso ainda viveria e $c$ o custo da busca. Vale procurar quando

$$ p\,b\,h\,v \;\ge\; c \qquad\Longrightarrow\qquad v \;\ge\; \frac{c}{p\,b\,h} $$

Com números inventados, $c = 300$, $p = 60\%$, $b = 15\%$ e $h = 12$, o mínimo é de 278 por mês. A cobrança de 80 não paga a busca *individual*. Ela paga o passo barato: desligar por uma semana, com aviso, e ver quem reclama. Também paga entrar em uma busca por lote, em que uma pergunta resolve trinta linhas.

A fórmula explica por que 100% é uma meta cara. A última parte da sobra é feita de cobranças pequenas, com $p$ baixo. Elas custam mais para identificar do que devolvem.

# quebre
## A cobertura de 100% é a medida mais fácil de cumprir sem trabalhar
O relatório da rede chegou a 100% tirando a lista. Existem pelo menos quatro caminhos para o mesmo número, e nenhum exige saber de quem é o gasto:

1. aceitar qualquer texto como dono;
2. criar um dono chamado "geral" ou "plataforma" e mandar a sobra para lá;
3. ratear a sobra antes de medir a cobertura;
4. tirar do denominador o que não aceita etiqueta.

O quarto é o mais elegante. "Cem por cento do que é etiquetável" é uma frase verdadeira que pode cobrir metade do dinheiro. Quando uma meta tem caminhos mais baratos do que o trabalho que ela representa, as pessoas os encontram sem má-fé, tema de [aula:goodhart].

Uma defesa barata: publique sempre três números juntos. A cobertura **por regra**, separando conta, etiqueta e rateio. O erro medido por sorteio. O valor da linha "sem dono", em dinheiro. Fraudar os três ao mesmo tempo dá mais trabalho do que etiquetar.

E desconfie da marca de referência. No repositório público da FinOps Foundation, a página de alocação associa pelo menos 80% do gasto alocado ao nível de entrada [@fofalocacao]. A página de maturidade do mesmo repositório, discutida em [aula:crawl], dá 50% como amostra para esse nível. Duas páginas oficiais, dois números para o mesmo degrau. São conversas entre praticantes, e não medições.

## Sete por cento de espaço sem nome: um caso de 1992
O que acontece quando a sobra some dentro da divisão? Há um caso auditado, com valores, em um lugar inesperado: universidades.

Nos Estados Unidos, o governo paga pesquisas e paga também uma parte das despesas gerais da universidade, como prédio, luz e administração. Para saber quanto, é preciso alocar. O critério para prédios é a área usada em pesquisa federal. Em 1992, o órgão de auditoria do Congresso examinou quatro universidades de prestígio e reuniu auditorias de outras. O total de cobranças indevidas, questionáveis ou mal alocadas foi estimado em cerca de 400 milhões de dólares [@gao1992, p. 16].

Uma das quatro errou na codificação das salas: 7% do espaço do campus ficou marcado como "sem uso definido". O cálculo seguinte ignorou essa categoria e distribuiu 100% dos custos sobre os 93% restantes. O governo pagou 680 mil dólares a mais [@gao1992, p. 18-19].

Repare que ninguém decidiu ratear. A sobra foi espalhada **por omissão**, quando a planilha dividiu pelo total errado. A aritmética é a do teorema da parte anterior: dividir por 93% aumenta a conta de cada um em $1/0{,}93 = 1{,}075$, ou 7,5%, na proporção do que já tinha. O programa de Marta que filtra as linhas vazias antes de calcular percentuais faz a mesma coisa.

O relatório traz outras duas lições que se aplicam sem adaptação.

**O escândalo e o dinheiro estavam em lugares diferentes.** Entre os itens estava a depreciação de um iate de luxo, o tipo de exemplo que todo mundo lembra. Os auditores observaram que os erros de método, menos chamativos, eram potencialmente muito mais caros: nas quatro universidades, cerca de 27 dos 29 milhões de dólares apontados vinham de alocação imprópria [@gao1992, p. 16-18]. Em uma reunião de custos, o recurso esquisito toma meia hora, e a regra que divide a rede entre as áreas passa sem discussão.

**A regra vaga foi usada a favor de quem a aplicava.** A norma mandava atribuir a sala ao uso "predominante" e não definia a palavra. Uma universidade considerou predominante o uso a partir de dois terços do tempo [@gao1992, p. 18]. Outra usou uma amostra escolhida por julgamento, de dez prédios, para dividir a energia do campus inteiro [@gao1992, p. 19]. Quando a alocação move dinheiro, cada ambiguidade é resolvida por quem ganha com ela.

O remédio discutido pelos auditores vale para empresas também. Regras mais detalhadas e mais fiscalização reduziriam os abusos e *aumentariam o custo administrativo*. Uma das universidades incluiu 8 milhões de dólares na proposta do ano para melhorar a contabilidade. Entre as alternativas analisadas estava uma taxa fixa igual para todos: menos justa caso a caso, e muito mais barata de operar [@gao1992, p. 5]. A alocação perfeita tem um preço, e às vezes o preço passa do erro que ela corrige.

## Duas listas do mesmo órgão, e nenhuma completa
Antes de perguntar de quem é cada sistema, é preciso saber quais existem. Em janeiro de 2024, a inspetoria que fiscaliza a Receita Federal dos Estados Unidos publicou uma auditoria sobre os contratos de nuvem do órgão. A área de compras recebeu uma lista de 67 aplicações e localizou os contratos de 24. Com a ajuda de outras áreas e quase três meses de busca, chegou-se a 65. O **valor** do contrato pôde ser determinado para 37, pouco mais da metade [@tigta2024, p. 2-5].

A causa tem a forma de um problema de etiqueta. O sistema de compras não guardava um campo que dissesse "isto é nuvem, e é desta aplicação". As pessoas procuravam por palavras na descrição. O setor de compras sugeriu o conserto barato: anotar o número do contrato no inventário de aplicações, no momento da compra [@tigta2024, p. 4]. É a chave comum entre dois cadastros.

Havia uma porta de entrada oficial para aplicações de nuvem. Das 34 que precisavam passar por ela, nenhuma completou todas as etapas [@tigta2024, p. 8]. Os auditores registram que o caminho era contornado com frequência, e que não havia uma norma formal que o tornasse obrigatório. Porta sem consequência é sugestão.

E existia uma segunda lista, de outra área, com 70 aplicações. As duas tinham 54 em comum. Treze apareciam só na primeira e 16 só na segunda [@tigta2024, p. 11]. Juntas, são 83.

Quantas faltavam nas *duas*? Quem conta peixes em um lago resolve isso com duas pescarias. Se as listas fossem independentes, a segunda acharia, entre as aplicações da primeira, a mesma fração que acha do total: $54/67 = 70/N$. Daí $N = 67 \times 70/54 \approx 87$. A estimativa é de umas quatro aplicações fora de qualquer lista. A conta é desta aula, e não da auditoria. A hipótese de independência é frágil: aplicações grandes tendem a estar nas duas listas, e isso faz a conta *subestimar* o que falta.

O truque serve na segunda-feira. Peça a duas áreas, separadamente, a lista dos sistemas que usam nuvem. Conte os comuns. Se a sobreposição for pequena, o seu problema ainda não é a etiqueta.

## Quando o intermediário entrega a conta já somada
Nem todo buraco é falta de rótulo. Em 2023, o órgão de auditoria do Congresso americano procurou saber quanto o Departamento de Defesa americano pagava para tirar dados da nuvem. As ferramentas existiam, uma por contrato, e nenhuma respondia pelo conjunto. O Exército tinha uma estimativa, descrita pelos próprios funcionários como o melhor palpite. A Força Aérea recebia os valores de um terceiro que somava tudo, inclusive a própria administração, em um custo geral [@gao2023dados, p. 14].

A alocação termina onde a fatura agrega. Se uma revenda ou uma prestadora entrega um total, nenhuma etiqueta interna recupera o detalhe. **O direito de receber as linhas originais é uma cláusula de contrato**, e se negocia antes de assinar. Em [aula:clausulas] está o modo de pedir.

## Custo mais preciso não virou lucro maior
O argumento de venda da alocação é que ver melhor leva a decidir melhor. O parente mais estudado dessa promessa é o custeio por atividades, e a evidência é morna.

Ittner, Lanen e Larcker analisaram fábricas em um retrato de um momento só. O uso extensivo do método vinha junto com mais qualidade e melhora de tempo de ciclo, e por esse caminho com reduções de custo. Em média, **não havia associação significativa com o retorno sobre os ativos** [@ittner2002]. O estudo é de correlação: não separa o efeito do método do tipo de fábrica que o adota.

Isso não condena a alocação. Ela é um instrumento, e instrumento não age. A cadeia tem três elos: saber de quem é, essa pessoa poder mudar, essa pessoa querer mudar. A alocação entrega o primeiro. O que se mediu sobre os outros dois está em [aula:finops].

## Vinte e quatro anos entre a lei e o relatório
A Lei de Responsabilidade Fiscal, de maio de 2000, manda a administração pública manter sistema de custos que permita avaliar a gestão (artigo 50, § 3º) [@lrf2000]. O texto foi lido na publicação original, em 28 de dezembro de 2026. Uma dissertação da Universidade Federal do Ceará foi ver, em 2024, o que os estados tinham feito. Responderam 24 das 27 unidades da federação.

| Situação declarada | Unidades, de 24 |
|---|---|
| em estudos, sem implantar | 16 |
| implantado, ainda em aperfeiçoamento | 6 |
| outras respostas | 2 |

A falta de equipe dedicada foi apontada por 79,2% como dificuldade, e a equipe pequena por 70,8% [@silva2024, p. 73-82]. A autora registra que há respostas em conflito com outras fontes, e que a amostra não autoriza generalizar.

O que trava é conhecido de quem já tentou alocar uma nuvem: estruturas sem padrão, sistemas que não conversam e ninguém com tempo reservado. Uma lei, uma norma e um manual não substituíram a pessoa com a tarefa na agenda. Em uma empresa, a política de etiquetas aprovada pela diretoria tem o mesmo destino quando "todos" cuidam dela.

Outra dissertação, da Universidade de Brasília, acrescenta um dado incômodo sobre órgãos federais que apuravam custos: menos da metade das respostas considerou a informação relevante e útil para apoiar decisões [@souza2022, p. 9]. Número produzido sem decisão à espera vira arquivo.

## Dez anos de um sistema de custos: o Banco Central
Há um caso brasileiro que chegou mais longe e mostra o passo seguinte. O Banco Central do Brasil implantou um sistema de custeio por atividades. Todo mês, cada servidor apontava o percentual do tempo gasto em cada atividade. Uma dissertação da UFMG, de 2012, entrevistou gestores da casa sobre o uso [@faria2012].

**Onde funcionou.** O sistema mostrou a mesma atividade feita em lugares diferentes, e a chefia a concentrou em algumas regionais [@faria2012, p. 88]. A alocação respondeu a uma pergunta que alguém tinha.

**Onde emperrou.** A lista de objetos de custo envelheceu. Um entrevistado contou que ela ficou defasada durante anos e que, quase dez anos depois, se pensava em modificá-la. Atividades mudavam nas unidades e permaneciam iguais no sistema [@faria2012, p. 90]. Outro resumiu o desinteresse: para o usuário, não importa quanto custam água, telefone ou tecnologia, porque não é ele quem paga [@faria2012, p. 91]. A autora conclui que o sistema atendia em parte às necessidades e, sem maior uso gerencial, corria o risco de virar rotina burocrática [@faria2012, p. 117].

São poucas entrevistas, em uma instituição, e ela mesma aponta esse limite. Repare ainda em um efeito que o relato apresenta como êxito: um cargo de confiança saiu de uma regional porque o sistema mostrou que a atividade não era feita ali [@faria2012, p. 88]. Para quem apontava as horas, o formulário de custos passou a ser também um instrumento sobre o próprio posto. Um dado colhido para um fim e usado para outro muda o que as pessoas escrevem nele.

A lição para a tabela de donos é prática. **Ela tem prazo de validade.** Marque uma revisão por semestre, com a pergunta "que nomes desta lista ninguém consultou?", e encerre, com data de fim, os que não têm leitor.

## Cobrar alguém pelo que ela não controla
O princípio clássico da contabilidade por responsabilidade é que ninguém deve responder pelo que não controla. É a objeção de Lúcia: "eu pago por um erro que não é meu". Parece indiscutível, e há um experimento contra a versão absoluta.

::: debate A favor do princípio
Cobrar o que a pessoa não pode mudar cria frustração e ensina a contestar a conta em vez de reduzir o gasto. Se a agenda recebe 125 de uma sobra alheia, a atitude racional dela é discutir o critério do rateio.
:::

::: debate Contra a versão absoluta
Zureich pagou participantes de um experimento de decisão também por fatores fora do controle deles, como o desempenho de colegas. As decisões melhoraram, embora o incentivo econômico fosse mais fraco. A explicação testada: a pessoa só presta atenção no que parece ter a ver com a própria meta [@zureich2023].
:::

Os dois lados cabem em uma regra, que é proposta desta aula. **Mostre** à agenda o que ela afeta sem controlar, como o tráfego que os pedidos dela provocam na rede dos outros. **Avalie** a agenda só pelo que ela controla. A informação larga ensina; a cobrança larga revolta. Lembre que o experimento usou decisões de laboratório, e não orçamento de um ano.

## Quem perde
**Quem herda o passivo.** O time que assume um sistema antigo aparece como gastador no primeiro mês. Sem a data de troca escrita, a história é contada contra ele.

**Quem mantém o que é de todos.** Plataforma, segurança e dados viram "o maior gasto da empresa" porque os outros times não aparecem como consumidores.

**Quem foi marcada pelo nome.** Muitas nuvens registram quem criou cada recurso. Usar esse campo como dono é rápido e quebra em três lugares. A pessoa sai, e o custo fica sem dono. A pessoa que criou estava de plantão, e recebe a conta de uma decisão alheia. E o dado passa a dizer quanto cada pessoa "gasta", coisa que ninguém combinou medir. A documentação da AWS recomenda não pôr informação sensível em etiquetas [@awsetiquetas]. Dono é time e serviço. O campo com o criador serve para uma pergunta, com educação: "você sabe o que é isto?". Os limites legais estão em [aula:dadospessoastime].

**Quem paga a regra dura.** Bloquear recurso sem etiqueta protege o relatório e pode parar um conserto urgente. A saída de emergência com prazo existe por causa dessa pessoa.

## O que a evidência sustenta hoje
| Afirmação | O que existe | Confiança |
|---|---|---|
| a sobra tem composição diferente do resto | 97 mil registros de morte, com investigação | alta no caso, média por analogia |
| pessoas nomeiam a mesma coisa de modos diferentes | estudo com cinco áreas, repetido em etiquetas da web | alta |
| melhorar parte da alocação pode piorar o resultado | simulações de custeio, com réplica | média, por analogia |
| espalhar a sobra por omissão distorce valores | auditoria com valores | alta para o caso |
| barrar o erro na origem funciona melhor do que avisar | revisão de 32 estudos em prontuários | média, por analogia |
| quando a alocação move dinheiro, a regra vaga é explorada | auditorias em dezenas de universidades | média a alta |
| custo mais preciso aumenta o lucro | correlação sem efeito médio no retorno | baixa |
| passar de 80% de cobertura melhora decisões em nuvem | não encontramos estudo com comparação nesta busca | nenhuma |

# agora
## Uma política de alocação que cabe em uma página
Leve isto preenchido para a próxima reunião. O exemplo é da rede Sabiá, com números inventados.

| Campo | Preenchido | Por que está aqui |
|---|---|---|
| "dono" quer dizer | o time que consegue desligar o recurso | sem isso, cada um lê uma pergunta |
| objetos de custo | sistema e ambiente, e mais nada por enquanto | cada objeto novo exige medição |
| ordem das regras | conta, etiqueta, medição, sem dono | muda só o que está em conflito |
| lista de donos | 14 nomes; muda por pedido, resposta em 2 dias | porteiro lento é porteiro contornado |
| apelidos | aceitos quando alguém do time confirma, com data | corrige sem adivinhar |
| troca de dono | data de início e fim; mês fechado não muda | duas leituras saem da mesma tabela |
| recurso sem etiqueta | recusado na criação; "provisório" vale 7 dias | protege o plantão |
| sobra | linha própria, com responsável e data | a sobra é uma medida |
| conferência | 60 cobranças sorteadas pelo valor, por trimestre | mede acerto, e não cobertura |
| regra que para | cobranças abaixo de 278 por mês não têm busca individual | o último pedaço custa mais do que devolve |

**Quando não usar.** Uma empresa com dois sistemas e uma pessoa que conhece os dois resolve com uma lista em um papel. Se o contrato impede qualquer mudança até o fim do ano, alocar agora serve para negociar, e não para economizar. E se ninguém consegue citar a decisão que espera o número, comece pela decisão.

## Cinco perguntas que acham o dono mais depressa do que o painel
1. "Se eu desligar isto na terça às dez, quem me liga?"
2. "Quem recebe o alerta quando isto cai?"
3. "Em que repositório está o arquivo que criou este recurso?"
4. "Que outro recurso conversa com ele?"
5. "Quem estava de plantão no dia em que nasceu, e o que acontecia naquele dia?"

As duas primeiras procuram quem controla. A terceira e a quarta procuram o sistema. A quinta procura a história, e só funciona com gente que não teme a resposta.

## Quatro semanas para sair do zero
| Semana | O que fazer | Como saber que acabou |
|---|---|---|
| 1 | Escrever a pergunta e os objetos de custo. Listar as contas e dar dono às que têm um só. | a cobertura por conta está publicada |
| 2 | Ordenar o gasto sem dono do maior para o menor. Perguntar pelas vinte primeiras linhas. | cada uma tem dono, data de desligamento ou a palavra "não achamos" |
| 3 | Montar a tabela de apelidos com quem opera. Rodar as duas ordens e listar os conflitos. | alguém assinou cada apelido |
| 4 | Ligar a recusa na criação em uma conta de teste, com a saída de sete dias. Sortear 60 cobranças. | há um primeiro número de erro |

A ordem tem um motivo. As duas primeiras semanas dão resultado sem pedir nada às equipes de engenharia além de uma conversa. A recusa na criação, que incomoda, chega quando já existe um relatório útil para mostrar em troca.

## Exercícios, do básico à qualificação
::: exercicio 1. Direto para quem?
Um banco de dados de 900 por mês está na conta do sistema de exames. Diga se o custo é direto ou indireto para: (a) o sistema de exames; (b) o exame de raio X, um de quatro tipos; (c) a rede inteira. O que seria preciso para tornar (b) direto?
:::
::: solucao
(a) Direto: a conta identifica. (b) Indireto: a fatura não separa por tipo. (c) Direto: tudo é da rede.
Para tornar (b) direto seria preciso um banco por tipo, com conta ou etiqueta própria. Em geral é má ideia: gasta-se em separação o que se ganharia em clareza. Medir leituras por tipo e usá-las como direcionador custa menos e responde bem.
:::

::: exercicio 2. O preço do rateio
Agenda tem 600 e exames 200 com dono. A sobra é 200. (a) Quanto o rateio pelo gasto dá a cada área? (b) Mais tarde se descobre que 150 da sobra eram de exames. Qual foi o erro? (c) Escreva o intervalo honesto de cada área.
:::
::: solucao
(a) $p = 600/800 = 75\%$. Agenda recebe 150 e exames 50. O relatório diz 750 e 250.
(b) O verdadeiro é 650 e 350. A agenda pagou 100 a mais e exames 100 a menos. Pela fórmula: $U(p-q) = 200\,(0{,}75 - 0{,}25) = 100$.
(c) Agenda de 600 a 800, exames de 200 a 400. Repare que as faixas não se tocam por dentro: a agenda gasta mais em qualquer cenário. Para a pergunta "quem gasta mais", a sobra nem precisava ser investigada.
:::

::: exercicio 3. Quanto do coberto está certo?
A cobertura é de 92%. Você sorteia 40 cobranças pelo valor, e 3 estão com o dono errado. Estime a parte do gasto total com dono certo. Que cuidado a amostra pede?
:::
::: solucao
O erro estimado é $3/40 = 7{,}5\%$. A parte certa é $0{,}92 \times 0{,}925 = 85{,}1\%$.
Quarenta sorteios dão uma estimativa larga. Supondo sorteios independentes, o desvio é $\sqrt{0{,}075 \times 0{,}925/40} = 4{,}2$ pontos. O erro real pode estar perto de 2% ou passar de 15%. Outro cuidado: quem responde pode dizer "é meu" para encerrar a conversa. Peça que mostre onde o recurso é usado.
:::

::: exercicio 4. Qual conserto primeiro?
O erro no custo de um time é a soma de três causas: $+90$, $+10$ e $-70$. (a) Qual é o erro hoje? (b) Que conserto isolado ajuda? (c) Que par de consertos deve ir junto?
:::
::: solucao
(a) $S = 30$. (b) Pelo teorema, ajuda a causa com o sinal de $S$ e tamanho menor que 60. Só $+10$ serve: o erro vai a 20. Consertar $+90$ leva a $-60$, e consertar $-70$ leva a $+100$.
(c) $+90$ e $-70$ juntos deixam o erro em 10. Sozinhos, cada um piora o relatório. Os outros pares deixam $-70$ e $+90$. Se as três causas puderem ir, o erro acaba.
:::

::: exercicio 5. A divisão que erra menos no pior caso
Há $n$ donos e uma sobra $U$ de composição desconhecida. Você quer partes $p_1, \dots, p_n$ que façam o maior erro possível, sobre todos os donos e todas as composições, ser o menor. Ache $p$ e o erro. Depois diga por que não usar o resultado.
:::
::: solucao
O erro do dono $k$ é $U\,|p_k - q_k|$, com $q_k$ entre 0 e 1. O pior caso é $U\max(p_k, 1-p_k)$. Se $n \ge 2$, algum $p_k$ é no máximo $1/n$, e para ele $1 - p_k \ge 1 - 1/n$. Então nenhuma escolha garante menos que $U(1-1/n)$. A divisão igual, $p_k = 1/n$, atinge esse valor, porque $1 - 1/n \ge 1/n$. Logo ela é ótima no pior caso.
Com dois donos, a garantia é errar no máximo metade da sobra. Com cinco, 80%. É uma garantia fraca demais para cobrar alguém, e a melhor que existe. A conclusão útil é que **nenhuma fórmula substitui a informação que falta**. Mostrar $U$ diz a verdade com erro zero.
:::

::: exercicio 6. Prova de qualificação: a operadora de turismo Jatobá
Dados fictícios e em conflito de propósito. A fatura é de 800 mil por mês. O painel mostra 94% de cobertura. A diretora de produto diz que o número é ótimo. O time de reservas afirma receber "coisas dos outros". Você descobre que 31% do gasto está coberto pelo valor "plataforma", que um sorteio de 50 cobranças achou 9 com dono errado, e que a empresa reorganizou os times há dois meses, sem registrar datas. Finanças quer começar a *cobrar* das áreas no próximo trimestre. A equipe de plataforma tem três pessoas. Escreva a recomendação em uma página.
:::
::: solucao
**O que os números dizem.** Dos 94%, 31 pontos são o rótulo "plataforma", que pode ser dono verdadeiro ou depósito. Sobram 63% ligados a times de produto. O erro sorteado é de $9/50 = 18\%$ do coberto, então a parte com dono certo fica perto de $0{,}94 \times 0{,}82 = 77\%$, com margem larga. O sorteio não diz se os erros estão em "plataforma" ou nos times; pergunte isso primeiro. A reorganização sem datas explica parte dos erros e torna qualquer comparação com o ano passado enganosa.

**Resposta defensável A: mostrar agora, cobrar depois.** Publicar um trimestre de relatório sem mover dinheiro, com direito de contestar em dez dias. Abrir "plataforma" em consumidores, começando pelos três maiores itens. Reconstruir a tabela de donos com datas. Cobrar só quando o erro sorteado ficar abaixo de um limite combinado, por exemplo 5%. A favor: cobrar com 18% de erro transforma cada time em auditor do critério. Contra: finanças espera, e parte dos times só responde quando há dinheiro.

**Resposta defensável B: cobrar já o que é direto.** Mover para os orçamentos o que está em conta própria, onde o erro é mínimo, e manter o resto em orçamento central. A favor: cria interesse sem injustiça. Contra: premia quem mora em conta comum, que continua sem pagar.

**O que decide.** Quanto do gasto está em conta própria. Se for mais da metade, B anda sozinha. Se for um quinto, B cobra de poucos e A é melhor.

| Critério | Pontos |
|---|---|
| separa cobertura de acerto e refaz a conta | 2 |
| trata "plataforma" como pergunta, e não como dono | 2 |
| liga os erros à reorganização e pede datas | 2 |
| distingue mostrar de cobrar | 1 |
| propõe um limite de erro com conferência | 1 |
| considera que são três pessoas | 1 |
| diz o que faria mudar de ideia | 1 |

Perde pontos quem propõe chegar a 100% antes de qualquer coisa.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Recusar recursos sem etiqueta válida na criação aumenta a parte do gasto com o dono *certo*, ou só a cobertura?

**Método.** Escolha contas de uma mesma empresa e sorteie a semana em que o bloqueio liga em cada uma. Meça antes e depois, usando como comparação as contas que ainda esperam.

**Dado.** Duas medidas por semana: cobertura, que sai do sistema, e acerto, por sorteio de cobranças pelo valor, conferidas por alguém que não sabe se o bloqueio já ligou. Conte também o uso do valor "provisório" e de valores repetidos demais.

**O que esperar.** Se a cobertura sobe e o acerto cai, a regra ensinou as pessoas a escrever qualquer nome aceito. Esse resultado seria útil e publicável.

**Ameaças à validade.** Times trocam recursos entre contas para fugir do bloqueio. A conferência pode ensinar por si. Uma empresa só não representa as outras.

**Ética.** Registre times, nunca pessoas. Combine que o resultado não entra em avaliação de desempenho.

# lembrar
## O debate: alocar tudo ou parar no que é direto?
::: debate A favor de alocar tudo
Um custo sem dono não tem quem o reduza. Preço, margem e comparação entre unidades precisam do custo inteiro. A própria NBC TSP 34 recomenda o custeio integral quando se compara o custo final de entidades diferentes, para não subestimar o que cada uma consome (item 42).
:::

::: debate A favor de parar antes
A partir de certo ponto, cada real a mais é distribuído por convenção. A mesma norma dispensa a alocação arbitrária (item 57) e recomenda o custeio direto nos estágios iniciais (item 37). Quem recebe um número convencional discute a convenção, e o gasto continua igual.
:::

A posição desta aula: a resposta depende da decisão. Para **mudar o uso**, pare no que alguém controla e deixe a sobra à vista. Para **comparar ou formar preço**, aloque tudo e escreva o critério ao lado. São dois relatórios. O erro caro é usar o segundo para cobrar o primeiro.

## O que ainda não se sabe
::: aberto Quanto de erro existe nas alocações de nuvem?
**Por que está aberto.** As auditorias que lemos mostram órgãos sem dado completo sobre o próprio gasto em nuvem [@gao2023dados, p. 14-15]. A cobertura é publicada. O acerto, não encontramos medido em nenhuma empresa nesta busca.
**Como investigar.** Sorteio pelo valor em várias empresas, com a mesma pergunta e a mesma prova de uso.
**Ameaça.** Participa quem já confia na própria casa.
**O que mudaria a conclusão.** Erro abaixo de 2% em quase todas tornaria inútil metade dos cuidados desta aula.
:::

::: aberto Refinar aos poucos piora também na nuvem?
**Por que está aberto.** Meyer e Schmidt mostraram o efeito em fábricas simuladas, com uma estrutura de custos específica, e outros estudos do mesmo tipo tratam a relação entre desenho e erro como dependente do ambiente [@meyer2025; @balakrishnan2011].
**Como investigar.** Refazer a simulação com custos de nuvem: poucas cobranças enormes, muitas pequenas, parte dividida entre consumidores.
**Ameaça.** O resultado depende da distribuição escolhida. Use faturas reais sem identificação.
**O que mudaria a conclusão.** Se o refinamento sempre ajudar com dados de nuvem, é suficiente seguir a ordem do maior para o menor.
:::

::: aberto De quem é o gasto que um agente de IA decidiu fazer?
**Por que está aberto.** Um artigo de novembro de 2026, ainda sem revisão por pares, sustenta que uma etiqueta identifica um time ou uma carga, e não a transação que provocou a chamada, e que a fatura não contém o dado que falta [@acharya2026, p. 3-4].
**Como investigar.** Registrar a cadeia de chamadas com um identificador do pedido original e comparar três donos possíveis: quem pediu, quem programou, quem opera.
**Ameaça.** O registro da cadeia pode guardar dados pessoais de quem pediu.
**O que mudaria a conclusão.** Se os três donos coincidirem em quase todo o gasto, a etiqueta atual serve.
:::

## Quatro ideias para levar
**Dono de quê?** Causa, controle e benefício são três perguntas. Escreva qual delas o relatório responde.

**Cobertura não é acerto.** Uma sai do painel, a outra sai de perguntar. Pergunte com um sorteio pelo valor.

**A sobra é uma medida.** Espalhada, ela vira erro na conta de alguém. À vista, ela diz quanto falta saber.

**Conserte erros de sinais opostos juntos.** Anote a direção de cada erro, e avise quando um número for piorar antes de melhorar.
