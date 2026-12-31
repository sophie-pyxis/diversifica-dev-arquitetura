# ideia
## Uma carga é uma distribuição de acessos, e não uma lista de telas
Chamamos de **carga** o conjunto de operações que chegam a um banco em um período. Para decidir formato, índice ou máquina, o nome da tela que originou a operação ajuda pouco. O que decide é quanto cada operação toca, quantas vezes ela chega e quem espera por ela.

::: definicao Perfil de uma operação
Para uma operação $o$, anote cinco números:
- $\lambda_o$, quantas vezes por segundo ela chega;
- $n_o$, quantas linhas ela toca, contando as lidas e descartadas;
- $k_o$, quantas colunas ela usa, de um total de $k$;
- $g_o$, quantas linhas ela grava;
- $d_o$, o prazo dentro do qual a resposta ainda serve.

O **perfil da carga** é a lista desses números para todas as operações.
:::

Com essa definição, OLTP (processamento de transações em linha) e OLAP (processamento analítico em linha) deixam de ser etiquetas e viram regiões. Na primeira, $\lambda$ é alto, $n$ é pequeno, $k_o$ fica perto de $k$, há gravação e $d$ é curto. Na segunda, $\lambda$ é baixo, $n$ é grande, $k_o$ é uma fração de $k$ e a gravação chega em blocos.

Entre as duas há um contínuo. Um extrato com 300 linhas, uma fila de separação de pedidos e um painel que se atualiza a cada minuto ficam no meio. A fronteira não é uma lei da natureza. É uma escolha que se faz depois de olhar o perfil.

## A definição de 1997 já tinha seis critérios, e só um falava de tamanho
O contraste mais citado está no panorama de Chaudhuri e Dayal. Do lado operacional, eles descrevem tarefas estruturadas e repetitivas, feitas de transações curtas, atômicas e isoladas, que leem ou alteram algumas dezenas de registros, quase sempre pela chave primária. O que se mede ali é a vazão de transações. Do lado analítico, falam de consultas complexas, em geral feitas na hora, que podem acessar milhões de registros com muitas varreduras, junções e agregações [@chaudhuri1997, p. 517].

Os autores dão três razões para separar os bancos, e elas não são do mesmo tipo:
1. **Desempenho.** Rodar consultas analíticas sobre um banco ajustado para transações daria um tempo inaceitável.
2. **Conteúdo.** A decisão precisa de histórico, e o banco operacional costuma guardar o estado atual.
3. **Consolidação.** A decisão precisa juntar fontes diferentes, com códigos e formatos a conciliar [@chaudhuri1997, p. 518].

Essa lista merece atenção porque a parte curta da aula tratou só da primeira. Se um dia um único banco servir as duas cargas com folga, as razões 2 e 3 continuam de pé. A cópia analítica existe também para guardar o passado e para pôr sistemas diferentes de acordo. Quem propõe "um banco só" precisa dizer como resolve as três.

## Stonebraker transformou a diferença em previsão de mercado
Em 2005, Stonebraker e Çetintemel defenderam que a ideia de um banco para tudo tinha acabado. Contam que os bancos relacionais nasceram para o processamento de dados de negócios, com tabelas guardadas linha por linha, índices em árvore B e transações. Quando surgiram os armazéns de dados, os administradores relutavam em deixar analistas nos sistemas operacionais, por medo de piorar a resposta de quem estava em linha [@stonebraker2005]. É a mesma fila do mercado que a aula mostrou.

O argumento deles vai além: um mesmo produto comercial passou a carregar dois conjuntos de recursos, unidos por um mesmo interpretador de SQL. De um lado, árvore B. Do outro, índices por mapa de bits, visões materializadas e esquemas estrela [@stonebraker2005].

Leia com uma ressalva. Os dois autores assinam também como parte de uma empresa de processamento de fluxos, e o artigo usa esse produto como exemplo de vencedor. Isso não invalida o argumento, mas pede dado independente. As próximas partes trazem alguns.

## A medição de sistemas reais embaralha a fronteira
Três estudos com telemetria de clientes ajudam a ver onde a definição clássica acerta e onde ela envelheceu.

**O lado operacional lê mais do que se dizia.** Krueger e colegas analisaram sistemas de gestão empresarial de 12 companhias. Mais de 80% das consultas eram leituras, também nos sistemas transacionais. As gravações eram cerca de 17% no lado transacional e 7% no analítico. O teste padrão da área, o TPC-C, tem 46% de gravações [@krueger2011, p. 62].

**O lado analítico grava mais do que se dizia.** Na frota do Amazon Redshift, perto de 40% dos comandos leem e gravam, e eles somam mais tempo de execução do que as consultas de leitura [@vanrenen2024, p. 3696].

**O lado analítico também tem operações curtas.** Na mesma frota, 62% das consultas terminam em até 100 milissegundos. Elas somam 0,4% do tempo total. As que passam de dez minutos são menos de 0,1% das consultas e ficam com 41% do tempo (somas feitas pela aula sobre a tabela 3 do artigo) [@vanrenen2024, p. 3696].

| medida | operacional, 12 empresas | analítico, 12 empresas | Redshift | Snowflake, só painéis |
|---|---|---|---|---|
| comandos que gravam | cerca de 17% | cerca de 7% | cerca de 40% | 2% de linhas, 4% de estrutura |
| fonte | [@krueger2011, p. 62] | [@krueger2011, p. 62] | [@vanrenen2024, p. 3696] | [@szlang2025, p. 5127] |

As duas últimas colunas parecem se contradizer, e a diferença está na população. O estudo do Snowflake olhou 667 milhões de consultas feitas pelas ferramentas de painel mais usadas e deixou de fora, de propósito, a carga e a preparação de dados [@szlang2025, p. 5127]. O do Redshift contou tudo. Um armazém de dados visto pelo painel é quase só leitura. Visto por inteiro, é uma oficina que grava o tempo todo.

::: debate A palavra "analítico" descreve o banco ou a consulta?
Chaudhuri e Dayal descrevem *aplicações*: a de pedidos e a de decisão [@chaudhuri1997]. Krueger e colegas mostram aplicações que não cabem em nenhum dos lados, como a que confere se um pedido pode ser prometido para uma data. Ela lê muitas linhas, grava algumas e tem alguém esperando [@krueger2011, p. 62].

A posição desta aula é classificar a **operação**, e não o sistema. O sistema herda uma mistura. Isso permite dizer frases precisas, como "o banco de pedidos recebe 0,02% de chamadas analíticas, que fazem metade das leituras".
:::

## Vizinhos com que a distinção se confunde
- **Leitura contra escrita.** Consultar um pedido é leitura e é operacional. Carregar o armazém à noite é escrita e é analítico.
- **Rápido contra lento.** Um painel que responde em 80 milissegundos por causa de um resumo pronto continua analítico. A consulta que montou o resumo leu milhões de linhas.
- **Normalizado contra desnormalizado.** O desenho das tabelas, tratado em [aula:normal] e [aula:estrelafloco], costuma acompanhar a carga, mas é outra decisão.
- **Linha contra coluna.** O formato no disco é uma resposta à carga. Os formatos de arquivo ficam em [aula:colunar].
- **Lote contra fluxo.** Diz quando o dado chega, e não como ele é lido. Veja [aula:lote].

# imagine
## O que o mercado mostra bem e o que ele esconde
A analogia acerta no essencial: o recurso é compartilhado, e quem sofre com o balanço é quem está no caixa. Ela também mostra que os dois trabalhos são legítimos. Ninguém está errado por contar o estoque.

Ela engana em três pontos.

**A contagem não estraga a prateleira, mas a consulta estraga a memória.** No mercado, o que está à mão continua à mão depois da contagem. Em um banco, uma varredura longa pode expulsar da memória as páginas que as vendas usavam. O dano continua depois que o relatório acaba. A parte do experimento mede isso.

**No mercado, contar e vender usam a mesma arrumação.** No banco, há um meio de arrumar os produtos por tipo de informação: todos os preços em um corredor, todos os nomes em outro. Fica ótimo para somar preços e péssimo para pegar um produto inteiro. Não há equivalente natural na loja.

**A loja fecha.** Muitos sistemas não têm madrugada vazia. O estudo do Redshift mostra um cliente cuja maior carga acontece por volta das 4 horas da manhã [@vanrenen2024, p. 3698]. "Rode à noite" supõe que a noite esteja livre.

