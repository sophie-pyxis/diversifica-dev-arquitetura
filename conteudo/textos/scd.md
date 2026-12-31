# ideia
## Uma dimensão com história é uma função do tempo
A primeira passada mostrou duas linhas para Téo e uma junção que escolhe entre elas. Agora vale dar nome ao objeto que estamos guardando, porque é dele que saem todas as regras de conferência.

::: definicao Atributo versionado
Para uma pessoa, loja ou produto $k$ e um atributo $a$, chame de $a_k(d)$ o valor que valia no dia $d$. Uma **dimensão versionada** guarda essa função em pedaços: uma lista de linhas $(v_i, s_i, e_i)$, que afirmam que $a_k(d) = v_i$ para todo dia $d$ com $s_i \le d < e_i$.
:::

A definição já diz o que não pode acontecer. Uma função dá **um** valor para cada dia. Duas linhas que cobrem o mesmo dia dão dois valores, e nenhuma linha dá valor nenhum. "Período sobreposto" e "buraco" são os nomes práticos desses dois defeitos.

Sobrescrever, o tipo 1, também cabe na definição. Ele guarda uma linha só, que afirma que o valor de hoje sempre valeu. O problema do tipo 1 é fazer uma afirmação sobre o passado que ninguém conferiu.

## Os números dos tipos nasceram em 1996 e cresceram por acúmulo
Margy Ross, do Kimball Group, conta que Ralph Kimball apresentou o conceito de dimensão que muda devagar em 1996, com três respostas: sobrescrever, acrescentar linha e acrescentar coluna. Os números 0, 4, 5, 6 e 7 só foram fixados na terceira edição do livro dele, em 2013, para técnicas que já circulavam sem nome combinado. A autora admite que nomes descritivos teriam sido melhores do que números, e que agora é tarde [@ross2013].

| Tipo | O que faz | Pergunta que responde |
|---|---|---|
| 0 | nunca muda o valor original | como era quando entrou? |
| 1 | sobrescreve | como é hoje? |
| 2 | acrescenta uma linha com vigência | como era no dia do fato? |
| 3 | acrescenta uma coluna com o valor anterior | como fica no agrupamento de antes e no de agora? |
| 4 | separa os atributos que mudam muito em uma dimensão pequena | em que faixa estava no dia do fato? |
| 5 | o tipo 4, mais a faixa atual guardada na dimensão principal | em que faixa estava, e em que faixa está? |
| 6 | o tipo 2, com uma coluna do valor atual atualizada em todas as linhas | as duas leituras, na mesma tabela |
| 7 | o fato guarda duas chaves, a da versão e a da pessoa | as duas leituras, sem regravar linhas |

As descrições seguem a nota de Ross [@ross2013]. A coluna das perguntas é desta aula, e é por ela que convém escolher. Quem discute "tipo 6 ou tipo 7" antes de dizer a pergunta está discutindo encanamento.

Um detalhe da história ajuda a não tratar o livro como lei. A dissertação de André Barbosa Rocha, defendida na Paraíba em 2000, registra que Kimball escreveu, em um livro, que a dimensão do tipo 2 não precisava de data de vigência, porque o fato já traz a data [@rocha2000, p. 60]. Em outro, da mesma época, ele já aceitava datas de começo e fim na linha [@rocha2000, p. 61]. Rocha mostra por que a primeira posição falhava: um cliente que casa e passa um ano e meio sem comprar não deixa rastro do casamento na tabela de fatos [@rocha2000, p. 60]. Hoje as datas são parte da definição do tipo 2 [@kimballtipo2].

## Quem estuda bancos temporais já tinha o vocabulário
Enquanto a prática numerava tipos, a pesquisa em bancos de dados estudava tabelas com tempo desde o começo dos anos 1980 [@kulkarni2012, p. 34]. Ela distingue duas perguntas. O **tempo de validade** diz quando o fato é verdadeiro no mundo. O **tempo de transação** diz quando o banco soube dele [@kulkarni2012, p. 35].

Uma dimensão do tipo 2 costuma ter um eixo só, e muitas vezes não diz qual. Se a data de início veio do sistema de origem ("mudou-se no dia 15"), é validade. Se veio do relógio da carga ("a linha apareceu na madrugada do dia 16"), é transação. As duas colunas se chamam `inicio`, têm o mesmo formato e respondem a coisas diferentes. Escreva na definição da coluna qual das duas ela é.

Quando as duas importam, a tabela é **bitemporal**. O caso de uma regra que muda para trás está em [aula:ibscbs], e o do cadastro lido por dois relógios, em [aula:vault2]. Aqui ficamos com um eixo e com os defeitos que ele já produz.

## A decisão é por atributo, e não por tabela
Rocha separa os atributos de uma dimensão em três grupos: os que nunca mudam, os que mudam sem consequência para o negócio, como um telefone, e os que mudam com consequência, como o gerente de uma loja [@rocha2000, p. 53]. Só o terceiro grupo pede história.

A separação parece óbvia e costuma falhar na pressa. "Vamos fazer tipo 2 na tabela de clientes" põe o telefone, o e-mail e a cor preferida no mesmo regime do bairro que define o repasse. Cada troca de telefone passa a criar uma versão, e a dimensão cresce por mudanças que ninguém vai perguntar.

## Vizinhos com que o assunto se confunde
- **Snapshot do dbt**, em [aula:snapshot]: é uma ferramenta que produz a tabela do tipo 2 comparando fotos. Aqui tratamos do que essa tabela precisa garantir, venha de onde vier.
- **CDC**, em [aula:cdc]: entrega cada mudança do banco de origem. É a matéria-prima da história, e não a história arrumada.
- **Viagem no tempo do lakehouse**, em [aula:viagem]: volta à tabela inteira como estava em um dia, enquanto os arquivos antigos existirem. Serve para auditoria recente e para desfazer erro. Não substitui uma dimensão com vigência, porque a versão some na limpeza.
- **Satélite do Data Vault**, em [aula:vault]: guarda a história por fonte, sem escolher qual vale.
- **Foto periódica**, em [aula:fato]: é uma tabela de fatos. Mede o estado de algo em intervalos; a dimensão descreve quem é medido.

# imagine
## A caderneta acerta no gesto e esconde quem escreve
A caderneta mostra bem o essencial: riscar com data preserva o que apagar destrói. Ela engana em três pontos.

**Na caderneta, quem anota é quem soube.** Você risca o endereço no dia em que a pessoa avisa. Em um sistema, a mudança passa por um cadastro, uma carga noturna e uma comparação. A data que chega à dimensão pode ser a da mudança, a do aviso ou a da carga.

**A caderneta tem uma pessoa por linha.** Se duas amigas passam a morar juntas, ou se uma casa vira duas, riscar não resolve. Há mudanças em que a própria coisa se divide ou se junta. A seção sobre fronteiras que mudam trata disso.

**Ninguém calcula repasse com a caderneta.** Na associação, o endereço antigo decide para onde vai dinheiro. Quando a história distribui dinheiro ou mérito, ela deixa de ser lembrança e vira assunto de reunião.

# preveja
## A mesma frase esconde duas perguntas
Em 2000, Alberto Mendelzon e Alejandro Vaisman abriram um artigo com um exemplo do basquete. Alguém pede o total de pontos marcados pelos jogadores de um time. São todos os pontos da carreira de quem está no time hoje? Ou só os pontos marcados com aquela camisa? Um jogador que veio de outro time separa as duas respostas, e os sistemas da época não sabiam distinguir as perguntas, porque guardavam só o último valor [@mendelzon2000, p. 242].

O erro de previsão mais comum está aí. Quem pede o relatório não percebe que fez duas perguntas, e quem escreve a consulta responde a uma delas sem avisar. A linguagem que os dois propuseram tinha uma escrita para cada leitura. No SQL de todo dia, a diferença fica escondida em uma condição da junção.

## Três apostas antes de seguir
Anote um palpite para cada uma. As respostas aparecem nas próximas partes.

1. Uma loja muda de regional em julho. Você compara o último trimestre com o primeiro. Quantos crescimentos diferentes, todos corretos, a mesma regional pode ter?
2. Um atributo muda em média uma vez por mês, e a carga roda uma vez por mês. Que parte das mudanças fica registrada?
3. O total geral do relatório bate com o total dos fatos. Isso prova que cada fato achou a versão certa?

