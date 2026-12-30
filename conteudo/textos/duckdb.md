# ideia
## Um canto do mapa que estava vazio
A primeira passada disse que o DuckDB roda dentro do seu programa. Vale separar as duas palavras que o definem, porque elas respondem a perguntas diferentes.

- **Embutido** diz *onde* o banco roda: é uma biblioteca carregada pelo programa, no mesmo processo. Não há servidor para instalar, ligar ou proteger, e nada passa pela rede.
- **Analítico** diz *para que* ele foi feito: ler muitas linhas de poucas colunas e resumir. A aula [aula:oltp] trata dessa diferença de carga.

Cada metade já existia. O SQLite é embutido e foi feito para operar: gravar e buscar poucas linhas por vez. Os warehouses são analíticos e rodam em servidor. Raasveldt e Mühleisen desenharam esse mapa em 2019 e mostraram que faltava uma casa [@raasveldt2019, p. 1].

```svg alt="Quadro de quatro casas. Dentro do programa: SQLite para operar e DuckDB, em destaque, para analisar. Em servidor à parte: PostgreSQL para operar e um warehouse para analisar" legenda="As linhas dizem onde o banco roda; as colunas, para que carga ele foi feito. A casa em amarelo é a que faltava em 2019."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="160" y="26" fill="#a9b7c6" font-size="16" text-anchor="middle">operar</text><text x="315" y="26" fill="#a9b7c6" font-size="16" text-anchor="middle">analisar</text><text x="8" y="92" fill="#a9b7c6" font-size="15" text-anchor="start">dentro do</text><text x="8" y="110" fill="#a9b7c6" font-size="15" text-anchor="start">programa</text><text x="8" y="192" fill="#a9b7c6" font-size="15" text-anchor="start">servidor</text><text x="8" y="210" fill="#a9b7c6" font-size="15" text-anchor="start">à parte</text><rect x="88" y="42" width="146" height="92" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="242" y="42" width="150" height="92" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3.5"/><rect x="88" y="144" width="146" height="92" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="242" y="144" width="150" height="92" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="161" y="94" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">SQLite</text><text x="317" y="94" fill="#facc15" font-size="19" text-anchor="middle" font-weight="700">DuckDB</text><text x="161" y="196" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">PostgreSQL</text><text x="317" y="186" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">warehouse</text><text x="317" y="206" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">de servidor</text></svg>
```

::: definicao Banco analítico embutido
Sistema que (1) executa no processo do programa que o usa, sem servidor; (2) oferece SQL com transações; e (3) tem armazenamento e execução organizados por coluna e por lote, para consultas que percorrem muitas linhas.
:::

A definição é desta aula. Ela resume os quatro requisitos dos autores: eficiência em análise sem abandonar as gravações; troca rápida de tabelas com o programa; estabilidade; e facilidade de levar para qualquer ambiente [@raasveldt2019, p. 2].

O terceiro requisito merece uma pausa. Um servidor que falha derruba o servidor. Um banco embutido que falha derruba **o seu programa**. Por isso os autores proíbem ao DuckDB coisas comuns em outros sistemas, como encerrar o processo ou mudar a pasta de trabalho [@raasveldt2019, p. 2].

### De onde veio
O DuckDB nasceu em um instituto público de pesquisa, o CWI, em Amsterdã. O mesmo grupo havia adaptado um banco de servidor, o MonetDB, para rodar embutido. A adaptação teve milhares de usuários e mostrou os limites de reaproveitar um sistema que supunha ser dono da máquina [@raasveldt2019, p. 1 e 2]. A tese de doutorado de Mark Raasveldt conta o caminho inteiro. Ela compara três formas de ligar análise e banco: conexão com servidor, código dentro do banco e banco dentro do programa. O DuckDB é o capítulo final [@raasveldt2020tese].

Os autores são francos sobre a novidade: nenhum componente é revolucionário por si; o mérito está em combinar métodos conhecidos para um uso que ninguém atendia [@raasveldt2019, p. 2].

### O problema que motivou tudo
Por que cientistas de dados evitavam bancos? O diagnóstico do grupo é que eles recriavam um banco aos pedaços: arquivos avulsos em pastas, scripts que os ligam, nenhuma transação, tudo carregado na memória [@raasveldt2020cidr, p. 1].

Uma causa foi medida. Em 2017, os mesmos autores pediram a oito configurações de bancos uma tabela inteira, com cliente e servidor na mesma máquina. Enviar o CSV equivalente por um canal simples levou 10,25 segundos. Os bancos levaram de 101 a 686 segundos, quase todo o tempo gasto em converter e transferir o resultado [@raasveldt2017, p. 1024, tabela 1]. O gargalo não era a consulta. Era a porta de saída. Um banco no mesmo processo não precisa dela.

## Três ideias que chegam juntas e não são a mesma
Quem conhece o DuckDB pela consulta a um arquivo costuma juntar três coisas em uma.

| Ideia | O que diz | Existe sem as outras? |
|---|---|---|
| Motor embutido | o banco é uma biblioteca | sim: o SQLite |
| Consulta no lugar (*in situ*) | o arquivo é lido onde está, sem carga prévia | sim: tabelas externas em bancos de servidor |
| Formato aberto | muitos programas leem o mesmo arquivo | sim: um Parquet lido pelo pandas |

A segunda ideia é mais velha que o DuckDB. Em 2011, Idreos e colegas partiram de queixas de cientistas: por que esperar horas de carga para descobrir se o dado interessa? [@idreos2011, p. 58]. Eles notaram que Oracle e MySQL já liam arquivos externos, mas reinterpretavam o texto a cada consulta e não ofereciam índices nem outras otimizações sobre eles [@idreos2011, p. 57]. A proposta deles era um sistema que carregasse sozinho só as partes consultadas.

O DuckDB seguiu um caminho mais modesto. Ele lê o arquivo de novo a cada consulta e deixa com você a decisão de guardar. Essa decisão tem uma conta, que faremos em "Rode e observe".

## Ler um CSV é desfazer uma escrita que ninguém documentou
O CSV parece um formato. A norma mais citada, a RFC 4180, abre dizendo outra coisa: ela é informativa, não define um padrão da internet, e registra que não existe especificação formal, o que abre espaço para muitas interpretações [@rfc4180, seção 2].

Van den Burg, Nazábal e Sutton deram ao problema uma forma matemática. Alguém tinha uma tabela $T$. Uma função $g$ transformou cada valor em texto. Outra função, $f_\theta$, juntou os textos em um arquivo $x$, usando um **dialeto** $\theta$: o separador, o caractere de aspas e o de escape. Ler é voltar:

$$ T = h^{-1}\bigl(g^{-1}(f_\theta^{-1}(x))\bigr) $$

O $h^{-1}$ da ponta localiza a tabela dentro do arquivo: tira título, comentário e linha de total [@burg2019, p. 6 e 7 da versão aberta].

::: definicao Leitura de CSV como problema inverso
Dado só o arquivo $x$, achar o dialeto $\theta$, os tipos $g^{-1}$ e a região da tabela $h^{-1}$ que o produziram.
:::

O problema é inverso porque a resposta não está no arquivo. Duas tabelas diferentes podem gerar o mesmo texto: `0042` foi um código ou um número? `03/04/2026` é março ou abril? Nenhum leitor, por melhor que seja, recupera uma informação que a escrita apagou. O que ele faz é apostar bem. O Parquet não tem esse problema porque a escrita guarda $\theta$ e $g$ dentro do arquivo. A aula [aula:colunar] abre esse formato por dentro.

## Vizinhos com que o DuckDB é confundido
| Vizinho | Em que se parece | Em que difere |
|---|---|---|
| SQLite | embutido, um arquivo só | feito para transações curtas, guarda por linha |
| pandas | analisa no mesmo processo | trabalha passo a passo, com a tabela na memória: [aula:pandas] |
| PostgreSQL | mesmo estilo de SQL | servidor, muitas pessoas gravando ao mesmo tempo |
| Warehouse na nuvem | carga analítica, SQL | serviço com contas, permissões e escala separada |

Um aviso sobre a palavra "servidor". Por anos, "DuckDB não tem servidor" foi uma frase sem ressalva. Hoje existe uma extensão, a Quack, que põe um processo DuckDB atrás de um protocolo de rede [@duckconcorrencia]. O uso desta aula continua sendo o embutido. Quando você ler uma comparação, confira de que modo e de que versão ela fala.

# imagine
## A lupa acerta a leveza e esconde quatro coisas
A cena acerta o principal: o arquivo não se muda, e a resposta vem sem montar um depósito. Ela engana em quatro pontos.

**A lupa olha tudo de novo.** Você se lembra das notas que já leu. O motor, em princípio, não: a consulta seguinte relê e reinterpreta o CSV. Uma pergunta é barata; cem perguntas iguais pagam cem leituras.

**A lupa adivinha.** Antes de somar, alguém decidiu que `3.5` é número e que a primeira linha é título. Essa decisão usa uma amostra da caixa, e não a caixa inteira. A maior parte dos acidentes desta aula sai daí.

