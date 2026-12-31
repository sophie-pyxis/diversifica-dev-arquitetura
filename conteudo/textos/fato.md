# ideia
## Três tabelas guardam três relações com o tempo
A parte curta deu um exemplo de cada tipo. Aqui eles ganham uma definição, porque a diferença não está nas colunas. Está em *quando* nasce uma linha.

::: definicao Transação, foto periódica e foto acumulada
Considere um processo que se observa ao longo do tempo.
- Na tabela de **transação**, a linha é um acontecimento em um instante $t$. Ela nasce quando algo ocorre e não muda depois.
- Na **foto periódica**, a linha é um par (coisa, período), e guarda como a coisa estava no fim do período ou o que se somou durante ele. Ela nasce quando o relógio manda, tenha ocorrido algo ou não.
- Na **foto acumulada**, a linha é uma execução do processo, do começo ao fim. Ela nasce no primeiro marco e é alterada a cada marco seguinte.
:::

| | Transação | Foto periódica | Foto acumulada |
|---|---|---|---|
| O que cria a linha | um fato no mundo | o calendário | o começo do processo |
| A linha muda? | não | não | sim, a cada etapa |
| O que significa não haver linha | nada aconteceu, ou a carga falhou | a carga falhou | o processo não começou |
| Pergunta natural | o que houve? | como estava? | quanto levou? |

A terceira linha da tabela é a que mais se esquece. O silêncio quer dizer coisas diferentes em cada uma. É por isso que o Kimball Group descreve a foto periódica como uniformemente densa: põe-se a linha mesmo no período parado, com zero ou nulo [@kimballperiodica]. E descreve a transação como densa ou esparsa, porque só há linha se houve medição [@kimballtransacao].

Quem formaliza chega ao mesmo lugar por outro caminho. Karayannidis classifica as tabelas pela forma do identificador. O evento é "coisa e instante". A foto é o conjunto completo de um instante, e a condição extra que ele exige dela é justamente a **cobertura**: todas as coisas presentes em cada foto [@karayannidis2026, p. 22-24]. Ele avisa que essa condição não se deduz das colunas: é declarada, e quem a cumpre é a carga [@karayannidis2026, p. 25].

## A contabilidade já separava estoque de fluxo
Economistas usam há muito tempo a mesma divisão. O Sistema de Contas Nacionais, a norma internacional em que se apoia o cálculo do PIB, chama de **estoque** uma posição em um instante, e lembra que ele resulta do acúmulo de transações e de outros fluxos anteriores [@sna2008, p. 39]. Lemos a edição de 2008.

A palavra "outros" merece atenção. A norma não diz que o estoque é a soma das transações. Diz que há mais coisas que mudam o estoque, como a perda em um desastre ou uma mudança de preço. Quem monta uma foto e uma tabela de transações encontra a mesma sobra. Na estação da parte curta, são as bicicletas que a equipe move de caminhão e ninguém registra.

Isso separa duas espécies de foto periódica, que os manuais às vezes põem sob o mesmo nome:

| Espécie | Exemplo | Soma ao longo do tempo? |
|---|---|---|
| Foto de **nível** | bicicletas no pátio à noite; saldo no fim do dia | não |
| Foto de **total do período** | retiradas do dia; vendas do mês | sim |

O texto do Kimball Group fala de uma linha que *resume muitos eventos do período* [@kimballperiodica], o que é a segunda espécie. O exemplo mais famoso da área, o saldo, é da primeira. As duas podem morar na mesma linha, com o mesmo grão. Cada coluna precisa dizer de que espécie é.

## Do fluxo sai o estoque, e do estoque só sai a diferença
::: teorema Somar e subtrair desfazem um ao outro
Seja $S_t$ o nível no fim do dia $t$ e $F_t$ a soma de tudo o que mudou o nível durante o dia $t$. Então
$$ S_t = S_0 + \sum_{i=1}^{t} F_i \qquad\text{e}\qquad F_t = S_t - S_{t-1} $$
De $S_0$ e dos fluxos se obtém toda a série de fotos. Da série de fotos se obtém a soma líquida de cada dia, e nada além dela.
:::
::: demonstracao
A segunda igualdade é a definição de $F_t$. Somando-a de 1 até $t$, os termos do meio se cancelam e sobra $S_t - S_0$, que é a primeira. Para a última frase, note que dois dias com o mesmo $F_t$, um com 5 entradas e 5 saídas e outro sem movimento, produzem a mesma foto.
:::

Budiu e colegas construíram sobre essa ideia uma teoria para manter consultas atualizadas. Eles chamam as duas operações de integração e diferenciação, dizem que uma é a inversa da outra e escrevem a transação como a diferença entre duas fotos do banco [@budiu2023, p. 1]. A teoria deles vale para tabelas inteiras, e não só para números.

```sql rodar
CREATE TABLE movimento AS SELECT * FROM (VALUES
  (1, 4), (2, -2), (4, 3), (4, -3), (5, -1)) AS t(dia, muda);

WITH fluxo AS (
  SELECT d.dia, count(m.dia) AS eventos,
         coalesce(sum(m.muda), 0) AS liquido
  FROM range(1, 6) AS d(dia)
  LEFT JOIN movimento AS m ON m.dia = d.dia
  GROUP BY d.dia)
SELECT dia, eventos, liquido,
       10 + sum(liquido) OVER (ORDER BY dia) AS foto
FROM fluxo ORDER BY dia;
```

Compare os dias 3 e 4. A foto é a mesma, 12, e o líquido é zero nos dois. No dia 3, ninguém passou pela estação. No dia 4, saíram três bicicletas e entraram três. Quem só tem a foto não distingue uma praça vazia de uma praça cheia de gente.

## Há fatos sem número e fatos com prazo de validade
**Fato sem medida.** Uma aula assistida não tem valor a somar. Mesmo assim merece uma linha: aluno, turma, dia. O Kimball Group chama essa tabela de *factless*, "sem fato", e mostra o seu melhor uso, que é achar o que **não** aconteceu [@kimballsemfato]. São duas tabelas: a das possibilidades e a do que houve. A resposta é a diferença.

```sql rodar
CREATE TABLE inscrita AS SELECT * FROM (VALUES
  ('Ana', 'violão'), ('Bia', 'violão'), ('Caio', 'canto'))
  AS t(pessoa, turma);
CREATE TABLE presenca AS SELECT * FROM (VALUES
  ('Ana', 'violão', 1), ('Caio', 'canto', 1), ('Ana', 'violão', 2),
  ('Bia', 'violão', 2)) AS t(pessoa, turma, semana);

SELECT s.semana, i.pessoa AS faltou
FROM inscrita AS i CROSS JOIN range(1, 3) AS s(semana)
ANTI JOIN presenca AS p
  ON p.pessoa = i.pessoa AND p.semana = s.semana
ORDER BY 1, 2;
```

