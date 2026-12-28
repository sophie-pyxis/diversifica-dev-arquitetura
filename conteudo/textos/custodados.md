# ideia
## Um conjunto de dados tem quatro contas, e cada uma obedece a outra causa
Uma fatura de nuvem agrupa o gasto por serviço. Isso esconde a pergunta que interessa a quem cuida de uma tabela: *quanto custa esta aqui, e por quê?* Para responder, separe o que faz cada parcela crescer.

::: definicao Custo de um conjunto de dados
Em um mês, o custo de um conjunto é
$$ C = \underbrace{g\,S}_{\text{guardar}} + \underbrace{n\,c_t}_{\text{transformar}} + \underbrace{\sum_{j} r\,L_j}_{\text{ler}} + \underbrace{m\,D}_{\text{mover}} $$
em que $S$ é o tamanho guardado, contando cópias; $n$ é o número de cargas e $c_t$ o custo de cada uma; $L_j$ é quanto a leitura $j$ percorre; $D$ é o que sai para outro lugar; e $g$, $r$ e $m$ são preços.
:::

| Parcela | Cresce com | Quem decide | Pergunta que a reduz |
|---|---|---|---|
| guardar | tempo e cópias | quem define o prazo | por quanto tempo? |
| transformar | frequência das cargas | quem prometeu o atraso | de quanto em quanto tempo? |
| ler | uso vezes tamanho percorrido | quem desenha a tabela e a consulta | o que precisa ser lido? |
| mover | distância e saída | quem desenha a arquitetura | precisa sair daqui? |

A terceira coluna explica por que a conta de dados briga tanto. As quatro decisões costumam estar com quatro pessoas. Quem escreve a consulta não escolheu o formato. Quem prometeu "sempre atualizado" não vê o preço da carga.

```svg alt="Quatro barras de cem por cento. Tabela de visitas: 98% ler. Arquivo bruto: 80% guardar e 20% ler. Resumo a cada cinco minutos: quase 100% transformar. Fotos para parceiros: 91% mover" legenda="Cada barra é a conta de um conjunto do museu, com preços inventados. Procure a fatia maior em cada uma. O mesmo conselho não serve para duas delas."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><text x="20" y="27" font-size="15" text-anchor="start" fill="#e6edf3">tabela de visitas</text><rect x="20" y="34" width="7.2" height="30" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><rect x="27.2" y="34" width="352.8" height="30" fill="#facc15" stroke="#0f1419" stroke-width="1.5"/><text x="203.6" y="54" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">ler 98%</text><text x="20" y="89" font-size="15" text-anchor="start" fill="#e6edf3">arquivo bruto</text><rect x="20" y="96" width="288" height="30" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><text x="164" y="116" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">guardar 80%</text><rect x="308" y="96" width="72" height="30" fill="#facc15" stroke="#0f1419" stroke-width="1.5"/><text x="344" y="116" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">20%</text><text x="20" y="151" font-size="15" text-anchor="start" fill="#e6edf3">resumo a cada 5 min</text><rect x="20" y="158" width="360" height="30" fill="#c084fc" stroke="#0f1419" stroke-width="1.5"/><text x="200" y="178" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">transformar 100%</text><text x="20" y="213" font-size="15" text-anchor="start" fill="#e6edf3">fotos para parceiros</text><rect x="20" y="220" width="14.4" height="30" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><rect x="34.4" y="220" width="18" height="30" fill="#facc15" stroke="#0f1419" stroke-width="1.5"/><rect x="52.4" y="220" width="327.6" height="30" fill="#f472b6" stroke="#0f1419" stroke-width="1.5"/><text x="216.2" y="240" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">mover 91%</text><rect x="20" y="268" width="14" height="14" fill="#6aaeff"/><text x="40" y="280" font-size="15" text-anchor="start" fill="#a9b7c6">guardar</text><rect x="112" y="268" width="14" height="14" fill="#c084fc"/><text x="132" y="280" font-size="15" text-anchor="start" fill="#a9b7c6">transformar</text><rect x="236" y="268" width="14" height="14" fill="#facc15"/><text x="256" y="280" font-size="15" text-anchor="start" fill="#a9b7c6">ler</text><rect x="296" y="268" width="14" height="14" fill="#f472b6"/><text x="316" y="280" font-size="15" text-anchor="start" fill="#a9b7c6">mover</text></svg>
```

Os preços do desenho são inventados, e a forma dele é a lição. **Não existe "o problema do custo de dados".** Existe a parcela que pesa em cada conjunto. Uma campanha geral de limpeza acerta o segundo e não encosta nos outros três.

## O preço da leitura depende do relógio que o fornecedor usa
O museu paga por dado percorrido. Outros serviços cobram por tempo de máquina ligada. A diferença muda o conselho.

Srivastava e Fernandez puseram os dois modelos lado a lado: 6,25 dólares por TB lido em um, 1 dólar por hora em outro. A pergunta que percorre 1,9 TB em meia hora custa 11,88 no primeiro e 0,50 no segundo. A que percorre 0,5 TB e pensa por cinco horas e meia custa 3,13 no primeiro e 5,50 no segundo [@srivastava2024, p. 3524]. **A consulta não tem um custo próprio. Ela tem um custo em cada tabela de preços.** Repartindo o trabalho entre os dois modelos, os autores baixaram a conta de alguns conjuntos de consultas em até 56% [@srivastava2024, p. 3524]. É o melhor caso relatado, e parte dele veio com horas de demora a mais.

Consequência prática, antes de qualquer obra:

| | Paga por dado percorrido | Paga por tempo de máquina |
|---|---|---|
| ler menos colunas | baixa a conta na hora | baixa se a máquina desligar antes |
| consulta mal escrita que pensa muito | não aparece na conta | é o que mais pesa |
| duas consultas ao mesmo tempo | pagam duas vezes | podem dividir a mesma máquina |
| ninguém consulta de madrugada | custa zero | custa, se ficou ligada |

A segunda linha é uma surpresa comum. Uma equipe que muda de um modelo para o outro leva as mesmas consultas e descobre outra lista de culpadas.

## A pergunta de 1987 que ainda organiza a conta
Guardar perto ou buscar de novo? Em 1987, Jim Gray e Franco Putzolu puseram número nisso. Um registro de 1 KB lido a cada cinco minutos deveria morar na memória, porque o preço de mantê-lo ali igualava o preço de ir ao disco buscá-lo [@appuswamy2019, p. 114]. O raciocínio é um **ponto de equilíbrio**: existe um intervalo entre leituras em que as duas contas empatam.

O número envelheceu e a ideia não. Uma revisão de 2019 refez a conta com preços novos: entre memória e disco rígido, os cinco minutos viraram cerca de quatro horas [@appuswamy2019, p. 114]. A regra não era "cinco minutos". Era "divida um preço pelo outro, e refaça quando os preços mudarem".

Faça o mesmo com o museu. Guardar 1 TB custa 20 por mês. Ler 1 TB custa 5. Quatro leituras completas por mês igualam a guarda, uma a cada sete dias e meio.

::: definicao Intervalo de equilíbrio
É o tempo entre duas leituras completas em que ler custa o mesmo que guardar: $T^\ast = r/g$, medido em meses quando $g$ é por mês. Com $r = 5$ e $g = 20$, $T^\ast = 0{,}25$ mês.
:::

Chame isso de **regra da semana** do museu. Uma tabela lida inteira mais de uma vez por semana é um problema de leitura. Uma que passa meses sem ser lida é um problema de guarda. O cálculo leva um minuto e diz por onde começar em cada tabela, com os *seus* preços.

## Quem cuidava de papel já separava uso de valor
Decidir por quanto tempo guardar é uma profissão antiga. A arquivologia dividiu os documentos por idade muito antes de existir disco. A lei brasileira de arquivos, de 1991, usa três nomes [@lei8159, art. 8]:

- **correntes**: em andamento, ou consultados com frequência;
- **intermediários**: já sem uso diário, aguardam a eliminação ou a guarda definitiva;
- **permanentes**: têm valor histórico, de prova ou de informação, e ficam para sempre.

Repare no que a lista faz. A primeira classe fala de **frequência de uso**. A terceira fala de **valor**, e não menciona uso nenhum. Um documento permanente pode passar trinta anos sem ser aberto. A ferramenta de nuvem que sugere apagar o que está "sem acesso há 90 dias" conhece só o primeiro critério.

A mesma lei exige autorização da instituição arquivística para eliminar documento público [@lei8159, art. 9]. Quem trabalha em órgão público tem, portanto, uma pessoa a consultar que não aparece no painel de custos. E apagar também pede técnica: uma dissertação da UFPB sobre a Justiça do Trabalho na Paraíba trata do descarte de processos digitais depois do prazo da tabela, e lembra que, ao contrário do papel picado, o digital precisa de procedimento próprio para não ser recuperado [@silva2015].

O vocabulário resolve uma briga frequente. "Ninguém usa" responde se o dado é corrente. Não responde se ele é permanente. São duas perguntas, feitas a duas pessoas.

## O que é desta aula e o que é das vizinhas
O formato por colunas está em [aula:colunar] e, por dentro, em [aula:parquet]. Dividir a tabela em pedaços sem criar arquivos demais é [aula:particao]. A escolha entre classes de armazenamento, com preço de guarda e de resgate, é [aula:classearmaz]. O preço de cruzar uma rede é [aula:egresscusto]. O papel de cada pessoa na conta é [aula:finops], e a ordem para crescer nisso é [aula:crawl].

Aqui fica a costura: descobrir **qual das quatro parcelas** merece trabalho, até onde cortar, e quem precisa ser ouvido antes de apagar.

## Custo baixo não é o objetivo
Uma tabela que ninguém lê tem custo de leitura zero. Ela venceria qualquer lista de "conjuntos mais eficientes". A que custa mais pode ser a que sustenta a decisão mais importante da casa. A medida que ajuda é o custo por uso que vale: por escola recebida, por relatório lido, por fraude evitada. Escolher essa unidade é assunto de [aula:unitario].

Guarde uma assimetria para o resto da aula. **Ler demais custa dinheiro e se conserta na semana seguinte. Apagar errado pode não ter conserto.** As duas parcelas aparecem na mesma fatura, e não pedem a mesma coragem.