A terceira engana quase todo mundo que já aprendeu a conferir totais. O total prova que cada fato achou **uma** versão. Não prova que achou a **certa**.

# rodar
## Três leituras do mesmo ano, e nenhuma é erro
A rede de lavanderias Água Boa é fictícia, e os números foram inventados. Ela tem três unidades e duas regionais. A Pedra Alta era da Serra e passou para o Litoral em 1º de julho de 2026.

::: experimento Quanto cresceu cada regional?
A consulta soma a receita do primeiro e do último trimestre, em milhares de reais, de três maneiras. A coluna `como_em` diz em que dia olhar o cadastro. Vazia, ela usa o dia de cada venda.
```sql rodar
CREATE TABLE unidade AS SELECT * FROM (VALUES
  ('Campo Novo', 'Serra', DATE '2025-01-01', DATE '9999-12-31'),
  ('Porto', 'Litoral', DATE '2025-01-01', DATE '9999-12-31'),
  ('Pedra Alta', 'Serra', DATE '2025-01-01', DATE '2026-07-01'),
  ('Pedra Alta', 'Litoral', DATE '2026-07-01', DATE '9999-12-31')
) AS t(nome, regiao, inicio, fim);
CREATE TABLE receita AS SELECT * FROM (VALUES
  ('Campo Novo', DATE '2026-02-15', 200),
  ('Campo Novo', DATE '2026-11-15', 210),
  ('Porto', DATE '2026-02-15', 240),
  ('Porto', DATE '2026-11-15', 225),
  ('Pedra Alta', DATE '2026-02-15', 90),
  ('Pedra Alta', DATE '2026-11-15', 160)
) AS t(nome, dia, valor);

WITH regra(leitura, como_em) AS (VALUES
  ('1. da época', NULL),
  ('2. de hoje', DATE '2026-12-31'),
  ('3. de janeiro', DATE '2026-01-01')
), somas AS (
  SELECT leitura, regiao,
    sum(valor) FILTER (quarter(dia) = 1) AS t1,
    sum(valor) FILTER (quarter(dia) = 4) AS t4
  FROM receita AS r CROSS JOIN regra
  JOIN unidade AS u ON u.nome = r.nome
   AND coalesce(como_em, dia) >= inicio
   AND coalesce(como_em, dia) < fim
  GROUP BY ALL
)
SELECT *, round(100.0 * (t4 - t1) / t1) AS cresceu
FROM somas ORDER BY leitura, regiao;
```
:::

O Litoral cresceu 60%, cresceu 17% ou encolheu 6%. As três contas partem dos mesmos seis números, e o total da empresa é 530 e 595 em todas.

```svg alt="Três barras para a mesma regional: mais 60% na leitura da época, mais 17% na de hoje e menos 6% na de janeiro" legenda="Cada barra usa as mesmas vendas e um dia diferente para olhar o cadastro. Nenhuma está errada; cada uma responde a uma pergunta."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="14" y="26" fill="#a9b7c6" font-size="15" text-anchor="start">Litoral, 1º trimestre → 4º</text><path d="M150 40V214" stroke="#a9b7c6" stroke-width="2"/><rect x="150" y="52" width="180.0" height="34" rx="4" fill="#6aaeff"/><text x="12" y="74" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">da época</text><text x="320.0" y="75" fill="#0f1419" font-size="18" text-anchor="end" font-weight="700">+60%</text><text x="162" y="74" fill="#0f1419" font-size="15" text-anchor="start">240 → 385</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.6s" begin="-0.0s" repeatCount="indefinite" path="M150 92H330.0"/></circle><rect x="150" y="108" width="51.0" height="34" rx="4" fill="#34d399"/><text x="12" y="130" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">de hoje</text><text x="211.0" y="131" fill="#34d399" font-size="18" text-anchor="start" font-weight="700">+17%</text><text x="267.0" y="130" fill="#a9b7c6" font-size="15" text-anchor="start">330 → 385</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" begin="-0.8s" repeatCount="indefinite" path="M150 148H210"/></circle><rect x="132.0" y="164" width="18.0" height="34" rx="4" fill="#fb8b8b"/><text x="12" y="186" fill="#fb8b8b" font-size="16" text-anchor="start" font-weight="700">de janeiro</text><text x="160" y="187" fill="#fb8b8b" font-size="18" text-anchor="start" font-weight="700">−6%</text><text x="216" y="186" fill="#a9b7c6" font-size="15" text-anchor="start">240 → 225</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.6s" begin="-1.6s" repeatCount="indefinite" path="M150 204H132.0"/></circle><text x="200" y="234" fill="#a9b7c6" font-size="15" text-anchor="middle">mesmas vendas, três cadastros</text></svg>
```

Cada leitura responde a uma pergunta que alguém tem direito de fazer:

- **Da época.** Quanto dinheiro passou por cada regional em cada trimestre? Serve para conferir o que foi pago. Mistura crescimento com mudança de fronteira.
- **De hoje.** Como evoluiu o conjunto de unidades que cada regional tem agora? Serve para planejar o próximo ano.
- **De uma data fixa.** Como evoluiu o conjunto que cada regional tinha em janeiro? Serve para avaliar uma meta combinada em janeiro.

A diferença entre a primeira e a segunda leitura é exatamente a Pedra Alta: os 90 mil do primeiro trimestre, que uma põe na Serra e a outra no Litoral. Um bom relatório escreve essa parcela em vez de deixá-la escondida no percentual.

## O total confere nas três, e por isso não serve de prova
::: teorema Total preservado
Seja $m(f)$ o número de versões que o fato $f$ encontra na junção, e $x_f$ o seu valor. A soma depois da junção é $\sum_f m(f)\, x_f$. Se cada fato encontra exatamente uma versão, o total depois da junção é igual ao total dos fatos, **qualquer que seja a versão encontrada**.
:::
::: demonstracao
A junção produz uma linha por par (fato, versão encontrada), e cada par carrega $x_f$. Somando por fato, $x_f$ aparece $m(f)$ vezes. Com $m(f) = 1$ para todo $f$, a soma é $\sum_f x_f$. Em nenhum passo o valor do atributo da versão foi usado.
:::

A última frase da prova é a lição. Conferir o total pega fatos perdidos e duplicados, que são os defeitos de [aula:joindup]. Não pega um fato pendurado na versão errada. Para isso é preciso conferir **por dentro**: escolher uma mudança conhecida e olhar em que lado caiu o fato da véspera e o do próprio dia.

## A história que a carga não viu não existe
A primeira passada avisou: duas mudanças entre duas cargas deixam só a última. Dá para calcular quanto se perde.

::: teorema Parte das mudanças que vira versão
Um atributo muda ao acaso, em média $\lambda$ vezes por dia (processo de Poisson), sempre para um valor diferente de todos os anteriores. A carga compara fotos a cada $T$ dias. A parte esperada das mudanças que vira versão é
$$ \frac{1 - e^{-\lambda T}}{\lambda T} $$
:::
::: demonstracao
Em um intervalo de $T$ dias acontecem em média $\lambda T$ mudanças. A carga grava no máximo uma versão por intervalo, e grava quando houve pelo menos uma mudança, porque o valor final é sempre novo. Isso tem probabilidade $1 - e^{-\lambda T}$. Divida o número esperado de versões pelo de mudanças.
:::

::: experimento Três atributos, duas cadências
O sorteio repete dez mil anos de vida de cada atributo. As taxas são inventadas.
```python rodar
import math
import random


def vistas(por_ano, dias, anos=10_000):
    rng = random.Random(11)
    mudancas = versoes = 0
    t, foto, fim = 0.0, -1, 365 * anos
    while True:
        t += rng.expovariate(por_ano / 365)
        if t > fim:
            return versoes / mudancas
        mudancas += 1
        if int(t // dias) != foto:
            versoes += 1
            foto = int(t // dias)


def conta(por_ano, dias):
    x = por_ano * dias / 365
    return (1 - math.exp(-x)) / x


for nome, por_ano in (("endereço", 0.2), ("plano", 2), ("nota de risco", 12)):
    for dias in (1, 30):
        print(
            f"{nome:<14}{dias:>3} dias"
            f"  conta {conta(por_ano, dias):6.1%}"
            f"  sorteio {vistas(por_ano, dias):6.1%}"
        )
```
:::