**A caixa pode mudar enquanto você olha.** Se outro programa regrava o arquivo no meio da consulta, nenhuma transação do DuckDB protege você: o arquivo não é dele. As aulas [aula:mvcc] e [aula:tabelaaberta] mostram dois modos de resolver isso.

**A mesa é uma só.** A lupa está na sua mão, na sua máquina. A tese que apresentou o DuckDB reconhece que o banco embutido divide um defeito com os arquivos soltos: não foi pensado para várias pessoas, em várias máquinas, trabalhando juntas. Nesse caso, ela recomenda o servidor [@raasveldt2020tese, p. 133].

# preveja
## O palpite do leitor segue regras que você pode prever
Antes de olhar uma linha de resultado, responda a cinco perguntas:
1. Qual é o separador, e ele aparece dentro de algum valor?
2. A primeira linha é título? O que na linha diz isso?
3. Que colunas parecem número e não são?
4. Que datas têm dia menor que 13?
5. O que foi escrito quando faltava valor?

::: experimento Um arquivo comum no Brasil
O separador é ponto e vírgula, e o decimal usa vírgula. Preveja o tipo de cada coluna e a data da primeira linha.
```sql rodar
COPY (SELECT unnest(['cep;preco;dia',
                     '01310100;1,50;03/04/2026',
                     '69005070;12,00;05/04/2026']) AS linha)
  TO 'entrega.csv' (HEADER false, QUOTE '', DELIM '\t');

SELECT cep, preco, dia FROM 'entrega.csv';
SELECT typeof(cep) AS tipo_cep, typeof(preco) AS tipo_preco,
       typeof(dia) AS tipo_dia
FROM 'entrega.csv' LIMIT 1;

SELECT typeof(preco) AS tipo, sum(preco) AS total
FROM read_csv('entrega.csv', decimal_separator = ',')
GROUP BY tipo;
```
:::

O leitor acertou o separador e fez três escolhas que merecem conferência.

- **O CEP virou texto.** Um dos valores começa com zero, e o zero à esquerda se perderia em um número. A escolha é boa.
- **O preço virou texto.** `1,50` não é número para quem espera ponto. `decimal_separator` resolve. Uma soma direta daria o erro da parte "Quebre de propósito".
- **A data virou 3 de abril.** O arquivo não diz se `03/04` é 3 de abril ou 4 de março. A documentação publica a lista de preferência: na dúvida, dia antes de mês [@duckdeteccao]. Para um arquivo brasileiro, deu certo. Para um dos Estados Unidos, daria uma data errada, válida e sem aviso.

O caso da data mostra um padrão útil: um único dia maior que 12 na coluna desfaria a dúvida. Um arquivo só com os dez primeiros dias do mês nunca a desfaz.

## Dois arquivos que enganam sem erro nenhum
::: experimento Título, total e falta de cabeçalho
O primeiro arquivo tem duas linhas de título e uma linha de total. O segundo não tem cabeçalho. Preveja a soma dos quilos e quantas pessoas aparecem.
```sql rodar
COPY (SELECT unnest(['Vendas da feira', 'Gerado em 02/01/2026',
                     '', 'loja,quilos', 'Norte,5', 'Sul,7',
                     'Total,12']) AS linha)
  TO 'relatorio.csv' (HEADER false, QUOTE '', DELIM '\t');
COPY (SELECT unnest(['Ana,Recife', 'Rui,Santos',
                     'Lia,Manaus']) AS linha)
  TO 'pessoas.csv' (HEADER false, QUOTE '', DELIM '\t');

SELECT sum(quilos) AS quilos FROM 'relatorio.csv';
SELECT * FROM 'pessoas.csv';
```
:::

A soma deu 24, o dobro da verdade. O leitor pulou o título sozinho, o que é um bom serviço, e tratou `Total` como mais uma loja. No segundo arquivo, Ana virou nome de coluna. A documentação avisa: se todas as colunas são texto, não há como distinguir o cabeçalho, e o sistema supõe que ele existe [@duckdeteccao].

Nenhum dos dois casos gerou mensagem. A defesa é a mesma: declarar `header = false` ou os nomes das colunas, e conferir a contagem de linhas contra um número que veio de fora do arquivo.

## O que se sabe sobre a frequência disso
Três levantamentos dão uma ordem de grandeza.

| Estudo | Material | Achado |
|---|---|---|
| Döhmen, dissertação de mestrado | 14.844 arquivos do portal de dados do Reino Unido | um leitor que segue a RFC à risca falhou em cerca de um quarto [@doehmen2016, p. 77] |
| Van den Burg e colegas | mais de 18 mil arquivos do GitHub e do mesmo portal | 39 dialetos diferentes [@burg2019, p. 2 da versão aberta] |
| Vitagliano e colegas | 3.712 arquivos públicos | um em cada quatro não separa com vírgula [@vitagliano2023, p. 1872] |

São arquivos públicos, a maioria em inglês. No Brasil, uma dissertação da Universidade Federal de Campina Grande avaliou portais de universidades federais e encontrou o CSV como formato predominante [@pereira2023, resumo]. Ela classificou o formato, e não a qualidade de cada arquivo. Não encontramos nesta busca um levantamento brasileiro de dialetos, de vírgula decimal ou de codificação. Se a sua organização tem mil arquivos em uma pasta, você pode fazer o primeiro; a parte "Agora é com você" traz o roteiro.

Também não encontramos um estudo que peça a pessoas que prevejam o tipo que o leitor escolherá. O que há são falhas de programas, e não de intuição.

# rodar
## Quantas consultas pagam a conversão
A consulta da aula leu o CSV e depois o converteu. Valeu a pena? Depende de quantas vezes você vai perguntar.

Chame de $L$ o custo de ler e interpretar o CSV inteiro, de $C$ o custo de gravar o Parquet e de $p$ o custo de uma consulta no Parquet. Para $n$ consultas:

$$ \text{CSV}: \; nL \qquad\qquad \text{converter}: \; L + C + np $$

A conversão também precisa ler o CSV uma vez, e por isso o $L$ aparece dos dois lados. Converter compensa quando

$$ n > \frac{L + C}{L - p} $$

Se $p$ e $C$ forem pequenos perto de $L$, o limite fica pouco acima de 1: já na segunda consulta a conversão se paga. Se a consulta usa todas as colunas e quase todas as linhas, $p$ se aproxima de $L$, e o limite cresce.

::: experimento Quanto cada consulta precisa ler
Contar segundos dá um número diferente em cada máquina. Contar bytes, não. São 400 mil linhas inventadas e quatro colunas; a consulta usa duas.
```sql rodar
SET threads = 1;
COPY (SELECT i AS id, i % 7 AS loja,
             (i * 7919) % 100003 AS valor,
             'nota ' || (i * 31 % 9973) AS obs
      FROM range(400000) AS r(i)) TO 'v.csv';
COPY (SELECT * FROM 'v.csv') TO 'v.parquet';

SELECT round(size / 1e6, 1) AS csv_mb FROM read_blob('v.csv');
SELECT round(sum(total_compressed_size) / 1e6, 1) AS parquet_mb,
       round(sum(total_compressed_size)
             FILTER (WHERE path_in_schema IN ('loja', 'valor'))
             / 1e6, 1) AS duas_colunas_mb
FROM parquet_metadata('v.parquet');

SELECT count(*) AS diferentes FROM (
  SELECT loja, sum(valor) FROM 'v.csv' GROUP BY loja
  EXCEPT
  SELECT loja, sum(valor) FROM 'v.parquet' GROUP BY loja);
```
:::

O CSV tem 9,8 MB, e toda consulta percorre os 9,8. O Parquet tem 4,5 MB, e a consulta precisa de 1,9. As respostas são iguais: zero linhas diferentes. Esse teste de igualdade é parte da conversão, e não um luxo.

O volume lido é só uma parcela do custo. Falta interpretar: achar cada vírgula e transformar `50234` em número. Mühlbauer e colegas argumentam que, com memória e rede rápidas, o gargalo da carga de CSV deixa de ser o disco e passa a ser esse trabalho do processador [@muehlbauer2013, p. 1702].

### E carregar em uma tabela?
Há um terceiro caminho: `CREATE TABLE t AS SELECT * FROM 'v.parquet'`. A documentação mediu as consultas de um teste conhecido, o TPC-H, com cerca de 30 GB. No Parquet, elas foram de 1,1 a 4,1 vezes mais lentas que no formato próprio do DuckDB, com mediana de 2,8 [@duckformatos]. O motivo apontado é que o formato próprio guarda estatísticas que ajudam a escolher a ordem das junções. É uma medida do próprio fabricante, em uma carga só; use-a como indício.

| Situação | Caminho |
|---|---|
| uma pergunta e acabou | consulte o arquivo |
| muitas perguntas, muitos programas leitores | converta em Parquet |
| muitas junções, um programa só | carregue em tabela |

