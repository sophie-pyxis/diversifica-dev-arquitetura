# ideia
## Três mudanças diferentes receberam o mesmo nome
A primeira passada juntou duas novidades em uma frase: a situação entrou no pedido, e a contabilidade passou a dividir a linha com os custos. O material de treinamento da SAP chama a primeira de **desnormalização** [@sapmodelo]. O nome pegou, e atrapalha. Há três operações distintas aqui, e cada uma troca um risco por outro.

| O que mudou | Exemplo | O que é, com precisão | O que se ganha | O que se perde |
|---|---|---|---|---|
| duas tabelas com a mesma chave viram uma | `vbuk` entra em `vbak` | uma partição vertical é desfeita | acaba o caso "pedido sem situação" | mexer na situação passa a tocar a linha do pedido |
| tabelas de total deixam de ser gravadas | totais por conta e por centro de custo | um dado derivado passa a ser calculado na leitura | o total não diverge das linhas | cada leitura paga a soma |
| dois diários paralelos viram um | contabilidade e custos na `acdoca` | dois registros do mesmo fato são unidos | não há segundo número para o mesmo fato | uma área perde a tabela que era só dela |

A última coluna é a que as apresentações costumam pular. A terceira linha dela é assunto de gente, e volta mais adiante com uma cerâmica, um conserto de R\$ 120 mil e uma pessoa que tinha razão.

## Juntar por chave igual não desnormaliza nada
Para conferir a palavra, é preciso a definição.

::: definicao Dependência funcional e BCNF
Em uma tabela com colunas $U$, vale a **dependência funcional** $X \to Y$ quando duas linhas iguais em $X$ são sempre iguais em $Y$. A tabela está na **forma normal de Boyce e Codd** (BCNF) quando, em toda dependência não trivial $X \to Y$, o lado $X$ já determina a linha inteira. O livro de Abiteboul, Hull e Vianu resume a intenção em uma frase curta: não representar o mesmo fato duas vezes [@abiteboul1995, p. 251].
:::

Na `vbak` antiga, mandante e número determinam o valor. Na `vbuk`, mandante e número determinam a situação. Junte as duas: mandante e número determinam o valor e a situação. O lado esquerdo continua sendo a chave. Se a tabela estava em BCNF, continua em BCNF. **Nenhum fato passou a ser escrito duas vezes.** O que existia antes era uma tabela cortada ao meio, na vertical, e o corte foi desfeito.

A distinção tem consequência prática. Quem ouve "desnormalizou" espera o defeito típico da desnormalização: a cópia que envelhece. Procura o defeito errado. Nessa mudança, o risco de cópia velha **diminuiu**, porque sumiu a possibilidade de o pedido existir e a situação não.

Há, sim, uma redundância escondida, e ela não aparece em nenhuma dependência dentro de uma tabela. Se a situação do cabeçalho resume a situação dos itens, ela é um dado **derivado**: alguém poderia recalculá-la lendo os itens. Martin Kleppmann separa os sistemas em dois papéis: o de registro, que guarda cada fato uma vez, e o derivado, que pode ser refeito a partir do primeiro; valor desnormalizado, índice e visão materializada estão no segundo grupo [@kleppmann2017, p. 386]. A situação geral do pedido era derivada antes e continua sendo depois. Mudou de endereço.

::: teorema Quando as duas consultas da aula são a mesma
Seja $K$ a tabela de pedidos, com chave $k$, e $S$ a de situações, com a coluna $k$ e a coluna $g$. A junção $K \bowtie S$ devolve exatamente uma linha por pedido **se e somente se** cada chave de $K$ aparece em $S$ exatamente uma vez.
:::
::: demonstracao
Um pedido de chave $k$ gera, na junção, uma linha para cada linha de $S$ com a mesma chave. Seja $n_k$ esse número. A junção tem uma linha por pedido quando $n_k = 1$ para todo $k$ em $K$, e só nesse caso. Se $n_k = 0$, o pedido some. Se $n_k \ge 2$, ele se repete, e o valor dele é somado $n_k$ vezes. Situações cuja chave não está em $K$ não geram linha e não mudam o resultado.
:::

É por isso que a frase "a resposta do negócio não mudou", da primeira passada, tem uma condição. Ela vale para uma base em que toda situação tem pedido e todo pedido tem uma situação. Em uma base com vinte anos, essa condição é uma hipótese a testar.

```sql rodar
CREATE TABLE pedido (mandt VARCHAR, vbeln VARCHAR,
                     netwr INTEGER);
INSERT INTO pedido VALUES
  ('300', '5001', 1200), ('300', '5002', 900),
  ('300', '5003', 400), ('300', '5004', 700);
CREATE TABLE situacao (mandt VARCHAR, vbeln VARCHAR,
                       gbstk VARCHAR);
INSERT INTO situacao VALUES
  ('300', '5001', 'C'), ('300', '5002', 'B'),
  ('300', '5003', 'A'), ('300', '5003', 'B');

SELECT 'INNER JOIN' AS consulta, count(*) AS linhas,
       sum(netwr) AS valor
FROM pedido JOIN situacao USING (mandt, vbeln)
WHERE gbstk <> 'C'
UNION ALL
SELECT 'LEFT JOIN', count(*), sum(netwr)
FROM pedido
LEFT JOIN situacao USING (mandt, vbeln)
WHERE gbstk IS DISTINCT FROM 'C'
ORDER BY consulta;

SELECT vbeln, count(gbstk) AS situacoes
FROM pedido
LEFT JOIN situacao USING (mandt, vbeln)
GROUP BY vbeln HAVING count(gbstk) <> 1
ORDER BY vbeln;
```

A consulta de dentro (`INNER JOIN`) mostra 3 linhas e perde o pedido 5004, que não tem situação. O pedido 5003 aparece duas vezes. A de fora (`LEFT JOIN`) recupera o 5004 e continua contando o 5003 em dobro. A última consulta é a que se roda **antes** de migrar: ela lista as chaves em que $n_k$ não é 1. No modelo novo, uma coluna dentro da linha não consegue ter zero nem duas situações por pedido, a não ser que aceite nulo. O defeito não foi consertado pela migração. Alguém teve de decidir o que pôr naquela coluna, e essa decisão merece registro.

## A ideia de guardar o fato e calcular o resto é mais velha que o SAP
Em 1969, George Sorter fez parte de um comitê que escrevia uma teoria básica da contabilidade. Ele contou que o grupo chegou às mesmas recomendações por dois caminhos. Um lado supunha conhecer as necessidades de quem usa os números, e queria entregar o valor pronto. O outro, o dos **eventos**, dizia que o papel da contabilidade era informar os fatos econômicos relevantes, úteis para decisões que ninguém sabe de antemão quais são [@sorter1969].

Treze anos depois, William McCarthy propôs um modelo de dados para contabilidade em um ambiente compartilhado, em que contadores e outras áreas precisam das mesmas informações. As peças são recursos, eventos e agentes, ligados entre si [@mccarthy1982]. Dunn e McCarthy voltaram ao assunto para desfazer uma confusão: contabilidade de eventos, contabilidade em banco de dados e o modelo de recursos, eventos e agentes são coisas bem diferentes, apesar de muita gente tratá-las como uma só [@dunn1997].

Em 2009 e 2014, Hasso Plattner, um dos fundadores da SAP, defendeu a versão de engenharia: um banco em memória, por coluna, soma rápido o bastante para que os totais não precisem ser gravados junto com cada lançamento [@plattner2009; @plattner2014, p. 1722].

