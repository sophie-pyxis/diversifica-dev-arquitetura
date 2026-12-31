# ideia
## Conformar é concordar sobre cada membro, e não sobre os nomes
Na primeira passada, os bairros escritos de dois jeitos não se encontraram. O defeito se denunciou sozinho: nenhuma linha tinha os dois números. Esta parte trata do caso que não se denuncia, em que os nomes são iguais e o painel sai completo e errado.

::: definicao Atributo conformado
Dois processos, $A$ e $B$, descrevem o mesmo conjunto de membros $M$ (pacientes, produtos, lojas). O processo $A$ usa a função $a: M \to V$, que dá a cada membro um valor, por exemplo o bairro. O processo $B$ usa $b: M \to V$. O atributo está **conformado** entre os dois quando $a(m) = b(m)$ para todo membro $m$ que aparece em algum dos fatos.
:::

A definição não menciona o nome da coluna nem a lista de valores. Ela pede que os dois lados ponham **a mesma pessoa no mesmo lugar**.

O texto do Kimball Group diz que duas dimensões se conformam quando os atributos têm os mesmos nomes de coluna e o mesmo conteúdo de domínio [@kimballconforme]. Lido ao pé da letra, "conteúdo de domínio" poderia ser só a lista de valores permitidos. Essa leitura é fraca demais, e a próxima parte mostra um caso em que ela aprova um painel que inverte a ordem dos bairros. A leitura por membro é desta aula, e acreditamos que é a que o método quer dizer.

## A palavra nasceu da prática, e a pesquisa a apertou e a afrouxou
**Drill across** é fazer uma consulta separada em cada tabela de fatos, com os mesmos atributos conformados como cabeçalho de linha, e depois alinhar os resultados [@kimballdrill]. A dimensão conformada é o que torna esse alinhamento possível.

Duas linhas de pesquisa mexeram na ideia, em direções opostas.

**Mais rigor.** Luca Cabibbo e Riccardo Torlone partiram de uma situação dura: data marts que já existem, feitos por equipes que não se falaram. Propuseram uma noção de **compatibilidade** entre dimensões, estudaram as suas propriedades e a ligaram à validade das consultas que atravessam fatos. Lemos só o resumo [@cabibbo2004].

**Mais folga.** Alberto Abelló, em tese de doutorado na Catalunha, considera que exigir a coincidência exata dos membros restringe sem necessidade. Para ele, o que se precisa é que os membros escolhidos de um lado **determinem** membros do outro. Ele descreve quatro relações que permitem isso: uma dimensão derivada da outra, uma mais geral que a outra, duas associadas e uma que vem da outra ao longo de um processo [@abello2002, p. 73 a 75 do PDF].

As duas posições cabem juntas. A primeira diz quando o cruzamento é válido. A segunda lembra que há mais de um jeito de chegar lá.

## Quatro graus de acordo, do mais barato ao mais caro de usar
| Grau | O que existe | O que dá para cruzar | O que custa |
|---|---|---|---|
| A mesma tabela | as duas áreas leem a mesma dimensão | qualquer atributo dela | negociar e manter um dono |
| Um recorte | uma área usa só parte dos membros ou das colunas | o que está no recorte | conferir que o recorte sai da tabela principal |
| Um nível acima | as áreas divergem no bairro e concordam na região | da região para cima | detalhe perdido |
| Uma ponte | cada área mantém a sua, com uma tabela que liga | o que a ponte cobrir, com erro | manter a ponte e declarar o erro |

A divisão é desta aula. Ela serve para uma pergunta de reunião: **de que grau esta decisão precisa?** Quase nunca é do primeiro para todos os atributos.

## A matriz registra acordos, e não tabelas
A matriz de barramento põe processos de negócio nas linhas e dimensões nas colunas. O Kimball Group recomenda lê-la nos dois sentidos: por linha, para ver se uma dimensão está bem definida para aquele processo, e por coluna, para ver onde ela precisa ser conformada. Recomenda também usá-la para combinar prioridade com a gestão, entregando uma linha por vez [@kimballmatriz].

Repare no que ela **não** diz: em que nível as áreas concordam, quem decide quando discordam e desde quando. Uma marca na célula significa "usa paciente". Não significa "usa o mesmo paciente". Uma matriz cheia de marcas pode descrever cinco cadastros diferentes.

## Vizinhos que resolvem outra coisa
- **Cadastro mestre**, em [aula:mestreerp]: decide se duas fichas são a mesma empresa. Conformar pressupõe essa resposta.
- **Modelo canônico**, em [aula:canonico]: um formato comum para mensagens entre sistemas. Aqui o acordo é sobre o que cada membro é, no momento da análise.
- **Definição de métrica**, em [aula:glossario] e [aula:semantica]: diz o que é "consulta realizada". Dois processos podem ter a dimensão perfeita e contar coisas diferentes.
- **Contexto delimitado**, em [aula:contexto2]: defende que cada área tenha o seu modelo. Conformar alguns atributos é o que permite manter os modelos separados e ainda comparar.
- **Estrela, floco e fábrica corporativa**, em [aula:estrelafloco]: discute quando negociar tudo antes ou processo por processo.

# imagine
## O mapa do metrô acerta na estação e esconde quem pinta a placa
A estação com um nome só mostra o que importa: o encontro foi combinado antes de alguém precisar dele.

A imagem engana em três pontos.

**No metrô, a estação é um lugar.** Se as placas divergem, dá para descer e olhar. Na dimensão, ninguém vê o erro na plataforma. O painel mostra "Centro" dos dois lados, e só a lista de pessoas revelaria que são outras.

**Há estações ligadas por um corredor comprido.** Os nomes são diferentes, e um túnel leva de uma à outra. É a ponte entre duas listas. Funciona, custa tempo, e em dia de obra alguém se perde.

**Alguém pinta as placas.** O passageiro nunca pensa nisso. Quando uma estação muda de nome, uma equipe troca placas, mapas e gravações. Em dados, a pergunta "quem troca as placas?" costuma ficar sem resposta até o dia da mudança.

# preveja
## O erro que aparece protege; o que não aparece decide
Na aula, `CENTRO` e `Centro` produziram linhas vazias. Muita gente aprende com isso que conformar é padronizar texto: maiúsculas, acentos, abreviações. Depois da limpeza, as linhas se encontram, e o alívio parece prova.

A limpeza resolve o encontro das **palavras**. Ela pode até piorar as coisas: antes, duas listas incompatíveis se recusavam a juntar. Depois, juntam.

## Três apostas antes de seguir
1. As duas áreas usam exatamente a mesma lista de bairros. Que chance há de a **ordem** dos bairros sair trocada no painel?
2. As áreas discordam sobre o bairro de metade dos pacientes. Ainda dá para comparar alguma coisa?
3. Uma lista comum economiza seis horas por semana somando as três áreas e custa três horas para manter. Ela vai existir?

