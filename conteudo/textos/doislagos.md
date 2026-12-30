# ideia
## O número é um contrato com quem lê
Joaquina abre o painel da Fonte Clara às oito da manhã e pergunta quanto a cidade consumiu ontem. Ela não perguntou de que sistema veio a resposta. A equipe de dados sabe que, naquela semana, metade dos bairros mora em um lugar e metade em outro. Se essa informação chega até Joaquina como um salto no gráfico, a migração vazou.

Durante uma troca de sistema, três coisas diferentes podem fazer o mesmo número mudar. Pode mudar o **conjunto de linhas** que entra na soma. Pode mudar a **regra** que transforma o fato em número. Pode mudar o **mundo**. O trabalho desta aula é impedir a primeira, medir a segunda e deixar passar só a terceira.

::: definicao Visão com duas origens, nesta aula
Uma consulta com nome que, para cada **fato do negócio** no intervalo coberto, devolve **uma e só uma** linha, tirada de uma de duas fontes, por uma regra que não olha para o valor da linha. A regra é a **rota**. O dia, a hora ou o ciclo em que um pedaço dos dados passa a ser lido da outra fonte é o **corte de leitura**.
:::

Três pontos dessa definição evitam a maior parte dos acidentes. "Fato do negócio" obriga a dizer o que uma linha representa: um cliente em um dia, uma entrega, uma leitura do medidor. "Uma e só uma" são duas exigências, e quase toda equipe confere só a primeira. "Não olha para o valor" proíbe escolher a fonte que deu o número mais bonito.

O corte de leitura também não precisa coincidir com o corte da operação. O cliente pode passar a ser atendido pelo sistema novo na terça às 14h, e o painel pode ler do novo a partir de quarta-feira. São duas decisões, com dois donos. Quem manda em cada dado enquanto isso é assunto de [aula:fonteverdade].

## As três condições vieram da estatística, antes do painel
Somar subtotais parece aritmética. Em 1997, Hans Lenz e Arie Shoshani trataram o assunto como um problema de correção: quando um total calculado a partir de partes é igual ao total calculado a partir dos fatos? O artigo original não abriu para nós. Marouane Hachicha, Chantola Kit e Jérôme Darmont, da Universidade de Lyon, contam a história e listam as três condições dele: as hierarquias precisam ser **estritas**, precisam ser **completas**, e a operação precisa **fazer sentido** para aquela medida [@hachicha2013, p. 2-3].

Traduza para a nossa visão. As duas partes são os grupos, e a soma geral é o andar de cima.

| Condição | Na visão com duas origens | O defeito que ela evita |
|---|---|---|
| Estrita | Nenhum fato está nas duas partes | Contar em dobro |
| Completa | Todo fato está em alguma parte | Perder em silêncio |
| Compatível | A operação pode ser refeita a partir das partes | Somar clientes distintos, somar médias |

Eric Simon e colegas, da SAP e da Sorbonne, levaram a ideia para as ferramentas em que qualquer pessoa junta tabelas com o mouse. Na proposta deles, unir duas tabelas de análise só é uma operação válida quando os conjuntos de chaves das duas **não têm nenhum elemento em comum** [@simon2021, p. 18]. Repare no que isso diz do `UNION ALL` escrito às pressas: o banco aceita, a sintaxe está certa, e a tabela resultante não tem significado.

## Quem vive com duas origens para sempre
Há empresas em que as duas fontes nunca viram uma, porque a separação é o projeto. Elas resolveram o nosso problema em produção, e vale copiar.

O **Pinot** nasceu no LinkedIn para responder a consultas analíticas de centenas de milhões de pessoas. Uma tabela híbrida dele junta uma parte carregada em lote e outra alimentada em tempo real, e as duas **se sobrepõem de propósito**. Quando chega uma pergunta, o sistema a reescreve em duas: a parte de lote responde pelo que veio antes de uma fronteira no tempo, e a de tempo real, pelo que veio dali em diante [@im2018, p. 587]. A sobreposição é folga. A fronteira é o que impede a soma dobrada.

O **Summingbird**, do Twitter, fez parecido com contagens por lote. O programa consulta primeiro o resultado em lote, descobre até onde ele vai e completa com os pedaços recentes [@boykin2014, p. 1448]. Os autores perceberam que isso só funciona para operações que podem ser feitas em pedaços e juntadas em qualquer agrupamento. Soma serve. Máximo serve. Uma conta em que cada passo depende do anterior, em geral, não [@boykin2014, p. 1445 e 1449].

Na migração, a sobreposição também existe, com outro nome: carga inicial, sombra, espelho. A lição dos dois sistemas é a mesma. **Guarde a sobreposição e tire dela o direito de ser somada.** É ela que permite comparar as duas fontes, e comparar é o que vai salvar o histórico mais adiante.

## O que fica nas aulas vizinhas
Copiar o banco sem perder mudanças está em [aula:migrarbanco]. Comparar respostas sem afetar clientes, em [aula:sombra]. Juntar tabelas sem multiplicar linhas, em [aula:joindup]. Resolver dois números para a mesma pergunta, em [aula:conflitonumero]; combinar uma definição, em [aula:glossario]. Quanto custa manter os dois lados, em [aula:dualrun]. Aqui fica o que nenhuma responde: como um número atravessa a troca inteira, e o que fazer quando ele não consegue.

# imagine
## O que o caderno do campeonato mostra e o que ele esconde
**Onde acerta.** A tabela final não rasga nenhum caderno. Os dois continuam inteiros, e a linha divisória diz qual página conta. Quem achar um erro no velho ainda consegue consultá-lo.

**Onde engana.** Um campeonato troca de caderno em uma data só. A migração troca cliente por cliente, e cada um tem a sua linha divisória. Pense em vinte campeonatos, cada um trocando em uma rodada diferente, com uma classificação geral por cima. A linha divisória vira uma **tabela** de linhas, e essa tabela passa a ser a peça mais delicada do conjunto.

**O que esconde.** Os dois cadernos podem contar coisas diferentes. Suponha que o velho creditava o gol contra ao jogador que chutou, e o novo, ao time adversário. A linha divisória está perfeita, ninguém conta em dobro, e o artilheiro muda no meio da temporada. O resto da aula se divide entre esses dois problemas: a linha e a régua.

# preveja
## Cinco apostas que parecem seguras
Antes de ler a coluna da direita, cubra-a e responda. Cada linha é uma frase que alguém diz em uma reunião de migração.

| A aposta | O que costuma acontecer |
|---|---|
| "Se o total bateu, a união está certa." | Uma linha dobrada e outra perdida se compensam. O total é o teste mais fraco que existe. |
| "Repetição a gente tira com `UNION`." | Ele tira a repetição verdadeira e deixa a falsa. O experimento está logo abaixo. |
| "Quem não está na tabela de rota fica no antigo." | A junção apaga a pessoa dos **dois** lados, sem mensagem. |
| "A data é a mesma nos dois sistemas." | O campo tem o mesmo nome. Um guarda a hora local; o outro, a de Greenwich. |
| "O histórico foi migrado, então a comparação com o ano passado continua." | As linhas foram. A regra que as produziu talvez não. |

As cinco têm um traço comum, e esta leitura é da aula: em todas, o defeito **não produz erro**. Produz um número plausível. Um programa que para às três da manhã acorda alguém. Um total 2% maior vai para o slide.

## O `UNION` erra para os dois lados de uma vez
O texto curto da aula avisa que `UNION` só funciona se os valores forem idênticos. Dá para ver o estrago inteiro com cinco linhas. No sistema antigo, o cliente 2 recebeu duas entregas iguais de 20 litros no dia 2, e as duas são reais. No novo, a cópia do cliente 1 chegou com um litro a mais no dia 2.

```sql rodar
create table antigo(cliente int, dia int, litros int);
insert into antigo values
(1,1,10),(1,2,10),(2,1,20),(2,2,20),(2,2,20);
create table novo(cliente int, dia int, litros int);
insert into novo values (1,1,10),(1,2,11);

select 'verdade' as conta, 80 as litros
union all
select 'union all', sum(litros)
from (from antigo union all from novo)
union all
select 'union', sum(litros)
from (from antigo union from novo)
order by litros;
```

O `UNION ALL` soma tudo e passa: 101. O `UNION` fica **abaixo** da verdade: 71. Ele apagou uma das duas entregas reais, menos 20, e manteve as duas versões do dia 2 do cliente 1, mais 11. O erro líquido é 9, e esconde dois erros de 20 e 11.

A causa é a pergunta que cada operador faz. O `UNION` pergunta "existe outra linha com estes mesmos valores?". Você precisava perguntar "existe outra linha sobre este mesmo fato?". Só a **chave** responde à segunda. É também um argumento para levar o identificador da entrega até a camada analítica, mesmo que nenhum gráfico o mostre.

# rodar
## Uma prova de duas linhas sobre a linha divisória
A visão da aula usa `<` de um lado e `>=` do outro. O motivo é mais forte do que "não repetir o dia do corte". O par de filtros decide sozinho se a visão está certa, para quaisquer dados.

::: teorema Uma origem para cada chave
Sejam $A$ e $N$ as duas fontes, com as mesmas chaves e no máximo uma linha por chave em cada uma. A visão reúne as linhas de $A$ que passam no filtro $P$ e as de $N$ que passam no filtro $Q$, e os dois filtros olham só para a chave. Então:

1. A visão não repete nenhuma chave, **sejam quais forem os dados**, se e só se nunca $P$ e $Q$ são verdadeiros para a mesma chave.
2. A visão não perde nenhuma chave que exista nas duas fontes se e só se, para toda chave, $P$ ou $Q$ é verdadeiro.
3. Se as duas coisas valem e a fonte escolhida tem a linha, a visão tem exatamente uma linha por chave, e toda soma sobre ela conta cada fato uma vez.
:::

::: demonstracao
(1) Se $P$ e $Q$ nunca são verdadeiros juntos, uma chave $k$ entra no máximo por um lado, e cada lado contribui com no máximo uma linha. Na outra direção, se para alguma chave $k$ os dois são verdadeiros, ponha uma linha com essa chave em cada fonte: a visão a repete. (2) Se $P(k)$ ou $Q(k)$ é verdadeiro e as duas fontes têm $k$, a linha entra por um dos lados. Se para alguma chave os dois falham, ponha $k$ nas duas fontes: ela some. (3) Junte os dois itens: exatamente um filtro vale para cada $k$, a fonte escolhida tem uma linha com $k$, e ela aparece uma vez. Uma soma sobre a visão é, então, uma soma sobre as chaves.
:::

Duas palavras do enunciado merecem lupa. "**Se a fonte escolhida tem a linha**": a prova não garante que a carga chegou. Uma rota perfeita que aponta para uma tabela vazia devolve zero. "**No máximo uma linha por chave**": se o antigo já repetia linhas, a visão repete junto. A rota não limpa a fonte.

E uma terceira, escondida: "$P$ ou $Q$ é verdadeiro". Em SQL, uma comparação tem três respostas possíveis.