# preveja
## O erro mais comum é medir por contagem de chamadas
Quem olha a lista das consultas mais frequentes vê vendas, pedidos e cadastros. A conclusão parece segura: este banco é operacional. A frequência, porém, esconde o trabalho.

O exemplo mais claro está no próprio teste que virou sinônimo de OLTP. O TPC-C simula um atacadista com cinco transações. A especificação diz quantas linhas cada uma toca e qual é a participação mínima de quatro delas [@tpcc2010, cláusulas 2.4 a 2.8 e 5.2.3]. A quinta, o novo pedido, fica com o resto, no máximo 45%. Multiplique uma coisa pela outra.

::: experimento Quem faz o trabalho no teste de OLTP
Antes de rodar, aposte: qual transação toca mais linhas no total? Cada pedido tem em média 10 itens. A consulta de estoque é contada pelo teto que a norma dá.
```python rodar
def linhas_por_transacao(itens=10, distritos=10):
    sobrenome = 0.6
    return {
        "Novo pedido": 5 + 3 * itens,
        "Pagamento": 4 + 2 * sobrenome,
        "Situação do pedido": 2 + 2 * sobrenome + itens,
        "Entrega": distritos * (4 + itens),
        "Nível de estoque": 1 + 20 * itens + 20 * itens,
    }


mistura = {
    "Novo pedido": 45,
    "Pagamento": 43,
    "Situação do pedido": 4,
    "Entrega": 4,
    "Nível de estoque": 4,
}
linhas = linhas_por_transacao()
total = sum(mistura[t] * linhas[t] for t in mistura)
for t, vezes in mistura.items():
    parte = 100 * vezes * linhas[t] / total
    print(f"{t:<19}{vezes:>3}% das vezes{linhas[t]:>7.1f} linhas{parte:>6.1f}% do total")
```
:::

A consulta ao nível de estoque é 4% das execuções e responde por 40% das linhas tocadas. A própria norma a descreve como uma transação pesada, só de leitura, de baixa frequência e com prazo relaxado [@tpcc2010, cláusula 2.8]. Pelo perfil da primeira parte, é uma pequena consulta analítica dentro do teste operacional.

```svg alt="Barras duplas para cinco transações: o nível de estoque é 4% das vezes e 40% das linhas; o pagamento é 43% das vezes e 6% das linhas" legenda="Azul conta execuções, amarelo conta linhas tocadas. A frequência esconde a carga: a transação rara de leitura toca tantas linhas quanto a mais comum."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="150" y="24" fill="#6aaeff" font-size="15" text-anchor="start" font-weight="700">das vezes</text><text x="280" y="24" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">das linhas</text><text x="8" y="60" fill="#e6edf3" font-size="15" text-anchor="start">Novo pedido</text><rect x="150" y="42" width="72.0" height="24" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><text x="227.0" y="60" fill="#6aaeff" font-size="15" text-anchor="start">45%</text><rect x="280" y="42" width="62.720000000000006" height="24" rx="3" fill="#facc15" stroke="none" opacity="1"/><text x="347.72" y="60" fill="#facc15" font-size="15" text-anchor="start">39%</text><text x="8" y="100" fill="#e6edf3" font-size="15" text-anchor="start">Pagamento</text><rect x="150" y="82" width="68.8" height="24" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><text x="223.8" y="100" fill="#6aaeff" font-size="15" text-anchor="start">43%</text><rect x="280" y="82" width="8.959999999999999" height="24" rx="3" fill="#facc15" stroke="none" opacity="1"/><text x="293.96" y="100" fill="#facc15" font-size="15" text-anchor="start">6%</text><text x="8" y="140" fill="#e6edf3" font-size="15" text-anchor="start">Situação</text><rect x="150" y="122" width="6.4" height="24" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><text x="161.4" y="140" fill="#6aaeff" font-size="15" text-anchor="start">4%</text><rect x="280" y="122" width="2.08" height="24" rx="3" fill="#facc15" stroke="none" opacity="1"/><text x="287.08" y="140" fill="#facc15" font-size="15" text-anchor="start">1%</text><text x="8" y="180" fill="#e6edf3" font-size="15" text-anchor="start">Entrega</text><rect x="150" y="162" width="6.4" height="24" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><text x="161.4" y="180" fill="#6aaeff" font-size="15" text-anchor="start">4%</text><rect x="280" y="162" width="22.240000000000002" height="24" rx="3" fill="#facc15" stroke="none" opacity="1"/><text x="307.24" y="180" fill="#facc15" font-size="15" text-anchor="start">14%</text><text x="8" y="220" fill="#e6edf3" font-size="15" text-anchor="start">Nível estoque</text><rect x="150" y="202" width="6.4" height="24" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><text x="161.4" y="220" fill="#6aaeff" font-size="15" text-anchor="start">4%</text><rect x="280" y="202" width="63.84" height="24" rx="3" fill="#facc15" stroke="none" opacity="1"/><text x="348.84000000000003" y="220" fill="#facc15" font-size="15" text-anchor="start">40%</text></svg>
```

Isto é uma conta desta aula, com duas simplificações. Os itens repetidos entre os 20 últimos pedidos diminuiriam as linhas de estoque, e linhas não custam todas o mesmo. A lição resiste às duas: ordene por **chamadas vezes linhas**, e não por chamadas.

## Outras três intuições que os dados corrigem
**"Índice resolve."** Resolve quando a pergunta quer poucas linhas. Na frota do Redshift, 21% das leituras de tabela não têm filtro nenhum [@vanrenen2024, p. 3697]. Para elas não há o que buscar. Quando o índice ajuda é o assunto de [aula:indice].

**"O relatório usa só 1% da máquina, então não atrapalha."** A média do uso não diz quanto as outras tarefas esperam. O tamanho da maior tarefa pesa ao quadrado, como a próxima parte prova.

**"Por coluna é sempre dez vezes mais rápido."** A tese de doutorado de Abadi reúne resultados publicados e encontra desde diferenças pequenas até um caso de 120 vezes. Uma das causas é que "por coluna" nomeia projetos bem diferentes [@abadi2008tese, p. 19]. Quando ele mesmo dividiu as tabelas de um banco por linha em pedaços por coluna, sem mexer no executor, o ganho foi de 15%. Com armazenamento e executor próprios, foi de três vezes [@abadi2008tese, p. 20].

# rodar
## O custo de cada formato cabe em duas linhas de conta
O exemplo da aula contou valores. Um banco lê **blocos**, também chamados de páginas: pedaços de tamanho fixo, em geral de alguns kilobytes. Seja $N$ o número de linhas, $w$ a largura da linha em bytes, $P$ o tamanho do bloco e $\varphi$ a fração da largura que a consulta usa.

| operação | por linha | por coluna |
|---|---|---|
| varrer tudo | $N w / P$ blocos | $\varphi N w / P$ blocos |
| buscar uma linha com $k_o$ colunas | 1 bloco | $k_o$ blocos |

A primeira linha da tabela dá a regra que Harizopoulos e colegas derivam e testam com um motor construído para isso. Quando o disco é o gargalo, o ganho de guardar por coluna é a razão entre os bytes totais e os bytes escolhidos [@harizopoulos2006, p. 497]. Uma consulta que usa 2 de 10 colunas iguais lê um quinto.

Quando o gargalo é o processador, a regra deixa de valer, e qualquer dos dois pode ganhar. No experimento deles, guardar por coluna perde quando as linhas são muito estreitas, quando a consulta pede muitas colunas e quando o filtro deixa passar quase tudo [@harizopoulos2006, p. 498]. Remontar a linha custa instruções.

## Nenhuma divisão de colunas ganha nas duas pontas
Entre "tudo junto" e "cada coluna sozinha" há meios-termos: guardar juntas as colunas que costumam ser usadas juntas. Talvez exista uma divisão que seja boa em tudo? Dá para provar que não.