```svg alt="Curva que começa em 100% e cai: com carga diária, 98% das mudanças da nota viram versão; com carga mensal, 64%" legenda="Leia da esquerda para a direita: quanto mais mudanças cabem entre duas cargas, menor a parte que deixa rastro. Os pontos são da nota de risco, que muda doze vezes por ano."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><g stroke="#2b3644" stroke-width="1.5"><path d="M56 35H374M56 117.5H374"/></g><path d="M56 22V200H374" fill="none" stroke="#a9b7c6" stroke-width="2"/><polyline points="56.0,35.0 61.3,39.1 66.6,43.0 71.9,46.8 77.2,50.5 82.5,54.0 87.8,57.5 93.1,60.8 98.4,64.0 103.7,67.1 109.0,70.2 114.3,73.1 119.6,75.9 124.9,78.7 130.2,81.3 135.5,83.9 140.8,86.4 146.1,88.9 151.4,91.2 156.7,93.5 162.0,95.7 167.3,97.8 172.6,99.9 177.9,102.0 183.2,103.9 188.5,105.8 193.8,107.7 199.1,109.5 204.4,111.2 209.7,112.9 215.0,114.5 220.3,116.1 225.6,117.7 230.9,119.2 236.2,120.7 241.5,122.1 246.8,123.5 252.1,124.8 257.4,126.1 262.7,127.4 268.0,128.7 273.3,129.9 278.6,131.1 283.9,132.2 289.2,133.3 294.5,134.4 299.8,135.5 305.1,136.5 310.4,137.5 315.7,138.5 321.0,139.4 326.3,140.3 331.6,141.3 336.9,142.1 342.2,143.0 347.5,143.8 352.8,144.7 358.1,145.5 363.4,146.2 368.7,147.0 374.0,147.7" fill="none" stroke="#34d399" stroke-width="4" stroke-linejoin="round"/><text x="48" y="41" fill="#a9b7c6" font-size="15" text-anchor="end">100%</text><text x="48" y="123" fill="#a9b7c6" font-size="15" text-anchor="end">50%</text><text x="48" y="205" fill="#a9b7c6" font-size="15" text-anchor="end">0</text><text x="56" y="220" fill="#a9b7c6" font-size="15" text-anchor="middle">0</text><text x="162" y="220" fill="#a9b7c6" font-size="15" text-anchor="middle">1</text><text x="268" y="220" fill="#a9b7c6" font-size="15" text-anchor="middle">2</text><text x="374" y="220" fill="#a9b7c6" font-size="15" text-anchor="middle">3</text><text x="215" y="245" fill="#a9b7c6" font-size="15" text-anchor="middle">mudanças esperadas entre duas cargas</text><circle cx="59.5" cy="37.7" r="7" fill="#6aaeff"/><text x="73.49799999999999" y="27.692797945160066" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">diária: 98%</text><circle cx="160.5" cy="95.1" r="7" fill="#facc15"/><text x="172.51600000000002" y="85.08710524398957" fill="#facc15" font-size="16" text-anchor="start" font-weight="700">mensal: 64%</text><text x="368" y="178" fill="#34d399" font-size="15" text-anchor="end" font-weight="700">parte que vira versão</text><circle class="pulso" r="5" fill="#f472b6"><animateMotion dur="4s" begin="0s" repeatCount="indefinite" path="M56.0 35.0 L77.2 50.5 L98.4 64.0 L119.6 75.9 L140.8 86.4 L162.0 95.7 L183.2 103.9 L204.4 111.2 L225.6 117.7 L246.8 123.5 L268.0 128.7 L289.2 133.3 L310.4 137.5 L331.6 141.3 L352.8 144.7 L374.0 147.7"/></circle></svg>
```

Quando $\lambda T$ é pequeno, a perda fica perto de metade dele. Um atributo que muda doze vezes por ano, com carga diária, tem $\lambda T = 0{,}033$ e perde cerca de 1,6% das mudanças. Com carga mensal, perde mais de um terço. É a resposta da segunda aposta.

O modelo é otimista em dois pontos, e os dois são desta aula. Mudanças de verdade andam em bando: alguém digita errado e corrige dez minutos depois. E um valor que vai e volta entre duas fotos não deixa versão nenhuma, embora o modelo suponha sempre um valor novo. Quem precisa de cada mudança precisa ler o log, em [aula:cdc].

A mesma foto erra a data. Se a mudança cai em qualquer ponto do intervalo com a mesma chance, a carga a descobre em média $T/2$ dias depois. Com carga mensal, são quinze dias de fatos pendurados na versão anterior, e o total confere.

## Quantas linhas isso custa
Com $N$ pessoas e um conjunto de atributos que, somados, mudam $r$ vezes por ano, a dimensão tem cerca de $N(1 + r\,y)$ linhas depois de $y$ anos. O número que manda é $r$, e ele é a soma das taxas. Um único atributo inquieto decide o tamanho da tabela inteira.

::: experimento O preço de versionar tudo
Um milhão de clientes, cinco anos. O endereço muda uma vez a cada cinco anos, e a nota de risco, todo mês. A dimensão pequena do tipo 4 tem 60 combinações de faixas.
```python rodar
def linhas(clientes, anos, endereco, nota):
    return {
        "tipo 2 em tudo": clientes * (1 + (endereco + nota) * anos),
        "tipo 2 no endereço, nota à parte": clientes * (1 + endereco * anos) + 60,
        "foto inteira por mês": clientes * 12 * anos,
        "foto inteira por dia": clientes * 365 * anos,
    }


caso = linhas(1_000_000, 5, endereco=0.2, nota=12)
for nome, n in caso.items():
    print(f"{nome:<34}{n / 1e6:>7.0f} milhões")
```
:::

Tirar **um** atributo do tipo 2 levou a tabela de 62 para 2 milhões de linhas. A nota não se perdeu: a dimensão pequena guarda as faixas, e cada fato aponta para a faixa do seu dia. O que se perde é a nota exata e a história de quem não teve fato nenhum no mês.

Rocha fez uma conta parecida em 2000: dez milhões de clientes, 30% com mudança três vezes por ano, nove milhões de linhas novas [@rocha2000, p. 61]. O texto dele fala em 30% dos **atributos**, mas a conta só fecha se forem 30% dos **clientes**. É um bom lembrete de que a taxa relevante é a de linhas que mudam, e não a de colunas.

A foto diária parece absurda na tabela, e às vezes é a escolha certa. Ela não tem fim para fechar nem comparação para errar, e uma partição refeita substitui a antiga. Para uma dimensão de dez mil lojas, são 3,65 milhões de linhas por ano, quase todas repetidas, que um formato por coluna comprime bem ([aula:colunar]). Para cem milhões de clientes, a conta muda de lado.

# linhas
## O sinal `<` no fim tem uma prova curta
O exemplo da aula inclui o dia do começo e exclui o do fim. Não é gosto pessoal. O padrão SQL de 2011 adotou a mesma convenção para períodos e exige que o fim seja posterior ao começo [@kulkarni2012, p. 35].

::: teorema Cadeia sem buraco e sem sobreposição
Sejam $s_1 < s_2 < \dots < s_n$ as datas em que cada versão começou, e $s_{n+1}$ uma data posterior a todas. Com períodos $[s_i, s_{i+1})$, todo dia $d$ com $s_1 \le d < s_{n+1}$ pertence a exatamente um período.
:::
::: demonstracao
**Existe.** Seja $i$ o maior índice com $s_i \le d$. Então $s_{i+1} > d$, e $d$ está no período $i$. **É único.** Se $j < i$, então $s_{j+1} \le s_i \le d$, e o período $j$ já terminou. Se $j > i$, então $s_j \ge s_{i+1} > d$, e o período $j$ não começou.
:::

Com `<=` nos dois lados, o dia $s_{i+1}$ pertence a dois períodos. Há quem conserte pondo o fim um dia antes. Com datas inteiras, funciona. Com data e hora, sobra a pergunta de quanto subtrair: um segundo, um milésimo? Tudo o que cair naquela fresta fica sem versão. A convenção meio aberta não tem fresta em nenhuma precisão.

## O fim é dado derivado, e isso muda a carga
A prova só usou as datas de **começo**. O fim de uma versão é o começo da seguinte. Guardar os dois é guardar a mesma informação duas vezes, e informação repetida pode discordar, como você viu em [aula:normal].

Daí nascem dois jeitos de carregar. O mais ensinado é o do desafio da aula: fechar a versão atual e abrir outra. O segundo guarda só os acontecimentos ("em 15 de março, Sul") e calcula os fins ordenando. Eles dão o mesmo resultado quando tudo chega em ordem. E quando não chega?

