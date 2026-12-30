# ideia
## A corrente é o caso arrumado de um grafo
A primeira passada combinou uma coisa para começar: cada pedido com no máximo uma remessa, e cada remessa com no máximo uma fatura. Nessa miniatura, uma venda é uma linha reta. Fora dela, um pedido sai em duas viagens, um caminhão leva dois pedidos, e um depósito paga três faturas e meia.

::: definicao Fluxo de documentos
Um conjunto de **documentos**, cada um com tipo, data e valor, e um conjunto de **elos**. Um elo diz "este documento nasceu daquele, por esta parte do valor". Quando todo elo vai de um documento mais antigo para um mais novo, ninguém consegue andar em círculo: o desenho é um grafo dirigido sem ciclos.

A **corrente** da primeira passada é o caso em que cada documento tem no máximo um elo de cada lado.
:::

A mudança parece pequena e tem uma consequência prática. Na corrente, guardar "o número do anterior" em uma coluna é suficiente. No grafo, não: a fatura que junta duas remessas precisa de dois números, e cada um com o seu valor. O elo vira uma tabela.

```svg alt="Grafo: o pedido P1 liga-se às remessas R1, com 24, e R2, com 12; o pedido P5 liga-se a R2, com 8; R1 leva a F1, R2 a F2; o depósito G1 recebe 24 de F1 e 6 de F2" legenda="Leia da esquerda para a direita. O valor mora na linha, e não na caixa: R2 vale 20, mas só 12 são do pedido P1. F2 ainda deve 14."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="50" y="22" font-size="15" fill="#a9b7c6" text-anchor="middle">pedido</text><text x="150" y="22" font-size="15" fill="#a9b7c6" text-anchor="middle">remessa</text><text x="250" y="22" font-size="15" fill="#a9b7c6" text-anchor="middle">fatura</text><text x="350" y="22" font-size="15" fill="#a9b7c6" text-anchor="middle">depósito</text><path d="M76 80L124 60" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="100" y="60" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">24</text><path d="M76 80L124 150" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="88" y="120" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">12</text><path d="M76 180L124 150" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="108" y="186" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">8</text><path d="M176 60L224 60" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="200" y="50" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">24</text><path d="M176 150L224 150" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="200" y="140" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">20</text><path d="M276 60L324 105" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="306" y="70" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">24</text><path d="M276 150L324 105" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="306" y="150" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">6</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M76 80L124 150H224L324 105"/></circle><rect x="24" y="61" width="52" height="38" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="50" y="86" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">P1</text><rect x="24" y="161" width="52" height="38" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="50" y="186" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">P5</text><rect x="124" y="41" width="52" height="38" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="150" y="66" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">R1</text><rect x="124" y="131" width="52" height="38" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="150" y="156" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">R2</text><rect x="224" y="41" width="52" height="38" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="250" y="66" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">F1</text><rect x="224" y="131" width="52" height="38" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="250" y="156" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">F2</text><rect x="324" y="86" width="52" height="38" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="350" y="111" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">G1</text><text x="200" y="224" font-size="15" fill="#e6edf3" text-anchor="middle">A remessa R2 leva dois pedidos</text><text x="200" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">números nos elos: milhares</text></svg>
```

Guardar o número do anterior tem nome antigo entre quem liga sistemas. Gregor Hohpe e Bobby Woolf chamam de **identificador de correlação** a chave que a resposta carrega para dizer a que pedido responde. Sem ela, quem perguntou precisa adivinhar pela ordem de chegada, e a ordem não é garantida [@hohpewoolf2003, p. 163-165]. A fatura que cita a remessa faz o mesmo papel, com meses entre a pergunta e a resposta.

## A mineração de processos tropeçou no mesmo grafo
Existe um campo de pesquisa que reconstrói processos a partir dos registros dos sistemas: a **mineração de processos**. O registro clássico exige que cada evento pertença a **um** caso. Wil van der Aalst e Alessandro Berti mostram por que isso falha em vendas de verdade. Se o caso é o pedido, a separação de três itens aparece como a mesma atividade três vezes no mesmo caso, o que chamam de *divergência*. Se o caso é o item, a emissão de um pedido com três itens precisa ser copiada em três casos, o que chamam de *convergência* [@vanderaalst2020, p. 7]. Quem conta eventos depois disso conta errado.

A revisão de Berti, Marco Montali e van der Aalst acrescenta um terceiro defeito, a *deficiência*: o evento que não cabe em caso nenhum e some. O exemplo deles é a requisição de compra que nunca virou pedido, invisível para quem escolheu o pedido como caso [@berti2023, p. 7]. É o Hotel Duna, com outro nome. A saída proposta é deixar cada evento apontar para vários objetos de tipos diferentes.

Para a conferência desta aula, a lição cabe em uma frase: **escolher a tabela de partida é escolher o que não será visto**. A seção "Linha a linha" transforma essa frase em teorema.

## A corrente tem dois relógios: o dos documentos e o do dinheiro
"Do pedido ao dinheiro" e "da compra ao pagamento" parecem dois processos separados. Para o caixa, são um só. A empresa paga a madeira, espera virar mesa, espera a mesa sair, espera a fatura, espera o pagamento.

Verlyn Richards e Eugene Laughlin propuseram em 1980 olhar esse intervalo inteiro, o **ciclo de conversão de caixa**, em vez de um retrato do saldo em um dia. O resumo argumenta que os recursos presos em cada etapa levam tempos diferentes para virar dinheiro, e que tratá-los como iguais engana sobre a folga da empresa [@richards1980].

A conta de exemplo é curta. Jean-Noël Barrot e Ramana Nanda a põem em uma nota: quem paga os insumos na entrega, guarda o estoque por 15 dias e recebe 30 dias depois da venda precisa financiar 45 dias [@barrot2017, p. 5]. Cada elo parado aumenta esse número. Quando o Hotel Duna espera nove dias por uma fatura que ninguém emitiu, o prazo de 30 dias dele só começa no nono. A Casa Jatobá emprestou nove dias de graça, sem decidir isso.

## Completo e verdadeiro são duas perguntas, em sentidos opostos
Quem audita conhece a diferença entre as duas consultas da primeira passada há muito tempo. O padrão de evidência dos Estados Unidos separa o que uma empresa afirma nos seus números. **Existência ou ocorrência**: o que está registrado aconteceu. **Completude**: tudo o que deveria estar registrado está [@pcaob1105].

| Pergunta | Parta de | Procure | O que acha |
|---|---|---|---|
| Toda fatura corresponde a uma entrega? | faturas | a remessa de trás | cobrança sem entrega |
| Toda entrega foi cobrada? | remessas | a fatura da frente | entrega sem cobrança |

A coluna "parta de" é a aplicação da aula à ideia da norma. As duas buscas usam as mesmas tabelas e a mesma ligação. Mudam o lado que manda. Uma empresa que só faz a primeira nunca inventa receita e pode perder muita. Uma que só faz a segunda cobra tudo e pode cobrar o que não entregou.

## No setor público brasileiro, as três vias são lei desde 1964
A comparação entre pedido, entrada e cobrança parece invenção de software. A Lei 4.320, de março de 1964, já a exigia de União, estados e municípios, com outros nomes:

1. **Empenho**: o ato que cria a obrigação de pagar. Sem empenho prévio, não há despesa [@lei4320, art. 58 e 60].
2. **Liquidação**: verificar o direito de quem cobra, com base em documentos. Para fornecimento ou serviço, são três: o contrato, a nota de empenho e os comprovantes da entrega [@lei4320, art. 63].
3. **Pagamento**: só depois da liquidação regular [@lei4320, art. 62].