**Fato com período.** Quando o nível muda pouco, a foto diária grava a mesma coisa centenas de vezes. O Kimball Group admite, para casos isolados, uma linha com início e fim de vigência [@kimballperiodo]. É a técnica de [aula:scd] aplicada a uma medida. "Veja rodar" faz a conta de quanto ela poupa.

## Vizinhos com que os três se confundem
- **Registro de mudanças do banco.** Diz que a linha de uma tabela mudou, e não o que aconteceu no negócio. Veja [aula:cdc].
- **Tópico de eventos.** É um jeito de transportar transações, com prazo para sumir. Veja [aula:logkafka].
- **Snapshot do dbt.** Guarda versões de uma linha mutável, e tem o nome da foto sem ser uma foto de todas as coisas. Veja [aula:snapshot].
- **Versão antiga da tabela.** Voltar no tempo devolve o que a tabela dizia, e isso dura enquanto os arquivos velhos durarem. Veja [aula:viagem].

# imagine
## A catraca, a câmera e a ficha, e quem cuida de cada uma
A cena acerta a divisão: aconteceu, estava, levou. Ela engana em três pontos.

**A catraca não vê tudo.** Ela anota quem retira. A bicicleta que a van leva para outra praça não passa por ela. A câmera, à noite, mostra uma a menos. Quando as duas discordam, a primeira ideia é que uma está quebrada. Muitas vezes, as duas funcionam e falta um terceiro registro.

**A câmera tem hora.** Fotografa à noite, com o pátio quieto. Às 8h, a estação pode ter ficado sem bicicleta nenhuma. Quem escolhe a hora da foto escolhe o que ela esconde.

**A ficha tem dono.** Catraca e câmera são máquinas. A ficha é preenchida por gente que tem prazo. A data de saída é escrita por quem é cobrado por ela. "Quebre de propósito" mostra no que isso dá, sem que ninguém precise mentir.

# preveja
## Um nível aceita quatro resumos, e eles respondem a perguntas diferentes
Uma oficina deve 900 ao fornecedor durante quase todo o mês. No dia 29, paga 800. O relatório mensal traz um número só. Qual?

```sql rodar
CREATE TABLE saldo AS
SELECT dia, CASE WHEN dia <= 28 THEN 900 ELSE 100 END AS devido
FROM range(1, 31) AS t(dia);

SELECT sum(devido) AS soma,
       round(avg(devido)) AS media,
       max(devido) AS maior,
       max(devido) FILTER (WHERE dia = 30) AS ultimo
FROM saldo;
```

| Resumo | Valor | Serve para |
|---|---|---|
| último | 100 | dizer quanto se deve agora |
| média | 847 | calcular juros, dimensionar limite |
| maior | 900 | saber quanto o caixa precisou aguentar |
| soma | 25.400 | nada, sozinha |

O último é o que as pessoas pedem, e é o que mais depende da data. Quem só mostra o fim do mês pode pagar no dia 29 e parecer sem dívida o ano inteiro. Não é preciso supor má-fé: talvez o salário dos clientes caia no dia 28. Mostre a média ao lado do último, e a pergunta aparece sozinha.

A soma parece inútil, e é metade de uma conta boa. São 25.400 "reais vezes dias". Dividida pelos 30 dias, vira a média.

::: teorema A média certa pesa pelo tempo
Se o nível vale $s_i$ durante $d_i$ dias, a média no tempo é
$$ \frac{\sum_i s_i\, d_i}{\sum_i d_i} $$
Ela coincide com a média das fotos quando há exatamente uma foto por dia. Se as fotos têm intervalos desiguais, a média simples delas pesa demais os trechos com muitas fotos.
:::
::: demonstracao
Com uma foto por dia, o valor $s_i$ aparece $d_i$ vezes. A soma das fotos é $\sum_i s_i d_i$, e o número delas é $\sum_i d_i$. Com intervalos desiguais, o valor $s_i$ aparece $n_i$ vezes, e a média das fotos é $\sum_i s_i n_i / \sum_i n_i$, que só coincide com a do tempo para quaisquer valores se $n_i$ for proporcional a $d_i$.
:::

O caso prático: o sistema fotografa todo dia útil e pula o fim de semana. O saldo de sexta deveria pesar três dias, e pesa um.

## Aditiva, semiaditiva e não aditiva: a pergunta é "ao longo de quê?"
O Kimball Group classifica as medidas em três: as que somam em qualquer dimensão, as que somam em algumas, como o saldo, e as que não somam, como uma razão. Para estas, manda guardar o numerador e o denominador [@kimballaditiva]. Horner, Song e Chen propuseram, em 2004, uma classificação mais detalhada e pediram que ela fosse guardada como metadado, para barrar a consulta errada antes de rodar [@horner2004]. Lemos o resumo.

Simon e colegas dão um exemplo que ajuda a prever. A população de várias cidades soma dentro de um ano, e não entre anos, porque os mesmos moradores seriam contados de novo. A taxa de desemprego das cidades não soma nem tem média simples em direção nenhuma [@simon2021, p. 2].

Antes de escrever `sum`, pergunte duas coisas da coluna:
1. **Se eu olhar o mesmo lugar amanhã, posso encontrar as mesmas coisas?** Se sim, ela não soma no tempo.
2. **Ela já é o resultado de uma divisão?** Se sim, procure as duas partes.

Bicicletas no pátio: sim e não. Retiradas do dia: não e não. Ocupação em porcentagem: sim e sim. Por que a média das médias erra é assunto de [aula:groupby], e publicar a regra em um lugar só, de [aula:semantica].

# rodar
## As três tabelas medem a mesma área
As três respostas parecem independentes. Quando nenhum registro se perde, elas estão presas umas às outras por uma igualdade.

::: teorema A conta que liga as três
Tome um período que começa e termina com a oficina vazia. Um conserto que entra no dia $a$ e sai no dia $b$ aparece nas fotos dos dias $a, a+1, \dots, b-1$. Então
$$ \underbrace{\sum_{t} S_t}_{\text{fotos}} \;=\; \underbrace{\sum_{k} (b_k - a_k)}_{\text{fichas}} \;=\; \underbrace{\sum_{\text{saídas}} t \;-\; \sum_{\text{entradas}} t}_{\text{transações}} $$
:::
::: demonstracao
Monte uma grade com uma linha por conserto e uma coluna por dia. Pinte a casa quando o conserto está na oficina naquela noite. Somar por coluna dá as fotos. Somar por linha dá a duração de cada ficha. As casas pintadas são as mesmas. A última igualdade é a soma das durações com os dias de saída e de entrada separados.
:::