## Por que o motor trabalha em lotes de 2.048
O `sum(quilos)` da aula parece um laço que soma um número por vez. O modo clássico de construir bancos fazia quase isso: cada operador pedia ao anterior *uma linha*. O problema é o que cerca a soma. Uma chamada de função custa dezenas de ciclos do processador; somar dois números custa menos de um punhado.

Boncz, Zukowski e Nes mediram o desperdício em 2005. Na mesma máquina e na mesma consulta, o MySQL da época levou 26,6 segundos, um programa escrito à mão levou 0,22, e o motor que eles propunham, 0,50 [@boncz2005, p. 4, tabela 1].

A proposta deles, que o DuckDB adota, é passar **vetores**: pedaços pequenos de uma coluna.

```svg alt="Três faixas: doze quadradinhos soltos, três blocos médios e um bloco único comprido" legenda="Cada retângulo é uma chamada de função. O vetor paga poucas chamadas e ainda cabe na memória rápida do processador."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="14" y="32" fill="#fb8b8b" font-size="17" text-anchor="start" font-weight="700">Uma linha</text><text x="386" y="32" fill="#a9b7c6" font-size="15" text-anchor="end">muita conversa</text><rect x="14" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="45" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="76" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="107" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="138" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="169" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="200" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="231" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="262" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="293" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="324" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="355" y="46" width="20" height="24" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="14" y="88" fill="#e6edf3" font-size="15" text-anchor="start">uma chamada para cada valor</text><text x="14" y="120" fill="#34d399" font-size="17" text-anchor="start" font-weight="700">Um vetor</text><text x="386" y="120" fill="#a9b7c6" font-size="15" text-anchor="end">cabe no cache</text><rect x="14" y="134" width="112" height="24" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="140" y="134" width="112" height="24" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="266" y="134" width="112" height="24" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="14" y="176" fill="#e6edf3" font-size="15" text-anchor="start">uma chamada para 2.048 valores</text><text x="14" y="208" fill="#6aaeff" font-size="17" text-anchor="start" font-weight="700">A coluna inteira</text><text x="386" y="208" fill="#a9b7c6" font-size="15" text-anchor="end">pouca conversa</text><rect x="14" y="222" width="372" height="24" rx="4" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="14" y="264" fill="#e6edf3" font-size="15" text-anchor="start">uma chamada, e o resultado vai para a RAM</text></svg>
```

Um modelo simples explica o formato da curva. Seja $o$ o custo fixo de uma chamada, $u$ o trabalho útil por valor, $v$ o tamanho do lote e $m(v)$ a multa por buscar dados fora do cache, a memória pequena e rápida do processador:

$$ c(v) = \frac{o}{v} + u + m(v), \qquad m(v) = 0 \text{ enquanto o lote cabe no cache} $$

O primeiro termo cai com $v$. O último aparece quando $v$ passa do cache. O ótimo fica no meio, e é um vale largo.

::: experimento O vale do lote
Os custos são inventados: 20 ciclos por chamada, 2 por valor e uma multa de 6 fora do cache. O que interessa é o formato.
```python rodar
def custo(n, v, fixo=20, util=2, cache=8192, multa=6):
    chamadas = -(-n // v)
    por_valor = util + (multa if v > cache else 0)
    return (chamadas * fixo + n * por_valor) / n


n = 1_048_576
for v in (1, 16, 128, 1024, 2048, 8192, 65536, n):
    print(f"lote {v:>8}: {custo(n, v):6.2f} ciclos por valor")
```
:::

O modelo reproduz a forma do que foi medido. Na consulta 1 do TPC-H, qualquer vetor entre 128 e 8 mil valores funcionou bem, com o melhor perto de mil; acima disso, os dados deixaram de caber no cache e o tempo voltou a subir [@boncz2005, p. 11]. A tese de Żukowski desenvolve a análise e enuncia a regra dos dois lados: vetores tão grandes quanto possível para diluir as chamadas, e pequenos o bastante para caber no cache [@zukowski2009, p. 74]. O DuckDB usa 2.048 valores por padrão [@duckvetor]; em 2019, usava 1.024 [@raasveldt2019, p. 3].

::: debate Vetores ou código gerado?
Há outro modo de fugir da linha por vez: gerar, para cada consulta, um programa sob medida e compilá-lo. Kersten e colegas construíram os dois modos no mesmo sistema de teste, com os mesmos algoritmos. O resultado os surpreendeu: em análise, o desempenho é parecido. O código compilado ganha em contas pesadas; o vetorizado ganha quando o tempo é esperar a memória, como em junções grandes [@kersten2018, p. 2220]. O DuckDB escolheu vetores por outra razão: um compilador embutido seria uma dependência enorme para uma biblioteca que precisa rodar em qualquer lugar [@raasveldt2019, p. 3]. A decisão foi de portabilidade, e não de velocidade.
:::

## Usar todos os núcleos sem combinar antes
O `GROUP BY` da aula roda em um instante com três linhas. Com cem milhões, o DuckDB divide o trabalho entre os núcleos. A ideia vem de Leis e colegas: em vez de repartir a tabela em partes iguais no início, os trabalhadores pegam **porções** pequenas de uma fila e voltam para buscar mais [@leis2014, p. 744]. Quem recebe uma porção difícil pega menos porções, e ninguém fica esperando. Eles acharam bom equilíbrio com cerca de 100 mil linhas por porção [@leis2014, p. 746].

No DuckDB, a porção é o **grupo de linhas**, de 122.880 por padrão, e a consequência é prática: para ocupar $k$ núcleos, a consulta precisa ler ao menos $k$ grupos [@duckajuste]. Um Parquet com um grupo só, por maior que seja, é lido por um núcleo só [@duckformatos]. Uma tabela de 50 mil linhas não fica mais rápida com 16 núcleos.

# linhas
## Linha 2: escolher o separador é dar nota a cada palpite
O arquivo no lugar da tabela dispara três decisões, nesta ordem: dialeto, tipos e cabeçalho [@duckdeteccao]. A primeira tem um método que você pode refazer à mão.

O DuckDB tenta ler a amostra com cada separador candidato (vírgula, barra vertical, ponto e vírgula e tabulação) e fica com o que dá o mesmo número de colunas em todas as linhas e, entre esses, com o que dá mais colunas [@duckdeteccao].

Van den Burg e colegas usam a mesma intuição com uma nota. Para um dialeto $\theta$, a leitura produz $K$ formatos de linha distintos. O formato $k$ tem $L_k$ células e aparece $N_k$ vezes. A nota de forma e a nota final são [@burg2019, p. 7 a 9 da versão aberta]:

$$ P(\theta) = \frac{1}{K} \sum_{k=1}^{K} N_k \, \frac{L_k - 1}{L_k}, \qquad Q(\theta) = P(\theta) \cdot T(\theta) $$

$T$ é a fração de células que parecem um tipo conhecido: número, data, vazio. Cada pedaço da fórmula pune um erro. Dividir por $K$ pune linhas de tamanhos variados. O fator $(L_k - 1)/L_k$ vale zero quando há uma coluna só, ou seja, quando o separador nem apareceu. $T$ desempata quando dois separadores dão tabelas igualmente regulares.

::: experimento Refazer o exemplo do artigo
As cinco linhas são o exemplo da figura 2 dos autores, com vírgula decimal e ponto e vírgula como separador. Os três dialetos testados são vírgula, ponto e vírgula, e ponto e vírgula com aspas. O reconhecedor de tipos é uma versão curta, nossa.
```python rodar
import re

linhas = [
    "7,5; Mon, Jan 12;6,40",
    "100; Fri, Mar 21;8,23",
    "8,2; Thu, Sep 17;2,71",
    "538,0;;7,26",
    '"N/A"; Wed, Oct 4;6,93',
]
conhecido = re.compile(r"\d+([.,]\d+)?|N/A|")


def nota(separador, aspas):
    tabela = [
        [c.strip().strip(aspas) if aspas else c.strip() for c in x.split(separador)] for x in linhas
    ]
    larguras = [len(x) for x in tabela]
    formas = set(larguras)
    forma = sum(larguras.count(k) * (k - 1) / k for k in formas)
    forma /= len(formas)
    celulas = [c for x in tabela for c in x]
    tipo = sum(bool(conhecido.fullmatch(c)) for c in celulas)
    tipo /= len(celulas)
    return forma, tipo, forma * tipo


for separador, aspas in ((",", ""), (";", ""), (";", '"')):
    f, t, q = nota(separador, aspas)
    print(f"{separador} {aspas or '-'}  {f:.4f} {t:.4f} {q:.4f}")
```
:::

As três notas finais são as publicadas: 0,8235, 2,2222 e 2,4444 [@burg2019, p. 9 da versão aberta]. A última diferença vem de uma célula: `N/A` é um tipo conhecido, e `"N/A"`, com as aspas, não é.

Quão bom é o método? No conjunto de teste do GitHub, ele acertou 93,76% dos dialetos; o detector da biblioteca padrão do Python, 85,66%. No portal britânico, 99,68% contra 90,84% [@burg2019, p. 14 da versão aberta]. São acertos de *dialeto*. Tipo e cabeçalho não entraram nessa conta.