::: experimento Quatro mudanças, 24 ordens de chegada
A primeira carga fecha a linha aberta e abre outra. A segunda guarda o conjunto dos acontecimentos e deriva os períodos. Um resultado sadio não tem buraco nem sobreposição.
```python rodar
from itertools import permutations

FIM = "9999-12-31"
eventos = [
    ("2026-01-10", "Norte"),
    ("2026-03-15", "Sul"),
    ("2026-06-01", "Leste"),
    ("2026-08-20", "Oeste"),
]


def fecha_e_abre(chegada):
    versoes = []
    for inicio, bairro in chegada:
        if versoes:
            versoes[-1][2] = inicio
        versoes.append([bairro, inicio, FIM])
    return versoes


def deriva(chegada):
    ordem = sorted(set(chegada))
    fins = [inicio for inicio, _ in ordem[1:]] + [FIM]
    return [[b, i, f] for (i, b), f in zip(ordem, fins)]


def sadia(versoes):
    v = sorted(versoes, key=lambda x: x[1])
    return all(i < f for _, i, f in v) and all(a[2] == b[1] for a, b in zip(v, v[1:]))


def testa(carga):
    saidas = [carga(p) for p in permutations(eventos)]
    distintas = {str(sorted(s)) for s in saidas}
    return len(distintas), sum(map(sadia, saidas))


for nome, carga in (("fecha e abre", fecha_e_abre), ("deriva do conjunto", deriva)):
    distintas, boas = testa(carga)
    print(f"{nome:<19} finais diferentes: {distintas:>2}  sadios: {boas:>2} de 24")
print("repetir muda algo?", deriva(eventos + eventos[:2]) != deriva(eventos))
```
:::

::: teorema Derivar não depende da ordem nem da repetição
Se a dimensão é uma função do **conjunto** de acontecimentos, qualquer ordem de chegada e qualquer repetição de entregas produzem a mesma dimensão, desde que não haja dois valores diferentes para a mesma pessoa no mesmo instante.
:::
::: demonstracao
Um conjunto não tem ordem nem repetição, então toda sequência de chegadas com os mesmos acontecimentos gera o mesmo conjunto. A ordenação por instante é única, porque os instantes de uma pessoa são distintos. O resto é cálculo sobre essa lista.
:::

A ressalva do teorema é onde mora o trabalho. Dois sistemas dizem coisas diferentes para o mesmo dia: quem vence? Escreva um desempate estável, como a fonte com prioridade e depois o número do registro. Não desempate pela hora da carga, que muda a cada reprocesso.

A segunda forma tem preço. Recalcula mais linhas a cada carga e exige guardar os acontecimentos. A primeira toca duas linhas e é a mais usada. Se você ficar com ela, precisa tratar à parte a mudança atrasada.

## A mudança que chega atrasada mexe em três lugares
Em abril, a associação descobre que Téo morou no Leste de 1º de fevereiro a 15 de março. O Kimball Group chama isso de dimensão que chega atrasada, e a orientação tem duas metades: inserir a linha nova no meio e **refazer os fatos associados** [@kimballatrasada]. A segunda metade é a que se esquece.

::: experimento Dividir a versão e reapontar os fatos
Aqui o fato guarda a `sk`, como em muitos armazéns. As três escritas valem juntas.
```sql rodar
CREATE TABLE dim_socio AS SELECT * FROM (VALUES
  (1, 'Téo', 'Norte', DATE '2024-01-10', DATE '2026-03-15'),
  (2, 'Téo', 'Sul', DATE '2026-03-15', DATE '9999-12-31')
) AS t(sk, socio, bairro, inicio, fim);
CREATE TABLE contribuicoes AS SELECT * FROM (VALUES
  (1, DATE '2026-01-20', 30), (1, DATE '2026-02-20', 50),
  (2, DATE '2026-04-10', 70)
) AS t(sk, dia, valor);

BEGIN;
INSERT INTO dim_socio VALUES
  (3, 'Téo', 'Leste', '2026-02-01', '2026-03-15');
UPDATE dim_socio SET fim = '2026-02-01' WHERE sk = 1;
UPDATE contribuicoes SET sk = 3
WHERE sk = 1 AND dia >= '2026-02-01' AND dia < '2026-03-15';
COMMIT;

SELECT d.sk, d.bairro, d.inicio, d.fim, sum(c.valor) AS total
FROM dim_socio AS d LEFT JOIN contribuicoes AS c USING (sk)
GROUP BY ALL ORDER BY d.inicio;
```
:::

```svg alt="Duas linhas do tempo: antes, Norte e Sul; depois, Norte, Leste e Sul, com a contribuição de 50 passando do Norte para o Leste" legenda="Os círculos são fatos e não saem do lugar. A versão nova entra no meio, encurta a primeira e recebe o fato de 50. A chave 3 fica entre a 1 e a 2."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><text x="14" y="24" fill="#a9b7c6" font-size="16" text-anchor="start" font-weight="700">antes</text><rect x="14" y="34" width="230" height="38" rx="6" fill="#6aaeff"/><text x="129.0" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Norte · sk 1</text><rect x="248" y="34" width="138" height="38" rx="6" fill="#34d399"/><text x="317.0" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Sul · sk 2</text><text x="14" y="136" fill="#a9b7c6" font-size="16" text-anchor="start" font-weight="700">depois</text><rect x="14" y="146" width="118" height="38" rx="6" fill="#6aaeff"/><text x="73.0" y="171" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Norte · 1</text><rect x="136" y="146" width="108" height="38" rx="6" fill="#f472b6"/><text x="190.0" y="171" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Leste · 3</text><rect x="248" y="146" width="138" height="38" rx="6" fill="#34d399"/><text x="317.0" y="171" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">Sul · 2</text><circle cx="80" cy="100" r="17" fill="#facc15"/><text x="80" y="106" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">30</text><path d="M80 74V82M80 118V144" stroke="#a9b7c6" stroke-width="2"/><circle cx="190" cy="100" r="17" fill="#facc15"/><text x="190" y="106" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">50</text><path d="M190 74V82M190 118V144" stroke="#a9b7c6" stroke-width="2"/><circle cx="316" cy="100" r="17" fill="#facc15"/><text x="316" y="106" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">70</text><path d="M316 74V82M316 118V144" stroke="#a9b7c6" stroke-width="2"/><text x="134" y="206" fill="#f472b6" font-size="15" text-anchor="middle" font-weight="700">1 fev</text><text x="246" y="206" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">15 mar</text><circle class="pulso" r="5" fill="#f472b6"><animateMotion dur="1.8s" begin="0s" repeatCount="indefinite" path="M190 118V144"/></circle><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="1.8s" begin="-0.6s" repeatCount="indefinite" path="M80 118V144"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="1.8s" begin="-1.2s" repeatCount="indefinite" path="M316 118V144"/></circle></svg>
```

Repare que a `sk` 3 vem **antes** da 2 no tempo. A chave substituta identifica uma versão e não conta a ordem das versões. Quem ordena por `sk` para achar "a mais recente" acerta por meses e erra no primeiro atraso.

O experimento também mostra uma escolha que quase ninguém registra. Onde a versão é decidida?

| Onde | Ganha | Paga |
|---|---|---|
| Na consulta, por pessoa e data | mudança atrasada não obriga a tocar nos fatos | toda consulta precisa lembrar do período |
| Na carga, gravando a `sk` no fato | consulta curta, com igualdade | mudança atrasada obriga a refazer fatos |
| As duas chaves no fato (tipo 7) | as duas leituras, e a segunda não envelhece | duas colunas e o cuidado de rotular bem |

Kleppmann descreve a segunda opção pelo lado do processamento de fluxos: dar um identificador a cada versão faz a junção sempre dar o mesmo resultado quando se repete o trabalho, e o preço é ter de guardar todas as versões [@kleppmann2017, p. 476].

## O banco pode recusar o período sobreposto
O padrão de 2011 trouxe a chave com período "sem sobreposição" e a mudança válida só para um trecho, que parte a linha em duas ou três quando preciso [@kulkarni2012, p. 36, 37]. O PostgreSQL 18 aceita a primeira. O trecho abaixo é para leitura e **não foi executado nesta aula**; ele segue a documentação [@postgres18].