```sql rodar
CREATE TABLE ficha AS SELECT * FROM (VALUES
  (1, 1, 4), (2, 2, 7), (3, 2, 3), (4, 5, 8))
  AS t(conserto, entrada, saida);
CREATE TABLE transacao AS
  SELECT conserto, entrada AS dia, 1 AS muda FROM ficha
  UNION ALL SELECT conserto, saida, -1 FROM ficha;
CREATE TABLE foto AS
  SELECT d.dia, coalesce(sum(t.muda), 0) AS na_oficina
  FROM range(1, 9) AS d(dia)
  LEFT JOIN transacao AS t ON t.dia <= d.dia GROUP BY d.dia;

SELECT string_agg(na_oficina::INT, ' ' ORDER BY dia) AS fotos
FROM foto;
SELECT (SELECT sum(na_oficina) FROM foto) AS pelas_fotos,
       (SELECT sum(saida - entrada) FROM ficha) AS pelas_fichas,
       (SELECT -sum(dia * muda) FROM transacao)
         AS pelas_transacoes;
```

```svg alt="Grade com quatro consertos e oito dias. As casas pintadas somam 3, 5, 1 e 3 por linha e 1, 3, 2, 1, 2, 2, 1 e 0 por coluna; os dois totais são 12" legenda="Cada casa pintada é um conserto na oficina em uma noite. Some à direita e terá as fichas. Some embaixo e terá as fotos. As casas são as mesmas, e o total também."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="12" y="22" fill="#a9b7c6" font-size="15" text-anchor="start">conserto</text><text x="388" y="22" fill="#facc15" font-size="15" text-anchor="end">dias na oficina</text><text x="24" y="56" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">1</text><rect x="44" y="34" width="33" height="30" rx="4" fill="#6aaeff"/><rect x="81" y="34" width="33" height="30" rx="4" fill="#6aaeff"/><rect x="118" y="34" width="33" height="30" rx="4" fill="#6aaeff"/><rect x="155" y="34" width="33" height="30" rx="4" fill="#17202c"/><rect x="192" y="34" width="33" height="30" rx="4" fill="#17202c"/><rect x="229" y="34" width="33" height="30" rx="4" fill="#17202c"/><rect x="266" y="34" width="33" height="30" rx="4" fill="#17202c"/><rect x="303" y="34" width="33" height="30" rx="4" fill="#17202c"/><text x="366" y="56" fill="#facc15" font-size="17" text-anchor="middle" font-weight="700">3</text><text x="24" y="92" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">2</text><rect x="44" y="70" width="33" height="30" rx="4" fill="#17202c"/><rect x="81" y="70" width="33" height="30" rx="4" fill="#34d399"/><rect x="118" y="70" width="33" height="30" rx="4" fill="#34d399"/><rect x="155" y="70" width="33" height="30" rx="4" fill="#34d399"/><rect x="192" y="70" width="33" height="30" rx="4" fill="#34d399"/><rect x="229" y="70" width="33" height="30" rx="4" fill="#34d399"/><rect x="266" y="70" width="33" height="30" rx="4" fill="#17202c"/><rect x="303" y="70" width="33" height="30" rx="4" fill="#17202c"/><text x="366" y="92" fill="#facc15" font-size="17" text-anchor="middle" font-weight="700">5</text><text x="24" y="128" fill="#c084fc" font-size="16" text-anchor="middle" font-weight="700">3</text><rect x="44" y="106" width="33" height="30" rx="4" fill="#17202c"/><rect x="81" y="106" width="33" height="30" rx="4" fill="#c084fc"/><rect x="118" y="106" width="33" height="30" rx="4" fill="#17202c"/><rect x="155" y="106" width="33" height="30" rx="4" fill="#17202c"/><rect x="192" y="106" width="33" height="30" rx="4" fill="#17202c"/><rect x="229" y="106" width="33" height="30" rx="4" fill="#17202c"/><rect x="266" y="106" width="33" height="30" rx="4" fill="#17202c"/><rect x="303" y="106" width="33" height="30" rx="4" fill="#17202c"/><text x="366" y="128" fill="#facc15" font-size="17" text-anchor="middle" font-weight="700">1</text><text x="24" y="164" fill="#f472b6" font-size="16" text-anchor="middle" font-weight="700">4</text><rect x="44" y="142" width="33" height="30" rx="4" fill="#17202c"/><rect x="81" y="142" width="33" height="30" rx="4" fill="#17202c"/><rect x="118" y="142" width="33" height="30" rx="4" fill="#17202c"/><rect x="155" y="142" width="33" height="30" rx="4" fill="#17202c"/><rect x="192" y="142" width="33" height="30" rx="4" fill="#f472b6"/><rect x="229" y="142" width="33" height="30" rx="4" fill="#f472b6"/><rect x="266" y="142" width="33" height="30" rx="4" fill="#f472b6"/><rect x="303" y="142" width="33" height="30" rx="4" fill="#17202c"/><text x="366" y="164" fill="#facc15" font-size="17" text-anchor="middle" font-weight="700">3</text><path d="M44 184H338" stroke="#a9b7c6" stroke-width="2" fill="none"/><text x="60" y="206" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">1</text><text x="97" y="206" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">3</text><text x="134" y="206" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">2</text><text x="171" y="206" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">1</text><text x="208" y="206" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">2</text><text x="245" y="206" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">2</text><text x="282" y="206" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">1</text><text x="319" y="206" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">0</text><text x="366" y="206" fill="#34d399" font-size="18" text-anchor="middle" font-weight="700">12</text><text x="190" y="232" fill="#e6edf3" font-size="15" text-anchor="middle">foto da noite</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M60 190H350"/></circle></svg>
```

Doze, pelos três caminhos. Divida os 12 pelos oito dias e terá a média de bicicletas na oficina, 1,5. Divida pelos quatro consertos e terá a duração média, 3 dias. A razão entre as duas é o ritmo de entrada, meio conserto por dia. É a lei de Little, que a aula [aula:little] prova inclusive quando o período não começa vazio. Little e Graves mostram que, com o período vazio nas pontas e ninguém perdido pelo caminho, a igualdade é exata, seja qual for o movimento [@littlegraves2008, p. 8-12 do PDF].

Para quem cuida das tabelas, ela é um **teste de conferência** que quase ninguém escreve. Três cargas, de três sistemas, têm de dar o mesmo número. Se não derem, uma delas perdeu algo. E a diferença, em "bicicletas vezes dias", dá uma ideia do tamanho da perda.

## O que a foto não viu tem um tamanho mínimo
::: teorema Movimento escondido entre duas fotos
Entre duas fotos seguidas, de níveis $S$ e $S'$, ocorreram $e$ entradas e $s$ saídas, de uma unidade cada. Então o número de acontecimentos é
$$ e + s = |S' - S| + 2\min(e, s) $$
Ele é no mínimo $|S' - S|$, e o que falta para o total é sempre par.
:::
::: demonstracao
Como $S' - S = e - s$, temos $|S' - S| = \max(e, s) - \min(e, s)$. Some $2\min(e, s)$ dos dois lados: fica $\max(e, s) + \min(e, s)$, que é $e + s$.
:::

Cada retirada compensada por uma devolução some em dupla. Quanto mais espaçada a foto, mais pares cabem no intervalo. O programa sorteia 720 acontecimentos, entradas ou saídas com a mesma chance, e conta quantos se deduzem das fotos.