Vista nessa linha, a `acdoca` responde a uma pergunta de 1969 com uma máquina de 2014. A resposta é parcial. A linha do lançamento já nasce com conta contábil: alguém interpretou o fato antes de gravar. No projeto de McCarthy, a conta seria uma leitura do evento, e não parte dele. Esta comparação é da aula. Ela serve para uma pergunta concreta de projeto: **o que ainda se consegue refazer a partir desta linha, e o que já foi decidido quando ela foi escrita?**

## O que fica para as aulas vizinhas
Os nomes das unidades (mandante, empresa, centro) são de [aula:saporg]. O produto e as edições são de [aula:sapmapa]. Como somar por fora de junção, e o que o otimizador faz, está em [aula:join]. A diferença entre linha e coluna no disco é de [aula:colunar], e a de carga transacional e analítica é de [aula:oltp]. Tirar os dados do sistema para outro lugar é [aula:sapextrair]. Aqui ficam a forma das tabelas, a prova de que duas consultas dizem o mesmo e as pessoas que perdem ou ganham com isso.

# imagine
## A lavanderia acerta no papel e esconde o balcão
A sacola com a situação escrita no próprio papel acerta o principal: some a caminhada, some a chance de o quadro ter uma linha a menos. Três coisas ficaram fora do desenho.

**O quadro deixava duas pessoas trabalharem ao mesmo tempo.** Enquanto uma pesava a sacola, outra marcava "pronta" na parede. Com tudo no mesmo papel, as duas querem a mesma sacola. No banco, isso tem nome: disputa pela linha. A troca costuma compensar, porque ler a situação é muito mais comum do que mudá-la, e "costuma" é uma palavra para medir na sua carga.

**Duas lavanderias dividem a prateleira.** A sacola 17 da unidade de treino e a 17 de verdade estão lado a lado. O número no papel não diz de qual delas se trata. Esse é o mandante, e o papel novo não resolve nada sobre ele.

**Havia um segundo quadro, no escritório.** Nele, a gerente anotava quanto cada máquina custou no mês, do jeito dela. Quando a dona da lavanderia manda usar só o papel das sacolas, a gerente perde um quadro que ninguém mais entendia e do qual a escala de trabalho dependia. A história da `acdoca` é mais a do segundo quadro do que a do primeiro.

# preveja
## Três previsões que quase todo mundo erra
**"A consulta nova é mais curta, então o sistema novo é mais simples."** A consulta encolheu porque o trabalho mudou de lugar. Quem gravava em duas tabelas agora grava em uma. Quem somava uma vez por lançamento agora soma uma vez por leitura. O comprimento do SQL mede o que a pessoa escreve, e não o que a empresa paga.

**"Se a consulta antiga quebrou, eu vou saber."** Depende da tabela. A SAP trocou várias tabelas de totais, índices e linhas por **visões com o mesmo nome**, justamente para que as leituras antigas continuassem funcionando [@sapconversao, p. 32]. Uma leitura da antiga `coep` é desviada para uma visão, que busca os dados nas tabelas novas [@sapvisoes, p. 5]. O relatório velho roda, devolve um número e ninguém fica sabendo que ele passou a ler outra coisa. A gravação é diferente: essas visões só aceitam leitura, e programa próprio que gravava nelas precisa ser trocado [@sapconversao, p. 41].

**"Sem duas tabelas, não há mais conferência."** Some a conferência entre aquelas duas. A própria orientação de conversão da SAP pede verificação de consistência e reconciliação entre as áreas antes de migrar, e avisa que, depois, ainda é preciso reconciliar os dados e testar manualmente [@sapconversao, p. 33].

## Antes de ler o resultado, conte
Um hábito vale mais que decorar tabelas. Diante de qualquer consulta sobre dados de ERP, escreva quatro números antes de rodar:
1. quantos mandantes há na base que você está lendo;
2. quantos livros contábeis há no diário;
3. quantas moedas aparecem nas empresas do filtro;
4. quantas linhas a chave inteira deveria devolver.

Se o resultado sair 2, 3 ou 10 vezes maior do que o esperado, o culpado costuma estar em um dos três primeiros. Um múltiplo inteiro é a assinatura de filtro esquecido. Uma diferença quebrada, de 50 em 500, tem outra causa.

# rodar
## Um lançamento custava quinze passos
Plattner descreve o que acontecia quando alguém lançava a fatura de um fornecedor com três linhas no desenho antigo. O sistema fazia dez inserções e cinco atualizações: o cabeçalho e as três linhas na contabilidade, as mesmas linhas repetidas nas listas de partidas em aberto e de impostos, o cabeçalho e a linha nos custos, e cinco totais somados no lugar. No desenho sem totais, ficam quatro inserções: um cabeçalho e três linhas [@plattner2014, p. 1725].

```svg alt="À esquerda, quinze quadrados: dez azuis com sinal de mais e cinco amarelos com seta de volta. À direita, quatro quadrados azuis" legenda="Cada quadrado é um passo do lançamento da mesma fatura. Os azuis criam linha. Os amarelos mudam um total que outras pessoas também querem mudar. São eles que formam fila."
<svg viewBox="0 0 400 218" font-family="system-ui"><rect width="400" height="218" fill="#0f1419"/><text x="100" y="26" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">com totais</text><text x="306" y="26" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">sem totais</text><path d="M206 12V214" stroke="#475569" stroke-width="2" stroke-dasharray="6 5"/><rect x="18" y="44" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M32 51v14M25 58h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="52" y="44" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M66 51v14M59 58h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="86" y="44" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M100 51v14M93 58h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="120" y="44" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M134 51v14M127 58h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="154" y="44" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M168 51v14M161 58h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="18" y="80" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M32 87v14M25 94h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="52" y="80" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M66 87v14M59 94h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="86" y="80" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M100 87v14M93 94h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="120" y="80" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M134 87v14M127 94h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="154" y="80" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M168 87v14M161 94h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="18" y="116" width="28" height="28" rx="5" fill="#3a3214" stroke="#facc15" stroke-width="2.5"/><path d="M26 133q6-12 12-3l-1 5" fill="none" stroke="#facc15" stroke-width="2.5"/><rect x="52" y="116" width="28" height="28" rx="5" fill="#3a3214" stroke="#facc15" stroke-width="2.5"/><path d="M60 133q6-12 12-3l-1 5" fill="none" stroke="#facc15" stroke-width="2.5"/><rect x="86" y="116" width="28" height="28" rx="5" fill="#3a3214" stroke="#facc15" stroke-width="2.5"/><path d="M94 133q6-12 12-3l-1 5" fill="none" stroke="#facc15" stroke-width="2.5"/><rect x="120" y="116" width="28" height="28" rx="5" fill="#3a3214" stroke="#facc15" stroke-width="2.5"/><path d="M128 133q6-12 12-3l-1 5" fill="none" stroke="#facc15" stroke-width="2.5"/><rect x="154" y="116" width="28" height="28" rx="5" fill="#3a3214" stroke="#facc15" stroke-width="2.5"/><path d="M162 133q6-12 12-3l-1 5" fill="none" stroke="#facc15" stroke-width="2.5"/><rect x="238" y="44" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M252 51v14M245 58h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="272" y="44" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M286 51v14M279 58h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="306" y="44" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M320 51v14M313 58h14" stroke="#6aaeff" stroke-width="2.5"/><rect x="340" y="44" width="28" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><path d="M354 51v14M347 58h14" stroke="#6aaeff" stroke-width="2.5"/><text x="100" y="176" font-size="15" text-anchor="middle" fill="#6aaeff">10 inserções</text><text x="100" y="200" font-size="15" text-anchor="middle" fill="#facc15">5 atualizações</text><text x="306" y="102" font-size="15" text-anchor="middle" fill="#6aaeff">4 inserções</text><text x="306" y="126" font-size="15" text-anchor="middle" fill="#a9b7c6">0 atualizações</text><circle class="pulso" r="4" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M18 158H188"/></circle><circle class="pulso" r="4" fill="#e6edf3"><animateMotion dur="1.2s" repeatCount="indefinite" path="M238 80H368"/></circle></svg>
```