# imagine
## A estante de verdade foi medida
A biblioteca com livros que ninguém abre tem um estudo atrás dela. Em 2008, pesquisadores acompanharam por três meses dois servidores de arquivos de uma empresa de tecnologia, com 22 TB em uso e mais de 1.500 pessoas. Um atendia engenharia; o outro, marketing, vendas e finanças. **Mais de 90% do armazenamento ativo não foi tocado** no período [@leung2008, p. 216].

Leia com duas ressalvas. São arquivos de escritório de uma empresa só, e não tabelas na nuvem. E "não foi tocado em três meses" não quer dizer "pode apagar". O contrato de aluguel do prédio também passa anos na gaveta.

## Onde a enciclopédia engana
**Abrir o livro não gasta o livro.** Na biblioteca, o décimo leitor não custa mais do que o primeiro. Na cobrança por leitura, cada um paga a travessia inteira.

**O livro tem índice pronto.** Alguém organizou a enciclopédia em ordem. Se as páginas estivessem embaralhadas, saber que a resposta está em "Peru" não ajudaria. Uma tabela em desordem é assim, e a parte "Veja acontecer" mede quanto isso custa.

**A estante é visível.** As cópias do museu aparecem em uma lista. As leituras não aparecem em lugar nenhum até alguém juntar o registro de consultas. O que se vê vira o que se discute.

**Livro jogado fora se compra de novo.** O registro de visitas de 2019 não está à venda.

# preveja
## A resposta errada vem do que está à vista
"Apagar cópias" é a resposta de quem olha a lista de arquivos. "Ler menos" é a de quem olha o registro de consultas. As duas pessoas são competentes. Elas estão diante de telas diferentes. Antes de discutir a solução, pergunte que tela cada uma abriu.

O que se sabe sobre o que há nesses registros surpreende até quem trabalha com eles.

## O que as medições mostram
| Onde se mediu | O que se achou | O que isso sugere |
|---|---|---|
| frota do Amazon Redshift | em metade dos conjuntos de máquinas, 80% das consultas repetem outra já feita, palavra por palavra [@vanrenen2024, p. 3695] | a mesma resposta é paga muitas vezes |
| mesma frota | cerca de 40% das consultas também escrevem, e elas gastam mais tempo do que as que só leem [@vanrenen2024, p. 3696] | transformar pode pesar mais do que ler |
| cinco conjuntos da Microsoft | em todos menos um, mais de 45% dos trabalhos refazem um cálculo que outro também faz [@jindal2018, p. 2] | equipes diferentes pagam pelo mesmo passo |
| servidores de arquivos, 2008 | mais de 90% sem uso em três meses [@leung2008, p. 216] | guardar sem usar é o normal |

Os dois primeiros estudos vêm de quem vende o serviço, com dados que ninguém de fora poderia ver. A equipe da Amazon publicou uma amostra de três meses, para que outras pessoas construam testes mais realistas [@vanrenen2024, p. 3694]. Tome os números como retrato de *uma* clientela.

A segunda linha merece atenção, porque contraria a lição do museu. Ali, ler era 98%. Em muitas casas com cargas de hora em hora, a parcela maior é **transformar**. Quem decorou "o problema é a leitura" vai otimizar a parcela errada na próxima empresa. O que se leva do museu é o gesto de Noemi: separar a conta antes de opinar.

## Poucas consultas carregam a conta
Há outra previsão que falha: imaginar o custo espalhado por igual. Na frota do Redshift, as consultas que passam de um minuto são menos de 1% do total e somam cerca de 77% do tempo de execução. No outro extremo, 62% das consultas terminam em até um décimo de segundo e, juntas, não chegam a meio por cento do tempo [@vanrenen2024, p. 3696]. A soma das faixas é desta aula.

Isso muda o primeiro passo. Uma palestra para trezentas pessoas sobre "escrever consultas econômicas" fala com quem gera quase nada. Uma tarde com as vinte consultas mais caras do mês fala com a conta. Primeiro a lista, depois o treinamento, se ainda fizer falta.

O mesmo estudo guarda uma lição sobre promessas. Se 80% das consultas se repetem, guardar respostas prontas deveria acertar 80% das vezes. O sistema já fazia isso, e acertava perto de 20% [@vanrenen2024, p. 3700]. Entre uma pergunta e sua repetição, alguém escreve na tabela, e a resposta guardada perde a validade. **Repetição é um teto de economia, e não uma previsão dela.**

## Por que ninguém apaga
Se quase tudo fica parado, por que não sai? Pesquisadores britânicos reuniram em grupos de conversa onze pessoas de uma grande empresa, todas com tendência alta a acumular arquivos. Três achados do resumo [@mckellar2024]:

- as pessoas guardavam para se proteger, por ansiedade ligada a uma **cultura de culpa** e à necessidade de prestar contas;
- elas conheciam as regras de retenção e a de proteção de dados, e usavam atalhos para guardar além do prazo;
- os limites técnicos impostos para reduzir dados eram, muitas vezes, contraproducentes.

São onze pessoas, escolhidas por acumular. O estudo não diz quanta gente age assim. Ele muda a pergunta, e isso já ajuda. "Por que você ainda tem isto?" soa como acusação e recebe defesa. "Do que você se protege guardando isto?" recebe informação. Às vezes a resposta é um risco real que a empresa nunca tratou.

## Quatro previsões e o que a conta responde
| Previsão | Resposta |
|---|---|
| "armazenamento é barato, guarde tudo" | barato por mês, e a soma cresce com o quadrado do tempo |
| "resumo pronto sempre economiza" | só se for lido mais vezes do que é refeito |
| "coluna a menos, conta a menos" | depende do tamanho *daquela* coluna |
| "quem muda mais deve ser atualizado mais" | nem sempre; há um teorema contra |

A última linha é a menos intuitiva da aula. Ela vem em "Linha a linha".

# rodar
## O oitavo da coluna era uma suposição, e dá para medir
Noemi usou "uma coluna em oito". A aula avisou: isso supõe colunas do mesmo tamanho. Quase nunca são. O programa abaixo cria 100 mil visitas inventadas, grava um arquivo por colunas e mede duas coisas: quanto cada coluna ocupa, e quanto se lê para contar escolas em um único dia, com o arquivo em ordem e embaralhado. Ele roda de verdade, e você pode mudar as colunas.

```python rodar
import duckdb

db = duckdb.connect()
db.execute("set threads = 1")
db.execute("""
    create table visitas as
    select (i * 365 // 100000)::smallint as dia,
           ['rio', 'mar', 'chuva', 'poço', 'gelo']
               [(1 + hash(i) % 5)::int] as sala,
           hash(i + 200000) % 5 = 0 as escola,
           (5 + hash(i + 400000) % 176)::smallint as minutos,
           md5(i::varchar) as comentario
    from range(100000) t(i)
""")


def gravar(nome, ordem):
    db.execute(f"""
        copy (select * from visitas order by {ordem})
        to '{nome}' (format parquet, row_group_size 10240)
    """)


def tamanho(nome, colunas, dia=None):
    # com um dia pedido, pula o bloco que não pode contê-lo
    filtro = (
        "true"
        if dia is None
        else f"""
        row_group_id in (
            select row_group_id from parquet_metadata('{nome}')
            where path_in_schema = 'dia'
              and {dia} between try_cast(stats_min_value as int)
                  and try_cast(stats_max_value as int))
    """
    )
    return db.execute(f"""
        select sum(total_compressed_size)
        from parquet_metadata('{nome}')
        where path_in_schema in {tuple(colunas)} and {filtro}
    """).fetchone()[0]


gravar("certo.parquet", "dia, comentario")
gravar("solto.parquet", "hash(comentario)")
nomes = ["dia", "sala", "escola", "minutos", "comentario"]
tudo = tamanho("certo.parquet", nomes)
print("parte de cada coluna no arquivo")
for nome in nomes:
    parte = 100 * tamanho("certo.parquet", [nome, ""]) / tudo
    print(f"  {nome:<11}{parte:5.1f}%")

print("lido para contar escolas no dia 200")
for rotulo in ("certo", "solto"):
    lido = tamanho(rotulo + ".parquet", ["dia", "escola"], 200)
    parte = 100 * lido / tudo
    casas = 1 if parte > 1 else 2  # o resto varia com o computador
    print(f"  {rotulo:<7}{round(parte, casas):5}%")
```

**A coluna de comentários é 95% do arquivo.** Se Gil pedisse só ela, a "leitura de uma coluna em cinco" economizaria 5%. Como ele pede o dia e a marca de escola, lê menos de 1%. O número que vale é o peso das colunas *pedidas*, e não a quantidade delas. Peça o tamanho por coluna antes de prometer economia.

**A ordem das linhas vale mais de 80 vezes.** Os dois arquivos têm as mesmas linhas. No primeiro, o dia 200 está em um bloco só, e os outros nove são pulados pela anotação de mínimo e máximo. No segundo, todo bloco tem visitas de todos os dias, e nada pode ser pulado. O mecanismo está em [aula:parquet].