## Linha 2, de novo: a amostra decide o tipo, e o resto obedece
Depois do dialeto vem o tipo. O DuckDB examina, por padrão, 20.480 linhas. Em um arquivo comum, colhe trechos de lugares diferentes; em um arquivo comprimido, só pode olhar o começo [@duckdeteccao]. Para cada coluna, ele elimina os tipos que falham e fica com o preferido entre os que sobram.

A pergunta honesta é: qual é a chance de a amostra não ver o valor que mudaria a decisão?

::: teorema A chance de não ver os valores raros
Um arquivo tem $N$ linhas, das quais $k$ são estranhas. Uma amostra de $s$ linhas é sorteada sem repetição. A probabilidade de ela não conter nenhuma estranha é

$$ \Pr[\text{nenhuma}] = \prod_{i=0}^{k-1} \frac{N - s - i}{N - i} \;\le\; \left(1 - \frac{s}{N}\right)^{k} $$
:::

::: demonstracao
Troque de ponto de vista: fixe a amostra e distribua as $k$ linhas estranhas, uma por vez, entre as posições do arquivo. A primeira cai fora da amostra com probabilidade $(N-s)/N$. Dado que as $i$ primeiras caíram fora, restam $N - i$ posições livres, das quais $N - s - i$ estão fora. Multiplicando, sai o produto. Para o limite, cada fator é

$$ \frac{N - s - i}{N - i} = 1 - \frac{s}{N - i} \;\le\; 1 - \frac{s}{N}, $$

porque $N - i \le N$. São $k$ fatores.
:::

Com um milhão de linhas e a amostra padrão, uma linha estranha escapa em 98% das vezes, dez escapam em 81% e cinquenta em 36%. Só com 145 linhas estranhas a chance de ver ao menos uma chega a 95%. O exercício 4 refaz a conta.

A hipótese do sorteio é generosa. O DuckDB lê trechos contíguos, e defeitos de arquivo costumam vir juntos: uma semana com o aparelho quebrado, um mês de outro sistema. Valores agrupados escapam mais do que o teorema diz.

### Quando a amostra erra, nem sempre há mensagem
A parte "Quebre de propósito" mostrou um erro que avisa. Ele só apareceu porque `n/d` não se converte em número. O que acontece quando o valor raro **se converte**?

::: experimento O valor raro que muda sem avisar
São 200 mil códigos de quatro dígitos. Uma linha tem `3.6` e outra tem `0042`. Nada foi configurado: é a leitura padrão. Preveja o tipo e os dois menores valores.
```sql rodar
COPY (SELECT CASE WHEN i = 150000 THEN '3.6'
                  WHEN i = 199999 THEN '0042'
                  ELSE (1000 + i % 9000)::VARCHAR END AS codigo
      FROM range(200000) AS r(i)) TO 'codigos.csv' (QUOTE '');

SELECT typeof(codigo) AS tipo, count(*) AS linhas
FROM 'codigos.csv' GROUP BY tipo;

SELECT codigo FROM 'codigos.csv' ORDER BY codigo LIMIT 2;

SELECT codigo, typeof(codigo) AS tipo
FROM read_csv('codigos.csv', all_varchar = true)
WHERE length(codigo) <> 4 OR codigo LIKE '0%'
ORDER BY codigo;
```
:::

A coluna virou `BIGINT`, inteiro. O `3.6` virou 4, e o `0042` virou 42. Não houve erro, nem aviso, nem linha perdida. Só a última consulta, que lê tudo como texto, mostra o que estava no arquivo. Este é um resultado nosso, medido na versão 2.0.1; outra versão pode se comportar de outro modo, e por isso o teste vale mais do que a frase.

```svg alt="Uma barra representa o arquivo. Quatro trechos verdes foram lidos na amostra e uma linha amarela, com 3.6, ficou fora deles. A coluna vira BIGINT e 3.6 vira 4" legenda="Siga de cima para baixo. Os trechos verdes decidem o tipo; a linha amarela, que ninguém olhou, é convertida para ele."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="14" y="26" fill="#a9b7c6" font-size="16" text-anchor="start">200.000 linhas no arquivo</text><rect x="14" y="40" width="372" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="30" y="42" width="26" height="36" fill="#34d399" opacity=".55"/><rect x="120" y="42" width="26" height="36" fill="#34d399" opacity=".55"/><rect x="215" y="42" width="26" height="36" fill="#34d399" opacity=".55"/><rect x="300" y="42" width="26" height="36" fill="#34d399" opacity=".55"/><path d="M178 34V86" stroke="#facc15" stroke-width="5"/><text x="178" y="108" fill="#facc15" font-size="17" text-anchor="middle" font-weight="700">3.6</text><text x="14" y="108" fill="#34d399" font-size="15" text-anchor="start">lido na amostra</text><path d="M200 122V150" stroke="#a9b7c6" stroke-width="2.5"/><path d="M193 148h14l-7 12z" fill="#a9b7c6"/><rect x="60" y="166" width="280" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="190" fill="#e6edf3" font-size="16" text-anchor="middle">só inteiros: tipo BIGINT</text><path d="M200 204V226" stroke="#a9b7c6" stroke-width="2.5"/><path d="M193 224h14l-7 12z" fill="#a9b7c6"/><rect x="60" y="242" width="280" height="36" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="266" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">3.6 vira 4, sem aviso</text></svg>
```

Compare com o começo desta parte. Se o `0042` estivesse na amostra, a coluna teria virado texto, como o CEP. O mesmo valor, no mesmo arquivo, é preservado ou destruído conforme o lugar em que está.

Três defesas, da mais forte para a mais fraca:
1. **Declare o esquema** com `columns` ou `types`. O palpite deixa de existir. Um valor decimal em coluna declarada `DECIMAL` é mantido; um código declarado `VARCHAR` também.
2. **Amostre tudo** com `sample_size = -1`. Custa uma leitura a mais e resolve os dois casos acima.
3. **Leia como texto e converta depois**, com `all_varchar = true` e `TRY_CAST`, contando quantas conversões falharam.

A lição geral combina com a de Vitagliano e colegas. Ao testar 16 sistemas com 2.289 arquivos estragados de propósito, eles viram que os mais tolerantes carregam quase tudo e quase nunca avisam o que mudaram, e recomendam que os sistemas avisem [@vitagliano2023, p. 1879]. O DuckDB não estava entre os testados.

## Linha 3: agrupar mais do que cabe na memória
`GROUP BY` precisa ver a última linha antes de devolver a primeira: a próxima linha pode pertencer a um grupo que já existe. Operadores assim são chamados **bloqueantes**, e junção, ordenação e janela também são [@duckajuste]. Com poucos grupos, a tabela auxiliar é pequena. Com um grupo por cliente, ela pode ser maior que a memória.

A saída clássica é separar antes de agrupar.

```svg alt="A entrada, com linhas de quatro cores, é separada em quatro partes, uma por cor. Só uma parte de cada vez ocupa a memória" legenda="Da esquerda para a direita: separar pela chave, guardar no disco, agrupar uma parte por vez. As cores são faixas do valor de espalhamento."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><rect x="10" y="60" width="86" height="140" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="53" y="50" fill="#a9b7c6" font-size="15" text-anchor="middle">entrada</text><rect x="22" y="70" width="62" height="10" fill="#6aaeff"/><rect x="22" y="85" width="62" height="10" fill="#34d399"/><rect x="22" y="100" width="62" height="10" fill="#f472b6"/><rect x="22" y="115" width="62" height="10" fill="#facc15"/><rect x="22" y="130" width="62" height="10" fill="#6aaeff"/><rect x="22" y="145" width="62" height="10" fill="#34d399"/><rect x="22" y="160" width="62" height="10" fill="#f472b6"/><rect x="22" y="175" width="62" height="10" fill="#facc15"/><text x="200" y="50" fill="#a9b7c6" font-size="15" text-anchor="middle">partes no disco</text><text x="334" y="50" fill="#a9b7c6" font-size="15" text-anchor="middle">memória</text><rect x="154" y="60" width="92" height="30" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><path d="M98 130L150 75" stroke="#a9b7c6" stroke-width="1.8"/><rect x="164" y="67" width="30" height="16" fill="#6aaeff"/><rect x="200" y="67" width="30" height="16" fill="#6aaeff"/><rect x="154" y="97" width="92" height="30" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><path d="M98 130L150 112" stroke="#a9b7c6" stroke-width="1.8"/><rect x="164" y="104" width="30" height="16" fill="#34d399"/><rect x="200" y="104" width="30" height="16" fill="#34d399"/><rect x="154" y="134" width="92" height="30" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2"/><path d="M98 130L150 149" stroke="#a9b7c6" stroke-width="1.8"/><rect x="164" y="141" width="30" height="16" fill="#f472b6"/><rect x="200" y="141" width="30" height="16" fill="#f472b6"/><rect x="154" y="171" width="92" height="30" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><path d="M98 130L150 186" stroke="#a9b7c6" stroke-width="1.8"/><rect x="164" y="178" width="30" height="16" fill="#facc15"/><rect x="200" y="178" width="30" height="16" fill="#facc15"/><rect x="290" y="97" width="92" height="66" rx="8" fill="#17202c" stroke="#34d399" stroke-width="3"/><rect x="304" y="122" width="64" height="16" fill="#34d399"/><path d="M248 112L284 126" stroke="#34d399" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M98 130L150 112L200 112L284 126"/></circle><text x="200" y="230" fill="#a9b7c6" font-size="15" text-anchor="middle">cada chave cai sempre na mesma parte</text><text x="334" y="186" fill="#34d399" font-size="15" text-anchor="middle">uma por vez</text></svg>
```