Ele mediu a troca em um ambiente produtivo: o lançamento simplificado, em um banco em memória por coluna, foi **2,5 vezes mais rápido** que o clássico, em um banco por linha em disco [@plattner2014, p. 1725]. Em uma semana de uso real, as atualizações caíram para 0,5% da carga. A leitura subiu de 86% para 98% do tempo de execução, porque agora o total é somado na hora de ler [@plattner2014, p. 1726].

Leia o 2,5 com calma. A conta de passos caiu de 15 para 4, ou 3,75 vezes. O tempo caiu menos. O artigo explica parte: inserir uma linha inteira em um banco por coluna é mais lento do que em um banco por linha [@plattner2014, p. 1724]. O ganho veio **apesar** da coluna, no lado da escrita. A coluna entra para pagar a outra metade da troca, que é somar na leitura.

## O experimento que faltou tem quatro cantos
A medida compara o canto "linha, disco, com totais" com o canto "coluna, memória, sem totais". Mudaram três coisas de uma vez: a organização dos dados, onde eles moram e o desenho das tabelas. O resultado não diz quanto cabe a cada uma.

```svg alt="Quadro de dois por dois: linha com totais e coluna sem totais foram medidos; coluna com totais e linha sem totais estão tracejados, sem medida" legenda="As colunas trocam o banco. As linhas trocam o desenho das tabelas. A seta mostra a comparação publicada, na diagonal: ela muda as duas coisas de uma vez."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="166" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">linha, em disco</text><text x="312" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">coluna, memória</text><text x="84" y="86" font-size="15" text-anchor="end" fill="#a9b7c6">com totais</text><text x="84" y="176" font-size="15" text-anchor="end" fill="#a9b7c6">sem totais</text><rect x="96" y="36" width="140" height="82" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="166" y="82" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">medido</text><rect x="242" y="36" width="140" height="82" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="7 5"/><text x="312" y="82" font-size="15" text-anchor="middle" fill="#a9b7c6">falta</text><rect x="96" y="126" width="140" height="82" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="7 5"/><text x="166" y="172" font-size="15" text-anchor="middle" fill="#a9b7c6">falta</text><rect x="242" y="126" width="140" height="82" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="312" y="172" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">medido</text><path d="M222 104L254 138" stroke="#facc15" stroke-width="4"/><path d="M258 143l-13-3 7-8z" fill="#facc15"/></svg>
```

Um desenho de quatro cantos separaria os efeitos. Faltam o banco em memória por coluna **com** os totais, e o banco por linha **sem** eles. O segundo canto não é absurdo: em 2004, Graefe e Zwilling propuseram técnicas para manter visões de resumo dentro da transação eliminando a disputa entre quem lê e quem grava, e entre quem grava, em vários casos [@graefe2004]. A ideia de base é que somas comutam: somar 5 e depois 3 dá o mesmo que somar 3 e depois 5, e o banco pode aceitar as duas sem fila.

Isso muda a frase que se repete em reunião. "O total gravado era um mal necessário do disco" é uma tese de quem vendia o banco novo, com um argumento bom e uma medida incompleta. O que o artigo sustenta é mais modesto: **aquele conjunto, naquela empresa, ficou mais rápido para gravar e mais simples de programar.** Um dado a favor vem de fora do lançamento: na versão antiga, cada linha inserida causava em média 3,4 inserções ou mudanças em outras tabelas do mesmo módulo [@plattner2014, p. 1726].

## De onde saiu a economia de espaço
O mesmo artigo mostra um ERP de 7,1 TB que passou a 1,8 TB no banco por coluna, e estima 0,8 TB sem totais, índices e repetições [@plattner2014, p. 1727]. As apresentações dizem "quase nove vezes menor" e dão o crédito ao desenho novo. Faça a conta em etapas.

A primeira divide por 3,9 e foi medida. A segunda divide por 2,25 e é **estimativa** do autor. Para repartir um ganho multiplicativo, usa-se o logaritmo:

$$ \frac{\ln(7{,}1/1{,}8)}{\ln(7{,}1/0{,}8)} = \frac{1{,}37}{2{,}18} \approx 63\% $$

Perto de dois terços da redução vêm de guardar por coluna, com compressão. O desenho sem repetição responde pelo terço que ainda era previsão. A divisão pelo logaritmo é uma escolha da aula; em terabytes, a primeira etapa leva 5,3 dos 6,3 poupados, e a desproporção fica maior.

Por que a compressão rende tanto em ERP? Krueger e colegas examinaram dados de 12 empresas clientes da SAP e viram que a maioria das colunas de contabilidade e de estoque usa poucos valores distintos [@krueger2011, p. 62]. Faz sentido para quem já preencheu um lançamento: conta, empresa, moeda e centro de custo saem de listas. Os dois artigos têm autores do instituto fundado por Plattner. Não encontramos, nesta busca, uma repetição independente dessas medidas.

## Um total gravado pode mentir, e um total calculado só repete
Rode o caso pequeno. A tabela de totais nasceu certa. Depois, alguém inseriu uma linha por um caminho que não passava pela atualização do total.

```sql rodar
CREATE TABLE linha (doc INTEGER, conta VARCHAR,
                    centro VARCHAR, regiao VARCHAR,
                    valor INTEGER);
INSERT INTO linha VALUES
  (1, '6100', 'LOJA', 'SUL', 200),
  (2, '6100', 'OFICINA', 'SUL', 300),
  (3, '6200', 'LOJA', 'NORTE', 80);
CREATE TABLE total_conta AS
  SELECT conta, sum(valor) AS valor
  FROM linha GROUP BY conta;

INSERT INTO linha VALUES (4, '6100', 'LOJA', 'NORTE', 50);

SELECT t.conta, t.valor AS guardado, sum(l.valor) AS calculado
FROM total_conta AS t JOIN linha AS l USING (conta)
GROUP BY t.conta, t.valor ORDER BY t.conta;

SELECT regiao, sum(valor) AS valor
FROM linha GROUP BY regiao ORDER BY regiao;
```

O total gravado diz 500, e as linhas somam 550. Com o total calculado, essa divergência não tem onde existir. A segunda consulta mostra o outro ganho: ninguém previu um total por região, e ele saiu mesmo assim.

::: teorema A conferência que o modelo novo dispensa
Seja $L$ o conjunto de linhas do diário, cada uma com conta, centro de custo e valor. Se o total por conta e o total por conta e centro são somas sobre o **mesmo** $L$, então, para toda conta $a$,
$$ \sum_{c} T(a, c) = T(a). $$
:::
::: demonstracao
As linhas da conta $a$ se repartem pelos valores do centro de custo, contando "sem centro" como um valor. Cada linha cai em uma parte só. Somar as partes é somar todas as linhas da conta, em outra ordem. A igualdade usa somente que a soma não depende da ordem e que nenhuma linha fica de fora nem entra duas vezes.
:::

O teorema é quase uma banalidade, e a força dele está na hipótese. **Mesmo $L$.** Se o relatório de custos lê o livro principal e o contábil lê outro, a igualdade cai. Se um deles descarta as linhas sem centro de custo, cai também. A conferência entre as áreas não foi substituída por um controle melhor. Ela virou uma identidade, enquanto as duas lerem as mesmas linhas.