As respostas estão nas próximas partes. A terceira é a que mais surpreende quem projeta sistemas.

# rodar
## Mesma lista de bairros, ordem trocada
Todos os casos desta aula são fictícios. A clínica registra o bairro onde o paciente **mora**. A farmácia registra o bairro onde ele **retira** o remédio. As duas colunas se chamam `bairro` e aceitam os mesmos dois valores.

::: experimento Onde se usa mais remédio por consulta?
A última coluna refaz a conta com o bairro da clínica dos dois lados.
```sql rodar
CREATE TABLE pacientes AS SELECT * FROM (VALUES
  (1, 'Lago', 'Lago', 40, 30), (2, 'Lago', 'Centro', 10, 60),
  (3, 'Centro', 'Centro', 90, 80), (4, 'Centro', 'Lago', 60, 10)
) AS t(id, bairro_clinica, bairro_farmacia, consultas, caixas);

WITH a AS (
  SELECT bairro_clinica AS bairro, sum(consultas) AS consultas
  FROM pacientes GROUP BY 1
), f AS (
  SELECT bairro_farmacia AS bairro, sum(caixas) AS caixas
  FROM pacientes GROUP BY 1
), certo AS (
  SELECT bairro_clinica AS bairro, sum(caixas) AS conformadas
  FROM pacientes GROUP BY 1
)
SELECT bairro, consultas, caixas,
  round(caixas / consultas, 2) AS razao,
  conformadas,
  round(conformadas / consultas, 2) AS razao_conformada
FROM a JOIN f USING (bairro) JOIN certo USING (bairro)
ORDER BY bairro;
```
:::

Pelo painel, o Centro usa mais remédio por consulta, 0,93 contra 0,80. Com o mesmo bairro dos dois lados, o Lago usa três vezes mais que o Centro, 1,80 contra 0,60. Os totais conferem, 200 consultas e 180 caixas. Não sobrou linha vazia. Nenhum teste de texto acusaria nada.

```svg alt="Duas linhas que se cruzam: no painel, Centro 0,93 e Lago 0,80; com o mesmo bairro dos dois lados, Lago 1,80 e Centro 0,60" legenda="À esquerda, o que o painel mostra. À direita, a conta com o mesmo bairro nos dois fatos. As linhas se cruzam: a ordem dos bairros troca."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="110" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">no painel</text><text x="290" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">mesmo bairro</text><path d="M110 36V214M290 36V214" stroke="#a9b7c6" stroke-width="2"/><path d="M110 135.6L290 47.6" stroke="#34d399" stroke-width="5" stroke-linecap="round"/><circle cx="110" cy="135.6" r="8" fill="#34d399"/><circle cx="290" cy="47.6" r="8" fill="#34d399"/><text x="98" y="151.6" fill="#34d399" font-size="16" text-anchor="end" font-weight="700">Lago 0,80</text><text x="302" y="53.599999999999994" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">Lago 1,80</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="0s" repeatCount="indefinite" path="M110 135.6L290 47.6"/></circle><path d="M110 124.2L290 153.2" stroke="#6aaeff" stroke-width="5" stroke-linecap="round"/><circle cx="110" cy="124.2" r="8" fill="#6aaeff"/><circle cx="290" cy="153.2" r="8" fill="#6aaeff"/><text x="98" y="120.16" fill="#6aaeff" font-size="16" text-anchor="end" font-weight="700">Centro 0,93</text><text x="302" y="159.2" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">Centro 0,60</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-1.5s" repeatCount="indefinite" path="M110 124.2L290 153.2"/></circle><text x="200" y="238" fill="#a9b7c6" font-size="15" text-anchor="middle">caixas por consulta</text></svg>
```

Nenhuma das áreas errou. As duas colunas têm uma boa definição, e são definições **diferentes** com o mesmo nome. O conserto começa por renomear: `bairro_moradia` e `bairro_retirada`. Só depois faz sentido perguntar qual delas a comparação deve usar.

## O cruzamento é confiável exatamente quando os membros concordam
::: teorema Condição para cruzar
Sejam $x_m$ e $y_m$ os valores dos dois fatos para o membro $m$. A linha $v$ do cruzamento mostra $X_v = \sum_{a(m)=v} x_m$ e $Y_v = \sum_{b(m)=v} y_m$. Os dois números de cada linha se referem ao mesmo grupo de membros, quaisquer que sejam $x$ e $y$, se e somente se $a = b$ em $M$.
:::
::: demonstracao
**Se** $a = b$, os conjuntos $\{m : a(m) = v\}$ e $\{m : b(m) = v\}$ são iguais para todo $v$. **Só se**: suponha $a(m) \neq b(m)$ para algum $m$. Tome fatos em que só esse membro tem valor, $x_m = y_m = 1$. A linha $a(m)$ mostra 1 e 0, a linha $b(m)$ mostra 0 e 1, e o grupo de cada lado é outro.
:::

A prova também diz por que olhar a lista de valores não serve. As funções $a$ e $b$ do experimento cobrem os mesmos dois bairros, e nenhuma soma sobre a lista percebe a diferença. Só a comparação membro a membro percebe.

## O acordo sobe na hierarquia, e nem sempre desce
Aqui está a resposta da segunda aposta, e é uma boa notícia.

::: teorema Conformidade sobe
Seja $h: V \to W$ a regra que leva cada bairro à sua região. Se $a = b$, então $h \circ a = h \circ b$. O contrário não vale: pode haver acordo na região sem acordo no bairro.
:::
::: demonstracao
Se $a(m) = b(m)$, aplicar $h$ aos dois lados mantém a igualdade. Para o contrário, tome um membro com $a(m) = $ Lago e $b(m) = $ Beira, os dois na região Leste. As regiões coincidem, e os bairros não.
:::

::: experimento Em que nível as áreas concordam?
Cada área tem a sua dimensão. A consulta compara membro a membro e conta também quem só existe de um lado.
```sql rodar
CREATE TABLE da_clinica AS SELECT * FROM (VALUES
  (1, 'Lago', 'Leste'), (2, 'Lago', 'Leste'),
  (3, 'Centro', 'Oeste'), (4, 'Centro', 'Oeste'),
  (5, 'Serra', 'Leste')
) AS t(id, bairro, regiao);
CREATE TABLE da_farmacia AS SELECT * FROM (VALUES
  (1, 'Lago', 'Leste'), (2, 'Beira', 'Leste'),
  (3, 'Centro', 'Oeste'), (4, 'Praça', 'Oeste'),
  (6, 'Serra', 'Leste')
) AS t(id, bairro, regiao);

SELECT
  count(*) FILTER (f.id IS NULL) AS so_clinica,
  count(*) FILTER (c.id IS NULL) AS so_farmacia,
  count(*) FILTER (c.id = f.id) AS comuns,
  count(*) FILTER (c.bairro = f.bairro) AS bairro_igual,
  count(*) FILTER (c.regiao = f.regiao) AS regiao_igual
FROM da_clinica AS c FULL JOIN da_farmacia AS f USING (id);
```
:::