O artigo 63 ainda diz o que a verificação deve apurar: a origem e o objeto do que se paga, o valor exato e a quem pagar. É uma especificação de conferência melhor do que muitas que se escrevem hoje, porque inclui a terceira pergunta. A consulta da primeira passada compara quantidade e preço, e não confere **para que conta** o dinheiro vai.

Lemos o texto da publicação original no portal do Senado. Alterações posteriores não foram verificadas aqui, e quem trabalha com despesa pública precisa da norma vigente e do setor responsável.

# imagine
## O balde que virou dois
**Onde a imagem acerta.** Perguntar "passou por você?" na ordem do caminho acha o lugar da queda. Perguntar só no fim acha o tamanho do prejuízo.

**Onde engana.** Baldes não se dividem. Se a segunda pessoa despeja metade do balde em outro, a pergunta certa deixa de ser "passou?" e vira "quanto passou, e em quais baldes?". Com remessas parciais, um pedido pode ter remessa **e** ainda ter falta. O `NULL` não aparece, e a venda parece inteira.

**O que esconde.** Ninguém contou quantos baldes saíram do poço. Se alguém encheu um balde e o levou para casa, todas as cinco pessoas respondem a verdade, e a conta da fila fecha. O primeiro elo de qualquer corrente depende de algo de fora: uma contagem de estoque, um portão, uma cliente que reclama.

E existe a pessoa do meio, a que deixou cair. A pergunta feita em voz alta, na frente das outras quatro, produz mais uma coisa além da resposta. Da próxima vez, ela dirá que o balde já chegou vazio. As seções "Quebre de propósito" e "Agora você" voltam a esse ponto, com nome e telefone.

# preveja
## "Quatro pedidos, quatro linhas"
A resposta da primeira passada estava certa por causa de uma promessa do desenho, e não por causa do `LEFT JOIN`. Essa junção garante **pelo menos** uma linha por pedido. O "no máximo" vinha das tabelas.

Quando o pedido P1 sai em duas remessas, ele ocupa duas linhas. Se a consulta mostra também `p.valor`, os 36 mil aparecem duas vezes, e a soma da coluna dá 72 mil. O mecanismo, os consertos e as provas estão em [aula:joindup]. Aqui a regra de uso é uma só: antes de juntar dois passos da corrente, **some cada lado pela chave do outro**, e compare valores em vez de procurar `NULL`.

| O que se pergunta | Na corrente reta | No grafo |
|---|---|---|
| O pedido saiu? | existe remessa? | quanto do pedido já saiu? |
| Onde parou? | primeiro `NULL` | primeiro passo em que o valor acumulado é menor que o anterior |
| Quantas quebras há? | contar `NULL` | somar o que falta em cada passo |

## "Não apareceu no relatório, então não há problema"
Um relatório vazio tem três causas: não há quebra; a consulta não consegue ver a quebra; a consulta não rodou. As três dão a mesma tela. Por isso, a conferência precisa mostrar sempre uma quarta informação: **quantos documentos examinou**. "0 quebras em 412 remessas" e "0 quebras em 0 remessas" merecem reações diferentes.

A segunda causa é a mais traiçoeira. Um valor vazio na coluna usada por `NOT IN` faz a consulta devolver nada, sem erro. O exercício "Uma linha vazia esconde todas as faltas" treina esse caso, e [aula:null] explica por que o banco age assim.

## "Se as quantidades batem, pode pagar"
As três vias comparam papéis. Se quem recebeu copiou a quantidade do pedido sem contar as caixas, entrada e pedido batem sempre, e a conferência confirma a cópia. A independência dos três documentos é uma suposição sobre **pessoas e rotina**, e nenhuma consulta a verifica olhando só as quantidades.

Dá para desconfiar de fora. Se em 500 compras a entrada é idêntica ao pedido em 500, ou os fornecedores são perfeitos, ou ninguém conta. Um pouco de diferença é sinal de saúde.

# rodar
## Seguir todos os caminhos, sem saber quantos passos há
Com os elos em uma tabela própria, a consulta deixa de ter um `JOIN` por passo. Ela repete o mesmo passo até acabar. Em SQL isso é uma consulta recursiva: a primeira parte escolhe os pedidos, e a segunda desce um elo de cada vez. Os dados são inventados: o pedido P1 sai em duas remessas, R2 leva também o pedido P5, e o depósito G1 paga uma fatura inteira e parte de outra.

```sql rodar
CREATE TABLE elos (
  de VARCHAR, para VARCHAR, valor INTEGER);
INSERT INTO elos VALUES
  ('P1', 'R1', 24000), ('P1', 'R2', 12000), ('P5', 'R2', 8000),
  ('R1', 'F1', 24000), ('R2', 'F2', 20000),
  ('F1', 'G1', 24000), ('F2', 'G1', 6000);

WITH RECURSIVE descida(raiz, doc, passo, caminho) AS (
  SELECT DISTINCT de, de, 0, [de]
  FROM elos WHERE de LIKE 'P%'
  UNION ALL
  SELECT d.raiz, e.para, d.passo + 1,
         list_append(d.caminho, e.para)
  FROM descida AS d JOIN elos AS e ON e.de = d.doc
  WHERE NOT list_contains(d.caminho, e.para)
)
SELECT raiz, passo, doc,
       array_to_string(caminho, ' > ') AS caminho
FROM descida WHERE passo > 0 ORDER BY raiz, caminho;
```

Leia a coluna `caminho`. O depósito G1 aparece três vezes, porque há três caminhos até ele. Isso responde bem a "que documentos têm a ver com P1?", a pergunta de quem investiga. **Não** some valores nesse resultado: G1 contaria três vezes.

A linha com `list_contains` recusa voltar a um documento já visitado. Em um fluxo correto ela nunca age. Um erro de cadastro pode criar um círculo, como uma devolução ligada à própria venda nos dois sentidos, e sem essa linha a consulta não terminaria.

## De quem é o dinheiro que chegou?
O hotel deposita 12 mil e, dias depois, 8 mil. Há três faturas em aberto. Nenhum depósito diz qual fatura paga. A regra mais comum é aplicar à mais antiga primeiro.

Fazer isso com um laço é natural. Em SQL há uma saída elegante: ponha as faturas em fila sobre uma régua, cada uma ocupando um trecho do seu tamanho, e os pagamentos em outra régua igual. O que um pagamento aplica a uma fatura é o **pedaço em que os dois trechos se cobrem**.

```sql rodar
CREATE TABLE faturas (id VARCHAR, dia INTEGER, valor INTEGER);
CREATE TABLE pagos (id VARCHAR, dia INTEGER, valor INTEGER);
INSERT INTO faturas VALUES
  ('F1', 1, 10000), ('F2', 5, 6000), ('F3', 9, 9000);
INSERT INTO pagos VALUES ('G1', 12, 12000), ('G2', 20, 8000);

WITH f AS (
  SELECT *, sum(valor) OVER (ORDER BY dia, id) AS fim
  FROM faturas
), g AS (
  SELECT *, sum(valor) OVER (ORDER BY dia, id) AS fim
  FROM pagos
)
SELECT f.id AS fatura, g.id AS pagamento,
       least(f.fim, g.fim)
         - greatest(f.fim - f.valor, g.fim - g.valor)
       AS aplicado
FROM f JOIN g
  ON least(f.fim, g.fim)
     > greatest(f.fim - f.valor, g.fim - g.valor)
ORDER BY f.fim, g.fim;
```