E repare no que a identidade não garante: que as linhas estejam certas. Uma fatura lançada no centro errado aparece errada nos dois relatórios, com perfeita concordância. No modelo antigo, a divergência entre as tabelas às vezes denunciava um erro de digitação. Esse alarme, ruim e barato, deixou de tocar. Alguma outra verificação precisa ocupar o lugar dele.

# linhas
## A junção sem mandante erra uma quantidade previsível
No defeito da primeira passada, um pedido de treino emprestou a situação a um pedido de verdade. Foi uma linha a mais. Em uma base real, dá para calcular quantas serão antes de rodar.

::: teorema Quantas linhas falsas
Sejam $V_1, \dots, V_m$ os conjuntos de números de documento de cada mandante. Se a consulta filtra o mandante 1 de um lado e junta só pelo número, com uma situação por documento, o resultado tem
$$ |V_1| + \sum_{j \ge 2} |V_1 \cap V_j| $$
linhas antes do filtro de situação.
:::
::: demonstracao
Fixe um documento $v$ de $V_1$. Do outro lado, há uma linha com o número $v$ para cada mandante que o usa. A do próprio mandante 1 é a certa. As outras são uma por $j \ge 2$ com $v \in V_j$. Some sobre $v$ e troque a ordem da soma.
:::

A fórmula aponta o que torna o erro grave. Não é a quantidade de mandantes. É a **sobreposição** dos números. Um mandante de teste copiado do de produção tem quase todos os números iguais, e a consulta dobra. Um mandante de treino, com numeração própria, quase não atrapalha, e o defeito dorme até o dia da próxima cópia.

```sql rodar
CREATE TABLE pedido AS
  SELECT m.mandt, 5000 + n AS vbeln
  FROM (VALUES ('300', 1000), ('800', 400), ('900', 100))
       AS m(mandt, quantos), range(1, 1001) AS r(n)
  WHERE n <= quantos;

SELECT 'chave inteira' AS juncao, count(*) AS linhas
FROM pedido AS k
JOIN pedido AS s
  ON s.mandt = k.mandt AND s.vbeln = k.vbeln
WHERE k.mandt = '300'
UNION ALL
SELECT 'so o numero', count(*)
FROM pedido AS k
JOIN pedido AS s ON s.vbeln = k.vbeln
WHERE k.mandt = '300'
UNION ALL
SELECT 'numero, sem mandante', count(*)
FROM pedido AS k
JOIN pedido AS s ON s.vbeln = k.vbeln
ORDER BY linhas;
```

O mandante 300 tem 1.000 pedidos, o 800 repete 400 deles e o 900 repete 100. Com a chave inteira, 1.000 linhas. Só pelo número, $1000 + 400 + 100 = 1500$. Sem filtro de mandante em lado nenhum, a conta muda. Cada mandante consigo mesmo dá $1000 + 400 + 100 = 1500$, que só por coincidência repete o número de cima. Cada par com números em comum gera linhas nos dois sentidos: 300 com 800, 300 com 900 e 800 com 900. O total é $1500 + 2 \times (400 + 100 + 100) = 2700$.

## Quem filtra o mandante por você, e quando para de filtrar
A documentação de exemplos da SAP descreve o ABAP SQL como uma linguagem que cuida do mandante de forma implícita: o programa enxerga o mandante em que a pessoa entrou. No SQL nativo do banco, esse cuidado não existe, e quem escreve precisa passar o mandante [@sapsql]. No ABAP clássico, dá para desligar a proteção com uma cláusula; na versão da linguagem restrita à nuvem, não.

O mesmo desenho aparece fora da SAP. O PostgreSQL tem políticas de linha, que acrescentam um filtro a toda consulta. A documentação avisa quem fica de fora: superusuários, papéis com permissão de ignorar a regra e, em geral, a própria dona da tabela [@pgrls]. Sistemas que hospedam várias empresas em um banco só vivem com o mesmo problema.

A lição atravessa os produtos. **Filtro automático é propriedade do caminho, e não do dado.** Quando a tabela é copiada para um lago de dados, o dado viaja, e o filtro fica. A primeira camada do lago precisa dele escrito, com teste. Uma prova barata: contar mandantes distintos em cada tabela que chega e falhar se houver mais de um onde se espera um.

## O livro contábil tem uma regra para cada tipo
A primeira passada filtrou `rldnr = '0L'` e evitou o total em dobro. Falta dizer por que ele dobraria, e quando filtrar um livro só dá resposta **incompleta**.

O material da SAP distingue dois tipos. O livro **padrão** guarda o conjunto completo de lançamentos. Todo sistema tem um livro padrão principal, por padrão o `0L`, e pode ter outros em paralelo, por exemplo para uma norma contábil diferente. Um lançamento que não é específico de um livro é gravado igual em todos os livros padrão. O livro de **extensão** é diferente: ele guarda os próprios ajustes, e a leitura acrescenta a eles o que está no livro padrão de baixo [@saplivros].

| Pergunta | Livro padrão (`0L`, `2L`) | Livro de extensão |
|---|---|---|
| O que está gravado nele? | tudo | só os ajustes |
| Ler as linhas dele sozinhas dá o quê? | a visão completa | um pedaço sem sentido próprio |
| Somar dois deles dá o quê? | o dobro, quase sempre | ajustes de assuntos diferentes misturados |
| Como ler certo no SQL cru | filtrar um | somar as linhas dele com as do livro de baixo |

A última coluna da tabela é leitura da aula para quem consulta as linhas diretamente. As visões publicadas pela SAP existem para que ninguém precise montar isso à mão. No exemplo abaixo, com números inventados, `EG` é o nome fictício de um livro de extensão sobre o `0L`.

```sql rodar
CREATE TABLE diario (livro VARCHAR, empresa VARCHAR,
                     moeda VARCHAR, conta VARCHAR,
                     valor INTEGER);
INSERT INTO diario VALUES
  ('0L', 'BR01', 'BRL', '6100', 500),
  ('0L', 'CL01', 'CLP', '6100', 90000),
  ('2L', 'BR01', 'BRL', '6100', 500),
  ('2L', 'BR01', 'BRL', '6100', -40),
  ('EG', 'BR01', 'BRL', '6100', 15);

SELECT 'sem filtro nenhum' AS leitura, sum(valor) AS valor
FROM diario
UNION ALL
SELECT 'livro 0L, moedas somadas', sum(valor)
FROM diario WHERE livro = '0L'
UNION ALL
SELECT 'livro 0L, BR01', sum(valor)
FROM diario
WHERE livro = '0L' AND empresa = 'BR01'
UNION ALL
SELECT 'livro 2L, BR01', sum(valor)
FROM diario
WHERE livro = '2L' AND empresa = 'BR01'
UNION ALL
SELECT 'so as linhas de EG', sum(valor)
FROM diario
WHERE livro = 'EG' AND empresa = 'BR01'
UNION ALL
SELECT 'EG sobre 0L, BR01', sum(valor)
FROM diario
WHERE livro IN ('0L', 'EG') AND empresa = 'BR01';
```

São seis respostas para "quanto deu a conta 6100", e três delas não respondem a pergunta nenhuma. A primeira soma tudo. A segunda junta reais com pesos chilenos e entrega 90.500 de coisa nenhuma. A quinta lê a extensão sozinha. A quarta, 460, está certa para outra pergunta: a da norma do livro `2L`. A resposta contábil é 500. A gerencial, com o ajuste, é 515.

Moeda merece um parágrafo. No livro principal, a moeda segue a configuração de cada empresa [@saplivros]. Uma coluna de valor "na moeda da empresa" é somável dentro de uma empresa, e só isso. O banco não avisa: para ele, são inteiros. A regra prática é proibir a soma sem agrupar por moeda, no código e na revisão.