## O nulo que apaga alguém dos dois lados
`dia < corte` e `dia >= corte` são opostos quando o corte existe. Se ele é nulo, as duas comparações dão **desconhecido**, e o filtro só deixa passar o que é verdadeiro. O item 2 do teorema falha, e a pessoa desaparece. A teoria está em [aula:null]. O efeito está aqui. O cliente 3 foi cadastrado na rota sem data, "para preencher depois". O cliente 4 entrou na semana passada e ninguém o pôs na rota.

```sql rodar
create table rota(cliente int, corte int);
insert into rota values (1, 3), (2, 999), (3, null);
create table antigo(cliente int, dia int, litros int);
insert into antigo values
(1,1,10),(1,2,10),(1,3,10),(2,1,20),(2,2,20),(2,3,20),
(3,1,5),(3,2,5),(3,3,5),(4,1,8),(4,2,8),(4,3,8);
create table novo(cliente int, dia int, litros int);
insert into novo values
(1,1,10),(1,2,10),(1,3,10),(2,3,20);
create view consumo as
select a.*, 'antigo' as origem
from antigo a join rota r using (cliente)
where a.dia < r.corte
union all
select n.*, 'novo' as origem
from novo n join rota r using (cliente)
where n.dia >= r.corte;

select 'antes da migração' as conta, sum(litros) as litros
from antigo
union all
select 'na visão', sum(litros) from consumo;
```

Faltam 39 litros: 15 do cliente 3 e 24 do cliente 4. Nenhuma linha está repetida, então a conferência de duplicados da aula curta dá zero e todo mundo comemora.

Há duas saídas, e elas dizem coisas diferentes. Trocar a junção por `LEFT JOIN` com um valor padrão ("sem rota quer dizer antigo") mantém o painel de pé. Proibir nulo na coluna e fazer a carga falhar quando aparece um cliente sem rota expõe o buraco. Use as duas: a primeira na visão, para o número não cair, e a segunda como alarme. Só a primeira tem um risco. Um cliente **novo**, que já nasceu no sistema novo, cairia no padrão "antigo" e sumiria do mesmo jeito.

## Cinco perguntas que a visão responde sobre si mesma
O teorema vira um conjunto de conferências. Cada uma tem de devolver **zero**, todo dia, antes de o painel abrir. O exemplo usa a mesma visão, com a rota ainda defeituosa.

```sql rodar
create table rota(cliente int, corte int);
insert into rota values (1, 3), (2, 999), (3, null);
create table antigo as
select c as cliente, d as dia, [10,20,5,8][c] as litros
from range(1,5) t(c), range(1,4) u(d);
create table novo as
from (values (1,1,10),(1,2,10),(1,3,11),(2,3,20))
  t(cliente, dia, litros);
create view consumo as
select a.* from antigo a join rota r using (cliente)
where a.dia < r.corte
union all
select n.* from novo n join rota r using (cliente)
where n.dia >= r.corte;

select 'chave repetida' as conferencia, count(*) as achados
from (select 1 from consumo group by cliente, dia
      having count(*) > 1)
union all
select 'chave perdida', count(*)
from (select cliente, dia from antigo
      except select cliente, dia from consumo)
union all
select 'cliente sem rota', count(distinct cliente)
from antigo anti join rota using (cliente)
union all
select 'rota sem data', count(*) from rota where corte is null
union all
select 'valor diferente na sobreposição', count(*)
from antigo a join novo n using (cliente, dia)
where a.litros <> n.litros;
```

A segunda conferência diz **que** falta. A terceira e a quarta dizem **por quê**: seis chaves perdidas, três de cada cliente mal cadastrado. A quinta olha para a sobreposição guardada e encontra um dia em que as fontes discordam. Ela não acusa ninguém ainda; as causas possíveis de uma diferença estão em [aula:sombra].

A segunda conferência tem prazo de validade. Ela compara com o antigo, e um dia o antigo para de receber dados. A partir daí, troque a lista de referência por um **calendário**: os clientes ativos multiplicados pelos dias em que deveriam ter leitura. Montar esse calendário dá trabalho, porque obriga a decidir o que é um cliente ativo. É trabalho que a empresa vai aproveitar depois da migração.

```svg alt="Quatro faixas de clientes ao longo do tempo. Em cada uma, a parte azul é lida do antigo e a verde do novo, com a mudança em dias diferentes. A faixa do cliente 3 tem um buraco e a do cliente 4 tem um trecho coberto pelos dois" legenda="Cada linha é um cliente. Azul: lido do antigo. Verde: lido do novo. As duas primeiras estão certas, com cortes em dias diferentes. A terceira tem um dia sem dono; a quarta, um dia com dois. O total pode bater mesmo assim."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="132" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="188" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="244" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="300" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="356" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="96" y="28" font-size="15" fill="#a9b7c6" text-anchor="end">dia</text><text x="96" y="64" font-size="15" fill="#e6edf3" text-anchor="end">cliente 1</text><rect x="106" y="42" width="108" height="32" rx="4" fill="#6aaeff"/><rect x="218" y="42" width="164" height="32" rx="4" fill="#34d399"/><text x="96" y="110" font-size="15" fill="#e6edf3" text-anchor="end">cliente 2</text><rect x="106" y="88" width="220" height="32" rx="4" fill="#6aaeff"/><rect x="330" y="88" width="52" height="32" rx="4" fill="#34d399"/><text x="96" y="156" font-size="15" fill="#e6edf3" text-anchor="end">cliente 3</text><rect x="106" y="134" width="108" height="32" rx="4" fill="#6aaeff"/><rect x="274" y="134" width="108" height="32" rx="4" fill="#34d399"/><text x="96" y="202" font-size="15" fill="#e6edf3" text-anchor="end">cliente 4</text><rect x="106" y="180" width="164" height="15" rx="4" fill="#6aaeff"/><rect x="218" y="197" width="164" height="15" rx="4" fill="#34d399"/><rect x="218" y="134" width="52" height="32" rx="4" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="5 4"/><rect x="215" y="177" width="58" height="38" rx="4" fill="none" stroke="#f472b6" stroke-width="2.5"/><text x="244" y="155" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">0</text><text x="244" y="236" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">2 ×</text><rect x="20" y="250" width="16" height="14" rx="3" fill="#6aaeff"/><text x="42" y="263" font-size="15" fill="#a9b7c6" text-anchor="start">antigo</text><rect x="104" y="250" width="16" height="14" rx="3" fill="#34d399"/><text x="126" y="263" font-size="15" fill="#a9b7c6" text-anchor="start">novo</text><text x="196" y="263" font-size="15" fill="#facc15" text-anchor="start">0: sem dono</text><text x="296" y="263" font-size="15" fill="#f472b6" text-anchor="start">2 ×: dobro</text></svg>
```

## Do lado de fora, o corte parece uma data; por dentro, é um relógio
Falta decidir **qual** data a rota compara. Todo fato analítico carrega pelo menos duas. Tyler Akidau e colegas, do Google, separam a hora em que o evento aconteceu da hora em que o sistema o observou. A primeira quase nunca muda; a segunda muda a cada passagem [@akidau2015, p. 1794].

Na migração, a diferença é cruel. A carga inicial grava, no sistema novo, três anos de histórico com a **hora de carga de sábado passado**. Se a rota comparar a data de carga, o histórico inteiro cai no lado "depois do corte" e entra na soma. É a versão mais comum da soma dobrada, e o nome da coluna ajuda a enganar: `criado_em`.

A regra: a rota compara uma data que **nasceu com o fato e viajou com ele**. Data da leitura, da entrega, da competência. Se as duas fontes não têm um campo assim com o mesmo significado, a primeira tarefa do projeto é criar um.

## Três horas de fuso, três horas em dobro
Agora suponha que a data é a certa e que os dois sistemas a guardam de jeitos diferentes. O antigo grava a hora de Brasília. O novo grava em UTC, três horas à frente, que é um bom padrão. O corte é "meia-noite do dia 10".

```sql rodar
create table rota(cliente int, corte timestamp);
insert into rota values (1, '2026-03-10 00:00');
create table antigo(id int, cliente int, hora timestamp);
insert into antigo values
(1, 1, '2026-03-09 15:00'),
(2, 1, '2026-03-09 22:30'),
(3, 1, '2026-03-10 08:00');
create table novo as
select id, cliente, hora + interval 3 hour as hora
from antigo;

with v as (
  select id, 'antigo' as origem
  from antigo join rota using (cliente) where hora < corte
  union all
  select id, 'novo'
  from novo join rota using (cliente) where hora >= corte
)
select id, count(*) as vezes,
       string_agg(origem, ' e ' order by origem) as origens
from v group by id order by id;
```

A entrega 2 aconteceu às 22h30 do dia 9. No antigo, isso é antes do corte. No novo, está escrito 1h30 do dia 10, depois do corte. Entrou duas vezes, com filtros impecáveis.

::: teorema A largura da faixa dobrada
O mesmo fato, ocorrido no instante $t$, está gravado como $t$ em uma fonte e como $t+h$ na outra, com $h$ constante. A visão lê da primeira o que está antes do corte $c$ e da segunda o que está em $c$ ou depois. Se $h>0$, os fatos com $c-h \le t < c$ entram duas vezes. Se $h<0$, os fatos com $c \le t < c-h$ não entram nenhuma vez. Fora dessas faixas, cada fato entra uma vez.
:::

::: demonstracao
Um fato entra pela primeira fonte quando $t<c$ e pela segunda quando $t+h \ge c$, isto é, $t \ge c-h$. Com $h>0$, vale $c-h<c$, e as duas condições são verdadeiras juntas exatamente em $[c-h, c)$; em qualquer outro ponto vale exatamente uma. Com $h<0$, vale $c-h>c$, e as duas são falsas exatamente em $[c, c-h)$.
:::

A conta explica por que o defeito passa na conferência. Em uma migração de vinte ondas, cada grupo repete três horas, em uma data diferente. No fim, a base inteira contou três horas a mais, espalhadas por vinte dias. Nenhum dia parece estranho o bastante. Com o sinal contrário, faltam três horas de cada grupo, e falta é ainda mais difícil de ver do que sobra.

O remédio tem três linhas. Converta **antes** de comparar, em uma camada só, e nunca dentro do filtro. Guarde o corte com o fuso escrito. E teste a visão com um fato inventado às 23h do dia anterior ao corte de cada onda, porque o caso das 15h passa sempre.

## Não corte no último dia; corte no último dia fechado
A documentação do Pinot tem um detalhe que parece excesso de zelo. A fronteira não é o fim dos dados em lote. É o fim **menos um dia**, ou menos uma hora, quando a carga é de hora em hora [@pinotfronteira]. A leitura desta aula: o último pedaço carregado pode estar incompleto, e é melhor lê-lo da outra fonte, que já o tem.

O Twitter encontrou o mesmo problema por outro caminho. Mensagens geradas no fim de uma hora apareciam na pasta da hora seguinte. A solução foi processar uma janela móvel de duas horas e descartar o que não pertencia ao lote; na experiência deles, a parte que atrasava mais de uma hora era desprezível [@boykin2014, p. 1448].