```svg alt="Dois arquivos com dez blocos e cinco colunas. No arquivo em ordem de dia, só um bloco tem duas colunas coloridas. No arquivo fora de ordem, os dez blocos têm as duas colunas coloridas" legenda="Colorido é o que a consulta precisa ler. Os dois arquivos têm as mesmas linhas. A coluna larga é o comentário, que ocupa 95% do espaço e não foi pedida. Figura fora de escala."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="104" y="26" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">em ordem de dia</text><rect x="24" y="40" width="10" height="13" rx="2" fill="#2a3441"/><rect x="37" y="40" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="40" width="10" height="13" rx="2" fill="#2a3441"/><rect x="63" y="40" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="40" width="96" height="13" rx="2" fill="#2a3441"/><rect x="24" y="57" width="10" height="13" rx="2" fill="#2a3441"/><rect x="37" y="57" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="57" width="10" height="13" rx="2" fill="#2a3441"/><rect x="63" y="57" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="57" width="96" height="13" rx="2" fill="#2a3441"/><rect x="24" y="74" width="10" height="13" rx="2" fill="#2a3441"/><rect x="37" y="74" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="74" width="10" height="13" rx="2" fill="#2a3441"/><rect x="63" y="74" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="74" width="96" height="13" rx="2" fill="#2a3441"/><rect x="24" y="91" width="10" height="13" rx="2" fill="#2a3441"/><rect x="37" y="91" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="91" width="10" height="13" rx="2" fill="#2a3441"/><rect x="63" y="91" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="91" width="96" height="13" rx="2" fill="#2a3441"/><rect x="24" y="108" width="10" height="13" rx="2" fill="#2a3441"/><rect x="37" y="108" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="108" width="10" height="13" rx="2" fill="#2a3441"/><rect x="63" y="108" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="108" width="96" height="13" rx="2" fill="#2a3441"/><rect x="24" y="125" width="10" height="13" rx="2" fill="#34d399"/><rect x="37" y="125" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="125" width="10" height="13" rx="2" fill="#34d399"/><rect x="63" y="125" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="125" width="96" height="13" rx="2" fill="#2a3441"/><rect x="24" y="142" width="10" height="13" rx="2" fill="#2a3441"/><rect x="37" y="142" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="142" width="10" height="13" rx="2" fill="#2a3441"/><rect x="63" y="142" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="142" width="96" height="13" rx="2" fill="#2a3441"/><rect x="24" y="159" width="10" height="13" rx="2" fill="#2a3441"/><rect x="37" y="159" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="159" width="10" height="13" rx="2" fill="#2a3441"/><rect x="63" y="159" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="159" width="96" height="13" rx="2" fill="#2a3441"/><rect x="24" y="176" width="10" height="13" rx="2" fill="#2a3441"/><rect x="37" y="176" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="176" width="10" height="13" rx="2" fill="#2a3441"/><rect x="63" y="176" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="176" width="96" height="13" rx="2" fill="#2a3441"/><rect x="24" y="193" width="10" height="13" rx="2" fill="#2a3441"/><rect x="37" y="193" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="193" width="10" height="13" rx="2" fill="#2a3441"/><rect x="63" y="193" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="193" width="96" height="13" rx="2" fill="#2a3441"/><text x="304" y="26" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">fora de ordem</text><rect x="224" y="40" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="40" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="40" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="40" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="40" width="96" height="13" rx="2" fill="#2a3441"/><rect x="224" y="57" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="57" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="57" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="57" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="57" width="96" height="13" rx="2" fill="#2a3441"/><rect x="224" y="74" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="74" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="74" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="74" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="74" width="96" height="13" rx="2" fill="#2a3441"/><rect x="224" y="91" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="91" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="91" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="91" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="91" width="96" height="13" rx="2" fill="#2a3441"/><rect x="224" y="108" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="108" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="108" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="108" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="108" width="96" height="13" rx="2" fill="#2a3441"/><rect x="224" y="125" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="125" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="125" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="125" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="125" width="96" height="13" rx="2" fill="#2a3441"/><rect x="224" y="142" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="142" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="142" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="142" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="142" width="96" height="13" rx="2" fill="#2a3441"/><rect x="224" y="159" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="159" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="159" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="159" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="159" width="96" height="13" rx="2" fill="#2a3441"/><rect x="224" y="176" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="176" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="176" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="176" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="176" width="96" height="13" rx="2" fill="#2a3441"/><rect x="224" y="193" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="193" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="193" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="193" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="193" width="96" height="13" rx="2" fill="#2a3441"/><text x="104" y="234" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">lê 0,05%</text><text x="304" y="234" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">lê 4,18%</text></svg>
```

::: limite O que o programa não reproduz
O comentário é um código ao acaso, que quase não comprime; comentário de gente comprime melhor. O arquivo é minúsculo, e em arquivo pequeno a cobrança mínima por consulta pode mandar mais do que o tamanho. No Athena, ela é de 10 MB [@athenapreco]. O programa conta o que *precisaria* ser lido. O que será cobrado depende do serviço.
:::

## Uma tarde para achar a parcela que pesa
A reunião do museu durou o que durou porque Noemi levou a conta separada. Você consegue a sua com quatro listas, quase sempre já registradas pelo serviço que usa.

1. **Tamanho por tabela, com cópias e versões antigas.** Multiplique pelo preço da guarda. Procure o que ninguém listou: versões que o formato mantém para voltar no tempo, restos de carga que falhou, cópias de teste.
2. **As vinte consultas mais caras do mês.** Agrupe pelo texto, e não pela pessoa. Uma consulta barata que roda dez mil vezes entra na lista pela soma.
3. **As cargas, com frequência e custo de cada execução.** Ao lado, anote quem lê o resultado e de quanto em quanto tempo.
4. **O que saiu da região ou da nuvem.** Costuma vir em outra parte da fatura, com nome de rede.

Some cada lista por tabela e escreva as quatro parcelas em uma linha. Cinco tabelas, as mais caras, dão conta da primeira conversa.

Preencha com o museu, usando os números da aula e do desenho:

| Conjunto | Guardar | Transformar | Ler | Mover | Primeira pergunta |
|---|---|---|---|---|---|
| visitas | 240 | 0 | 12.000 | 0 | que colunas são pedidas? |
| arquivo bruto | 800 | 0 | 200 | 0 | por quanto tempo? |
| resumo | 0 | 21.600 | 20 | 0 | quem decide em minutos? |
| fotos | 40 | 0 | 50 | 900 | precisa sair daqui? |

O maior número da tabela é o do resumo que foi criado para economizar. Ninguém o teria encontrado pela lista de arquivos, porque ele ocupa quase nada.

Um cuidado de convivência. A lista 2 tem o nome de quem rodou cada consulta. Leve para a reunião o texto da consulta e a tabela, e deixe o nome fora. A pessoa que pergunta muito pode ser a que mais trabalha com dados, e um ranking ensina todo mundo a perguntar menos.

## A conversão também custa, e isso se calcula antes
A proposta de Noemi baixa 10.500 por mês e leva três semanas. Falta pôr do outro lado o trabalho e a própria leitura da conversão. Suponha 15 mil em trabalho de gente. Reler os 4 TB custa 20, uma vez. O retorno vem em $15.020 / 10.500$, ou um mês e meio.

Agora mude uma coisa: a tabela é lida 30 vezes por mês, e não 600. A leitura custa 600, a conversão pouparia 525 por mês, e o retorno passaria para 29 meses. **A mesma obra é urgente em uma tabela e desperdício na vizinha.** O que decide é quantas vezes ela é lida, e isso está no registro de consultas.

## Resumo pronto: conte refeitas e lidas
A parte "Quebre de propósito" mostrou um resumo que custa 21.600 para poupar 1.500. Vale achar a fronteira. Uma consulta direta custa 2,50. Refazer o resumo custa os mesmos 2,50, e lê-lo custa quase nada. Então:

| O resumo é refeito | Vezes por mês | Custo | Contra 1.500 |
|---|---|---|---|
| a cada 5 minutos | 8.640 | 21.600 | perde |
| de hora em hora | 720 | 1.800 | perde por pouco |
| 20 vezes por dia | 600 | 1.500 | empata |
| 4 vezes por dia | 120 | 300 | ganha |
| uma vez por dia | 30 | 75 | ganha |

A regra cabe em uma frase: **refaça menos vezes do que lê.** Ela vale quando refazer percorre o mesmo que uma consulta. Se vários painéis usam o mesmo resumo, some as leituras de todos.

E a regra tem uma porta de saída. Suponha que cada atualização leia **só o que chegou**. O museu recebe 1 TB por mês, um oitavo disso na coluna pedida: 0,125 TB, ou 0,63 por mês, com *qualquer* frequência. A cada cinco minutos, o mínimo de 10 MB por consulta passa a mandar: $8.640 \times 10$ MB são 0,086 TB, mais 0,43. De 21.600 para cerca de 1. A pergunta "de quanto em quanto tempo?" perde importância, e entra outra: *sabemos separar o que é novo, inclusive o que chega atrasado?* Essa é a dificuldade de [aula:incremental].

## Ler menos pode trocar o fornecedor que vence
O museu paga 5 por TB lido. Suponha que outro serviço cobre 3.000 por mês por uma máquina ligada o tempo todo, sem cobrar pelo volume. O preço é inventado. As duas contas empatam em 600 TB por mês.

| Situação | TB lidos por mês | Por volume | Por máquina | Mais barato |
|---|---|---|---|---|
| hoje, lendo tudo | 2.400 | 12.000 | 3.000 | máquina |
| depois da conversão | 300 | 1.500 | 3.000 | volume |

Quem compara fornecedores *antes* de arrumar a tabela escolhe a máquina. Quem compara *depois* escolhe o volume. Se a troca de fornecedor vier primeiro, com contrato de um ano, a arrumação perde o sentido financeiro: a máquina já está paga. É a mesma armadilha de ordem que aparece ao assinar um compromisso antes de reduzir o uso, em [aula:otimizar].

A saída é fazer a conta com o volume que você *terá*, e pôr a dúvida nela. Se a conversão atrasar três meses, o museu paga 12.000 em vez de 3.000 por três meses. São 27.000 a mais, que os 1.500 de diferença mensal levam um ano e meio para devolver.

## Como provar que a leitura caiu
A conta cai de 12.000 para 4.000, e não para os 1.500 prometidos. A conversão falhou? Não dá para saber olhando a fatura. Depois da obra, o museu abriu uma exposição, e as consultas subiram de 600 para 1.600 por mês. Cada uma lê 0,5 TB: $1.600 \times 0{,}5 \times 5 = 4.000$.

A medida que separa as duas coisas é **TB por consulta**. Antes, 4. Depois, 0,5. A obra entregou exatamente o que prometeu, e o museu usa mais os próprios dados, o que é uma boa notícia que a fatura conta como má.

Registre três números antes de mexer: consultas por mês, volume por consulta e atraso do dado. O primeiro mede a demanda. O segundo mede a obra. O terceiro impede que a economia venha de piorar o serviço em silêncio. A mesma lógica, com mais causas, está na repartição de [aula:finops].