## Ler a visão, e não a tabela: o que a lista pública mostra
A decisão da Distribuidora Caju foi ler visões publicadas. Dá para conferir a lista que sustenta essa decisão. A SAP mantém, em um repositório aberto, um arquivo com o estado de cada objeto. Abrimos o arquivo da edição privada, versão 2025 com o segundo pacote de funções, em 30 de dezembro de 2026, e procuramos as tabelas desta aula [@saplista].

| Tabela | Estado na lista | Sucessora indicada |
|---|---|---|
| `VBAK` | não será liberada | `I_SalesDocument` |
| `VBAP` | não será liberada | `I_SalesDocumentItem` |
| `LIKP` | não será liberada | `I_DeliveryDocument` |
| `BSEG` | não será liberada | `I_OperationalAcctgDocItem` |
| `ACDOCA` | não será liberada | três: `I_GLAccountLineItem`, `I_GLAccountLineItemRawData` e `I_JournalEntryItem` |
| `COBK` | não será liberada | nenhuma indicada |
| `VBUK`, `COEP`, `GLT0` | não constam | nenhuma |

Três leituras. A primeira: "não será liberada" é uma informação firme. Não adianta esperar que a tabela ganhe promessa de estabilidade. No arquivo inteiro, contamos 266 tabelas nesse estado, e 261 trazem ao menos uma sucessora.

A segunda: a `ACDOCA` tem **três** sucessoras. Trocar o nome da tabela pelo de uma visão não é mecânico. Alguém precisa decidir qual delas responde à pergunta do relatório, e isso se faz comparando resultados.

A terceira: a `VBUK` e a `COEP` não estão no arquivo. Um verificador que só consulta a lista não terá sucessora para sugerir. Ausência na lista não quer dizer que o objeto não existe, nem que está liberado. Para essas, a fonte é a documentação de simplificação de cada área. O que uma nota de estabilidade vale, e como ela muda entre versões, é assunto de [aula:saplimpo].

# quebre
## A soma que bate também mente
A pergunta de entrevista da primeira passada, "como você provaria que o relatório migrado está certo?", tem uma resposta preguiçosa: comparar contagem e total. Veja quatro lançamentos em que essa prova aprova uma migração errada.

```sql rodar
CREATE TABLE antigo (doc INTEGER, conta VARCHAR,
                     centro VARCHAR, valor INTEGER);
INSERT INTO antigo VALUES
  (1, '6100', 'LOJA', 200), (2, '6100', 'OFICINA', 300),
  (3, '6200', 'LOJA', 80), (4, '6200', 'OFICINA', 80);
CREATE TABLE novo AS SELECT * FROM antigo;
UPDATE novo SET centro = 'OFICINA' WHERE doc = 3;
UPDATE novo SET centro = 'LOJA', valor = 90
WHERE doc = 4;
UPDATE novo SET valor = 290 WHERE doc = 2;

SELECT 'contagem' AS prova,
       (SELECT count(*) FROM antigo) AS antes,
       (SELECT count(*) FROM novo) AS depois
UNION ALL
SELECT 'soma geral',
       (SELECT sum(valor) FROM antigo),
       (SELECT sum(valor) FROM novo);

SELECT coalesce(a.conta, n.conta) AS conta,
       a.valor AS antes, n.valor AS depois
FROM (SELECT conta, sum(valor) AS valor
      FROM antigo GROUP BY 1) AS a
FULL JOIN
     (SELECT conta, sum(valor) AS valor
      FROM novo GROUP BY 1) AS n
  ON n.conta = a.conta
WHERE a.valor IS DISTINCT FROM n.valor
ORDER BY conta;

SELECT 'sumiu' AS lado, * FROM
  (SELECT * FROM antigo
   EXCEPT ALL SELECT * FROM novo)
UNION ALL
SELECT 'surgiu', * FROM
  (SELECT * FROM novo
   EXCEPT ALL SELECT * FROM antigo)
ORDER BY doc, lado;
```

Contagem igual, soma geral igual. No doc 2 sumiram 10, no doc 4 apareceram 10, e um erro cobriu o outro. A soma **por conta** encontra os dois. Ela não vê que os docs 3 e 4 trocaram de centro de custo. Só a comparação linha a linha mostra tudo.

::: teorema O que uma prova por soma consegue enxergar
Uma comparação de somas por grupo aprova qualquer mudança em que, dentro de cada grupo, os aumentos e as quedas se cancelem. Refinar os grupos nunca esconde uma diferença que o agrupamento mais grosso já mostrava.
:::
::: demonstracao
Seja $d_i$ a diferença de valor da linha $i$. A prova olha $D_g = \sum_{i \in g} d_i$ e aprova quando todo $D_g$ é zero, o que inclui os casos em que os $d_i$ se cancelam. Se o grupo grosso $G$ é a união dos finos $g_1, \dots, g_r$, então $D_G = \sum_j D_{g_j}$. Se $D_G \neq 0$, algum $D_{g_j}$ é diferente de zero. Logo, o que o grosso acusa, o fino também acusa.
:::

Daí sai uma ordem de trabalho. Comece pelo nível mais fino que couber no tempo, e use o grosso para **localizar**, e não para aprovar. Se não der para comparar cada linha, compare somas por muitas dimensões ao mesmo tempo: conta, centro, empresa, mês e livro. Um erro que se cancela em todas elas ainda é possível. É bem menos provável, e é outra coisa dizer isso do que dizer que está provado.

Para o antes e o depois de um ERP, há uma complicação: as linhas não têm a mesma forma. É preciso uma tradução combinada, conta com conta e centro com centro. Escreva essa tradução em uma tabela, com dona, e teste-a também. Metade das "diferenças da migração" costuma morar nela. Isto é experiência da aula, sem medida que a sustente. O método completo de casar dois lados está em [aula:reconciliar].

## A diferença de 110 mil que não era um erro
A Cerâmica Umbuzeiro, inventada, faz pisos. Dara cuida dos relatórios na troca para o S/4HANA. Ela roda março no modelo antigo e encontra isto, em milhares de reais, na conta de manutenção do setor de moldagem:

```sql rodar
CREATE TABLE lancamento (origem VARCHAR, mes INTEGER,
                         centro VARCHAR, valor INTEGER);
INSERT INTO lancamento
VALUES ('contabil', 3, 'MOLDAGEM', 120);
INSERT INTO lancamento
  SELECT 'custos', 3 + n, 'MOLDAGEM', 10
  FROM range(0, 12) AS r(n);

SELECT m.mes,
  sum(valor) FILTER (origem = 'contabil') AS contabil,
  sum(valor) FILTER (origem = 'custos') AS custos,
  sum(CASE origem WHEN 'contabil' THEN valor
      ELSE -valor END) AS diferenca
FROM (VALUES (3), (6), (12), (14)) AS m(mes)
JOIN lancamento AS l ON l.mes <= m.mes
GROUP BY m.mes ORDER BY m.mes;
```

Em março, a contabilidade tem 120. Os custos têm 10. Dara escreve no canal do projeto: "achei um furo de 110 mil nos custos". Em dez minutos, Caetano, que cuida de custos há nove anos, responde a todos: "não é furo. Quem escreveu isso não me perguntou".