Aplicado à Fonte Clara: se as leituras de um dia terminam de chegar às 10h do dia seguinte, o corte de leitura anunciado na quarta-feira usa, no máximo, a terça **depois das 10h**. Meça o atraso antes de escolher a margem. A consulta é uma linha: para cada fato, a diferença entre a hora de chegada e a hora do evento, e depois o percentil 99, que [aula:percentil] explica.

Há uma pegadinha de quem copia exemplo. O artigo de 2018 descreve a fronteira como "antes" de um lado e "a partir de" do outro [@im2018, p. 587]. A documentação atual escreve "até, inclusive" de um lado e "depois de" do outro [@pinotfronteira]. As duas formas estão certas, pelo teorema. Quem pega metade de cada uma conta a fronteira duas vezes, ou nenhuma. **Escreva os dois filtros na mesma tela, na mesma hora.**

## A correção que chega depois da troca
No dia 20, um técnico descobre que a leitura do cliente 1 no dia 2 estava errada: eram 14 litros, e não 10. O dia 2 é anterior ao corte, então a visão o lê do antigo. Mas o cliente 1 já é atendido pelo novo, e é no novo que o técnico digita. A visão continua mostrando 10.

O teorema não foi violado. Há uma linha só, da fonte que a rota mandou. O que mudou foi a hipótese escondida de que **o passado está quieto**. Leituras refeitas, estornos, cancelamentos e notas corrigidas mexem em dias antigos por semanas.

Há três respostas, e a pior é não escolher.

| Escolha | Ganha | Custa |
|---|---|---|
| Toda correção de dia antigo é feita no antigo, mesmo depois da troca | A visão não muda | Alguém mantém acesso e treino no sistema que vai sair |
| O novo grava a correção e a devolve ao antigo | A pessoa usa uma tela só | Uma cópia de volta para construir e vigiar |
| A correção vira um **lançamento próprio**, com o dia do fato e o dia do registro, e a visão o soma | Fica o histórico de quem corrigiu o quê | A visão ganha uma terceira parte, e a chave muda |

A terceira é a que melhor envelhece, na opinião desta aula, porque separa o que se soube no dia do que se soube depois. Ela também obriga a refazer a definição da linha: deixa de ser "o consumo do cliente no dia" e passa a ser "um registro sobre o consumo do cliente no dia". O teorema volta a valer com a chave nova.

Antes de escolher, conte. Quantas correções por mês atingem dias anteriores a 30 dias? Se são três, um combinado com a operação resolve. Se são três mil, você acabou de descobrir um requisito da migração.

# linhas
## Linhas 3 e 7: a rota precisa saber voltar
A tabela `rota` da aula guarda um dia por cliente. Isso descreve uma viagem só de ida. No mês 3 da migração, o faturamento do cliente 2 falha no sistema novo, e ele volta para o antigo por duas semanas. Um único dia não consegue contar essa história.

A saída é guardar **períodos**. O padrão SQL de 2011 criou regras para isso e adotou uma convenção que vale mesmo em um banco sem o recurso: o período inclui o começo e **não inclui o fim** [@kulkarni2012, p. 35]. É a mesma ideia do `<` e do `>=`, agora com nome. O fim de um período é igual ao começo do próximo, e nenhum instante fica sem dono ou com dois.

| cliente | início | fim | origem |
|---|---|---|---|
| 2 | dia 1 | dia 2 | antigo |
| 2 | dia 2 | dia 3 | novo |
| 2 | dia 3 | aberto | antigo |

::: lema Quando uma lista de períodos cobre tudo uma vez
Ordene os períodos de um cliente pelo início, cada um com início menor que o fim. Eles cobrem cada instante, do primeiro início ao último fim, exatamente uma vez se e só se o fim de cada período é igual ao início do seguinte.
:::

::: demonstracao
Se os fins e os inícios coincidem, os intervalos $[a_1,a_2), [a_2,a_3), \dots$ são vizinhos, sem ponto comum e sem espaço no meio: cada instante cai em um só. Suponha agora que, em algum lugar, o próximo início é **menor** que o fim. Os instantes a partir desse início e antes do fim pertencem aos dois períodos, e há repetição. Suponha que o próximo início é **maior** que o fim. Nos instantes entre os dois, só um período mais antigo poderia estar valendo. Ele teria começado antes do período anterior e acabado depois dele, e os dois valeriam juntos: repetição. Se não há esse período, há um buraco.
:::

O lema vira uma consulta que cabe na rotina da madrugada. O cliente 2 foi e voltou. O 3 e o 4 têm defeito.

```sql rodar
create table rota(cliente int, inicio int, fim int, origem text);
insert into rota values
(1, 1, 3, 'antigo'), (1, 3, 999, 'novo'),
(2, 1, 2, 'antigo'), (2, 2, 3, 'novo'), (2, 3, 999, 'antigo'),
(3, 1, 3, 'antigo'), (3, 4, 999, 'novo'),
(4, 1, 4, 'antigo'), (4, 3, 999, 'novo');

select cliente, fim as acaba, proximo as recomeca,
       case when proximo > fim then 'buraco'
            when proximo < fim then 'dobro' end as defeito
from (
  select *, lead(inicio) over
    (partition by cliente order by inicio) as proximo
  from rota)
where proximo <> fim
order by cliente;
```

A rota com períodos traz uma pergunta que a data única escondia: **o dado do dia 2 do cliente 2, produzido no sistema novo, fica valendo depois da volta?** Tecnicamente, as duas respostas são possíveis. Se o antigo recebeu o espelho daquele dia, dá para corrigir a rota e fingir que ele nunca saiu. Se não recebeu, o dia 2 só existe no novo, e a rota precisa continuar apontando para lá. Escreva a escolha. Daqui a um ano, alguém vai perguntar por que aquele cliente tem um dia de outra cor.

Uma recomendação desta aula, sem estudo por trás: a rota só recebe linhas novas. Corrigir um período cria uma versão, com a hora e o nome de quem corrigiu. Assim dá para responder "o que o painel mostrava na segunda-feira passada?", que é uma pergunta diferente de "o que vale hoje para a segunda-feira passada?".

## Linha 9: a soma atravessa, a contagem não
A linha 9 soma litros por origem, e a soma das partes dá o total. Troque `sum(litros)` por "quantos clientes" e a propriedade some.

```sql rodar
create table consumo as
select * from (values
(1,1,10,'antigo'),(1,2,10,'antigo'),(1,3,10,'novo'),
(2,1,20,'antigo'),(2,2,20,'antigo'),(2,3,20,'antigo')
) t(cliente, dia, litros, origem);

select coalesce(origem, 'total') as origem,
       sum(litros) as litros,
       count(distinct cliente) as clientes,
       round(avg(litros), 1) as media
from consumo
group by rollup(origem)
order by consumo.origem nulls last;
```

Os litros fecham: 80 mais 10 dá 90. Os clientes não: 2 mais 1 não dá 2. O cliente 1 está nas duas origens, porque mudou no meio do período. A média também não: a média de 16 e 10 é 13, e a verdadeira é 15.

É a terceira condição da tabela do começo, a compatibilidade. Ela aparece com força na migração porque o painel de acompanhamento costuma mostrar os números **por origem**, e alguém sempre soma as duas colunas. A prova geral sobre pessoas distintas está em [aula:glossario].

| Medida | Dá para juntar os pedaços? | O que guardar em cada origem |
|---|---|---|
| Soma, contagem de linhas, máximo, mínimo | Sim, direto | O próprio valor |
| Média, taxa, proporção | Sim, refazendo a conta | O numerador e o denominador |
| Clientes distintos | Não a partir dos totais | A lista de chaves |
| Mediana, percentil | Não a partir dos totais | As linhas, ou um resumo próprio para isso |

A última coluna é uma decisão de desenho. Se o antigo vai ser desligado e só vão sobrar totais mensais, quem quiser a mediana do ano retrasado não terá como. **Escolha o que congelar pela medida mais exigente, e não pela mais pedida.**

## Linha 2: a coluna `origem` conta quanto falta, e a quem culpar
A marca de origem serve para investigar. Ela também cria um risco social. Com a coluna à vista, "o novo está dando menos" vira argumento em reunião, quando o que há é um grupo de clientes diferente em cada lado.

Os primeiros a migrar nunca são um sorteio. Costumam ser os menores, os internos, os que reclamam menos. Comparar a média do novo com a do antigo compara **esses clientes** com os outros. Uma comparação honesta usa o mesmo cliente nas duas fontes, na sobreposição, ou o mesmo cliente antes e depois, contra quem não mudou. Como escolher o grupo para que isso seja possível está em [aula:coorte].

Mostre a origem para quem investiga e para quem audita. No painel da diretoria, ela vira uma nota de rodapé com a parte migrada, e daqui a pouco você verá por que essa parte precisa aparecer.

## A régua mudou aos poucos, e o gráfico mostrou crescimento
Até aqui, os dois lados mediam a mesma coisa. Agora o caso difícil. O medidor novo da Fonte Clara registra vazões muito baixas que o velho não via. Para o mesmo cliente, no mesmo dia, o novo marca 4% a mais. Ninguém gastou mais água.

Se todos migrassem em uma noite, o gráfico daria um degrau de 4%, e alguém perguntaria. Com ondas, a parte migrada sobe devagar. As frações abaixo, de 10%, 40%, 70% e 100%, são as que a Austrália usou entre outubro de 2003 e agosto de 2004, quando passou a fazer com computador as entrevistas da sua pesquisa mensal de emprego [@brakel2017, p. 9]. O consumo real fica parado em 100.

```sql rodar
create table migrados(mes int, parte double);
insert into migrados values
(0, 0), (1, 0.1), (2, 0.4), (3, 0.7), (4, 1);

select mes,
       cast(100 * parte as int) as "% no novo",
       100.0 as "consumo real",
       round(100 * (1 - parte) + 104 * parte, 1) as publicado
from migrados
order by mes;
```

O publicado sobe todo mês, sem salto. É uma **tendência**, com a aparência de um negócio saudável. Um detector de anomalia não dispara. A diretoria compra mais bombas.

::: teorema A régua que muda em ondas vira tendência
No período $t$, o consumo verdadeiro é $X_t$, e a parte dele que já é lida do sistema novo é $p_t$. O novo mede cada unidade com um acréscimo proporcional $\delta$. O número publicado é
$$ M_t = X_t\,(1+\delta\,p_t) $$
e o crescimento publicado entre $0$ e $t$ é
$$ \frac{M_t}{M_0} = \frac{X_t}{X_0}\cdot\frac{1+\delta\,p_t}{1+\delta\,p_0}. $$
Com $p_0=0$, o exagero no fator de crescimento é exatamente $\delta\,p_t$.
:::

::: demonstracao
A parte lida do antigo contribui com $(1-p_t)X_t$. A lida do novo, com $p_tX_t(1+\delta)$. A soma é $X_t(1+\delta p_t)$. A razão entre dois períodos dá a segunda igualdade. Com $p_0=0$, o segundo fator é $1+\delta p_t$.
:::