::: teorema Duas passadas atendem cerca de M² páginas
A memória comporta $M$ páginas. Uma primeira passada separa as linhas em partes por uma função de espalhamento da chave e grava cada parte em disco; a segunda agrupa uma parte por vez. Se as partes saem do mesmo tamanho, o método atende uma entrada cujos grupos distintos ocupem até $M(M-1)$ páginas.
:::

::: demonstracao
Na primeira passada, uma página recebe a entrada e cada parte precisa de ao menos uma página de saída. Cabem no máximo $M - 1$ partes. Linhas de mesma chave têm o mesmo valor de espalhamento e caem na mesma parte, então nenhum grupo fica dividido e cada parte pode ser agrupada sozinha. Na segunda passada, os grupos de uma parte precisam caber em $M$ páginas. Com $M - 1$ partes iguais, o total é $M(M-1)$.
:::

O número é maior do que parece. Com 1 GB de memória e páginas de 256 kB, $M = 4.096$, e $M(M-1)$ páginas são cerca de 4 TB de grupos. Kuiper, Boncz e Mühleisen citam o limite do quadrado da memória para métodos híbridos e notam que ele é suficiente para muitos usos [@kuiper2024, p. 2]. A hipótese frágil é "partes do mesmo tamanho": a função de espalhamento separa chaves diferentes, mas não divide uma chave só.

::: experimento Com e sem lugar para derramar
São três milhões de grupos e 30 MB de memória. A primeira rodada proíbe o disco; a segunda permite.
```python rodar
import duckdb

consulta = """SELECT count(*) FROM (
  SELECT i, count(*) FROM range(3000000) AS r(i) GROUP BY i)"""

for pasta in ("", "derrame"):
    banco = duckdb.connect()
    banco.execute("SET threads = 1")
    banco.execute("SET memory_limit = '30MB'")
    banco.execute(f"SET temp_directory = '{pasta}'")
    try:
        print(repr(pasta), banco.execute(consulta).fetchone()[0])
    except duckdb.OutOfMemoryException:
        print(repr(pasta), "faltou memória")
```
:::

O mesmo pedido falha ou termina conforme exista uma pasta para o excesso. O segundo caso é mais lento, e a questão de pesquisa foi *quanto*. Muitos sistemas trocam de algoritmo quando a memória acaba e caem em um precipício: uma linha a mais multiplica o tempo. O grupo do DuckDB uniu a memória dos dados e a dos resultados intermediários em um só gerente, que manda ao disco só o que não coube [@kuiper2024, p. 1 a 3]. Em uma máquina de 32 GB, com entrada equivalente a 97 GB de CSV, foi o único dos quatro sistemas a completar todas as consultas na versão mais pesada do teste [@kuiper2024, p. 8 e 12].

Leia o resto da tabela deles também. Com entradas pequenas, dois dos outros sistemas foram mais rápidos na média. No tamanho maior, o ClickHouse levou de um terço a metade do tempo do DuckDB em três agrupamentos e interrompeu outros oito [@kuiper2024, p. 11, tabela III]. O artigo mostra robustez, e não velocidade máxima. A documentação ainda avisa que uma consulta com vários operadores bloqueantes pode ficar sem memória [@duckajuste].

## Linhas 8 e 9: o motor lê só o que a pergunta usa
A última consulta da aula conta linhas e olha uma coluna. O DuckDB empurra duas informações para dentro da leitura: **quais colunas** (projeção) e **quais linhas** (filtro).

::: experimento O que o plano manda ler
O programa imprime, do plano de execução, só as linhas da etapa de leitura.
```python rodar
import duckdb

banco = duckdb.connect()
banco.execute("""COPY (SELECT i AS id, i % 7 AS loja,
  i % 90 AS valor FROM range(9000) AS r(i)) TO 'v.parquet'""")


def leitura(sql):
    plano = banco.execute("EXPLAIN " + sql).fetchone()[1]
    guarda = False
    for linha in plano.splitlines():
        guarda = guarda or "Scan" in linha
        texto = linha.strip("│╭╰─╮╯ ")
        campo = texto.partition(":")[0]
        if guarda and campo in ("Projections", "Filters"):
            print("  ", texto)


for sql in (
    "SELECT id, loja FROM 'v.parquet'",
    "SELECT sum(valor) FROM 'v.parquet' WHERE loja = 3",
    "SELECT count(*) FROM 'v.parquet'",
):
    print(sql)
    leitura(sql)
```
:::

A segunda consulta usa `loja` só para filtrar. A leitura recebe o filtro e devolve só `valor`. A terceira não pede coluna nenhuma: a quantidade de linhas está escrita no próprio Parquet. A aula [aula:indice] ensina a ler o plano inteiro, e [aula:colunar] mostra como o mínimo e o máximo de cada grupo permitem pular pedaços do arquivo.

Guarde a frase "só lê o que a pergunta usa". Ela é a razão de o DuckDB ser rápido. Na próxima parte, ela também será a razão de duas consultas ao mesmo arquivo discordarem sobre quantas linhas ele tem.

# quebre
## Pular as linhas ruins muda a contagem conforme a pergunta
Diante de um arquivo com defeito, a saída tentadora é `ignore_errors = true`: descarte o que não der para ler. Veja o que ela faz com uma pergunta simples: quantas linhas há?

::: experimento O mesmo arquivo com duas contagens
São 3.000 linhas, e uma delas tem `n/d` no peso. As três primeiras consultas contam linhas. A última mostra o que foi recusado.
```sql rodar
COPY (SELECT i AS id, CASE WHEN i = 2501 THEN 'n/d'
                      ELSE (i % 7)::VARCHAR END AS peso
      FROM range(1, 3001) AS r(i)) TO 'pesos.csv';

SELECT count(*) AS linhas
FROM read_csv('pesos.csv', types = {'peso': 'BIGINT'},
              ignore_errors = true);

SELECT count(*) AS linhas, sum(peso) AS soma
FROM read_csv('pesos.csv', types = {'peso': 'BIGINT'},
              ignore_errors = true);

SELECT count(*) AS linhas, sum(peso) AS soma
FROM read_csv('pesos.csv', types = {'peso': 'BIGINT'},
              store_rejects = true);
SELECT line, column_name, csv_line FROM reject_errors;
```
:::

A primeira consulta respondeu 3.000 e a segunda, 2.999. As duas usaram as mesmas opções. A diferença é que só a segunda leu a coluna `peso`; sem ler a coluna, a conversão não acontece, e a linha não tem defeito. A documentação descreve esse efeito da projeção [@duckdefeitos].

O estrago possível é sutil. Um teste que confere só `count(*)` aprova o arquivo. O relatório, que soma o peso, perde uma linha. Os dois discordam, e cada um parece certo sozinho.

Prefira `store_rejects = true`. O resultado é o mesmo, e as linhas recusadas ficam em uma tabela, com o número da linha e o texto original. Ela permite a regra que falta: *aceite até tantas recusas; acima disso, pare*. A aula [aula:gate] discute quando parar.

::: exemplo Um caso publicado
Van den Burg e colegas examinaram um leitor de pesquisa que havia relatado alto acerto em 15 mil arquivos. Em vários deles, o leitor terminava sem erro e descartava linhas em silêncio [@burg2019, p. 5 da versão aberta]. A taxa de acerto media "conseguiu ler", e não "leu o que estava lá". Ao avaliar qualquer carga, pergunte qual das duas coisas foi medida.
:::

## Muitos arquivos, um esquema: o primeiro manda
O desafio da aula juntou arquivos com `*`. Funcionou porque eles eram iguais. Quando a origem ganha uma coluna, o que acontece?

::: experimento O mês em que a coluna nova sumiu
O segundo arquivo tem as colunas em outra ordem e uma a mais. Preveja as colunas de cada resultado.
```sql rodar
COPY (SELECT 'Norte' AS loja, 5 AS quilos) TO 'mes_1.csv';
COPY (SELECT 7 AS quilos, 'Sul' AS loja, 'serra' AS origem)
  TO 'mes_2.csv';

SELECT * FROM 'mes_*.csv' ORDER BY loja;

SELECT * FROM read_csv('mes_*.csv', union_by_name = true)
ORDER BY loja;
```
:::

Na leitura padrão, a coluna `origem` sumiu sem aviso. O DuckDB usa o esquema do primeiro arquivo e casa as colunas dos demais pelo nome; o que o primeiro não tem é descartado [@duckesquemas]. Com `union_by_name = true`, a coluna aparece, e o mês antigo recebe `NULL`.