## O prazo curto demora a aparecer na fatura
No desafio da aula, guardar três meses em vez de 24 poupa 4.620 em dois anos. Há uma fórmula para qualquer prazo. Se chega 1 TB por mês e se guarda por $H$ meses, a soma de TB-mês depois de $T$ meses, com $T \ge H$, é

$$ A(H,T) = H\,T - \frac{H(H-1)}{2} $$

Confira com $H=3$ e $T=24$: $72 - 3 = 69$, o número da aula.

| Prazo | TB-mês em 2 anos | Custo em 2 anos | Guardado depois, todo mês |
|---|---|---|---|
| 24 meses | 300 | 6.000 | 24 TB |
| 12 meses | 222 | 4.440 | 12 TB |
| 6 meses | 129 | 2.580 | 6 TB |
| 3 meses | 69 | 1.380 | 3 TB |

Cortar o prazo pela metade, de 24 para 12, poupa 26% nos dois primeiros anos e 50% dali em diante. No primeiro ano, poupa **zero**, porque nada tem mais de doze meses. Quem aprova a regra em janeiro e procura o ganho em março conclui que não funcionou. Combine a data da medição junto com a regra.

A mesma tabela explica o efeito contrário. Sem prazo nenhum, o custo mensal sobe todo mês pelo mesmo valor, e a soma cresce com o quadrado do tempo. O gasto pequeno que ninguém discute hoje é o primeiro degrau.

# linhas
## Linha 2: até quando um dado paga a própria guarda
"Guardar custa 20 por TB, todo mês." A linha pede uma decisão que quase ninguém escreve: *por quantos meses?* Comece só pela conta, e deixe a lei para o passo seguinte.

Um dado de idade $h$ tem uma chance de ser necessário neste mês. Quando é necessário, vale alguma coisa. O produto dos dois é o que ele rende. Em muitos registros, essa chance cai com a idade.

::: teorema Prazo pela conta
Seja $v(h)$ o valor esperado, em um mês, de ter à mão 1 TB com idade $h$, e suponha que $v$ nunca suba com a idade. Seja $g$ o preço mensal de guardá-lo. Se o dado não puder ser recuperado depois de apagado, o prazo que maximiza o ganho líquido é o último mês em que $v(h) \ge g$.
:::

::: demonstracao
Guardar até a idade $H$ rende $\sum_{h=1}^{H}(v(h)-g)$. Aumentar o prazo de $H-1$ para $H$ soma $v(H)-g$. Como $v$ não sobe, essas parcelas começam positivas, ou não, e depois de ficarem negativas nunca voltam. A soma é máxima ao parar na última parcela não negativa.
:::

Com números inventados: a chance de alguém precisar de um TB é de 20% no primeiro mês e cai pela metade a cada três meses. Quando precisam, vale 300. O valor esperado é $60 \times 2^{-h/3}$, contando a idade a partir de zero, e encontra 20 quando $2^{h/3} = 3$, em 4,8 meses.

O teorema é útil pelo que exige. Alguém precisa dizer a chance e o valor, e alguém precisa admitir a hipótese "nunca sobe". Ela falha em casos importantes. O registro de um acidente não vale nada por onze meses e vale tudo no décimo segundo, quando chega o processo. Dado de comparação anual volta a valer a cada doze meses. **Se o valor sobe em algum momento futuro, o teorema não se aplica, e apagar pelo uso recente é um erro.**

## A lei fecha o corredor dos dois lados
A conta propõe um prazo. A regra pode impor um mínimo e um máximo, e os dois vêm de lugares diferentes.

**Mínimo.** O Marco Civil da Internet manda o provedor de conexão guardar registros de conexão por **um ano**, e o provedor de aplicações com fins econômicos guardar registros de acesso por **seis meses**, sob sigilo [@marcocivil, art. 13, 15]. Outras áreas têm prazos próprios.

**Máximo.** A LGPD encerra o tratamento quando a finalidade foi alcançada ou o dado deixou de ser necessário [@lgpd, art. 15]. Depois disso, o dado pessoal deve ser eliminado, com exceções: obrigação legal ou regulatória, estudo por órgão de pesquisa, transferência a terceiro dentro da lei, e uso exclusivo da própria organização, desde que anonimizado [@lgpd, art. 16].

Junte as três peças. Se $H_c$ é o prazo da conta, $H_{\min}$ o dever de guardar e $H_{\max}$ o dever de apagar:

$$ H = \min\{\,H_{\max},\ \max\{H_{\min},\,H_c\}\,\} $$

```svg alt="Três faixas de 0 a 24 meses. Sem dever legal, a conta pede 3 meses e o prazo adotado é 3. Com dever de guardar por 6 meses, a conta pede 3 e o prazo sobe para 6. Quando a finalidade acaba no mês 8, a conta pede 14 e o prazo desce para 8" legenda="A faixa verde é o que a regra permite. O círculo é o que o custo pede. O traço branco é a decisão: o ponto verde mais próximo do círculo. Prazos do exemplo inventados."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="20" y="34" font-size="15" text-anchor="start" fill="#e6edf3">sem dever legal</text><rect x="40" y="44" width="312" height="20" rx="4" fill="#2a3441"/><rect x="40" y="44" width="312" height="20" rx="4" fill="#1f6b52"/><circle cx="79" cy="54" r="7" fill="none" stroke="#facc15" stroke-width="3"/><path d="M79 40V68" stroke="#e6edf3" stroke-width="4"/><text x="20" y="96" font-size="15" text-anchor="start" fill="#e6edf3">dever de guardar 6 meses</text><rect x="40" y="106" width="312" height="20" rx="4" fill="#2a3441"/><rect x="118" y="106" width="234" height="20" rx="4" fill="#1f6b52"/><circle cx="79" cy="116" r="7" fill="none" stroke="#facc15" stroke-width="3"/><path d="M118 102V130" stroke="#e6edf3" stroke-width="4"/><text x="20" y="158" font-size="15" text-anchor="start" fill="#e6edf3">apagar ao fim da finalidade</text><rect x="40" y="168" width="312" height="20" rx="4" fill="#2a3441"/><rect x="40" y="168" width="104" height="20" rx="4" fill="#1f6b52"/><circle cx="222" cy="178" r="7" fill="none" stroke="#facc15" stroke-width="3"/><path d="M144 164V192" stroke="#e6edf3" stroke-width="4"/><text x="40" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="118" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="196" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="274" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">18</text><text x="352" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="196" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">meses de guarda</text><circle cx="60" cy="260" r="6" fill="none" stroke="#facc15" stroke-width="3"/><text x="74" y="265" font-size="15" text-anchor="start" fill="#facc15">prazo da conta</text><path d="M222 250v20" stroke="#e6edf3" stroke-width="4"/><text x="234" y="265" font-size="15" text-anchor="start" fill="#e6edf3">prazo a adotar</text></svg>
```

A fórmula tem uma leitura política. **O custo decide só dentro do corredor.** "É barato guardar" não estica o máximo, e "é caro guardar" não encolhe o mínimo. Se o mínimo passar do máximo, a fórmula não resolve: existe um conflito de normas, e ele vai para o jurídico.

Duas confusões aparecem muito. A primeira: a lei de proteção de dados não traz uma tabela de meses. Ela traz um critério, e o prazo é a organização quem justifica. A segunda: ela trata de dado **pessoal**. A temperatura da sala do museu não tem prazo máximo por ela. O registro de quem visitou, com nome, tem.

Lemos as duas leis no texto publicado pela Câmara, em 28 de dezembro de 2026. Confira a redação vigente e o prazo da sua área com a pessoa habilitada. Isto não é orientação jurídica.

## Linha 3: de quanto em quanto tempo atualizar
"São 600 consultas por mês." Elas serão respondidas com dados de que horas? Quem pede "sempre atualizado" está escolhendo um intervalo sem dizer o preço. A conta existe, e tem a mesma forma de um problema clássico de estoque: comprar muito de cada vez, ou pouco toda hora.

::: teorema Intervalo de atualização
Cada atualização custa $c$. Um dado com idade $u$ causa um prejuízo de $a\,u$ por hora, porque decisões são tomadas com ele. Atualizando a cada $T$ horas, o custo por hora é $c/T + aT/2$. O melhor intervalo é
$$ T^\ast = \sqrt{\frac{2c}{a}} $$
e errar o intervalo por um fator $k$ multiplica o custo por $\frac{1}{2}\left(k + \frac{1}{k}\right)$.
:::

::: demonstracao
Em um ciclo de $T$ horas paga-se $c$ uma vez. A idade vai de 0 a $T$, e o prejuízo do ciclo é $\int_0^T a\,u\,du = aT^2/2$. Divida o total por $T$.
A função $c/T + aT/2$ tem derivada $-c/T^2 + a/2$, nula em $T^\ast$, e segunda derivada $2c/T^3 > 0$: é mínimo.
No ótimo, as duas parcelas são iguais a $\sqrt{ac/2}$, e a soma é $\sqrt{2ac}$. Com $T = kT^\ast$, a primeira parcela é dividida por $k$ e a segunda multiplicada por $k$. A soma é $\sqrt{ac/2}\,(1/k + k)$. Divida por $\sqrt{2ac}$.
:::

Yibei Ling e Jie Mi estudaram o mesmo equilíbrio com hipóteses mais gerais. Provaram que o intervalo ideal existe e é único quando as novidades chegam ao acaso e o prejuízo cresce com a idade [@ling2004].

