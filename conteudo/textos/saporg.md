# ideia
## Quatro palavras que parecem níveis e respondem a perguntas diferentes
A folha do grupo Sabiá desce como uma escada: mandante, empresa, centro, depósito. A forma engana um pouco. Cada degrau responde a uma pergunta de outra natureza.

| Unidade | Pergunta | Quem tem autoridade para responder |
|---|---|---|
| Mandante | Que dados são de verdade, e que dados são de treino? | quem opera o sistema |
| Empresa | Quem publica demonstrações contábeis? | o contrato social e a contabilidade |
| Centro | Onde se guarda, produz, planeja e valoriza? | a operação, com a contabilidade |
| Depósito | Em que parte do lugar está a coisa? | quem anda pelo corredor |

A documentação da SAP usa esses papéis. A empresa atende às exigências legais e fiscais de relatório. O centro divide o grupo por produção, compras, manutenção e planejamento. O depósito divide o centro onde o estoque está fisicamente [@sapestrutura]. O mandante é uma unidade com cadastros e tabelas próprios, que nos negócios corresponde a um grupo [@sapfi].

Um erro de estrutura costuma ser um erro de **autoridade**: alguém respondeu a uma pergunta que era de outra pessoa. Em Caruaru, um técnico respondeu "de quem é a loja" ao copiar uma configuração. A cópia funcionou, a resposta estava errada, e nada na tela separou as duas coisas.

::: definicao Estrutura organizacional do sistema
É o conjunto de unidades e de ligações entre elas que decide, em cada lançamento, **que relatório ele alcança e que regra o governa**.

Ela tem uma parte em árvore, em que cada unidade pertence a uma só de cima: centro e empresa, organização de vendas e empresa. E tem uma parte em rede, em que muitas se ligam a muitas: centros e canais, organizações de compras e centros.

A definição é da aula. As ligações de cada tipo vêm da documentação [@sapestrutura].
:::

## As palavras traem quem traduz
Metade dos erros de estrutura começa na conversa, porque os nomes do sistema já tinham outro sentido na rua.

| No sistema, em português | Em inglês | O que se ouve por engano |
|---|---|---|
| mandante | *client* | o cliente que compra |
| empresa | *company code* | o grupo inteiro, a marca |
| centro | *plant* | uma fábrica, ou um centro de custo |
| depósito | *storage location* | um prédio inteiro de armazenagem |
| área de contabilidade de custos | *controlling area* | um departamento |
| setor de atividade | *division* | uma diretoria |

A última linha é traiçoeira. O setor, no sistema, representa um grupo de materiais ou serviços [@sapestrutura]. Uma diretora que ouve "vamos criar uma divisão" imagina cargos, orçamento e sala. A equipe técnica imagina um código de duas letras.

A defesa é barata: na primeira reunião, proíba as palavras do sistema por dez minutos. Peça lugares, donos e coisas. Traduza depois, no quadro, com todos vendo. É também o que torna a reunião possível para quem nunca viu a tela, e essa pessoa costuma ser a que sabe de quem é o galpão.

## O endereço de um depósito tem duas partes
Dois centros da Sabiá podem ter um depósito chamado LOJA. São dois lugares. A documentação atual diz isso de um jeito curioso: um depósito pode ser atribuído a vários centros, e **cada combinação** de centro e depósito é uma unidade física separada [@sapestrutura].

A de vinte e tantos anos atrás dizia que cada depósito pertence a um centro só [@sap46centro]. Elas se contradizem? Pouco. A antiga fala do lugar, a nova fala do código. O que as duas sustentam é a regra de quem escreve consulta: **o código do depósito sozinho não identifica nada**. A chave é o par.

O mesmo vale para cima. O número do centro é único dentro do mandante [@sap46centro], então um centro 1100 no treino e outro na produção são coisas distintas. [aula:sapdados] mostra quanto uma junção erra quando alguém esquece essa coluna, e quem filtra por você.

## A árvore tem um motivo, e ele é mais velho que os computadores
Por que quase todo sistema de gestão desenha o mundo em caixas dentro de caixas? Herbert Simon deu uma resposta em 1962. Em muitos sistemas complexos, as partes interagem **muito dentro** de cada bloco e **pouco entre** blocos. Ele os chamou de quase decomponíveis. No curto prazo, cada bloco se comporta quase sozinho; no longo, só o agregado dos outros importa [@simon1962, p. 474].

É uma boa descrição de um centro. O estoque de Tatuí muda cem vezes por dia sem que o Recife precise saber. Uma vez por mês, o Recife precisa saber de um número.

Simon avisou do limite no mesmo texto. Nas organizações humanas, a hierarquia formal só existe no papel; a de carne e osso tem muitas relações além das linhas de autoridade [@simon1962, p. 468]. O coral das quintas, da nossa analogia, é uma delas. **A estrutura do sistema precisa de árvore onde o dinheiro é somado e de rede onde o trabalho acontece.** Quem tenta pôr tudo na árvore acaba com um centro para cada costume.

## Juntar e padronizar são duas decisões, e a estrutura mostra as duas
Jeanne Ross, Peter Weill e David Robertson propuseram uma pergunta que vem antes de qualquer código de empresa: quanto as unidades precisam **compartilhar dados** e quanto precisam **trabalhar do mesmo jeito**? São duas perguntas. As respostas dão quatro modos de operar [@ross2006, p. 27 a 29].

Para o grupo Sabiá:

- Compartilham pouco e trabalham diferente. A fábrica e a loja poderiam ser de donos diferentes. Quase não há motivo para um sistema só.
- Compartilham muito e trabalham diferente. O violão é o mesmo, o jeito de tratar é outro. Pede cadastro comum e centros próprios.
- Compartilham pouco e trabalham igual. Seis lojas parecidas que não trocam nada. Pede um **modelo de centro** copiado seis vezes.
- Compartilham muito e trabalham igual. Pede processo único e quase nenhuma exceção.

Os autores observam que integrar obriga a combinar definições, e dão o exemplo da palavra *venda*: acontece no contrato, no pagamento ou na entrega? [@ross2006, p. 28]. É a pergunta de Abel sobre quantos violões há, um andar acima.

O livro traz casos de empresas e o quadro dos autores; não é um experimento. Thomas Gattiker e Dale Goodhue testaram uma ideia próxima com um questionário em **111 fábricas**. O resultado apoiou a previsão: o ERP se encaixa melhor quando as unidades dependem muito umas das outras e são pouco diferentes entre si [@gattiker2005]. Lemos o resumo, que não traz o tamanho do efeito.

Então a pergunta "quantos centros?" chega cedo. Antes dela: *o que uma unidade precisa saber da outra, e quanto do trabalho delas é mesmo diferente?*

## O que fica com as aulas vizinhas
[aula:sapmapa] identifica o sistema. [aula:sapdados] abre as tabelas do pedido e do lançamento. [aula:pontaponta] segue os documentos. [aula:protheusfilial] conta como outro ERP resolve a mesma questão com filiais. [aula:conway] discute por que sistemas copiam a organização de quem os faz. Aqui o assunto é um só: **que unidade recebe o lançamento, e quem decidiu isso**.

# imagine
## Onde a escola ajuda e onde ela atrapalha
A analogia acerta no violoncelo. Mudar de armário não mexe nas contas; mudar de escola mexe. E acerta no coral, que atravessa os prédios sem ser um deles.

Ela engana em três pontos.

**O violoncelo tem preço único.** Na vida da Sabiá, o mesmo violão pode valer 800 em um prédio e outro valor no seguinte, porque cada centro guarda a sua média. Levar um instrumento de um prédio para outro **da mesma escola** também deixa rastro na contabilidade. A parte "Veja acontecer" faz essa conta.

**A escola e o endereço coincidem.** No Brasil há uma terceira coisa entre a empresa e o prédio: o **estabelecimento**, com inscrição própria. Os oito primeiros caracteres do CNPJ dizem de quem é; os quatro seguintes dizem qual estabelecimento [@receita2026, perguntas 21 e 23]. A escola A pode ter três endereços e um balanço só. O fisco quer saber dos três.

**Ninguém ganha com a planta do prédio.** Na escola, a divisão dos armários é neutra. Em uma empresa, a caixa em que o seu trabalho aparece decide se ele é visto. Uma loja que dá lucro dentro de um centro que dá prejuízo é invisível. É por isso que discussões sobre códigos ficam quentes sem que ninguém diga o motivo.

# preveja
## "Dentro da mesma empresa não acontece nada" é quase verdade
A folha da parte curta tem dois movimentos, e só o segundo muda o balanço da Indústria. Muita gente guarda disso uma regra larga demais: *dentro da empresa, a contabilidade não vê*.

Troque o exemplo. Vinte jogos de cordas saem da loja do Recife e vão para a oficina de Olinda. As duas são da Sabiá Comércio, e cada uma é um centro. O que você prevê?

O total da empresa não muda. Mas o SAP registra: quando os dois centros são áreas de valorização diferentes, a saída cria também um **documento contábil**, valorizado pelo preço do centro que envia. E o preço de quem recebe pode mudar, se ele trabalha com preço médio [@saptransf].