```svg alt="Duas réguas alinhadas. Em cima, faturas de 10, 6 e 9; embaixo, pagamentos de 12 e 8. As partes comuns medem 10, 2, 4 e 4, e faltam 5" legenda="Desça as linhas tracejadas. Cada trecho entre elas pertence a uma fatura e a um pagamento. O trecho vermelho não tem pagamento embaixo. Valores em milhares."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="20" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">faturas em fila, a mais antiga à esquerda</text><rect x="20" y="34" width="142.0" height="44" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="92.0" y="61" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">F1: 10</text><rect x="164.0" y="34" width="84.4" height="44" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="207.2" y="61" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">F2: 6</text><rect x="250.4" y="34" width="127.6" height="44" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="315.2" y="61" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">F3: 9</text><text x="20" y="206" font-size="15" fill="#a9b7c6" text-anchor="start">pagamentos em fila</text><rect x="20" y="146" width="170.8" height="40" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="106.4" y="171" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">G1: 12</text><rect x="192.8" y="146" width="113.2" height="40" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="250.4" y="171" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">G2: 8</text><path d="M20.0 78V146" fill="none" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M164.0 78V146" fill="none" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M192.8 78V146" fill="none" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M250.4 78V146" fill="none" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M308.0 78V146" fill="none" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M380.0 78V146" fill="none" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 4"/><text x="92.0" y="118" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">10</text><text x="178.4" y="118" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">2</text><text x="221.6" y="118" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">4</text><text x="279.2" y="118" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">4</text><text x="344.0" y="118" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">falta 5</text><text x="200" y="234" font-size="15" fill="#e6edf3" text-anchor="middle">Em amarelo, o que cada pagamento cobre</text></svg>
```

O depósito G1 quita F1 e põe 2 mil em F2. G2 completa F2 e deixa 4 mil em F3, que continua devendo 5 mil.

::: teorema A régua aplica tudo o que pode, e nada além
Sejam faturas com valores positivos $f_1, \dots, f_n$ e pagamentos positivos $g_1, \dots, g_m$, com somas $F$ e $G$. Se $a_{ij}$ é o comprimento da parte comum entre o trecho da fatura $i$ e o do pagamento $j$, então nenhuma fatura recebe mais do que vale, nenhum pagamento aplica mais do que tem, e o total aplicado é $\min(F, G)$.
:::
::: demonstracao
Os trechos das faturas cobrem o intervalo de $0$ a $F$ sem se sobrepor, e os dos pagamentos cobrem de $0$ a $G$ da mesma forma. Para uma fatura fixa, as partes comuns com pagamentos diferentes não se sobrepõem e estão dentro do trecho dela; a soma não passa de $f_i$. O argumento para os pagamentos é igual. Cada ponto entre $0$ e $\min(F, G)$ está em exatamente um trecho de cada régua, salvo as fronteiras, que não têm comprimento. Cada ponto acima de $\min(F, G)$ falta em uma das duas. Logo o comprimento total comum é $\min(F, G)$.
:::

O teorema fala de aritmética. **Que fatura** o dinheiro paga é combinado com a cliente, e às vezes a lei ou o contrato decide. Se o hotel escreveu "referente à F3" no depósito, a regra da mais antiga está errada, e a F1 continua em aberto por um motivo que ele talvez queira contar. A régua serve para propor. A ligação confirmada deve ser gravada como elo, com o nome de quem confirmou.

## Toda corrente viva tem elos faltando
A lista da noite traz 60 remessas sem fatura. É muito? Sem mais um número, não dá para saber.

A lei de Little diz que, em regime estável, a quantidade à espera é a taxa de chegada vezes o tempo médio de espera [aula:little]. Se saem 40 remessas por dia e a fatura demora, em média, um dia e meio, haverá sempre $40 \times 1{,}5 = 60$ na lista. Ninguém errou. O dia em que a lista tiver 20 pode ser o dia estranho: talvez tenham saído poucas remessas.

A mesma conta dá o valor do atraso. Com 4 mil por remessa, 60 à espera são 240 mil em móveis entregues e não cobrados. Reduzir a espera para meio dia baixa a lista para 20 e adianta 160 mil. Esse ganho acontece **uma vez**: o caixa sobe um degrau e fica lá. Quem promete "160 mil por mês" à diretoria vai ter uma conversa difícil no segundo mês.

## Ordene pela surpresa, e não pelo valor
Se faltar é normal, a lista precisa dizer **quais** faltas são estranhas. Um prazo fixo, como dois dias, resolve o começo. O histórico resolve melhor. Para cada remessa aberta, pergunte: das remessas passadas, quantas esperaram pelo menos esse tanto?

```sql rodar
CREATE TABLE prazos AS
  SELECT i AS remessa,
         CASE WHEN i % 10 < 6 THEN 0 WHEN i % 10 < 9 THEN 1
              WHEN i % 100 = 99 THEN 9 ELSE 3 END AS dias
  FROM range(1, 401) AS t(i);
CREATE TABLE abertas (
  remessa INTEGER, idade INTEGER, valor INTEGER);
INSERT INTO abertas VALUES (901, 0, 9000), (902, 1, 30000),
  (903, 4, 2000), (904, 12, 20000), (905, 2, 7000);

SELECT a.remessa, a.idade, a.valor,
       round(100 * avg((p.dias >= a.idade)::INTEGER), 1)
         AS chegaram_ate_ai
FROM abertas AS a CROSS JOIN prazos AS p
GROUP BY ALL ORDER BY chegaram_ate_ai, a.valor DESC;
```

A tabela `prazos` é um histórico inventado de 400 remessas: a maioria faturada no mesmo dia ou no seguinte, algumas em três dias, quatro em nove. A remessa 902 é a mais valiosa, com 30 mil, e 40% das antigas esperaram tanto quanto ela. É uma terça-feira comum. A 904 já passou de tudo o que se viu. A 903 vale só 2 mil, e 1% das antigas chegou a quatro dias. Ela merece uma olhada, porque a causa dela pode estar em outras.

::: limite Quando o histórico engana
Se o faturamento piorou aos poucos, o histórico aprendeu com os atrasos e acha tudo normal. Use um período que a equipe considere bom, e guarde também um limite fixo que ninguém pode passar. Uma remessa ainda aberta também não entra no histórico, porque a espera dela não acabou. Se houver muitas abertas, a comparação fica otimista.
:::

## As três vias mudam de resposta conforme o dia
A tabela da primeira passada tinha uma entrada e uma cobrança por compra. Na prática, o parafuso chega em três caixas, e a cobrança vem no meio. A pergunta "posso pagar?" passa a ter data.

```sql rodar
CREATE TABLE fatos (
  compra VARCHAR, dia INTEGER, tipo VARCHAR, qtd INTEGER);
INSERT INTO fatos VALUES
  ('C2', 3, 'entrada', 200), ('C2', 5, 'cobranca', 500),
  ('C2', 8, 'entrada', 200), ('C2', 15, 'entrada', 100),
  ('C7', 4, 'cobranca', 60), ('C7', 6, 'cobranca', 60),
  ('C7', 9, 'entrada', 60);

SELECT compra, dia, tipo, qtd,
       sum(CASE tipo WHEN 'entrada' THEN qtd ELSE -qtd END)
         OVER (PARTITION BY compra ORDER BY dia) AS saldo,
       CASE WHEN saldo < 0 THEN 'segurar' ELSE 'liberar' END
         AS situacao
FROM fatos ORDER BY compra, dia;
```