```svg alt="Quatro pacientes: em dois, clínica e farmácia dão o mesmo bairro; nos outros dois, bairros diferentes da mesma região" legenda="Cada coluna é um paciente. Em cima do par, o bairro da clínica; embaixo, o da farmácia. Subindo para a região, a diferença desaparece."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="200" y="24" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">região: 4 de 4 concordam</text><rect x="70" y="34" width="110" height="34" rx="7" fill="#34d399"/><text x="125.0" y="57" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Leste</text><rect x="222" y="34" width="110" height="34" rx="7" fill="#34d399"/><text x="277.0" y="57" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Oeste</text><path d="M53 118L125 68" stroke="#a9b7c6" stroke-width="2"/><rect x="8" y="118" width="90" height="34" rx="7" fill="#6aaeff"/><text x="53.0" y="141" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Lago</text><rect x="8" y="166" width="90" height="34" rx="7" fill="#6aaeff"/><text x="53.0" y="189" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Lago</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0.0s" repeatCount="indefinite" path="M53 118L125 68"/></circle><text x="53" y="222" fill="#6aaeff" font-size="15" text-anchor="middle">igual</text><path d="M151 118L125 68" stroke="#a9b7c6" stroke-width="2"/><rect x="106" y="118" width="90" height="34" rx="7" fill="#6aaeff"/><text x="151.0" y="141" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Lago</text><rect x="106" y="166" width="90" height="34" rx="7" fill="#fb8b8b"/><text x="151.0" y="189" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Beira</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0.6s" repeatCount="indefinite" path="M151 118L125 68"/></circle><text x="151" y="222" fill="#fb8b8b" font-size="15" text-anchor="middle">difere</text><path d="M249 118L277 68" stroke="#a9b7c6" stroke-width="2"/><rect x="204" y="118" width="90" height="34" rx="7" fill="#6aaeff"/><text x="249.0" y="141" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Centro</text><rect x="204" y="166" width="90" height="34" rx="7" fill="#6aaeff"/><text x="249.0" y="189" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Centro</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-1.2s" repeatCount="indefinite" path="M249 118L277 68"/></circle><text x="249" y="222" fill="#6aaeff" font-size="15" text-anchor="middle">igual</text><path d="M347 118L277 68" stroke="#a9b7c6" stroke-width="2"/><rect x="302" y="118" width="90" height="34" rx="7" fill="#6aaeff"/><text x="347.0" y="141" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Centro</text><rect x="302" y="166" width="90" height="34" rx="7" fill="#fb8b8b"/><text x="347.0" y="189" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Praça</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-1.7999999999999998s" repeatCount="indefinite" path="M347 118L277 68"/></circle><text x="347" y="222" fill="#fb8b8b" font-size="15" text-anchor="middle">difere</text><text x="200" y="246" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">bairro: 2 de 4 concordam</text></svg>
```

No bairro, metade dos pacientes comuns discorda. Na região, todos concordam. A comparação por região pode ir ao ar hoje, e a do bairro espera. É a folga de que Abelló falava: rolar os dois lados até um nível comum [@abello2002, p. 73 do PDF].

Isso muda a reunião. Em vez de "precisamos unificar os bairros", a frase vira "a decisão desta semana precisa de bairro ou de região?". Se for região, o acordo já existe.

Marius-Octavian Olaru e Maurizio Vincini, da Universidade de Módena, usam a mesma estrutura para o caminho inverso. Se as duas dimensões concordam na cidade e só uma sabe a região, a região pode ser copiada para a outra. No exemplo deles, uma cidade que só existe do lado que recebe fica sem região, porque não há de onde tirar a informação [@olaru2012, p. 282, 283].

## Discordância pequena se multiplica quando os atributos se somam
Um painel cruza por bairro, faixa de idade e convênio ao mesmo tempo. Cada atributo tem 98% de acordo. Quantos membros caem na linha certa?

::: teorema Acordo conjunto
Se cada um de $k$ atributos concorda em uma fração $p_1, \dots, p_k$ dos membros, a fração que concorda em **todos** está entre $\max(0,\ 1 - \sum_i (1 - p_i))$ e $\min_i p_i$. Se as discordâncias forem independentes, ela é $\prod_i p_i$.
:::
::: demonstracao
O conjunto dos que concordam em todos está contido no dos que concordam em cada um, o que dá o teto. A fração dos que discordam em algum é no máximo a soma das frações dos que discordam em cada um, o que dá o piso. No caso independente, as probabilidades se multiplicam.
:::

::: experimento Quanto sobra com três e com seis atributos
```python rodar
from math import prod


def faixa(taxas):
    piso = max(0, 1 - sum(1 - t for t in taxas))
    return piso, prod(taxas), min(taxas)


print("atributos   piso  independente  teto")
for quantos, taxa in ((1, 0.98), (3, 0.98), (6, 0.98), (6, 0.9)):
    piso, meio, teto = faixa([taxa] * quantos)
    print(f"{quantos} a {taxa:.0%}  {piso:7.1%}{meio:12.1%}{teto:9.1%}")
```
:::

Com seis atributos a 90%, quase metade dos membros cai em alguma linha errada se as falhas forem independentes. Uma meta de "90% por atributo" parece boa em um relatório de qualidade e estraga o cruzamento que se queria fazer. A conta também sugere uma ordem de trabalho: conforme bem os poucos atributos que aparecem **juntos** nas decisões, em vez de todos mais ou menos.

# linhas
## A consulta certa tem três passos, e a data entra em dois deles
A consulta da primeira passada resume cada fato sozinho e só depois junta. O motivo de resumir antes está em [aula:joindup]. O motivo do `FULL JOIN` está no exemplo da Serra. Falta uma terceira condição, que quase nunca é escrita: os dois resumos precisam olhar a dimensão **com a mesma regra de tempo**.

