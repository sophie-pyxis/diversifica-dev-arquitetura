# ideia
## Três perguntas, três tabelas, e cada uma tem uma chave
A parte curta disse que o hub diz quem, o link diz com quem e o satélite diz como era. Isso pode ser escrito com precisão, e a precisão mostra o que cada peça **não** diz.

::: definicao Hub, link e satélite
Um **hub** é um conjunto de chaves de negócio, cada uma com a data e a fonte da primeira vez em que apareceu. Um **link** é um conjunto de combinações de chaves de dois ou mais hubs, também com a primeira data e a fonte. Um **satélite** guarda, para cada par (chave, data de carga), os atributos que chegaram naquela carga.
:::

As consequências saem da palavra *conjunto*.

| Peça | O que uma linha afirma | O que ela não afirma |
|---|---|---|
| Hub | "algum sistema nos enviou este código" | que o código seja de uma pessoa só, ou que ela ainda seja cliente |
| Link | "algum sistema nos enviou estes códigos juntos" | que o vínculo continue, ou que só exista um |
| Satélite | "nesta data, esta fonte nos disse isto" | que fosse verdade |

A terceira coluna é o assunto desta aula. Quase todo engano com o Data Vault vem de ler uma linha como se ela afirmasse mais.

## O vault guarda o que foi dito, e deixa o julgamento para depois
Em [aula:estrelafloco], a base central de Inmon é o lugar da palavra final. O vault nasce de uma ideia diferente. Ivan Bojičić e colegas, da Universidade de Belgrado, descrevem a oposição assim: na **versão única da verdade**, alguém escolhe, antes de gravar, qual dado representa a verdade, e o resto é descartado. Na **versão única dos fatos**, tudo o que as fontes enviaram é gravado, e cada uso decide depois o que fazer com aquilo [@bojicic2017, p. 172].

A troca tem um preço claro. Quem abre o vault encontra três telefones para a mesma pessoa e nenhuma indicação de qual ligar. Por isso o método separa duas camadas. A bruta aplica só regras técnicas, que não mudam o sentido do dado. A de negócio, opcional, aplica as que mudam, como cálculos e prioridades [@giebler2019, p. 4]. Na indústria que Corinna Giebler e colegas acompanharam, a fronteira se mostrou menos nítida do que no papel: converter moeda é técnico ou de negócio? A equipe acabou decidindo por conta própria [@giebler2019, p. 7-8].

## Uma família de modelos que separam o que muda do que fica
O Data Vault não está sozinho. Bojičić e colegas o compararam com três outros, pelos mesmos critérios [@bojicic2017, p. 167 e 173].

| | Normalizado | Data Vault | Âncora | Dimensional |
|---|---|---|---|---|
| Onde mora o objeto | na tabela dele | no hub | na âncora | na dimensão |
| Onde moram os atributos | na mesma tabela | em um ou mais satélites | uma tabela por atributo | na dimensão |
| Aguenta mudança de estrutura | não | em parte | em parte | não |
| Rastreia a fonte | não | sim | sim | não |

O **modelo âncora** leva a separação ao limite, com uma tabela para cada atributo. Iuri Nogueira, Maram Romdhane e Jérôme Darmont, que escolheram o vault para organizar metadados de um acervo industrial na França, resumem a diferença: a âncora evolui com um pouco mais de facilidade e produz muito mais tabelas. E avisam que a escolha deles não é definitiva [@nogueira2018, p. 3-4 do manuscrito].

Repare no "em parte" da coluna do vault. Os autores não repetem a propaganda de que ele absorve qualquer mudança. A parte "Linha a linha" mostra um dos motivos.

## O que não é Data Vault
- **Cofre de senhas.** O nome é parecido, e o assunto é outro: veja [aula:segredo8s].
- **Um jeito de carregar.** Chave por hash, PIT e bridge são do capítulo seguinte, [aula:vault2]. Dá para entender o modelo sem eles.
- **Registro de eventos.** Em [aula:sourcing], a aplicação grava o que aconteceu. O satélite grava o que uma carga **viu**, e perde o que mudou entre duas cargas.
- **Garantia de qualidade.** Ele guarda o erro da fonte com o mesmo cuidado que guarda o acerto. É de propósito.
- **Exigência de auditoria.** Quando ele compensa, e quando não, é assunto de [aula:quandovault].

# imagine
## O cartório acerta nos livros e tem um tabelião que o vault não tem
Os três livros mostram bem a divisão: pessoas, vínculos e declarações, e nada se apaga. A imagem engana em três pontos.

**No cartório, alguém pede o documento.** Quem registra confere quem você é. O hub aceita o código que chegou. Se dois sistemas usam CL2 para pessoas diferentes, o vault abre um registro só, e as declarações das duas vão para a mesma página.

**O livro de vínculos também registra o fim.** Um divórcio é averbado. O link, do jeito que a parte curta o mostrou, só tem a data em que o vínculo apareceu. Se ninguém criar um lugar para o fim, todos os vínculos são eternos.

**A data do cartório tem valor perante terceiros.** A data de carga é o relógio de um programa da própria empresa. Ela ajuda a reconstruir a história e não vale, sozinha, como prova contra quem controla o programa. "Quebre de propósito" volta a isso.

# preveja
## Três apostas antes de seguir
1. Chega uma fonte nova, e nenhuma tabela antiga é alterada. Todas as consultas antigas continuam dando o mesmo resultado?
2. O sistema de origem deixa cada apólice ter um só titular. Olhando o vault, dá para descobrir que essa regra existe?
3. Um atributo muda todo dia, e outros cem mudam uma vez por ano. Quanto custa deixá-los no mesmo satélite?

## "Em 10 de março" depende da hora
Antes das apostas maiores, uma pequena. O satélite do exemplo tem uma coluna do tipo data. Em um sistema de verdade, a carga tem hora. A auditoria pergunta: "o que constava em 10 de março?".

```sql rodar
CREATE TABLE sat_plano AS SELECT * FROM (VALUES
  ('h2', 'básico', TIMESTAMP '2026-03-10 09:00'),
  ('h2', 'pleno', TIMESTAMP '2026-03-10 23:40')) AS t(hk, plano, carga);

SELECT p.pergunta, s.plano, s.carga
FROM (VALUES ('data convertida', TIMESTAMP '2026-03-10'),
             ('fim do dia 10', TIMESTAMP '2026-03-11')) AS p(pergunta, ate)
LEFT JOIN LATERAL (
  SELECT plano, carga FROM sat_plano
  WHERE carga < p.ate ORDER BY carga DESC LIMIT 1) AS s ON true
ORDER BY p.pergunta;

SELECT hk, carga::DATE AS dia, count(*) AS versoes
FROM sat_plano GROUP BY ALL HAVING count(*) > 1;
```