::: teorema Troca entre buscar e varrer
Uma tabela tem $k$ colunas da mesma largura, divididas em $g$ grupos guardados separadamente, sem cópias. Buscar uma linha inteira visita $B = g$ lugares. Varrer uma coluna escolhida ao acaso lê, em média, uma fração $F$ da tabela. Então $B \cdot F \ge 1$.
:::
::: demonstracao
Sejam $s_1, \dots, s_g$ os tamanhos dos grupos, com $\sum_i s_i = k$. A coluna sorteada cai no grupo $i$ com probabilidade $s_i / k$, e varrê-la obriga a ler o grupo inteiro, que é a fração $s_i / k$ da tabela. Logo
$$ F = \sum_{i=1}^{g} \frac{s_i}{k} \cdot \frac{s_i}{k} = \frac{1}{k^2} \sum_{i=1}^{g} s_i^2 $$
Pela desigualdade de Cauchy e Schwarz, $\left(\sum_i s_i\right)^2 \le g \sum_i s_i^2$. Como a soma dos tamanhos é $k$, temos $\sum_i s_i^2 \ge k^2 / g$. Portanto $F \ge 1/g$, e $B \cdot F \ge g \cdot \frac{1}{g} = 1$. A igualdade vale quando todos os grupos têm o mesmo tamanho.
:::

```svg alt="Tabela de quatro colunas em um grupo, dois grupos e quatro grupos; os lugares por linha sobem de 1 para 4 e a varredura de uma coluna cai de 100% para 25%" legenda="Cada cor é um pedaço guardado à parte. Quanto mais pedaços, menos se varre por coluna e mais lugares se visita por linha."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="200" y="24" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">A mesma tabela, dividida de três jeitos</text><rect x="14" y="46" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="14" y="68" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="14" y="90" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="14" y="112" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="14" y="134" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="36" y="46" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="36" y="68" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="36" y="90" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="36" y="112" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="36" y="134" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="58" y="46" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="58" y="68" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="58" y="90" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="58" y="112" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="58" y="134" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="80" y="46" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="80" y="68" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="80" y="90" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="80" y="112" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="80" y="134" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><text x="66" y="182" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">1 grupo</text><text x="66" y="206" fill="#a9b7c6" font-size="15" text-anchor="middle">lugares: 1</text><text x="66" y="228" fill="#a9b7c6" font-size="15" text-anchor="middle">varredura: 100%</text><rect x="146" y="46" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="146" y="68" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="146" y="90" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="146" y="112" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="146" y="134" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="168" y="46" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="168" y="68" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="168" y="90" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="168" y="112" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="168" y="134" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="196" y="46" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="196" y="68" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="196" y="90" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="196" y="112" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="196" y="134" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="218" y="46" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="218" y="68" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="218" y="90" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="218" y="112" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="218" y="134" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><text x="198" y="182" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">2 grupos</text><text x="198" y="206" fill="#a9b7c6" font-size="15" text-anchor="middle">lugares: 2</text><text x="198" y="228" fill="#a9b7c6" font-size="15" text-anchor="middle">varredura: 50%</text><rect x="278" y="46" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="278" y="68" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="278" y="90" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="278" y="112" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="278" y="134" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="306" y="46" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="306" y="68" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="306" y="90" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="306" y="112" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="306" y="134" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="334" y="46" width="19" height="18" rx="2" fill="#34d399" stroke="none" opacity="0.85"/><rect x="334" y="68" width="19" height="18" rx="2" fill="#34d399" stroke="none" opacity="0.85"/><rect x="334" y="90" width="19" height="18" rx="2" fill="#34d399" stroke="none" opacity="0.85"/><rect x="334" y="112" width="19" height="18" rx="2" fill="#34d399" stroke="none" opacity="0.85"/><rect x="334" y="134" width="19" height="18" rx="2" fill="#34d399" stroke="none" opacity="0.85"/><rect x="362" y="46" width="19" height="18" rx="2" fill="#f472b6" stroke="none" opacity="0.85"/><rect x="362" y="68" width="19" height="18" rx="2" fill="#f472b6" stroke="none" opacity="0.85"/><rect x="362" y="90" width="19" height="18" rx="2" fill="#f472b6" stroke="none" opacity="0.85"/><rect x="362" y="112" width="19" height="18" rx="2" fill="#f472b6" stroke="none" opacity="0.85"/><rect x="362" y="134" width="19" height="18" rx="2" fill="#f472b6" stroke="none" opacity="0.85"/><text x="330" y="182" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">4 grupos</text><text x="330" y="206" fill="#a9b7c6" font-size="15" text-anchor="middle">lugares: 4</text><text x="330" y="228" fill="#a9b7c6" font-size="15" text-anchor="middle">varredura: 25%</text></svg>
```

::: experimento O produto não sai do lugar
A tabela tem 12 colunas. Cada linha da saída usa um tamanho de grupo. Olhe a última coluna.
```python rodar
def custos(colunas, tamanho_grupo):
    grupos = colunas // tamanho_grupo
    buscar_linha = grupos
    fracao_varrida = tamanho_grupo / colunas
    return buscar_linha, fracao_varrida


print("grupo  buscar 1 linha  somar 1 coluna  produto")
for tamanho in (12, 6, 4, 3, 2, 1):
    busca, varre = custos(12, tamanho)
    print(f"{tamanho:>5}{busca:>9} lugares{100 * varre:>14.1f}%{busca * varre:>9.2f}")
```
:::

O teorema e a prova são desta aula. Eles são um caso pequeno de uma ideia maior. Athanassoulis e colegas propõem que todo método de acesso equilibra três custos: leitura, atualização e memória. Fixar um teto para dois impõe um piso ao terceiro [@athanassoulis2016, p. 461]. Eles chamam isso de **conjectura**, e o nome é exato: o artigo a ilustra com métodos conhecidos e pede que alguém a prove.

A conjectura também mostra a saída. O teorema supõe *sem cópias*. Quem guarda a tabela duas vezes, uma por linha e outra por coluna, tem $B = 1$ e $F = 1/k$ ao mesmo tempo. Paga com espaço e com a obrigação de gravar nos dois lugares. É esse o desenho que a decisão da aula escolheu, visto pela conta.

## Um relatório raro atrasa todas as vendas, e o atraso é calculável
O exemplo de quebra da aula mostrou uma fila que cresce sem parar, porque a capacidade ficou menor do que a chegada. O caso mais traiçoeiro é outro: sobra capacidade, e mesmo assim todos esperam.

Suponha um banco que atende uma tarefa por vez. Vendas chegam ao acaso, $\lambda$ por segundo, e cada tarefa dura $S$. O **uso** é $\rho = \lambda E[S]$, a fração do tempo em que o banco está ocupado. $E[S^2]$ é a média dos quadrados das durações.

::: teorema Fórmula de Pollaczek e Khinchin
Se as chegadas são ao acaso (processo de Poisson), as durações são independentes, a ordem é a de chegada e $\rho < 1$, a espera média antes de ser atendido é
$$ W = \frac{\lambda E[S^2]}{2(1 - \rho)} $$
:::
::: demonstracao
Quem chega encontra $L$ tarefas na fila e, talvez, uma em andamento. Precisa esperar as duas coisas: $W = E[L]\,E[S] + R$, em que $R$ é o que falta, em média, da tarefa em andamento. Isso usa o fato de que uma chegada ao acaso vê o sistema em seu estado médio.

Pela lei de Little, $E[L] = \lambda W$. Então $W = \rho W + R$, ou $W = R / (1 - \rho)$.

Falta $R$. Desenhe o tempo restante da tarefa atual ao longo do dia. Cada tarefa de duração $S$ forma um triângulo de altura $S$ e base $S$, com área $S^2/2$. Em um segundo começam em média $\lambda$ tarefas. A altura média do desenho é $R = \lambda E[S^2] / 2$. Substitua.
:::

O argumento é o de Bertsekas e Gallager, reescrito aqui [@bertsekas1992, seção 3.5]. A lei de Little tem aula própria, em [aula:little].

O quadrado é o que importa. Uma venda de 1 milissegundo contribui com $10^{-6}$. Um relatório de 1 segundo contribui com 1, um milhão de vezes mais, embora dure só mil vezes mais.