```sql
CREATE EXTENSION btree_gist;
CREATE TABLE dim_socio (
  sk bigint GENERATED ALWAYS AS IDENTITY UNIQUE,
  socio_id integer NOT NULL,
  bairro text NOT NULL,
  vigencia daterange NOT NULL,
  PRIMARY KEY (socio_id, vigencia WITHOUT OVERLAPS)
);
```

A última linha troca um teste noturno por uma recusa na hora. Ela cuida da sobreposição e **não** cuida do buraco: um sócio sem versão em fevereiro passa. A chave estrangeira com `PERIOD` pega parte disso, porque exige que as versões da tabela apontada cubram o período inteiro de quem aponta [@postgres18]. Muitos motores analíticos não têm nada disso, e aí a conferência é sua.

::: experimento Quatro defeitos em uma consulta
Ana está certa. Cada uma das outras pessoas tem um defeito.
```sql rodar
CREATE TABLE dim_socio AS SELECT * FROM (VALUES
  (1, 'Ana', DATE '2024-01-01', DATE '2025-01-01'),
  (2, 'Ana', DATE '2025-01-01', DATE '9999-12-31'),
  (3, 'Beto', DATE '2024-01-01', DATE '2025-06-01'),
  (4, 'Beto', DATE '2025-05-01', DATE '9999-12-31'),
  (5, 'Caio', DATE '2024-01-01', DATE '2025-01-01'),
  (6, 'Caio', DATE '2025-02-01', DATE '9999-12-31'),
  (7, 'Dora', DATE '2024-01-01', DATE '2025-03-01')
) AS t(sk, socio, inicio, fim);

WITH vizinhas AS (
  SELECT *, lead(inicio)
    OVER (PARTITION BY socio ORDER BY inicio) AS proxima
  FROM dim_socio
)
SELECT socio,
  count(*) FILTER (fim > proxima) AS sobrepoe,
  count(*) FILTER (fim < proxima) AS buraco,
  count(*) FILTER (fim = '9999-12-31') AS abertas,
  count(*) FILTER (inicio >= fim) AS vazias
FROM vizinhas
GROUP BY socio
HAVING sobrepoe + buraco + vazias > 0 OR abertas <> 1
ORDER BY socio;
```
:::

Dora não tem versão aberta. Pode ser defeito, e pode ser uma sócia que saiu. A consulta não sabe, e a definição precisa dizer. No dbt, por exemplo, a linha apagada na origem é ignorada por padrão, e há opções para fechar a versão ou registrar a exclusão [@dbtsnapshots]. Ignorar deixa Dora como sócia para sempre.

## Vários atributos na mesma linha fatiam a história
Uma linha do tipo 2 carrega vários atributos, e uma versão nova nasce quando **qualquer** um muda. Quem quer a história de um só precisa juntar de volta os pedaços vizinhos com o mesmo valor.

::: experimento Quantas vezes Téo se mudou?
Ele trocou de plano uma vez, foi para o Sul e voltou para o Norte.
```sql rodar
CREATE TABLE dim_socio AS SELECT * FROM (VALUES
  (1, 'Téo', 'Norte', 'mensal',
    DATE '2024-01-10', DATE '2024-09-01'),
  (2, 'Téo', 'Norte', 'anual',
    DATE '2024-09-01', DATE '2025-02-01'),
  (3, 'Téo', 'Sul', 'anual',
    DATE '2025-02-01', DATE '2025-11-01'),
  (4, 'Téo', 'Norte', 'anual',
    DATE '2025-11-01', DATE '9999-12-31')
) AS t(sk, socio, bairro, plano, inicio, fim);

SELECT count(*) - 1 AS por_linha,
  count(DISTINCT bairro) - 1 AS por_valor
FROM dim_socio;

WITH marcada AS (
  SELECT *, bairro IS DISTINCT FROM lag(bairro)
    OVER (PARTITION BY socio ORDER BY inicio) AS nova
  FROM dim_socio
), trechos AS (
  SELECT *, sum(nova::INTEGER)
    OVER (PARTITION BY socio ORDER BY inicio) AS trecho
  FROM marcada
)
SELECT socio, bairro, min(inicio) AS inicio, max(fim) AS fim
FROM trechos
GROUP BY socio, bairro, trecho ORDER BY inicio;
```
:::

Foram duas mudanças de bairro. Contar linhas dá três. Contar valores distintos dá uma. Em bancos temporais, essa junção de pedaços tem nome em inglês, *coalescing*. O passo que a faz certa é a numeração dos trechos: agrupar só por `bairro` fundiria as duas temporadas no Norte em um período que engole a temporada no Sul.

# quebre
## Corrigir um erro e registrar uma mudança são atos opostos
O resumo da aula cabe em uma frase: sobrescreva para corrigir, crie versão para registrar. A contabilidade precisou da mesma distinção, com consequência legal, e a resposta dela é mais fina que a nossa.

| O que aconteceu | O que a norma manda fazer com o passado | Equivalente na dimensão |
|---|---|---|
| Descobriu-se um erro de períodos anteriores | corrigir os números antigos, como se o erro nunca tivesse ocorrido [@cpc23, itens 5 e 42] | tipo 1, **em todas as versões** atingidas |
| Uma estimativa mudou com informação nova | não mexer no passado; vale daqui em diante [@cpc23, itens 34 e 36] | tipo 2 |
| A empresa reorganizou as áreas que divulga | refazer os períodos anteriores na divisão nova, salvo falta de informação e custo excessivo, e dizer se refez [@cpc22, item 29] | tipo 2, mais a leitura "de hoje" publicada |

As duas primeiras colunas parafraseiam os pronunciamentos brasileiros, nas versões abertas indicadas nas fontes. A terceira é desta aula, e não é orientação contábil.

A terceira linha é a que falta na frase do resumo. Uma reorganização não é erro, e o passado não era falso. Mesmo assim, comparar anos exige a mesma divisão nos dois. Se a empresa não refaz o passado, a norma pede que ela mostre o ano corrente nas **duas** divisões, com a mesma ressalva de informação e custo [@cpc22, item 30]. É o tipo 7 escrito por contadores.

Um cuidado com o tipo 1: as tabelas de resumo calculadas com o valor antigo continuam erradas até alguém refazê-las. O Kimball Group avisa disso na própria definição da técnica [@kimballtipo1].

## A mudança que o `<>` não enxerga
A carga compara o valor guardado com o que chegou. Se um dos dois for `NULL`, a comparação com `<>` não dá verdadeiro nem falso, e a mudança passa sem versão. O motivo está em [aula:null].

::: experimento Duas mudanças que somem
```sql rodar
CREATE TABLE atual AS SELECT * FROM (VALUES
  ('Ana', 'Norte'), ('Beto', NULL),
  ('Caio', 'Sul'), ('Dora', NULL)
) AS t(socio, bairro);
CREATE TABLE chegou AS SELECT * FROM (VALUES
  ('Ana', 'Leste'), ('Beto', 'Sul'),
  ('Caio', NULL), ('Dora', NULL)
) AS t(socio, bairro);

SELECT socio, a.bairro AS antes, c.bairro AS agora,
  coalesce(a.bairro <> c.bairro, false) AS com_diferente,
  a.bairro IS DISTINCT FROM c.bairro AS com_distinct
FROM atual AS a JOIN chegou AS c USING (socio)
ORDER BY socio;
```
:::

Beto informou o bairro pela primeira vez, e Caio perdeu o dele. Só `IS DISTINCT FROM` viu os dois. O caso de Caio merece uma pergunta antes de virar versão: ele deixou de ter bairro ou a origem deixou de mandar? Se for a segunda, a carga vai registrar com data e capricho uma mudança que nunca houve.

## Um caso real em que a régua mudou: 32% de queda que eram 3%
Em 1999, os Estados Unidos passaram a classificar causas de morte pela décima revisão da CID, no lugar da nona. A nova regra atribuía a outras doenças muitas mortes antes contadas como pneumonia. Para medir o efeito, a equipe do centro nacional de estatísticas de saúde classificou 1.852.671 óbitos de 1996 pelas **duas** revisões. Para gripe e pneumonia, a nova contagem era 0,6982 da antiga [@anderson2001, p. 5, 15].

| Taxa ajustada por idade, gripe e pneumonia | 1998 | 1999 | Mudança |
|---|---|---|---|
| como foi publicada em cada ano | 34,6 | 23,5 | queda de 32,1% |
| com 1998 convertido para a régua nova | 24,2 | 23,5 | queda de 2,9% |