```svg alt="Curva em forma de vale do custo contra o intervalo entre atualizações. O fundo está no intervalo ideal. Com metade ou o dobro do intervalo, o custo sobe 25%. Com um quarto ou quatro vezes, mais que dobra" legenda="Ande do meio para os lados. O fundo é largo: errar o intervalo por duas vezes custa 25%. Errar por oito, como quem escolhe minutos no lugar de horas, custa quatro vezes."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M46 206H372" stroke="#2b3a4a" stroke-width="1.5"/><text x="38" y="211" font-size="15" text-anchor="end" fill="#a9b7c6">1×</text><path d="M46 154H372" stroke="#2b3a4a" stroke-width="1.5"/><text x="38" y="159" font-size="15" text-anchor="end" fill="#a9b7c6">2×</text><path d="M46 102H372" stroke="#2b3a4a" stroke-width="1.5"/><text x="38" y="107" font-size="15" text-anchor="end" fill="#a9b7c6">3×</text><path d="M84.5 79.2L89.8 93.4L95.0 106.3L100.2 118.1L105.5 128.9L110.8 138.6L116.0 147.5L121.2 155.5L126.5 162.8L131.8 169.4L137.0 175.3L142.2 180.5L147.5 185.2L152.8 189.4L158.0 193.0L163.2 196.1L168.5 198.8L173.8 201.0L179.0 202.8L184.2 204.2L189.5 205.2L194.8 205.8L200.0 206.0L205.2 205.8L210.5 205.2L215.8 204.2L221.0 202.8L226.2 201.0L231.5 198.8L236.8 196.1L242.0 193.0L247.2 189.4L252.5 185.2L257.8 180.5L263.0 175.3L268.2 169.4L273.5 162.8L278.8 155.5L284.0 147.5L289.2 138.6L294.5 128.9L299.8 118.1L305.0 106.3L310.2 93.4L315.5 79.2" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="158" cy="193" r="7" fill="#facc15"/><circle cx="200" cy="206" r="7" fill="#34d399"/><circle cx="242" cy="193" r="7" fill="#facc15"/><text x="200" y="190" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">melhor</text><text x="128" y="203" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">+25%</text><text x="272" y="203" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">+25%</text><text x="116" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">¼</text><text x="158" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">½</text><text x="200" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="242" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="284" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="84" y="60" font-size="15" text-anchor="middle" fill="#fb8b8b">refaz demais</text><text x="316" y="60" font-size="15" text-anchor="middle" fill="#fb8b8b">dado velho</text><text x="204" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">intervalo, em vezes o ideal</text></svg>
```

O fundo largo é uma boa notícia: ninguém precisa conhecer $a$ com precisão. Errar o intervalo por duas vezes custa 25%.

A fórmula fica mais útil **de trás para a frente**. Quem escolhe um intervalo revela quanto acha que o atraso custa: $a = 2c/T^2$. O resumo do museu custava 2,50 por atualização.

| Pedido | Intervalo | Prejuízo que ele supõe, por hora de idade | Custo total por hora |
|---|---|---|---|
| "sempre atualizado" | 5 minutos | 720 | 60,00 |
| de hora em hora | 1 hora | 5 | 5,00 |
| "o número de ontem serve" | 24 horas | 0,009 | 0,21 |

Leve a terceira coluna para a reunião. "Este painel a cada cinco minutos só se justifica se um dado com uma hora de idade nos fizer perder 720 por hora. Faz?" Gil ri, e a conversa acaba. Em um centro que despacha ambulâncias, a resposta pode ser sim, e a despesa fica defendida.

## Atualizar mais o que muda mais: o teorema contra a intuição
Com várias tabelas e um orçamento de atualizações, o instinto é repartir na proporção da mudança. A que muda nove vezes mais recebe nove vezes mais. Junghoo Cho e Hector Garcia-Molina provaram que essa regra é **sempre pior ou igual** a tratar todas do mesmo jeito, quando a meta é ter a maior fração de cópias em dia [@cho2000, p. 11].

Refaça com duas tabelas. A primeira muda, em média, 9 vezes por dia, ao acaso; a segunda, 1 vez. Há duas atualizações por dia para repartir. Se uma tabela muda $\lambda$ vezes por dia e é atualizada $f$ vezes, a fração do tempo em que a cópia está em dia é $\frac{f}{\lambda}\left(1-e^{-\lambda/f}\right)$.

| Repartição | Em dia, a que muda muito | Em dia, a que muda pouco | Média |
|---|---|---|---|
| proporcional: 1,8 e 0,2 | 20% | 20% | 20% |
| igual: 1 e 1 | 11% | 63% | 37% |
| a melhor: 0,24 e 1,76 | 3% | 76% | 39% |

A melhor repartição quase desiste da tabela agitada. O motivo: atualizá-la compra poucos minutos de cópia em dia, porque ela muda de novo logo em seguida. A mesma atualização na outra rende o dia inteiro.

O resultado depende do que se mediu. Ele conta tabelas em dia, todas com o mesmo peso. Se a agitada for a do pronto-socorro, o peso muda e a resposta também. Também supõe que uma cópia atrasada em um minuto é tão ruim quanto uma atrasada em um dia. **O teorema não manda abandonar o que muda muito. Ele obriga a dizer por que aquilo merece o gasto**, já que "muda muito" não é motivo.

## Linhas 1 e 5: o que duas cópias protegem
"Guardada em três cópias." Amaro propõe apagar duas, e a aula concorda. Vale saber o que se perde, porque a palavra *cópia* cobre três coisas.

| Cópia | Protege de | Não protege de |
|---|---|---|
| repetição feita pelo próprio serviço | disco que quebra | alguém mandar apagar |
| cópia de segurança, separada e com data | erro humano, programa com defeito, ataque | nada, se nunca foi restaurada em teste |
| duplicata feita por um time | falta de confiança na tabela oficial | versões que divergem |

As três do museu eram do terceiro tipo. Duplicata não é segurança: se um programa errado apaga ou altera a origem e as cópias são refeitas a partir dela, o erro viaja junto.

A conta da independência mostra a diferença. Suponha que cada cópia tenha 1% de chance de se perder em um ano. Se as perdas forem **independentes**, a chance de perder as três é de uma em um milhão. Se uma única causa apagar todas, como um comando com permissão sobre as três, a chance de perder tudo é a chance *dessa causa*, e a terceira cópia não acrescentou nada. O dinheiro compra proteção quando compra **independência**: outra conta, outra permissão, outra data.

No Brasil há medida de quanto essa parte é descuidada. O Tribunal de Contas da União perguntou sobre cópias de segurança a organizações públicas federais, e 410 responderam, entre 2020 e 2021. Quase todas copiavam a base principal com regularidade: 99,2% das que tratam bases. Mas **74,6% não tinham política aprovada** e **52,7% nunca testavam a restauração** [@tcubackup2021]. As respostas são declaradas pelas próprias organizações, com envio de evidências.

Para quem paga a conta, o segundo número é duro. Metade delas gasta com cópias que podem não funcionar. Uma cópia nunca restaurada tem custo conhecido e proteção desconhecida. Se for preciso cortar guarda, comece perguntando qual cópia já foi restaurada este ano.

Antes de apagar as duas cópias, então, Amaro tem uma pergunta a fazer aos times que as criaram: "o que faltava na oficial?". A resposta costuma ser um campo, um atraso ou um medo. Sem consertar isso, as duplicatas voltam em um mês.

## Linha 6: quais resumos guardar, se não cabem todos
Noemi pode criar um resumo por dia, um por escola, um por sala, e combinações deles. Cada um acelera algumas perguntas e custa para manter. Escolher o melhor conjunto de $k$ resumos é um problema da classe NP-completa: não se conhece método rápido que garanta o ótimo em todo caso [@harinarayan1996].

Existe uma regra honesta e rápida de aplicar: escolha o resumo que mais ajuda, depois o que mais ajuda *dado o primeiro*, e assim por diante. Harinarayan, Rajaraman e Ullman provaram que ela sempre obtém pelo menos 63% do benefício do melhor conjunto [@harinarayan1996, p. 214].

::: demonstracao De onde sai o 63%
Seja $B$ o benefício do melhor conjunto de $k$ resumos. Suponha que você já escolheu alguns e tem benefício $G$. Se acrescentasse todos os $k$ do conjunto ideal, chegaria a pelo menos $B$. Um resumo novo ajuda menos, ou o mesmo, quando já existem outros. Então a soma do que cada um dos $k$ traria sozinho, agora, é de pelo menos $B-G$, e algum deles traz pelo menos $(B-G)/k$. A regra escolhe o que mais traz, logo a distância até $B$ encolhe por um fator de no máximo $1-1/k$ em cada passo.
Depois de $k$ passos, a distância é de no máximo $B(1-1/k)^k$. Essa potência é sempre menor que $1/e \approx 0{,}37$. Sobra benefício de pelo menos $0{,}63\,B$.
:::

A hipótese que carrega a prova é "um resumo novo ajuda menos quando já existem outros". Ela vale para o benefício. Deixa de valer se dois resumos só servem juntos. E a conta do artigo mede benefício em linhas poupadas, sem o custo de manter cada resumo em dia. Some esse custo antes de escolher: um resumo que ajuda muito e precisa ser refeito a cada hora pode perder para um modesto que se refaz uma vez por dia.

Há uma medida que sugere não ir longe. Na frota do Redshift, cerca de 80% das tabelas criadas a partir de consultas serviam a **uma** consulta só [@vanrenen2024, p. 3696]. O resumo compartilhado, que é onde está o ganho, é a exceção.

## Linha 6, de novo: até onde a compressão pode ir
"Na vida real, meça", diz o comentário da linha 6. Dá para saber antes de medir quanto uma coluna *pode* encolher. Claude Shannon respondeu em 1948: uma fonte tem uma quantidade de informação por símbolo, a **entropia**, e nenhum código sem perda usa, em média, menos do que ela [@shannon1948, p. 16].

Para uma coluna em que cada valor $i$ aparece com frequência $p_i$, ao acaso:

$$ H = -\sum_i p_i \log_2 p_i \quad \text{bits por linha} $$

Compare com o arquivo do programa, de 100 mil linhas. O piso foi calculado pela fórmula, e o tamanho, lido no arquivo.

| Coluna | Piso | No arquivo | O que explica a diferença |
|---|---|---|---|
| escola: sim em 20% | 9,0 KB | 12,8 KB | um bit inteiro por linha, quando 0,72 seria o piso |
| sala: 5 valores iguais | 29,0 KB | 38,7 KB | três bits por linha, contra 2,32 |
| minutos: 176 valores | 93,2 KB | 108,0 KB | oito bits por linha, contra 7,46 |
| comentário: 128 bits ao acaso | 1.600 KB | 3.209 KB | guardado como texto de 32 letras |

As três primeiras estão perto do piso. Trocar o método de compressão renderia pouco nelas. A quarta usa o dobro do necessário, e não por culpa do compressor: o código de 128 bits foi gravado como **texto**. Guardá-lo no tipo certo cortaria perto de metade do arquivo inteiro. **Antes de trocar o compressor, olhe o tipo da coluna mais pesada.** Identificadores guardados como texto são o achado mais comum desse exercício.