O $p_t$ é a parte do **consumo**, e não a parte dos clientes. Se os primeiros a migrar são pequenos, "40% dos clientes" pode ser 12% dos litros. O painel de avanço da migração costuma mostrar o número errado para esta conta.

```svg alt="Gráfico do número publicado em cinco meses. A linha amarela sobe de 100 para 104 aos poucos, enquanto a linha azul tracejada do consumo real fica em 100. Uma linha rosa mostra o degrau que haveria se todos migrassem no mês 2" legenda="Azul: consumo real, parado. Amarelo: o publicado, com migração em ondas. Rosa: o mesmo efeito se todos mudassem no mês 2. O degrau faz alguém perguntar; a rampa parece crescimento. A escala começa em 99."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M62 202H374" stroke="#a9b7c6" stroke-width="2"/><path d="M62 172H374" stroke="#22303d" stroke-width="1.5"/><text x="52" y="177" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><path d="M62 112H374" stroke="#22303d" stroke-width="1.5"/><text x="52" y="117" font-size="15" fill="#a9b7c6" text-anchor="end">102</text><path d="M62 52H374" stroke="#22303d" stroke-width="1.5"/><text x="52" y="57" font-size="15" fill="#a9b7c6" text-anchor="end">104</text><path d="M62 172H358" stroke="#6aaeff" stroke-width="3" stroke-dasharray="7 6"/><path d="M62 169H210V49H358" stroke="#f472b6" stroke-width="2.5" fill="none" stroke-dasharray="3 5"/><path d="M62 172.0L136 160.0L210 124.0L284 88.0L358 52.0" stroke="#facc15" stroke-width="4" fill="none"/><circle cx="62" cy="172.0" r="5" fill="#facc15"/><text x="62" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><circle cx="136" cy="160.0" r="5" fill="#facc15"/><text x="136" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><circle cx="210" cy="124.0" r="5" fill="#facc15"/><text x="210" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><circle cx="284" cy="88.0" r="5" fill="#facc15"/><text x="284" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><circle cx="358" cy="52.0" r="5" fill="#facc15"/><text x="358" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="218" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">mês da migração</text><text x="330" y="163" font-size="15" fill="#6aaeff" text-anchor="middle">consumo real</text><text x="200" y="43" font-size="15" fill="#f472b6" text-anchor="end">de uma vez</text><text x="306" y="114.00000000000009" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">em ondas</text></svg>
```

A fórmula também é o conserto. Quem conhece $\delta$ e $p_t$ divide o publicado por $1+\delta p_t$ e recupera $X_t$. O $p_t$ sai da coluna `origem`. O $\delta$ precisa ser medido, e a única hora barata para medi-lo é **agora**, enquanto os dois lados ainda existem.

## Medir a diferença enquanto as duas réguas estão na mesa
Um instituto de estatística troca de método a cada poucos anos e não pode deixar a série quebrar. Jan van den Brakel, do instituto holandês, e Xichuan Zhang e Siu-Ming Tam, do australiano, reuniram décadas dessa prática. A primeira pergunta deles separa dois mundos [@brakel2017, p. 4].

**O dado bruto é o mesmo e só a conta mudou?** Então recalcule. Passe o passado pela regra nova, ou o presente pela regra velha. Não há o que estimar.

**O dado bruto é outro?** Medidor novo, tela nova, pergunta nova. Nenhuma conta sobre o passado traz o que o medidor velho não registrou. É preciso medir com os dois ao mesmo tempo, por um período, nas mesmas unidades.

A maior parte das trocas de plataforma analítica pertence ao primeiro mundo, e as equipes agem como se fosse o segundo. Se as leituras brutas foram guardadas, o "litro novo" de 2023 é uma consulta. Se só foram guardados os totais, virou arqueologia. Guardar o bruto durante a migração é barato perto do que ele evita.

Para o segundo mundo, a sobreposição que você guardou é o experimento. Os três clientes abaixo foram medidos pelos dois sistemas nos mesmos três dias.

```sql rodar
create table medida(cliente int, dia int, antigo int, novo int);
insert into medida values
(1,1,100,104),(1,2,110,115),(1,3,90,93),
(2,1,50,50),(2,2,40,40),(2,3,60,60),
(3,1,200,212),(3,2,210,223),(3,3,190,201);

select coalesce(cast(cliente as text), 'todos') as cliente,
       sum(antigo) as antigo, sum(novo) as novo,
       round(sum(novo) / sum(antigo), 3) as razao
from medida
group by rollup(cliente)
order by medida.cliente nulls last;
```

A razão geral, 1,046, não vale para ninguém. No cliente 2 não há diferença, e no 3 ela é de 6%. Se a primeira onda levar clientes como o 2, corrigir por 1,046 **cria** um erro onde não havia. A razão depende de quem é medido, e por isso o cálculo de $\delta$ precisa ser feito por grupo parecido, com gente suficiente em cada grupo. O critério para o tamanho vem antes da medida: qual é a menor diferença que mudaria uma decisão? [@brakel2017, p. 12]

Duas regras desses institutos servem inteiras para uma equipe de dados.

**Não mexa no novo durante a comparação.** Cada ajuste no sistema novo invalida o que já foi medido [@brakel2017, p. 11]. A tentação é grande, porque comparar mostra defeitos. Separe as fases: primeiro ajuste, com amostras pequenas; depois congele e meça.

**Decida se quer o tamanho ou a causa.** Se mudaram o medidor, a hora de leitura e o arredondamento, a comparação do conjunto mede o efeito total com menos dados. Para saber quanto cabe a cada um, é preciso testar combinações, o que gasta muito mais [@brakel2017, p. 11]. Para continuar a série, o total é suficiente. Para brigar com o fornecedor do medidor, não.

## Trezentos dias de medida podem valer trinta
"Temos dez dias de trinta clientes, são trezentas comparações." A frase conta linhas. O que a estimativa precisa é de **clientes diferentes**.

A diferença entre os medidores depende da casa: do vazamento lento, da caixa-d'água, do jardim. No mesmo cliente, ela se repete quase igual todo dia. Medir o décimo dia do cliente 3 ensina muito sobre o cliente 3 e quase nada sobre os outros.

A estatística tem uma conta para isso. Com $n$ clientes, $m$ dias cada um e semelhança $r$ entre dias do mesmo cliente, as $nm$ medidas valem o mesmo que
$$ n_{\text{útil}} = \frac{n\,m}{1+(m-1)\,r} $$
medidas independentes. A prova, com garagens no lugar de clientes, está em [aula:coorte].

Com $n=30$, $m=10$ e $r=0{,}9$, valor que supomos para a aula, o resultado é $300/9{,}1 = 33$. Dez vezes mais trabalho comprou três clientes.

Quantos clientes bastam, então? Suponha que a diferença varie de um cliente para outro com desvio de 5 pontos percentuais, e que você queira conhecer a média com margem de meio ponto, para cima ou para baixo, a 95%. A conta usual dá $(1{,}96 \times 5/0{,}5)^2 = 384$ clientes. Aceitando um ponto de margem, 96. Trinta clientes dão uma margem de 1,8 ponto, quase metade do efeito de 4% que se quer corrigir.

| Clientes medidos | Margem, em pontos | Serve para |
|---|---|---|
| 30 | 1,8 | Dizer se há diferença grande |
| 96 | 1,0 | Avisar a diretoria do tamanho do degrau |
| 384 | 0,5 | Converter números publicados |

Os dias a mais não são inúteis. Eles mostram se a diferença muda no fim de semana, na seca, no fim do mês. Isso é uma pergunta sobre o **tempo**, e merece o seu próprio plano. Para uma pergunta sobre os clientes, leve mais clientes.

## Mude a régua uma vez só, em um dia anunciado
Aqui está a ideia que mais economiza explicação, e ela veio do emprego na Holanda. Entre 2010 e 2012, a pesquisa holandesa passou por **duas** mudanças de método seguidas. Em vez de mostrar os dois solavancos, o instituto usou o período paralelo para publicar os números novos **no nível da régua antiga** durante os dois anos. No fim, trocou de nível uma única vez e refez o passado. O leitor enfrentou uma mudança só [@brakel2017, p. 30]. O primeiro solavanco escondido era de 55 mil desempregados a mais; o segundo, de 2 mil a menos [@brakel2017, p. 31].

Traduza para as vinte ondas da Fonte Clara:

1. Durante as ondas, a visão entrega o consumo **na definição antiga**. As linhas que vêm do novo passam por uma conversão, dividindo por $1+\delta$ do grupo, ou por um cálculo que o próprio sistema novo faz com a regra velha.
2. Ao lado, sem destaque, a visão entrega uma segunda coluna, na definição nova, para quem já quer se preparar.
3. Terminada a última onda, em uma data avisada com um mês de antecedência, a coluna principal passa a ser a nova. O histórico é refeito até onde der, e uma marca aparece no gráfico no ponto em que não deu.

```sql
-- As duas réguas na mesma visão. Exemplo para leitura.
select a.cliente, a.dia,
       a.litros            as litros_regra_antiga,
       a.litros * f.fator  as litros_regra_nova_estimado,
       'antigo'            as origem
from antigo a join rota r using (cliente)
join fator_do_grupo f using (grupo)
where a.dia < r.corte
union all
select n.cliente, n.dia,
       n.litros / f.fator, n.litros, 'novo'
from novo n join rota r using (cliente)
join fator_do_grupo f using (grupo)
where n.dia >= r.corte;
```

Esse trecho não roda aqui, porque faltam as tabelas. Repare na palavra `estimado` no nome da coluna. Um número convertido por um fator é uma estimativa, e quem o exporta para uma planilha perde a nota de rodapé. O nome da coluna viaja junto.

## Emendar duas séries é escolher o que sacrificar
E quando já é tarde? A empresa desligou o antigo, guardou só os totais, e as duas séries se encontram em um único ano. Ángel de la Fuente, do instituto de análise econômica de Barcelona, compara as duas emendas usuais. Uma mantém o **ritmo** da série velha e muda o nível de tudo. A outra mantém o **nível inicial** e muda o ritmo. As duas reescrevem a história, de jeitos diferentes [@fuente2010, p. 2].

O valor antigo de 2025 era 100. A régua nova, no mesmo ano, deu 110.

```sql rodar
create table antiga(ano int, valor double);
insert into antiga values
(2021, 80), (2022, 84), (2023, 90), (2024, 94), (2025, 100);

with ligacao as (select 110.0 / 100 as fator, 2021 as base)
select ano, valor as original,
       round(valor * fator, 1) as "mantém o ritmo",
       round(valor * fator ** ((ano - base) / 4), 1)
         as "mantém o começo"
from antiga, ligacao
order by ano;
```

As duas chegam a 110. Para 2021, uma diz 88 e a outra diz 80. O crescimento em quatro anos é de 25% na primeira e de 37,5% na segunda. Não é um detalhe: na economia espanhola, segundo o levantamento que ele cita, manter o ritmo eleva o produto de 1954 em mais de 30% [@fuente2010, p. 2].