A coluna `saldo` é o que entrou menos o que foi cobrado, até aquele dia. Na compra C2, a cobrança do dia 5 pede 500 quando só 200 tinham chegado. Fica presa até o dia 15, quando a última caixa fecha a conta. A compra C7 é diferente: duas cobranças de 60 e uma entrada de 60. O saldo termina em −60. Pode ser uma cobrança repetida ou uma entrega que ninguém registrou, e a consulta não sabe qual.

Em um ERP, essa coluna pode existir como conta contábil. No material de ensino da SAP, a cobrança lançada antes da entrada vai para uma conta de passagem entre mercadoria e fatura, e a entrada da mesma quantidade a zera depois [@saplearning2026]. Um saldo velho nessa conta é a mesma pergunta de C7, feita para a empresa inteira.

# linhas
## Nenhuma consulta sobre faturas acha a fatura que não nasceu
A quebra da primeira passada parecia um descuido de quem escreveu a consulta. Ela é um limite, e dá para provar.

::: teorema O elo que falta é invisível de um lado só
Sejam $R$ a tabela de remessas e $F$ a de faturas. Considere qualquer consulta $q$ que leia $F$ e os pagamentos, e não leia $R$ nem os pedidos. Não existe $q$ que diga, em todos os casos, se há remessa sem fatura.
:::
::: demonstracao
Tome uma empresa em que toda remessa tem fatura. Crie uma segunda empresa, igual em tudo, com uma remessa a mais e nenhuma fatura para ela. As tabelas de faturas e de pagamentos das duas são idênticas. Uma consulta que só lê essas tabelas recebe a mesma entrada e devolve a mesma resposta. Mas a resposta certa é "não" para a primeira empresa e "sim" para a segunda. Logo $q$ erra em pelo menos uma.
:::

O argumento não menciona SQL. Vale para uma planilha, um painel e um modelo de aprendizado de máquina treinado em faturas. Se a informação não está na entrada, nenhuma esperteza a recupera.

Duas consequências:
1. **O dono do relatório escolhe o ponto cego.** Um painel do financeiro montado só com tabelas do financeiro não pode mostrar receita perdida. Quando alguém disser "nunca apareceu nada", pergunte de que tabela a consulta parte.
2. **O teorema se aplica de novo, um passo antes.** Mercadoria que saiu sem remessa não está em tabela nenhuma do ERP. Aí a fonte independente fica fora do sistema: a contagem do estoque, o portão, a balança, a reclamação de quem recebeu a mais. Toda corrente tem um primeiro elo que só o mundo físico confere.

```svg alt="Duas empresas lado a lado. Em A, duas remessas e duas faturas ligadas. Em B, as mesmas e uma terceira remessa sem fatura, marcada com interrogação" legenda="Cubra as colunas de remessas com a mão. O que sobra é idêntico nas duas empresas: por isso nenhuma consulta sobre faturas distingue A de B."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="104" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Empresa A</text><text x="59" y="54" font-size="15" fill="#a9b7c6" text-anchor="middle">remessas</text><text x="149" y="54" font-size="15" fill="#a9b7c6" text-anchor="middle">faturas</text><rect x="28" y="66" width="62" height="32" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="59" y="88" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">R1</text><rect x="118" y="66" width="62" height="32" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="149" y="88" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">F1</text><path d="M90 82H118" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="28" y="110" width="62" height="32" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="59" y="132" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">R2</text><rect x="118" y="110" width="62" height="32" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="149" y="132" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">F2</text><path d="M90 126H118" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="296" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Empresa B</text><text x="251" y="54" font-size="15" fill="#a9b7c6" text-anchor="middle">remessas</text><text x="341" y="54" font-size="15" fill="#a9b7c6" text-anchor="middle">faturas</text><rect x="220" y="66" width="62" height="32" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="251" y="88" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">R1</text><rect x="310" y="66" width="62" height="32" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="341" y="88" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">F1</text><path d="M282 82H310" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="220" y="110" width="62" height="32" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="251" y="132" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">R2</text><rect x="310" y="110" width="62" height="32" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="341" y="132" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">F2</text><path d="M282 126H310" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="220" y="154" width="62" height="32" rx="8" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="251" y="176" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">R3</text><rect x="310" y="154" width="62" height="32" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="341" y="176" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><path d="M200 14V196" fill="none" stroke="#475569" stroke-width="2" stroke-dasharray="4 5"/><text x="200" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">As colunas de faturas são iguais.</text><text x="200" y="244" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Só a de remessas mostra a diferença.</text></svg>
```

## Em que passo parou, com valor e sem `NULL`
Com parciais, a pergunta "onde a venda parou?" vira uma comparação entre valores acumulados. Para cada pedido, some o que saiu, o que foi faturado e o que foi pago. Em um fluxo sem devolução, esses valores só podem encolher:

$$ \text{pedido} \ge \text{saiu} \ge \text{faturado} \ge \text{pago} $$

Cada desigualdade diz uma coisa diferente quando é **estrita** e quando está **invertida**.

| Comparação | Estrita | Invertida |
|---|---|---|
| pedido e saiu | falta entregar | saiu mais do que se pediu |
| saiu e faturado | falta cobrar | cobrou o que não saiu |
| faturado e pago | falta receber | a cliente pagou a mais, ou pagou adiantado |

A coluna do meio costuma ser espera. A da direita costuma ser erro. Uma conferência que só procura faltas ignora metade da tabela. [aula:erpcrm] mostra que os três pedaços do meio somam exatamente a diferença entre pedido e recebido, o que dá um teste para a própria consulta: se não somam, ela está errada.

Quando uma remessa junta dois pedidos, a soma por pedido precisa do valor **do elo**, e não do valor da remessa. R2 vale 20 mil; ao pedido P1 cabem 12 mil. Se o sistema guarda só o número do anterior, essa divisão se perdeu, e qualquer rateio depois é um palpite com casas decimais.

## O que quer dizer "bate"
Comparar três números exige três decisões que a consulta da primeira passada tomou por você.

**Em que unidade?** O pedido fala em caixas, a entrada em peças, a cobrança em quilos. A conversão precisa vir do cadastro do produto. Uma diferença de exatamente 12 ou de 1.000 vezes é quase sempre unidade.

**Por linha ou no total?** Uma cobrança com um item a mais e outro a menos pode fechar no total. O material da SAP descreve a conferência por item e registra uma escolha dura: se **um** item passa do limite superior, a cobrança inteira fica bloqueada para pagamento, e alguém precisa liberá-la em um passo separado [@saplearning2026].

**Com que folga?** O mesmo material explica o motivo de haver tolerância: para variações muito pequenas, não vale a pena investigar. Dentro do limite, a cobrança passa sem aviso. Acima do limite superior, ela pode ser lançada e fica bloqueada. O limite pode ser em valor, em porcentagem ou nos dois [@saplearning2026]. O valor certo não está no manual, e a seção seguinte mostra o que ele esconde.

## Conferir antes, durante ou depois
A decisão da aula conferiu à noite, em uma cópia. O mesmo controle pode ficar em três lugares, e cada um falha de um jeito.

| Lugar | Impede ou avisa | Quem para se ele errar | O que ele não vê |
|---|---|---|---|
| trava na hora de sair | impede | o caminhão | o que saiu por outra porta |
| bloqueio na hora de pagar | impede | o fornecedor | o que já foi pago |
| conferência da noite | avisa | ninguém | o que ninguém abre de manhã |