A fórmula supõe linhas independentes. Dado real tem ordem e repetição, e por isso pode ficar abaixo desse piso. A coluna do dia mostra o efeito: em ordem, ocupa 3,1 KB; embaralhada, 128 KB, mais de quarenta vezes isso, com os mesmos valores. Pôr em ordem ajuda duas vezes: pula blocos e comprime melhor.

## Ler menos linhas: a resposta aproximada
Todas as saídas até aqui devolvem o número exato. Existe outra: ler uma amostra. Gil quer saber que parte das visitas é de escola. Precisa ler todas?

Se a proporção verdadeira é $p$ e se sorteiam $n$ visitas, o erro de 19 em cada 20 sorteios fica abaixo de $1{,}96\sqrt{p(1-p)/n}$. Com $p$ perto de 20%:

| Visitas sorteadas | Erro, para mais ou para menos |
|---|---|
| 1.000 | 2,5 pontos |
| 10.000 | 0,8 ponto |
| 1.000.000 | 0,08 ponto |

O tamanho da tabela não entra na fórmula. Dez mil linhas dão a mesma precisão em uma tabela de um milhão e em uma de um trilhão. Quanto maior o dado, maior a fração que se deixa de ler.

Então por que quase ninguém usa? Três pesquisadores da Microsoft fizeram essa pergunta em 2017, depois de décadas de artigos sobre o assunto. A resposta: não dá para ter ao mesmo tempo qualquer consulta, grande economia e garantia de erro aceitável. Eles sugerem, entre outros caminhos, entregar o controle da precisão a quem pergunta [@chaudhuri2017]. As falhas são concretas. A amostra perde o que é raro, como a única visita de uma escola pequena. Ela não acha máximo nem repetido. Juntar duas amostras de tabelas diferentes quase não encontra pares. E um sorteio mal feito, que pega os primeiros arquivos, pega a primeira semana.

Há ainda um detalhe de cobrança. Sortear *linhas* depois de percorrer a tabela inteira não economiza nada em um serviço que cobra pelo percorrido. É preciso sortear **blocos** ou arquivos, e blocos vizinhos se parecem, o que aumenta o erro da fórmula.

Um uso seguro para começar: a exploração. Enquanto a pergunta ainda está sendo desenhada, rode em uma amostra guardada, com a proporção escrita no nome. A versão final roda uma vez no dado inteiro. Boa parte do volume percorrido por quem analisa vem das vinte versões que não deram certo.

## Linha 4: juntar perguntas parecidas
Se duas perguntas percorrem a mesma tabela, respondê-las em uma passada custa a metade. O obstáculo raramente é técnico. São equipes que não sabem uma da outra. O sistema da Microsoft que reaproveita cálculos nasceu dessa constatação: o ideal seria as pessoas dividirem seus programas em partes comuns, mas elas estão espalhadas por equipes, funções e lugares [@jindal2018, p. 2].

A tese de doutorado de Rebeca Schroeder, na UFPR, ataca o mesmo problema pelo lado do armazenamento: observa quais dados costumam ser pedidos juntos e os põe perto, para evitar a troca de mensagens entre servidores [@schroeder2014]. As duas ideias dizem a mesma coisa. **O melhor formato não está no dado. Está nas perguntas que ele recebe.** Uma tabela organizada para as perguntas de 2022 pode estar cara hoje sem que uma linha tenha mudado.

# quebre
## A agência espacial que esqueceu a parcela de mover
Em 2020, o órgão de auditoria interna da NASA examinou o plano de levar para a nuvem um arquivo enorme de observações da Terra. O arquivo é público: qualquer pessoa pode baixar. Nos centros próprios, um download a mais não custava nada além de manter a casa. Na nuvem, a agência pagaria **cada vez** que alguém levasse dados para fora [@nasaoig2020, p. 15].

Os números do relatório dão a escala. A equipe responsável esperava gastar 21,6 milhões de dólares em nuvem em 2024 e 29,1 milhões em 2025, *somados* aos 90 e poucos milhões dos centros que continuariam abertos [@nasaoig2020, p. 14]. A saída de dados de uma única missão poderia custar perto de 6 milhões por ano, e a do arquivo inteiro, até 9 milhões [@nasaoig2020, p. 16]. Os modelos de custo tinham sido feitos antes de existir operação para medir.

O ponto que vale a aula está na resposta planejada. Para conter o custo, a equipe pretendia vigiar os downloads e **limitar o acesso**, podendo desligar a saída até o mês seguinte quando o teto fosse atingido. A auditoria apontou o risco: dados científicos ficariam indisponíveis para quem depende deles [@nasaoig2020, p. 15].

É a terceira opção do museu, "limitar as consultas à metade", em escala de planeta. A parcela esquecida no desenho vira racionamento na operação, e quem paga é quem não estava na sala. A equipe também previa ensinar as pessoas a processar os dados dentro da nuvem, sem baixá-los, o que ataca a causa.

O que não se sabe pelo relatório: quanto a saída custou de fato. Ele é de março de 2020 e fala de projeções. Tome o caso como prova de que a parcela foi subestimada no plano, e não de que o plano fracassou.

A parcela de mover também depende de regra pública. Na União Europeia, a partir de 12 de janeiro de 2027, o fornecedor não pode cobrar taxa de quem está trocando de nuvem, segundo o glossário da agência alemã de redes [@bnetza]. Isso vale para a *troca*, e não para o download de todo dia. O detalhe por caminho é [aula:egresscusto].

## A limpeza que levou 34 milhões de arquivos
Em dezembro de 2021, a Universidade de Kyoto avisou quem usava seu supercomputador: um problema no programa de cópia de segurança apagou cerca de 77 TB, em 34 milhões de arquivos, de 14 grupos de pesquisa. Os dados de quatro grupos não podiam ser restaurados [@kyoto2021].

O aviso tem um detalhe que dói. Foram atingidos arquivos que não eram atualizados **havia mais de dez dias**. O critério "parado há tempos" descreve igualmente bem o lixo e o trabalho terminado. Um resultado de pesquisa pronto não muda mais, e é justamente o que se quer guardar.

Faça a conta que nunca aparece no pedido de limpeza. Ao preço do museu, 77 TB custam 1.540 por mês. Refazer o cálculo de quatro grupos de pesquisa custa meses de gente e de máquina, quando é possível. A economia de uma limpeza tem teto conhecido. O prejuízo de uma limpeza errada não tem.

Três travas saem daí, e nenhuma é cara:

- **quarentena antes de apagar**: mova, tire o acesso, espere um ciclo completo do negócio, inclusive o fechamento do ano;
- **lista antes de comando**: o programa mostra o que apagaria, uma pessoa lê uma amostra, e só então ele roda;
- **limite de estrago**: se a lista de hoje for dez vezes maior do que a da semana passada, o programa para e chama alguém.

## Os papéis que ninguém consultava
O terceiro caso não é de tecnologia. O governo britânico destruiu os registros de desembarque de pessoas que tinham chegado das colônias décadas antes. Quando a situação dessas pessoas passou a ser questionada, faltaram provas de que estavam ali legalmente. Um relatório histórico publicado pelo próprio governo registra a defesa dada em 2010: os papéis não eram usados como prova confiável, e contas de luz e documentos pessoais serviam no lugar. O relatório observa que a defesa só mostrou outra coisa: o órgão **não mantinha registro próprio** de quem tinha direito de morar no país [@windrush2024].

Leia a defesa como gestora de dados. "Não usamos para isso" era verdade para quem trabalhava no órgão. Para a pessoa registrada, aquele papel era a única coisa que ligava seu nome a uma data. O uso medido foi o da instituição. O valor estava do outro lado do balcão.

A pergunta que falta em quase toda regra de descarte é esta: **quem é a pessoa descrita neste registro, e do que ela precisaria se tivesse de provar algo?** Ela corta para os dois lados. A mesma pessoa pode precisar que o dado exista ou que ele *deixe* de existir. A lei de proteção de dados cuida da segunda metade. A primeira depende de alguém lembrar.

## Guardar o resumo e jogar fora a origem
Um corte tentador: manter o total por dia e apagar os registros de cada visita. O volume cai centenas de vezes. O preço é invisível no dia em que se paga.

O museu guardou a média de minutos por visita em cada dia. No sábado, 900 pessoas ficaram 40 minutos em média. Na terça, 100 pessoas ficaram 90. A média dos dois dias, feita com os resumos, é 65. A média verdadeira é $(900\times40 + 100\times90)/1.000 = 45$. Quem apagou a origem sem guardar a **contagem** perdeu a resposta certa para sempre.

A regra que evita isso é guardar, no resumo, peças que se somam: contagem e soma, em vez de média. Mínimo e máximo também se combinam. Mediana e "pessoas diferentes" não se combinam: nenhum resumo diário simples devolve quantas pessoas distintas vieram no mês. Antes de apagar a origem, escreva cinco perguntas que alguém já fez e tente respondê-las só com o resumo.

E existe a pergunta que ainda não foi feita. O resumo por dia não sabe responder "por sala". A origem sabia. Esse é o valor de guardar o bruto, e a única defesa honesta de um arquivo que ninguém lê. Ele tem um limite, que é a pessoa registrada nele.

## Apagar uma pessoa custa mais do que apagar um ano
Descartar por idade é barato quando a tabela está dividida por data: joga-se fora o pedaço inteiro. Apagar **uma pessoa** é o contrário. Ela está espalhada.

Uma visitante frequente tem 40 visitas em 40 arquivos de 256 MB. Arquivo por colunas não se edita no meio. Para tirar 40 linhas, cerca de 4 KB, é preciso reescrever perto de 10 GB: mais de dois milhões de vezes o que se queria apagar. Os números são inventados, e a desproporção é real. Pesquisadores que constroem bancos de dados descrevem o apagar como cidadão de segunda classe: muitos sistemas anotam a exclusão e deixam o dado antigo no disco, sem prometer quando ele some [@sarkar2020].