Os números são da tabela G do relatório [@anderson2001, p. 20]. Quase toda a queda era troca de classificação. Quem visse só a série publicada comemoraria uma vitória que não houve.

O caso ensina uma coisa que nenhum tipo de SCD resolve sozinho. Guardar a versão da régua permite ler cada ano como foi lido. **Comparar** os anos pediu um estudo: classificar os mesmos casos dos dois jeitos. Os autores chamam os resultados de preliminares, porque a amostra cobria 80% dos óbitos do ano e o resto dependia de codificação manual [@anderson2001, p. 5].

## Quando a coisa se divide, não há linha para fechar
Entre 1872 e 2010, o número de municípios brasileiros passou de 642 para 5.565 [@ehrl2017, p. 216]. Um município novo pode sair de até cinco outros [@ehrl2017, p. 221]. Não existe "a versão anterior" dele. O tipo 2 supõe uma chave que permanece enquanto os atributos mudam. Aqui é a chave que nasce, some e se mistura.

Philipp Ehrl segue a saída conhecida como **área mínima comparável**: juntar em um só grupo tudo o que trocou território no período. O grupo tem fronteira fixa, e a comparação volta a valer. O preço é a nitidez: de 1872 a 2010 sobram 482 áreas [@ehrl2017, p. 217].

::: experimento Juntar o que trocou território
Sete municípios inventados. Barra nasceu de pedaços de dois.
```python rodar
origens = {
    "Vila Nova": ["Santa Rita"],
    "Barra": ["Santa Rita", "Pinhal"],
    "Lagoinha": ["Pedra Branca"],
}
hoje = ["Santa Rita", "Pinhal", "Pedra Branca", "Cedro", "Vila Nova", "Barra", "Lagoinha"]


def areas_comparaveis(hoje, origens):
    grupo = {nome: {nome} for nome in hoje}
    for novo, velhos in origens.items():
        juntos = set(grupo[novo])
        for velho in velhos:
            juntos |= grupo[velho]
        for nome in juntos:
            grupo[nome] = juntos
    return {tuple(sorted(g)) for g in grupo.values()}


for area in sorted(areas_comparaveis(hoje, origens)):
    print(len(area), ", ".join(area))
```
:::

Pinhal não perdeu nada para Vila Nova, e mesmo assim os dois acabam no mesmo grupo, ligados por Barra. É o custo do método: cada divisão cruzada engole vizinhos. A alternativa é repartir por peso, "30% da população de Barra veio de Pinhal", e aí o número deixa de ser medida e passa a ser estimativa. [aula:conforme] mostra essa conta, com os cuidados.

Lojas que se dividem, contas que se fundem e produtos vendidos em kit são o mesmo problema em escala menor. Eder e Koncilia propuseram guardar versões da estrutura e **mapeamentos** entre elas, para perguntas que atravessam períodos; lemos só o resumo [@eder2001].

## A tarde em que o mérito mudou de regional
De volta à rede Água Boa. Pessoas e números são fictícios.

Ilda dirige a Serra. Assumiu a Pedra Alta quando a unidade perdia clientes, trocou o contrato de entrega e viu a receita subir de 90 para 130 mil entre o primeiro e o segundo trimestre. Em julho, a unidade passou para o Litoral, de Otávio, porque ficou mais perto da rota dele. A decisão foi da diretoria, e fazia sentido.

Em janeiro sai o painel anual. Nara, que cuida da dimensão de unidades, tinha recebido em agosto um pedido curto: "a Pedra Alta agora é do Litoral, acerta aí". Ela acertou, sobrescrevendo. O painel mostra o Litoral com 17% de crescimento e a Serra com 5%. Na reunião, Celina, a diretora, parabeniza Otávio. Ilda diz que o número está errado. Nara abre a consulta, confere o total e responde: "está batendo".

As duas estão certas, e a conversa trava aí. O total bate. A leitura é a de hoje, e a pergunta que Celina fez em voz alta, "quem fez a rede crescer?", era outra.

**O que cada pessoa tem em jogo.** Ilda perdeu a unidade e agora perde a história dela. Se reclama, parece disputa por elogio. Otávio não pediu o crédito e percebeu o erro na hora. Ficou quieto, pensando em contar depois, e depois já era tarde. Celina prometeu às regionais que o bônus sairia "do painel", sem dizer de qual leitura. Nara é a dona da tabela no papel. Ela nunca se viu como dona da **regra**, e ninguém disse a ela que havia uma.

Nara tem três saídas. Pode mudar para a leitura da época. O Litoral salta para 60% e a Serra cai 28%, e a injustiça só troca de sinal: agora Ilda parece ter perdido mais de um quarto da receita. Pode publicar as três leituras lado a lado. É honesto e devolve a briga para a reunião, com mais números. Ou pode levar a Celina uma pergunta, e não um número: "o bônus premia o conjunto de janeiro, o de hoje ou o que cada um tinha em cada mês?".

Ela escolhe a terceira, com a tabela das três embaixo. A escolha tem preço. Atrasa o painel uma semana. Expõe que ela mexeu no passado em agosto sem avisar. E obriga Celina a decidir em voz alta algo que preferia que o sistema decidisse calado. Uma mensagem possível:

"Celina, em agosto eu troquei a regional da Pedra Alta para todo o histórico, e não só dali em diante. Isso foi uma escolha minha, sem avisar, e ela muda quem aparece crescendo. O total da rede não muda. Para o bônus, preciso que você escolha uma destas três regras até quinta. A minha sugestão é a de janeiro, porque foi quando as metas foram combinadas, com a Pedra Alta mostrada em linha separada. O que você decidir vai escrito no rodapé do painel."

### O que a pesquisa diz, e até onde
Kirk Smith, Eli Jones e Edward Blair estudaram justamente a troca de territórios entre vendedores. Pelo resumo, que é o que lemos, a troca costuma desmotivar, e o que a chefia faz na implantação muda o resultado. Para quem ganhou potencial, funcionaram melhor as ações baseadas na teoria da expectativa, que liga esforço a recompensa. Para quem **perdeu** território, funcionaram melhor as ações ligadas à justiça [@smith2000]. É um estudo de vendas, de 2000, e não de painéis. A ponte é desta aula: para Ilda, a regra do histórico é uma dessas ações de justiça.

Há o argumento contrário, e ele é bom. A norma contábil manda refazer o passado na divisão nova, porque quem lê precisa comparar [@cpc22, item 29]. Quem defende a leitura de hoje não está roubando mérito de ninguém. O que a norma também pede é **dizer** que o passado foi refeito. Foi essa parte que faltou em agosto.

::: exercicio O pedido de agosto, de novo
Você cuida da dimensão de unidades. Chega a mensagem: "a Pedra Alta agora é do Litoral, acerta aí". Escreva a resposta, em até cinco frases, antes de mudar qualquer linha.
:::
::: solucao
Uma versão: "Acerto hoje. Uma pergunta antes: a mudança vale desde 1º de julho ou é para tratar a unidade como se sempre tivesse sido do Litoral? Se for desde julho, os relatórios do primeiro semestre continuam na Serra, e o Litoral vai mostrar um salto que é só a troca. Se for desde sempre, o histórico das duas regionais muda, e eu aviso a Ilda e o Otávio antes. Sem resposta até amanhã ao meio-dia, registro desde julho, que dá para desfazer."

**Correção, de 0 a 5.** Pergunta pela data de validade, e não só pelo valor (1). Mostra o efeito de cada resposta no que as pessoas vão ver (2). Inclui quem perde na conversa (1). Diz o que fará no silêncio, escolhendo o caminho que preserva informação (1). Tire um ponto se a resposta explicar tipos de SCD a quem pediu: a pessoa precisa escolher uma consequência, e não uma técnica.
:::

**Um degrau acima.** Uma principal ouve "está batendo" e "está errado" e procura a pergunta que cada lado respondeu, antes de abrir a consulta. Quem dirige lê outra coisa: ao prometer um bônus "do painel", Celina entregou a uma tabela uma decisão que era dela. A regra de como tratar unidades que mudam de mãos cabe em uma linha e precisava existir em janeiro, quando ninguém sabia quem ganharia com ela.