Uma data convertida para instante vira meia-noite, e à meia-noite do dia 10 nada tinha chegado. No fim do dia, a resposta é pleno. Ao meio-dia, seria básico. As três são "10 de março".

A última consulta acusa outro perigo. Se a coluna de carga for do tipo data, essas duas versões empatam. `ORDER BY carga DESC LIMIT 1` escolhe uma delas sem regra, e pode escolher outra amanhã. Guarde a hora, com fuso, e escreva na resposta à auditoria qual instante foi usado.

# rodar
## A fonte nova não mexe nas tabelas, e mesmo assim muda uma resposta
O desafio da parte curta terminou com "as cargas antigas nem souberam da novidade". É verdade para as cargas. Para as consultas, falta um cuidado. No desafio, a central conhecia o CL1, que já estava no hub. Desta vez, ela conhece também o CL3, que só ligou para perguntar o preço.

```sql rodar
CREATE TABLE hub_cliente AS SELECT * FROM (VALUES
  ('h1', 'CL1', 'app'), ('h2', 'CL2', 'app')) AS t(hk, cliente, origem);
CREATE TABLE sat_plano AS SELECT * FROM (VALUES
  ('h1', 'pleno', DATE '2026-03-01'), ('h2', 'básico', DATE '2026-03-01'),
  ('h2', 'pleno', DATE '2026-03-15')) AS t(hk, plano, carga);
CREATE VIEW perguntas AS
SELECT (SELECT count(*) FROM hub_cliente) AS clientes_no_hub,
       (SELECT count(DISTINCT hk) FROM sat_plano) AS com_plano,
       (SELECT count(*) FROM sat_plano) AS versoes_do_plano;

SELECT 'antes' AS momento, * FROM perguntas;

CREATE TABLE sat_telefone (hk VARCHAR, telefone VARCHAR, carga DATE);
INSERT INTO hub_cliente VALUES ('h3', 'CL3', 'central');
INSERT INTO sat_telefone VALUES
  ('h1', '5555', '2026-04-02'), ('h3', '7777', '2026-04-02');

SELECT 'depois' AS momento, * FROM perguntas;
```

"Quantos clientes temos?" subiu de 2 para 3 em uma noite em que ninguém comprou nada. Duas perguntas ficaram intactas. A diferença entre elas dá um teorema.

::: teorema O que uma fonte nova pode mudar
Suponha que a carga da fonte nova cria tabelas próprias e, nas antigas, só acrescenta linhas em hubs. Então toda consulta que lê só links e satélites antigos dá o mesmo resultado. Uma consulta que lê um hub pode ganhar linhas. Se ela for montada só com filtros sobre valores, junções e projeções, nunca perde nenhuma.
:::
::: demonstracao
Uma consulta é uma função das tabelas que lê. Se nenhuma mudou, o resultado não muda, o que dá a primeira parte. Para a segunda, filtro, junção e projeção são operações **monótonas**: cada linha do resultado depende da presença de certas linhas de entrada, e nunca da ausência de outras. Com mais linhas na entrada, todas as antigas continuam justificadas.
:::

A condição sobre a forma da consulta não é detalhe. "Clientes **sem** plano" usa uma ausência, e contagens mudam de valor. São essas as consultas a revisar no dia em que uma fonte entra.

O conserto é decidir de onde cada pergunta parte. "Quantos clientes temos?" não é uma pergunta para o hub. O hub sabe quantos códigos já vieram parar aqui. Quem tem contrato está em um link, e quem tem plano, em um satélite. É a resposta da primeira aposta: não, e a exceção é justamente o hub.

## Quando dividir um satélite se paga
O método sugere duas divisões: um satélite por fonte e, dentro dela, um por ritmo de mudança, para não regravar o que está parado toda vez que algo agitado se mexe [@giebler2019, p. 4]. A primeira evita que uma fonte sobrescreva a outra. A segunda é uma conta.

::: teorema Dividir por ritmo
Um grupo de atributos ocupa $a$ bytes e muda $\lambda_a$ vezes por ano. Outro ocupa $b$ e muda $\lambda_b$ vezes. Em $\gamma$ dessas vezes, os dois mudam juntos. Cada linha gasta $c$ bytes com chave, data e fonte. Dois satélites gravam menos do que um quando
$$ \lambda_a\, b + \lambda_b\, a \;>\; \gamma\,(a + b + c) $$
:::
::: demonstracao
Com um satélite, há uma linha por momento de mudança: $\lambda_a + \lambda_b - \gamma$ linhas de $a + b + c$ bytes. Com dois, são $\lambda_a(a + c) + \lambda_b(b + c)$. A primeira conta menos a segunda dá $\lambda_a b + \lambda_b a - \gamma(a + b + c)$.
:::

```python rodar
def gravado(calmos, agitados, juntas=0.0, chave=40):
    (a, ra), (b, rb) = calmos, agitados
    um = (ra + rb - juntas) * (a + b + chave)
    dois = ra * (a + chave) + rb * (b + chave)
    return um, dois


carro = gravado((1600, 0.2), (16, 365))
ficha = gravado((60, 4), (40, 4), juntas=4)
for nome, (um, dois) in (("carro alugado", carro), ("ficha de cadastro", ficha)):
    print(f"{nome:<18}um satélite {um:>9,.0f} bytes por ano,", f"dois {dois:>7,.0f}")
```