A regra boa olha para a unidade em que o valor é medido, e não para a empresa: **o documento contábil nasce quando o movimento atravessa uma área de valorização**. A área pode ser o centro ou a empresa inteira. A SAP recomenda o centro há décadas [@sap46centro], e exige o centro quando se usa planejamento da produção ou cálculo de custo do produto [@sapestrutura].

| Movimento | Muda o balanço da empresa? | Gera documento contábil? |
|---|---|---|
| MONT para PRON, no centro 1100 | não | não |
| Recife para Olinda, dois centros da Comércio | não no total | sim, se o valor é medido por centro |
| Tatuí para Recife, duas empresas | sim, nas duas | sim, nas duas |

## A soma dos canais não é o estoque
Segunda previsão. Kehinde conta por canal: a loja atende do Recife, a internet atende do Recife e de Tatuí, a exportação atende de Tatuí. Abel tem 900 violões. Ele soma os violões disponíveis em cada canal. Quanto dá?

```sql rodar
create table estoque (centro text, violoes int);
insert into estoque values ('1100', 650), ('2100', 250);

create table atende (canal text, centro text);
insert into atende values
  ('loja', '2100'), ('internet', '2100'),
  ('internet', '1100'), ('exportação', '1100');

select coalesce(canal, 'SOMA DOS CANAIS') as canal,
       sum(violoes) as violoes
from atende join estoque using (centro)
group by rollup (canal)
order by grouping(canal), canal;
```

```svg alt="Tatuí, com 650, liga-se à internet e à exportação; Recife, com 250, liga-se à loja e à internet. Os centros somam 900 e os canais somam 1.800" legenda="Conte quantas linhas saem de cada centro. São duas em cada um, e por isso a soma da direita dobra."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><path d="M118 182L270 52" stroke="#34d399" stroke-width="4"/><rect x="272" y="30" width="114" height="44" rx="6" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="329" y="49" font-size="15" fill="#e6edf3" text-anchor="middle">loja</text><text x="329" y="68" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">250</text><path d="M118 92L270 118" stroke="#6aaeff" stroke-width="4"/><path d="M118 182L270 118" stroke="#34d399" stroke-width="4"/><rect x="272" y="96" width="114" height="44" rx="6" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="329" y="115" font-size="15" fill="#e6edf3" text-anchor="middle">internet</text><text x="329" y="134" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">900</text><path d="M118 92L270 184" stroke="#6aaeff" stroke-width="4"/><rect x="272" y="162" width="114" height="44" rx="6" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="329" y="181" font-size="15" fill="#e6edf3" text-anchor="middle">exportação</text><text x="329" y="200" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">650</text><rect x="14" y="72" width="104" height="48" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="66" y="92" font-size="15" fill="#e6edf3" text-anchor="middle">Tatuí</text><text x="66" y="112" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">650</text><rect x="14" y="162" width="104" height="48" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="66" y="182" font-size="15" fill="#e6edf3" text-anchor="middle">Recife</text><text x="66" y="202" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">250</text><text x="66" y="240" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">soma 900</text><text x="329" y="240" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">soma 1.800</text></svg>
```

Dá 1.800, o dobro, e **cada linha está certa**. A internet pode mesmo vender os 900. A loja pode vender os 250. Os mesmos violões aparecem em mais de uma linha, porque a ligação entre centro e canal é de muitos para muitos: a documentação permite que um centro sirva várias combinações de organização de vendas e canal [@sap46centro].

A teoria de bancos analíticos tem nome para isso. Uma hierarquia é **não estrita** quando um item pertence a mais de um grupo. É **incompleta** quando algum item não pertence a grupo nenhum. As duas estragam somas [@kit2012, p. 2 do arquivo]. Na parte "Linha a linha" há uma prova curta de quando a soma é confiável.

Repare que nada falhou. Não há erro, linha vermelha nem número absurdo. O dobro só salta aos olhos porque você sabia a resposta.

## A previsão mais cara: "isso a gente muda depois"
Criar um centro leva 15 dias no caso da Sabiá, e parece natural supor que trocar a empresa dele levaria outros 15. O que se pode verificar aponta para outro lado. A SAP mantém uma nota de suporte só para a pergunta "como passar um centro para outra empresa". O texto da solução é fechado a clientes. As palavras-chave são públicas: documento em aberto, valorização de material, inconsistência, exclusão, contorno [@sapkba1595808].

Pelas palavras se vê o tamanho do assunto. O centro acumulou história: estoque valorizado, pedidos em aberto, custos. Mudar a dona é decidir o que fazer com tudo isso. Não encontramos estudo que meça esse custo, e não vamos inventar um número. A regra que fica é de ordem: **a pergunta "de quem é?" sai de graça antes do primeiro lançamento, e nunca mais**.

# rodar
## A média de Olinda muda sem que ninguém compre nada
Volte às cordas. O Recife tem 100 jogos, comprados a 50 reais em média. Olinda comprou 20 às pressas, a 80. O Recife manda 20 jogos para Olinda.

```python rodar
recife = {"jogos": 100, "valor": 5000}
olinda = {"jogos": 20, "valor": 1600}


def media(centro):
    return centro["valor"] / centro["jogos"]


def total():
    return recife["valor"] + olinda["valor"]


print("antes: ", media(recife), media(olinda), total())

valor = 20 * media(recife)
recife["jogos"] -= 20
recife["valor"] -= valor
olinda["jogos"] += 20
olinda["valor"] += valor
print("depois:", media(recife), media(olinda), total())

um_so = total() / (recife["jogos"] + olinda["jogos"])
separado = 10 * media(recife) + 10 * media(olinda)
print("custo de vender 10 em cada lugar:")
print("  dois centros:", separado, "| um centro:", 20 * um_so)
```

O total da empresa ficou em 6.600. A média do Recife não mudou, porque quem envia tira pelo próprio preço. A de Olinda caiu de 80 para 65. No mês seguinte, a oficina vai parecer mais eficiente, e ninguém negociou melhor com o fornecedor.

A última linha do programa mostra o que se perde e o que se ganha ao juntar os dois lugares em um centro. Vender dez jogos em cada um custa 1.150 com médias separadas e 1.100 com média única. A diferença de 50 reais não some: fica no estoque que sobrou e aparece quando ele for vendido. **O desenho mudou o mês em que o custo aparece.**

Por isso "quanto custa a oficina?" depende de uma decisão tomada antes de a oficina existir. Suely precisa saber disso quando compara Olinda com o Recife. Um bom relatório traz, ao lado da média, a quantidade que chegou por transferência.

## O preço entre as duas empresas move o lucro de lugar
Agora o movimento que atravessa a divisa. Tatuí fabrica por 800 e manda 50 violões para a Comércio. A loja vende 20 a clientes, por 1.500 cada. Que preço a Indústria cobra da Comércio?

O programa testa três. Ele ignora impostos, frete e despesas da loja.

```python rodar
CUSTO, VENDA = 800, 1500
ENVIADOS, VENDIDOS = 50, 20
PARADOS = ENVIADOS - VENDIDOS

print("preço  Indústria  Comércio   soma  parado   grupo")
for preco in (800, 1000, 1200):
    industria = ENVIADOS * (preco - CUSTO)
    comercio = VENDIDOS * (VENDA - preco)
    parado = PARADOS * (preco - CUSTO)
    soma = industria + comercio
    print(f"{preco:>5}{industria:>11}{comercio:>10}{soma:>7}{parado:>8}{soma - parado:>8}")
```

```svg alt="Três colunas de lucro conforme o preço interno: a 800, só a Comércio lucra 14; a 1.000, dez para cada; a 1.200, a Indústria lucra 20 e a Comércio 6. A linha do grupo fica em 14" legenda="Compare a altura das colunas com a linha tracejada. O que passa da linha é lucro sobre violões que ainda não saíram do grupo. Números inventados."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><rect x="70" y="109.2" width="56" height="86.8" rx="6" fill="#34d399"/><text x="98" y="157.6" font-size="16" fill="#0b1220" text-anchor="middle" font-weight="700">14</text><text x="98" y="218" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">800</text><rect x="188" y="134" width="56" height="62" rx="6" fill="#34d399"/><text x="216" y="170" font-size="16" fill="#0b1220" text-anchor="middle" font-weight="700">10</text><rect x="188" y="70" width="56" height="62" rx="6" fill="#6aaeff"/><text x="216" y="92" font-size="16" fill="#0b1220" text-anchor="middle" font-weight="700">10</text><text x="216" y="218" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">1000</text><rect x="306" y="158.8" width="56" height="37.2" rx="6" fill="#34d399"/><text x="334" y="182.4" font-size="16" fill="#0b1220" text-anchor="middle" font-weight="700">6</text><rect x="306" y="32.8" width="56" height="124" rx="6" fill="#6aaeff"/><text x="334" y="54.8" font-size="16" fill="#0b1220" text-anchor="middle" font-weight="700">20</text><text x="334" y="218" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">1200</text><path d="M40 109.2H384" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><text x="200" y="20" font-size="15" fill="#a9b7c6" text-anchor="middle">lucro no mês, em milhares</text><text x="36" y="114.2" font-size="16" fill="#facc15" text-anchor="end" font-weight="700">14</text><rect x="20" y="236" width="16" height="16" rx="6" fill="#6aaeff"/><text x="42" y="250" font-size="15" fill="#e6edf3" text-anchor="start">Indústria</text><rect x="162" y="236" width="16" height="16" rx="6" fill="#34d399"/><text x="184" y="250" font-size="15" fill="#e6edf3" text-anchor="start">Comércio</text><path d="M270 244H296" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><text x="302" y="250" font-size="15" fill="#e6edf3" text-anchor="start">grupo</text></svg>
```