Cada método carrega uma suposição sobre **quando o erro nasceu**. Manter o ritmo supõe que a régua velha sempre errou na mesma proporção. Manter o começo supõe que ela estava certa em 2021 e foi piorando [@fuente2010, p. 4]. O medidor da Fonte Clara, cego para vazão baixa, combina com a primeira. Um cadastro que foi ficando desatualizado combina com a segunda. A pergunta deixa de ser estatística e passa a ser histórica, e quem responde é a pessoa que operava o medidor.

::: teorema Nenhuma emenda preserva tudo
A série velha vale $x_T$ no ponto de encontro, e a nova, $y_T \ne x_T$. Os valores são positivos. Uma correção que transforma cada valor velho $x$ em $g(x)$, com $g(x_T)=y_T$, e que preserva todas as **razões** com o ponto de encontro é $g(x)=x\,y_T/x_T$. Uma que preserva todas as **diferenças** é $g(x)=x+y_T-x_T$. As duas só coincidem em $x=x_T$. Logo, se a série teve algum valor diferente do último, não há correção que preserve crescimento percentual e crescimento absoluto ao mesmo tempo.
:::

::: demonstracao
Preservar a razão com o ponto de encontro é exigir $g(x)/y_T = x/x_T$, o que determina $g$. Preservar a diferença é exigir $g(x)-y_T = x-x_T$, o que também a determina. Iguale as duas: $x\,y_T/x_T = x + y_T - x_T$, ou $x\,(y_T-x_T)/x_T = y_T-x_T$. Como $y_T \ne x_T$, resta $x=x_T$.
:::

O Brasil tem um exemplo feito com cuidado. A pesquisa mensal de emprego do IBGE acabou em 2016 e foi substituída por outra, mais ampla. O próprio IBGE publicou, um ano antes, um quadro com as diferenças de método, e avisou que elas inviabilizam a comparação [@ibge2015, p. 2]. Sandro Sacchet de Carvalho, do Ipea, abre a sua nota dizendo que, **idealmente, não se deveria** juntar as duas em uma série só, e que muitos estudos precisam disso mesmo assim [@carvalho2016, p. 5]. Ele não emenda uma na outra diretamente. Usa uma terceira pesquisa, anual, para fixar o nível, e a mensal para dar o movimento dentro do ano. No fim, relata onde deu certo e onde não deu: a taxa de desemprego encaixou bem, e a de participação ficou com problemas em alguns trechos [@carvalho2016, p. 10-11].

Copie o método e copie a última página. Uma série emendada sem a lista dos trechos ruins é uma promessa maior do que a conta permite.

```svg alt="Gráfico de 2021 a 2025. A série antiga sobe de 80 a 100. A nova começa em 110 em 2025. Duas emendas chegam a 110: uma parte de 88 e a outra parte de 80" legenda="Azul: a série velha, como foi publicada. O ponto verde é a régua nova. Amarelo mantém o ritmo e começa em 88. Rosa mantém o começo, em 80, e cresce mais depressa. As duas são defensáveis, com suposições diferentes sobre quando o erro nasceu."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><path d="M58 206.0H366" stroke="#a9b7c6" stroke-width="2"/><path d="M66 187.2L136 168.4L206 140.2L276 121.4L346 93.2" stroke="#6aaeff" stroke-width="3.5" fill="none"/><path d="M66 149.6L136 128.9L206 97.9L276 77.2L346 46.2" stroke="#facc15" stroke-width="3.5" fill="none"/><path d="M66 187.2L136 158.9L206 119.6L276 88.7L346 46.2" stroke="#f472b6" stroke-width="3.5" fill="none" stroke-dasharray="8 5"/><circle cx="346" cy="46.2" r="7" fill="#34d399"/><circle cx="346" cy="93.2" r="5" fill="#6aaeff"/><circle cx="66" cy="149.6" r="5" fill="#facc15"/><circle cx="66" cy="187.2" r="5" fill="#f472b6"/><text x="56" y="154.6" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">88</text><text x="56" y="192.2" font-size="15" fill="#f472b6" text-anchor="end" font-weight="700">80</text><text x="360" y="51.19999999999999" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">110</text><text x="360" y="98.19999999999999" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">100</text><text x="150" y="88.5" font-size="15" fill="#facc15" text-anchor="middle">mantém o ritmo</text><text x="236" y="173.1" font-size="15" fill="#6aaeff" text-anchor="start">série velha</text><text x="150" y="62.650000000000006" font-size="15" fill="#a9b7c6" text-anchor="middle">duas emendas:</text><text x="296" y="196.6" font-size="15" fill="#f472b6" text-anchor="middle">mantém o começo</text><text x="66" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">2021</text><text x="136" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">2022</text><text x="206" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">2023</text><text x="276" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">2024</text><text x="346" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">2025</text></svg>
```

# quebre
## O salto de 56% é o defeito gentil
Somar os dois lados inteiros dá 140 em vez de 90. É um erro feio, e por isso é o menos perigoso: alguém liga para a equipe em dez minutos. Os defeitos desta parte são os que ficam.

| Defeito | O que o gráfico mostra | Quem percebe |
|---|---|---|
| Histórico inteiro dobrado | Salto grande no dia da carga | Qualquer pessoa |
| Faixa de fuso dobrada | Um pouco a mais, em muitas datas | Quase ninguém |
| Cliente sem rota | Queda pequena que não volta | O gerente daquele cliente, meses depois |
| Régua nova em ondas | Tendência | Quem calculou $\delta$ |
| Dobro e perda que se compensam | Nada | Quem confere por chave |

A última linha é o motivo de não aceitar "o total bateu" como prova. Dois erros do mesmo tamanho e de sinais contrários são raros por acaso. São comuns por construção: se a rota está um dia adiantada para um grupo e um dia atrasada para outro do mesmo tamanho, os dois quase se cancelam. A demonstração de quanto um saldo consegue esconder está em [aula:conflitonumero].

## O histórico que se quebra sem perder nenhuma linha
A equipe confere: mesmas linhas, mesmos litros, mesmas datas. O histórico foi migrado. Então a gerente da zona Norte abre o relatório do ano passado e o número dela é outro.

O sistema antigo guardava em que zona cada cliente estava em cada época. O novo recebeu o cadastro **atual**, com uma zona por cliente. O cliente 7 mudou da Norte para a Sul em julho.

```sql rodar
create table entrega(cliente int, mes int, litros int);
insert into entrega values
(7, 3, 100), (7, 5, 100), (7, 9, 100), (8, 3, 40), (8, 9, 40);
create table zona_antigo(cliente int, desde int, zona text);
insert into zona_antigo values
(7, 1, 'Norte'), (7, 7, 'Sul'), (8, 1, 'Sul');
create table zona_novo(cliente int, zona text);
insert into zona_novo values (7, 'Sul'), (8, 'Sul');

select zona, sum(antes) as "com histórico",
       sum(depois) as "com o cadastro atual"
from (
  select z.zona, litros as antes, 0 as depois
  from entrega e asof join zona_antigo z
    on e.cliente = z.cliente and e.mes >= z.desde
  union all
  select zona, 0, litros
  from entrega join zona_novo using (cliente))
group by zona order by zona;
```

O total é 380 dos dois jeitos. A zona Norte perdeu 200 litros do primeiro semestre, que foram parar na Sul. Nenhuma linha de consumo mudou. Mudou a tabela **ao lado**.

André Barbosa Rocha descreveu essa perda em dissertação na Paraíba, em 2000: quando o atributo é trocado no lugar, some o valor antigo, e com ele a possibilidade de comparar o que cada responsável vendeu na sua época [@rocha2000, p. 53]. Johann Eder e Christian Koncilia propuseram, um ano depois, guardar versões do próprio cadastro e **mapeamentos** entre elas, para que uma pergunta que atravessa vários períodos ainda tenha resposta correta. Lemos só o resumo [@eder2001]. As técnicas para guardar essas versões estão em [aula:scd].

Para a estrutura das tabelas, a escolha é parecida. Um levantamento de Wided Oueslati e Jalel Akaichi, da Tunísia, separa duas famílias: **evoluir** o esquema, passando os dados velhos para o formato novo, ou **versionar**, mantendo as duas estruturas com a sua história [@oueslati2010, p. 15]. Toda migração faz a primeira coisa por hábito. A segunda é a que permite responder "como isto era visto na época?".

Quatro lugares em que o histórico costuma se quebrar assim, na leitura desta aula:

- **O cadastro chega só no estado de hoje.** Zona, plano, gerente, categoria.
- **A chave muda.** O novo renumera clientes ou junta dois cadastros da mesma pessoa. Sem uma tabela de para-quem-foi, o cliente de 2022 e o de 2026 são estranhos.
- **A data de nascimento muda.** `cliente_desde` passa a ser o dia da carga. A empresa inteira tem três meses de idade, e toda análise de permanência recomeça.
- **O apagado some.** O antigo marcava contas encerradas; a carga trouxe só as ativas. O cancelamento histórico vai a zero, porque quem cancelou deixou de existir.

A última merece uma parada. É um viés conhecido: olhar só para quem sobreviveu. O painel novo mostra uma retenção maravilhosa no passado, e a retenção de hoje parece uma piora.

O teste para os quatro é o mesmo, e cabe em uma tarde. Pegue **três relatórios do ano passado, já impressos ou exportados**, e refaça cada um só com o sistema novo. Um por região, um de clientes novos por mês, um de cancelamento. O que não fechar diz qual história você perdeu, enquanto o antigo ainda está ligado para contar.

## Holanda, 2005: a régua trocada no pior momento
Até 2004, o instituto holandês media a criminalidade perguntando às pessoas se tinham sido vítimas, em entrevistas presenciais. Um corte de orçamento acabou com o módulo. Ele continuou como pesquisa separada, com parte das entrevistas por telefone e um questionário redesenhado. Não havia dinheiro para rodar as duas ao mesmo tempo, nem em tamanho pequeno.

O número de ocorrências estimadas subiu de forma forte e inesperada. O ministério responsável estava, naquele momento, com uma política firme para reduzir a criminalidade [@brakel2017, p. 7].

Pense na posição de quem apresenta esse gráfico. Pode ter havido mais crime. Pode ter havido só outra pesquisa. As duas explicações cabem no mesmo salto, e **nenhuma análise posterior separa as duas com a segurança que o período paralelo daria**. O instituto usou, pela primeira vez, um modelo de série temporal para tentar. Esse caminho supõe que o modelo descreve bem a evolução verdadeira: todo desvio na data da troca é atribuído à troca [@brakel2017, p. 18]. Um artigo anterior do mesmo autor, com colegas do instituto britânico, chama esse caminho de segunda melhor opção, para quando o período paralelo não cabe no orçamento, e aponta o defeito prático: a estimativa só melhora à medida que se acumulam meses novos [@brakel2008, p. 126].