```svg alt="Em um satélite, o bloco grande da descrição se repete em oito dias; em dois, ele aparece uma vez e só a faixa fina se repete" legenda="O bloco azul é o que quase não muda. No satélite único, ele é copiado a cada mudança da faixa amarela."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><text x="14" y="24" fill="#f472b6" font-size="16" text-anchor="start" font-weight="700">um satélite</text><text x="14" y="146" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">dois satélites</text><rect x="14" y="34" width="38" height="58" rx="4" fill="#6aaeff"/><rect x="14" y="96" width="38" height="14" rx="3" fill="#facc15"/><rect x="14" y="218" width="38" height="14" rx="3" fill="#facc15"/><rect x="61" y="34" width="38" height="58" rx="4" fill="#6aaeff"/><rect x="61" y="96" width="38" height="14" rx="3" fill="#facc15"/><rect x="61" y="218" width="38" height="14" rx="3" fill="#facc15"/><rect x="108" y="34" width="38" height="58" rx="4" fill="#6aaeff"/><rect x="108" y="96" width="38" height="14" rx="3" fill="#facc15"/><rect x="108" y="218" width="38" height="14" rx="3" fill="#facc15"/><rect x="155" y="34" width="38" height="58" rx="4" fill="#6aaeff"/><rect x="155" y="96" width="38" height="14" rx="3" fill="#facc15"/><rect x="155" y="218" width="38" height="14" rx="3" fill="#facc15"/><rect x="202" y="34" width="38" height="58" rx="4" fill="#6aaeff"/><rect x="202" y="96" width="38" height="14" rx="3" fill="#facc15"/><rect x="202" y="218" width="38" height="14" rx="3" fill="#facc15"/><rect x="249" y="34" width="38" height="58" rx="4" fill="#6aaeff"/><rect x="249" y="96" width="38" height="14" rx="3" fill="#facc15"/><rect x="249" y="218" width="38" height="14" rx="3" fill="#facc15"/><rect x="296" y="34" width="38" height="58" rx="4" fill="#6aaeff"/><rect x="296" y="96" width="38" height="14" rx="3" fill="#facc15"/><rect x="296" y="218" width="38" height="14" rx="3" fill="#facc15"/><rect x="343" y="34" width="38" height="58" rx="4" fill="#6aaeff"/><rect x="343" y="96" width="38" height="14" rx="3" fill="#facc15"/><rect x="343" y="218" width="38" height="14" rx="3" fill="#facc15"/><rect x="14" y="156" width="38" height="58" rx="4" fill="#6aaeff"/><text x="64" y="178" fill="#6aaeff" font-size="15" text-anchor="start" font-weight="700">descrição: gravada uma vez</text><text x="64" y="202" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">disponível: todo dia</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.2s" begin="0s" repeatCount="indefinite" path="M33 116H362"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.2s" begin="-1.6s" repeatCount="indefinite" path="M33 238H362"/></circle><text x="200" y="262" fill="#a9b7c6" font-size="15" text-anchor="middle">oito dias, da esquerda para a direita</text></svg>
```

Os números são inventados e não contam compressão. O carro alugado tem 1.600 bytes de descrição que quase nunca mudam e uma disponibilidade que muda todo dia. Juntos, gravam 29 vezes mais. É a resposta da terceira aposta. Na ficha de cadastro, os dois grupos mudam sempre na mesma visita ao balcão. Ali, dividir grava **mais** e ainda acrescenta uma junção.

A regra "separe por ritmo" sai da fórmula com uma ressalva: o que decide é $\gamma$, quantas vezes os grupos mudam juntos. Conte isso em um mês de dados antes de desenhar o quarto satélite.

# linhas
## Linha 2: o hub guarda códigos, e o mundo não respeita os códigos
A consulta começa pelo hub, "quem existe". O que garante que um código é uma pessoa? Nada no modelo.

Bojičić e colegas contam dois casos da Sérvia. O fundo público de pensões tinha dois sistemas, em duas cidades, mantidos quase sem conversa. A mesma pessoa recebeu dois números, ambos válidos. E, em alguns casos, um mesmo número foi dado a mais de uma pessoa [@bojicic2017, p. 174]. No primeiro caso, o hub tem duas linhas para uma pessoa. No segundo, uma linha para duas. O segundo é pior: as histórias se misturam no satélite, e nenhuma consulta as separa depois.

O que fazer com cada defeito está em [aula:vault2]. A decisão de que dois códigos são a mesma pessoa pertence a [aula:mestreerp]. Aqui fica o teste que vem antes de criar o hub: **peça vinte códigos ao acaso a duas fontes e descubra, com quem atende, se são as mesmas vinte coisas.** É uma tarde de trabalho. O hub errado custa refazer todos os satélites pendurados nele.

## O link esquece quantos podiam ser
A parte curta apresenta como vantagem que o link aceite dois titulares sem mudar. Bojičić e colegas mostram o outro lado da mesma moeda [@bojicic2017, p. 169-170].

::: teorema A cardinalidade não sobrevive
Existem dois sistemas de origem com regras diferentes que produzem exatamente o mesmo vault. Portanto, nenhuma consulta ao vault descobre a regra.
:::
::: demonstracao
O sistema A proíbe um segundo titular na mesma apólice. O sistema B permite. Tome um dia em que, nos dois, cada apólice tem um titular, e os dados são iguais. A carga lê dados, e não regras. Ela grava os mesmos hubs, os mesmos links e os mesmos satélites. Uma consulta é função do que está gravado, então responde igual nos dois casos.
:::

É a resposta da segunda aposta. Os autores tiram daí uma conclusão forte: não dá para voltar do vault ao modelo de origem, porque ele é semanticamente mais pobre [@bojicic2017, p. 170]. Os **dados** voltam. As **regras**, não.

A flexibilidade e a perda são a mesma propriedade. O link não quebra quando a regra muda porque ele nunca soube da regra. Se ela importa para alguém, precisa morar em outro lugar: escrita ao lado do link, com data e dono, e testada a cada carga. O teste está nos exercícios.

```svg alt="Duas origens com regras diferentes, uma aceita um titular e a outra vários, entregam os mesmos pares ao mesmo link" legenda="Os dados que chegam são iguais. Olhando só o link, não dá para saber de qual das duas regras eles vieram."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><rect x="10" y="30" width="150" height="50" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="85.0" y="60.5" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">no máximo um</text><rect x="10" y="150" width="150" height="50" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="85.0" y="180.5" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">vários aceitos</text><text x="85" y="20" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">origem A</text><text x="85" y="140" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">origem B</text><path d="M160 55L246 105M160 175L246 125" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><rect x="248" y="76" width="142" height="80" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="319" y="102" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">link</text><text x="319" y="124" fill="#e6edf3" font-size="15" text-anchor="middle">CL1, a7</text><text x="319" y="145" fill="#e6edf3" font-size="15" text-anchor="middle">CL2, a9</text><path d="M319 158V186" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 4"/><text x="319" y="206" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">qual era a regra?</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.2s" begin="0s" repeatCount="indefinite" path="M160 55L246 105"/></circle><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="2.2s" begin="-1.1s" repeatCount="indefinite" path="M160 175L246 125"/></circle></svg>
```