A trava tem um custo que não aparece no projeto. Quando ela para trabalho legítimo, alguém inventa um caminho: uma remessa de um real, uma entrada registrada antes de a carga chegar. O registro fica perfeito, e a informação piora. Uma conferência que avisa produz menos mentira do que uma trava que para, desde que alguém a leia.

Por isso as duas se combinam pelo valor do erro. Trave o que é caro e raro. Avise sobre o que é barato e frequente. Reveja a fronteira quando a lista da noite mostrar sempre a mesma causa.

# quebre
## A folga é um convite para quem a conhece
A tolerância de 2% parece neutra: erra um pouco para cada lado. Veja dois fornecedores inventados, com 60 cobranças cada. O primeiro erra ao acaso. O segundo cobra, em média, meio por cento a mais.

```python rodar
import random
from math import comb

random.seed(7)


def cobrar(vies, n=60):
    return [random.gauss(vies, 0.6) for _ in range(n)]


fornecedores = {"Tupi": cobrar(0.0), "Rio": cobrar(0.5)}
for nome, desvios in fornecedores.items():
    acima = sum(d > 0 for d in desvios)
    presas = sum(d > 2 for d in desvios)
    n = len(desvios)
    acaso = sum(comb(n, k) for k in range(acima, n + 1)) / 2**n
    media = sum(desvios) / n
    print(f"{nome}: {presas} presas, {acima} de {n} acima, média {media:+.2f}%, acaso {acaso:.4f}")
```

Nenhuma das 120 cobranças foi presa. O controle funcionou como projetado nos dois casos e não distinguiu um do outro. O que distingue é o **lado** do erro. No segundo fornecedor, 45 de 60 desvios são para cima. Se cada desvio fosse uma moeda honesta, 45 ou mais caras em 60 lances sairiam cerca de uma vez em dez mil.

O teste não prova intenção. O fornecedor pode ter reajustado a tabela e o cadastro da Casa Jatobá pode estar velho. Ele diz para onde olhar. Duas regras de uso: some as diferenças **aceitas** por fornecedor, todo trimestre, e olhe o sinal; e lembre que, testando cem fornecedores, um ou outro vai parecer estranho por sorte. Exija um resultado mais raro ou repita a conta no trimestre seguinte.

## Pagar duas vezes, em 1984
O órgão de contas do governo dos Estados Unidos examinou um centro de pagamentos da agência que comprava para os outros órgãos. O método cabe em uma consulta: procurar pagamentos com o mesmo fornecedor, o mesmo número de nota, o mesmo valor e o mesmo documento de origem [@gao1985, p. 4].

Em cerca de 86 mil transações, apareceram 502 suspeitas. A equipe examinou as 82 de 500 dólares ou mais. Quando os auditores deixaram de exigir o mesmo número de nota, surgiram mais 1.864 suspeitas. Examinaram sete, em que o número parecia ter sido alterado, e entregaram o resto ao órgão [@gao1985, p. 4-5]. As duas buscas confirmaram 25 pagamentos repetidos, um deles de 1,1 milhão. Com o que apareceu por outros caminhos, foram 32, somando 1,3 milhão [@gao1985, p. 5].

Refaça a escolha deles com dados inventados. Cada linha da saída traz uma pista mais fraca do que a anterior.

```sql rodar
CREATE TABLE pagas (
  id INTEGER, cnpj VARCHAR, nota VARCHAR,
  valor INTEGER, dia INTEGER);
INSERT INTO pagas VALUES
  (1, 'A', '1001', 5000, 1), (2, 'A', '1001', 5000, 30),
  (3, 'B', 'NF-77', 1200, 3), (4, 'B', '0077', 1200, 9),
  (5, 'C', '501', 800, 2), (6, 'C', '502', 800, 32),
  (7, 'D1', '88', 9000, 4), (8, 'D2', '88', 9000, 6);

SELECT a.id AS primeira, b.id AS segunda,
       CASE
         WHEN a.cnpj = b.cnpj AND a.nota = b.nota
           THEN '1 tudo igual'
         WHEN a.nota = b.nota THEN '2 cadastro diferente'
         WHEN a.cnpj = b.cnpj THEN '3 número diferente'
       END AS pista
FROM pagas AS a JOIN pagas AS b
  ON a.id < b.id AND a.valor = b.valor
  AND (a.cnpj = b.cnpj OR a.nota = b.nota)
ORDER BY pista, primeira;
```

A primeira dupla é idêntica. A segunda tem a mesma nota e o mesmo valor, com dois cadastros para o mesmo fornecedor. As duas últimas mostram o preço de afrouxar: 3 e 4 são a mesma nota digitada de dois jeitos, e 5 e 6 são duas mensalidades legítimas de 800. A consulta não separa uma da outra. Das 89 examinadas pelos auditores, 25 eram reais, menos de um terço, e quase todas tinham vindo da regra **estrita**.

O relatório aponta três causas que nenhuma consulta posterior conserta. O sistema comparava o pagamento novo com os **já gravados**, e dois repetidos no mesmo lote passavam juntos. O mesmo fornecedor tinha vários números de cadastro. E as cartas de fornecedores devolvendo dinheiro eram jogadas fora sem registro [@gao1985, p. 6-7]. Dos 25 casos confirmados, 21 foram recuperados, principalmente porque o próprio fornecedor avisou [@gao1985, p. 5].

O último ponto merece ficar. A melhor fonte sobre os seus erros pode ser quem recebeu a mais, se houver alguém escutando.

## 35 bilhões em elos perdidos
Vinte anos depois, o mesmo órgão descreveu o que acontece quando ninguém segue as faltas. O Departamento de Defesa dos Estados Unidos registrava em contas provisórias os pagamentos que não conseguia ligar à verba de origem. Os documentos envelheceram, se perderam, e o Congresso autorizou uma baixa. O departamento informou ter baixado **35 bilhões de dólares** em valor absoluto, ou **629 milhões** em valor líquido [@gao2005, p. 4].

A distância entre os dois números é a lição. Valor líquido soma entradas e saídas, e os erros se anulam. Valor absoluto soma o tamanho de cada um. O relatório avisa que nem os 35 bilhões são confiáveis: muitos sistemas já gravavam os lançamentos compensados uns com os outros, e uma única linha de 326 milhões não pôde ser aberta de jeito nenhum [@gao2005, p. 4]. A baixa também não corrigiu os registros de origem, e cuidar do passado tirou gente dos problemas do presente [@gao2005].

Três regras para a conferência da Casa Jatobá saem daí. Mostre sempre a soma dos tamanhos, e nunca só o saldo. Não compense uma falta com uma sobra. E dê prazo à falta enquanto o documento ainda existe.

## Um ano de compras de uma fabricante de tintas
Um concurso de pesquisa publicou, em 2019, mais de 1,5 milhão de eventos de compras de uma multinacional de tintas, com 251.734 itens. Uma equipe da consultoria CKM Analytix analisou os dados [@ckm2019, p. 2]. É um relatório de concurso, e não um artigo revisado, e a equipe trabalhou sem acesso às pessoas da empresa. Quatro achados falam com esta aula.

**A ordem muda, e o sistema permite.** No tipo de compra mais comum, a cobrança pode chegar antes da mercadoria, e o pagamento fica bloqueado até a entrada. Em 91% dos casos completos, a mercadoria chegou antes ou junto [@ckm2019, p. 5].