O mais instrutivo veio depois. As mudanças seguintes daquela pesquisa foram **sempre** acompanhadas de um período paralelo pequeno. Em 2008, o desenho novo rodou com cerca de 6.500 pessoas ao lado das 19 mil do desenho regular [@brakel2017, p. 7]. Um terço do tamanho foi considerado suficiente, supondo que a diferença fosse parecida entre as regiões policiais.

É um bom argumento para levar a quem decide o orçamento. Você não precisa pagar por dois sistemas completos. Precisa de uma parte dos clientes, escolhida com critério, medida pelos dois lados.

::: limite O que o caso holandês não prova
É contado pelo próprio instituto, que tem interesse em mostrar que aprendeu. O artigo não diz quanto do salto foi crime e quanto foi método. E uma pesquisa por amostra tem um erro de sorteio que um medidor de água não tem. A semelhança está na estrutura do problema, e não nos números.
:::

## Mil conjuntos de dados, e uma frase que muda no caminho
A New Relic, empresa de monitoramento, publicou em abril de 2026 como trocou o seu armazém de dados por outro formato. Foram mais de mil conjuntos. A equipe escreveu nos dois lados ao mesmo tempo, exigiu igualdade **linha a linha**, sem amostra, antes de mudar qualquer consumidor, e mudou os consumidores aos poucos [@newrelic2026]. São três decisões que esta aula defende.

Leia o relato também como exercício de definição. No começo do texto, a economia de 35% a 52% é do gasto anual com a **plataforma de dados**. Mais adiante, a mesma faixa aparece como redução do gasto anual com o **fornecedor anterior** [@newrelic2026]. Não são a mesma coisa. Se parte do gasto só trocou de fornecedor, a segunda frase é verdadeira e a primeira não. O texto não traz a conta, então não sabemos qual vale.

E há o que o relato não conta, por ser um relato de sucesso escrito pela empresa que vende a ferramenta usada: quantas diferenças apareceram, quanto tempo durou a escrita dupla, o que foi feito com relatórios históricos. Igualdade linha a linha resolve o caso em que as duas plataformas recebem o **mesmo dado bruto**. A Fonte Clara, com medidores diferentes, não teria essa opção.

## Quando a metade recente não alcança a antiga
Os autores do Summingbird descrevem uma falha que toda visão com duas origens pode ter. Os resultados recentes ficam em memória por tempo limitado. Em condições normais, há folga entre o fim do lote e o começo do recente. Se o lote atrasa muito, por excesso de carga ou parada, a parte recente já expirou, e fica um **buraco** entre as duas. A consulta, então, falha [@boykin2014, p. 1448].

Repare na escolha deles: falhar. Um sistema menos cuidadoso somaria o que existe e devolveria um número menor. **Uma visão que não consegue cobrir o intervalo pedido deve dizer isso, e não responder com o que tem.** No painel, isso se traduz em uma linha: "dados completos até 9 de março, 23h59".

A falha oposta aparece quando a cópia e as mudanças andam juntas. Uma linha antiga, lida pela carga, chega depois de uma mais nova, e o cliente volta no tempo por alguns minutos. A equipe da Netflix trata esse caso como um requisito do seu sistema de captura, e o chama de viagem no tempo [@andreakis2020, p. 1]. A solução está em [aula:migrarbanco]. Na camada analítica, a defesa é ler por **versão** da linha, e não por ordem de chegada.

## A mesma regra, escrita duas vezes
Enquanto a migração dura, a regra "litros faturáveis" existe em dois programas. Alguém corrige um caso no antigo, porque é dele que sai a fatura de hoje, e anota para corrigir no novo depois.

O Twitter vivia isso de propósito, com uma versão da conta para o lote e outra para o tempo real. O artigo do Summingbird descreve a situação como a motivação do projeto: o mesmo programa escrito duas vezes e mantido em paralelo por tempo indefinido [@boykin2014, p. 1441]. A resposta deles foi escrever a regra **uma vez** e gerar as duas execuções a partir dela.

Poucas migrações podem fazer isso, porque os dois sistemas falam línguas diferentes. Dá para aproximar. Deixe nas duas fontes só o **dado bruto** e o estritamente local, e calcule a regra de negócio na camada analítica, em um lugar só, depois da visão. Quando a regra precisa mesmo morar nos dois lados, por causa da fatura, congele-a durante as ondas. E trate cada exceção ao congelamento como uma mudança de régua, com data e tamanho.

O teste que pega a divergência é barato: um arquivo com cinquenta casos, incluindo os estranhos, e a resposta certa de cada um. Ele roda nos dois lados toda noite. Cinquenta casos escolhidos por quem conhece as exceções valem mais do que um milhão de linhas comuns, porque a maioria dos clientes nunca passa perto da regra que mudou.

## A cópia pronta que vai embora em setembro
O lago antigo da Fonte Clara será desligado em setembro. Em maio, a equipe de Atendimento pediu um painel novo, com o consumo por bairro. Otília, que mantém o lago antigo, ofereceu ajuda: "A tabela `consumo_diario` já está pronta. É só ler". Era verdade, e era generoso.

Davi, que recomenda o desenho e não chefia nenhuma das equipes, pôs os dois caminhos lado a lado. Os prazos são inventados.

| | Ler a tabela pronta | Ler a origem |
|---|---|---|
| Painel no ar | 1 semana | 4 semanas |
| Idade do dado | Um dia a mais | Mesmo dia |
| Regras no caminho | As que Otília pôs desde 2017 | As que a equipe escrever |
| Em setembro | Refazer: 5 semanas, com o painel em uso | Nada |
| Soma do trabalho | 6 semanas | 4 semanas |

A tabela tem um defeito como argumento: a primeira linha é de amanhã, e a penúltima, de setembro. Gustavo, que pediu o painel, é cobrado pela primeira. Ele não estava errado em preferi-la. Tinha uma audiência pública em três semanas e nenhuma tela para mostrar.

Na prática da autora, que é experiência e não pesquisa, a regra é ir à origem, e não à cópia que vai acabar: depender dela é marcar uma segunda migração. Mas a regra tem duas exceções honestas. A primeira é o passado que só existe na cópia, porque a origem já o apagou. Aí se copia o quanto antes, com o defeito que houver. A segunda é o prazo que não se move. Davi propôs a segunda, com quatro condições escritas: o painel lê a tabela pronta **até 30 de junho**; a tela avisa que o dado é do dia anterior; a leitura da origem começa a ser feita na mesma semana; e a permissão de leitura **vence sozinha** na data. Gustavo teve o painel para a audiência. O projeto pagou uma semana de trabalho jogado fora, e isso ficou dito.

A permissão que vence importa mais do que o combinado. Sem ela, em julho o painel estaria funcionando, a equipe estaria em outro assunto, e a cópia teria ganhado mais um leitor três meses antes do fim.

Falta falar de Otília. Ao refazer a conta a partir da origem, os números de dois bairros saíram 4% abaixo dos dela. Davi perguntou, e ela explicou: desde 2019, a rotina dela soma uma estimativa para os hidrômetros parados. Não estava escrito em lugar nenhum. Ela não tinha dito, e havia uma explicação simpática: ninguém perguntou, e ela supôs que soubessem.

Existe outra explicação possível, e convém conhecê-la sem usá-la contra ninguém. O trabalho de Otília tem data para acabar, e nenhuma pessoa da chefia havia dito a ela o que viria depois. Roman Kmieciak ouviu 118 especialistas de tecnologia de uma grande empresa de software da Polônia. Quem sentia o emprego mais ameaçado relatava reter mais conhecimento diante da chefia; quem sentia apoio dela, menos [@kmieciak2021]. É uma pesquisa por questionário, em uma só empresa, da qual lemos o resumo. Mostra que as duas coisas andam juntas, e não que uma causa a outra. **Também não diz nada sobre Otília.** Diz algo sobre a situação em que a puseram.

Davi não podia prometer nada: não era chefe dela. Podia fazer três coisas, e fez. Contou à gestora dela que o projeto dependia do que Otília sabia e que ela ainda não tinha ouvido uma palavra sobre outubro. Pôs o nome dela na regra dos hidrômetros, no documento que ficaria. E parou de escrever "o lago legado" quando o assunto era o trabalho de alguém presente na conversa.

::: exercicio Responda à oferta
Otília escreve: "A tabela já está pronta, é só ler. Por que complicar?". Responda em até seis linhas, recusando o caminho sem recusar a pessoa.
:::

::: solucao
"Otília, obrigado: com a sua tabela, o Gustavo tem o que mostrar na audiência, e vamos usá-la até 30 de junho. Depois disso preciso ler a origem, porque o lago sai em setembro e eu não quero refazer o painel com ele em uso. O que eu não tenho é a lista de ajustes que a sua rotina faz. Você me conta quais são, em uma hora na quinta? Eles entram no desenho novo com o seu nome."

**Critérios.** Aceita a parte útil da oferta, com prazo? Explica o motivo pela data, e não pela qualidade do trabalho dela? Faz um pedido concreto sobre o que só ela sabe? Dá crédito em um documento, e não só na mensagem? Uma resposta que diz "vamos fazer do jeito certo" perde o ponto: chama de errado o que sustentou a empresa por anos.
:::

Quem é principal pede a lista de tudo o que lê a cópia **antes** de anunciar a data do fim, e congela novas leituras no mesmo dia. Quem dirige cuida de outra ordem: conversa com as pessoas do sistema que vai acabar antes que elas leiam a data em um cronograma.

## Quem responde pelo número estranho
Quando o consumo publicado sobe por causa da régua, alguém recebe a pergunta. Raramente é quem decidiu migrar. É a analista que mantém o painel, o gerente da região que "piorou", a atendente que explica a conta mais alta a uma família.

Quem ganha bônus por crescimento durante a rampa ganha por um efeito que não produziu. Quem atende os primeiros clientes migrados pode ser cobrado por uma piora que está no medidor. Isso muda o comportamento: pessoas aprendem que é melhor estar na última onda.

Duas proteções custam pouco. **Congele as metas ligadas a um número que vai mudar de régua**, ou calcule-as na definição antiga até o dia anunciado. E avise antes: o que muda, em que data, em quanto, e quem procurar. O modelo desse aviso está em [aula:glossario].

Para a conta de água, há um cuidado a mais. Um medidor que passa a registrar o que antes escapava **cobra** o que antes não cobrava. Tecnicamente é mais exato. Para a família, é um aumento. Dizer "não mudou nada, só a medição" seria falso.

## "É só mudar a minha rota no painel"
Elza cuida da visão da Fonte Clara. Na quarta-feira, recebe este pedido de Telmo, gerente da zona Leste:

*"Elza, os medidores novos da Leste já estão instalados e gravando desde março, em paralelo. Só o atendimento ainda não virou. Você pode pedir à operação que ponha o corte de leitura dos meus clientes em 1º de março? Vocês mesmos dizem que o corte do painel não precisa ser igual ao da operação. É uma linha por cliente, e a reunião é sexta."*

Tecnicamente, ele está certo em tudo. E o pedido pode estragar a visão.