```svg alt="Duas linhas do tempo: na primeira, tarefas curtas espaçadas; na segunda, um bloco longo e oito tarefas curtas coladas depois dele" legenda="O tempo corre para a direita. O bloco vermelho ocupa pouco do dia, e todas as vendas amarelas pagam por ele."
<svg viewBox="0 0 400 204" font-family="system-ui"><rect width="400" height="204" fill="#0f1419"/><text x="14" y="26" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Só vendas: cada uma acha o banco livre</text><path d="M14 74h372" stroke="#475569" stroke-width="2"/><rect x="20" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="44" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="68" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="92" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="116" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="140" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="164" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="188" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="212" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="236" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="260" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="284" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="308" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="332" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="356" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><text x="14" y="110" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Um relatório longo entra no meio</text><path d="M14 158h372" stroke="#475569" stroke-width="2"/><rect x="20" y="124" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="44" y="124" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="60" y="124" width="170" height="30" rx="3" fill="#fb8b8b" stroke="none" opacity="1"/><rect x="233" y="124" width="9" height="30" rx="3" fill="#facc15" stroke="none" opacity="1"/><rect x="244" y="124" width="9" height="30" rx="3" fill="#facc15" stroke="none" opacity="1"/><rect x="255" y="124" width="9" height="30" rx="3" fill="#facc15" stroke="none" opacity="1"/><rect x="266" y="124" width="9" height="30" rx="3" fill="#facc15" stroke="none" opacity="1"/><rect x="277" y="124" width="9" height="30" rx="3" fill="#facc15" stroke="none" opacity="1"/><rect x="288" y="124" width="9" height="30" rx="3" fill="#facc15" stroke="none" opacity="1"/><rect x="299" y="124" width="9" height="30" rx="3" fill="#facc15" stroke="none" opacity="1"/><rect x="310" y="124" width="9" height="30" rx="3" fill="#facc15" stroke="none" opacity="1"/><rect x="332" y="124" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="356" y="124" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><text x="145" y="145" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">relatório</text><text x="276" y="186" fill="#facc15" font-size="15" text-anchor="middle">vendas que esperaram</text></svg>
```

::: experimento Um por cento de uso, vinte vezes mais espera
São 500 vendas por segundo, de 1 milissegundo cada. No segundo caso entra um relatório de 1 segundo a cada 100 segundos. No terceiro, o mesmo trabalho vem picado em dez pedaços.
```python rodar
import random


def espera_media(chegam, dura, relatorios, dura_rel, vendas):
    rng = random.Random(7)
    prob_rel = relatorios / (chegam + relatorios)
    agora = livre = soma = 0.0
    contadas = 0
    while contadas < vendas:
        agora += rng.expovariate(chegam + relatorios)
        comeca = max(agora, livre)
        if rng.random() < prob_rel:
            livre = comeca + dura_rel
        else:
            livre = comeca + dura
            soma += comeca - agora
            contadas += 1
    return 1000 * soma / contadas


def formula(chegam, dura, relatorios, dura_rel):
    uso = chegam * dura + relatorios * dura_rel
    segundo = chegam * dura**2 + relatorios * dura_rel**2
    return uso, 1000 * segundo / (2 * (1 - uso))


casos = [("sem relatório", 0, 1), ("1 s a cada 100 s", 0.01, 1), ("0,1 s a cada 10 s", 0.1, 0.1)]
for nome, taxa, dura_rel in casos:
    uso, conta = formula(500, 0.001, taxa, dura_rel)
    medida = espera_media(500, 0.001, taxa, dura_rel, 2_000_000)
    print(f"{nome:<18} uso {uso:.0%}  fórmula {conta:5.1f} ms  simulado {medida:5.1f} ms")
```
:::

O uso passou de 50% para 51%, e a espera média passou de 0,5 para 10,7 milissegundos pela fórmula. A simulação dá um número próximo, e não igual, porque em 2 milhões de vendas cabem só umas 40 chegadas de relatório. O terceiro caso é a parte útil: **o mesmo total de trabalho, em pedaços dez vezes menores, derruba a espera para 1,5 milissegundo**. Paginar o relatório, limitar o tempo por consulta e processar por partes têm essa conta por trás.

O modelo é de papel. Um banco real atende muitas tarefas ao mesmo tempo, em vários núcleos, e reparte o processador entre elas. Isso suaviza o efeito. A espera pelos casos raros, que a média esconde, está em [aula:cauda].

## O relatório também leva embora a memória
Bancos guardam em memória as páginas usadas há pouco. A regra mais conhecida descarta a página usada há mais tempo (LRU, do inglês *least recently used*). Ela supõe que o uso recente prevê o próximo uso. Uma varredura quebra a suposição: traz milhares de páginas que ninguém vai pedir de novo.

::: experimento A varredura que esvazia a memória
As vendas usam 800 páginas quentes, e a memória tem 1.000 lugares. O relatório lê 4 páginas frias para cada página de venda. No terceiro caso, ele só pode ocupar um anel de 32 lugares.
```python rodar
import random
from collections import OrderedDict


def acertos(relatorio, protegido):
    rng = random.Random(3)
    cache, anel = OrderedDict(), OrderedDict()
    certos = vendas = 0
    proxima = 0

    def ler(pagina, onde, tamanho):
        achou = pagina in onde
        onde[pagina] = True
        onde.move_to_end(pagina)
        if len(onde) > tamanho:
            onde.popitem(last=False)
        return achou

    for passo in range(60_000):
        quente = ("quente", rng.randrange(800))
        achou = ler(quente, cache, 1000)
        if passo >= 20_000:
            vendas += 1
            certos += achou
            for _ in range(4 if relatorio else 0):
                frio = ("frio", proxima)
                proxima += 1
                if protegido:
                    ler(frio, anel, 32)
                else:
                    ler(frio, cache, 1000)
    return 100 * certos / vendas


print(f"Só vendas:            {acertos(False, False):.1f}%")
print(f"Com relatório:        {acertos(True, False):.1f}%")
print(f"Relatório com anel:   {acertos(True, True):.1f}%")
```
:::

Dá para conferir o 23% com uma conta. Uma página quente sobrevive se for pedida de novo antes que 1.000 páginas diferentes passem pela memória. Em $T$ vendas passam $4T$ páginas frias e cerca de $800(1 - e^{-T/800})$ quentes. A soma chega a 1.000 quando $T$ é perto de 205. A chance de a página ser pedida nesse intervalo é $1 - e^{-205/800} \approx 0{,}23$.

```svg alt="Duas grades de memória: na primeira, quase tudo são páginas do relatório; na segunda, só uma" legenda="A memória é a mesma. À esquerda, o relatório expulsou as páginas das vendas. À direita, ele recicla um canto pequeno."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="100" y="24" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">relatório sem limite</text><text x="300" y="24" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">relatório com anel</text><rect x="20" y="38" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="52" y="38" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M57 57l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="84" y="38" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M89 57l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="116" y="38" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="148" y="38" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M153 57l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="20" y="66" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M25 85l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="52" y="66" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="84" y="66" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M89 85l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="116" y="66" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M121 85l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="148" y="66" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M153 85l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="20" y="94" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M25 113l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="52" y="94" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="84" y="94" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M89 113l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="116" y="94" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M121 113l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="148" y="94" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M153 113l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="20" y="122" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="52" y="122" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M57 141l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="84" y="122" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M89 141l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="116" y="122" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M121 141l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="148" y="122" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M153 141l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="20" y="150" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="52" y="150" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M57 169l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="84" y="150" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M89 169l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="116" y="150" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M121 169l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="148" y="150" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M153 169l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="220" y="38" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="252" y="38" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="284" y="38" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="316" y="38" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="348" y="38" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="220" y="66" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="252" y="66" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="284" y="66" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="316" y="66" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="348" y="66" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="220" y="94" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="252" y="94" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="284" y="94" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="316" y="94" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="348" y="94" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="220" y="122" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="252" y="122" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="284" y="122" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="316" y="122" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="348" y="122" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="220" y="150" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="252" y="150" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="284" y="150" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="316" y="150" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="348" y="150" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M353 169l18-14" stroke="#e6edf3" stroke-width="2"/><text x="100" y="202" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">23% de acertos</text><text x="300" y="202" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">100% de acertos</text><rect x="60" y="216" width="18" height="16" rx="3" fill="#34d399" stroke="none" opacity="1"/><text x="84" y="230" fill="#e6edf3" font-size="15" text-anchor="start">página quente</text><rect x="200" y="216" width="18" height="16" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M203 229l12-10" stroke="#e6edf3" stroke-width="2"/><text x="224" y="230" fill="#e6edf3" font-size="15" text-anchor="start">página do relatório</text></svg>
```