## A história também guarda o que a pessoa pediu para apagar
Uma dimensão de sócios do tipo 2 é uma lista de todos os endereços em que alguém morou. Ela é mais sensível do que o cadastro atual, e costuma receber menos cuidado, porque ninguém a vê como cadastro. Um pedido de eliminação precisa alcançar todas as versões, e não só a vigente. Os direitos e as exceções estão em [aula:titular], e a decisão de quanto tempo guardar é de quem responde pela proteção de dados.

Uma prática que ajuda, e que é recomendação desta aula: guardar na dimensão só o grão que a pergunta usa. O repasse usa o bairro. A rua não precisa de história.

# agora
## Um roteiro para escolher o tipo, atributo por atributo
Faça uma linha por atributo. Pare na primeira resposta que decidir.

1. **Alguém calcula dinheiro, meta ou obrigação com ele?** Então a história importa. Siga. Se não, sobrescreva.
2. **O fato tem data, e a data é a do acontecimento?** Sem ela, não há como escolher versão. Resolva isso antes.
3. **Quantas vezes por ano ele muda, por pessoa?** Até umas poucas, tipo 2. Todo mês ou mais, dimensão à parte ou tabela de fatos própria.
4. **As duas leituras serão pedidas?** Quase sempre sim. Guarde a chave da pessoa no fato, além da chave da versão.
5. **Quem decide a regra quando a mudança vem de uma reorganização?** Escreva o nome. Se ninguém aceitar, a regra ainda não existe.

```svg alt="Quatro motivos de mudança e o tratamento: erro, corrigir tudo; mundo mudou, guardar os dois; divisão mudou, duas leituras; partiu ou juntou, ponte com peso" legenda="Comece pela coluna da esquerda. O motivo da mudança decide o que fazer com o passado, e só então aparece o número da técnica."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><text x="78" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">o que houve</text><text x="232" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">o passado</text><text x="346" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">técnica</text><rect x="8" y="36" width="142" height="38" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="79" y="61" fill="#e6edf3" font-size="15" text-anchor="middle">estava errado</text><rect x="168" y="36" width="130" height="38" rx="7" fill="#fb8b8b"/><text x="233" y="61" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">corrige tudo</text><path d="M150 55H168M298 55H308" stroke="#fb8b8b" stroke-width="2.5"/><text x="312" y="61" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">tipo 1</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.0s" repeatCount="indefinite" path="M150 55H168"/></circle><rect x="8" y="86" width="142" height="38" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="79" y="111" fill="#e6edf3" font-size="15" text-anchor="middle">o mundo mudou</text><rect x="168" y="86" width="130" height="38" rx="7" fill="#34d399"/><text x="233" y="111" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">guarda os dois</text><path d="M150 105H168M298 105H308" stroke="#34d399" stroke-width="2.5"/><text x="312" y="111" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">tipo 2</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.45s" repeatCount="indefinite" path="M150 105H168"/></circle><rect x="8" y="136" width="142" height="38" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="79" y="161" fill="#e6edf3" font-size="15" text-anchor="middle">mudou a divisão</text><rect x="168" y="136" width="130" height="38" rx="7" fill="#6aaeff"/><text x="233" y="161" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">duas leituras</text><path d="M150 155H168M298 155H308" stroke="#6aaeff" stroke-width="2.5"/><text x="312" y="161" fill="#6aaeff" font-size="15" text-anchor="start" font-weight="700">tipo 6 ou 7</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.9s" repeatCount="indefinite" path="M150 155H168"/></circle><rect x="8" y="186" width="142" height="38" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="79" y="211" fill="#e6edf3" font-size="15" text-anchor="middle">partiu ou juntou</text><rect x="168" y="186" width="130" height="38" rx="7" fill="#c084fc"/><text x="233" y="211" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">ponte com peso</text><path d="M150 205H168M298 205H308" stroke="#c084fc" stroke-width="2.5"/><text x="312" y="211" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">sem tipo</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-1.35s" repeatCount="indefinite" path="M150 205H168"/></circle></svg>
```

## Exercícios do básico ao de qualificação
::: exercicio Em que versão cai?
As versões de Lia são: Centro, de 2025-02-01 a 2025-08-10; Porto, de 2025-08-10 a 9999-12-31. Diga o bairro para fatos em 2025-02-01, 2025-08-09, 2025-08-10 e 2025-01-31.
:::
::: solucao
Centro, Centro, Porto e nenhum. O último é um fato anterior à primeira versão. Ele some em uma junção interna. Ou o fato tem data errada, ou Lia existia antes de alguém cadastrá-la. Não estique a primeira versão para trás sem perguntar: uma saída honesta é uma versão "desconhecido" que aparece no relatório.
:::

::: exercicio Cinco atributos, cinco decisões
Uma escola de música tem na dimensão de alunos: data de nascimento, telefone, modalidade de bolsa, professor atual e pontuação semanal de presença. Escolha o tratamento de cada um e diga a pergunta que o justifica.
:::
::: solucao
**Data de nascimento**: tipo 1. Ela não muda; se mudou, estava errada, e a correção vale para trás. **Telefone**: tipo 1, porque ninguém pergunta para que número se ligava em março. **Bolsa**: tipo 2, porque decide quanto a escola deixou de cobrar em cada mês. **Professor atual**: tipo 2, com a chave da pessoa no fato, porque "alunos de hoje" e "alunos da época" serão pedidos. **Pontuação semanal**: não é atributo, é medida. Vai para uma tabela de fatos com uma linha por aluno e semana ([aula:grao]).

Outra resposta defensável põe o tipo 0 na data de nascimento, desde que exista um caminho de correção. Quem escolheu tipo 2 para tudo acertou as respostas e errou o custo: a pontuação criaria uma versão por aluno por semana.
:::

::: exercicio As duas leituras sem escrever duas consultas
Monte o tipo 6: acrescente às versões de Téo e Lia uma coluna `bairro_atual` e mostre o total das contribuições pelos dois bairros. Diga que linhas precisam ser regravadas na próxima mudança.
:::
::: solucao
```sql rodar
CREATE TABLE dim_socio AS SELECT * FROM (VALUES
  (1, 'Téo', 'Norte', DATE '2024-01-10', DATE '2026-03-15'),
  (2, 'Téo', 'Sul', DATE '2026-03-15', DATE '9999-12-31'),
  (3, 'Lia', 'Norte', DATE '2024-05-02', DATE '9999-12-31')
) AS t(sk, socio, bairro, inicio, fim);
CREATE TABLE contribuicoes AS SELECT * FROM
  (VALUES (1, 50), (2, 70), (3, 40)) AS t(sk, valor);

ALTER TABLE dim_socio ADD COLUMN bairro_atual VARCHAR;
UPDATE dim_socio AS d SET bairro_atual = a.bairro
FROM dim_socio AS a
WHERE a.socio = d.socio AND a.fim = '9999-12-31';

SELECT bairro AS da_epoca, bairro_atual AS de_hoje,
  sum(valor) AS total
FROM contribuicoes JOIN dim_socio USING (sk)
GROUP BY ALL ORDER BY 1, 2;
```
Na próxima mudança de Téo, **todas** as versões dele são regravadas, porque a coluna atual se repete em cada uma. O tipo 7 evita isso com uma segunda chave no fato. Repare no nome `bairro_atual`: Ross pede rótulos bem distintos para as duas leituras [@ross2013]. Duas colunas chamadas "bairro" em um painel são um convite ao engano.
:::

::: exercicio Quanto a carga semanal perde?
Um plano muda em média quatro vezes por ano. Compare carga diária e semanal pela fórmula. Depois diga por que o número real pode ser pior.
:::
::: solucao
Com carga diária, $\lambda T = 4/365 \approx 0{,}011$, e a parte vista é cerca de 99,5%. Com carga semanal, $\lambda T = 28/365 \approx 0{,}077$, e a parte vista é cerca de 96,3%. A perda se aproxima de $\lambda T / 2$: 0,5% e 3,8%.

Pode ser pior porque as mudanças não caem ao acaso. Quem contrata o plano errado o corrige no mesmo dia. A fórmula também não conta o vai e volta, que some inteiro entre duas fotos.
:::

::: exercicio Um teste que o total não substitui
Mostre um exemplo de duas pessoas e dois fatos em que todos os fatos acham exatamente uma versão, o total confere e **todos** os subtotais estão errados. Depois proponha um teste que pegaria o caso.
:::
::: solucao
Ana mudou do Norte para o Sul e Beto, do Sul para o Norte, os dois em 1º de março. Cada um contribuiu em fevereiro, Ana com 10 e Beto com 30. O certo é Norte 10 e Sul 30. Se a carga usa a versão atual, sai Sul 10 e Norte 30. O total é 40 nos dois casos.