::: experimento Uma tabela só, e mesmo assim não conforma
A paciente 1 se mudou em abril. As duas áreas leem a mesma tabela de versões. A clínica usa o bairro da época, e a farmácia, o de hoje.
```sql rodar
CREATE TABLE versoes AS SELECT * FROM (VALUES
  (1, 'Lago', DATE '2025-01-01', DATE '2026-04-01'),
  (1, 'Serra', DATE '2026-04-01', DATE '9999-12-31'),
  (2, 'Lago', DATE '2025-01-01', DATE '9999-12-31')
) AS t(id, bairro, inicio, fim);
CREATE TABLE consultas AS SELECT * FROM (VALUES
  (1, DATE '2026-02-10'), (1, DATE '2026-03-05'),
  (2, DATE '2026-03-09')
) AS t(id, dia);
CREATE TABLE retiradas AS SELECT * FROM (VALUES
  (1, DATE '2026-02-10', 4), (1, DATE '2026-03-05', 4),
  (2, DATE '2026-03-09', 1)
) AS t(id, dia, caixas);

WITH a AS (
  SELECT bairro, count(*) AS consultas
  FROM consultas AS c JOIN versoes AS v
    ON v.id = c.id AND dia >= inicio AND dia < fim
  GROUP BY bairro
), f AS (
  SELECT bairro, sum(caixas) AS caixas
  FROM retiradas AS r JOIN versoes AS v
    ON v.id = r.id AND fim = '9999-12-31'
  GROUP BY bairro
)
SELECT bairro, consultas, caixas
FROM a FULL JOIN f USING (bairro) ORDER BY bairro;
```
:::

A Serra aparece com 8 caixas e nenhuma consulta. Parece um bairro abandonado pela clínica. É a mesma pessoa, no mesmo dia, lida com dois relógios. Pela definição da primeira parte, $a(m) \neq b(m)$, embora a tabela seja uma só. A escolha entre as leituras é o assunto de [aula:scd]. Aqui a regra é mais curta: **escolha uma, e a mesma nos dois lados**.

## Vazio e zero dizem coisas diferentes
O `NULL` da linha sem consulta pode ter três origens. Ninguém do bairro se consultou. O bairro não é atendido pela clínica. Ou o processo ainda não mandou os dados daquele mês. Trocar tudo por zero com `coalesce` apaga a diferença.

Uma razão piora o problema. Caixas divididas por consultas, com zero embaixo, dá erro ou infinito, conforme o banco. Com `NULL`, a linha some do gráfico sem aviso. Mostre a linha e escreva o motivo em uma coluna própria.

## Medir a conformidade são três contagens
Antes de publicar um cruzamento, rode a comparação membro a membro e guarde três números por atributo:

1. **Cobertura:** que parte dos membros que aparecem nos fatos existe nas duas dimensões.
2. **Acordo:** entre os comuns, que parte tem o mesmo valor.
3. **Peso do desacordo:** que parte da **medida** está nos membros que discordam.

O terceiro número é o que decide. Dois por cento dos pacientes podem retirar 30% das caixas. No primeiro experimento desta aula, metade dos pacientes discorda, e eles carregam 70 das 180 caixas.

Alinhar por código exige que o código signifique a mesma coisa. No Brasil, a Justiça Eleitoral e o IBGE têm cada um o seu código de município, e o Tribunal Superior Eleitoral publica a lista que liga um ao outro [@tseibge]. É o quarto grau da nossa tabela, a ponte, feito por quem tem autoridade para isso. Quem cruza voto com renda usando o nome da cidade refaz, com erro, um trabalho já pronto. Philipp Ehrl, ao reconstruir a história dos municípios, encontrou só cerca de 90% de nomes únicos no país; o mais repetido existe em cinco estados [@ehrl2017, p. 221].

## A pessoa também é uma dimensão a conformar
Escolher a chave da pessoa vem antes de discutir os atributos dela. A Lei 14.534, de 2023, fez do CPF o número único e suficiente para identificar o cidadão nos bancos de dados de serviços públicos. Deu doze meses para os órgãos adotarem o número e 24 para os cadastros conversarem entre si [@lei14534, art. 1º e 9º]. O segundo prazo é o dobro do primeiro: a própria lei separa **ter** a chave de **usá-la para ligar** bases.

Quando a chave comum não existe, o trabalho muda de natureza. Na África do Sul, Eduan Kotzé e Tiffany McDonald integraram fontes de um programa público de tratamento antirretroviral. Cada fonte tinha um identificador diferente, e em algumas não havia identificador nenhum. Eles conformaram a dimensão de pacientes por ligação de registros, a técnica que estima se duas fichas são da mesma pessoa. O resultado foi o acompanhamento de cada paciente ao longo do tempo. Lemos só o resumo, que não informa a taxa de erro das ligações [@kotze2010]. O método e os seus erros são assunto de [aula:mestreerp].

## A matriz também planeja a ordem de entrega
Uma dimensão usada por $n$ processos permite $n(n-1)/2$ cruzamentos entre pares. Acertar uma dimensão de cinco processos libera dez pares; a de dois libera um. É o argumento numérico para começar por data, pessoa e lugar.

A ordem das linhas também importa. O total de trabalho é o mesmo. O que muda é quando o primeiro cruzamento útil aparece.

::: experimento Duas ordens para a mesma matriz
Cada passo entrega um processo inteiro. "Cruzamentos" soma, para cada par de processos prontos, quantas dimensões os dois têm em comum.
```python rodar
matriz = {
    "consulta": {"data", "paciente", "posto", "profissional"},
    "farmácia": {"data", "paciente", "posto", "remédio"},
    "vacina": {"data", "paciente", "posto", "lote"},
    "estoque": {"data", "posto", "remédio", "fornecedor"},
    "compra": {"data", "remédio", "fornecedor"},
}


def percurso(ordem):
    prontas, feitas, cruzam = set(), [], 0
    for processo in ordem:
        dims = matriz[processo]
        cruzam += sum(len(dims & matriz[f]) for f in feitas)
        novas = len(dims - prontas)
        prontas |= dims
        feitas.append(processo)
        yield processo, novas, len(prontas), cruzam


for ordem in ("consulta farmácia vacina estoque compra", "compra consulta vacina farmácia estoque"):
    for processo, novas, total, cruzam in percurso(ordem.split()):
        print(f"{processo:<9} novas {novas}  prontas {total}  cruzamentos {cruzam:>2}")
    print()
```
:::

Nas duas ordens, o fim é igual: sete dimensões e 23 cruzamentos. Depois de três entregas, a primeira ordem tem 9 cruzamentos, e a segunda, 5. A conta ignora o que mais pesa na vida real, que é qual pergunta alguém precisa responder primeiro. Use-a para desempatar, e não para decidir.

A primeira linha entregue paga quase todas as negociações. Um cronograma que dá o mesmo prazo a todas as linhas vai atrasar na primeira e sobrar no fim.

# quebre
## A coluna perfeita que mentia
Vila Clara é uma cidade inventada, e os números também são. A prefeitura quer abrir uma segunda farmácia pública. Joana, secretária adjunta, pede um painel: caixas retiradas por consulta, por bairro. Moacir coordena os consultórios, Dulce a farmácia e Rute a vacinação. Anahí cuida dos dados.