Leia as linhas. A soma dos dois lucros **sobe** quando o preço interno sobe: 14 mil, 20 mil, 26 mil. O grupo não vendeu um violão a mais. A diferença está na coluna *parado*: é o lucro que a Indústria já contou sobre os 30 violões que ainda estão na prateleira da irmã.

A norma contábil brasileira manda eliminar esse pedaço ao juntar as contas do grupo. Receitas, despesas e resultados de transações entre empresas do grupo que ainda estão em ativos, como o estoque, são eliminados por inteiro [@cpc36, item B86(c)]. Feita a eliminação, a última coluna dá 14 mil em qualquer preço.

Dois fatos saem daí. **O grupo é indiferente ao preço interno. As duas gerentes, não.** Entre 800 e 1.200, a Indústria vai de zero a 20 mil, e a Comércio desce de 14 para 6. Uma decisão de cadastro, feita por alguém que nem está na sala, escolhe quem comemora no fim do mês.

### O preço interno também decide que vendas acontecem
O modelo acima esconde uma coisa: ele supõe que a loja vende 20 violões em qualquer caso. Mude isso.

Uma escola pública oferece 1.100 por violão, para comprar dez. Para o grupo, cada um custa 800: sobram 300, e o negócio é bom. Para a Comércio, com preço interno de 1.200, cada violão dá **prejuízo de 100**. Rosângela, que dirige as lojas, recusa. Ela fez a coisa certa com o número que recebeu, e o grupo perdeu 3 mil.

O economista Jack Hirshleifer tratou desse problema em 1956 e defendeu, em um mundo sem impostos, um preço interno igual ao custo de produzir mais uma unidade. É o que contam Tim Baldenius, Nahum Melumad e Stefan Reichelstein, que retomaram a questão com impostos diferentes para cada divisão. No modelo deles, usar o preço de mercado entre divisões pode **reduzir demais** as trocas internas, e um desconto interno melhora o resultado. Obrigar o mesmo preço a servir ao fisco e à gestão tem custo [@baldenius2003, p. 1 a 3 e resumo].

E no Brasil? Aloísio Grunow perguntou às maiores indústrias do país. Das 73 que disseram usar preço de transferência interno, 38 responderam ao questionário completo [@grunow2006, p. 96]. A maioria partia de custo e de mercado. A conclusão dele: esse preço, como era fixado, não motivava os gestores a usar o produto da própria casa, e cobrar a mais ou a menos **distorce o resultado de cada área** [@grunow2006, resumo]. A pesquisa é de 2006, e metade não respondeu.

O cuidado brasileiro é grande: entre empresas, o preço da nota tem efeito fiscal, e a visão gerencial não autoriza mexer nela. Quem fixa o preço da nota é a contabilidade com a área fiscal. O que a arquitetura pode oferecer é uma **segunda etiqueta** no lançamento, com o custo de fábrica, para que a gestão enxergue os 300 que a nota esconde.

## A mesma mercadoria, três caminhos na nota
Iolanda põe um mapa na mesa: Tatuí é da Indústria; Recife, Olinda e Caruaru são da Comércio, três endereços com o mesmo começo de CNPJ. Ela pede que Abel não confunda **empresa** com **estabelecimento**.

Mandar violões de Tatuí para o Recife é uma operação entre duas empresas. Mandar cordas do Recife para Olinda é uma transferência entre estabelecimentos do mesmo titular. A lei complementar de 2023 diz que o ICMS não incide sobre essa segunda saída e trata do que acontece com os créditos; também permite que a empresa opte por equiparar a transferência a uma operação tributada [@lc204, art. 1º]. Os tributos novos sobre consumo seguem o mesmo rumo: IBS e CBS não incidem na transferência, **com a emissão obrigatória de documento fiscal eletrônico** [@lc214, art. 6º, II].

Então o movimento "sem imposto" continua exigindo nota, endereço e registro. No sistema, alguém precisa saber de que estabelecimento a coisa saiu, e o centro sozinho pode não dizer. A documentação da SAP descreve, para países em que cada endereço presta contas ao fisco, uma unidade própria, o *business place*; o exemplo que abrimos é o da Tailândia [@saplocal]. Na configuração brasileira, pergunte à pessoa do fiscal qual unidade leva a inscrição.

Esta parte é leitura de lei para fins de desenho, e não orientação tributária. Regra de imposto tem data: [aula:ibscbs] cuida dela.

# linhas
## Linha 1: o mandante separa dados, e não separa risco
Dentro do mandante 300 está o grupo inteiro. O 900 é o treino. Os cadastros não passam de um para o outro, e a pessoa entra em um mandante por vez [@sapfi].

A parede de dados é boa, e tem porta. A linguagem de programação do SAP filtra o mandante atual sem que se peça, e também traz comandos para escolher outro ou para desligar o filtro [@abapcliente]. O filtro protege do engano, e não de quem tem permissão para programar. Se dois grupos **concorrentes** pensarem em dividir um sistema porque "cada um terá seu mandante", a conversa precisa incluir quem opera, quem programa e o que acontece quando os dois quiserem atualizar em semanas diferentes. [aula:sapmapa] trata dessa data.

Uma pergunta útil para a Sabiá: por que não pôr a Indústria e a Comércio em mandantes separados? Porque aí o violão que sai de uma e entra na outra atravessaria dois mundos, com cadastro de produto em dobro e nenhuma visão comum de custos. **O mandante é uma parede grossa demais para dividir quem trabalha junto.**

## Linhas 2 e 3: um centro pertence a uma empresa, e isso é uma escolha de quem fez o produto
"Um centro só pode pertencer a uma empresa" parece lei da natureza. Na rua, há galpões divididos por duas firmas. O sistema resolve criando **dois centros no mesmo endereço**.

A escolha compra uma garantia. Se cada centro aponta para uma empresa só, a pergunta "em que balanço cai este estoque?" tem sempre uma resposta. Dá para provar que as somas fecham.

::: teorema Quando a soma das partes é o todo
Seja $E$ o conjunto dos estoques, cada um com valor $v(e)$, e seja $G$ um conjunto de grupos. Chame de $n(e)$ o número de grupos a que $e$ pertence. Então
$$ \sum_{g \in G} \; \sum_{e \in g} v(e) = \sum_{e \in E} n(e)\, v(e) $$
A soma dos grupos é igual ao total, para quaisquer valores, se e somente se $n(e) = 1$ para todo $e$.
:::

::: demonstracao
No lado esquerdo, cada estoque $e$ contribui com $v(e)$ uma vez por grupo em que aparece, isto é, $n(e)$ vezes. Isso dá a igualdade.

Se $n(e) = 1$ sempre, o lado direito é o total. Para o contrário, suponha que algum $e_0$ tenha $n(e_0) \ne 1$. Dê valor 1 a ele e zero aos outros. O total é 1, e a soma dos grupos é $n(e_0)$, diferente de 1. Logo a igualdade falha para algum conjunto de valores.
:::

Volte aos canais. Os 650 de Tatuí têm $n = 2$, os 250 do Recife também. A soma dá $2 \times 900 = 1.800$, como o programa mostrou. **O dobro não foi azar. Foi $n = 2$.**

A prova dá um teste para levar a qualquer painel: conte a quantos grupos cada item pertence. Se aparecer um 2, o total daquela visão mente. Se aparecer um 0, há estoque que ninguém está vendo. Faça a contagem antes de desenhar o gráfico.

## O teste que teria achado Caruaru
A regra "um centro, uma empresa" garante que haja uma resposta. Ela não garante que a resposta esteja **certa**. Caruaru apontava para uma empresa só, a errada.

Existe um dado de fora do sistema para conferir: o cadastro do estabelecimento. A raiz do CNPJ diz de quem ele é. A consulta compara o que o sistema acredita com o que está no papel. Os números são fictícios.

```sql rodar
create table empresa (codigo text, raiz text);
insert into empresa values
  ('SB10', 'AA.000.001'), ('SB20', 'BB.000.002');

create table centro (codigo text, lugar text,
                     empresa text, cnpj text);
insert into centro values
  ('1100', 'Tatuí',   'SB10', 'AA.000.001/0001'),
  ('2100', 'Recife',  'SB20', 'BB.000.002/0001'),
  ('1200', 'Caruaru', 'SB10', 'BB.000.002/0003'),
  ('2300', 'Olinda',  'SB20', null);

select c.codigo, c.lugar, c.empresa as no_sistema,
       coalesce(d.codigo, 'perguntar') as no_papel
from centro c
left join empresa d on starts_with(c.cnpj, d.raiz)
where c.cnpj is null or d.codigo <> c.empresa
order by c.codigo;
```