```python rodar
from random import Random


def visto(por_foto, eventos=720):
    sorteio = Random(8)
    nivel = foto = total = 0
    for n in range(1, eventos + 1):
        nivel += sorteio.choice((1, -1))
        if n % por_foto == 0:
            total += abs(nivel - foto)
            foto = nivel
    return total


for por_foto in (1, 4, 24, 120):
    v = visto(por_foto)
    print(f"{por_foto:>3} por foto: {v:>3} de 720, {v / 720:.0%}")
```

```svg alt="Barras com a parcela do movimento que aparece nas fotos: 100% com uma foto por acontecimento, 38% com quatro, 17% com 24 e 3% com 120" legenda="Resultado do programa acima, com 720 acontecimentos sorteados. Quanto mais longe uma foto da outra, mais entradas e saídas se anulam sem deixar marca."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="200" y="24" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">quanto do movimento a foto percebe</text><path d="M20 196H380" stroke="#a9b7c6" stroke-width="2" fill="none"/><rect x="32" y="61.0" width="66" height="135.0" rx="4" fill="#34d399"/><text x="65" y="53.0" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">100%</text><text x="65" y="218" fill="#e6edf3" font-size="16" text-anchor="middle">1</text><rect x="120" y="144.7" width="66" height="51.300000000000004" rx="4" fill="#6aaeff"/><text x="153" y="136.7" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">38%</text><text x="153" y="218" fill="#e6edf3" font-size="16" text-anchor="middle">4</text><rect x="208" y="173.05" width="66" height="22.950000000000003" rx="4" fill="#facc15"/><text x="241" y="165.05" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">17%</text><text x="241" y="218" fill="#e6edf3" font-size="16" text-anchor="middle">24</text><rect x="296" y="191.95" width="66" height="4.050000000000001" rx="4" fill="#fb8b8b"/><text x="329" y="183.95" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">3%</text><text x="329" y="218" fill="#e6edf3" font-size="16" text-anchor="middle">120</text><text x="200" y="242" fill="#a9b7c6" font-size="15" text-anchor="middle">acontecimentos entre duas fotos</text></svg>
```

Com 24 acontecimentos entre fotos, sobra menos de um quinto do movimento. Com 120, 3%. As contas são de um sorteio sem tendência. Em uma estação que só esvazia de manhã, a foto do meio-dia vê quase tudo. O formato da perda depende do processo, e a direção não: a foto nunca vê movimento a mais.

## Quantas linhas cada tabela custa
Conte antes de criar. Para $C$ coisas em $D$ dias, com $m$ mudanças por coisa no período:

| Tabela | Linhas |
|---|---|
| Transação | uma por acontecimento |
| Foto diária | $C \times D$, com ou sem movimento |
| Linha com período de vigência | cerca de $C \times (m + 1)$ |

```sql rodar
CREATE TABLE foto AS
SELECT c AS conta, d AS dia, 100 * c + 10 * (d // (20 * c)) AS saldo
FROM range(1, 6) AS a(c), range(1, 366) AS b(d);

WITH marcada AS (
  SELECT *, saldo IS DISTINCT FROM
    lag(saldo) OVER (PARTITION BY conta ORDER BY dia) AS mudou
  FROM foto)
SELECT count(*) AS linhas_da_foto,
       count(*) FILTER (WHERE mudou) AS linhas_com_periodo
FROM marcada;
```

Aqui, 1.825 linhas viram 45. A foto só perde feio quando o nível muda pouco. Se a conta muda todo dia, a linha com período não poupa nada e ainda complica a consulta: "quanto havia no dia 10?" vira uma busca por intervalo, e "quanto havia em cada dia?" pede para refazer a foto. Em arquivos por coluna, valores repetidos comprimem bem, e a diferença no disco encolhe; veja [aula:colunar]. Some linhas para estimar, e meça bytes para decidir.

# linhas
## Linhas 1 e 2: a transação se corrige com outra transação
A parte curta avisa que atualizar uma transação apaga o que aconteceu. Falta dizer o que se faz quando ela foi gravada errada.

Helland resume a prática com uma imagem de contabilidade: quem escritura não usa borracha. O lançamento errado fica, e entra outro que o corrige [@helland2015, p. 1]. São duas linhas a mais: uma que desfaz e uma que refaz.

O ganho aparece quando há **duas datas**: a do acontecimento e a do dia em que a tabela ficou sabendo.

```sql rodar
CREATE TABLE venda AS SELECT * FROM (VALUES
  (1, 1, 1, 100), (2, 2, 2, 80),
  (3, 1, 4, 30),
  (4, 2, 5, -80), (5, 2, 5, 60)
) AS t(lancamento, aconteceu, soubemos, valor);

SELECT f.fechado AS relatorio_do_dia, aconteceu AS dia,
       sum(valor) AS total
FROM venda JOIN (VALUES (2), (5)) AS f(fechado)
  ON soubemos <= f.fechado
GROUP BY ALL ORDER BY 1, 2;
```

O lançamento 3 é uma venda do dia 1 que só chegou no dia 4. Os lançamentos 4 e 5 trocam 80 por 60. O relatório tirado no dia 2 dizia 100 e 80. O do dia 5 diz 130 e 60. Os dois podem ser refeitos hoje, com a mesma tabela, e a diferença entre eles tem explicação linha a linha. Com um `UPDATE`, o primeiro relatório passaria a ser um número que ninguém consegue reproduzir.

A pesquisa em bancos temporais chama as duas datas de **tempo de validade**, quando o fato valeu no mundo, e **tempo de transação**, quando ele foi registrado. Jensen, Soo e Snodgrass tratam delas como dois eixos independentes [@jensen2000, cap. 6]. As aulas [aula:sourcing] e [aula:saldoreal] mostram a mesma ideia em um livro de lançamentos.

A venda que chega atrasada traz mais um cuidado. O Kimball Group lembra que ela deve apontar para a versão da dimensão que valia no dia em que ocorreu, e não para a atual [@kimballtardio]. Se a loja mudou de região no dia 3, a venda do dia 1 é da região antiga.

## Linhas 4 a 7: a foto promete que todo mundo está nela
A soma por dia só vale se todas as estações estão em todas as fotos. Uma linha que falta não dá erro. Ela dá um número menor.

```sql rodar
CREATE TABLE foto AS SELECT * FROM (VALUES
  (1, 'Norte', 10), (1, 'Sul', 6), (2, 'Norte', 8),
  (3, 'Norte', 9), (3, 'Sul', 0)) AS t(dia, estacao, bicicletas);

SELECT dia, sum(bicicletas) AS no_patio
FROM foto GROUP BY dia ORDER BY dia;

SELECT d.dia, e.estacao, f.bicicletas,
       CASE WHEN f.dia IS NULL THEN 'faltou a linha'
            WHEN f.bicicletas = 0 THEN 'pátio vazio'
            ELSE 'normal' END AS leitura
FROM range(1, 4) AS d(dia)
CROSS JOIN (SELECT DISTINCT estacao FROM foto) AS e
LEFT JOIN foto AS f ON f.dia = d.dia AND f.estacao = e.estacao
WHERE f.dia IS NULL OR f.bicicletas = 0
ORDER BY 1, 2;
```