Note o que é "o primeiro": a ordem alfabética dos nomes. Acrescentar um arquivo chamado `mes_0.csv` pode mudar as colunas do resultado inteiro. Esse é um motivo para tratar o esquema como acordo, e não como descoberta: veja [aula:evolucao] e [aula:contrato].

## Ler qualquer arquivo é um poder que o SQL ganhou
Em um banco de servidor, quem escreve SQL alcança as tabelas que a permissão deixa. No DuckDB, alcança **os arquivos que o seu programa alcança**. A documentação pede que se trate SQL como se trata código em Python ou bash, e lembra que ele pode listar pastas, ler arquivos e acessar a rede [@duckseguranca].

Um painel que aceita um filtro digitado e o cola na consulta deixa de ter só o problema antigo da injeção. Quem ataca pode pedir `FROM read_text('/caminho/da/senha')`.

::: experimento Fechar a porta antes de aceitar perguntas
As duas opções são aplicadas depois de preparar os dados. A segunda impede que alguém desfaça a primeira.
```sql rodar falha
COPY (SELECT 'sal' AS produto, 2 AS preco) TO 'segredo.csv';
SET enable_external_access = false;
SET lock_configuration = true;
SELECT * FROM 'segredo.csv';
```
:::

A própria documentação limita a promessa: essas opções são uma camada a mais, e não substituem isolar o processo em um contêiner ou usuário sem privilégios [@duckseguranca]. Nunca cole texto de usuário no SQL. Use parâmetros para valores e uma lista fechada para nomes de arquivos.

Arquivos soltos trazem ainda um risco sem ataque nenhum: a cópia. Um CSV com dados pessoais na máquina de cinco analistas são cinco tratamentos, com cinco prazos de guarda. A aula [aula:lgpd] trata disso.

## Cinco minutos no laptop, três semanas na fila
O mesmo poder que assusta quem cuida da segurança é o que deixa alguém responder a uma pergunta antes do almoço. Uma rede de museus viveu os dois lados na mesma semana. A rede, as pessoas e os números desta cena são fictícios.

Ícaro planeja as visitas escolares e precisava saber em que dia o museu enche. Pediu o dado à equipe de Marlene, que cuida do banco oficial com mais duas pessoas. A resposta: três semanas. Um colega da portaria lhe passou o CSV das catracas. Em cinco minutos, no próprio laptop, Ícaro tinha a contagem, e a mandou para a direção: 1.240 entradas na terça. O painel oficial dizia 1.180.

```sql rodar
COPY (SELECT i AS passagem,
             CASE WHEN i <= 60 THEN 'equipe'
                  ELSE 'publico' END AS cracha
      FROM range(1, 1241) AS r(i)) TO 'catraca.csv';

SELECT count(*) AS todas,
       count(*) FILTER (WHERE cracha = 'publico') AS publico
FROM 'catraca.csv';
```

Os dois números saem do mesmo arquivo. Sessenta passagens eram de quem trabalha lá. Marlene sabia dessa regra, e ela não estava escrita no arquivo nem no painel. O DuckDB somou certo o que lhe deram.

A direção perguntou qual dos dois valia, e a conversa azedou. Marlene disse que "qualquer um com um arquivo acha que é analista". Ícaro disse que ela "senta em cima do dado". Olhe de novo com a explicação mais simples. Marlene atende onze áreas, e no ano anterior um número provisório foi parar no jornal com o nome dela. Ícaro tinha o ônibus de quarenta crianças para marcar até sexta. Cada um chamou de defeito do outro o que era falta de tempo.

Faltava a terceira pessoa. Túlio, que cuida da proteção de dados, perguntou o que mais havia no CSV. Havia o nome de quem comprou pela internet. Estava no laptop de Ícaro, no e-mail do colega e na pasta de rascunhos. Ninguém tinha feito por mal, e isso não diminui o problema. Túlio não discutiu contagem: pediu para apagar as cópias naquele dia e registrou o ocorrido, como manda o seu trabalho.

### Nem proibir, nem fingir que não viu
| Caminho | A favor | O preço |
|---|---|---|
| Proibir consulta fora do banco oficial | uma fonte só, e o dado pessoal protegido | as onze áreas voltam para a fila, e parte delas continua escondida |
| Deixar cada um com o seu arquivo | respostas rápidas | três contagens por reunião e nomes de visitantes em vários laptops |
| A equipe de Marlene publica toda noite um Parquet sem nomes, com a coluna `cracha` explicada; o que sai dele leva "rascunho" até alguém dela conferir | a pergunta rápida anda, e a regra vai junto do dado | duas horas por semana de quem já não tem tempo, e Ícaro perde o detalhe por pessoa |

Escolheram o terceiro. Para achar as duas horas, a direção tirou da equipe um relatório mensal que ninguém abria desde março. Sem essa troca, o acordo seria mais um pedido em cima de Marlene, e duraria um mês. Ícaro refez a conta, corrigiu o e-mail que tinha mandado e pôs embaixo de onde veio o arquivo e a regra da equipe. Uma diferença de 60 entradas não mudava o dia mais cheio. Ele também disse isso, porque era o que a direção precisava saber.

A palavra "rascunho" tem limite. Ela protege o número enquanto as pessoas a leem. Se a direção decidir com rascunhos toda semana, a conferência virou enfeite, e é hora de rever o combinado.

### Quem analisa depende de quem guarda
Sean Kandel e colegas entrevistaram 35 analistas de 25 organizações. Para 17, achar o dado certo consumia muito tempo, e eles acabavam perguntando a colegas, porque a documentação estava velha ou não existia. Em algumas casas era preciso que alguém desse a permissão, e às vezes essa pessoa já tinha saído [@kandel2012, p. 2921]. Doze dependiam da equipe de tecnologia para escrever a consulta e lhes entregar o arquivo [@kandel2012, p. 2919]. E o que menos se compartilhava eram os programas com que cada um tratava os dados [@kandel2012, p. 2920].

A cena tem tudo isso: a fila, o conhecimento que mora em uma pessoa e a conta que ninguém mais vê. O estudo é de 2012, e a maioria das pessoas ouvidas era do norte da Califórnia. Ele descreve um padrão, e não mede quantas organizações o têm. Também não prova que publicar arquivos resolve. Essa aposta é da cena.

::: exercicio Dois números na mesma reunião
Você analisou um CSV no seu computador e achou 860 atendimentos em maio. O painel oficial da clínica diz 790, e a responsável por ele está na reunião. A gerente pergunta: "qual está certo?". Escreva o que você responde na hora, em até quatro frases, e o que faz antes do fim do dia.
:::
::: solucao
Na hora: "Ainda não sei. O meu vem do arquivo da recepção, com todas as linhas de maio; o oficial pode ter uma regra que eu não conheço, como tirar os retornos. Sugiro usar o 790 hoje, e eu e a Cleide trazemos a diferença explicada até amanhã às 10h. Cleide, você sabe de algum caso que o painel deixa de fora?"

Antes do fim do dia: comparar as duas listas por identificador, achar os 70, escrever a regra ao lado do número e apagar a cópia local se houver dado de paciente.

**Correção, de 0 a 5.** Admite que não sabe, sem recuar nem atacar (1). Diz de onde vem o próprio número (1). Escolhe um para usar agora, com motivo e prazo (1). Trata a responsável como quem pode conhecer a regra (1). Cuida do dado pessoal na sua máquina (1).
:::

**Um degrau acima.** Uma principal desenha o caminho pronto: um lugar de onde se lê, sem dado pessoal, com a regra escrita, para que o jeito rápido seja também o jeito certo. Uma diretora lê a fila de três semanas como a notícia principal. Se onze áreas dependem de três pessoas, os arquivos soltos são o sintoma, e proibi-los só esconde quanta gente está esperando.

## Dois processos, um arquivo de banco
Se você guardar tabelas em um arquivo `.db`, só um processo por vez pode abri-lo para gravar.

::: experimento Quem chegou primeiro
O programa abre o banco e, sem fechá-lo, inicia um segundo programa que tenta o mesmo.
```python rodar
import subprocess
import sys

import duckdb

dona = duckdb.connect("loja.db")
dona.execute("CREATE TABLE venda AS SELECT 1 AS id")

outro = """
import duckdb
try:
    duckdb.connect("loja.db")
    print("entrou")
except duckdb.IOException as erro:
    print("recusado:", str(erro)[:37])
"""


def tentar():
    r = subprocess.run([sys.executable, "-c", outro], capture_output=True, text=True)
    print(r.stdout.strip())


tentar()
dona.close()
tentar()
```
:::

A regra completa tem três partes. Dentro de um processo, várias linhas de execução podem gravar, e a segunda a mexer na mesma linha recebe um erro de conflito. Vários processos podem abrir o arquivo se todos forem só de leitura. Para gravações de vários processos, a documentação indica o protocolo Quack ou o formato DuckLake [@duckconcorrencia].