O teste: escolha pessoas com mudança conhecida e confira o fato da véspera e o do próprio dia. Em escala, compare a versão gravada no fato com a que a junção por data encontraria, e conte as diferenças. Esse teste precisa das duas chaves, da versão e da pessoa.
:::

::: exercicio Nível de qualificação: a rede que comprou outra
Uma rede de farmácias fictícia, a Bem-te-vi, comprou a Sabiá em maio. Você tem 14 meses de vendas das duas. (1) A Sabiá tinha 40 lojas; 6 foram fechadas e as vendas delas migraram, em parte, para lojas vizinhas da Bem-te-vi. (2) As categorias de produto das duas eram diferentes, e a nova lista só existe desde julho. (3) A diretora comercial quer "o crescimento do ano, comparável". (4) O contrato de compra prevê um pagamento extra aos antigos donos se as lojas da Sabiá crescerem 8% **no perímetro da data da compra**. (5) A pessoa que conhecia as categorias da Sabiá sai em três semanas.

Proponha o modelo das dimensões loja e produto, diga que números você publica e em que ordem trabalha. Aponte o que não dá para saber.
:::
::: solucao
**Leitura do caso.** Há quatro problemas com nomes parecidos. Loja que muda de dono é atributo que muda: tipo 2, com vigência desde maio. Loja que fecha com migração de vendas é divisão: não há versão que conserte. Categoria nova é troca de régua. O perímetro do contrato é uma leitura fixa, na data da compra.

**Loja.** Tipo 2 para dono e regional, chave da loja no fato, e um atributo que nunca muda, `perimetro_compra`, preenchido na data do contrato. É tipo 0 e existe para que ninguém recalcule essa lista depois. A definição exata do perímetro sai do contrato, com o jurídico, e não da equipe de dados.

**Produto.** Guardar a categoria antiga de cada rede e a nova, em colunas distintas. Para os meses anteriores a julho, classificar os produtos das duas redes pela lista nova. Onde um item antigo se reparte em dois novos, medir em uma amostra, como fizeram com a CID, e publicar a conversão como estimativa.

**Números.** (a) Vendas publicadas, da época. (b) Vendas comparáveis: as duas redes somadas nos 14 meses, no agrupamento novo, com aviso de que o passado foi refeito. (c) Perímetro do contrato, com regra escrita. O crescimento de uma loja da Bem-te-vi que recebeu clientes de uma loja fechada não separa mérito de migração, e isso se escreve.

**Ordem.** Primeiro as categorias, porque o conhecimento vai embora em três semanas. Depois a lista do perímetro, porque há dinheiro e terceiros. Por último o painel comparável.

**Correção, de 0 a 10.** Distingue as quatro naturezas da mudança (3). Congela o perímetro e manda a definição para quem responde pelo contrato (2). Publica conversão como estimativa, com amostra (2). Começa pelo que vai se perder (1). Diz o que não se sabe, em especial a migração de clientes (2). Uma resposta que põe tipo 2 em tudo e segue adiante fica em 3: usou a ferramenta certa em um dos quatro problemas.
:::

## Uma pesquisa que cabe em um mês
**Pergunta.** Que parte das mudanças de um atributo a sua dimensão perde, e com quanto atraso ela registra as que vê?

**Método.** Escolha dois atributos, um calmo e um inquieto. Por trinta dias, compare as versões gravadas com o registro de alterações da origem, com autorização de quem cuida dela. Conte mudanças, versões e o atraso entre as duas datas. Compare com a fórmula desta aula.

**Ameaças à validade.** O registro da origem pode estar incompleto. Trinta dias podem cair em época de campanha. Se o resultado for pior que a fórmula, o candidato mais provável é a mudança em bando: teste contando quantas têm outra a menos de uma hora.

**O que fazer com o resultado.** Se a perda não muda nenhuma decisão, escreva isso na definição da tabela e pare.

# lembrar
## O que é prova, o que é medida e o que é escolha
**Provado aqui**, com as hipóteses escritas: períodos que incluem o começo e excluem o fim cobrem cada dia uma vez; o total preservado não prova a versão certa; a dimensão derivada do conjunto de acontecimentos não depende da ordem de chegada; a parte das mudanças vista por uma foto, se elas chegam ao acaso.

**Medido por outros:** a queda de 32,1% que virou 2,9% ao unificar a régua [@anderson2001, p. 20]; 5.565 municípios que viram 482 áreas comparáveis [@ehrl2017, p. 216, 217].

**Escolha:** que atributos merecem história, qual leitura o painel mostra primeiro, quanto tempo guardar.

**Até onde lemos.** As técnicas numeradas vêm de quem as vende e ensina, o Kimball Group, e o que há de medida independente sobre elas é pouco. Uma revisão de 2024, da Nicarágua, conclui que os tipos de Kimball são muito usados, quase sempre com adaptação [@lanzas2024, p. 157]. Ela junta poucos trabalhos e não mede resultado. Craig Stanfill comparou cinco implementações de carga do tipo 2 em uma plataforma comercial e relata que todas crescem com a máquina. Só lemos o resumo, e o estudo foi feito no ambiente que ele avalia [@stanfill2012].

## O debate: mais tipos ou um modelo com tempo de verdade?
::: debate Numerar técnicas ou tratar o tempo no modelo
**A favor dos tipos.** São tabelas comuns, que qualquer banco e qualquer ferramenta de painel entendem. A equipe conversa por números, e o custo é conhecido.

**A favor do modelo temporal.** Benhissen, Bentayeb e Boussaid lembram que os tipos 0 e 1 perdem informação, que o tipo 3 não serve para mudanças repetidas, porque pede outra coluna a cada uma, e que a dimensão pequena resolve um caso particular [@benhissen2023, p. 42]. Eles põem dois tempos em cada entidade e **também em cada ligação** entre elas. Ahmed e colegas propõem um modelo multidimensional em que as operações de análise já carregam o tempo, e o traduzem para SQL comum; lemos só o resumo [@ahmed2020].

**A leitura da aula.** Os dois lados respondem a perguntas diferentes. Os tipos dizem como guardar. O modelo temporal diz o que a pergunta significa. Comece pelo segundo no papel, escrevendo a leitura desejada, e guarde com o tipo mais barato que a sustente.
:::

## Problemas em aberto
::: aberto Quando muda a própria medida
Goller e Berger chamam atenção para o outro lado: a fórmula de uma medida também muda, como uma nota de risco recalibrada, e os valores de antes e de depois deixam de ser comparáveis. Propõem tipos de medida que muda devagar, à imagem das dimensões. Lemos só o resumo [@goller2013]. **Como investigar:** em uma empresa com nota recalibrada, contar quantos painéis misturam versões sem aviso. **Ameaça:** a contagem depende de as versões estarem registradas, e o problema existe onde não estão.
:::

::: aberto Mudança de forma, e não só de conteúdo
Colunas nascem, níveis de hierarquia somem. Em 2009, Golfarelli e Rizzi já separavam mudança de dados e mudança de esquema em um panorama do campo, e discutiam questões em aberto diante das ferramentas comerciais; lemos só o resumo [@golfarelli2009]. **Como investigar:** acompanhar por um ano as mudanças de forma de uma dimensão real e testar quantas consultas antigas continuam com o mesmo sentido, e não só rodando.
:::

## O que faria esta aula mudar de conselho
- Se a sua origem já guarda períodos de validade confiáveis, copie-os. Comparar fotos só estragaria uma história boa.
- Se um estudo com várias empresas mostrar que a leitura da época quase nunca é pedida, o tipo 2 por padrão deixa de se pagar.
- Se os motores analíticos passarem a recusar períodos sobrepostos e com buraco, parte dos testes daqui vira linha de definição de tabela.

## Para a segunda-feira
Abra a dimensão mais usada da sua equipe e responda por escrito: a data de início é a do mundo ou a da carga? O que acontece com quem some da origem? Que leitura o painel principal mostra, e onde isso está dito? Se a última resposta for "em lugar nenhum", escreva uma linha de rodapé hoje. O próximo passo é fazer duas áreas usarem a mesma dimensão, em [aula:conforme].