Essa defesa existe em produto. As notas de projeto do PostgreSQL explicam que uma varredura grande usa um anel pequeno de memória, pedido com pelo menos 256 kB, em vez de esvaziar a memória inteira [@postgresbuffer]. É uma defesa parcial: protege a memória do banco, e não o disco, o processador ou a memória do sistema operacional.

# linhas
## Por dentro do banco operacional, quase tudo é proteção
Uma gravação pequena parece barata: achar uma linha e trocar um valor. Harizopoulos e colegas mediram para onde vão as instruções. Eles pegaram um banco de código aberto, com os dados inteiros em memória, e rodaram duas transações do TPC-C. Depois retiraram uma peça de cada vez, sempre com o sistema funcionando.

Quatro peças tomavam entre cerca de 10% e 35% das instruções cada uma: o registro para recuperação, as travas lógicas, as travas curtas que protegem estruturas de memória e o gerente da memória de páginas. O trabalho que a transação de fato pedia era por volta de 1/60 do total [@harizopoulos2008, seções 1.2 e 1.3]. O sistema completo fazia cerca de 640 transações por segundo, e o esqueleto final, 12.700.

Duas leituras seguem daí. A primeira é que o custo de uma venda está na garantia, e não no volume. Por isso o banco operacional se especializa em muitas transações curtas ao mesmo tempo, e a maneira como leitura e escrita convivem merece aula própria, [aula:mvcc]. A segunda é um limite do estudo: era um único motor de pesquisa, em uma máquina de mesa de 2008, sem disputa entre tarefas. A proporção exata não se transporta. A ordem de grandeza ajuda a pensar.

## Por dentro do banco analítico, quase tudo é mover bytes
Na outra ponta, a transação quase some, e o custo está em trazer e filtrar valores. No Snowflake, as leituras de tabela com filtro são 48% do tempo de processador, embora sejam só 10% dos operadores [@szlang2025, p. 5128].

O estudo de Abadi, Madden e Hachem fez para esse lado o que o anterior fez para o outro: desligou uma técnica por vez. O teste tinha uma tabela central com 60 milhões de linhas. O ganho do banco por coluna se decompõe assim [@abadi2008, seção 7]:

| técnica | o que faz | ganho medido |
|---|---|---|
| materialização tardia | junta as colunas em linhas só no fim | cerca de 3 vezes |
| compressão | guarda e processa valores codificados | 2 vezes em média, 10 vezes em dado ordenado |
| junção invisível | troca junções por filtros na tabela central | cerca de 50% |

O resultado mais citado é o negativo. Imitar colunas dentro de um banco por linha, com tabelas de duas colunas ou só com índices, não deu bom desempenho. A linha fica cara de remontar, e cada pedacinho carrega o próprio cabeçalho [@abadi2008, seção 7]. O formato no disco é metade da história. A outra metade é um executor que trabalha por blocos de valores.

É aí que entra uma terceira tradição. Żukowski construiu um executor que passa vetores de valores entre os operadores, em vez de uma linha por vez, e o combinou com armazenamento por coluna e compressão leve [@zukowski2009]. O DuckDB, usado neste curso, vem do mesmo instituto e nasceu para análise dentro do programa de quem usa [@raasveldt2019]. Ele tem aula própria, [aula:duckdb].

## Entre os dois: por coluna no disco, por linha na chegada
Há um formato que troca a pergunta. O PAX guarda em cada bloco as mesmas linhas de sempre, mas dentro do bloco agrupa os valores por coluna. Buscar uma linha continua custando um bloco. Varrer uma coluna continua lendo todos os blocos do disco, mas leva à memória rápida do processador só o que interessa. Os autores mediram consultas do TPC-H com disco de 11% a 48% mais rápidas do que no formato por linha [@ailamaki2001, p. 169].

Isso não desmente o teorema da parte anterior. Ele diz que não há arranjo que ganhe nas duas pontas *em uma mesma camada de memória*. O PAX escolhe um lado no disco e o outro no processador.

A gravação em formato por coluna usa outro truque: não gravar ali. As linhas novas entram em uma área pequena, boa para escrita, chamada de **delta**. De tempos em tempos, uma fusão reescreve a área principal com o que chegou. Krueger e colegas mediram a versão ingênua: juntar 750 mil linhas de um mês a uma tabela de 33 milhões de linhas e 230 colunas levou 12 minutos. Para o sistema inteiro, seriam umas 20 horas de fusão por mês [@krueger2011, p. 63]. O algoritmo que propõem reduz isso cerca de 30 vezes.

Quando fundir? Dá para modelar.

::: teorema Intervalo ótimo entre fusões
Chegam $u$ linhas por segundo. A fusão custa $M$ segundos de processador, qualquer que seja o tamanho do delta. Cada consulta paga $c$ segundos por linha que encontra no delta, e chegam $q$ consultas por segundo. O custo por segundo é mínimo quando o intervalo entre fusões é $T^* = \sqrt{2M / (q\,c\,u)}$.
:::
::: demonstracao
Com intervalo $T$, a fusão custa $M/T$ por segundo. O delta cresce de 0 a $uT$ linhas, com média $uT/2$, e as consultas pagam $q\,c\,uT/2$ por segundo. O custo total é $C(T) = M/T + q\,c\,u\,T/2$. A derivada é $-M/T^2 + q\,c\,u/2$, que se anula em $T^* = \sqrt{2M/(q\,c\,u)}$. A segunda derivada, $2M/T^3$, é positiva, então é um mínimo.
:::

O modelo e a prova são desta aula, e ignoram que a fusão cresce com o delta. Servem para uma conclusão qualitativa: quem grava quatro vezes mais deve fundir com o dobro da frequência, e não com o quádruplo. A mesma conta reaparece no problema dos arquivos pequenos, em [aula:particao].

## A cópia tem três preços, e só um aparece na fatura
A decisão da aula foi manter duas cópias. O preço visível é a máquina extra. Os outros dois são de correção.

**Atraso.** É o tempo entre a venda ser confirmada e aparecer na cópia. A revisão de Zhang e colegas chama isso de frescor e o põe em uma balança com o **isolamento**, a capacidade de uma carga não piorar a outra. Eles comparam dois casos publicados. O TiDB, com instâncias separadas, perdia de 5% a 10% de desempenho e levava, segundo a revisão, até 1.000 milissegundos para aplicar as mudanças na réplica. O artigo original mostra mais: na base maior, uma parte das mudanças passou de 1 segundo, como conta a aula [aula:htap]. O HyPer, com tudo em uma memória, criava uma foto fresca em microssegundos, mas perdia até 40% de desempenho [@zhang2024, seção 2.2].

**Divergência.** A cópia pode ficar errada sem ficar parada: uma exclusão que não veio, uma conversão que trocou o sinal, uma carga repetida. Só a conferência descobre.

**Significado.** O estado de um pedido muda dentro de uma transação. A cópia pode mostrar o pedido sem os itens se as tabelas chegarem em momentos diferentes.

Quais técnicas levam a mudança de um lado ao outro, e quando vale um sistema híbrido, são os assuntos de [aula:cdc] e [aula:htap].

## Separar também joga fora a folga compartilhada
Há um argumento contra a separação que quase nunca aparece na conversa. Duas máquinas precisam ser compradas para dois picos. Se os picos caem em horas diferentes, uma máquina só daria conta com menos.

A desigualdade é imediata. Para cargas $a_t$ e $b_t$ ao longo do dia, $\max_t (a_t + b_t) \le \max_t a_t + \max_t b_t$. A igualdade só acontece quando os dois picos coincidem.

::: experimento Quanto custa a ociosidade
Os números são inventados, um a cada duas horas, começando à meia-noite. Mude a hora do pico dos relatórios e veja a vantagem de juntar desaparecer.
```python rodar
vendas = [5, 4, 4, 6, 20, 45, 60, 70, 65, 72, 50, 20]
relatorios = [55, 60, 40, 10, 5, 10, 15, 10, 10, 15, 20, 30]


def folga(teto, carga):
    return 100 * (1 - sum(carga) / (teto * len(carga)))


juntas = [v + r for v, r in zip(vendas, relatorios)]
separadas = max(vendas) + max(relatorios)
print(
    f"Dois bancos: {max(vendas)} + {max(relatorios)}"
    f" = {separadas} de capacidade, "
    f"{folga(separadas, juntas):.0f}% ociosa"
)
print(f"Um banco:    {max(juntas)} de capacidade, {folga(max(juntas), juntas):.0f}% ociosa")
hora = juntas.index(max(juntas)) * 2
print(f"Pico conjunto às {hora}h: {relatorios[hora // 2]} vêm dos relatórios")
```
:::