As listas de bairro já foram unificadas. A cobertura é de 100%, e nenhuma linha fica vazia. O Centro dispara. Moacir gosta: há um imóvel no Centro.

Anahí estranha um número. Nas retiradas, 38% dizem "Centro". Entre **os mesmos pacientes**, o cadastro da clínica diz 17%. Ela mostra a Dulce, em particular. Dulce fecha a porta: "a tela já vem com Centro. A fila dá volta no quarteirão, ninguém troca. Eu sei disso há um ano. Não põe isso no slide".

Dá para estimar o tamanho do problema. Se uma fração $d$ dos registros fica com o valor padrão, sem relação com o bairro verdadeiro, a parte observada de "Centro" é $p = c + d(1 - c)$, em que $c$ é a parte verdadeira. Então
$$ d = \frac{p - c}{1 - c} = \frac{0{,}38 - 0{,}17}{0{,}83} \approx 0{,}25 $$

Um em cada quatro registros. A fórmula é desta aula e supõe que o descuido não depende do bairro. Se a fila é maior no posto do Centro, a hipótese falha, e a estimativa também.

Aqui a teoria encontra o limite dela. O nome da coluna é igual, a lista é igual, todo valor é válido. A conformidade de **forma** está completa. O que falta é o valor ser verdadeiro. Um valor padrão que pertence à lista é o defeito mais difícil de ver, porque ele passa em todos os testes de formato.

### O que está em jogo para cada um
Dulce teme que a frase "a farmácia registra errado" caia sobre as atendentes, que fazem o que a tela e a fila permitem. Ela também sabe que ficou um ano calada. Moacir não mente: ele leu um painel que confirmava o que já queria. Joana anunciou uma data para a obra. Anahí ouviu uma confidência e tem nas mãos um número que vai decidir onde pessoas doentes farão fila.

Anahí pode publicar o painel com uma nota de rodapé. Mantém a data e a relação com Dulce, e ninguém lê a nota. Pode contar a Joana sozinha. É rápido, e ensina a todos que falar com Anahí é perigoso. O que ela não pode é deixar o número sair limpo, porque agora sabe.

Ela volta à sala de Dulce: "O número não pode sair assim, e eu não vou fingir que não vi. A tela vem preenchida: isso é defeito da tela, e não das atendentes. Queria que você contasse, com a correção já pedida. Se preferir que eu conte, conto, e digo que foi você quem explicou a causa. Só não consigo não contar. Podemos levar amanhã?"

Dulce leva. O preço é real. A farmácia atrasa dois meses, até haver registro com a tela em branco. Alguém pergunta por que ninguém falou antes. Moacir fica contrariado e passa a pedir os números com antecedência, o que dá trabalho. E a tela em branco torna a fila mais lenta: cada atendimento ganha alguns segundos, que as atendentes sentem e o painel não mostra.

**Um degrau acima.** Uma principal passa a incluir, em todo acordo de dimensão, a pergunta "qual é o valor padrão da tela?", e compara a frequência de cada valor entre as fontes. Quem dirige olha para o ano de silêncio. Dulce sabia e concluiu que falar custava mais do que calar. A próxima secretária que anunciar a data antes de ver o dado vai comprar outro silêncio igual.

## Uma lista que todos querem e ninguém mantém
O segundo problema é menos dramático e mais comum. A lista única de bairros precisa de alguém que inclua loteamento novo, decida se a Beira é bairro ou parte do Lago e avise quem usa. Rute, Moacir e Dulce concordam que ela é essencial. Nenhum dos três quer ser o dono.

A primeira explicação costuma ser falta de compromisso. Faça a conta antes.

| | Por área | As três juntas |
|---|---|---|
| Ganho com a lista em dia | 2 horas por semana | 6 horas por semana |
| Custo de quem mantém | 3 horas por semana | 3 horas por semana |
| Saldo de quem se oferece | $2 - 3 = -1$ | $6 - 3 = +3$ |

A cidade ganha três horas, e quem levanta a mão perde uma. Recusar é razoável. Dizer "a lista é de todos" não muda nenhuma célula da tabela. É a resposta da terceira aposta: do jeito que está, a lista não vai existir.

Olivia Benfeldt, John Persson e Sabine Madsen leram a governança de dados exatamente assim, como **problema de ação coletiva**: cada parte, cuidando do seu ganho de curto prazo, produz um resultado pior para todas do que a cooperação [@benfeldt2019, p. 8 do manuscrito]. Eles entrevistaram, em seis grupos, 34 pessoas de 13 prefeituras dinamarquesas. Uma das observações serve para a nossa cena: quanto mais longe a regra fica do trabalho de quem precisa segui-la, menos sentido ela parece ter [@benfeldt2019, p. 15 do manuscrito]. O artigo também resume um estudo de cadastro mestre em um governo local, em que todos reconheciam a necessidade de donos e as tarefas atribuídas eram evitadas [@benfeldt2019, p. 6 do manuscrito]. São prefeituras de um país rico, ouvidas em entrevista. O estudo mostra o mecanismo e não mede a frequência.

A economia da informação chegou perto antes. Van Alstyne, Brynjolfsson e Madnick escreveram, em 1993, que muitos esforços de centralizar e padronizar dados falham porque às áreas falta incentivo ou falta autonomia; lemos só o resumo [@vanalstyne1993].

Se o problema é a conta, a solução mexe na conta:

- **Pagar quem mantém.** Joana tira três horas de outra tarefa de Rute, por escrito. Dizer que ela "ajuda com a lista" sem tirar nada é só mudar quem perde.
- **Dar a lista a quem já precisa dela mais.** Se a vacinação já presta contas por bairro, o custo extra de Rute é menor que três horas.
- **Encolher o acordo.** Se a decisão precisa de região, a lista de regiões tem cinco linhas e muda uma vez em anos. O dono dela trabalha dez minutos por mês.

A terceira costuma ser esquecida, e é a que o teorema da conformidade que sobe permite.

Quem desenha serviços conhece o mesmo impasse. Quando quase todos precisam escrever na mesma tabela, Neal Ford e colegas sugerem dar a um só serviço a escrita, e os outros lhe mandam pedidos [@ford2021, p. 252]. A lista de bairros funciona igual: uma pessoa altera, e as outras pedem.