Ele tem razão na primeira frase. Em março, a fábrica consertou um forno por R\$ 120 mil. Neide, da contabilidade, lançou a despesa no mês, pela regra que a empresa segue. Caetano dividiu por doze no lado dos custos, dez mil por mês, para que o piso de março não parecesse doze vezes pior do que o de abril. A gerente da fábrica pediu isso por escrito. Nenhum dos dois números está errado. **Eles respondem a perguntas diferentes, e a tabela separada deixava as duas respostas viverem sem que ninguém precisasse explicar.**

```svg alt="Uma linha reta em 120 e uma escada que sobe dez por mês; a distância entre elas é 110 em março, 20 em dezembro e zero em fevereiro" legenda="A distância entre a linha azul e a escada amarela é a diferença que Dara achou. Ela encolhe sozinha. Em dezembro, quando o ano fecha, ainda faltam 20."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><path d="M46 170.0H390" stroke="#94a3b8" stroke-width="2"/><path d="M46 32.0H371" stroke="#6aaeff" stroke-width="4"/><path d="M46 158.5H71V147.0H96V135.5H121V124.0H146V112.5H171V101.0H196V89.5H221V78.0H246V66.5H271V55.0H296V43.5H321V32.0H346H371" fill="none" stroke="#facc15" stroke-width="4"/><path d="M283.5 34.3V52.7" stroke="#fb8b8b" stroke-width="4"/><text x="279.5" y="24.0" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">20</text><path d="M58 35.5V155.1" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><text x="66" y="98.7" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">110</text><text x="110" y="24.0" font-size="15" text-anchor="middle" fill="#6aaeff">contabilidade: 120</text><text x="270" y="140.1" font-size="15" text-anchor="middle" fill="#facc15">custos: 10 por mês</text><text x="58" y="192" font-size="15" text-anchor="middle" fill="#a9b7c6">mar</text><text x="133" y="192" font-size="15" text-anchor="middle" fill="#a9b7c6">jun</text><text x="208" y="192" font-size="15" text-anchor="middle" fill="#a9b7c6">set</text><text x="283" y="192" font-size="15" text-anchor="middle" fill="#a9b7c6">dez</text><text x="343.0" y="192" font-size="15" text-anchor="middle" fill="#a9b7c6">fev</text><text x="218" y="214" font-size="15" text-anchor="middle" fill="#a9b7c6">valor acumulado, em milhares de reais</text></svg>
```

A diferença cai dez por mês e some em fevereiro do ano seguinte. Em dezembro, porém, ainda há 20. O resultado anual da fábrica, visto por custos, é 20 mil melhor do que o contábil. O bônus da gerente usa o de custos. Ninguém escondeu isso, e ninguém disse.

### O que cada pessoa vê
Neide quer um número só. Todo fechamento ela gasta dois dias explicando a diferença à auditoria, e em janeiro a pergunta sobre os 20 mil chega a ela, e não a Caetano. Para ela, a `acdoca` é alívio.

Caetano vê outra coisa. A tabela dos custos era o lugar em que ele podia responder à fábrica sem pedir licença. No desenho novo, todo lançamento, interno ou externo, vai para uma conta do razão [@sapjornal], e a conta tem dona: Neide. O que a apresentação chama de "fim da reconciliação" é, na mesa dele, **o fim de um número que era dele**. Ele não disse isso em reunião nenhuma. Disse que o relatório novo "não está maduro".

Dara vê um prazo. E percebe tarde que a palavra "furo" transformou uma pergunta em acusação, diante de quarenta pessoas.

### A conversa que ela refaz
Ela apaga? Não. Apagar deixaria a impressão de que escondeu. Ela responde embaixo: "usei a palavra errada. A diferença é o conserto do forno, dividido em doze meses a pedido da fábrica. Está documentada. Caetano, posso passar aí para entender como ela deve aparecer no modelo novo?".

Na sala dele, leva o quadro e faz uma pergunta que não tem "por que" no começo: "se o relatório novo mostrasse 120 em março, o que daria errado na fábrica?". Caetano responde na hora. A gerente cortaria a manutenção preventiva do segundo trimestre para compensar. Dois anos antes, ela fez isso.

Agora existe um requisito. O modelo novo oferece mais de um jeito de atendê-lo, e cada um cobra de alguém:

**Lançar a divisão no próprio diário, às claras.** A repartição do custo no tempo vira lançamento contábil, se a regra aceitar. A decisão passa a ser de Neide, e pode ser não. Se for não, acabou.

**Um livro de extensão para a visão gerencial.** A SAP cita ajuste para relatório interno como um dos usos desse tipo de livro [@saplivros]. A contabilidade fica com 120, a gestão lê o mesmo 120 com um ajuste de 110 por cima, assinado e visível. Caetano mantém a visão. Perde o silêncio: qualquer pessoa com acesso vê o ajuste e quem o fez. E a fábrica ganha uma tabela a mais para explicar.

**Mostrar 120 e mudar a conversa com a fábrica.** O relatório passa a separar gasto recorrente de gasto extraordinário. Não há ajuste nenhum. O preço é da gerente e de quem fixa o bônus dela, porque a meta do ano foi calculada com a regra antiga.

Dara recomenda a segunda, por um ano, com data para rever. Escreve o que se perde: volta a existir uma diferença entre a visão contábil e a gerencial, e alguém vai ter de explicá-la. A distância para o arranjo antigo é que agora ela é uma linha, com nome, no mesmo diário. A recomendação vai assinada por ela e por Caetano. Neide a lê antes da reunião e acrescenta uma condição: nenhum ajuste sem documento anexo.

Esta aula não diz qual tratamento contábil é o certo para um conserto. Isso é de quem assina a contabilidade.

### O que a pesquisa viu em casos parecidos
Robert Scapens e Mostafa Jazayeri acompanharam por anos a implantação do SAP na divisão europeia de uma multinacional. As informações gerenciais usadas mudaram pouco. O papel dos contadores gerenciais mudou: sumiram tarefas de rotina, gerentes de linha passaram a saber contabilidade, e a informação ficou mais voltada para a frente [@scapens2003]. Ariela Caglio, em outro caso, encontrou consequências ambíguas e muitas vezes contraditórias para quem trabalha com contabilidade, e concluiu que o resultado não dá para prever nem generalizar [@caglio2003].

Os dois textos são de 2003, de um caso cada, e nós lemos só os resumos. Servem para levantar a hipótese de que Caetano pode **ganhar** papel, e não para prometer isso a ele.

Lynne Markus comparou três explicações para a resistência a um sistema: a pessoa, o sistema e a interação entre o desenho do sistema e o contexto da organização. No caso que ela analisou, a terceira explicou melhor [@markus1983]. É o que acontece aqui. Caetano não resiste a tecnologia. Uma característica do desenho, uma linha para duas áreas, encontra uma característica da empresa, um bônus preso ao número dele.

No Brasil, Álvaro Macêdo estudou companhias de saneamento de três estados do Nordeste. Quem respondeu ao questionário e às entrevistas relatou menos retrabalho e fechamento mais rápido [@macedo2005, p. 7]. São 34 questionários válidos, um caso múltiplo sem medida de antes e depois, e o próprio autor avisa que não generaliza [@macedo2005, p. 72, 103]. Luiz Carlos de Souza, em uma dissertação sobre o papel da controladoria na implantação, traz uma frase que envelheceu bem, tirada de outro autor brasileiro: com o sistema integrado, as conciliações **não deixam de existir**, e passam a ser responsabilidade das áreas que operam os módulos [@souza2003, p. 112]. O fornecedor diz "elimina". A prática diz "muda de mão". Para Neide e Caetano, a segunda descrição é a que importa.