## Um vínculo sem papel conta errado
Um pedido tem um endereço de cobrança e um de entrega. Um só link liga pedido e endereço. Muitas vezes os dois são o mesmo lugar.

```sql rodar
CREATE TABLE link_endereco AS SELECT * FROM (VALUES
  ('P1', 'Rua A'), ('P2', 'Rua B'), ('P2', 'Rua C')) AS t(pedido, endereco);
CREATE TABLE link_por_papel AS SELECT * FROM (VALUES
  ('P1', 'cobrança', 'Rua A'), ('P1', 'entrega', 'Rua A'),
  ('P2', 'cobrança', 'Rua B'), ('P2', 'entrega', 'Rua C'))
  AS t(pedido, papel, endereco);

SELECT 'sem papel' AS modelo, pedido, count(*) AS linhas
FROM link_endereco GROUP BY pedido
UNION ALL
SELECT 'com papel', pedido, count(*)
FROM link_por_papel GROUP BY pedido
ORDER BY ALL;
```

No link sem papel, o pedido P1 tem uma linha e o P2, duas. O link é um conjunto, e o mesmo par não entra duas vezes. Quem olha P2 não sabe qual rua recebe a conta. Giebler e colegas encontraram esse caso em finanças, notaram que a referência do método não o cobria e preferiram um link para cada papel [@giebler2019, p. 8].

A tabela com a coluna `papel`, aqui, é uma forma compacta de mostrar os dois links juntos. A lição é a de [aula:grao]: antes de criar o link, complete a frase "uma linha é...". "Um pedido **cobrado** em um endereço" e "um pedido **entregue** em um endereço" são duas frases. E quando o fato liga três coisas ao mesmo tempo, o link tem três chaves, porque três pares não o reconstroem, como prova [aula:rel].

## O fim do vínculo só aparece se alguém procurar a ausência
CL1 deixou de ser titular da apólice a7. O sistema de origem não manda "acabou". Ele manda a lista de abril, e CL1 não está nela.

```sql rodar
CREATE TABLE lista AS SELECT * FROM (VALUES
  (DATE '2026-03-01', 'a7', 'CL1'), (DATE '2026-03-01', 'a7', 'CL2'),
  (DATE '2026-04-01', 'a7', 'CL2'), (DATE '2026-04-01', 'a9', 'CL1')
) AS t(carga, apolice, cliente);

CREATE TABLE link_titular AS
SELECT apolice, cliente, min(carga) AS carga
FROM lista GROUP BY ALL;

SELECT * FROM link_titular ORDER BY ALL;

WITH dias AS (SELECT DISTINCT carga FROM lista),
estado AS (
  SELECT d.carga, k.apolice, k.cliente, l.cliente IS NOT NULL AS ativo
  FROM dias AS d
  JOIN link_titular AS k ON k.carga <= d.carga
  LEFT JOIN lista AS l ON l.carga = d.carga
    AND l.apolice = k.apolice AND l.cliente = k.cliente)
SELECT apolice, cliente, carga, ativo
FROM estado
QUALIFY ativo IS DISTINCT FROM lag(ativo) OVER (
  PARTITION BY apolice, cliente ORDER BY carga)
ORDER BY ALL;
```

A primeira consulta mostra três vínculos, e dois deles são da a7. Quem contar titulares pelo link dirá que a apólice tem dois. A segunda constrói um **satélite do link**, com uma linha a cada vez que o vínculo aparece ou some: em 1º de abril, `false`. A dissertação de Robert Schiller, em Rostock, lista esse tipo de satélite entre os do método: serve para saber até quando um link esteve ativo [@schiller2016, p. 17].

O cálculo tem uma hipótese que precisa estar escrita: **cada lista vem completa**. Se a origem envia só as mudanças, a ausência não quer dizer nada. E se um arquivo chega cortado pela metade, metade dos vínculos "acaba" naquela noite. Compare o tamanho da lista com o da véspera antes de aceitar uma onda de fins.

## A linha 5 e o que "nada é alterado" deixa passar
A ideia da aula diz que nada é alterado. Vale saber que nem todo vault é assim. Schiller descreve o satélite com uma **data de fim da carga** e diz que ela é o único campo que pode ser alterado [@schiller2016, p. 16]. É o mesmo dado derivado de [aula:scd]: o fim de uma versão é o começo da seguinte. Calculado na consulta, com `lead()`, ele dispensa o `UPDATE`, e a tabela pode mesmo recusar alterações.

Se o seu vault grava a data de fim, a permissão de `UPDATE` existe, e a regra da parte curta não está em vigor. Restrinja a permissão àquela coluna ou passe a derivá-la.

## Duas fontes discordam, e isso é o modelo funcionando
O aplicativo diz que o telefone de Ana termina em 5555. A central diz 7777. Em uma dimensão, uma das duas ganha na carga, e a outra some. No vault, cada uma tem o seu satélite, e as duas ficam.

Alguém ainda precisa escolher, e a escolha é uma regra com dono: "vale a central, porque foi confirmado por voz; se tiver mais de um ano, vale o aplicativo". Ela mora na camada de negócio, é calculada, e pode mudar sem que uma linha da camada bruta se mexa. Quando mudar, dá para dizer quantos telefones o painel trocou por causa da **regra**, e quantos por causa do **dado**. Nenhum dos outros modelos responde a isso sem trabalho extra.

Quem decide de quem é a palavra final está em [aula:fonteverdade]. O vault adia a pergunta. Uma equipe que adia e nunca volta tem um depósito organizado.

# quebre
## Proibir `UPDATE` evita o acidente, e não a fraude
O conserto da parte curta tira da rotina de carga a permissão de alterar. Isso resolve o engano de quem quis poupar espaço. Falta dizer até onde vai.

Quem administra o banco continua podendo tudo. A data de carga é escrita por um programa da própria empresa. Giebler e colegas contam que a área de finanças valorizava o vault por permitir detectar adulteração de dados sensíveis [@giebler2019, p. 7]. A frase vale para adulteração **na fonte**: se um saldo muda no sistema de origem, o satélite mostra o antes e o depois. Contra alguém que altera o próprio vault, o modelo não oferece nada. Para isso existem registros encadeados com testemunha de fora, e [aula:controleevidencia] mostra como funcionam e onde falham.

Escreva a promessa do tamanho certo: "este histórico mostra o que as fontes nos enviaram, segundo o nosso relógio". É muito. Não é um cartório.