A primeira consulta mostra 16, 8 e 9, e parece que o dia 2 foi o pior. No dia 2, a câmera do Sul falhou. O dia 3 é que teve um pátio vazio de verdade. Grave o zero, e deixe a ausência significar uma coisa só: a carga falhou.

A lista de estações do exemplo sai da própria foto, o que tem um furo: uma estação que nunca apareceu não faz falta a ninguém. Em produção, a lista vem do cadastro.

## Linhas 9 a 11: a ficha pede um processo que ande para a frente
A foto acumulada tem uma coluna de data para cada marco. O Kimball Group a recomenda para processos com começo definido, etapas previsíveis e fim definido [@kimballacumulada]. As três condições são limites.

**As durações não precisam de uma coluna cada.** Com $n$ marcos há $n(n-1)/2$ intervalos possíveis. O Kimball Group sugere guardar só o atraso de cada marco em relação ao primeiro, porque qualquer outro sai por subtração [@kimballatraso]. Funciona por uma razão de uma linha: $t_j - t_i = (t_j - t_1) - (t_i - t_1)$. Com 10 marcos, 9 colunas dão os 45 intervalos. A ressalva é o calendário. Em dias úteis, a subtração só vale se todos os atrasos contam pela mesma regra.

**Se o processo volta, a coluna é escrita por cima.** Peça chegou, montou, testou, reprovou, montou de novo. A coluna `montagem` guarda uma data só. Qual? A primeira conta quando começou, a última conta quando deu certo, e as duas escondem que houve volta. O mínimo honesto é guardar a primeira, a última e **quantas vezes**. Se as voltas importam, a ficha sozinha não serve: a tabela de transação, com uma linha por passagem, vem primeiro, e a ficha se calcula dela.

**A linha esquece quem ela foi.** Ontem o conserto 2 estava aberto. Hoje a linha tem data de saída, e nenhum lugar diz como a tabela era ontem. Quem quiser refazer o relatório de ontem precisa das transações, ou de uma cópia.

## A média dos terminados favorece os rápidos
O exercício da parte curta calcula a média dos consertos terminados. Com a oficina em funcionamento, essa média tem um defeito que não aparece no resultado.

::: teorema Quem terminou até hoje é mais rápido
Entradas chegam em ritmo constante desde o dia 0, com durações que não dependem do dia. A média das durações dos que terminaram até o dia $T$ nunca é maior do que a média verdadeira, e é menor se as durações variam e algumas puderem não caber no período.
:::
::: demonstracao
Um conserto de duração $w$ aparece entre os terminados se entrou até o dia $T - w$. A quantidade de entradas nesse trecho é proporcional a $p(w) = \max(T - w, 0)$. A média observada é $E[W\,p(W)] / E[p(W)]$, e a diferença para a média verdadeira é $\operatorname{cov}(W, p(W)) / E[p(W)]$. Como $p$ só desce quando $w$ sobe, a covariância não é positiva. Ela é negativa quando $W$ varia em um trecho em que $p$ de fato desce.
:::

```sql rodar
CREATE TABLE ficha AS
SELECT d AS entrada, d + dura AS saida
FROM range(1, 61) AS a(d), (VALUES (3), (20)) AS b(dura);

SELECT hoje,
  count(*) FILTER (WHERE saida <= hoje) AS terminados,
  round(avg(saida - entrada) FILTER (WHERE saida <= hoje), 1)
    AS media_dos_terminados,
  count(*) FILTER (WHERE saida > hoje) AS abertos
FROM ficha, (VALUES (10), (21), (30), (60)) AS h(hoje)
WHERE entrada <= hoje GROUP BY hoje ORDER BY hoje;

SELECT avg(saida - entrada) AS media_por_turma,
       count(*) FILTER (WHERE saida > 60) AS abertos
FROM ficha WHERE entrada <= 40;
```

Todo dia entram um conserto de 3 dias e um de 20. A média verdadeira é 11,5. No dia 10, a tabela jura que são 3. No dia 30, 7,6. No dia 60, 10. Alguém olhando o painel veria a oficina "piorar" por dois meses, sem que nada tivesse mudado.

O conserto é agrupar pela **data de entrada**, e só publicar turmas antigas o bastante para que todos tenham saído. A segunda consulta faz isso com quem entrou até o dia 40, e acerta: 11,5, com zero abertos. O preço é o atraso da notícia. A idade dos abertos, que chega na hora e conta outra história, está em [aula:littleproc].

# quebre
## A soma de fotos já tem conserto; as três cargas que discordam, não
O erro da parte curta, somar noites, some quando a pessoa entende o que é um nível. O defeito que resiste é outro: cada tabela está certa por dentro, e juntas elas não fecham.

O serviço de saúde da Inglaterra publica as três visões da sua lista de espera: quem entrou no mês, quem completou o percurso e quantos esperavam no fim do mês. A lista do início, mais entradas, menos saídas, deveria dar a lista do fim. Não dá. A sobra se chama **remoções não informadas**, e desde 2021 equivale a 14% de todas as remoções [@nhse2026, resumo]. O tamanho dela e a discussão pública estão em [aula:littleproc].

Aqui interessa uma das causas, porque é um desenho de tabela. A nota explica que cada hospital só pode informar as saídas ocorridas no próprio mês. Quando descobre, em maio, um caso que terminou em fevereiro, ele tira a pessoa da lista de maio. A saída de fevereiro não entra na contagem de maio, e a nota diz que essas remoções ficam perdidas para o relatório [@nhse2026, contexto]. Há uma revisão opcional a cada seis meses, para quem quiser corrigir os números antigos.

Traduza para o vocabulário desta aula. **O fato atrasado entra no estoque e não entra no fluxo.** A foto de maio foi corrigida. A transação de fevereiro só será escrita se alguém voltar para fazê-lo. Com as duas datas da parte anterior, a do acontecimento e a do registro, a saída caberia: aconteceu em fevereiro, soubemos em maio. A leitura é desta aula. A nota lista outras causas, como cadastros duplicados e troca de sistema, que nenhuma coluna de data resolve.

A lição vale para qualquer trio de tabelas. Publique a sobra, com o nome dela, ao lado das três. Uma sobra que alguém acompanha é um dado de qualidade. Uma sobra que só um analista viu é um boato.

## Cinco desenhos que parecem bons
| Desenho | Por que atrai | Onde falha |
|---|---|---|
| Atualizar a transação para "corrigir" | a tabela fica limpa | o relatório de ontem deixa de existir |
| Foto só do que mudou, com nome de foto | poupa linhas | a soma do dia encolhe em silêncio |
| Ficha para um processo que dá voltas | uma linha por caso | a segunda passagem apaga a primeira |
| Média dos terminados no mês | sai na hora | favorece quem foi rápido |
| Foto de nível e total do dia na mesma coluna `quantidade` | menos colunas | metade das linhas soma no tempo e a outra não |