**O bloqueio desnecessário custa dias.** Nesse grupo que não precisava de liberação, 21% passaram por uma mesmo assim. O tempo mediano entre pedido e pagamento foi de 72 para 91 dias [@ckm2019, p. 5]. É associação: os casos liberados à mão podem ser mais complicados por outros motivos.

**Serviço não se deixa contar.** A conformidade ficou em 43,7% nas compras de serviço, contra mais de 80% nos outros tipos [@ckm2019, p. 6]. Ninguém conta caixas de consultoria.

**Uma pessoa só em dois papéis.** Em 3.384 casos completos, a mesma pessoa criou o item do pedido e registrou o recebimento. São 1,7% dos casos e 8,6% do valor, 61,4 milhões de euros [@ckm2019, p. 22]. A equipe trata isso como risco a investigar, e não como fraude encontrada. Para as três vias, é um alerta de lógica: dois dos três papéis têm a mesma origem.

Mieke Jans, Michael Alles e Miklos Vasarhelyi chegaram a algo parecido com dados de compras de um grande banco. Segundo o resumo, seguir os registros de eventos revelou pagamentos sem aprovação e violações da separação de papéis que a auditoria interna, com os procedimentos habituais e os mesmos dados, não tinha achado [@jans2014]. No Brasil, a dissertação de Ricardo Fujiwara testou ferramentas desse tipo em eventos montados com dados abertos de obras públicas e identificou anomalias, entre elas em atividades de medição da obra [@fujiwara2021]. Lemos os dois pelo resumo.

## A cobrança presa tem alguém do outro lado
Toda conferência de compra é escrita do ponto de vista de quem paga. Segurar parece a escolha prudente e gratuita. O custo existe e cai em outra empresa.

Barrot e Nanda estudaram uma reforma que acelerou, de 30 para 15 dias, o pagamento do governo dos Estados Unidos a pequenas empresas contratadas. No manuscrito que lemos, cada dólar de venda acelerado se ligou a quase 7 centavos a mais de folha de pagamento por ano, depois de quatro anos, na maior parte por contratação. Quinze dias fizeram diferença mesmo com um devedor seguro [@barrot2017, p. 3-7]. O mesmo estudo traz o contrapeso: onde havia pouca gente procurando trabalho, as empresas não beneficiadas contrataram menos, e o efeito total ficou perto de zero [@barrot2017, p. 5].

No Reino Unido, Elizabeth Chuk, Ben Lourie e Il Sun Yoo viram empresas obrigadas a publicar os seus prazos de pagamento reduzirem os atrasos. O resumo conta também que os maus pagadores perderam fornecedores [@chuk2021]. O atraso, portanto, é uma escolha que muda quando fica visível.

E de onde vem o atraso? Liliane de Menezes entrevistou quatro gestoras e gestores de setores que processam pagamentos na Universidade Federal do Rio Grande do Norte. No fluxo mais comum, a principal dificuldade era a demora das unidades em **atestar** a nota, isto é, dizer que receberam [@menezes2026, p. 63]. No almoxarifado, muito volume e pouca gente faziam as notas seguirem juntas, no fim do período [@menezes2026, p. 62]. São quatro entrevistas em uma universidade, e o próprio trabalho propõe conserto para o fluxo, e não para as pessoas. Serve de hipótese para a sua empresa: a cobrança presa por "quantidade" talvez esteja esperando um registro, e não uma mercadoria.

## Uma lista com nomes muda o que ela mede
A conferência da noite manda cada falta para quem cuida do passo. Se o assunto da mensagem é "pendências do Davi", em duas semanas haverá menos pendências. Parte disso será trabalho. Outra parte será registro feito antes da hora, para a linha sumir.

A saída não é esconder quem responde. É separar dois usos. A **fila** tem dono, e serve para agir hoje. O **relatório** agrupa por causa, e serve para mudar o processo. A mesma pessoa pode aparecer na fila e não precisa aparecer no relatório. A cena da próxima seção começa quando alguém junta os dois.

# agora
## "A senhora pode me dizer se eu entreguei?"
**Segunda, 7h40.** A conferência que você montou rodou à noite e mandou o e-mail de sempre. Nove cobranças da Parafusos Rio estão em "segurar: quantidade". Somam 14 mil. O assunto do e-mail diz *Pendências do recebimento: Davi*. Foi a consultoria que sugeriu pôr o nome, "para dar responsabilidade".

**9h10.** Graça, dona da Parafusos Rio, liga para Inês, do financeiro. A empresa dela tem sete pessoas. "Faz 26 dias que eu espero. Eu entreguei tudo. A senhora pode me dizer se eu entreguei?" A pergunta é ótima. Inês não sabe responder, e transfere para você, porque "o sistema segurou".

**9h30.** Você vai ao recebimento. Davi está sozinho em um turno que já teve três pessoas. Ele abre o e-mail no celular e não diz nada. Depois mostra o caderno: as caixas que faltam entraram pelo **portão 2**, o da obra, onde não há computador. Quem estava lá assinou o papel de Graça e pôs as caixas na prateleira. O papel está em uma pasta. Ele ia digitar no fim do mês.

**10h15.** Ruben, chefe do estoque, chega irritado. Não com Davi. Com você. "Vocês fizeram um sistema que me avisa que o meu pessoal erra. Alguém avisou que fecharam o turno?"

Pare aqui e ouça cada lado antes de decidir.

**Inês** segurou por um bom motivo. No ano passado, pagou duas vezes a mesma nota, e a chefe perguntou na frente de todos por que ela não tinha conferido. **Davi** protege a única coisa que controla, que é não registrar o que não viu. Registrar a entrada do portão 2 sem ter contado seria pior. **Graça** está financiando a Casa Jatobá e tem medo de reclamar demais com a maior cliente dela. **Ruben** já pediu gente duas vezes. A lista, para ele, é a prova de que ouviram o sistema e não ouviram o pedido. **A consultoria** entregou o que foi contratado: três vias, com bloqueio, no padrão do produto.

Ninguém aqui mentiu. O sistema também não: em C2, 500 cobrados e 400 registrados não batem.

### Três coisas que você pode fazer até o meio-dia
**Liberar as nove.** Graça recebe amanhã. Se uma das caixas não chegou, a empresa paga por ela, e Inês fica com a assinatura embaixo. A regra passa a valer para quem não liga.

**Segurar até Davi digitar.** A regra fica inteira. Graça espera o fim do mês, por causa de um portão que não é problema dela. Davi digita correndo, e a próxima entrada dele valerá menos.

**Conferir hoje e pagar o que tiver papel assinado.** Você e Davi vão às prateleiras com a pasta. Suponha que oito das nove batam. Essas são registradas com a data em que entraram, o que mostra o atraso em vez de escondê-lo, e Inês libera. A nona continua presa, com um motivo que se pode explicar a Graça. O preço: a sua manhã, a de Davi e um pouco de desconforto, porque o registro vai mostrar 26 dias.

A aula fica com a terceira, e ela conserta uma manhã. O que conserta o mês é outra lista: um jeito de registrar no portão 2; o nome de Davi fora do assunto; as cobranças presas mostradas também **pela espera do fornecedor**, e não só pela falta da empresa. E uma conversa sobre o turno, que não é sua para resolver e é sua para levar, com o número na mão: nove cobranças, 14 mil, 26 dias, uma pessoa onde havia três.