Neste dia, juntar pediria uma capacidade um terço menor. É dinheiro. A separação compra outra coisa, a garantia de que o relatório não invade o horário da venda, e a diferença entre as duas capacidades é o **preço dessa garantia**. Escrito assim, dá para levar à pessoa que paga.

Nuvens que separam armazenamento e processamento oferecem um meio-termo: uma cópia dos dados e vários grupos de máquinas que se ligam e desligam. A disputa por processador e memória some, e a cópia única continua servindo a todos. Resta que o formato no armazenamento é um só, com a troca que o teorema descreve. Esse caminho segue em [aula:lakehouse].

## Um resumo pronto é a menor cópia que existe
Entre rodar no banco principal e manter um banco inteiro à parte, há um degrau: guardar o resultado agregado. O painel que soma 30 dias de vendas a cada consulta relê os mesmos dias fechados.

::: experimento O mesmo painel, com e sem resumo
São 400 mil vendas por dia, e o painel mostra 30 dias, hora a hora. O resumo tem uma linha por hora e é montado uma vez por dia.
```python rodar
def linhas_lidas(vendas_dia, dias, paineis_dia, horas=24):
    direto = paineis_dia * vendas_dia * dias
    montar = vendas_dia
    ler_resumo = paineis_dia * dias * horas
    return direto, montar + ler_resumo


def milhar(n):
    return f"{n:,}".replace(",", ".")


print("painéis   linhas direto   linhas com resumo")
for paineis in (1, 24, 240):
    direto, resumo = linhas_lidas(400_000, 30, paineis)
    print(f"{paineis:>7}{milhar(direto):>16}{milhar(resumo):>20}")
```
:::

Até com um painel por dia o resumo lê menos, porque só o dia novo é processado. A economia cresce com a repetição, e a repetição é a regra: em metade dos clusters do Redshift, 80% das consultas são cópias exatas de consultas anteriores [@vanrenen2024, p. 3695].

O resumo é uma cópia, e herda os três preços: atrasa, pode divergir e muda o significado. A linha dele não representa mais uma venda, e sim uma hora. O que se perde nessa subida é o assunto de [aula:grao]. Quando servir resumo em painel, veja [aula:cachepainel].

# quebre
## O isolamento não acaba quando se compra um segundo banco
Santos acompanhou uma instituição financeira que calculava o resultado gerencial em um banco relacional, em fins de semana, com cerca de 30 horas de processamento. No protótipo com armazenamento por família de colunas e processamento distribuído, o ciclo diário completo levou em média 2 horas e 28 minutos [@santos2019, p. 35].

Um detalhe ensina mais do que o total. Nos dois primeiros dias, uma das etapas demorou 243% e 1.269% a mais do que a média. A causa não foi volume nem código. O usuário do processo tinha sido posto em um grupo de baixa prioridade, e todas as outras tarefas do conjunto de máquinas passavam na frente [@santos2019, p. 35-36]. A disputa que existia entre venda e relatório reapareceu entre relatórios.

Leia o ganho com cuidado. O estudo trocou ao mesmo tempo o banco, a máquina, o grau de paralelismo e a periodicidade: o processo antigo fechava um mês, e o novo, um dia. O número mostra que o ciclo diário ficou viável. Ele não mede quanto disso se deve ao formato por coluna.

## Onde as medições não se generalizam
**Teste de análise não mede convivência.** Ferreira comparou, em seis produtos de nuvem, três voltados à análise e três híbridos, com 24 cenários. Os híbridos tenderam a ter tempo médio menor do que os analíticos [@ferreira2024, p. 98]. A carga era só de consultas analíticas, e a própria tese lista como ameaça ter usado o tempo médio como medida principal, sem captar a concorrência de usuários [@ferreira2024, p. 74]. O resultado não diz o que acontece com as vendas enquanto o relatório roda.

O mesmo trabalho traz um número útil para a decisão de repetir dados na cópia. A tabela única, sem junções, ocupou de 2,8 a 6,6 vezes o espaço do esquema em estrela. Ela acelerou dois dos três híbridos e piorou dois dos três analíticos [@ferreira2024, p. 96-97]. "Desnormalize para analisar" depende do motor.

**Teste padrão não é sua carga.** Além da diferença de gravações já vista, as consultas do TPC-H e do TPC-DS têm durações parecidas entre si, e a carga real tem cauda longa [@vanrenen2024, p. 3697]. Boncz, Neumann e Erling defendem o outro lado: um teste vale por conter desafios técnicos bem escolhidos, mesmo que não imite ninguém. Eles contam 28 deles no TPC-H [@boncz2014]. As duas posições convivem. Use teste padrão para comparar motores e o seu perfil para decidir.

**Os estudos de frota vêm de quem vende.** Os autores do Redshift e do Snowflake trabalham, ou trabalhavam, nas empresas. Eles não puderam ler as consultas dos clientes, no primeiro caso, ou não publicaram os dados, no segundo [@vanrenen2024, p. 3695; @szlang2025, p. 5127]. A população já é de quem escolheu um armazém separado. Esses estudos não dizem quantas empresas viveriam bem com um banco só.

::: limite Uma inconsistência que vale conhecer
O texto do estudo do Redshift diz que as consultas de mais de uma hora são menos de 0,1% e usam cerca de 25% dos recursos. A tabela 3 do mesmo artigo soma perto de 16% do tempo nessa faixa e 25% na faixa anterior, de dez minutos a uma hora [@vanrenen2024, p. 3696-3697]. Por isso esta aula usa a soma da tabela, com o corte em dez minutos. A conclusão qualitativa não muda.
:::

## Cinco decisões erradas que parecem prudentes
| decisão | por que parece boa | o que acontece |
|---|---|---|
| prioridade maior para vendas | a venda passa na frente na fila | não interrompe o relatório que já começou |
| réplica para relatórios, sem limite | tira a leitura do principal | o relatório longo segura versões antigas ou atrasa a réplica |
| mais um índice por relatório | cada relatório melhora | cada venda grava em todos os índices |
| cópia sem conferência | funcionou no primeiro mês | o erro aparece no fechamento, sem data de início |
| dois bancos desde o primeiro dia | "vamos crescer" | a equipe opera uma cópia que ninguém precisava |

A primeira linha costuma surpreender, e o exercício de qualificação faz a conta. A segunda é assunto de [aula:mvcc] e [aula:replica].

## Quando não separar
Separar só compensa se a disputa existir ou se as outras duas razões de Chaudhuri e Dayal, histórico e consolidação, pesarem. Antes de criar a cópia, tente nesta ordem: medir o perfil, limitar o tempo de cada consulta, partir o relatório em pedaços, guardar um resumo pronto. Cada passo tem custo menor e se desfaz em um dia.

Dá para reconhecer a hora de separar por três sinais: a espera das vendas sobe junto com o relatório, o relatório precisa de dados que o banco operacional apaga, ou a mesma pergunta cruza sistemas diferentes.

## O fechamento das cinco da manhã
A lista acima parece técnica. Na prática, cada passo dela tira algo de alguém. O mercado atacadista de flores, as pessoas e os números desta cena são fictícios.

As vendas vão das quatro às sete, com pico às cinco. Zulmira cuida dos pagamentos: às seis, 140 produtores precisam receber o que venderam na véspera, porque às sete já compram adubo e combustível. O relatório de fechamento dela roda às cinco. Edmar coordena o salão. Quando o relatório entra, a tela da venda trava, e o comprador vai para a banca ao lado, que anota em papel. Lígia mantém o banco que os dois usam.

Edmar pediu: "tira esse relatório daqui". Zulmira respondeu: "então avise aos produtores que hoje não tem pagamento". Os dois falavam pelo mercado inteiro, e cada um via no outro um interesse particular.

Lígia levou uma conta, com a fórmula que você já provou. São 50 vendas por segundo, de 4 milissegundos cada, e 20 segundos de relatório a cada dez minutos, inteiros ou em pedaços de meio segundo:

```python rodar
def espera_ms(tarefas):
    uso = sum(taxa * dura for taxa, dura in tarefas)
    segundo = sum(taxa * dura**2 for taxa, dura in tarefas)
    return uso, 1000 * segundo / (2 * (1 - uso))


venda = (50, 0.004)
for nome, tarefas in [
    ("sem relatório", [venda]),
    ("inteiro", [venda, (1 / 600, 20)]),
    ("em 40 pedaços", [venda, (40 / 600, 0.5)]),
]:
    uso, espera = espera_ms(tarefas)
    print(f"{nome:<14} uso {uso:.0%}  espera {espera:6.1f} ms")
```

O trabalho é o mesmo nas duas últimas linhas. A espera média das vendas cai de 435 para 11 milissegundos. É um modelo de fila única, com chegadas ao acaso, e o banco real se sai melhor do que ele. A ordem de grandeza foi suficiente para mudar a conversa: a pergunta deixou de ser "relatório ou venda?".

### Quatro saídas, quatro contas
| Saída | Quem fica melhor | Quem paga |
|---|---|---|
| Fechar às três da manhã | o salão | os produtores que entregam entre três e quatro, pagos com um dia de atraso |
| Uma réplica para o relatório | os dois | R\$ 2.400 por mês, e Lígia, que passa a cuidar de dois bancos |
| Partir em pedaços | o salão, já amanhã | Zulmira: o fechamento sai às 5h50, e não às 5h20 |
| Deixar como está | ninguém | o salão, toda madrugada |

Fizeram a terceira, com um combinado para a segunda. Zulmira ficou com dez minutos para conferir 140 pagamentos, em vez de quarenta. Ela aceitou com uma condição, que era justa: se em algum dia o fechamento não sair até as 5h50, o salão espera, e quem decide isso às 5h45 é ela, por telefone, sem precisar convencer Edmar. Um prazo apertado sem esse direito jogaria todo o risco em uma mesa só.

A réplica voltaria à pauta em noventa dias, com três medidas: a espera no pico, quantas vezes o telefone tocou e quantos pagamentos saíram errados pela pressa. Lígia escreveu também o que a faria recomendar a réplica antes disso: dois telefonemas no mesmo mês. Foi o que aconteceu, em maio, na semana do Dia das Mães. A saída barata tinha comprado tempo, e não resolvido o problema. Isso estava dito desde o começo, e ninguém precisou fingir surpresa.

### Cada área acha que defende a empresa
Aukje Nauta e Karin Sanders ouviram 120 pessoas de produção, planejamento e marketing em 11 indústrias. Cada área acreditava buscar os objetivos importantes para a organização **mais** do que as outras. Quanto maior essa diferença percebida, mais frequentes e sérios eram os conflitos entre áreas. Algumas dessas diferenças eram menores nas empresas que perseguiam ao mesmo tempo custo baixo e bom atendimento [@nauta2001]. Lemos o resumo.

É uma associação medida em indústrias. Não se sabe se a percepção gera a briga ou se a briga gera a percepção. A cena usa a parte que dá para aplicar: Edmar e Zulmira não discordavam sobre o que o mercado precisa. Mostrar a cada um o prazo do outro, às seis e às cinco, fez mais do que explicar o que é um banco analítico.

Há o outro lado. Às vezes os objetivos são diferentes de verdade, e nenhuma conversa os junta. Se o mercado só pudesse salvar um dos dois horários, isso não seria decisão de Lígia nem acordo entre colegas. Alguém com autoridade sobre as duas áreas teria de escolher e assinar.

::: exercicio Proponha sem escolher um lado
Uma rede de clínicas agenda consultas em um banco. Às 8h, hora de mais ligações, a área de qualidade roda um relatório de 90 segundos que a vigilância sanitária exige até as 10h. A recepção quer o relatório fora dali. Escreva a proposta às duas áreas, em até oito linhas.
:::
::: solucao
Uma versão: "As duas precisam do mesmo banco em horas próximas: a recepção entre 8h e 9h, a qualidade até as 10h. Proponho rodar o relatório às 9h15, em pedaços curtos, com término previsto às 9h40. Isso deixa à qualidade 20 minutos para conferir, em vez de duas horas, e esse é o preço. Se às 9h45 não tiver terminado, a qualidade me liga e ele passa na frente. Medimos por 30 dias a espera da agenda e os atrasos. Com dois atrasos, peço à direção o dinheiro de uma cópia separada, e já deixo o valor calculado."

**Correção, de 0 a 5.** Diz o prazo real de cada área (1). Muda hora ou forma do relatório antes de pedir máquina (1). Escreve o que uma das áreas perde (1). Diz o que acontece quando falhar, e quem decide (1). Marca a medida e o ponto em que a solução deixa de servir (1).
:::

**Um degrau acima.** Uma principal registra o perfil das duas cargas e o sinal combinado, para que a próxima área que pedir um relatório às cinco encontre a regra pronta. Uma diretora faz a conta que ficou de fora da reunião: R\$ 2.400 por mês contra as vendas que foram para a banca do lado durante um ano. E pergunta por que essa conta só chegou a ela em maio.

# agora
## Exercícios, do balcão à prova de qualificação
::: exercicio Ler um perfil
O registro abaixo foi inventado para a aula. Cada linha tem o nome, as chamadas por dia, as linhas lidas por chamada, as colunas usadas e as colunas da tabela. Calcule a parte de cada operação nas chamadas e nas linhas lidas. O que você tiraria deste banco primeiro?
:::
::: solucao
```python rodar
registro = [
    ("grava venda", 900_000, 4, 9, 9),
    ("consulta pedido", 80_000, 12, 7, 9),
    ("extrato do cliente", 9_000, 300, 5, 9),
    ("painel por hora", 240, 400_000, 3, 9),
    ("fechamento do mês", 1, 90_000_000, 2, 9),
]
chamadas = sum(r[1] for r in registro)
trabalho = sum(r[1] * r[2] for r in registro)
print("consulta             chamadas  linhas lidas  colunas")
for nome, vezes, linhas, usa, tem in registro:
    print(
        f"{nome:<20}{100 * vezes / chamadas:>8.3f}%"
        f"{100 * vezes * linhas / trabalho:>13.1f}%"
        f"{usa:>6} de {tem}"
    )
```
O painel por hora e o fechamento são 0,02% das chamadas e 96% das linhas lidas. O primeiro a sair é o painel: lê metade das linhas, roda o dia inteiro e disputa com as vendas no pico. O fechamento acontece uma vez, em hora escolhida. Antes de criar uma cópia, um resumo por hora já trocaria 400 mil linhas por algumas dezenas.
:::

::: exercicio Quantas buscas empatam com uma varredura
Uma tabela tem 10 milhões de linhas de 200 bytes, com 10 colunas iguais, em blocos de 8.192 bytes. Um relatório soma uma coluna. As outras operações buscam uma linha inteira. Quantas buscas por relatório fazem os dois formatos lerem o mesmo total de blocos? O empate é um bom critério?
:::
::: solucao
Por linha, varrer lê $10^7 \cdot 200 / 8192 \approx 244.141$ blocos. Por coluna, um décimo: 24.414. A economia é de 219.727 blocos por relatório. Cada busca custa 1 bloco por linha e 10 por coluna, uma perda de 9. O empate está em $219.727 / 9 \approx 24.414$ buscas por relatório.

Como critério, o empate é fraco. Ele soma blocos que têm donos diferentes. A venda tem prazo de milissegundos, e o relatório, de minutos. Dez vezes mais leituras em cada venda pode ser inaceitável mesmo quando o total cai. Compare cada operação com o próprio prazo.
:::

::: exercicio Picar o relatório
Use os números do experimento da fila: 500 vendas por segundo de 1 milissegundo e um relatório de 1 segundo a cada 100 segundos. Em quantos pedaços iguais é preciso dividir o relatório para a espera média ficar em até 1 milissegundo? Suponha que os pedaços cheguem ao acaso.
:::
::: solucao
Com $m$ pedaços, chegam $0{,}01\,m$ por segundo, cada um de $1/m$ segundo. O uso continua em 0,51. A soma $\lambda E[S^2]$ é $500 \cdot 10^{-6} + 0{,}01\,m \cdot (1/m)^2 = 0{,}0005 + 0{,}01/m$.