## A forma perfeita passa em todos os testes
Heli Helskyaho e colegas criaram 20 medidas para avaliar se um modelo segue as regras do Data Vault 2.0. Cada hub tem uma chave? Cada satélite tem ao menos duas colunas na chave? Cada link referencia dois hubs ou mais? Testaram cinco modelos da mesma base de quatro tabelas, um feito à mão e quatro gerados por um modelo de linguagem. A ordem de qualidade coincidiu com a de uma pessoa especialista [@helskyaho2024, p. 5 a 8 e 13].

Andreea Vines e colegas foram além e puseram quatro modelos de linguagem para gerar vaults, com 14 regras e duas penalidades. Todos os resultados ficaram de aceitável para cima [@vines2025, p. 9, 10 e 22].

Leia a lista de regras dos dois estudos procurando estas perguntas: o código escolhido identifica a coisa? "Titular" e "beneficiário" viraram o mesmo link? O CL2 do aplicativo é o CL2 da central? Nenhuma delas está lá. As regras conferem a **forma**. O próprio grupo de Vines declara que avaliou sobretudo a conformidade do esquema, com poucos conjuntos de dados, e que a revisão por pessoas continua essencial [@vines2025, p. 22].

A observação é desta aula, e não diminui os estudos: conferir a forma por máquina libera tempo para o que só gente confere. O perigo é tratar a nota como aprovação do modelo.

## Cinco vaults que parecem certos
| O que se vê | O que está errado | Como descobrir |
|---|---|---|
| Um hub por tabela da origem | as fontes não se encontram em lugar nenhum | conte hubs que recebem de uma fonte só |
| "Clientes" contados no hub | códigos que só passaram por aqui viram clientes | compare com quem tem contrato ativo |
| Link sem satélite de fim | vínculos eternos | peça os encerrados do mês passado |
| Um satélite com todas as fontes misturadas | a versão "mais recente" pula de uma fonte a outra | olhe a fonte de versões seguidas da mesma chave |
| Dado pessoal espalhado por vários satélites | ninguém consegue atender a um pedido de eliminação | escolha uma pessoa e liste onde ela aparece |

O último é o que custa mais tarde. Pôr dado pessoal em satélite próprio, como sugere a parte curta, ajuda a restringir e a apagar. O que fazer quando apagar contradiz "nada se apaga" está em [aula:medallion] e em [aula:titular].

## "O que a empresa sabia em 10 de março?"
A roda-gigante Mirante das Águas, as pessoas e os números desta cena são fictícios.

No sábado, 14 de março, a roda parou com 60 pessoas em cima. Foram três horas até a última descer. Ninguém se feriu. Na segunda, Nívea, da auditoria, fez a pergunta que está no título.

Graça cuida do vault. A consulta é a da aula, e a resposta veio em segundos: em 10 de março, às 2h14, chegou do sensor do eixo a leitura "temperatura acima do aviso". Com data, hora e fonte.

Nívea agradeceu e escreveu no rascunho: "a empresa sabia do defeito quatro dias antes".

Tobias, chefe da manutenção, leu a frase e ficou branco. Ele não sabia de nada. O diretor, Heitor, telefonou para Graça à noite. Não pediu nada escandaloso, na cabeça dele: "essa leitura só passou a valer para nós no dia 12, quando entrou no painel. Põe a data do painel nesse registro, senão vão crucificar o Tobias por uma coisa que ele nem viu".

### Todo mundo quer uma coisa justa
**Heitor** quer proteger um homem correto de uma frase injusta. Também tem algo que não disse: em janeiro, Tobias pediu verba para recalibrar os sensores, que avisavam demais, e Heitor deixou para o semestre seguinte.

**Nívea** tem prazo e uma prova com carimbo. Ela não quer culpado. Quer que a próxima parada não aconteça, e uma frase forte ajuda a conseguir dinheiro.

**Tobias** está com medo e com raiva, e não consegue falar de uma sem parecer que fala da outra.

**Graça** sabe que alterar a data destruiria o histórico para sempre, inclusive nas perguntas em que ele defenderia alguém. E percebe que a consulta certa, entregue sozinha, vai fazer um estrago. Ela também tem o que perder: o painel atrasa dois dias porque a carga da estrela é dela.

### A data de carga é de um sistema, e não de uma pessoa
"A empresa sabia" juntou quatro momentos em uma palavra.

```sql rodar
CREATE TABLE relogio AS SELECT * FROM (VALUES
  (1, 'sensor mediu', TIMESTAMP '2026-03-10 01:58'),
  (2, 'entrou no satélite', TIMESTAMP '2026-03-10 02:14'),
  (3, 'apareceu no painel', TIMESTAMP '2026-03-12 06:00'),
  (4, 'alguém abriu a tela', NULL)) AS t(ordem, momento, quando);

SELECT momento, quando, round(date_diff('minute',
  min(quando) OVER (), quando) / 60, 1) AS horas_depois
FROM relogio ORDER BY ordem;

CREATE TABLE aviso AS
SELECT i AS aviso, i = 41 AS houve_parada FROM range(1, 42) AS t(i);

SELECT count(*) AS avisos_iguais,
       count(*) FILTER (WHERE houve_parada) AS seguidos_de_parada,
       round(100.0 * avg(houve_parada::INTEGER), 1) AS por_cento
FROM aviso;
```

```svg alt="Quatro momentos: o sensor mediu e o satélite recebeu no dia 10; o painel mostrou no dia 12; não há registro de quando alguém viu" legenda="Cada linha é um relógio diferente. A palavra “sabia” juntava os quatro. A linha tracejada não quer dizer que ninguém viu: quer dizer que ninguém anota."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="24" y="30" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">sensor mediu</text><text x="384" y="30" fill="#e6edf3" font-size="15" text-anchor="end">10 mar, 1h58</text><path d="M28 48H376" stroke="#2b3644" stroke-width="3"/><path d="M28 48H28" stroke="#6aaeff" stroke-width="5"/><circle cx="28" cy="48" r="8" fill="#6aaeff"/><text x="24" y="88" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">entrou no satélite</text><text x="384" y="88" fill="#e6edf3" font-size="15" text-anchor="end">10 mar, 2h14</text><path d="M28 106H376" stroke="#2b3644" stroke-width="3"/><path d="M28 106H44" stroke="#34d399" stroke-width="5"/><circle cx="44" cy="106" r="8" fill="#34d399"/><text x="24" y="146" fill="#facc15" font-size="16" text-anchor="start" font-weight="700">apareceu no painel</text><text x="384" y="146" fill="#e6edf3" font-size="15" text-anchor="end">12 mar, 6h</text><path d="M28 164H376" stroke="#2b3644" stroke-width="3"/><path d="M28 164H300" stroke="#facc15" stroke-width="5"/><circle cx="300" cy="164" r="8" fill="#facc15"/><text x="24" y="204" fill="#fb8b8b" font-size="16" text-anchor="start" font-weight="700">alguém viu</text><text x="384" y="204" fill="#e6edf3" font-size="15" text-anchor="end">sem registro</text><path d="M28 222H376" stroke="#2b3644" stroke-width="3"/><path d="M28 222H376" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 7"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.5s" begin="0s" repeatCount="indefinite" path="M28 164H300"/></circle></svg>
```