```svg alt="Quem se oferece ganha 2 e gasta 3, saldo menos 1; as três áreas juntas ganham 6 e gastam 3, saldo mais 3" legenda="Vermelho é custo, verde é ganho. O conjunto ganha e quem levanta a mão perde. Por isso a lista espera, sem que ninguém esteja de má vontade."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><text x="14" y="24" fill="#a9b7c6" font-size="15" text-anchor="start">horas por semana, com a lista em dia</text><path d="M200 38V196" stroke="#a9b7c6" stroke-width="2"/><rect x="200" y="44" width="56" height="28" fill="#34d399"/><rect x="116" y="44" width="84" height="28" fill="#fb8b8b"/><text x="228" y="64" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">+2</text><text x="158" y="64" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">−3</text><text x="210" y="96" fill="#fb8b8b" font-size="18" text-anchor="start" font-weight="700">saldo −1</text><text x="190" y="96" fill="#e6edf3" font-size="15" text-anchor="end">quem se oferece</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-0s" repeatCount="indefinite" path="M116 77H256"/></circle><rect x="200" y="122" width="168" height="28" fill="#34d399"/><rect x="116" y="122" width="84" height="28" fill="#fb8b8b"/><text x="284" y="142" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">+6</text><text x="158" y="142" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">−3</text><text x="210" y="174" fill="#34d399" font-size="18" text-anchor="start" font-weight="700">saldo +3</text><text x="190" y="174" fill="#e6edf3" font-size="15" text-anchor="end">as três juntas</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-1s" repeatCount="indefinite" path="M116 155H368"/></circle><text x="158" y="216" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">custo</text><text x="260" y="216" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">ganho</text></svg>
```

::: exercicio A reunião da lista
Joana diz: "a lista é importante demais para ter um dono só, então fica com as três áreas". Escreva o que você responde, em até cinco frases, sem usar as palavras "governança" e "responsabilidade".
:::
::: solucao
Uma versão: "Concordo que as três usam. Se ficar com as três, na semana em que surgir um loteamento, cada uma vai achar que outra incluiu. Proponho a Rute, que já presta conta por bairro, com três horas por semana tiradas do relatório de estoque, que o Moacir assume. Dulce e Moacir podem contestar uma mudança em cinco dias, e você desempata. Em três meses, a gente vê se foram mesmo três horas."

**Correção, de 0 a 5.** Mostra o que acontece em uma semana concreta, em vez de citar um princípio (1). Dá um nome e tira trabalho de algum lugar (2). Diz como quem não é dono contesta (1). Marca quando rever (1). Se a proposta usa o tempo de alguém ausente da sala, perde um ponto: combine antes.
:::

## A ponte guarda o total e inventa a divisão
A farmácia escrevia "Lagoa", e a lista nova separa Lago e Beira. Uma ponte com pesos reparte: 70% para um, 30% para outro.

::: experimento Dois defeitos, um só acusado
```sql rodar
CREATE TABLE antes AS SELECT * FROM (VALUES
  ('Lagoa', 100), ('Centro', 80), ('Serra', 20)
) AS t(bairro, caixas);
CREATE TABLE ponte AS SELECT * FROM (VALUES
  ('Lagoa', 'Lago', 0.7), ('Lagoa', 'Beira', 0.3),
  ('Centro', 'Centro', 1.0)
) AS t(de, para, peso);

SELECT para, sum(caixas * peso) AS caixas
FROM antes JOIN ponte ON de = bairro
GROUP BY para ORDER BY para;

SELECT bairro, caixas, coalesce(sum(peso), 0) AS peso_total
FROM antes LEFT JOIN ponte ON de = bairro
GROUP BY bairro, caixas
HAVING abs(coalesce(sum(peso), 0) - 1) > 0.001;
```
:::

A primeira consulta soma 180 onde havia 200. A Serra não estava na ponte e sumiu sem erro. A segunda consulta a encontra: cada origem precisa ter pesos que somem 1.

Cynthia Huang formalizou essas conferências em um artigo ainda sem revisão por pares. A ponte é uma relação com pesos. Ela preserva o total quando os pesos de cada origem somam 1, e isso só vale se todas as origens estiverem cobertas [@huang2024, p. 5]. Ela avisa também que uma junção comum descarta em silêncio a chave que falta [@huang2024, p. 8].

O segundo defeito nenhuma consulta acusa. **De onde veio o 70%?** Com 50%, o total continuaria certo, e o Lago teria 50 caixas em vez de 70. Huang insiste nesse ponto: repartir uma categoria em várias é estimar o que teria sido registrado, e não arrumar dado [@huang2024, p. 1, 2]. O peso é uma hipótese com cara de tabela. Ele merece fonte, data e uma segunda versão, para ver se a decisão muda.

```svg alt="Lagoa, com 100, se reparte em Lago 70 e Beira 30; Centro passa inteiro; Serra, com 20, não tem ligação e some" legenda="A espessura é o peso. O total cai de 200 para 180 porque a Serra ficou sem ligação. Os pesos 0,7 e 0,3 são uma hipótese, e nenhuma soma os confere."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="64" y="24" fill="#a9b7c6" font-size="16" text-anchor="middle" font-weight="700">antes: 200</text><text x="336" y="24" fill="#a9b7c6" font-size="16" text-anchor="middle" font-weight="700">depois: 180</text><path d="M122 70C190 70 200 56 278 56" fill="none" stroke="#facc15" stroke-width="9" opacity=".6"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.8s" begin="-0s" repeatCount="indefinite" path="M122 70C190 70 200 56 278 56"/></circle><text x="244" y="44" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">0,7</text><path d="M122 70C190 70 200 106 278 106" fill="none" stroke="#facc15" stroke-width="4" opacity=".6"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.8s" begin="-.8s" repeatCount="indefinite" path="M122 70C190 70 200 106 278 106"/></circle><text x="244" y="94" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">0,3</text><path d="M122 140C190 140 200 156 278 156" fill="none" stroke="#6aaeff" stroke-width="11" opacity=".6"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.8s" begin="-1.4s" repeatCount="indefinite" path="M122 140C190 140 200 156 278 156"/></circle><text x="244" y="144" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">1</text><rect x="8" y="52" width="114" height="36" rx="7" fill="#facc15"/><text x="65" y="76" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Lagoa 100</text><rect x="8" y="122" width="114" height="36" rx="7" fill="#6aaeff"/><text x="65" y="146" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Centro 80</text><rect x="8" y="192" width="114" height="36" rx="7" fill="#fb8b8b"/><text x="65" y="216" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Serra 20</text><rect x="278" y="38" width="114" height="36" rx="7" fill="#34d399"/><text x="335" y="62" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Lago 70</text><rect x="278" y="88" width="114" height="36" rx="7" fill="#34d399"/><text x="335" y="112" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Beira 30</text><rect x="278" y="138" width="114" height="36" rx="7" fill="#34d399"/><text x="335" y="162" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Centro 80</text><path d="M122 210H168" stroke="#fb8b8b" stroke-width="4" stroke-dasharray="6 5"/><text x="178" y="215" fill="#fb8b8b" font-size="15" text-anchor="start">fora da ponte: some</text></svg>
```