Caruaru aparece com SB10 no sistema e SB20 no papel. Olinda aparece com uma pergunta, porque ninguém preencheu a inscrição, e um campo vazio não pode passar por certo.

```svg alt="Inscrição BB.000.002/0003 dividida em três partes: raiz, que diz de quem é; ordem, que diz qual estabelecimento; e dígitos de verificação" legenda="Leia da esquerda para a direita. O erro de Caruaru estava na parte azul: a raiz era da Comércio, e o centro apontava para a Indústria."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><text x="200" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">inscrição fictícia do estabelecimento</text><rect x="16" y="48" width="190" height="54" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="111" y="83" font-size="24" fill="#e6edf3" text-anchor="middle" font-weight="700">BB.000.002</text><text x="220" y="83" font-size="24" fill="#e6edf3" text-anchor="middle" font-weight="700">/</text><rect x="234" y="48" width="86" height="54" rx="6" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="277" y="83" font-size="24" fill="#e6edf3" text-anchor="middle" font-weight="700">0003</text><text x="330" y="83" font-size="24" fill="#e6edf3" text-anchor="middle" font-weight="700">-</text><rect x="340" y="48" width="46" height="54" rx="6" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="363" y="83" font-size="18" fill="#a9b7c6" text-anchor="middle" font-weight="700">DV</text><path d="M111 104V140M277 104V140M363 104V140" stroke="#94a3b8" stroke-width="2"/><text x="111" y="160" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">raiz: de quem é</text><text x="111" y="184" font-size="15" fill="#e6edf3" text-anchor="middle">confere com a empresa</text><text x="111" y="204" font-size="15" fill="#e6edf3" text-anchor="middle">do sistema</text><text x="266" y="160" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">ordem: qual</text><text x="266" y="184" font-size="15" fill="#e6edf3" text-anchor="middle">estabelecimento</text><text x="362" y="160" font-size="15" fill="#a9b7c6" text-anchor="middle">conta</text></svg>
```

Três cuidados. Compare **texto**, e não número: desde julho de 2026 há inscrições com letras, também para filiais novas de empresas antigas [@receita2026, perguntas 4 e 17]. Rode antes de abrir o centro para lançamentos, e outra vez por mês. E não corrija sozinha o que ela achar: os 18 violões e as 12 vendas de Caruaru já têm efeito contábil e fiscal, e quem decide o conserto é quem assina.

## Cinco ensaios antes de abrir a porta
A leitura em voz alta pega o nome errado. Um ensaio pega o resto. Antes de liberar uma unidade nova, faça estes cinco ensaios no ambiente de teste e escreva **antes** o que espera ver.

| Ensaio em Olinda | O que se espera | Se der outra coisa |
|---|---|---|
| Receber 1 jogo de cordas de um fornecedor | estoque e dívida sobem na Comércio | o centro aponta para a empresa errada |
| Mover de um depósito para outro | nada na contabilidade | o valor é medido em um nível que ninguém esperava |
| Receber 1 jogo do Recife | documento contábil, total da Comércio igual | as áreas de valorização não são as combinadas |
| Vender 1 conserto pelo canal loja | receita na Comércio, no canal certo | falta uma ligação de vendas |
| Pedir o relatório de custo de Suely | Olinda aparece separada | a etiqueta de custo não foi preenchida |

O segundo ensaio é o mais esquecido, porque se espera que **nada** aconteça. Um teste cujo resultado certo é o silêncio precisa de alguém que olhe para o silêncio.

A tabela inteira cabe em uma hora. Em Caruaru, o primeiro ensaio teria mostrado o estoque subindo na Indústria, com um jogo de cordas em vez de 18 violões.

## Linha 4: o depósito é barato, e por isso vira gaveta
Criar um depósito leva um dia. Logo aparece um depósito chamado DEVOL, outro CONSERTO, outro JOAO. Cada um resolveu o problema de alguém numa tarde.

O teste é perguntar o que o depósito descreve. Se é um **lugar** aonde se pode ir, está certo. Se é um **estado** da mercadoria, como devolvida ou bloqueada, ele mistura "onde está" com "como está", e um violão devolvido que continua na prateleira da frente fica sem endereço verdadeiro. Se é uma **pessoa**, alguém está pedindo responsabilidade ou proteção, e a conversa é outra.

No exercício da parte curta, os devolvidos ganharam um depósito porque ficam em uma prateleira à parte. A prateleira existe. Se ela não existisse, a resposta mudaria.

## Medir o valor por lugar é permitido?
Uma dúvida honesta de quem lê a norma: se as cordas são iguais, por que valem 50 no Recife e 65 em Olinda?

A norma de estoques aceita o custo médio ponderado e pede o **mesmo critério** para estoques de natureza e uso semelhantes na entidade. Ela acrescenta que uma diferença de localização, sozinha, não justifica usar **critérios** diferentes [@cpc16, itens 25 e 26]. O Recife e Olinda usam o mesmo critério, a média; o que muda é o conjunto sobre o qual a média é feita. A norma manda ainda incluir os custos de trazer o estoque ao seu local [@cpc16, item 10], e eles variam com o lugar.

Se a sua empresa pode calcular uma média por centro, e com que cuidado no fechamento, é resposta da contabilidade, e a auditoria pode querer ouvi-la. Para o desenho, guarde a distinção: **trocar o método é uma coisa, trocar o conjunto é outra**, e o sistema permite as duas com a mesma facilidade.

## Linha 5: a divisa entre empresas também é uma divisa de assinaturas
Quando os 50 violões vão para a Comércio, duas pessoas passam a responder por eles. Uma assina que vendeu, outra que comprou. Se faltarem três na chegada, há duas verdades até alguém investigar.

O grupo ganha com isso, embora pareça burocracia. A diferença entre o que uma diz que mandou e a outra diz que recebeu é um **alarme**. Uma empresa só, com dois depósitos, veria a mesma perda como um ajuste de estoque de uma linha.

## A empresa no sistema não precisa ser a empresa no papel
A regra de Abel é "empresa no SAP só para quem publica balanço". É uma boa regra, e não é a única que já foi ensinada.

O manual de modelagem que a SAP publicava na época do R/3 trazia dois cenários completos para o mesmo grupo inventado. Em um, criava-se uma empresa no sistema para **cada cruzamento** de empresa legal com unidade de negócio. O preço aparece na página dos centros: como cada centro pertence a uma empresa só, a filial da Irlanda passou de um centro para três, e a da República Tcheca, de um para dois [@sap46cenario]. No outro cenário, a unidade de negócio era representada por uma dimensão separada, e bastavam menos centros.

```svg alt="À esquerda, uma firma com três negócios vira três empresas e três centros no sistema; à direita, uma empresa, um centro e três etiquetas" legenda="E é empresa, C é centro. A mesma firma da Irlanda do manual antigo, desenhada dos dois jeitos. À esquerda, cada negócio tem balanço; à direita, cada lançamento leva uma marca."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="104" y="26" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">uma empresa por</text><text x="104" y="45" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">cruzamento</text><text x="300" y="26" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">uma empresa</text><text x="300" y="45" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">e uma etiqueta</text><rect x="14" y="62" width="54" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="41" y="87" font-size="15" fill="#e6edf3" text-anchor="middle">E1</text><path d="M41 104V130" stroke="#94a3b8" stroke-width="2.5"/><rect x="14" y="132" width="54" height="40" rx="6" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="41" y="157" font-size="15" fill="#e6edf3" text-anchor="middle">C1</text><rect x="76" y="62" width="54" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="103" y="87" font-size="15" fill="#e6edf3" text-anchor="middle">E2</text><path d="M103 104V130" stroke="#94a3b8" stroke-width="2.5"/><rect x="76" y="132" width="54" height="40" rx="6" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="103" y="157" font-size="15" fill="#e6edf3" text-anchor="middle">C2</text><rect x="138" y="62" width="54" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="165" y="87" font-size="15" fill="#e6edf3" text-anchor="middle">E3</text><path d="M165 104V130" stroke="#94a3b8" stroke-width="2.5"/><rect x="138" y="132" width="54" height="40" rx="6" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="165" y="157" font-size="15" fill="#e6edf3" text-anchor="middle">C3</text><rect x="232" y="62" width="136" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="300" y="87" font-size="15" fill="#e6edf3" text-anchor="middle">E1</text><path d="M300 104V130" stroke="#94a3b8" stroke-width="2.5"/><rect x="232" y="132" width="136" height="40" rx="6" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="300" y="157" font-size="15" fill="#e6edf3" text-anchor="middle">C1</text><circle cx="262" cy="192" r="10" fill="#f472b6"/><circle cx="300" cy="192" r="10" fill="#c084fc"/><circle cx="338" cy="192" r="10" fill="#34d399"/><text x="300" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">3 etiquetas</text><text x="104" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">3 empresas, 3 centros</text><text x="104" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">para 1 firma no papel</text><path d="M208 56V228" stroke="#334155" stroke-width="2"/></svg>
```