O último momento está vazio, e isso não quer dizer que ninguém abriu. Quer dizer que ninguém registra. A segunda consulta traz o que faltava à frase de Nívea: nas quatro semanas anteriores, o mesmo sensor tinha dado 41 avisos iguais. Quarenta não deram em nada.

Isso não absolve ninguém. Um sensor que erra 40 vezes em 41 é um problema que alguém conhecia. É outro problema, com outro dono.

### Depois que acontece, o aviso parece ter gritado
Kim Kamin e Jeffrey Rachlinski deram a pessoas o mesmo caso: uma cidade deveria gastar para se proteger de uma enchente? Um grupo decidiu sem saber do futuro. Três quartos acharam a enchente improvável demais para justificar o gasto. Outro grupo recebeu o caso depois da enchente, em formato de julgamento. A maioria considerou negligente a mesma escolha. O procedimento que os autores testaram para reduzir o viés não fez diferença significativa [@kamin1995].

Aileen Oeberst e Ingke Goeckenjan repetiram a pergunta com quem faz isso por profissão. Juízes que conheciam o desfecho acharam o dano mais previsível, e isso os levou a afirmar negligência com mais frequência. As autoras lembram que a evidência com juízes era pouca e inconsistente [@oeberst2016].

E o tamanho? Uma metanálise de 95 estudos encontrou um efeito médio de 0,39 desvio padrão. Ele era menor em casos reais do que em perguntas de almanaque. E os estudos que tentaram reduzi-lo não obtiveram efeitos menores [@guilbault2004]. Lemos os três só no resumo.

A ponte até a roda-gigante é nossa. Os estudos não dizem que o aviso era fraco. Dizem que Nívea, sabendo da parada, é a pessoa menos indicada para julgar sozinha se ele era forte. Os 40 avisos anteriores são a forma de devolver a ela o que se via **antes**.

### O registro fica, e a resposta cresce
Graça disse não a Heitor, com a razão curta: "se eu mudar essa data hoje, na próxima vez em que o registro defender o Tobias, ninguém vai acreditar". E ofereceu outra coisa.

No dia seguinte, mandou a Nívea a tabela dos quatro momentos, a contagem dos 41 avisos e uma frase no topo: "o **sistema recebeu** a leitura em 10 de março; não há registro de quando uma **pessoa** a viu". Pôs também a linha que doía nela: o painel atrasa até 52 horas, e a carga é minha. Antes de enviar, avisou Tobias do que ia no texto, inclusive do pedido de janeiro, que ele mesmo autorizou citar.

O relatório saiu sem a palavra "sabia". A recomendação passou a ser dupla: recalibrar o sensor e registrar a leitura do aviso.

Não foi de graça. Heitor teve de explicar às sócias o pedido adiado, e passou semanas seco com Graça. A equipe de Tobias ganhou um botão de "vi o aviso", mais uma tarefa em turno curto. Ele aceitou com uma condição, que entrou no texto: o registro guarda o **turno**, e não o nome, e serve para medir o aviso, e não a pessoa. E a carga do painel passou a ser diária, o que custou a Graça duas noites por mês de plantão.

::: exercicio A frase que cabe na prova
Uma transportadora de vacinas descobre que um lote ficou acima da temperatura. A diretoria pergunta: "desde quando sabíamos?". No satélite, a leitura chegou na terça às 4h. A analista abriu o arquivo na quinta. Escreva a resposta em até seis linhas.
:::
::: solucao
Uma versão: "Recebemos a leitura na terça, às 4h, de forma automática. Ela foi aberta por uma pessoa na quinta, às 9h. Entre uma coisa e outra, nenhum aviso foi enviado, porque hoje o sistema não avisa. Na semana, houve outras 12 leituras acima do limite, e ainda não verifiquei quantas eram reais. As duas datas podem ser conferidas; mando a consulta. A decisão urgente é outra: o lote precisa ficar retido até a qualidade avaliar, e já pedi isso."

**Correção, de 0 a 5.** Separa receber e ver, com as duas horas (1). Diz a falha do processo sem nomear culpado (1). Traz os avisos semelhantes, ou diz que falta contá-los (1). Oferece a prova (1). Põe primeiro, ou ao menos inclui, a proteção de quem receberia a vacina (1). Perde dois pontos quem responde só "desde quinta": é a data mais confortável, e esconde a outra.
:::

**Um degrau acima.** Uma principal acrescenta a todo registro usado em auditoria uma linha de definição: "esta data é de quê?". E desconfia de resposta que chega em segundos para uma pergunta que contém a palavra "sabia". Quem dirige lê o pedido de janeiro. Um aviso que toca 41 vezes por mês foi, na prática, desligado por quem adiou a calibração, e não por quem deixou de olhar. Heitor quis corrigir a data porque era o único conserto que cabia em um telefonema.

::: limite Onde a evidência é fraca
O modelo é defendido sobretudo por quem o ensina e usa. O estudo de campo mais citado vem de uma só empresa [@giebler2019], e o teste de Nogueira e colegas usou um acervo pequeno, de algumas centenas de itens [@nogueira2018, p. 5 do manuscrito]. A comparação de Bojičić e colegas é conceitual, e serve de base para o modelo que eles próprios propõem. As demonstrações desta aula valem para o modelo como definido aqui, e não para toda variação dele.
:::