O segundo tem conserto: chame a tabela de "mudanças de nível" e ofereça uma visão que preenche os dias. O quinto não tem. Separe as colunas.

## A data que foi escrita de novo
A locadora de máquinas agrícolas, as pessoas e os números desta cena são fictícios.

Ruth cuida da ficha de consertos. Osvaldo chefia a oficina, e a meta dele é devolver a máquina em até 3 dias, em média. O painel mostrava 2,5. Celina atende os agricultores e trouxe outra história: um deles tinha ficado quase duas semanas com a colheitadeira indo e voltando.

A tabela tem seis linhas em março. A máquina M1 aparece três vezes.

```sql rodar
CREATE TABLE visita AS SELECT * FROM (VALUES
  ('M1', 1, 3), ('M1', 5, 9), ('M1', 11, 14),
  ('M2', 2, 4), ('M3', 6, 8), ('M4', 3, 5)
) AS t(maquina, entrada, saida);

SELECT count(*) AS visitas, avg(saida - entrada) AS dias_por_visita
FROM visita;

WITH v AS (
  SELECT *, entrada - lag(saida) OVER (
    PARTITION BY maquina ORDER BY entrada) AS intervalo
  FROM visita),
p AS (
  SELECT *, count(*) FILTER (WHERE intervalo IS NULL
      OR intervalo > 7) OVER (
    PARTITION BY maquina ORDER BY entrada) AS problema FROM v),
problemas AS (
  SELECT maquina, problema, max(saida) - min(entrada) AS dias
  FROM p GROUP BY ALL)
SELECT count(*) AS problemas, max(dias) AS o_maior,
       avg(dias) AS dias_por_problema FROM problemas;
```

Por visita à oficina, 2,5 dias. Por problema do agricultor, contando como o mesmo problema a volta em até sete dias, 4,75. O maior levou 13. As duas contas leem as mesmas seis linhas.

Celina disse que a oficina "abria ficha nova para o relógio zerar". Osvaldo respondeu que a segunda visita foi por causa de uma correia, e a primeira tinha sido o motor: "são dois consertos, e eu fiz os dois". Ele tinha as ordens de serviço. Ela tinha o telefone do agricultor. Os dois diziam a verdade.

Ruth propôs que alguém definisse, por escrito, quando um conserto **termina**. Aí ninguém quis. Osvaldo disse que isso era com o atendimento. Celina disse que era com a oficina. Os dois sugeriram que Ruth decidisse, "que é da tabela". Era o convite mais perigoso da semana. Quem escolhe a regra sozinha, na consulta, passa a ser quem mudou o bônus da oficina.

```svg alt="Duas linhas de tempo da máquina M1. A da oficina tem três trechos, de 2, 4 e 3 dias. A do agricultor é uma faixa única de 13 dias" legenda="A mesma máquina, os mesmos dias. Em cima, o relógio para a cada saída. Embaixo, ele só para quando a máquina deixa de voltar."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="24" y="26" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">relógio da oficina</text><rect x="24" y="38" width="54" height="38" rx="5" fill="#6aaeff"/><text x="51.0" y="63" fill="#14181d" font-size="15" text-anchor="middle" font-weight="700">2 dias</text><rect x="132" y="38" width="108" height="38" rx="5" fill="#6aaeff"/><text x="186.0" y="63" fill="#14181d" font-size="15" text-anchor="middle" font-weight="700">4 dias</text><rect x="294" y="38" width="81" height="38" rx="5" fill="#6aaeff"/><text x="334.5" y="63" fill="#14181d" font-size="15" text-anchor="middle" font-weight="700">3 dias</text><text x="200" y="98" fill="#a9b7c6" font-size="15" text-anchor="middle">9 dias na bancada, em três visitas</text><text x="24" y="134" fill="#f472b6" font-size="16" text-anchor="start" font-weight="700">relógio do agricultor</text><rect x="24" y="146" width="351" height="38" rx="5" fill="#f472b6"/><text x="200" y="171" fill="#14181d" font-size="16" text-anchor="middle" font-weight="700">13 dias</text><path d="M24 204H375" stroke="#a9b7c6" stroke-width="2" fill="none"/><text x="24" y="226" fill="#a9b7c6" font-size="15" text-anchor="start">dia 1</text><text x="375" y="226" fill="#a9b7c6" font-size="15" text-anchor="end">dia 14</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M24 204H375"/></circle></svg>
```

Ela levou três caminhos a Anselmo, que dirige a locadora:

| Caminho | Quem fica melhor | O que se perde |
|---|---|---|
| Uma linha por problema, e a antiga some | Celina e os agricultores | a equipe de Osvaldo passa de 2,5 para 4,75 de um dia para o outro, com bônus em cima |
| Uma linha por visita, como está | Osvaldo | o agricultor de 13 dias continua sem existir em número nenhum |
| As duas, com nomes diferentes e um dono para cada | os dois lados se reconhecem | Anselmo passa a explicar dois números, e alguém precisa julgar o que é "o mesmo problema" |

Ficou a terceira. **Dias na oficina** é de Osvaldo, uma linha por visita. **Dias até resolver** é de Celina, uma linha por problema. O que liga uma volta à visita anterior é a reclamação do agricultor, copiada como ele falou, e não a peça trocada. Uma vez por mês, os dois releem juntos dez casos sorteados e mudam a ligação quando discordam dela. Os lançamentos passaram a ser acrescentados, e nunca escritos por cima.

A escolha custou. O bônus do trimestre foi pago pela regra antiga, porque ninguém muda a régua de uma corrida já corrida, e Celina achou isso injusto com quem ficou sem máquina. Osvaldo passou três meses explicando por que o número novo era pior, embora a oficina fosse a mesma. E a história anterior a março não pôde ser refeita: em alguns casos a data de saída tinha sido escrita por cima, e a primeira data não existia mais.

### Nem todo relógio ajustado é trapaça
Gwyn Bevan e Richard Hamblin estudaram a meta britânica de chegar em 8 minutos às emergências mais graves. Acharam os dois lados desta cena. Na prática, os serviços davam partida no relógio em momentos diferentes [@bevan2008, seção 3.4]. Uma nova análise dos dados achou tempos "corrigidos" à mão em cerca de um terço dos serviços da Inglaterra. O mesmo trecho avalia que as correções mais gritantes explicariam no máximo 6 pontos do resultado, contra uma melhora de até 20 [@bevan2008, seção 3.5]. Houve relógio arrumado **e** ambulância mais rápida.

Steven Kelman e John Friedman procuraram distorções em outra meta inglesa, a de quatro horas no pronto-socorro, com dados de 155 hospitais. Encontraram grande melhora no tempo e nenhum sinal dos efeitos ruins que testaram [@kelman2007]. Lemos o resumo. Uma pesquisa não desmente a outra: são metas, serviços e formas de registrar diferentes.