O material atual oferece mais dimensões que não são empresa: centro de lucro, segmento, área de negócios, área funcional. Para apurar o mesmo resultado sob duas normas contábeis, ele lista criar empresas separadas como caminho **não recomendado** [@sapfi]. O rumo é claro: a empresa do sistema carrega a obrigação legal, e as outras perguntas ganham etiquetas próprias no lançamento.

A consequência para quem herda um sistema antigo é prática. Se há 14 empresas no SAP e 5 no papel, não conclua que alguém errou. Pergunte que cenário foi escolhido, em que ano e para responder a quê.

## A estrutura também decide quem enxerga
Até aqui, as caixas serviram para somar. Elas servem ainda para **fechar portas**. Em uma das implantações que Ajayi acompanhou, a mesma estrutura que descrevia a empresa era usada para limitar cada pessoa às unidades pelas quais respondia; algumas viam uma, outras viam um país, poucas viam tudo [@ajayi2012, p. 129].

Isso muda o peso de cada caixa. Pôr Olinda dentro do centro do Recife não mistura só o custo: quem tem acesso ao Recife passa a ver, e talvez a mexer, no estoque da oficina. Criar o centro 2300 faz o contrário, e na primeira semana alguém do Recife vai ligar dizendo que "sumiram as peças".

Três perguntas evitam a surpresa. *Quem perde de vista alguma coisa no dia da mudança?* Avise essa pessoa antes, pelo nome. *Quem passa a ver algo que não precisa?* Custo de reparo pode revelar salário em uma equipe de duas pessoas. *Quem pede acesso a tudo "para facilitar"?* Pergunte que tarefa trava sem ele.

Há um desvio comum: criar um centro só para esconder um número. O pedido vem como "precisamos separar". Se a pergunta "separar para enxergar ou para que alguém não enxergue?" provocar silêncio, a decisão é de quem dirige, e com motivo escrito. Há motivos bons, como uma negociação sigilosa. O sistema não é o lugar para resolver os outros.

## Somar lugares e multiplicar combinações
Por que um centro a mais incomoda pouco e uma organização de vendas a mais incomoda tanto? Porque um entra em uma **soma**, e a outra, em um **produto**.

Com $c$ centros, a Sabiá mantém $c$ centros. Se cada organização de vendas puder usar todos os canais e setores, as áreas de vendas possíveis são

$$ A = o \times k \times s $$

com $o$ organizações, $k$ canais e $s$ setores. Um canal novo acrescenta $o \times s$ áreas, e não uma. Com 1 organização, 3 canais e 4 setores, há 12. Um quarto canal traz mais 4. Uma segunda organização traz mais 12.

Ninguém precisa ativar todas as combinações, e o produto é um teto. Só que cada uma ativada pede condições, cadastros de cliente e alguém que os mantenha. A regra de bolso: **antes de criar o que multiplica, procure o que soma**. Uma etiqueta de região soma. Uma organização por região multiplica.

## O que a diretoria olha pode virar obrigação de publicar
Suely compara fábrica e loja "sem pedir licença ao balanço". Em empresas com ações ou títulos na bolsa, esse olhar interno tem uma volta curiosa.

A norma brasileira de informação por segmento manda divulgar as partes do negócio **do jeito que quem decide as acompanha**. Um segmento é um componente que tem receitas e despesas, cujos resultados são revistos regularmente pelo principal gestor das operações, e para o qual há informação separada [@cpc22, item 5]. Há pisos: em geral, entra quem passa de 10% da receita, do resultado ou dos ativos [@cpc22, item 13].

A norma também encara a matriz: quando há gerentes por produto e gerentes por região, e a chefia olha os dois, a empresa precisa escolher qual conjunto vale [@cpc22, item 10]. E, se a organização interna muda a ponto de mudar os segmentos, os períodos anteriores devem ser reapresentados, salvo se a informação não existir e o custo for excessivo [@cpc22, item 29].

A Sabiá não tem papéis na bolsa, e nada disso a obriga. A lição é de desenho. **Uma visão gerencial criada "só para dentro" pode um dia ser pedida com história.** Guarde a etiqueta em cada lançamento desde o primeiro dia, porque ninguém consegue inventá-la para trás.

# quebre
## Rosângela pede uma empresa e quer outra coisa
Rosângela dirige as lojas da Comércio, que agora são três. Ela escreve a Abel: "Preciso que cada loja seja uma empresa no SAP. Quero ver o balanço de cada uma. É para ontem". São três fechamentos a mais por mês, para empresas que não existem no papel.

Abel tem a resposta pronta, a da regra: *empresa é para quem publica balanço*. Antes de mandar, ele pega a tabela do preço interno.

No semestre passado, o preço dos violões passou de 1.000 para 1.200. No exemplo da parte anterior, o lucro da Comércio cai de 10 para 6 mil, e o da Indústria dobra. Na reunião de resultados, a fábrica foi aplaudida. Alguém comentou que "as lojas precisam reagir".

**O pedido de uma empresa era um pedido para ser vista.** Rosângela não sabe explicar com códigos por que o resultado piorou se as vendas subiram. Achou que, com um balanço só dela, a verdade apareceria.

Ela apareceria? Não. O preço de 1.200 entraria no balanço de cada loja do mesmo jeito. A solução pedida custaria três fechamentos e deixaria a injustiça intacta, com mais casas decimais.

Os outros também têm os seus motivos. Iolanda teme mais três assinaturas. Davi, na fábrica, sabe que o preço subiu e teme que a conversa vire "a fábrica está cara". Suely tem os números que explicariam tudo e ficou quieta, porque ninguém perguntou e porque quem mostra a conta costuma levar a culpa por ela.

Abel vê dois caminhos defensáveis.

**Responder pela regra.** "Não criamos empresa sem CNPJ próprio; seguem os relatórios por centro." É correto, rápido e protege o sistema. Rosângela aprende que a arquitetura é o lugar onde se ouve não. O próximo pedido virá por cima.

**Responder ao que foi pedido por baixo.** Abel liga: "Criar as empresas não vai mostrar o que você quer. Posso levar comigo a Suely e uma tabela, e a gente olha o preço interno?". A reunião custa duas horas, expõe a fábrica e pode irritar quem fixou o preço. E Abel sai do seu quadrado: preço entre empresas é da contabilidade e do fiscal.

Ele vai pelo segundo, com um limite dito em voz alta: *arquitetura mostra o efeito, e não escolhe o preço*. O resultado de cada loja passa a ter duas linhas, uma com o preço interno e outra com o custo de fábrica. A segunda ninguém publica. Ela serve para que o aplauso vá para o lugar certo.

O que se perde? A linha nova cria uma discussão por trimestre entre fábrica e lojas, que antes não existia porque uma das partes não sabia. E Rosângela continua sem a empresa que pediu.

### O que a pesquisa diz sobre brigas assim
Lynne Markus analisou em 1983 um caso de resistência a um sistema de informação e comparou três explicações: o problema está nas pessoas, no sistema, ou no **encontro** de um com o outro. A terceira, em que o sistema redistribui poder em uma organização concreta, serviu melhor a quem implanta [@markus1983]. [aula:planilha] conta o caso por dentro. A leitura protege Rosângela de um rótulo: ela não "resiste à padronização". Ela percebeu antes dos outros que o desenho decide quem aparece.

Nem todo dado aponta para o mesmo lado. Sonia Decoster ouviu 213 pessoas em uma multinacional, em um mestrado da USP. Apesar da visibilidade que o ERP dá às chefias, elas **não se sentiam mais controladas**, e a informação aberta aparecia ligada a mais autonomia [@decoster2008]. É uma organização só, com respostas sobre a própria percepção, e lemos o resumo. Ainda assim, corrige o exagero: ver mais não é sempre mandar mais. A diferença pode estar em quem consegue ver. Quando só a fábrica entende a tabela, ela é poder. Quando as duas entendem, é informação.

::: exercicio Responda a Rosângela por escrito
Escreva a resposta de Abel ao pedido, em até oito linhas. Ela será lida também pela diretora comercial, em cópia. Depois diga uma coisa que Abel deve combinar com Suely **antes** de enviar.
:::
::: solucao
Uma versão possível: "Rosângela, li o pedido e acho que ele aponta um problema real. Criar uma empresa para cada loja acrescenta três fechamentos por mês e não mudaria o que você viu no resultado, porque o preço que a Indústria cobra entraria igual em cada balanço. Tenho outra proposta: ver o resultado de cada loja de duas formas, com o preço interno e com o custo de fábrica. Suely consegue trazer o último semestre na quinta. Se depois disso você ainda precisar das três empresas, levo o pedido com você à contabilidade. O preço interno não sou eu quem decide; quem decide é a Iolanda com o fiscal, e a conversa com eles vem em seguida."

**Combinar com Suely antes:** se ela aceita mostrar os números e com que cuidado, porque o nome dela aparece na mensagem. Vale combinar também que Davi saiba da reunião antes, e não por ela.

**Correção, de 0 a 5.** Reconhece o problema sem ironia (1). Explica por que a solução pedida não resolve, com um fato (1). Oferece algo com data (1). Diz o que não está na sua alçada (1). Combinou com quem citou (1).
:::