# agora
## Exercícios do básico ao de qualificação
::: exercicio Hub, link ou satélite?
Uma biblioteca de ferramentas empresta furadeiras e serras. Diga onde mora cada coisa: (a) o número de patrimônio da furadeira; (b) a cor da furadeira; (c) o empréstimo de uma ferramenta a uma pessoa; (d) a data prevista de devolução; (e) o fato de que cada ferramenta só pode estar com uma pessoa por vez.
:::
::: solucao
(a) Hub de ferramenta. (b) Satélite da ferramenta. (c) Depende da frase. Se a mesma pessoa pode pegar a mesma furadeira duas vezes, o par (pessoa, ferramenta) não distingue os empréstimos: ou o empréstimo tem número próprio e vira hub, ou o link leva também esse número. (d) Satélite do link, ou do hub de empréstimo. (e) Em nenhum dos três. É uma regra, e o vault a esquece. Ela vai para a definição escrita e para um teste.
:::

::: exercicio O que muda com a fonte nova?
Entra no vault a fonte "promoções", que traz códigos de pessoas que deixaram o contato em uma feira. Ela acrescenta linhas em `hub_pessoa` e cria `sat_contato`. Diga o que acontece com cada consulta: (a) contratos ativos por cidade, a partir do link de contrato; (b) total de pessoas no hub; (c) pessoas sem contrato; (d) última versão do endereço de cada pessoa, a partir do satélite de endereço.
:::
::: solucao
(a) e (d) não mudam: leem só links e satélites antigos. (b) cresce. (c) cresce, e é a mais perigosa. "Sem contrato" era uma lista de clientes perdidos, usada para campanha de volta. Agora inclui quem nunca foi cliente. A consulta usa uma ausência, e por isso o teorema não a protege.

O conserto de (c) é dizer quem é o universo: "pessoas que **já tiveram** contrato e não têm um ativo".
:::

::: exercicio Dividir ou não?
Um satélite de imóvel tem uma descrição de 500 bytes, que muda uma vez por ano, e um preço de 10 bytes, que muda 12 vezes. Uma das mudanças de preço acontece junto com a da descrição. A chave gasta 40 bytes. Vale dividir? E se o corretor sempre reescrevesse a descrição ao mudar o preço?
:::
::: solucao
$\lambda_a b + \lambda_b a = 1 \cdot 10 + 12 \cdot 500 = 6.010$. Do outro lado, $\gamma(a + b + c) = 1 \cdot 550 = 550$. Vale: um satélite grava $12 \cdot 550 = 6.600$ bytes por ano, e dois gravam $540 + 12 \cdot 50 = 1.140$.

Se a descrição mudasse sempre junto, seriam 12 mudanças dos dois lados, todas juntas: $12 \cdot 10 + 12 \cdot 500 = 6.120$ contra $12 \cdot 550 = 6.600$. Não vale. Repare que os atributos são os mesmos. O que mudou foi o hábito de uma pessoa.
:::

::: exercicio Devolva a regra perdida
O sistema de origem garante um só titular ativo por apólice. Escreva o teste que acusa a apólice que quebra a regra, a partir de um satélite de vínculo com uma linha por mudança.
:::
::: solucao
```sql rodar
CREATE TABLE vinculo AS SELECT * FROM (VALUES
  ('a7', 'CL1', DATE '2026-03-01', true),
  ('a7', 'CL2', DATE '2026-03-01', true),
  ('a7', 'CL1', DATE '2026-04-01', false),
  ('a9', 'CL1', DATE '2026-04-01', true),
  ('a9', 'CL3', DATE '2026-05-01', true)
) AS t(apolice, cliente, carga, ativo);

WITH atual AS (
  SELECT * FROM vinculo
  QUALIFY row_number() OVER (
    PARTITION BY apolice, cliente ORDER BY carga DESC) = 1)
SELECT apolice, count(*) AS titulares,
       list(cliente ORDER BY cliente) AS quem
FROM atual WHERE ativo
GROUP BY apolice HAVING count(*) > 1;
```
A a7 teve dois titulares em março e hoje tem um, então não aparece. A a9 aparece. Antes de chamar de erro, pergunte se a regra mudou na origem em maio. Se mudou, o vault aguentou a mudança sem reclamar, e o teste foi quem contou a novidade.
:::

::: exercicio A resposta sobre o passado pode mudar?
Prove que, se o satélite só recebe linhas e toda linha nova tem instante de carga maior que os já gravados, a resposta "última versão até o instante $d$" nunca mais muda depois que uma carga posterior a $d$ foi gravada. Depois mostre duas situações reais em que ela muda.
:::
::: solucao
Seja $L_d$ o conjunto de linhas com carga até $d$. Depois de gravada uma linha com carga maior que $d$, toda linha futura terá carga maior ainda, portanto maior que $d$. Então $L_d$ não ganha linhas. Como nada é apagado nem alterado, também não perde. A resposta é função de $L_d$, e fica fixa. Os instantes são distintos, então a última versão é única.

**Muda** quando alguém recarrega um arquivo antigo com a data antiga, o que quebra a hipótese do instante crescente. E muda quando há empate: com a coluna do tipo data, duas versões do mesmo dia são ambas "a última", e o banco escolhe. Uma terceira: um pedido de eliminação de dado pessoal foi atendido. Essa é legítima, e o registro do processo precisa explicar por que a resposta de hoje difere da de ontem.
:::

::: exercicio Nível de qualificação: três clínicas veterinárias
Uma rede fictícia juntou três clínicas veterinárias. (1) Cada uma tem um código próprio de **animal**; duas usam o número do microchip quando existe, e 40% dos animais não têm chip. (2) Um animal pode ter vários responsáveis; no sistema da clínica B, o campo aceita um só, e a recepção escreve o segundo nas observações. (3) O conselho profissional pediu, no ano passado, o histórico de um tratamento "como constava na época". (4) O peso é medido a cada visita; a raça quase nunca muda. (5) Uma tutora pediu que apaguem os dados dela, e o animal continua em tratamento com a outra responsável. (6) Há duas pessoas na equipe de dados.

Desenhe hubs, links e satélites. Diga que regra se perde, o que não vai para o vault e o que você perguntaria antes.
:::
::: solucao
**Hub de animal.** O chip é boa chave onde existe, e falta em 40%. Usá-lo como única chave deixa 40% de fora. Uma resposta defensável: código da clínica junto com a clínica, e um link de equivalência "é o mesmo animal", com data e quem afirmou, preenchido pelo chip ou por uma pessoa. O preço é que, até alguém ligar, um animal tratado em duas clínicas são dois.