A espera em segundos é $(0{,}0005 + 0{,}01/m) / 0{,}98$. Para ela ser até $0{,}001$, precisamos de $0{,}01/m \le 0{,}00048$, ou $m \ge 20{,}8$. São 21 pedaços, de uns 48 milissegundos. Se os pedaços vierem em sequência, e não ao acaso, a conta é só uma aproximação.
:::

::: exercicio Fundir o delta
A fusão custa 10 segundos de processador. Chegam 1.000 linhas e 2 consultas por segundo, e cada consulta gasta 1 microssegundo por linha do delta. Ache o intervalo ótimo e o custo. O que acontece com quem funde a cada segundo?
:::
::: solucao
$T^* = \sqrt{2 \cdot 10 / (2 \cdot 10^{-6} \cdot 1000)} = \sqrt{10.000} = 100$ segundos. O custo é $10/100 + 2 \cdot 10^{-6} \cdot 1000 \cdot 100/2 = 0{,}1 + 0{,}1 = 0{,}2$ de um processador. As duas parcelas são iguais no ótimo, o que serve de conferência.

Fundindo a cada segundo, só a fusão pede 10 segundos de trabalho por segundo: precisa de dez processadores. É o erro de quem busca frescor máximo sem olhar o preço.
:::

::: exercicio Nível de qualificação: prioridade resolve?
Duas classes de tarefa chegam ao acaso a um atendente único: vendas, com uso $\rho_1$, e relatórios, com uso $\rho_2$. A venda passa na frente de qualquer relatório que espera, mas não interrompe o que já começou.
1. Mostre que a espera média da venda é $W_1 = R / (1 - \rho_1)$, com $R = \frac{1}{2}\left(\lambda_1 E[S_1^2] + \lambda_2 E[S_2^2]\right)$.
2. Aplique aos números do experimento e compare com a fila sem prioridade.
3. Diga o que muda se a venda puder interromper o relatório.
:::
::: solucao
**1.** A venda que chega espera o que resta da tarefa em andamento, de qualquer classe, e as vendas que já estavam na fila. O resto médio é $R$, pelo argumento dos triângulos somado sobre as duas classes. Os relatórios em espera não contam, porque a venda passa na frente. Pela lei de Little aplicada só às vendas em espera, $E[L_1] = \lambda_1 W_1$. Logo $W_1 = R + \lambda_1 W_1 E[S_1] = R + \rho_1 W_1$, e $W_1 = R/(1-\rho_1)$.

**2.** $R = \frac{1}{2}(0{,}0005 + 0{,}01) = 0{,}00525$ segundo. Com $\rho_1 = 0{,}5$, a espera é $0{,}0105$ segundo, ou 10,5 milissegundos. Sem prioridade era 10,7. A prioridade quase não ajudou.

O motivo está na forma da conta. O dano vem do relatório **em andamento**, que está em $R$, e a prioridade não toca em $R$. Com relatórios que lotassem a máquina, ela teria mais valor, porque o fator deixaria de ser $1/(1-\rho_1-\rho_2)$.

**3.** Se a venda interrompe, ela não vê mais o relatório: vale a fila só de vendas, com 0,5 milissegundo. O preço é guardar e retomar o estado do relatório. Picar a tarefa, como no quarto exercício, é uma interrupção feita à mão.
:::

## Um roteiro de pesquisa que cabe em quatro semanas
**Pergunta.** Em um sistema que você pode observar, quanto da espera das transações se explica pela presença de consultas longas?

**Dado.** A extensão `pg_stat_statements` do PostgreSQL guarda, por comando, o número de chamadas, o tempo total, as linhas e os blocos lidos da memória e do disco [@postgresstat]. Colete a diferença a cada minuto, por duas semanas. Peça autorização: o texto dos comandos pode revelar dado pessoal.

**Método.** Primeiro, monte o perfil da parte `ideia` e ordene por blocos. Depois, compare a espera das transações nos minutos com e sem consulta longa, no mesmo horário e dia da semana. Por fim, intervenha: limite o tempo ou pique uma consulta em dias sorteados.

**Ameaças à validade.** Consulta longa e pico de venda podem ter a mesma causa, como o fim do mês. Só o sorteio dos dias separa as duas coisas. A média por minuto esconde as piores esperas, então guarde também os percentis.

**Resultado que mudaria sua opinião.** Se a espera não se move quando a consulta longa sai, a disputa está em outro lugar, talvez em travas entre as próprias vendas.

# lembrar
## O que está provado, o que foi medido e o que é escolha
- **Provado, dentro do modelo.** Sem cópias, dividir colunas em grupos troca busca por varredura. A espera em uma fila simples cresce com o quadrado da duração das tarefas.
- **Medido, em contextos específicos.** Sistemas operacionais leem mais de 80% do tempo em 12 empresas. Um armazém de nuvem grava em cerca de 40% dos comandos. O ganho do formato por coluna depende do executor.
- **Conjectura.** Leitura, atualização e memória não podem ser ótimas juntas [@athanassoulis2016].
- **Escolha.** Onde fica a linha entre OLTP e OLAP, quanto atraso se aceita e se vale manter uma cópia.

::: debate Um banco ou dois?
**Dois**, dizem Stonebraker e Çetintemel: motores especializados ganham por margem grande demais para um só servir a todos [@stonebraker2005]. O tempo lhes deu parte da razão. O mercado se dividiu em motores diferentes.

**Um**, dizem Krueger e colegas: se 80% da carga operacional é leitura, um banco otimizado para leitura, com uma área de escrita, pode servir às duas, e separar impõe atraso e recorta o que se pode perguntar [@krueger2011, p. 62-63]. Li e colegas atacam o mesmo custo por outro lado: um banco de transações que já guarda os dados frios em formato colunar aberto, para a exportação deixar de ser uma conversão [@li2020].

Cada lado tem razão em uma condição. Onde o prazo da venda é rígido e os relatórios são imprevisíveis, a separação física dá uma garantia que o ajuste fino não dá. Onde a decisão acontece dentro da transação, como prometer uma data de entrega, a cópia atrasada não serve. A revisão de 2024 trata o equilíbrio entre frescor e isolamento como desafio ainda em aberto [@zhang2024].
:::

## Problemas em aberto e como atacá-los
::: aberto Um teste que se pareça com a carga real
Os autores do estudo do Redshift concluem que os testes atuais deixam de fora gravações, repetição, variação no tempo e caudas longas, e publicaram dados de 200 instâncias de cada tipo para quem quiser construir outros [@vanrenen2024].

**Pergunta:** quais propriedades da carga um teste precisa imitar para ordenar os produtos na mesma ordem que a produção? **Método:** variar uma propriedade por vez e ver quando a ordem muda. **Ameaça:** os dados são de um fornecedor e não trazem o texto das consultas. **Mudaria a conclusão:** se a ordem dos produtos ficasse estável, os testes simples seriam suficientes para comparar.
:::
::: aberto Frescor com isolamento na nuvem
A revisão de Zhang e colegas aponta a organização dos dados e o agendamento de recursos entre as cargas como direções de pesquisa [@zhang2024]. **Pergunta:** dado um limite de atraso, qual é a menor perda de vazão das transações? **Dado:** uma carga mista pública, como a que une TPC-C e TPC-H sobre as mesmas tabelas [@cole2011]. **Ameaça:** cargas mistas sintéticas herdam os defeitos dos dois testes de origem.
:::
::: aberto Provar a conjectura das três sobrecargas
Athanassoulis e colegas dizem que a prova pede um modelo teórico das sobrecargas [@athanassoulis2016, p. 462]. O teorema desta aula cobre um caso minúsculo: sem cópias, sem compressão e com duas operações. **Pergunta:** até onde vai a desigualdade quando se permite memória extra $m$? **Resultado que mudaria a conclusão:** uma estrutura com teto constante nos três custos.
:::

## Como continuar estudando
Leia nesta ordem: o panorama de Chaudhuri e Dayal, pelo vocabulário; o estudo de Abadi, Madden e Hachem, pelo método de desligar uma peça por vez; e o do Redshift, para desaprender os testes padrão. Refaça a conta do TPC-C com os números da sua empresa. Ela costuma caber em uma planilha e mudar a conversa.