### Suely sabia
Sobra uma pessoa nessa história. Suely tinha visto, em abril, que o preço interno explicava quase toda a piora das lojas. Não disse nada na reunião em que a fábrica foi aplaudida.

É tentador chamar isso de omissão. Veja do lugar dela. O preço foi fixado pelo chefe do seu chefe. Quem aplaudiu foi a presidência. Da última vez que ela corrigiu um número em público, ouviu "você podia ter me avisado antes". O silêncio tem um motivo que faz sentido, e um custo que cai em quem não estava sabendo.

Que saídas ela tinha? **Falar na hora** põe a verdade na sala e o chefe na parede. **Escrever depois ao chefe**, em duas linhas e uma tabela, dá a ele a chance de levar a correção como sua; se ele guardar o papel, Suely fica com o peso. **Mudar o relatório** resolve por outro caminho: se a folha mensal já trouxesse as duas linhas, ninguém precisaria de coragem em abril.

A terceira é a mais forte e a que menos depende de heroísmo. Ela exige que alguém com alçada aprove o formato em um mês **calmo**, quando o número novo não derruba ninguém. O preço é paciência: as lojas passam mais um trimestre injustiçadas. Há casos em que não se deve esperar. Se o número errado fosse decidir demissões ou bônus na semana seguinte, a conversa com o chefe teria de ser naquele dia, e por escrito.

::: exercicio Duas linhas para o chefe
Escreva a mensagem que Suely poderia ter mandado ao chefe na tarde da reunião. Limite: cinco frases, e só números que se possam conferir.
:::
::: solucao
Uma versão possível: "Antes que o resultado de hoje vá para o conselho, um detalhe que muda a leitura: o preço interno subiu de 1.000 para 1.200 no semestre. Isso sozinho tira 4 mil da Comércio e põe 10 mil na Indústria no nosso exemplo de 50 violões. Com o custo de fábrica, o grupo ficou igual. Quer que eu ponha essa linha no relatório de maio, ou prefere apresentar você mesmo?"

**Correção, de 0 a 5.** Diz por que importa agora (1). Traz um fato que se confere, e não uma acusação (2). Deixa saída para quem recebe (1). Termina com uma pergunta de resposta curta (1).
:::

**Um degrau acima.** Uma principal lê todo pedido estranho de estrutura como um relatório que falta. Uma diretora olha para o próprio aplauso: ela elogiou a fábrica por um ganho que veio da irmã, e ninguém na sala achou seguro dizer.

## Um caso real: dez centros no ar, e um terço do patrimônio fora do detalhe
Em junho de 2003, a agência espacial dos Estados Unidos anunciou que o seu novo módulo financeiro, feito sobre o SAP R/3, estava funcionando nos **dez centros** da agência. Era a terceira tentativa de modernizar as finanças; as duas anteriores tinham consumido 12 anos e 180 milhões de dólares declarados [@gao2003].

O escritório de auditoria do Congresso foi olhar. Dos 225 tipos de transação que a própria agência considerava críticos, 120 tinham sido testados e postos no ar. **Os outros 105 foram adiados** para cumprir o calendário. O custo completo por programa ainda dependia de uma estrutura de alocação que começou a ser desenhada depois da entrada em operação [@gao2003].

O achado que interessa a esta aula é mais fundo. Quase 11 dos 37 bilhões de dólares em bens e materiais estavam com empresas contratadas. Os relatórios mensais delas não diziam quanto do gasto era construção de equipamento. A agência lançava tudo como despesa e, de tempos em tempos, corrigia por um resumo feito à mão. Os auditores notaram que o módulo de bens previsto para depois **não resolveria isso**, porque a informação não nascia com o detalhe necessário [@gao2003].

A estrutura estava no ar. Faltava, na origem, a pergunta que daria a cada gasto o seu endereço. *Nenhum código recupera um detalhe que ninguém coletou.*

A agência discordou das conclusões, em parte por causa da data escolhida para o exame; os auditores mantiveram a posição, lembrando que a própria agência tinha declarado o módulo em plena operação naquele junho [@gao2003]. Ao ler um caso assim, guarde as duas versões.

Nicholas Berente e Youngjin Yoo estudaram o que as pessoas fizeram nos meses seguintes. Elas passaram a **afrouxar a ligação** entre o que faziam e o que o sistema supunha, no tempo, nos materiais, nos procedimentos e na interpretação. Os autores não tratam isso como sabotagem: era o jeito de atender a duas exigências que se contradiziam, a do controle central e a do trabalho local [@berente2012]. Em um estudo anterior do mesmo programa, eles separam dois finais. Quando o ajuste passa por uma pessoa ou por um sistema intermediário, pode chegar a um equilíbrio útil. Quando fica na **interpretação** de cada um, os dados do sistema perdem significado [@berente2008]. Dos dois, lemos os resumos.

Para a Sabiá, a diferença é concreta. Se a loja usa o depósito CONSERTO para outra coisa e avisa, há uma tabela de tradução. Se cada loja entende CONSERTO do seu jeito, o relatório soma ideias diferentes com o mesmo nome.

## O organograma novo não cabe em duas semanas
Otávio assume a diretoria comercial. Ele divide o país em quatro regionais e pede: "ponham as quatro no SAP até o dia 30". Ele não está errado em querer: sem isso, os quatro gerentes não terão meta nem resultado.

Kehinde faz a conta que ninguém fez. Uma **área de vendas** é a combinação de organização de vendas, canal e setor [@sapestrutura]. Hoje há 1 organização, 3 canais e 4 setores: 12 combinações possíveis. Com quatro organizações, seriam **48**. Cada cliente que compra em mais de uma precisa de dados de venda em cada uma. A documentação diz para que serve a organização de vendas: ela responde pela venda, e pertence a uma empresa só [@sapestrutura]. As regionais de Otávio respondem por metas. Vendem os mesmos produtos, em nome da mesma empresa, com a mesma tabela de preços.

Então há duas coisas com o mesmo nome. A **estrutura do sistema** muda pouco, porque carrega contratos, preços e história. O **organograma** muda quando muda a diretoria. Pôr o segundo dentro da primeira obriga a refazer cadastros a cada nova cabeça.

A saída foi uma etiqueta de região no cadastro do cliente, com data de início. Os quatro gerentes têm o seu número no dia 30. A troca tem preço, e Kehinde o diz a Otávio: *região como etiqueta não controla quem pode vender a quem; se as regionais passarem a ter preços próprios, voltamos aqui*.

A dificuldade não é invenção de quem quer trabalhar menos. Ola-Dapo Ajayi participou de seis implantações de ERP e as analisou em um doutorado profissional. Na maior, uma fabricante de alumínio com centenas de empresas legais, o que servia à manufatura atrapalhava o atacado, e a configuração era **revista sem parar por causa de reorganizações** [@ajayi2012, p. 126, 127 e 129]. O sistema era de outro fornecedor, e o autor trabalhava nos projetos que estudou, o que ele declara como limite [@ajayi2012, p. 180]. Diane Strong e Olga Volkoff, em três anos de estudo de outra implantação, deram nome aos dois lados do desajuste: às vezes o sistema **não tem** o que a organização precisa, e às vezes ele **impõe** o que ela não quer. Controle e papéis estão entre os seis domínios em que isso acontece [@strong2010].

::: exercicio Fale com Otávio em 45 segundos
Grave a resposta de Kehinde. Otávio é novo, tem pressa legítima e nunca ouviu "área de vendas". Você não pode usar nenhuma sigla.
:::
::: solucao
Uma versão possível: "Dia 30 você terá o resultado das quatro regionais, por gerente, com meta. Vou fazer isso marcando a região em cada cliente. Pensei em criar quatro estruturas de venda separadas, que é o que o pedido diz ao pé da letra, e isso quadruplicaria os cadastros e só ficaria pronto em meses. O que você perde com o meu jeito: o sistema não vai impedir um gerente de vender na região do outro. Se um dia as regionais tiverem preços diferentes, a gente refaz a conta. Posso seguir assim?"

**Correção, de 0 a 5.** Começa pelo que ele terá e quando (2). Diz o que se perde (1). Diz quando mudaria de ideia (1). Pede a decisão a quem ela pertence (1). Perde um ponto por sigla, e outro por comentar que diretorias passam.
:::

**Um degrau acima.** Uma principal mantém uma lista curta do que muda com a diretoria e do que muda com o contrato social. Uma diretora que chega pergunta, antes de desenhar as suas caixas, quantas vezes as caixas anteriores foram redesenhadas e quem refez os cadastros nos fins de semana.

## Quem hospeda também empresta a sua forma
Existe um jeito discreto de herdar uma estrutura: entrar no sistema de outra unidade. No caso da Petrolco, a contabilidade central atendia cerca de 200 empresas. Uma das opções era usar o SAP já montado nos Estados Unidos, onde os clientes estavam cadastrados de um certo modo e todos precisavam seguir o padrão [@cadili2005, p. 178 e 181]. Os autores deixam uma pergunta em aberto: quem adota um sistema hospedado acaba **imitando a organização de quem hospeda**? [@cadili2005, p. 185].