## Quando conformar custa mais do que vale
Dale Goodhue, Michael Wybo e Laurie Kirsch concluíram, em um modelo de 1992, que os benefícios de integrar dados superam os custos só em certas situações, e provavelmente não para todos os dados. Lemos só o resumo [@goodhue1992]. A aula [aula:glossario] trata do estudo.

Três sinais de que o acordo não vale a reunião:

- **Ninguém cruza.** A matriz tem marca em uma linha só. Deixe com quem usa.
- **As definições servem a leis ou contratos diferentes.** O domicílio eleitoral e o endereço de entrega não vão coincidir, e não deveriam. Dê dois nomes.
- **O acordo destrói a diferença útil.** A farmácia separa "Beira" porque a moto de entrega faz outra rota. Uma lista única que funde os dois bairros melhora o painel de Joana e piora o trabalho de todo dia. Guarde o detalhe na farmácia e some no painel.

O último caso é o mais injusto, porque o custo cai em quem não estava na reunião. Antes de fundir dois valores, pergunte a quem os separou o que ele deixa de conseguir fazer.

# agora
## O termo de acordo de uma dimensão cabe em uma página
Preencha um por dimensão que aparece em mais de um processo. O exemplo é o de Vila Clara.

| Item | Resposta |
|---|---|
| Dimensão e atributo | paciente, bairro de **moradia** |
| Uma frase que decide casos | "o bairro da última conta de luz ou declaração mostrada no balcão" |
| Nível em que já concordamos | região; bairro só a partir de março |
| Regra de tempo nos painéis comuns | bairro na data do atendimento |
| Valor padrão da tela | nenhum; "não informado" é uma opção visível |
| Quem muda a lista | Rute, com 3 horas por semana tiradas do relatório de estoque |
| Como contestar | mensagem a Rute, resposta em 5 dias, Joana desempata |
| Quem precisa saber de uma mudança | atendimento, farmácia, painel da secretaria |
| O que continua diferente de propósito | a farmácia separa Beira, por causa da rota |

A linha mais importante é a última. Um acordo que só lista o que ficou igual esconde as diferenças legítimas, e elas voltam como "erro" seis meses depois.

## Exercícios do básico ao de qualificação
::: exercicio Quanto vale cada coluna?
Uma matriz tem data em 6 processos, cliente em 4, produto em 3 e transportadora em 1. Quantos pares de processos cada dimensão permite cruzar? Que dimensão você deixa de negociar?
:::
::: solucao
Pela fórmula $n(n-1)/2$: data, 15; cliente, 6; produto, 3; transportadora, 0. A transportadora fica com quem a usa, sem reunião, até outro processo precisar dela.

O número mede possibilidade, e não valor. Se a decisão do trimestre é sobre produto, os três pares dele valem mais que os quinze da data.
:::

::: exercicio De que grau esta decisão precisa?
Diga o grau de acordo mais barato que serve: (a) comparar o gasto por região com o do ano passado; (b) avisar cada paciente que tem consulta e remédio a retirar no mesmo dia; (c) comparar vacinação com dados de outro município, que usa outra lista de faixas de idade; (d) mostrar um total único por mês à câmara.
:::
::: solucao
(a) Um nível acima: o acordo na região é suficiente. (b) A mesma tabela, ou pelo menos a mesma chave de pessoa, porque a ação é sobre cada paciente. Um erro aqui manda mensagem de saúde à pessoa errada. (c) Uma ponte entre faixas, com peso declarado como estimativa, ou faixas mais largas que caibam nas duas listas. (d) Só a data. É a dimensão conformada de que ninguém se lembra, e ainda assim confira se os dois lados fecham o mês no mesmo dia.
:::

::: exercicio A região que não é função do bairro
O teorema da conformidade que sobe usou uma regra $h$ que dá **uma** região a cada bairro. Escreva a consulta que acha bairros que quebram a regra na dimensão abaixo. O que acontece com o total por região se ninguém percebe?
:::
::: solucao
```sql rodar
CREATE TABLE dim_paciente AS SELECT * FROM (VALUES
  (1, 'Lago', 'Leste'), (2, 'Lago', 'Leste'),
  (3, 'Praça', 'Oeste'), (4, 'Praça', 'Leste'),
  (5, 'Serra', NULL)
) AS t(id, bairro, regiao);

SELECT bairro, count(DISTINCT regiao) AS regioes,
  count(*) FILTER (regiao IS NULL) AS sem_regiao
FROM dim_paciente
GROUP BY bairro
HAVING count(DISTINCT regiao) <> 1 OR sem_regiao > 0
ORDER BY bairro;
```
O total por região continua somando certo, porque cada paciente tem uma região só. O que quebra é a subida: quem parte do total por bairro não consegue chegar ao total por região, e dois painéis montados em níveis diferentes vão divergir na Praça. A dependência entre bairro e região é a de [aula:normal].
:::

::: exercicio Quanto o peso inventado decide?
No exemplo da ponte, a farmácia nova vai para o bairro com mais caixas entre Lago (70% das 100 de Lagoa) e Serra (20 caixas), mais 45 caixas que o Lago recebe de outra fonte e 90 que a Serra recebe. A partir de que peso para o Lago a decisão muda? O que você escreve no painel?
:::
::: solucao
Lago tem $100w + 45$, e Serra tem $20 + 90 = 110$. O Lago vence quando $100w + 45 > 110$, isto é, $w > 0{,}65$. Com o peso de 0,70, ele vence por 5 caixas. A decisão está pendurada em cinco pontos percentuais de uma estimativa.

No painel: "O Lago passa a Serra se mais de 65% das retiradas antigas de Lagoa forem de lá. Usamos 70%, de uma contagem de duas semanas em março." Antes de decidir, vale uma amostra maior, porque a pergunta certa agora é a do peso.
:::

::: exercicio Listas iguais, acordo nenhum
Prove que, para qualquer $n \ge 2$ membros e dois valores, existem funções $a$ e $b$ com a mesma lista de valores que discordam em **todos** os membros. O que isso diz sobre um teste que compara só valores distintos?
:::
::: solucao
Divida os membros em dois grupos não vazios, o que é possível com $n \ge 2$. Faça $a = $ Lago no primeiro e Centro no segundo, e $b$ ao contrário. As duas funções usam os mesmos dois valores, e $a(m) \neq b(m)$ para todo $m$.

O teste de valores distintos dá "igual" para acordo de 100% e para acordo de 0%. Ele serve para achar grafias diferentes. Não informa nada sobre o acordo.
:::

::: exercicio Nível de qualificação: duas cooperativas e um painel nacional
Uma central fictícia reúne 11 cooperativas de leite e quer comparar preço pago ao produtor e qualidade do leite por município. (1) Nove usam código oficial de município; duas usam nome digitado. (2) A dona de uma das duas diz, em particular, que mistura municípios vizinhos porque o caminhão recolhe em rota. (3) Uma cooperativa registra o município da **fazenda**, outra o do **tanque** onde o leite é resfriado. (4) A central promete aos produtores um ranking em 40 dias. (5) Há R\$ 60 mil e duas pessoas. (6) O contrato com as cooperativas proíbe mostrar preço de produtor identificável, e há municípios com um produtor só.