Isso cria uma armadilha dupla. Quem faz o pedido recebe "apagado", e o dado continua em versões antigas e em cópias de segurança. Quem paga descobre que cada pedido dispara uma reescrita.

Duas escolhas de desenho aliviam as duas pontas:

- **separe a identidade do acontecimento.** Nome, telefone e documento ficam em uma tabela pequena, com um código. As visitas guardam o código. Apagar a pessoa é apagar uma linha da tabela pequena. Se o código ainda permitir chegar a ela por outro caminho, o dado continua sendo pessoal;
- **junte os pedidos.** Reescrever uma vez por semana, com todos os pedidos, custa no máximo uma passada pela tabela. O prazo de resposta à pessoa é que manda no intervalo, e ele vem da regra, não do custo.

Pergunte ao encarregado de dados o que conta como eliminado nas cópias de segurança. É uma dúvida jurídica com consequência técnica, e melhor resolvida antes do primeiro pedido.

## Baixar a leitura e subir o resto
Cada remédio para a leitura empurra custo para outra parcela. Um resumo reduz ler e aumenta transformar. Converter para colunas reduz ler e cobra a conversão, e cada carga passa a gastar mais para organizar o arquivo. Pôr as linhas em ordem reduz ler e exige reordenar. Levar uma cópia para perto de quem lê reduz mover e aumenta guardar.

Na frota do Redshift, ler respondia por 29% do tempo de execução. Carregar arquivos levava 38%, e criar tabelas a partir de consultas, 16% [@vanrenen2024, p. 3696]. Parte dessas cargas existe para que a leitura seja barata. Um relatório que mostra só a queda na leitura conta metade da história. **Meça as quatro parcelas antes e depois, na mesma folha.**

O caso extremo é o dos arquivos pequenos. Quem parte a tabela em pedaços demais, para ler menos, cria milhares de arquivos minúsculos. A leitura percorre poucos dados, e o serviço gasta o tempo abrindo arquivos. A medida certa do pedaço é [aula:particao].

## Quando ler menos não baixa conta nenhuma
A equipe corta metade da leitura e a fatura fica igual. Aconteceu porque o serviço cobra por hora de máquina, e a máquina continua ligada o dia todo para atender a outra metade. A economia virou folga. Ela só vira dinheiro em dois casos: a máquina encolhe ou desliga, ou a folga recebe um trabalho que hoje é pago em outro lugar.

Se além disso houver um contrato com valor mínimo, a fatura não muda nem desligando, até o contrato vencer. É o tema de [aula:compromisso]. Antes de prometer economia a Selma, Noemi precisa saber por qual relógio o museu paga e se há um piso assinado.

## Freios que ensinam a contornar
Limites automáticos parecem justos. O estudo dos grupos de conversa registrou o contrário: medidas técnicas para reduzir dados eram muitas vezes contraproducentes, e as pessoas achavam atalhos [@mckellar2024]. Na área de dados, a versão conhecida é a planilha. Limite as consultas e alguém exporta a tabela inteira na segunda-feira, "para não gastar a cota", e trabalha a semana toda em uma cópia sem dono, sem prazo e com dados pessoais.

O freio de custo funciona quando avisa **antes** e oferece saída: "esta consulta vai percorrer 4 TB e custar 20; com a coluna de escolas, 0,20". A pessoa escolhe. O custo entra na decisão no único momento em que ela ainda pode mudar. Pôr esse limite de modo automático é [aula:operarcusto] e [aula:custocodigo].

## Quem perde
**Quem pergunta fora da rotina.** Resumos e colunas escolhidas aceleram as perguntas conhecidas. A pergunta nova, da pessoa nova, continua cara, e é a primeira a ser negada em um mês apertado.

**Quem está no registro.** Guardar demais expõe a pessoa a vazamento e a usos que ela não aceitou. Apagar sem ouvir pode tirar dela uma prova. Nos dois casos, ela não foi à reunião.

**Quem mantém o que foi otimizado.** Cada resumo, ordem e partição é uma peça a mais que quebra às três da manhã. A economia aparece no relatório de uma equipe, e o plantão, na agenda de outra.

## O que a evidência sustenta
| Afirmação | O que existe | Confiança |
|---|---|---|
| muito dado guardado não é tocado | medição em uma empresa, 2008 | alta para a existência, baixa para o tamanho hoje |
| consultas se repetem muito | medição em frota, contada por quem vende | alta naquela clientela |
| transformar pode custar mais do que ler | a mesma medição | média; varia muito por casa |
| atualizar em proporção à mudança é pior que por igual | prova, com hipóteses fortes | alta dentro delas |
| escolher resumos um a um garante 63% do benefício | prova | alta, sem contar manutenção |
| política de retenção reduz o custo total | não encontramos estudo com comparação nesta busca | nenhuma medida; só a conta |

# agora
## Uma linha por tabela, para a segunda-feira
Escolha as cinco tabelas mais caras e preencha com quem cuida de cada uma. O exemplo é do museu.

| Campo | Visitas | Quem sabe |
|---|---|---|
| parcela que mais pesa | ler, 98% | registro de consultas |
| leituras completas por mês | 600, contra 4 no equilíbrio | registro de consultas |
| colunas pedidas pelas dez consultas mais caras | dia, escola | texto das consultas |
| peso dessas colunas no arquivo | a medir | anotações do arquivo |
| atraso que a decisão aceita | um dia | quem decide com o número |
| intervalo de hoje | na hora | quem mantém a carga |
| tem dado de pessoa? | sim, nome em visitas de grupo | encarregado de dados |
| prazo mínimo e de onde vem | a confirmar | jurídico |
| prazo máximo e de onde vem | fim da finalidade | encarregado de dados |
| dá para refazer se apagar? | não: é a origem | equipe de dados |
| próxima ação, dono e data | converter, Noemi, dia 20 | a reunião |

A penúltima linha separa dois mundos. **O que se refaz pode ser apagado com ousadia; o que é origem, com cerimônia.** Resumos, cópias e tabelas de teste se refazem. Registros do que aconteceu, não.

**Quando não usar.** Se a conta de dados inteira custa menos do que um dia de trabalho por mês, ponha um aviso de gasto e siga em frente. Se há investigação, processo ou pedido de uma pessoa sobre os próprios dados, pare qualquer descarte e chame o jurídico.

## Oito perguntas antes de apagar
1. É a origem ou dá para refazer? Alguém já refez, de verdade?
2. Que decisão ou documento de fora depende disto? Procure também em relatórios anuais e contratos.
3. Existe norma que obriga a guardar? Até quando, e desde que data se conta?
4. Existe pessoa identificada aqui? A finalidade ainda existe?
5. Há processo, auditoria ou disputa aberta?
6. Quem é descrito por este dado, e do que precisaria se tivesse de provar algo?
7. Quanto tempo leva um ciclo completo do negócio? A quarentena dura mais do que ele?
8. Quem assina, e onde fica registrado o que foi apagado?

A oitava parece burocracia e protege quem apaga. O registro guarda a descrição, a regra e a data, e não o conteúdo.

## Uma regra de retenção que cabe em um cartão
Regra de descarte costuma ter quarenta páginas e nenhum leitor. Esta tem nove linhas, e cada uma responde a uma briga que já aconteceu. O exemplo é do museu, com prazos inventados.

| Linha | Texto |
|---|---|
| o que é | registro de visita de grupo escolar |
| para que serve | planejar equipe e responder à secretaria de educação |
| origem ou refeito | origem |
| tem pessoa | nome e telefone de quem agendou |
| com nome, até | 6 meses depois da visita |
| sem nome, até | 5 anos, com escola, dia e quantidade |
| suspende o prazo | processo, auditoria ou pedido da própria pessoa |
| antes de apagar | 60 dias sem acesso, com aviso à área |
| quem assina | coordenação do educativo |

O truque está nas linhas cinco e seis. O dado se divide em duas partes com destinos diferentes. A parte que identifica alguém sai cedo. A que serve ao planejamento fica. O custo quase não muda, porque nome e telefone ocupam pouco. O risco cai muito. Separar assim pede cuidado: escola, dia e quantidade podem apontar para uma pessoa em uma cidade pequena. O encarregado de dados decide se o que sobrou ainda identifica.

A linha sete é a que mais falta nas regras que existem. Um prazo automático que não sabe parar apaga prova no meio de um processo.

## A reunião em que o atraso ganha preço
Diálogo inventado, em um pronto-atendimento fictício.

**Lívia, dados:** "O painel de leitos se atualiza a cada dois minutos e custa 9 mil por mês. De hora em hora, custaria 300."
**Osvaldo, plantão:** "De hora em hora eu mando ambulância para onde não tem vaga."
**Lívia:** "E de madrugada?"
**Osvaldo:** "De madrugada muda pouco. A cada quinze minutos eu consigo trabalhar."
**Lívia:** "Das 23h às 6h, então, quinze minutos. E o histórico do mês passado, na mesma tela?"
**Osvaldo:** "Isso eu olho na segunda-feira."
**Lívia:** "Esse sai do painel ao vivo e vira uma tabela diária. É ele que lê quase tudo."

Dois minutos ficaram onde salvam alguém. O custo caiu pelo que estava pendurado junto. A pergunta que abriu a porta foi *quando*, e não *se*.

## Exercícios, do básico à qualificação
::: exercicio 1. Onde começar?
Preços do museu: guardar 1 TB custa 20 por mês, ler 1 TB custa 5. A tabela A tem 10 TB e é lida inteira uma vez por mês. A tabela B tem 0,5 TB e é lida inteira 200 vezes por mês. Calcule as duas parcelas de cada uma e diga a primeira pergunta a fazer.
:::
::: solucao
A: guardar 200, ler 50. Está abaixo do equilíbrio de quatro leituras por mês. A pergunta é o prazo.
B: guardar 10, ler 500. A pergunta é o que cada leitura precisa percorrer.
A menor das duas em tamanho custa o dobro da outra. Uma lista ordenada por tamanho poria B no fim.
:::