Ole Hanseth, Claudio Ciborra e Kristin Braa foram mais longe ao olhar uma grande empresa norueguesa que implantou SAP para ter mais controle. O que descrevem é deriva e efeitos que ninguém planejou: a infraestrutura cresce por remendos e escapa de quem a encomendou [@hanseth2001]. É um ensaio com um caso, do qual lemos o resumo. Ele equilibra o otimismo do modelo único.

## Quando esta regra atrapalha
**Quando o papel muda mais rápido que o sistema.** Uma empresa que compra outra por mês não pode esperar três assinaturas por unidade. Precisa de um modelo pronto e de uma área de espera em que a unidade nova funcione, marcada como provisória.

**Quando a empresa é pequena.** Uma loja, um CNPJ, um lugar: um centro e um depósito. Desenhar para o grupo que se sonha ser cria cadastro que alguém mantém por anos.

**Quando a exceção é o negócio.** Consignação, obra na casa do cliente, estoque em trânsito. O violão existe e não está em prateleira nenhuma da Sabiá. Forçar um centro para cada caso esconde a pergunta certa: *de quem é, e onde está?*

# agora
## Para a segunda-feira: a folha de abertura de uma unidade
Quando chegar o próximo "abre aí um centro para nós", não abra o sistema. Abra esta folha, com três pessoas em volta: contabilidade, operação e quem pediu.

1. **O que a pessoa quer enxergar ou separar?** Uma frase, nas palavras dela.
2. **De quem é?** O nome da empresa no papel e a inscrição do estabelecimento. Sem isso, pare.
3. **Tem estoque próprio, planejamento próprio ou custo próprio?** Dois "sim" apontam para centro. Nenhum aponta para depósito ou etiqueta.
4. **Quem vende por ali, por qual canal?** Se já existe canal, use.
5. **De que unidade vamos copiar?** Só de uma da mesma empresa. Leia o resultado em voz alta: unidade, lugar, dona.
6. **O que vai mudar em um ano?** Se a resposta for "a diretoria pode reorganizar", prefira etiqueta com data.
7. **Quem assina, e em quantos dias?** Prazo escrito. Assinatura sem prazo é veto.

Preenchida para Olinda:

| Pergunta | Resposta |
|---|---|
| Quer enxergar | quanto custa a oficina, separada da loja |
| De quem é | Sabiá Comércio; inscrição pedida em 12 de março, a confirmar |
| Próprios | estoque e custo, sim; planejamento, sim |
| Vende por | canal loja; os reparos entram como serviço |
| Cópia de | centro 2100, Recife, da mesma empresa |
| Pode mudar | se virar empresa própria, o assunto volta |
| Assinam | contabilidade, estoque e vendas, em 5 dias úteis |

A regra da Sabiá pede 15 dias. Metade deles era fila de assinatura. O prazo escrito mostra de quem é a fila, e isso exige cuidado: o objetivo é liberar a fila, e não expor a pessoa.

## Exercícios
Empresas, pessoas, inscrições e números são fictícios. Escreva antes de abrir a solução.

::: exercicio 1. Básico: que unidade, ou nenhuma?
Escolha entre mandante, empresa, centro, depósito, canal, ou "etiqueta no lançamento". (a) "Quero saber quanto cada linha de violão rende"; (b) "Vamos vender pela feira de domingo com a mesma tabela da loja"; (c) "A sala climatizada da fábrica precisa aparecer separada na contagem"; (d) "Abrimos uma firma em Portugal"; (e) "Os estagiários precisam errar à vontade".
:::
::: solucao
(a) Etiqueta: é uma pergunta sobre o produto, que atravessa lugares e empresas. (b) Provavelmente nenhuma: se a tabela é a mesma, a feira pode ser um dado do pedido; vira canal se tiver preço, prazo ou condição própria. (c) Depósito: é parte de um lugar. (d) Empresa, e um centro se houver estoque lá. (e) Mandante de treino.

O caso (b) separa quem decorou de quem perguntou. Um canal a mais multiplica cadastros.
:::

::: exercicio 2. Básico: três movimentos, dois balanços
O valor é medido por centro. Em maio: 10 violões vão de MONT para PRON em Tatuí; 5 violões, a 800, vão de Tatuí para o Recife por 1.000 cada; 5 jogos de cordas, a 50, vão do Recife para Olinda. Diga, para cada um, em quanto muda o estoque da Indústria, o da Comércio e o do grupo depois das eliminações.
:::
::: solucao
**MONT para PRON:** zero nos três.

**Tatuí para Recife:** a Indústria perde $5 \times 800 = 4.000$. A Comércio ganha $5 \times 1.000 = 5.000$. No grupo, o estoque continua 4.000: os 1.000 de diferença são lucro ainda não realizado e saem na eliminação. A mudança é **zero**.

**Recife para Olinda:** a Comércio não muda no total; 250 passam de um centro para outro, com documento contábil. Indústria e grupo, zero.

Quem respondeu "mais 1.000 no grupo" somou os dois balanços sem eliminar.
:::

::: exercicio 3. Intermediário: por quanto a média se move
Um centro tem $q$ unidades a um preço médio $p$ e recebe $x$ unidades por transferência, ao preço $r$ de quem envia. (a) Escreva a nova média. (b) Mostre que ela fica entre $p$ e $r$. (c) Mostre que o valor total da empresa não muda. (d) Olinda tem 20 jogos a 80. Quantos precisa receber, a 50, para a média chegar a 60?
:::
::: solucao
(a) $p' = \frac{qp + xr}{q + x}$.

(b) $p'$ é uma média ponderada de $p$ e $r$, com pesos $\frac{q}{q+x}$ e $\frac{x}{q+x}$, positivos e de soma 1. Logo fica entre os dois.

(c) Quem envia perde $x\,r$, e quem recebe ganha $x\,r$. A soma é a mesma.

(d) $\frac{1.600 + 50x}{20 + x} = 60$ dá $1.600 + 50x = 1.200 + 60x$, e $x = 40$.

Repare no uso: uma gerente que recebe muitas transferências pode "melhorar" a média sem comprar melhor. Antes de premiar, pergunte de onde veio a queda.
:::

::: exercicio 4. Intermediário, falado: o fechamento que não fecha
Iolanda liga às 18h: "faltam 3 violões entre o que a Indústria mandou e o que a Comércio recebeu. Acerta no sistema para eu fechar?". Você é a pessoa de arquitetura e tem acesso para ajudar. Responda em 40 segundos.
:::
::: solucao
Uma versão possível: "Não vou acertar o número, porque essa diferença é a única pista que temos dos três violões. O que posso fazer agora: listar as remessas do mês e mostrar em qual delas a conta diverge; leva meia hora. Com isso você decide se fecha com a diferença registrada como pendente, com o seu critério. Davi consegue contar a remessa amanhã às 8h. Quer que eu ligue para ele?"

**Correção, de 0 a 5.** Não ajusta, e diz o motivo (2). Oferece algo que cabe na noite de hoje (1). Deixa a decisão contábil com quem a tem (1). Põe um próximo passo com hora e nome (1). Perde dois pontos quem der uma aula sobre controle interno às seis da tarde.
:::

::: exercicio 5. Avançado: a soma que fecha por acaso
Abel afirma: "conferi a soma dos canais com o total e bateu, então a visão está certa". Dê um exemplo em que a soma bate e a visão está errada. Depois diga que teste ele deveria fazer.
:::
::: solucao
Três estoques de mesmo valor, 100. O primeiro pertence a dois canais ($n = 2$), o segundo a um ($n = 1$) e o terceiro a nenhum ($n = 0$). Os canais somam $200 + 100 + 0 = 300$, igual ao total. A visão conta um em dobro e esconde outro.

O teorema diz que a igualdade vale para **quaisquer** valores só se $n(e) = 1$ sempre. Com valores particulares, pode valer por coincidência. O teste é contar $n(e)$ para cada item e listar os que dão 0 e os que dão 2 ou mais. Conferir o total é necessário e não é suficiente.
:::

::: exercicio 6. Avançado: a divisa no meio da compra
A Sabiá Comércio compra 60% de uma escola de música, com CNPJ próprio, que vende violões da Indústria. Alguém propõe: "é do grupo, põe como um centro da Comércio". Diga o que está errado, que unidade a escola pede e que pergunta fica para a contabilidade.
:::
::: solucao
A escola é outra pessoa jurídica, com outra dona de 40%. Como centro da Comércio, o estoque dela cairia em um balanço que não é o seu, e a parte da outra sócia sumiria. Ela pede uma **empresa** no sistema, com pelo menos um centro, se for operar no mesmo SAP. Também é defensável que ela continue no sistema próprio e mande só os números para a consolidação, enquanto o volume for pequeno.

Para a contabilidade: a Comércio **controla** a escola? A norma de consolidação decide por controle, e ter mais da metade costuma apontar para isso, mas acordos entre sócios podem mudar a resposta. Se consolida, as vendas da Indústria para a escola entram nas eliminações, e a parte da outra sócia precisa aparecer.