### O que há na sexta-feira
A reunião compara as quatro zonas pela **perda**: a água que saiu da estação e não apareceu em medidor nenhum. Todas distribuem o mesmo, 1.000, e todas perdem 25% na régua antiga. O medidor novo registra 4% a mais. Os números são inventados.

| Zona | Parte já lida do novo | Consumo medido | Perda no painel |
|---|---|---|---|
| Norte | 100% | 780 | 22% |
| Centro | 100% | 780 | 22% |
| Sul | 50% | 765 | 23,5% |
| Leste | 0% | 750 | **25%** |

Quem tem a menor perda recebe o prêmio do trimestre. A Leste é a última onda, por escolha da operação. Telmo vai sentar na sexta como o pior de quatro gerentes iguais.

Ele não pediu para inventar dado. Pediu para ser medido como os outros, e isso é justo. O remédio é que não serve. Se a rota de um grupo muda **por causa do número que ela dá**, a definição do começo da aula cai: a fonte passou a ser escolhida pelo valor. Na semana seguinte, a Sul fará o mesmo pedido. Depois, alguém pedirá a volta ao antigo em um mês ruim. E o teorema continuará valendo, porque nenhuma linha se repete. A conferência das 7 horas dará zero.

### Todo mundo acha que é justiça
Iracema, da zona Norte, já comemorou os 22% com a equipe. Para ela, a melhora é trabalho: houve três mutirões contra vazamento. Mexer no critério agora seria mudar a regra depois do jogo.

Linda Babcock e George Loewenstein reuniram estudos próprios sobre esse tipo de certeza. As pessoas tendem a achar justo o que as favorece, e o viés vem de olhar para uma parte da informação. Ele atrapalha acordos, inclusive em negociações reais entre sindicatos de professores e distritos escolares da Pensilvânia, e pode ser reduzido [@babcock1997]. Lemos só o resumo da revisão, feita por quem conduziu os experimentos. Telmo e Iracema são sinceros. Por isso perguntar a cada um "o que é justo?" dará duas respostas firmes e nenhuma saída.

Elza leva à diretora Joaquina a mesma tabela **sem os nomes das zonas** e com a coluna do medidor no lugar da perda. "Qual destas quatro administra melhor a água?" Joaquina olha, demora e responde: "Não dá para saber". Só então Elza mostra os nomes.

### A decisão, e quem ficou zangado
A rota da Leste não muda. O que muda é o painel inteiro: até a data anunciada da troca, as quatro zonas aparecem **na régua antiga**, com o consumo dos medidores novos convertido e marcado como estimado. Todas ficam em 25%, e o prêmio do trimestre é suspenso.

O preço caiu sobre quem não tinha feito nada errado. Iracema explicou à equipe que os três pontos eram do medidor, e perdeu o prêmio que tinha prometido. Ela contestou o fator de 4%, com um bom argumento: a Norte tem mais casas com jardim. Elza teve de refazer a conta por grupo. O número convertido é uma estimativa, e alguém sempre poderá brigar com ele.

::: exercicio Responda a Telmo
Escreva a resposta ao pedido da quarta-feira, em até seis linhas. Ele precisa saber o que não será feito, por quê, e o que será feito até sexta.
:::
::: solucao
"Telmo, você tem razão: do jeito que está, a tabela de sexta compara medidores, e não zonas. Não vou pedir a mudança da sua rota, porque ela segue o corte da operação ou o conserto de um defeito, e nunca o resultado. Se eu abrir para um, a rota vira negociação. Hoje ainda levo à Joaquina a proposta de mostrar as quatro zonas na régua antiga. Posso dizer que a pergunta partiu de você?"

**Correção, de 0 a 5.** Reconhece a injustiça com o motivo (1). Recusa o meio, e não a pessoa (1). Diz a regra que valeria para qualquer zona (1). Traz uma saída antes da reunião (1). Pede licença para citar quem levantou o problema (1).
:::

**Um degrau acima.** Quem é principal acrescenta uma linha à ficha da visão, ao lado de "Dona da rota": os dois motivos aceitos para mudar um corte de leitura, e a frase "o valor não é motivo". Uma diretora lê o pedido de Telmo como notícia sobre o prêmio. Joaquina aprovou as ondas em março e o ranking em abril, em duas reuniões diferentes, e ninguém pôs as duas folhas lado a lado. Nem ela.

## A visão que não morreu
O último defeito é o sucesso. A migração acabou, a visão funciona, ninguém mexe. Três anos depois, um banco que devia estar desligado continua pagando licença porque a visão ainda lê dele. E alguém, sem saber para que serve a rota, a apaga em uma limpeza.

O texto curto da aula diz que a visão é parte da obra. A demolição tem quatro passos:

1. **Congele.** Copie para uma tabela própria as linhas que a rota escolheu do antigo, com a coluna `origem` e a data da cópia. Use a medida mais exigente da tabela da parte anterior para decidir o nível de detalhe.
2. **Confira por chave**, e não por total, a tabela congelada contra a visão.
3. **Guarde o que explica.** A rota inteira, com as versões; os fatores de conversão por grupo; a definição de cada regra; a lista dos trechos ruins. Uma página.
4. **Troque o que está por baixo do nome.** O painel continua lendo `consumo`. Agora é uma tabela. Só então o antigo perde o último leitor, e a conta de [aula:dualrun] pode fechar.

A coluna `origem` fica para sempre. Ela ocupa quase nada, e é a única testemunha de que, em março de 2026, a régua mudou.

## Quando não fazer nada disto
**A troca cabe em uma noite, e os dois lados medem igual.** Carregue o histórico, confira por chave, vire o painel. Uma rota com um só corte é uma cerimônia.

**Ninguém usa o número para decidir.** Se o relatório é aberto uma vez por ano, publique-o com um aviso e refaça depois.

**As duas fontes não falam do mesmo fato.** O antigo registra entregas; o novo, leituras de medidor. Não há linha divisória que transforme uma coisa na outra. Publique duas séries, com dois nomes, e pare de chamá-las de consumo.

**O passado não pode ser corrigido por lei ou contrato.** Um relatório já entregue a um regulador ou a um tribunal não é refeito por conta própria. As regras contábeis para mudança de política e correção de erro estão resumidas em [aula:conflitonumero]; para o seu caso, chame a pessoa habilitada.

# agora
## A ficha da visão, preenchida
Uma página, escrita antes da primeira onda e guardada depois da última. Os valores são da Fonte Clara e são inventados.

| Campo | O que está escrito |
|---|---|
| Fato | Litros consumidos por um cliente em um dia |
| Chave | Cliente e dia da leitura, no fuso de Brasília |
| Fontes | Medição antiga, até o desligamento; medição nova, desde a carga |
| Rota | Períodos por cliente, sem o dia final; só recebe linhas novas |
| Dona da rota | Operação. Dados só lê |
| Data comparada | Dia da leitura, convertido antes do filtro |
| Margem | Um dia fechado, depois das 10h; 99% das leituras chegam em 6 horas |
| Cliente sem rota | Aparece como "sem origem" e dispara alarme; o painel mostra o total com aviso |
| Diferença de régua | 1,00 em apartamentos, 1,06 em casas com jardim; medida em 300 clientes por 30 dias |
| Definição publicada | A antiga, até 30 de junho; a nova, a partir de 1º de julho |
| Conferências | Repetida, perdida, sem rota, rota sem data: zero todo dia às 7h |
| O que será congelado | Cliente, dia, litros, zona na época, origem |
| Fim | A visão vira tabela em 31 de agosto. Responsável: Elza |

O campo que mais gera discussão é "definição publicada". Leve-o à diretoria com as duas opções e o gráfico da rampa. É uma decisão de quem lê o número, e não de quem o calcula.

## Exercícios
::: exercicio 1. Qual filtro falta?
Uma visão usa `dia <= corte` para o antigo e `dia > corte` para o novo. Outra usa `dia < corte` e `dia > corte`. Uma terceira, `dia <= corte` e `dia >= corte`. Diga, para cada uma, o que acontece com o dia do corte. Qual você aprovaria?
:::
::: solucao
Na primeira, o dia do corte é lido do antigo: os filtros são opostos, e a visão está certa. Na segunda, o dia do corte não passa em nenhum, e o item 2 do teorema falha: um dia perdido por cliente. Na terceira, passa nos dois, e o item 1 falha: um dia em dobro. Aprove a primeira, se a palavra "corte" estiver definida como "último dia do antigo". A aula usa a outra convenção, "primeiro dia do novo". As duas servem. O perigo é a rota ser preenchida com uma e a visão escrita com a outra: cada cliente, então, é lido da fonte errada por um dia, sem repetição e sem perda. Só a comparação com a operação acha.
:::

::: exercicio 2. Vinte e uma horas
O antigo grava em UTC. O novo grava na hora de Brasília, três horas atrás. O corte é à meia-noite, comparado sem conversão. O que acontece, e com quais horários de Brasília?
:::
::: solucao
Use a hora do antigo como $t$. O novo grava $t-3$, então $h=-3$. Pelo teorema, os fatos com $c \le t < c+3$ não entram. Em UTC, são os da meia-noite às 3h do dia do corte. Em Brasília, são os das 21h à meia-noite do dia **anterior**. Desaparece o consumo da noite, que costuma ser alto. Ninguém vê uma linha repetida, porque não há nenhuma.
:::

::: exercicio 3. A rampa, com crescimento de verdade
O consumo real cresceu 1% no período. A parte migrada foi de 0 a 60% dos litros. O sistema novo mede 5% a mais. Quanto o painel publica de crescimento? Se a diretoria só souber que "60% dos clientes" migraram, e eles consomem 30% dos litros, que erro ela comete ao corrigir?
:::
::: solucao
$1{,}01 \times (1 + 0{,}05 \times 0{,}6) = 1{,}01 \times 1{,}03 = 1{,}0403$. O painel publica 4,0%, e 1% é real.

Na segunda situação, com 30% dos litros no novo, o publicado seria $1{,}01 \times 1{,}015 = 1{,}02515$. Quem corrige com 60% divide por $1{,}03$ e obtém $0{,}9953$: conclui que o consumo **caiu** 0,5%, quando subiu 1%. O sinal trocou porque o peso usado foi o de clientes, e não o de litros.
:::

::: exercicio 4. O que congelar
A Fonte Clara vai desligar o antigo. Quatro pedidos: consumo total por mês; média por cliente por mês; quantos clientes diferentes consumiram no ano; mediana do consumo por zona e trimestre. Alguém propõe guardar uma tabela com total e número de clientes, por zona e mês. Que pedidos ela atende?
:::
::: solucao
O primeiro, somando as zonas. O segundo, dividindo a soma dos totais pela soma dos clientes, **se** cada cliente estiver em uma só zona naquele mês. O terceiro não: o mesmo cliente aparece em doze meses, e somar contagens o conta doze vezes. O quarto não: a mediana do trimestre não sai de totais.

A tabela que atende a todos é cliente, mês, zona na época, litros. É maior, e ainda é pequena perto das leituras diárias. Se nem isso couber, guarde as chaves de quem consumiu no ano e uma amostra fixa de clientes para a mediana, com o tamanho da amostra escrito no nome da tabela.
:::