Decida o que publicar em 40 dias, o que adiar e quem mantém a lista. Diga o que perguntaria antes.
:::
::: solucao
**O que está escondido no pedido.** Um ranking por município precisa de acordo no município, e três coisas o impedem. O nome digitado é defeito de forma, com conserto conhecido. Fazenda e tanque são duas definições legítimas. A mistura por rota é valor falso com forma perfeita, contado em confiança.

**Em 40 dias.** Publicar por **região**, onde fazenda e tanque quase sempre coincidem, depois de medir esse "quase". Mostrar preço e qualidade lado a lado, sem ranking. Esconder grupos com poucos produtores; a regra e o número mínimo saem do contrato e do jurídico, e não da equipe.

**Adiar.** O município, até existirem dois campos com nomes diferentes. Para a comparação de qualidade, o tanque faz sentido, porque é onde a amostra é tirada. Para a de preço, a fazenda.

**A confidência.** Voltar à dona antes de publicar qualquer coisa por município. A causa é a rota, e a saída honrosa é registrar a rota como ela é: "recolhido em 3 municípios". Ela conta, ou autoriza contar a causa. Publicar por região reduz a pressão, e não elimina o dever de avisar a central que o município dela não serve.

**A lista.** O código oficial já tem dono fora da central. O trabalho interno é ligar fazenda e tanque a ele. Pagar horas a uma das nove que já usa o código custa menos do que criar uma equipe.

**Perguntaria antes.** Que decisão o ranking muda? Quem perde com ele? Em quantos municípios há menos de cinco produtores?

**Correção, de 0 a 10.** Separa forma, definição e valor falso (3). Escolhe um nível em que o acordo existe e o mede (2). Protege o produtor identificável sem inventar a regra (2). Trata a confidência com respeito e sem segredo inútil (2). Questiona o ranking (1). Quem entrega o ranking por município com nota de rodapé fica abaixo de 4.
:::

## Uma pesquisa pequena, com dados que você já tem
**Pergunta.** Em dois processos que compartilham uma dimensão, que parte da medida está em membros sobre os quais eles discordam?

**Método.** Escolha dois processos e três atributos. Compare membro a membro e calcule cobertura, acordo e peso do desacordo. Refaça um painel existente com cada uma das versões e conte quantas linhas trocam de posição.

**Ameaças à validade.** Os membros que existem dos dois lados podem ser os mais bem cuidados, e o acordo entre eles parecerá alto demais. Relate a cobertura sempre ao lado. Se o painel não muda de ordem, isso também é resultado: talvez a reunião de conformidade não precise acontecer.

# lembrar
## O que é prova, o que é observação e o que é escolha
**Provado aqui:** o cruzamento é confiável para quaisquer valores só quando as duas áreas põem cada membro no mesmo lugar; o acordo sobe na hierarquia e nem sempre desce; discordâncias pequenas em vários atributos têm um piso e um teto juntas.

**Observado por outros:** pessoas de treze prefeituras dinamarquesas descrevem a dificuldade de cooperar em torno do dado [@benfeldt2019]; uma equipe sul-africana conformou pacientes sem identificador comum [@kotze2010].

**Escolha:** o nível do acordo, o dono da lista e o que continua diferente de propósito.

**Até onde lemos.** Das 16 obras desta aula, cinco foram lidas só no resumo: as de Cabibbo e Torlone, Kotzé e McDonald, Goodhue e colegas, Van Alstyne e colegas, e Cuzzocrea. As páginas do Kimball Group são curtas e vêm de quem ensina o método. Não encontramos, nesta busca, um estudo que meça quanto as empresas ganham com dimensões conformadas em comparação com quem não as tem.

## O debate: combinar antes ou ligar depois?
::: debate Conformar na origem ou construir pontes
**Combinar antes.** Quem define a dimensão uma vez a reusa em cada fato novo. O Kimball Group promete consistência e menos custo de desenvolvimento no futuro [@kimballconforme]. A promessa supõe que as áreas aceitem negociar e que o acordo dure.

**Ligar depois.** Data marts já existem, empresas se fundem, órgãos têm leis próprias. Cabibbo e Torlone partem daí [@cabibbo2004], e Abelló amplia as relações que permitem cruzar [@abello2002]. O custo aparece em pontes para manter e em erros para declarar.

**A leitura da aula.** Os dois lados descrevem momentos. Para uma dimensão que nasce agora, combine antes, no nível mais alto que resolva. Para duas que já existem, meça o acordo, publique onde ele existe e construa ponte só para o que uma decisão pedir.
:::

## Problemas em aberto
::: aberto Quem propõe o mapeamento, uma pessoa ou um modelo?
Huang aponta que modelos de linguagem podem propor ligações entre classificações, e que a estrutura da ponte permite conferir se a proposta é válida na **forma** [@huang2024, p. 13]. A cena de Vila Clara mostra o que essa conferência não alcança: uma ponte de forma perfeita pode ligar valores falsos. **Como investigar:** pedir a um modelo e a duas pessoas do setor que liguem as mesmas cem categorias, e comparar com um registro conferido caso a caso. **Ameaça:** se as pessoas virem a sugestão antes, a concordância sobe sem que o acerto suba.
:::

::: aberto Cruzar sem revelar
Alfredo Cuzzocrea trata o cruzamento de fatos junto com a proteção da privacidade, em dados de saúde pública; lemos só o resumo [@cuzzocrea2025]. Quanto mais atributos conformados, maior a chance de reconhecer alguém. **Como investigar:** contar, a cada atributo que se conforma, quantos grupos do painel ficam com menos de cinco pessoas. **Dado:** qualquer dimensão de pessoas da sua empresa, com autorização de quem responde pela proteção de dados. O assunto continua em [aula:anonimo].
:::

## O que faria esta aula mudar de conselho
- Um estudo comparado que mostre retorno alto da negociação completa antes do primeiro painel.
- Uma mudança no custo de manter: se a lista passa a vir pronta de uma fonte oficial, o problema do dono encolhe.
- Evidência de que as pontes erram pouco no seu setor. Aí o acordo prévio vira luxo.

## Para a segunda-feira
Escolha o painel que cruza duas áreas e tem mais leitores. Pegue vinte membros ao acaso e compare o atributo principal nos dois sistemas. Se todos concordarem, olhe a frequência de cada valor e procure um que apareça demais. Depois pergunte, sem pressa, a quem digita: "o que você faz quando não sabe?".