::: exercicio 2. O resumo e seus leitores
Uma consulta direta custa 0,80. Refazer o resumo custa 3,20, porque ele junta quatro tabelas. Lê-lo custa 0,01. Ele é lido 900 vezes por mês, no lugar de consultas diretas. Quantas vezes por mês ele pode ser refeito sem dar prejuízo?
:::
::: solucao
Cada leitura poupa $0{,}80 - 0{,}01 = 0{,}79$. O ganho do mês é $900 \times 0{,}79 = 711$. Dividido por 3,20, dá 222 vezes, ou perto de sete por dia.
Aqui a regra "refaça menos do que lê" seria frouxa demais, porque refazer custa quatro vezes uma consulta. A forma geral: refeitas vezes custo de refazer deve ficar abaixo de leituras vezes o que cada uma poupa.
:::

::: exercicio 3. O preço escondido do atraso
Uma atualização custa 4, e a equipe a faz a cada 30 minutos. Que prejuízo por hora de idade essa escolha supõe? Se o prejuízo real for 2, qual é o melhor intervalo, e quanto se gasta a mais hoje?
:::
::: solucao
$a = 2c/T^2 = 8/0{,}25 = 32$ por hora de idade.
Com $a = 2$: $T^\ast = \sqrt{8/2} = 2$ horas. O intervalo atual é um quarto do ideal.
O custo no ideal é $\sqrt{2ac} = 4$ por hora. Hoje: $4/0{,}5 + 2\times0{,}5/2 = 8{,}5$. A razão é 2,125, a mesma de $(4 + 1/4)/2$.
:::

::: exercicio 4. Demonstre
Uma tabela recebe a mesma quantidade de dados todo mês, sem prazo de descarte. Mostre que o custo de guarda acumulado cresce com o quadrado do número de meses, e que, com prazo $H$, ele passa a crescer em linha reta depois do mês $H$. Diga em que mês o prazo começa a poupar.
:::
::: solucao
Sem prazo, no mês $m$ há $m$ unidades. A soma até $T$ é $T(T+1)/2$, que cresce como $T^2/2$.
Com prazo, há $\min(m,H)$ unidades. A soma até $T \ge H$ é $\frac{H(H+1)}{2} + H(T-H) = HT - \frac{H(H-1)}{2}$, uma reta em $T$ com inclinação $H$.
A diferença é $\sum_{m=H+1}^{T}(m-H)$, zero até o mês $H$ e positiva a partir do mês $H+1$. A economia nasce depois do prazo, e cresce como o quadrado do tempo que passa dele.
:::

::: exercicio 5. Prova de qualificação: a empresa de ônibus Jacarandá
Os dados são fictícios e se contradizem de propósito. A conta de dados é de 48 mil por mês: guardar 6, transformar 27, ler 12, mover 3. A diretoria pede 30% de corte, 14,4 mil, em 60 dias. O fornecedor da ferramenta de custos mostra que 70% do volume guardado não foi acessado em 90 dias e recomenda apagá-lo. A posição dos ônibus, enviada a cada segundo, é carregada a cada cinco minutos, dia e noite; a sala de controle funciona das 6h às 22h. A equipe de análise mediu que 45% das consultas repetem outra. O cartão de transporte grava pessoa, linha e hora desde 2019, sem prazo. Há um processo na justiça sobre um acidente de 14 meses atrás. Escreva a recomendação em uma página.
:::
::: solucao
**O que os números dizem.** Transformar é 56% da conta, e guardar, 12,5%. Apagar 70% do volume pouparia no máximo 4,2 mil, se o volume custar por igual. A recomendação do fornecedor não alcança um terço da meta e é a única irreversível.

**Sem perda para ninguém.** Parar a carga das 22h às 6h corta um terço das execuções: 9 mil. É a primeira ação, e cabe em uma semana. Alguém precisa confirmar se a garagem usa a posição à noite, e a primeira carga da manhã terá de buscar a noite inteira, o que devolve parte do ganho.

**Com trabalho.** As repetições dão um teto de 45% da leitura, 5,4 mil. Como cada carga escreve na tabela e invalida as respostas prontas, conte com metade ou menos: 2,7 mil. O total das duas é 11,7 mil, 24% da conta. **A meta não fecha em 60 dias sem apagar.**

**O que não pode ser apagado agora.** Tudo o que tiver relação com o acidente, até o jurídico liberar por escrito. Isso inclui posição e, talvez, o cartão.

**O que não deveria estar guardado assim.** Pessoa, linha e hora desde 2019 desenham a vida de alguém. O problema existiria mesmo de graça. O caminho é com o encarregado de dados: definir a finalidade, separar o que serve sem identificar a pessoa, respeitar o processo e dar prazo ao resto. Não prometa esse ganho como economia de 60 dias.

**Resposta defensável A.** Entregar 24% no prazo, dizer que a diferença depende do jurídico, e marcar nova medição em 90 dias.

**Resposta defensável B.** Trocar a carga completa por uma que lê só o novo. Se ela cortar 60% do custo de transformar, são 16,2 mil, e a meta fecha sem apagar nada. O risco é de prazo e de dado atrasado que chega fora de ordem; pede a parada noturna como reserva.

| Critério | Pontos |
|---|---|
| parte das quatro parcelas, e não do volume | 2 |
| percebe que a recomendação do fornecedor é pequena e irreversível | 1 |
| trata 45% como teto, e explica por que | 2 |
| preserva o que o processo pode exigir | 2 |
| separa o problema do cartão do problema de custo | 2 |
| diz que a meta não fecha, ou mostra como fecha e com que risco | 1 |

Perde pontos quem soma todos os tetos e entrega 30%. Uma resposta com outra conclusão pode tirar a nota inteira.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quanto da repetição de consultas vira economia de verdade, depois de descontar as escritas que invalidam a resposta?

**Dado.** A amostra pública da frota do Redshift: metadados de consultas de 200 conjuntos de máquinas de cada tipo por três meses, com as tabelas que cada uma leu e escreveu. Não traz o texto das consultas, e sim uma marca de semelhança. A página avisa que a marca **superestima** a repetição e que a amostra não representa a frota [@redset].

**Método.** Para cada conjunto, percorra as consultas em ordem de tempo. Guarde a resposta de cada marca e a descarte quando uma tabela lida por ela for escrita. Conte acertos. Depois permita atraso: a resposta vale por 5, 60 e 1.440 minutos mesmo que a tabela mude. Compare o tempo de execução poupado em cada caso.

**O que se espera aprender.** A curva da economia contra o atraso aceito. Se ela sobe quase toda até uma hora, a conversa sobre atraso vale mais do que qualquer obra de formato.

**Ameaças à validade.** A amostra não autoriza frases sobre "os clientes". Use a marca como teto e confira com o campo que diz se a resposta veio pronta. Consulta igual com função de data dá resposta diferente. Tempo de execução não é dinheiro em todo contrato. E repetição por programa automático pesa mais do que a de gente: separe as duas, se o dado permitir.

**Ética.** Não tente descobrir quem são as empresas.

# lembrar
## O debate: guardar tudo ou guardar o mínimo?
::: debate A favor de guardar
Ninguém sabe que pergunta fará daqui a três anos. O armazenamento custa pouco por mês, e refazer o passado é impossível. Muitos modelos de aprendizado de máquina vivem de histórico que alguém guardou sem saber para quê.
:::

::: debate A favor do mínimo
O preço do disco é a menor parte. Dado guardado precisa ser protegido, explicado, migrado e entregue quando a pessoa ou a justiça pede. "Pode ser útil um dia" não é finalidade, e a lei brasileira pede uma [@lgpd, art. 15]. Quanto maior o monte, mais difícil achar o que vale.
:::

A posição desta aula: os dois lados falam de dados diferentes. O registro do que aconteceu no mundo, sem pessoa identificada, merece o benefício da dúvida. O registro de gente precisa de motivo e prazo desde o primeiro dia. E o dado que se refaz não merece debate nenhum: guarde a receita e descarte o prato.

## O que ainda não se sabe
::: aberto Uma política de retenção reduz mesmo o custo total?
**Por que está aberto.** A conta de guarda é conhecida. Não encontramos nesta busca estudo que some a ela o trabalho de classificar, as exceções e os erros.
**Como investigar.** Em uma organização com muitas áreas, sorteie a ordem de entrada na política e acompanhe por dois anos as quatro parcelas, as horas gastas e os pedidos de recuperação.
**Ameaça.** Áreas que esperam a vez podem começar a limpar antes.
**O que mudaria a conclusão.** Se as horas de classificação passarem da economia, o prazo se justifica pela pessoa protegida, e não pelo dinheiro. O argumento a usar muda junto.
:::

::: aberto Quanto atraso as decisões aceitam?
**Por que está aberto.** O modelo do intervalo ótimo pede o prejuízo por hora de idade [@ling2004], e quase ninguém o mediu fora de sistemas de máquina.
**Como investigar.** Atrase painéis por períodos sorteados, com consentimento e fora de áreas de risco, e compare as decisões tomadas.
**Ameaça.** As pessoas avisadas do atraso compensam ligando para alguém.
**O que mudaria a conclusão.** Se um dia de atraso não mudar decisão nenhuma na maior parte dos painéis, "tempo real" passa a ser exceção que se justifica.
:::

::: aberto As repetições são desperdício ou modo de trabalhar?
**Por que está aberto.** A medição conta consultas iguais [@vanrenen2024] e não pergunta por que se repetem.
**Como investigar.** Junte o registro de consultas com entrevistas de quem abre os painéis.
**Ameaça.** Quem sabe que está sendo observado abre menos painéis.
**O que mudaria a conclusão.** Se a maior parte vem de programas, conserta-se a agenda. Se vem de gente conferindo o mesmo número, o problema é confiança, e nenhum resumo resolve.
:::

## Quatro ideias para levar
**Separe antes de opinar.** Guardar, transformar, ler e mover têm causas diferentes. O remédio de uma parcela costuma aumentar outra.

**Divida os preços e ache o seu equilíbrio.** No museu, uma leitura completa por semana iguala a guarda. No seu serviço, o número é outro, e a conta leva um minuto.

**Dê preço ao atraso.** Quem pede "na hora" está dizendo quanto o atraso custa. Mostre o valor e pergunte se é verdade.

**Uso medido não é valor.** O dado parado pode ser lixo, trabalho terminado ou a única prova de alguém. Antes de apagar o que não se refaz, pergunte a quem ele descreve.