A ponte até a oficina é nossa. Ela serve para não começar a conversa pela acusação. Ruth não tinha como saber, pela tabela, se a ficha nova era costume, regra antiga ou esperteza. Tinha como desenhar uma tabela em que isso deixasse de importar tanto, porque as duas contas ficam à vista.

::: exercicio Quando termina?
Uma escola de música aluga instrumentos. O painel diz que a manutenção leva 4 dias. As famílias dizem que leva três semanas. A luteria conta desde que o instrumento chega à bancada. As famílias contam desde que o entregam na secretaria. Ninguém quer ser dono da definição. Escreva a mensagem à direção, em até oito linhas, e diga que tabela você propõe.
:::
::: solucao
Uma versão: "Os dois números estão certos e medem trechos diferentes. Entre a secretaria e a bancada há uma espera que hoje ninguém mede. Proponho **uma linha por entrega de instrumento**, com quatro datas: entregue, na bancada, pronto, devolvido. Dela saem *dias na bancada*, que é da luteria, e *dias sem o instrumento*, que é da secretaria. Peço à direção que nomeie a secretaria como dona do segundo, porque é ela quem recebe a família. A luteria não será cobrada pela espera. O preço: a secretaria passa a anotar duas datas a mais, e o número que vai para as famílias sobe de 4 para cerca de 20 dias. Sugiro avisá-las antes. Volta em até 30 dias pelo mesmo defeito conta como a mesma entrega."

**Correção, de 0 a 5.** Mostra que os dois números medem trechos, sem culpar ninguém (1). Desenha a linha e os marcos (1). Pede um dono a quem tem autoridade para nomear, e não assume a definição (1). Trata a volta do mesmo defeito (1). Diz o que a mudança custa e a quem (1).
:::

**Um degrau acima.** Uma principal repara que a palavra "terminado" decide bônus, contrato e reputação, e que morava em uma coluna sem dono. Ela não escolhe a regra: faz a lista das palavras que valem dinheiro e leva, com cada uma, o nome de quem deveria responder. Quem dirige reconhece a própria parte. Anselmo criou a meta de 3 dias e nunca perguntou "3 dias de quê?". Enquanto a pergunta não era dele, cada área respondia a que lhe convinha, e o recado que chegava à analista era o de escolher um lado em silêncio.

::: limite O que estas contas não garantem
Os exemplos têm poucas linhas e números inventados. A igualdade entre as três tabelas vale para períodos vazios nas pontas e sem perda; fora disso, há um termo de borda, que está em [aula:little]. O teorema sobre os terminados supõe entrada constante e durações que não mudam com o tempo. Não encontramos, nesta busca, uma medida de quantas organizações conferem as três visões entre si.
:::

# agora
## Exercícios do básico ao de qualificação
::: exercicio Que tabela responde?
Escolha o tipo de tabela para cada pergunta: (a) quantas pessoas entraram na academia às 18h? (b) quantas matrículas ativas havia no último dia de cada mês? (c) quanto tempo passa entre a visita e a matrícula? (d) quais turmas não tiveram nenhuma falta?
:::
::: solucao
(a) Transação: uma linha por passagem na porta. (b) Foto periódica de nível, mensal. Não some os meses. (c) Foto acumulada: uma linha por interessado, com visita e matrícula. Quem ainda não se matriculou fica com a data vazia, e some dela a média se você não prestar atenção. (d) Fato sem medida mais a lista de possibilidades: a resposta é o que não aconteceu.
:::

::: exercicio A média que pesa os dias
Um depósito fotografa o estoque só nos dias úteis. Sexta, 300 caixas. Segunda, 60. Terça, 60. Calcule a média simples das três fotos e a média no tempo, de sexta a terça, supondo que o nível de sexta valeu no fim de semana.
:::
::: solucao
Simples: (300 + 60 + 60)/3 = 140. No tempo, sexta pesa três dias: (3 × 300 + 60 + 60)/5 = 204.
```sql rodar
CREATE TABLE foto AS SELECT * FROM (VALUES
  (1, 300), (4, 60), (5, 60)) AS t(dia, caixas);

WITH com_peso AS (
  SELECT *, coalesce(lead(dia) OVER (ORDER BY dia), 6) - dia
    AS dias_valendo
  FROM foto)
SELECT avg(caixas) AS simples,
       sum(caixas * dias_valendo) / sum(dias_valendo) AS no_tempo
FROM com_peso;
```
O número 6 é o dia seguinte ao último do período. Esquecê-lo tira a terça da conta.
:::

::: exercicio Quantos passaram sem ser vistos
Na foto das 8h havia 12 bicicletas. Na das 9h, 7. O contador da catraca marca 31 movimentos na hora. Quantas entraram e quantas saíram?
:::
::: solucao
A diferença é 5, e $31 - 5 = 26 = 2\min(e, s)$. O menor dos dois é 13. Como o nível caiu, saíram mais: 18 saídas e 13 entradas. Confira: 18 + 13 = 31, e 12 + 13 − 18 = 7. Se o contador marcasse 30, a conta não fecharia, porque o que falta para o total precisa ser par. Algum registro estaria errado.
:::

::: exercicio Corrigir sem borracha
Uma venda de 90, do dia 3, foi lançada como 9. Descobriu-se no dia 10. Escreva os lançamentos e mostre os relatórios do dia 3 como eram no dia 5 e como são no dia 10.
:::
::: solucao
```sql rodar
CREATE TABLE venda AS SELECT * FROM (VALUES
  (1, 3, 3, 9), (2, 3, 10, -9), (3, 3, 10, 90)
) AS t(lancamento, aconteceu, soubemos, valor);

SELECT v.visto_em, sum(valor) AS total_do_dia_3
FROM venda JOIN (VALUES (5), (10)) AS v(visto_em)
  ON soubemos <= v.visto_em
WHERE aconteceu = 3 GROUP BY v.visto_em ORDER BY 1;
```
Um lançamento só, de 81, daria o mesmo total. Com dois, quem lê vê o que foi desfeito e o que ficou no lugar.
:::

::: exercicio Ficha com volta
Um pedido passa por separado, conferido e enviado. Às vezes, a conferência reprova e ele volta a ser separado. A partir das transações, calcule para cada pedido a primeira separação, a última, quantas houve e a data de envio.
:::
::: solucao
```sql rodar
CREATE TABLE passo AS SELECT * FROM (VALUES
  ('P1', 'separado', 1), ('P1', 'conferido', 2),
  ('P1', 'separado', 3), ('P1', 'conferido', 4),
  ('P1', 'enviado', 5),
  ('P2', 'separado', 2), ('P2', 'conferido', 3)
) AS t(pedido, etapa, dia);

SELECT pedido,
  min(dia) FILTER (WHERE etapa = 'separado') AS primeira,
  max(dia) FILTER (WHERE etapa = 'separado') AS ultima,
  count(*) FILTER (WHERE etapa = 'separado') AS vezes,
  max(dia) FILTER (WHERE etapa = 'enviado') AS enviado
FROM passo GROUP BY pedido ORDER BY pedido;
```
A ficha virou uma consulta. Se ela ficar lenta, grave o resultado, e mantenha a transação como origem.
:::