O erro da proposta foi trocar "é nosso" por "é a gente".
:::

::: exercicio 7. Avançado, escrito: o centro que esconde
Um gerente pede um centro novo para um galpão que já existe, sem estoque próprio nem planejamento próprio. Você pergunta o motivo. Ele diz: "a auditoria interna olha o centro 2100 toda semana, e a gente queria trabalhar em paz". Escreva o que você responde a ele, o que registra e a quem leva.
:::
::: solucao
**A ele, sem sermão:** "Um centro novo não vai tirar o galpão da auditoria, porque ela enxerga a empresa inteira, e o pedido com esse motivo vai chamar mais atenção. Se a visita semanal atrapalha a operação, isso dá para resolver: posso ajudar a montar o relatório que ela pede, para vir uma vez por mês. Quer que a gente fale com ela juntos?"

**No registro do pedido:** a unidade solicitada, a falta de estoque e planejamento próprios, o motivo declarado, a decisão. Sem adjetivo e sem suposição.

**A quem leva:** a quem aprova estruturas, junto com o pedido, como qualquer outro. Se houver sinal de que algo está sendo escondido, e não só de cansaço com visitas, o caminho é o canal de integridade da empresa. Investigar por conta própria não é tarefa da arquitetura, e pode expor você e um inocente.

**Correção, de 0 a 5.** Recusa a estrutura pelo critério, e não pela moral (1). Separa incômodo legítimo de ocultação, sem acusar (2). Registra o motivo com as palavras ditas (1). Usa o canal certo se houver indício (1).

**Um degrau acima.** Uma diretora repara que a auditoria virou um peso a evitar. Ela pergunta à auditora o que essas visitas encontraram em um ano, e ao gerente quantas horas elas tomam.
:::

## Uma questão de qualificação: dois grupos viram um
A Sabiá se junta ao grupo Curió, de pandeiros. Você recebe:

- A Curió tem 9 empresas no SAP e 4 inscrições de empresa no papel.
- Todas as lojas da Curió são depósitos de um centro único, chamado BRASIL.
- O valor do estoque da Curió é medido por empresa; o da Sabiá, por centro.
- As duas usam planos de contas diferentes, e o ano fiscal da Curió termina em março.
- A diretora financeira quer "um custo só, comparável" em 90 dias. O diretor da Curió avisa: "não mexam no que funciona".

Escreva, em até uma página: o que você pergunta antes de propor; duas propostas, com o que cada uma entrega em 90 dias; o que não promete; e como conversa com o diretor da Curió.

::: solucao
**Perguntas primeiro.** Que papel têm as cinco empresas que não estão no papel? Podem ser unidades de negócio, de um cenário que a própria SAP já ensinou. O centro único foi escolha ou pressa? Alguém calcula custo ou planeja produção de pandeiros? Se sim, a documentação pede valorização por centro. Por que o ano termina em março?

**Proposta A: juntar por cima.** Os dois sistemas ficam como estão. Os números sobem para uma consolidação com tradução de contas e calendário. Em 90 dias, a diretora tem um custo comparável **por linha de produto e por mês**, com ressalvas escritas. O preço é manter duas estruturas e uma tabela de tradução com dona.

**Proposta B: trazer a Curió para a estrutura da Sabiá.** Quatro empresas, um centro por loja, valor por centro, contas e ano iguais. É o que permite uma só área de custos, porque ela exige o mesmo plano de contas e o mesmo ano fiscal. Não cabe em 90 dias: implica decidir o que fazer com estoque, pedidos em aberto e história. Em 90 dias, entrega o desenho aprovado e **uma** loja funcionando.

**Não prometer:** comparação por loja da Curió antes de haver centros; custo "igual" enquanto uma casa usa média da empresa e a outra, do centro. O exemplo das cordas mostra que as duas dão números diferentes com os mesmos fatos.

**Com o diretor da Curió:** a frase dele guarda uma informação. Pergunte o que funciona, e para quem, e peça que ele mostre um fechamento. Leve à diretora o que ouvir, com o crédito dele. Se a decisão for B, ele precisa saber antes do anúncio o que muda no trabalho da equipe, e ter voz na ordem das lojas.

**Critérios, de 0 a 10.** Pergunta o motivo das nove empresas antes de julgá-las (2). Liga a área de custos única às suas duas condições (2). Separa o que entrega em 90 dias do que não entrega (2). Percebe que as formas de medir valor impedem a comparação direta (2). Trata a resistência como fonte de informação, sem ceder nem atropelar (2).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Nas empresas brasileiras que usam um ERP de grupo, com que frequência a estrutura do sistema diverge do cadastro legal, e quem descobre a divergência?

**Método.** Em 10 a 15 empresas, compare a lista de empresas e centros do sistema com as inscrições ativas. Classifique cada diferença: escolha antiga documentada, escolha antiga esquecida ou erro. Para cada erro, reconstrua quem percebeu e por qual relatório.

**Dado.** Duas listas por empresa e uma entrevista de uma hora com a contabilidade. Peça só códigos e raízes, sem valores.

**Ameaças.** Empresas com problemas tendem a recusar. O que hoje parece erro pode ter sido certo antes de uma reorganização. E quem classifica precisa estar às cegas quanto à versão contada pela empresa: use duas pessoas e compare.

# lembrar
## O que está firme e o que é aposta
**Documentado:** cada centro pertence a uma empresa; a área de vendas combina três unidades; várias empresas na mesma área de custos exigem o mesmo plano de contas e o mesmo ano fiscal; a transferência entre áreas de valorização gera documento contábil. São regras do produto, lidas em dezembro de 2026.

**Lei e norma:** a eliminação de resultados dentro do grupo; o ICMS que não incide na transferência entre estabelecimentos do mesmo titular, com a opção de equiparar; IBS e CBS no mesmo sentido. A aplicação ao seu caso é de quem assina pela contabilidade e pelo fiscal.

**Demonstrado aqui:** a soma dos grupos só é confiável, para quaisquer valores, quando cada item pertence a exatamente um; a média depois de uma transferência fica entre as duas anteriores; o lucro do grupo não depende do preço interno, no exemplo sem impostos.

**Apoiado por estudos, com limite:** o encaixe entre interdependência e ERP, em 111 fábricas; o afrouxamento da ligação com o sistema, em uma agência; a configuração revista a cada reorganização, em uma multinacional.

**Leitura da aula:** erro de estrutura como erro de autoridade; o pedido de uma empresa como pedido para ser vista; a etiqueta com data no lugar do organograma.

**Até onde lemos.** Das 29 obras desta aula, oito foram lidas só no resumo ou na prévia pública. São elas que sustentam boa parte do que se diz aqui sobre poder e afrouxamento. Quem for citar esses pontos deve abrir os artigos.

## O que está em disputa hoje
**Um modelo único para o grupo todo?** A favor: comparação, custo menor de manter, menos lugares para errar. Contra: Gattiker e Goodhue indicam que unidades muito diferentes ganham menos com a integração, e Hanseth e colegas mostram o controle escapando de quem o procurava. As duas posições cabem na mesma regra: padronize o que as unidades trocam entre si e deixe livre o que cada uma faz sozinha.

**Visibilidade liberta ou vigia?** Markus olha para quem perde poder. Decoster ouviu pessoas que não se sentiram vigiadas. Falta quase sempre a pergunta do meio: quem *entende* o que está vendo?

**Quem deve ser dono da estrutura?** A contabilidade responde por balanços, a operação vive nos centros, vendas pensa em canais. Dar a uma só simplifica e cega. Dar a todas cria fila. As três assinaturas da Sabiá são um meio-termo, e valem enquanto tiverem prazo.

## Perguntas em aberto, e como investigar
**Quanto custa trocar um centro de empresa depois de dois anos de uso?** Não encontramos número público. Um registro de horas em cinco projetos já mudaria a conversa, que hoje se faz por medo ou por otimismo.

**A estrutura copiada de quem hospeda muda a organização de quem entra?** Cadili e Whitley pediram esse estudo em 2005. Seria preciso retratar cargos e fluxos antes e um ano depois, em unidades que aderiram e em unidades que esperaram.

**Etiquetas com data resolvem mesmo as reorganizações?** É a aposta desta aula. O risco é acumular vinte etiquetas que ninguém preenche. Meça a parcela de lançamentos com etiqueta vazia, seis meses depois de criada.

## O que faria esta aula mudar
Uma mudança do produto que permita um centro em várias empresas derrubaria a linha 2. Uma nova regra de imposto mudaria o mapa de Iolanda. E um estudo que mostrasse empresas com muitas empresas no sistema fechando mais rápido obrigaria a rever a regra de Abel.

## Seis perguntas para levar
1. De quem é, no papel?
2. Onde o valor é medido?
3. A quantos grupos cada item pertence?
4. Quem fixa o preço entre as empresas, e quem perde com ele?
5. Isto muda com o contrato social ou com a diretoria?
6. Quem ficou invisível neste desenho?

O violoncelo pode mudar de armário quantas vezes quiser. Antes de atravessar o pátio, alguém precisa dizer em voz alta o nome da outra escola.