A pesquisa apoia parte disso. O caso da universidade, na seção "Quebre de propósito", mostra volume e falta de gente por trás de notas que andam juntas no fim do período [@menezes2026, p. 62]. E Barrot e Nanda medem, em outro país, o que quinze dias valem para uma empresa pequena [@barrot2017, p. 4]. Nenhum dos dois testou a saída que escolhemos.

::: exercicio Responda em voz alta: noventa segundos com Graça
Você vai retornar a ligação às 11h50. Oito cobranças serão pagas amanhã, 13 mil. A nona, de mil, espera uma caixa que ninguém achou. Grave a sua resposta em até 90 segundos. Regras: não culpe Davi, não culpe "o sistema" e não prometa o que depende de outra pessoa. Ouça a gravação antes de ler o modelo.
:::
::: solucao
"Dona Graça, aqui é da Casa Jatobá. A resposta à sua pergunta é sim: a senhora entregou, e nós não registramos. As caixas entraram por um portão onde a gente não anota na hora. A falha é nossa.

Oito cobranças, 13 mil, saem amanhã. A nona, da nota 214, são mil reais. Temos o seu papel assinado e não achamos a caixa. A senhora tem o nome de quem recebeu, ou uma foto? Se não tiver, tudo bem, a busca continua sendo nossa. Eu ligo na quinta até as 17h, com ou sem a caixa.

E, se outra cobrança passar de dez dias, ligue direto para mim. Não precisa esperar 26."

**Correção, um ponto cada.** Respondeu à pergunta que ela fez, com sim ou não, na primeira frase? Assumiu a falha como da empresa, sem nome e sem "o sistema"? Separou o que está resolvido do que não está, com valores? Deu data e hora para o que falta, dentro do que você controla? Deixou um caminho para a próxima vez? Tire um ponto se pediu "paciência": ela já teve 26 dias.
:::

**Um degrau acima.** Quem é principal nota que a conferência media a falha da empresa e a cobrava do fornecedor, e que o nome no assunto transformou uma falta de gente em falta de uma pessoa. Quem dirige deveria reler as próprias assinaturas. O corte do turno e a meta de "zero divergência" foram aprovados no mesmo trimestre, por pessoas que não estavam na mesma sala. O sistema fez os dois se encontrarem na mesa de Davi, às 7h40 de uma segunda-feira.

## A ficha de uma conferência
Preencha antes de escrever a consulta. Este é o modelo para "remessa sem fatura":

| Campo | Resposta |
|---|---|
| Parte de | remessas do dia, 412 examinadas |
| Procura | fatura ligada, com valor somado |
| Normal até | 1 dia; só uma em cada dez chega a 2 |
| Não vê | mercadoria que saiu sem remessa |
| Vai para | fila do faturamento, sem nome no assunto |
| Se ninguém agir em 5 dias | sobe para Inês, com a causa provável |
| Quem espera do outro lado | ninguém; na compra, seria o fornecedor |
| Para de rodar quando | três meses sem achado e um teste plantado encontrado |

O último campo pede um **teste plantado**: uma remessa falsa, combinada, sem fatura. Se a conferência não a achar, o silêncio dos últimos meses não vale nada.

## Exercícios
::: exercicio 1. Leia a corrente
O pedido P9 vale 10 mil. Saíram 6 mil e depois mais 5 mil. Foram faturados 6 mil e pagos 7 mil. Escreva os quatro valores em ordem e diga o que cada comparação conta.
:::
::: solucao
Pedido 10, saiu 11, faturado 6, pago 7. Saiu mais do que o pedido, em mil: erro de separação ou acréscimo combinado sem registro. Saiu mais do que foi faturado, em 5 mil: entrega sem cobrança. Pagou mais do que foi faturado, em mil: adiantamento, engano ou pagamento de outra fatura.

As duas inversões têm o mesmo valor. Pode ser coincidência. Pode ser que a cliente saiba do acréscimo e já o tenha pago, e nesse caso ela está mais bem informada do que a empresa. Ligue antes de cobrar 5 mil.
:::

::: exercicio 2. Quanto custa a espera?
Saem 25 remessas por dia, de 2 mil cada. A lista de remessas sem fatura tem, em média, 100 linhas. Quanto tempo a fatura demora? Quanto dinheiro entra a mais se a demora cair para um dia, e quantas vezes?
:::
::: solucao
Pela lei de Little, a espera média é $100 / 25 = 4$ dias. Com um dia, a lista cai para 25 linhas. São 75 remessas a menos, ou 150 mil, adiantados uma única vez. Depois disso, a entrada por mês volta a ser a de sempre, três dias mais cedo. O ganho que se repete é o custo de financiar 150 mil: a 1,5% ao mês, 2.250 por mês. Esse é o número para comparar com o preço do projeto.
:::

::: exercicio 3. Prove o outro lado
Adapte o teorema da seção "Linha a linha" para mostrar que nenhuma consulta que leia só remessas e pedidos acha **fatura sem remessa**.
:::
::: solucao
Tome uma empresa em que toda fatura tem remessa. Crie outra, igual, com uma fatura a mais que não aponta para remessa nenhuma. As tabelas de pedidos e de remessas são idênticas nas duas. Uma consulta que só lê essas tabelas dá a mesma resposta, e a resposta certa é diferente. Logo ela erra em uma das duas. A prova é a mesma, com os papéis trocados, e é por isso que completude e existência precisam de duas consultas.
:::

::: exercicio 4. Quantos fornecedores vão parecer estranhos por sorte?
Uma equipe aplica o teste do lado do erro a 200 fornecedores honestos e chama de suspeito quem tiver um resultado com chance abaixo de 1% de sair ao acaso. Quantos serão chamados? Sugira uma regra melhor.
:::
::: solucao
Em média, até $200 \times 0{,}01 = 2$, todos inocentes. Dividir o limite pelo número de testes ($0{,}01/200 = 0{,}00005$) reduz a chance de haver **algum** falso alarme para no máximo 1%, e deixa passar desvios moderados. Outra saída é pedir confirmação no trimestre seguinte: dois resultados independentes abaixo de 1% saem ao acaso uma vez em dez mil. Nas duas, a palavra na tela deveria ser "conferir a tabela de preços", e não "suspeito".
:::

::: exercicio 5. Do SQL para a lei
Uma prefeitura recebe 100 computadores. Há contrato e nota de empenho de 100. A fiscal só conseguiu testar 60 e assina o recebimento de 100 para não atrasar o fornecedor. Que parte da conferência de três vias ela desfez? O que você proporia que respeite o fornecedor e a lei?
:::
::: solucao
Ela desfez a independência da terceira via. O papel diz "entregues 100", e o que ela sabe é "chegaram 100 caixas, 60 testadas". A liquidação se apoia nos comprovantes da entrega [@lei4320, art. 63], e o comprovante passou a repetir o contrato.

Um caminho a levar à área responsável: registrar os dois fatos em separado, chegada de 100 e aceite de 60, com data para os 40; prever no contrato aceite por lote, para o pagamento andar com o que foi aceito; dimensionar quem testa. Se cabe pagar só uma parte é pergunta para o jurídico e para a contabilidade do órgão, e a aula não a responde.
:::

## Um caso de qualificação: três listas e uma reunião
A Verdal, fictícia, vende alimentos congelados a restaurantes. Na segunda-feira, três áreas levam três números sobre o mesmo mês, em milhares.

- **Logística**: saíram 2.400. "Está tudo registrado."
- **Faturamento**: faturados 2.310, e "nenhuma fatura pendente no nosso painel".
- **Financeiro**: recebidos 1.900; 350 a vencer; 90 vencidos.