::: exercicio 5. Demonstração: sem sobreposição, a régua e o mundo se confundem
Você tem uma série publicada em dois períodos. No primeiro, tudo veio do antigo; no segundo, tudo veio do novo. Mostre que nenhum par $(X_1/X_0, \delta)$ pode ser descartado pelos dados publicados, exceto os que não reproduzem a razão observada. Depois diga o que muda se um grupo de clientes foi medido pelos dois lados no período 1.
:::
::: solucao
Com $p_0=0$ e $p_1=1$, a razão publicada é $R = \frac{X_1}{X_0}(1+\delta)$. Escolha qualquer $\delta > -1$ e defina $X_1/X_0 = R/(1+\delta)$. O par reproduz $R$ exatamente. Há infinitos, e os dados publicados, que se resumem a $R$ quando se olha crescimento, não distinguem entre eles. "Nada mudou no mundo" e "nada mudou na régua" são dois desses pares.

Com um grupo $G$ medido pelos dois lados no período 1, a razão entre as duas medidas de $G$ é $1+\delta_G$, sem passar por $X_1/X_0$, porque o consumo é o mesmo nas duas. Se $\delta_G$ vale para o resto dos clientes, o par fica determinado. O "se" é a suposição que sobra, e ela se defende com a escolha do grupo, e não com mais contas.
:::

::: exercicio 6. O teste que passa
A equipe confere todo dia: total da visão igual ao total do antigo. Durante oito semanas, a diferença ficou abaixo de 0,1%. Dê dois defeitos desta aula que esse teste não veria, e um que ele acusaria sem que houvesse defeito.
:::
::: solucao
Não veria: um grupo com o corte adiantado e outro com o corte atrasado, em volumes parecidos; e a zona trocada pelo cadastro atual, que não altera o total. Também deixaria passar um cliente pequeno sem rota, se ele pesar menos de 0,1%.

Acusaria sem defeito: a régua nova, quando a parte migrada crescer. Com $\delta = 4\%$ e 40% dos litros no novo, a diferença é de 1,6%, e ela é esperada. O teste precisa comparar na mesma definição, por chave, e com a diferença prevista descontada.

Há um problema maior escondido no enunciado: depois do corte, o total do antigo só serve de referência se ele continuar recebendo tudo, como espelho.
:::

## Um caso com mais de uma resposta defensável
::: exercicio 7. Questão de qualificação: o leite da Cooperativa Vale Novo
A Vale Novo é fictícia. Ela compra leite de 900 produtores e está trocando as balanças e o sistema de medição, em ondas. Entre janeiro e abril, o painel mostrou **6%** de aumento no volume recebido. O contrato da diretoria paga um prêmio se o volume crescer **5%** ou mais. O que se sabe:

- Em abril, 40% do volume já vinha do sistema novo.
- Trinta produtores foram medidos pelos dois lados por dez dias. No conjunto, o novo deu 3% a mais.
- Dentro dos trinta, os dez maiores tiveram 4,5% a mais. Os vinte menores, diferença próxima de zero.
- O coordenador diz que as primeiras ondas levaram "gente de todo tamanho". A lista não está no relatório.
- O sistema novo corrige o volume pela temperatura. O antigo não corrigia.
- Oito produtores pequenos migrados em março não aparecem na tabela de rota.

Escreva, em até uma página, o parecer sobre o crescimento e a recomendação sobre o prêmio e sobre os produtores.
:::
::: solucao Uma resposta defensável, comentada
**A conta.** Com a diferença média, o fator é $1 + 0{,}03 \times 0{,}40 = 1{,}012$. O crescimento na régua antiga é $1{,}06/1{,}012 = 1{,}047$, ou 4,7%: abaixo dos 5%. Se o volume migrado for dos grandes, o fator é $1{,}018$ e o crescimento, 4,1%. Se for dos pequenos, o fator é 1 e o crescimento é de 6%.

**O que decide é a lista.** O prêmio existe ou não conforme **quem** migrou. Com 40% do volume em jogo, é provável que haja grandes no meio, mas isso é inferência. O primeiro pedido do parecer é a lista das ondas com o volume de cada produtor. Ela já existe, na operação.

**Os oito ausentes** puxam para o outro lado. Se migraram e não estão na rota, o volume deles sumiu da visão, e o crescimento verdadeiro é um pouco maior. São pequenos, mas o resultado está perto do limite. Inclua-os antes de qualquer conclusão.

**A temperatura** muda a natureza da pergunta. O sistema novo não mede "a mais": mede outra grandeza, o volume a uma temperatura de referência. A diferença de 3% em dez dias de abril pode ser outra em julho. Dez dias não sustentam uma correção para o ano inteiro.

**Recomendação.** Suspender a decisão do prêmio por prazo curto e definido, com o critério escrito antes de conhecer o resultado: crescimento na definição antiga, com a diferença estimada por faixa de tamanho. Calcular o contrato na definição antiga até o fim do ano. Aos produtores, avisar por escrito o que mudou na medição e o efeito no pagamento, com um canal para contestar.

**Outra resposta defensável** é pagar pelo número publicado, porque o contrato fala em "volume recebido no painel" e ninguém avisou que a régua mudaria. É uma leitura do contrato, e não da estatística. Quem a defende precisa dizer que o prêmio remunera, em parte, a troca de balanças.

**Critérios de correção.** Fatores calculados, com os três cenários (3 pontos). A lista das ondas pedida como fato decisivo (2). Os oito ausentes tratados com o sinal certo (1). A temperatura reconhecida como mudança de grandeza, com limite da extrapolação (2). Critério do prêmio fixado antes do resultado (1). Produtores avisados (1). Perde pontos quem escolhe o cenário que confirma a própria opinião sem dizer que os outros existem.
:::

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Quando órgãos públicos brasileiros trocam o sistema ou o método por trás de um painel, a quebra é marcada onde o leitor a vê?

**Método.** Estudo documental. Escolha de 20 a 30 painéis públicos com série de cinco anos ou mais. Para cada um, procure notas técnicas que registrem mudança de sistema, de definição ou de fonte. Classifique: marca no gráfico, nota na mesma página, nota em outro documento, nada. Duas pessoas classificam separadas, e a concordância entre elas é medida, como em [aula:operacional].

**Dado.** Páginas e notas públicas, com data de acesso e cópia da tela.

**Ameaças à validade.** Só entram as mudanças que **alguém registrou**; as silenciosas ficam fora, e elas são o que mais interessa. Procure, por isso, saltos sem explicação nas séries e pergunte ao órgão. A escolha dos painéis pode favorecer os mais conhecidos. E a ausência de nota na página não prova que ela não exista.

**O que já valeria o trabalho.** Uma tabela com a proporção de quebras visíveis e três exemplos bons para copiar.

# lembrar
## O que está firme e o que é aposta
**Provado aqui.** Filtros opostos sobre a chave dão uma linha por fato, para quaisquer dados. Um deslocamento de relógio de $h$ horas cria uma faixa de $h$ horas, em dobro ou perdida. Uma régua diferente em ondas aparece como crescimento de $\delta p_t$. Nenhuma emenda preserva razões e diferenças.

**Bem apoiado em prática documentada.** Medir pelos dois lados durante um período, sem mexer no novo, e trocar o nível uma vez só. Vem de institutos de estatística com décadas de uso. O salto para painéis de empresa é inferência desta aula.

**Opinião de quem constrói.** Rota que só recebe linhas novas, margem de um dia, coluna `origem` para sempre. São escolhas razoáveis, sem estudo comparativo que tenhamos encontrado.

## Refazer o passado ou marcar a quebra?
::: debate Duas obrigações que não cabem juntas
**Refazer.** O instituto conhece o dado melhor do que qualquer leitor. Se não publicar a série ajustada, cada um fará a sua, com menos informação [@brakel2017, p. 30].

**Marcar e deixar.** Ajustar o passado supõe que a diferença medida hoje valia antes. Quase sempre a régua foi trocada **porque** o mundo mudou, então a suposição é fraca justamente quando se precisa dela. Publicar só o tamanho da quebra, no momento da troca, evita prometer o que não se sabe, e empurra o problema para o leitor [@brakel2017, p. 29-30].

Os dois argumentos estão no mesmo artigo, e os autores não escolhem por nós. Uma regra que esta aula propõe: refaça até onde o **dado bruto** alcança; estime para trás por um período curto, com nome de estimativa; dali em diante, marque. Escreva os dois limites no gráfico.
:::

## Problemas em aberto
::: aberto Ferramentas que recusem a soma errada
**Estado.** Simon e colegas definiram regras para acompanhar que somas continuam válidas depois de cada operação, inclusive a união, e apontam que os trabalhos anteriores não tratavam sequências de operações [@simon2021, p. 7]. O banco que você usa hoje aceita a união que repete chaves sem um aviso.

**Como investigar.** Implementar a verificação de chaves disjuntas em uma ferramenta de transformação de dados e aplicá-la a projetos abertos. **Medida:** quantas uniões não têm prova de separação, e quantas repetem linhas de fato. **Ameaça:** projetos abertos podem ser mais cuidados, ou menos, do que os de empresa.
:::

::: aberto Uma diferença que muda com o tempo
**Estado.** Os métodos usuais para refazer o passado supõem que a diferença entre as réguas não muda, e os próprios autores chamam essa suposição de forte e, para períodos longos, frequentemente irrealista [@brakel2017, p. 28-29].

**Como investigar.** Em uma troca de medidores com leituras brutas guardadas, medir a diferença em janelas sucessivas e verificar por quantos meses a de ontem prevê a de hoje. **O que mudaria a conclusão:** uma diferença estável por um ano inteiro, em vários grupos, daria base para emendas mais longas.
:::

## O que faria esta aula mudar de conselho
Se um estudo mostrasse que leitores entendem bem duas séries com nomes diferentes, a defesa de um número só perderia força. Se as ferramentas passassem a calcular as duas definições a partir do mesmo dado bruto, sem custo, a régua antiga poderia acompanhar a nova por anos, e a data única deixaria de importar.

## Seis perguntas para segunda-feira
1. O que é uma linha da nossa visão, em uma frase?
2. Que conferência acusaria um cliente que sumiu dos dois lados?
3. A data que a rota compara nasceu com o fato, ou com a carga?
4. O mesmo cliente, no mesmo dia, dá o mesmo valor nos dois sistemas? Quem mediu?
5. Que relatório do ano passado já refizemos só com o sistema novo?
6. Em que dia a visão vira tabela, e quem faz isso?

## Se você guardar quatro frases
A visão certa dá **uma** linha por fato, e "uma" são duas conferências: nenhuma repetida e nenhuma perdida.

O total que bate é o teste mais fraco. Confira por chave.

Uma régua nova, em ondas, parece crescimento. Meça a diferença enquanto as duas ainda estão na mesa.

Troque de definição uma vez só, em um dia anunciado, e deixe uma marca no gráfico.