O erro típico é o do caderno esquecido: um notebook aberto segura o arquivo, e a rotina da noite falha. A mensagem fala em trava, e a causa é uma aba do navegador.

## A soma de decimais depende da ordem, e a ordem não é garantida
::: experimento Os mesmos três números, duas somas
```sql rodar
SELECT sum(x) AS primeira
FROM (VALUES (1e16), (1.0), (-1e16)) AS t(x);
SELECT sum(x) AS segunda
FROM (VALUES (1e16), (-1e16), (1.0)) AS t(x);

SELECT sum(0.1) = 100000 AS com_decimal,
       sum(0.1::DOUBLE) = 100000 AS com_double
FROM range(1000000);
```
:::

`DOUBLE` guarda cerca de 16 dígitos. Somar 1 a dez quatrilhões não muda o número guardado, e o 1 se perde ou não conforme a ordem. Com vários núcleos, a ordem das parcelas varia de uma execução para outra, e a documentação lista essa variação entre os comportamentos esperados [@duckvariacao].

Para dinheiro, use `DECIMAL`, como na coluna `com_decimal`. Para medidas, compare com tolerância, e não com igualdade.

## Como uma comparação de velocidade engana
"DuckDB é X vezes mais rápido que Y" é uma frase comum. Antes de repeti-la, conheça um experimento sobre experimentos, escrito em parte pelos criadores do DuckDB. Eles mediram a mesma consulta e concluíram que o MariaDB era mais lento que o PostgreSQL, que era mais lento que o SQLite, que era mais lento que o MariaDB. A contradição tinha uma causa omitida: em uma das medidas do MariaDB, as colunas eram `DOUBLE` em vez de `DECIMAL`, o que a regra do teste permite [@raasveldt2018, p. 3].

A lista de armadilhas deles vira um roteiro de leitura [@raasveldt2018, p. 3 a 5]:

| Pergunta | Por que importa |
|---|---|
| Os dois fazem o mesmo trabalho? | um programa sob medida ganha de um banco completo por não conferir nada |
| Os dois foram bem configurados? | quem escreve conhece melhor o próprio sistema |
| Primeira execução ou repetida? | o sistema operacional guarda o arquivo em memória |
| O preparo entrou na conta? | converter e indexar também custam |
| As respostas foram comparadas? | um programa errado pode ser muito rápido |

Há também a comparação que falta. McSherry, Isard e Murray compararam sistemas distribuídos de grafos, com tempos publicados em congressos de prestígio, a um programa de uma linha de execução em um laptop. Vários sistemas, com 128 núcleos, perderam [@mcsherry2015, p. 2 e 3]. Eles deram nome à medida: **COST**, a configuração a partir da qual o sistema grande vence um programa competente em um núcleo só.

::: limite Até onde vai o argumento da máquina única
O estudo de McSherry e colegas trata de grafos que cabem em um laptop de 2014, e os autores reconhecem que a comparação não é perfeita e que um sistema distribuído pode oferecer outras coisas, como disponibilidade e integração [@mcsherry2015, p. 1 e 5]. Ele não prova que clusters são inúteis. Prova que escalar bem e ser rápido são afirmações diferentes, e que a segunda precisa de uma linha de base.
:::

## Até o motor erra
Em 2020, Rigger e Su testaram bancos com uma ideia elegante. Para qualquer condição $p$, cada linha cai em exatamente um de três casos: $p$ é verdadeira, é falsa ou é nula. Logo, as três consultas juntas devem devolver a tabela inteira. Se não devolverem, o banco errou, e você nem precisou saber a resposta certa.

::: experimento Um teste que não conhece a resposta
```sql rodar
CREATE TABLE t AS
SELECT CASE WHEN i % 5 <> 0 THEN i % 7 END AS x
FROM range(1000) AS r(i);

SELECT count(*) AS todas,
       count(*) FILTER (WHERE x > 3) AS sim,
       count(*) FILTER (WHERE NOT x > 3) AS nao,
       count(*) FILTER (WHERE (x > 3) IS NULL) AS nulo
FROM t;
```
:::

343 + 457 + 200 = 1.000. Com esse método e milhares de consultas geradas por programa, os autores acharam 72 defeitos no DuckDB, dos quais 29 faziam a consulta devolver um resultado errado. Todos os 72 haviam sido corrigidos quando o artigo saiu [@rigger2020, p. 17 e 18 da versão aberta]. O número fala de um sistema jovem, com um ano de vida pública, e de uma equipe que respondeu depressa; ele não estima quantos defeitos restam hoje. O método serve para você: some as partes e compare com o todo depois de qualquer filtro importante. A aula [aula:null] explica a terceira parte.

# agora
## Exercícios, do básico ao de qualificação
::: exercicio Um arquivo com quatro armadilhas
Um arquivo `mes.txt` tem uma linha de comentário, barra vertical como separador, vírgula decimal e `-` para valor ausente. Leia-o sem deixar nada para o palpite. Mostre o total, a quantidade de linhas e a de valores.
:::
::: solucao
```sql rodar
COPY (SELECT unnest(['# exportado', 'loja|valor', 'Norte|1,5',
                     'Sul|-', 'Leste|2,5']) AS linha)
  TO 'mes.txt' (HEADER false, QUOTE '', DELIM '\t');

SELECT count(*) AS linhas, count(valor) AS com_valor,
       sum(valor) AS total
FROM read_csv('mes.txt', delim = '|', header = true, skip = 1,
              nullstr = '-', decimal_separator = ',',
              columns = {'loja': 'VARCHAR',
                         'valor': 'DECIMAL(9,2)'});
```
Três linhas, dois valores, total 4,00. Com `columns` declarado, um texto inesperado vira erro em vez de mudar o tipo da coluna. Mostrar as duas contagens avisa a quem lê que uma loja não informou.
:::

::: exercicio Vale a pena converter?
Ler o CSV custa 40 segundos. Gravar o Parquet custa 15. Uma consulta no Parquet custa 2. A partir de quantas consultas a conversão compensa? E se a consulta usar quase tudo e custar 30?
:::
::: solucao
$n > (40 + 15)/(40 - 2) = 1{,}45$: compensa a partir de 2 consultas. No segundo caso, $n > 55/10 = 5{,}5$: a partir de 6. O ganho vem da diferença entre ler tudo e ler o necessário; quando ela encolhe, a conversão demora a se pagar. A conta ignora outra vantagem, que não depende de $n$: os tipos ficam gravados, e ninguém mais precisa adivinhar.
:::

::: exercicio Quantos defeitos a amostra deixa passar
Um arquivo tem um milhão de linhas e a amostra, 20.480. Confira a fórmula do teorema com a combinatória em um caso pequeno. Depois ache quantas linhas estranhas são necessárias para a amostra ver ao menos uma em 95% das vezes.
:::
::: solucao
```python rodar
from math import comb


def escapa(n, s, k):
    p = 1.0
    for i in range(k):
        p *= (n - s - i) / (n - i)
    return p


exato = comb(47, 10) / comb(50, 10)
assert abs(escapa(50, 10, 3) - exato) < 1e-12
n, s = 1_000_000, 20_480
for k in (1, 10, 50, 145):
    teto = (1 - s / n) ** k
    print(k, round(escapa(n, s, k), 3), round(teto, 3))
k = 1
while escapa(n, s, k) > 0.05:
    k += 1
print("para 95%:", k)
```
A afirmação `assert` compara o produto com $\binom{47}{10}/\binom{50}{10}$ em um arquivo de 50 linhas. A última coluna é o limite do teorema, quase igual ao valor exato, porque $k$ é pequeno perto de $N$. São 145 linhas estranhas em um milhão, ou 0,0145%. Menos que isso, e é provável que o tipo seja decidido sem elas.
:::

::: exercicio A nota de um separador que não aparece
Na fórmula de $P(\theta)$, mostre que um separador ausente do arquivo tem nota zero. Depois explique o que isso causa em um CSV legítimo de uma coluna só.
:::
::: solucao
Se o separador não aparece, toda linha tem uma célula: $K = 1$ e $L_1 = 1$. Então $P = N_1 \cdot (1-1)/1 = 0$. Em um arquivo de uma coluna, *todos* os separadores ausentes empatam em zero, e qualquer um que apareça por acaso dentro de um texto vence. Os autores tratam o caso trocando $L_k - 1$ por uma constante pequena quando ele vale zero, $10^{-3}$, escolhida por experiência [@burg2019, p. 9 da versão aberta]. Na prática: em arquivo de uma coluna, declare o separador.
:::

::: exercicio Quando a segunda máquina ajuda
Uma máquina com $c$ núcleos processa $r$ GB por segundo por núcleo. Um cluster tem $k$ máquinas iguais, aproveita uma fração $e$ da capacidade, por causa da troca de dados, e gasta $a$ segundos para começar. Ache o tamanho $W$ a partir do qual o cluster ganha. Use $a = 10$, $r = 0{,}5$, $c = 8$, $k = 10$ e $e = 0{,}6$, números inventados.
:::
::: solucao
Uma máquina leva $W/(rc)$. O cluster leva $a + W/(rcke)$. O cluster ganha quando