A conferência de estoque do fim do mês achou 40 a menos do que o sistema dizia. O sistema de faturamento ficou fora do ar por um dia. A diretora quer saber "quanto dinheiro perdemos".

Escreva a sua resposta em uma página: o que fecha, o que não fecha, quanto pode ser perda e o que fazer primeiro.

::: solucao
**O que fecha.** $1.900 + 350 + 90 = 2.340$, e não 2.310. Há 30 a mais do lado do financeiro. Antes de tudo, isso precisa de nome: pagamento adiantado, faturas de outro mês ou um depósito aplicado duas vezes.

**O que não fecha e tem explicação provável.** Saíram 90 a mais do que se faturou. O painel do faturamento parte das faturas e **não pode** mostrar isso, o que a prova desta aula garante. O dia fora do ar é candidato. A primeira consulta é remessa sem fatura, por data. Se os 90 se concentram naquele dia, é uma fila para emitir, e não uma perda.

**O que nenhuma lista mostra.** Os 40 que faltam no estoque não têm remessa. Podem ser quebra, descarte de produto vencido sem registro, erro de contagem, saída sem documento ou furto. Só a contagem física revelou, e só uma apuração física resolve. Congelado estraga, então comece pelo descarte.

**Quanto pode ser perda.** Vencidos não são perda: são cobrança. O que pode ser perda hoje está entre zero e 130, os 90 mais os 40, com a melhor aposta bem abaixo do teto. Dizer um número único agora seria inventar.

**O que fazer primeiro.** Emitir o que falta do dia fora do ar, porque a cliente ainda lembra da entrega. Em seguida os 30 do financeiro. Depois o estoque, com a chefia de lá presente, e não por e-mail.

**Correção, de 0 a 10.** Acha a diferença de 30 sem que ninguém a tenha apontado (2). Explica por que o painel do faturamento não poderia ver os 90 (2). Separa os 40 como outro tipo de falta (2). Dá uma faixa e recusa o número único, dizendo por quê (2). Põe ordem pelo que envelhece, e trata a equipe do estoque como fonte (2). Quem começar pelo estoque por ser o único sem documento também está certo, se disser o que espera perder com a espera dos 90.
:::

## Uma pesquisa pequena e viável
**Pergunta.** Entre as cobranças presas por diferença de quantidade, que fração é falta de mercadoria, e que fração é falta de registro?

**Método.** Em uma empresa, sorteie 60 cobranças presas do último trimestre. Para cada uma, procure o papel assinado, a mercadoria e a data do registro. Classifique em três: não chegou, chegou e não foi registrada, cobrada a mais. Duas pessoas classificam em separado.

**Dado.** Datas, quantidades e o caminho físico da entrega. Sem nomes de quem recebeu.

**Ameaças à validade.** O que já foi liberado some da lista, e as presas antigas são as mais difíceis: o sorteio pega casos piores do que a média. O papel pode ter sido assinado sem contagem. Uma empresa só não fala pelas outras.

**O que mudaria esta aula.** Se quase todas forem mercadoria que não chegou, segurar é a resposta certa na maioria das vezes, e a cena do portão 2 é uma exceção que contamos bem demais.

# lembrar
## O que está provado, o que foi medido e o que é escolha
**Provado.** Uma consulta que não lê o passo anterior não acha a falta do passo seguinte. A régua aplica o menor entre o total devido e o total pago. A comparação entre valores acumulados tem duas direções, com sentidos diferentes.

**Medido, com limite.** Em uma multinacional de tintas, liberações desnecessárias andam junto de pagamentos mais lentos. Em um centro de pagamentos de 1984, menos de um terço das suspeitas examinadas era repetição de verdade. Pagar antes ajudou pequenas empresas a contratar nos Estados Unidos, com efeito total perto de zero onde havia pouca gente disponível. Quatro gestores de uma universidade brasileira apontam o ateste e o volume como causas de atraso.

**Escolha desta aula.** A ficha da conferência, o teste plantado, a ordem pela surpresa e a saída da cena do portão 2. São propostas de ofício, e nenhuma foi testada em experimento.

**Até onde lemos.** Das 16 obras desta aula, 4 foram lidas só no resumo: Richards e Laughlin; Jans e colegas; Fujiwara; Chuk e colegas. As outras foram lidas em parte, como a lista de obras informa. O estudo de Barrot e Nanda saiu em revista em 2020; os números daqui são do manuscrito de 2017.

## O debate: consertar o registro ou consertar o caso
A mineração de processos promete achar os desvios no que o sistema gravou. A cena do portão 2 mostra o limite: o registro dizia que faltavam caixas que estavam na prateleira. As duas posições podem ser defendidas. Quem confia no registro ganha escala, porque ninguém visita 251 mil itens. Quem vai ao portão ganha a causa.

Esta aula propõe uma ordem. Use a consulta para escolher **onde** ir, vá a poucos lugares e leve de volta uma mudança no registro. Uma conferência que nunca muda o jeito de registrar vai achar as mesmas faltas para sempre.

## Perguntas em aberto
::: aberto Que formato comum deixa seguir vários objetos ao mesmo tempo?
Um grupo de pesquisa e empresas chegou a acordo sobre um núcleo pequeno para eventos ligados a pedidos, itens e faturas. Continuam em discussão como representar um objeto que muda e como representar mudanças nos próprios elos [@fahland2024, p. 14-18]. A revisão de Berti e colegas registra que a adoção em análises reais ainda é limitada [@berti2023, p. 1]. **Como investigar:** exportar o mesmo mês de um ERP de dois jeitos, contar quantas faltas cada um revela e medir quanto trabalho deu. **Ameaça:** quem exporta já sabe onde estão as faltas.
:::
::: aberto Quanto da falta é do registro, e não do processo?
As análises que lemos sobre dados de compras trabalham com o que foi gravado. Não encontramos, nesta busca, uma medida de quantas divergências de quantidade são mercadoria presente e não registrada. O projeto da seção anterior é uma primeira tentativa. **Ameaça:** a resposta deve variar muito com o tipo de mercadoria e com quantos portões a empresa tem.
:::
::: aberto Mostrar a espera do fornecedor muda a decisão de segurar?
A publicação obrigatória de prazos mudou o comportamento de empresas no Reino Unido [@chuk2021]. Dentro de uma empresa, pôr a coluna "dias de espera" ao lado de "motivo" pode ter efeito parecido, ou nenhum. **Como investigar:** sortear quais analistas veem a coluna, por dois meses, e comparar tempo de liberação e erros de pagamento. **Ameaça:** analistas conversam entre si.
:::

## O que faria esta aula mudar de conselho
- Se registrar na hora ficasse tão barato quanto não registrar, a conferência da noite poderia virar trava sem criar mentira.
- Se o fornecedor pudesse ver a própria cobrança e o motivo do bloqueio, boa parte da ligação de Graça não aconteceria, e a prioridade seria outra tela.
- Se a sua empresa tiver vinte compras por mês, uma pessoa com uma pasta faz isso melhor do que qualquer consulta desta página.

## Quatro frases para levar
1. Parta sempre do passo anterior: ele sabe o que o seguinte não tem como saber.
2. Falta é normal; o que interessa é a falta que surpreende.
3. Some o tamanho dos erros, e nunca só o saldo.
4. Antes de segurar um pagamento, pergunte se falta a mercadoria ou o registro.