::: exercicio A mensagem de Dara, antes de enviar
Reescreva a primeira mensagem de Dara no canal do projeto, em até quatro frases. Ela não sabe ainda a causa da diferença. Depois, diga em uma frase o que ela deveria fazer **antes** de escrever no canal.
:::
::: solucao
Um caminho: "Na conta de manutenção da moldagem, março tem 120 mil na contabilidade e 10 mil nos custos. Ainda não sei a causa, e pode ser intencional. Caetano, Neide, algum de vocês reconhece essa diferença? Não vou tratar como erro até entender."

Antes: perguntar a Caetano, em particular. Ele é dono do número, e a dúvida custa cinco minutos.

**Correção, de 0 a 5.** Mostra os dois números, a conta e o mês (1). Diz o que ainda não sabe (1). Não usa palavra que julga, como furo, erro ou inconsistência (1). Pergunta às duas pessoas donas do número (1). A frase final fala com o dono antes do público (1). Tire um ponto se a mensagem pedir desculpa por ter encontrado a diferença: achar foi o trabalho dela.
:::

**Um degrau acima.** Uma principal lê nessa briga um requisito que ninguém escreveu: a empresa precisa de duas visões do mesmo gasto, e o modelo antigo as entregava por acidente. Ela pergunta, em toda tabela que vai sumir, **quem usava isto para discordar em paz**. Uma diretora precisa ler o próprio nome na história. Foi a direção que prendeu o bônus da fábrica ao número de custos, aprovou a meta sem perguntar por que ele diferia do contábil e, por anos, tratou a diferença como assunto de duas pessoas da retaguarda. Mandar "adotar o número único" resolve a tabela. A meta continua esperando por ela.

## Outros defeitos que chegam sem mensagem
**A cópia que recria a tabela morta.** Para não mexer em relatório, alguém monta toda noite uma `vbuk` a partir da `vbak`. Funciona, e a empresa passa a manter uma estrutura que o fornecedor eliminou. A primeira passada recusou essa saída. Acrescente o prazo: se ela for inevitável por um mês, nasce com data de demolição.

**A visão que lê duas fontes.** A `coep` foi substituída por visão só para certos tipos de valor [@sapconversao, p. 32]. Quem replicava a tabela para fora do ERP precisa descobrir se agora está copiando uma tabela pela metade. A SAP dedica um guia inteiro a esse problema na replicação [@sapvisoes, p. 8].

**O relatório que passou a ler mais.** Se antes a consulta filtrava só mandante e conta, e a tabela antiga tinha um livro por construção, a tabela nova devolve todos os livros. O valor dobra ou triplica. É o mesmo filtro que faltou no exercício da primeira passada, agora em produção.

**A chave curta que funcionava por sorte.** Juntar só pelo número do documento funciona em uma empresa com um mandante e uma sequência. Entra a segunda empresa, com a própria numeração, e a consulta que ninguém tocou começa a errar.

## Quando não reescrever
Relatório que ninguém abre não se migra: se aposenta. Antes das 360 horas da Distribuidora Caju, meça o uso por três meses, cuidando dos relatórios anuais, que parecem mortos dez meses por ano. E relatório que serve a uma única decisão, uma vez, pode ser respondido com uma consulta conferida por duas pessoas, sem virar produto.

# agora
## A ficha de uma troca de tabela, preenchida
Antes de reescrever um relatório, preencha seis linhas. O exemplo é o relatório de pedidos em aberto da Distribuidora Caju, inventada.

| Pergunta | Resposta |
|---|---|
| O que a pessoa decide com ele? | o que separar no depósito, às 7h |
| Quais tabelas lê hoje? | `vbak` e `vbuk` |
| O que muda no modelo novo? | a situação está em `vbak`; a visão sucessora é `I_SalesDocument` |
| Que filtros não podem sumir? | mandante, sempre; livro e moeda, se houver valor contábil |
| Quem perde ou ganha algo? | ninguém perde número; o depósito ganha o pedido que estava sem situação |
| Como se prova? | mesma chave, linha a linha, em três dias diferentes, um deles de fechamento |

A quinta linha é a que falta nos modelos prontos. Se a resposta for "ninguém" e você não perguntou a ninguém, a resposta é "não sei".

## Exercícios, do balcão à prova de qualificação
::: exercicio Quantas linhas sobram
O mandante de produção tem 200 pedidos. O de qualidade é uma cópia inteira dele. O de treino tem 50 números iguais aos da produção. A consulta filtra a produção de um lado e junta só pelo número. Quantas linhas aparecem? E se ninguém filtrar mandante?
:::
::: solucao
Com o filtro de um lado: $200 + 200 + 50 = 450$.

Sem filtro: cada mandante consigo mesmo dá $200 + 200 + 50 = 450$. Os pares: produção e qualidade dividem 200 números, produção e treino 50, qualidade e treino 50. Cada par entra duas vezes: $2 \times (200 + 50 + 50) = 600$. O total é 1.050.

O mandante que mais atrapalha é a cópia, e não o de treino.
:::

::: exercicio Que livro responde
Um diário inventado tem, para a conta 6300: livro `0L`, 800; livro `2L`, 800 e um ajuste de 25; livro `EG`, de extensão sobre `0L`, com $-60$. Diga o valor (a) para o balanço no padrão do `0L`; (b) para o padrão do `2L`; (c) para o relatório gerencial em `EG`. Depois explique o que significa 1.565, que alguém encontrou.
:::
::: solucao
(a) 800. (b) 825. (c) $800 - 60 = 740$.

1.565 é $800 + 825 - 60$, a soma de tudo. Não responde a pergunta nenhuma: conta o mesmo fato em dois livros e ainda aplica um ajuste gerencial sobre a mistura.
:::

::: exercicio Quanto encolhe um lançamento maior
Plattner relata que cada linha inserida causava em média 3,4 mudanças adicionais [@plattner2014, p. 1726]. Suponha um lançamento com um cabeçalho e $n$ linhas. Escreva a razão entre os passos do modelo antigo e os do novo. Calcule para $n = 3$, compare com o exemplo da fatura, e diga o que acontece quando $n$ cresce.
:::
::: solucao
Novo: $1 + n$. Antigo: $1 + n + 3{,}4n = 1 + 4{,}4n$. A razão é
$$ R(n) = \frac{1 + 4{,}4n}{1 + n}. $$
Para $n = 3$: $14{,}2 / 4 = 3{,}55$. O exemplo do artigo dá $15/4 = 3{,}75$. São próximos, e não precisavam ser iguais: 3,4 é média de uma semana, e a fatura é um caso.

Quando $n$ cresce, $R(n)$ tende a 4,4. O cabeçalho deixa de pesar. Isso conta **passos**, e não tempo: o próprio artigo mediu 2,5 vezes, porque um passo no banco por coluna custa mais.
:::

::: exercicio Somar na escrita ou na leitura
Números inventados. Uma empresa faz 200 mil lançamentos por dia. No modelo antigo, cada um atualiza cinco totais, a 1 milissegundo cada. No novo, um relatório de saldo soma as linhas em 0,2 segundo. Há 4 mil leituras de saldo em um dia comum e 12 mil no dia do fechamento. Em que dias o modelo novo gasta menos tempo de banco? O que essa conta esconde?
:::
::: solucao
Escrita antiga: $200\,000 \times 5 \times 0{,}001 = 1\,000$ segundos. Leitura nova: $4\,000 \times 0{,}2 = 800$ em dia comum e $2\,400$ no fechamento. O novo ganha em dia comum e perde no fechamento. O empate fica em 5 mil leituras.

O que se esconde: (1) **onde** o tempo cai. Mil segundos espalhados em um total disputado viram fila para todos; segundos de leitura podem correr em paralelo. (2) O banco pode guardar resultados intermediários, e então a leitura repetida custa menos; o artigo descreve um cache assim [@plattner2014, p. 1727]. (3) Leitura tende a crescer quando fica fácil, como o próprio artigo aponta [@plattner2014, p. 1726].
:::