$$ \frac{W}{rc}\left(1 - \frac{1}{ke}\right) > a \iff W > \frac{a\,r\,c\,k\,e}{ke - 1} $$

Com os números, $ke = 6$ e $W > 10 \cdot 4 \cdot 6/5 = 48$ GB. Abaixo disso, dez máquinas perdem para uma. Se $ke \le 1$, o cluster nunca ganha: é o caso de COST ilimitado descrito por McSherry e colegas [@mcsherry2015, p. 1]. O modelo supõe que o trabalho cabe na máquina única, com ou sem derrame em disco, e ignora disponibilidade, isolamento e quem mais usa o dado.
:::

::: exercicio De qualificação: um leitor que sabe quando não sabe
Hoje o leitor devolve um tipo por coluna. Projete um que devolva também um grau de certeza e que garanta: "com probabilidade de ao menos $1 - \delta$, menos de uma fração $\varepsilon$ das linhas contraria este tipo". Quantas linhas é preciso amostrar? A garantia vale para o DuckDB como ele amostra hoje?
:::
::: solucao
Suponha que uma fração $\varepsilon$ ou mais das linhas contrarie o tipo. Com sorteio uniforme, o teorema dá a chance de não ver nenhuma: no máximo $(1 - \varepsilon)^s$. Para provar, troque os papéis de amostra e linhas estranhas: cada linha sorteada escapa das estranhas com probabilidade de no máximo $1 - \varepsilon$. Como $(1-\varepsilon)^s \le e^{-\varepsilon s}$, é suficiente exigir

$$ s \ge \frac{1}{\varepsilon} \ln \frac{1}{\delta} $$

Com $\varepsilon = 0{,}001$ e $\delta = 0{,}01$, são 4.606 linhas, *qualquer que seja o tamanho do arquivo*. Com as 20.480 de hoje e $\delta = 0{,}01$, a garantia alcança $\varepsilon \approx 0{,}00022$, ou 225 linhas em um milhão.

A garantia não vale para o DuckDB como está. Ela exige linhas sorteadas de modo independente, e ele lê trechos contíguos. Com trechos, linhas vizinhas trazem informação repetida, e o tamanho efetivo da amostra pode se aproximar do número de trechos. Uma boa resposta mede a correlação entre linhas vizinhas em arquivos reais e propõe sortear mais trechos menores, discutindo o custo de saltar em um texto sem índice: ao cair no meio do arquivo, o leitor precisa descobrir onde começa uma linha, e uma quebra de linha dentro de aspas pode enganá-lo.

Uma resposta excelente nota o que a garantia não cobre. Ela limita a *quantidade* de linhas contrariadas, e não o *estrago*. Uma linha `3.6` em um milhão está dentro do limite e ainda assim foi alterada em silêncio. A conclusão de projeto é separar dois papéis: a amostra propõe o tipo, e a leitura completa confere, contando cada conversão que perde informação.
:::

## Um roteiro de pesquisa para quatro semanas
**Pergunta.** Que fração dos CSVs públicos brasileiros é lida de modo errado, sem mensagem, por um leitor com as opções padrão?

1. **Semana 1, amostra.** Escolha três portais de dados abertos. Liste todos os CSVs e sorteie 100 de cada, com semente registrada. Guarde a data e o resumo criptográfico de cada arquivo.
2. **Semana 2, verdade.** Para cada arquivo, duas pessoas anotam, sem conversar: codificação, separador, decimal, linha do cabeçalho, linhas de total e o tipo de cada coluna. Meça a concordância antes de discutir as diferenças.
3. **Semana 3, leitura.** Leia com as opções padrão de dois programas, com versões fixas. Classifique cada coluna: certa, texto por excesso de cuidado, alterada sem aviso, recusada com erro.
4. **Semana 4, análise.** Relate a fração de cada classe com intervalo de confiança, por portal. Publique as anotações.

**Ameaças.** Arquivos do mesmo órgão se parecem: 100 arquivos de um portal valem menos que 100 independentes, e a análise precisa agrupar por órgão. Quem anota pode se deixar levar pelo que o programa mostrou; por isso a anotação vem antes. E o resultado vale para as versões testadas.

# lembrar
## O que está provado, o que foi medido e o que é escolha
| Afirmação | De que tipo é | Vale quando |
|---|---|---|
| A amostra perde $k$ linhas raras com chance de até $(1 - s/N)^k$ | provada | sorteio uniforme; com trechos contíguos, pode ser pior |
| Duas passadas agrupam até $M(M-1)$ páginas | provada | partes do mesmo tamanho |
| Vetores e código compilado têm desempenho parecido em análise | medida | um sistema de teste, consultas do TPC-H [@kersten2018] |
| O valor raro é arredondado sem aviso | medida nesta aula | DuckDB 2.0.1, opções padrão |
| Consultar o Parquet é 1,1 a 4,1 vezes mais lento que a tabela | medida pelo fabricante | TPC-H, uma escala [@duckformatos] |
| "Use DuckDB até tantos GB" | opinião | depende da consulta, da memória e de quem mais usa |

## Quando a resposta é outra ferramenta
| Sinal | Caminho |
|---|---|
| muitos programas gravam ao mesmo tempo | banco transacional em servidor |
| pessoas diferentes precisam de permissões diferentes por linha ou coluna | plataforma com controle de acesso central |
| o dado muda enquanto é lido | tabela com transação sobre arquivos: [aula:tabelaaberta] |
| a transformação é um passo a passo em Python | [aula:pandas], com o DuckDB para as etapas pesadas |
| a consulta não termina em uma máquina, mesmo com disco | motor distribuído |

A última linha é mais rara do que parece. Na frota do Amazon Redshift, um serviço vendido para grandes volumes, a mediana do tempo de consulta é de 100 milissegundos, a maioria das tabelas tem menos de um milhão de linhas e 98% têm menos de um bilhão [@vanrenen2024, p. 3699 e 3701]. O mesmo estudo descreve uma cauda enorme: poucas tabelas com trilhões de linhas e consultas de dias. As duas metades da frase importam. Os autores trabalham na empresa ou trabalharam, e os dados são de quem já escolheu um warehouse.

Um detalhe do estudo conversa com esta aula. Entre os arquivos externos lidos pelo Redshift, CSV e JSON aparecem mais que o Parquet. Os autores atribuem isso à facilidade de uso [@vanrenen2024, p. 3703]. O CSV não é um resto do passado que vai sumir.

## Problemas em aberto
::: aberto Um leitor que avisa o que mudou
Vitagliano e colegas pedem que os sistemas avisem quando carregam um arquivo inconsistente e informem a confiança na escolha do tipo [@vitagliano2023, p. 1878 e 1879]. *Como investigar:* implementar a conferência completa de conversões que perdem informação e medir o custo extra em tempo. *Dado:* os arquivos públicos do teste deles. *Ameaça:* defeitos fabricados não têm a mesma distribuição dos reais; o próprio artigo repete a medida em 100 arquivos reais e obtém notas mais baixas [@vitagliano2023, p. 1880]. *O que mudaria a conclusão:* um custo alto o bastante para ninguém ligar a opção.
:::

::: aberto Dividir a máquina com o programa
O DuckDB aceita limites fixos de memória e de núcleos. Seus autores queriam mais: um motor que percebesse o aperto do programa vizinho e trocasse memória por processador durante a consulta [@raasveldt2020cidr, p. 4 e 5]. *Como investigar:* rodar um painel e uma consulta pesada no mesmo processo e medir o atraso do painel com limites fixos e adaptáveis. *Ameaça:* o resultado depende do padrão de uso do programa vizinho, que costuma ser inventado.
:::

::: aberto Parte aqui, parte na nuvem
O MotherDuck, empresa que oferece o DuckDB como serviço, descreve consultas divididas: cada operador roda perto do dado, no laptop ou na nuvem, e os autores listam questões de pesquisa que isso abre [@atwal2024, p. 1]. *Como investigar:* comparar três planos (tudo local, tudo remoto, dividido) variando a rede e o tamanho do lado local. *Ameaça:* quem publica vende o serviço; o estudo independente é a contribuição que falta nesta busca.
:::

## Como continuar
Três leituras, nesta ordem. O artigo de quatro páginas de Raasveldt e Mühleisen mostra um projeto justificado por requisitos, e não por novidade [@raasveldt2019]. O de Raasveldt, Holanda, Gubner e Mühleisen ensina a desconfiar de gráficos de desempenho, inclusive dos deles [@raasveldt2018]. O de Boncz, Zukowski e Nes mostra como uma medida cuidadosa, em uma consulta só, mudou o desenho de uma geração de bancos [@boncz2005].

Antes de seguir, faça um teste em um CSV do seu trabalho. Leia-o duas vezes: uma com as opções padrão e outra com `all_varchar = true`. Compare a contagem de linhas, o menor e o maior valor de cada coluna. Se as duas leituras contarem a mesma história, você terá uma prova pequena. Se não contarem, terá achado o defeito antes de ele chegar a um painel.