**Hub de pessoa e link de responsável**, com satélite de início e fim. A clínica B traz só um responsável, e o vault não mostra que falta o outro. Isso se escreve ao lado do link. Extrair o segundo nome das observações é hipótese, e vai para a camada de negócio, marcada como tal.

**Satélites.** Peso é medida de uma visita: pertence à visita, que merece hub ou link próprio, e não a um satélite do animal. Raça fica no satélite do animal, um por clínica, porque elas discordam.

**A tutora.** Os dados pessoais dela ficam em satélite separado, e o vínculo com o animal também a identifica. O histórico clínico é do animal e tem prazo próprio de guarda. O que apagar, manter ou anonimizar é decisão da pessoa responsável pela proteção de dados, com o jurídico. O desenho só precisa tornar a decisão executável.

**Regra perdida.** "Um responsável" na B, e qualquer limite que as outras tenham.

**Precisa mesmo de vault?** Três fontes, duas pessoas, um pedido de histórico em um ano. Arquivo bruto com data e uma dimensão com versões podem atender. Quem responde "não" com esse argumento está tão certo quanto quem desenha.

**Perguntaria antes.** Quem, em cada clínica, sabe dizer se dois cadastros são o mesmo animal? O pedido do conselho era do que o sistema recebeu ou do que a veterinária viu?

**Correção, de 0 a 10.** Trata o chip ausente e propõe equivalência com autoria (2). Põe fim no vínculo (1). Reconhece que peso não é atributo do animal (1). Separa o dado da tutora e manda a decisão a quem responde (2). Diz que regra se perdeu e onde a guarda (1). Questiona a necessidade do vault (2). Distingue receber de ver (1).
:::

## Uma pesquisa que cabe em três semanas
**Pergunta.** Quando alguém usa a data de carga para responder "quando soubemos?", que distância há entre a data do sistema e a de uma pessoa?

**Método.** Escolha um tipo de registro que alguém deveria olhar: reclamação, aviso, pedido devolvido. Para trinta casos recentes, anote três instantes: entrou no banco, apareceu na tela, uma pessoa agiu. O terceiro sai de uma mensagem, de um chamado ou de uma conversa.

**Dado.** Trinta trios, com a fonte de cada instante. Conte quantas vezes o terceiro não pôde ser achado: esse número já é um resultado.

**Ameaças.** Casos que viraram problema deixam mais rastro do que os outros, então sorteie, em vez de escolher os lembrados. Perguntar "quando você viu?" depois do desfecho convida a memória a se arrumar.

**Cuidado.** Combine antes que o estudo mede o caminho do aviso, e publique por tipo de registro, nunca por pessoa.

# lembrar
## O que é prova, o que foi observado e o que é escolha
| Afirmação | De que tipo é |
|---|---|
| Uma fonte nova não altera consultas que leem só links e satélites antigos | provado nesta aula |
| Consultas ao hub podem crescer, e as que usam ausência podem mudar de sentido | provado, e mostrado em um exemplo |
| Regras de cardinalidade da origem não se recuperam | provado aqui; a perda já era apontada por Bojičić e colegas [@bojicic2017] |
| Dividir por ritmo compensa quando os grupos raramente mudam juntos | provado, sem contar compressão |
| O método não cobria papéis, códigos ambíguos nem regras de fronteira | observado em uma empresa [@giebler2019] |
| Quem conhece o desfecho acha o risco mais previsível | medido muitas vezes, com efeito médio modesto [@guilbault2004] |
| Qual fonte tem a palavra final | escolha, e precisa de dono |

**Até onde lemos.** Das 9 obras desta aula, três foram lidas só no resumo: as de Kamin e Rachlinski, Oeberst e Goeckenjan, e Guilbault e colegas. O livro de referência do método é pago e não foi lido; o que dizemos das regras dele vem de quem as descreve em artigo ou dissertação aberta.

::: debate Guardar tudo é prudência ou adiamento?
**Prudência.** Quem descarta antes de gravar decide por quem ainda não perguntou. A versão única dos fatos deixa refazer a escolha quando a regra muda [@bojicic2017, p. 172].

**Adiamento.** Guardar três telefones não informa qual ligar. A camada que decide é opcional no método [@giebler2019, p. 4], e o que é opcional costuma esperar. Enquanto isso, cada painel escolhe do seu jeito, e a contradição volta para a mão de quem consulta.

**O que decidiria.** Pergunte, para cada par de fontes que discorda, quem escolhe e onde a escolha está escrita. Se a resposta existe, o vault é memória. Se não existe, é uma fila.
:::

## Perguntas em aberto
::: aberto Medir se a chave está certa
As medidas de qualidade publicadas para o Data Vault conferem a forma [@helskyaho2024; @vines2025]. Falta uma que diga se o hub representa a coisa certa. **Como investigar:** sortear cem códigos presentes em duas fontes, pedir a duas pessoas do negócio que digam se são o mesmo objeto e comparar com o que o hub afirma. **Ameaça:** quem julga pode usar o próprio código como pista. **Mudaria a conclusão:** se a nota de forma e o acerto da chave andarem juntos, a nota serve de triagem.
:::

::: aberto Guardar a regra junto com o dado
Se a cardinalidade se perde, o que mais se perde, e quanto custa guardar? Bojičić e colegas propõem outro modelo para reduzir a perda [@bojicic2017]. **Como investigar:** gravar a cada carga o esquema da origem como mais uma fonte e verificar, em um ano, quantas mudanças de regra ele teria revelado antes de um teste falhar. **Ameaça:** muitas regras moram na tela, e não no esquema.
:::

::: aberto Uma resposta de auditoria que não engane
Não encontramos, nesta busca, um estudo que compare como pessoas julgam um caso quando recebem só a data de carga e quando recebem os quatro momentos e a contagem de avisos. **Como investigar:** o mesmo caso em duas versões, com leitores sorteados. **Ameaça:** as tentativas de reduzir o viés de retrospecto têm falhado [@guilbault2004], e o resultado pode ser nulo. Seria útil saber.
:::

## Para a segunda-feira
Abra uma tabela com histórico e escolha a coluna de data mais usada. Complete a frase: "esta é a data em que ____ ____". Quem fez o quê? O sensor, a carga, o painel ou uma pessoa?

Depois escolha um vínculo e pergunte: se ele acabou ontem, em que lugar isso aparece?

O próximo passo é [aula:vault2], com a chave calculada, a carga repetível e a consulta em uma data. Para decidir se o seu caso pede tudo isto, vá a [aula:quandovault].