::: exercicio A menor fraude contra duas provas
Você compara antes e depois por conta **e**, em separado, por centro de custo. As duas provas passam. Mostre o menor número de células (conta, centro) que podem estar erradas ao mesmo tempo, com um exemplo, e prove que não dá para fazer com menos.
:::
::: solucao
Exemplo com quatro células: conta 6100 na loja, $+10$; conta 6100 na oficina, $-10$; conta 6200 na loja, $-10$; conta 6200 na oficina, $+10$. Cada conta soma zero, e cada centro também.

Prova: olhe a tabela de diferenças. Uma conta com alguma célula diferente de zero precisa de pelo menos duas, para somar zero. Cada uma dessas duas está em um centro, e cada centro precisa de outra célula diferente de zero, em outra conta. São dois centros com pelo menos duas células cada: quatro no mínimo.

A lição prática: compare por conta **e centro juntos**. O exemplo aparece na hora, com quatro diferenças de 10.
:::

::: exercicio Nível de qualificação: o fechamento encurtou por causa da tabela?
Um grupo inventado diz que o diário único "cortou três dias do fechamento". Os dados:

| Empresa | Trocou para o modelo novo? | Dias de fechamento antes | Depois |
|---|---|---|---|
| Norte | sim | 8 | 5 |
| Sul | sim | 9 | 6 |
| Leste | não | 8 | 6 |

No mesmo ano, o grupo adotou um calendário único de fechamento nas três. (a) Estime o efeito da troca. (b) Liste três ameaças a essa estimativa. (c) Diga que dado você pediria. (d) Escreva a frase que levaria à diretoria.
:::
::: solucao
**(a)** As que trocaram caíram 3 dias em média. A que não trocou caiu 2. Uma comparação de diferenças dá **1 dia**, e não 3. O calendário único pode explicar os outros 2.

**(b)** Uma única empresa de comparação: um acaso na Leste muda a resposta inteira. As trajetórias podiam já ser diferentes antes. Quem trocou primeiro pode ter sido quem tinha equipe melhor. A troca de sistema costuma vir com limpeza de dados e gente extra, e o efeito pode ser disso. O que conta como "dia de fechamento" pode ter mudado.

**(c)** Os 24 meses anteriores e os 12 seguintes, por empresa. As horas gastas em conciliação entre contabilidade e custos, separadas do resto. A lista de tarefas eliminadas, com quem as fazia e o que faz agora.

**(d)** "O fechamento caiu três dias em quem trocou e dois em quem não trocou. O que dá para atribuir ao sistema novo, com três empresas, é perto de um dia, e com muita incerteza. O calendário único fez o resto ou a maior parte dele."

**Correção, de 0 a 10.** Usa a empresa que não trocou como comparação (3). Nota o calendário (2). Dá ao menos três ameaças de naturezas diferentes (2). Pede a medida da tarefa que a tabela deveria eliminar, e não só o total de dias (2). A frase à diretoria tem número e incerteza (1). Perde metade quem conclui que "não houve efeito": os dados não mostram isso.
:::

## Um roteiro de pesquisa que cabe em quatro semanas
**Pergunta.** Em consultas escritas por pessoas sobre dados copiados de um ERP, com que frequência falta o filtro de mandante ou de livro, e quantas dessas faltas mudam o resultado?

**Método.** Junte de 100 a 200 consultas de um repositório interno, com autorização. Classifique cada uma por duas pessoas, sem que uma veja a resposta da outra, e meça a concordância. Rode cada consulta como está e com o filtro acrescentado, em dados de um dia. Conte faltas e, entre elas, as que mudam o número.

**Ameaça.** Se a cópia já chega com um mandante só, a falta é inofensiva hoje e perigosa amanhã: relate as duas contagens. Consulta apagada depois de dar errado não aparece na amostra.

**Cuidado com pessoas.** O resultado é sobre consultas e sobre a camada de cópia, e não sobre quem escreveu. Combine isso antes, e publique sem nomes.

# lembrar
## O que está provado, o que foi medido e o que é escolha
| Afirmação | Que tipo de apoio tem |
|---|---|
| Juntar tabelas de mesma chave não cria repetição | prova, a partir da definição |
| As duas consultas da aula dão o mesmo resultado se cada pedido tem uma situação | prova |
| O total por conta e o detalhe por centro concordam se leem as mesmas linhas | prova |
| Gravar ficou 2,5 vezes mais rápido no conjunto novo | uma medida, de um autor ligado ao fornecedor, com três mudanças juntas |
| O espaço cai de 1,8 para 0,8 TB sem repetição | estimativa do mesmo autor |
| O fechamento fica mais curto | relato de quem usa; não achamos medida com grupo de comparação |
| Ler a visão publicada é melhor do que ler a tabela | promessa do fornecedor e escolha de arquitetura |

**Até onde lemos.** Das 22 obras citadas aqui, 8 foram lidas só no resumo: os dois textos sobre o trabalho em contabilidade, o de resistência a sistemas, os três de teoria contábil, o de visões de resumo e o artigo curto de 2009. O que a aula diz deles não passa do que o resumo diz. A documentação da SAP foi aberta em 30 de dezembro de 2026, e o guia de conversão citado é da versão 1511, a primeira: ele explica o mecanismo, e a lista de tabelas da sua versão precisa ser conferida na nota correspondente.

## Problemas em aberto e como atacá-los
::: aberto Quanto do ganho é do desenho, e quanto é do banco?
Não encontramos um estudo que meça os quatro cantos separadamente em carga de ERP. **Como investigar:** montar o lançamento da fatura em um banco que ofereça as duas organizações, com e sem totais, e variar o número de sessões que disputam a mesma conta. **Ameaça:** um esquema de brinquedo tem poucas colunas, e a largura da linha muda o custo da coluna. **O que mudaria a conclusão:** se o canto "por linha, sem totais" ficar perto do melhor, a frase "só é possível com o banco novo" perde a força.
:::
::: aberto O trabalho de conciliar diminui ou muda de mão?
O fornecedor diz que acaba [@sapjornal]. Uma dissertação brasileira registra que passa para as áreas [@souza2003, p. 112]. **Como investigar:** registro de tempo por tarefa, seis meses antes e doze depois, incluindo as áreas que não são de contabilidade. **Ameaça:** a migração traz trabalho extra por meses, e uma janela curta mede a poeira. **O que mudaria a conclusão:** queda na contabilidade com subida igual nas áreas.
:::
::: aberto Quem fica com a segunda visão?
Quando duas áreas passam a dividir a linha, a visão que perde a tabela some, vai para uma planilha ou vira um ajuste declarado? Os casos de 2003 mostram papéis que mudam, e não contam para onde foram os números. **Como investigar:** entrevistar quem fazia o ajuste, antes e um ano depois, e procurar a planilha. É uma pergunta de etnografia, e não de banco de dados.
:::

## Sete perguntas para a segunda-feira
1. Quais dos nossos relatórios leem tabela, e quais leem visão publicada?
2. Quantos mandantes existem em cada tabela que copiamos?
3. Quem soma valor sem agrupar por moeda?
4. Que livros existem, e quem sabe dizer para que serve cada um?
5. Há pedidos com zero ou com duas situações na base de hoje?
6. Que diferença entre contabilidade e custos nós explicamos todo mês, e o que ela protege?
7. Que meta de alguém depende de um número que vai mudar de definição?

A sexta e a sétima não se respondem com SQL. Comece por elas.