::: exercicio Nível de qualificação: reconstruir com o que falta
Você tem fotos diárias $S_0, \dots, S_n$, a tabela de entradas completa e a de saídas incompleta: cada saída foi registrada com probabilidade $q$ desconhecida, sem relação com o dia. (a) Estime $q$. (b) Dá para estimar a duração média dos consertos sem nenhuma ficha? Sob que hipóteses? (c) Uma parte das faltas concentra-se no dia em que o sistema foi trocado. O que muda? (d) Que tabela você criaria para nunca mais ter esse problema?
:::
::: solucao
(a) As saídas verdadeiras são $X = S_0 + E - S_n$, em que $E$ é o total de entradas. Se foram registradas $R$, então $\hat{q} = R / X$. Com cada saída registrada por sorteio independente, o erro padrão é cerca de $\sqrt{q(1-q)/X}$. A conta exige que fotos e entradas estejam certas, o que é uma hipótese, e não um fato.

(b) Sim, no agregado. A soma das fotos é a soma dos dias de permanência dentro da janela. Se o período começa e termina vazio, divida pelo número de entradas e terá a duração média, pelo teorema da aula. Se não começa vazio, a soma inclui dias de quem já estava e corta os de quem ficou, e o erro é da ordem dos que cruzam as pontas. Janelas longas diluem esse termo. A média sai. A distribuição, não: muitas distribuições têm a mesma soma.

(c) A hipótese de falta ao acaso cai. O $\hat{q}$ global continua descrevendo a proporção total, e deixa de servir para corrigir um dia. Calcule por dia: $X_t = S_{t-1} + E_t - S_t$ contra $R_t$. O dia da troca aparece como um salto. Trate-o à parte, e não o espalhe pelos outros.

(d) Uma tabela de transação com as duas datas, a do acontecimento e a do registro, em que a saída descoberta tarde caiba. E uma linha diária com a sobra $X_t - R_t$, publicada junto do resto, com dono.

**Correção, de 0 a 10.** Obtém $X$ pelo balanço (2) e a hipótese que ele esconde (1). Usa a igualdade das áreas em (b) e reconhece o termo de borda (2). Diz que a distribuição não se recupera (1). Refaz por dia em (c) (2). Propõe duas datas e uma sobra com dono (2).
:::

## Uma pesquisa que cabe em um mês
**Pergunta.** Na sua organização, quanto as três visões do mesmo processo discordam, e por quê?

**Método.** Escolha um processo com começo e fim: chamados, pedidos, matrículas. Por 30 dias, calcule de manhã o balanço: abertos ontem, mais entradas, menos saídas, menos abertos hoje. Para cada sobra, ache dez casos e anote a causa.

**Dado.** A sobra diária, em número e em parcela das saídas, com a causa em cinco grupos: registro atrasado, item apagado, item duplicado, volta de terminado, outra.

**Ameaças.** Quem sabe que está sendo medido arruma o registro naquele mês. Dez casos por dia não acham causas raras. Um mês não vê o fechamento do trimestre.

**Antes de publicar.** Mostre primeiro às equipes que registram. A causa mais comum costuma ser uma tela que não deixa informar data passada, e isso se conserta sem reunião sobre disciplina.

# lembrar
## O que é prova, o que foi medido e o que é escolha
| Afirmação | De que tipo é |
|---|---|
| Fotos se obtêm dos fluxos; da foto só sai o líquido | provado nesta aula |
| As três tabelas somam a mesma área quando nada se perde | provado, com período vazio nas pontas |
| A média dos terminados até hoje favorece os rápidos | provado, com entrada constante |
| A lista de espera inglesa tem 14% de remoções que os fluxos não explicam | medido pelo próprio serviço [@nhse2026] |
| Uma meta de tempo melhora o serviço e também mexe no relógio | medido em um país [@bevan2008]; outro estudo não achou a distorção [@kelman2007] |
| Guardar a transação primeiro | escolha: custa linhas e devolve a história |

**Até onde lemos.** Das 19 obras desta aula, duas foram lidas só no resumo. Oito são páginas curtas do Kimball Group, lidas inteiras: trazem recomendação de quem desenha, e não medição.

::: debate Guardar só os acontecimentos e calcular o resto?
**A favor.** A transação produz foto e ficha, e nenhuma das duas produz a transação. Helland resume a posição com uma frase: a verdade é o registro, e o banco é um cache dele [@helland2015, p. 1].

**Contra.** Isso supõe que o registro vê tudo. A van que move bicicletas, o caso descoberto três meses depois e o processo apagado por engano mudam o nível sem gerar acontecimento. A norma das contas nacionais reserva um lugar para esses "outros fluxos" [@sna2008, p. 39].

**O que decidiria.** Meça a sobra. Se ela é zero por meses, a foto pode ser calculada. Se não é, a foto é uma segunda testemunha, e dispensá-la apaga a prova de que falta algo.
:::

## Perguntas em aberto
::: aberto Barrar a soma errada na hora certa
Há propostas para guardar, com cada medida, as direções em que ela pode ser somada [@horner2004; @simon2021]. Falta saber se o aviso muda o que as pessoas fazem. **Método:** sortear equipes, com e sem aviso, nas mesmas perguntas. **Dado:** respostas certas e avisos ignorados. **Ameaça:** aviso demais ensina a não ler.
:::

::: aberto Processos que não cabem em uma ficha
Quando um pedido se parte em três entregas e uma nota junta dois pedidos, não há uma linha por caso. A mineração de processos centrada em objetos trabalha nisso, e a aula [aula:grao] conta os três defeitos de forçar um caso só. Falta um desenho de tabela que quem usa painel consiga somar sem ajuda.
:::

::: aberto Dizer quanto confiar em uma foto
Uma foto poderia trazer, ao lado do nível, a parcela do movimento que ela provavelmente não viu. O teorema dá o mínimo. Uma estimativa pede um modelo do processo. **Método:** processos com fotos e transações completas; esconder parte das transações e estimar. **Ameaça:** o modelo que serve para bicicletas não serve para leitos.
:::

## Para onde levar isto
- Em [aula:grao], a frase "uma linha é..." que cada uma das três precisa ter.
- Em [aula:littleproc], o que fazer com a idade do que ainda está aberto.
- Em [aula:backfill], como refazer uma foto antiga sem duplicá-la.
- Em [aula:semantica], onde a regra de cada medida passa a morar.

Uma pergunta para a próxima reunião em que alguém mostrar um tempo médio: **"média de quem já terminou, ou de quem entrou?"**. E outra, para quando mostrarem três números que não fecham: "qual é o nome da sobra, e de quem ela é?".
