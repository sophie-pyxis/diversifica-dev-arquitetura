# ideia
## O teto protege os outros de você, e não você dos outros
A primeira passada mostrou um contador que chega a 100 e derruba a transação. Vale perguntar o que esse contador promete, e a quem. A resposta costuma surpreender quem paga a licença: ele não promete nada a quem o recebe.

::: definicao Teto por transação
Uma **transação** é uma sequência de operações $o_1, \dots, o_m$ que termina inteira ou é desfeita inteira. Cada operação soma um gasto, e o gasto é um vetor: consultas, linhas lidas, gravações, linhas gravadas, processador, memória. Seja $u_i$ o total acumulado depois de $o_i$ e $L$ o vetor de tetos. A transação é **admitida** se, para todo $i$ e todo recurso $r$, vale $u_i[r] \le L[r]$. No primeiro $i$ em que um recurso passa do teto, a plataforma lança uma exceção que o programa não pode tratar, e tudo é desfeito.
:::

A regra e o motivo estão no guia do Apex: a plataforma é dividida entre muitas empresas, e o limite existe para que um código descontrolado não tome para si os recursos de todas [@apexguia68, p. 353]. Repare no detalhe da definição que mais engana. O teto vale para **cada recurso em separado**. Sobrar memória não compra consulta. Uma transação que usou 1% de tudo e 101 consultas morre do mesmo jeito.

Agora o outro lado. O resumo oficial de limites avisa, na primeira página, que os números publicados não são promessa de que o recurso estará disponível até aquele ponto: carga e problemas de desempenho podem impedir que se chegue lá [@limites2026, p. 1]. Dez segundos de processador são o máximo permitido, e não dez segundos garantidos.

## Três jeitos de dividir uma máquina, e o que cada um garante
A diferença entre teto e garantia foi estudada por quem constrói bancos de dados compartilhados. Vivek Narasayya e colegas, da Microsoft Research, partem de uma observação simples: quem aluga um pedaço de um servidor quer saber o que vai **receber**, e um limite máximo não responde a isso. Se todos podem usar até a metade e há quatro na máquina, a metade não existe [@narasayya2013, seção 1].

| Regra | O que diz | O que garante a você | O que garante aos vizinhos |
|---|---|---|---|
| Teto | "você nunca passa de X" | nada | que você não toma tudo |
| Proporção | "você recebe a sua parte do que houver" | depende de quantos estão ativos | o mesmo |
| Reserva | "você sempre pode contar com X" | X, se o fornecedor cumprir | o que sobrar da reserva |

Eles mediram as três situações. Um cliente rodava uma carga de vendas que depende de processador, e outros três foram entrando na mesma máquina. Com metade do processador **reservada**, ele recebeu 49% em média. Só com um **teto** de metade para cada um, recebeu 23%. Sem regra nenhuma, 27%. A vazão caiu cerca de 40% nos dois últimos casos em relação ao primeiro. Com 24 vizinhos, a versão com reserva entregou seis vezes mais trabalho [@narasayya2013, seção 4.3]. É um protótipo medido pelos próprios autores, em uma máquina, com cargas de teste. O sentido do resultado interessa mais do que o tamanho: **o teto sozinho isola mal**.

Isso não quer dizer que a Salesforce funcione mal. O teto por transação é a parte da proteção que você enxerga. O que a plataforma faz por dentro para repartir processador entre empresas não está nos guias que lemos, e a aula não afirma nada sobre isso. A leitura prática é outra: medir o tempo de um processo em uma quarta-feira calma não diz quanto ele vai levar na sexta. O teto você consegue calcular. A demora, só medir.

[aula:sforg] mostra como os dados de muitas empresas moram nas mesmas tabelas. Aqui o assunto é o tempo de máquina.

## A pergunta que o iniciante não faz: de quem é este contador?
O contador é da **transação**. Tudo o que o salvamento desencadeia soma no mesmo lugar: o gatilho que você escreveu, o Flow que a colega desenhou, a gravação que um gatilho faz em outro objeto e que dispara um terceiro. [aula:sfflow] trata da ordem em que essas peças rodam. O guia põe os Flows na mesma sequência de salvamento, antes da confirmação [@apexguia68, p. 281], e o registro de execução informa quantas consultas cada um gastou [@apexguia68, p. 697]. Para o contador, a ordem não importa. A soma, sim.

Há uma exceção importante, e ela tem consequência de contrato. Pacotes **certificados**, vendidos na loja da Salesforce depois de uma revisão de segurança, recebem a maior parte dos contadores só para eles: 100 consultas do pacote, além das 100 do seu código. O total entre todos os pacotes é limitado a onze vezes o teto de um, ou 1.100 consultas [@apexguia68, p. 356]. Pacote não certificado gasta do seu.

| Contador | Quem divide |
|---|---|
| Consultas, gravações, linhas gravadas | o seu código e os Flows; pacote certificado tem o dele |
| Memória, processador, duração total | **todos**, inclusive os pacotes certificados [@apexguia68, p. 357] |
| Execuções assíncronas por dia | a organização inteira |

A segunda linha derruba uma crença comum em reunião de compra: "o pacote é certificado, então não pesa no nosso limite". Pesa em memória e em processador, que são justamente os tetos que sobram depois de você corrigir as consultas.

## Agrupar não apaga o trabalho; muda o contador em que ele aparece
"Trabalhar por lote" soa como economia. Em parte é. Mas convém separar o que some do que se desloca.

::: definicao Forma agrupada de uma consulta
Seja $q(k)$ uma consulta que recebe uma chave e devolve linhas. A sua **forma agrupada** $q_b(K)$ recebe um conjunto de chaves e devolve pares $(k, \text{linha})$, um para cada linha de $q(k)$, com $k \in K$. A chave volta junto com a resposta, para que cada pedido encontre a sua. Chave sem resposta também precisa voltar, marcada como vazia.
:::

A definição segue a tese de Ravindra Guravannavar, defendida em 2009 no Instituto Indiano de Tecnologia de Bombaim, que estudou como transformar automaticamente um programa que consulta uma vez por linha em outro que consulta uma vez só [@guravannavar2009, p. 78]. As duas exigências do fim parecem detalhe de matemático e são a origem de dois defeitos reais. Quem esquece de trazer a chave não consegue devolver a resposta ao pedido certo. Quem esquece da chave vazia descobre, no cliente sem cadastro, que o dicionário não tem aquela entrada.

Compare agora os dois programas da primeira passada, com 200 pedidos de 150 clientes:

| Recurso | Uma por pedido | Uma por lote |
|---|---|---|
| Consultas | 200 | 1 |
| Linhas lidas | 200 | 150 |
| Memória ocupada ao mesmo tempo | 1 cliente | 150 clientes |
| Processador do seu código | procura nenhuma | montar o conjunto e o dicionário |

As viagens somem de verdade. As linhas caem só pela repetição que o conjunto tirou. A memória **sobe**. O guia faz a mesma troca aparecer em outro formato: ler em blocos dentro de um laço reduz o risco de estourar a memória e pode gastar mais processador, com mais gravações [@apexguia68, p. 178]. Nenhuma forma ganha em todos os contadores. Agrupar é a escolha certa quando o teto mais apertado é o de viagens, o que é quase sempre verdade em um gatilho.

## O defeito tem três nomes em três comunidades
Quem trabalha com Salesforce fala em **bulkificar**. Quem usa bibliotecas que escondem o banco atrás de objetos fala em problema **N+1**: uma consulta para trazer a lista e mais uma para cada item. A pesquisa de Tse-Hsun Chen e colegas chama de **processamento um a um** e o trata como caso de um padrão mais geral, o de fazer muitas viagens com pouca carga em cada uma [@chen2014, seção 2.2].

São o mesmo erro com consequências diferentes, e a diferença é instrutiva. Em um sistema comum, o programa um a um fica **lento**, e a lentidão é negociável: alguém reclama, alguém adia. Na Salesforce ele **para**, no registro 101, sem gravar nenhum. O teto transforma um problema de desempenho em um problema de correção. Isso é desagradável na véspera do plantio. É também o motivo de esse defeito ser encontrado: em outros sistemas ele pode passar anos cobrando a sua taxa sem que ninguém o veja.

# imagine
## O que o arquivo do subsolo acerta, e as três coisas que ele esconde
A comparação da primeira passada acerta no essencial: o que se conta é a descida, e uma lista comprida vale uma descida. Ela falha em três pontos, e cada um corresponde a um erro que aparece depois que a pessoa aprende a agrupar.

**A caixa pesa.** No arquivo da história, trazer cento e cinquenta caixas de uma vez parece de graça. Na plataforma, as caixas ficam empilhadas no balcão enquanto você trabalha: é a memória, com teto de 10 MB no modo síncrono da versão 68.0 [@apexguia68, p. 354]. E há um segundo limite, o de caixas retiradas no total: 50.000 linhas por transação.

**Você não está só naquela visita.** Na história, cada pessoa tem as suas descidas. No sistema real, quem entra junto com você, no mesmo salvamento, divide as mesmas. Se a colega já gastou 83, restam 17, e ninguém avisou.

**Algumas caixas mudam enquanto você lê.** Quem pede a lista inteira de manhã trabalha com uma fotografia. Se o seu próprio trabalho altera o que está nas caixas, ou se outra pessoa mexe nelas, a fotografia envelhece. A seção que divide um laço em três volta a isso com um caso em que a versão agrupada promete quinze mudas quando havia dez.

# preveja
## A intuição espera uma rampa, e recebe um degrau
Quase tudo o que aprendemos sobre carga vem em rampa: com o dobro de gente, a fila demora o dobro. Quem testa com 10 pedidos e mede meio segundo prevê cinco segundos com 100. O teto não funciona assim. O programa da primeira passada se comporta de modo idêntico com 1, com 50 e com 100. Com 101, entrega zero. Nenhuma medida feita com 100 avisa sobre o 101, a não ser que se meça a coisa certa: o **contador**, e não o tempo.

A pesquisa em outros sistemas encontrou o mesmo ponto cego. Junwen Yang e colegas estudaram 12 aplicações abertas escritas em Rails, com cerca de 200 problemas de desempenho reais. Eles observam que defeitos ligados a dados são difíceis de ver em testes internos, porque dependem de um volume que só existe depois que o sistema está em uso [@yang2018, seção 1]. Chen e colegas chegaram a um achado que consola: nos sistemas que mediram, uma base de tamanho **médio** já apontava os mesmos problemas graves que uma base grande, na mesma ordem de importância, com poucas trocas [@chen2014, seção 4].

Juntando os dois com o tamanho do grupo na Salesforce, a aula tira uma regra. Não é preciso um milhão de registros para achar este defeito. É preciso **um grupo cheio**: 200. Para achar o que acontece entre grupos, 201 ou mais.

## O mesmo gatilho passa por uma porta e morre em outra
Eis um caso que derruba até quem conhece os números. O gatilho faz uma consulta por registro. Ele recebe os mesmos pedidos por quatro caminhos.

```python rodar
CAMINHOS = [
    ("um pedido salvo na tela", 1, 100, False),
    ("450 em um comando Apex", 450, 100, False),
    ("200 pela API REST", 200, 100, False),
    ("450 pela Bulk API", 450, 200, True),
]


def destino(registros, teto, zera, por_registro):
    gasto = 0
    for inicio in range(0, registros, 200):
        grupo = min(200, registros - inicio)
        gasto = 0 if zera else gasto
        gasto += por_registro * grupo
        if gasto > teto:
            return f"para na consulta {teto + 1}"
    return "passa"


for nome, registros, teto, zera in CAMINHOS:
    uma = destino(registros, teto, zera, 1)
    duas = destino(registros, teto, zera, 2)
    print(f"{nome}\n   1 por registro: {uma}")
    print(f"   2 por registro: {duas}")
```

O terceiro e o quarto caminhos discordam, e o motivo está em duas frases separadas do guia. A primeira diz que, na carga pela Bulk API, os contadores **recomeçam** a cada grupo de 200 registros [@apexguia68, p. 271]. A segunda diz que, nessa carga, vale o **maior** entre o teto síncrono e o assíncrono [@apexguia68, p. 354]. Para consultas, o maior é 200. Um grupo de 200 com uma consulta por registro gasta exatamente 200 e passa, sem folga nenhuma.

O resultado é uma armadilha com data marcada. A equipe carrega o histórico pela Bulk API, vê tudo verde e conclui que o gatilho aguenta volume. Meses depois alguém liga uma integração que manda 200 por vez pela API REST, e a consulta 101 aparece. Ou alguém soma uma segunda consulta por registro, e a carga noturna, que sempre funcionou, para.

::: limite O que esta imitação supõe
O programa conta consultas e nada mais. Ele supõe um gatilho sozinho no objeto, grupos cheios e as regras da versão 68.0, lidas em 30/12/2026. Os outros tetos continuam valendo. Não testamos em uma organização de verdade: a conclusão vem da leitura das duas regras juntas, e o jeito de confirmar é um teste na sua organização de ensaio.
:::

A lição de método serve para qualquer limite. "Funciona com volume?" não tem resposta. "Funciona com 200 registros, por este caminho, com estas automações ligadas?" tem.

# rodar
## Um banco de verdade contando as viagens
Até aqui o contador foi uma variável somada à mão. O programa abaixo usa um banco de dados real, o SQLite, que vem com o Python, e pede a ele que avise a cada comando recebido. A lista tem 200 pedidos de 40 clientes, com dois casos chatos no fim: um pedido sem cliente e um pedido com um cliente que não existe.

```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")
banco.execute("create table cliente (id primary key, regiao)")
regioes = [(i, "Norte" if i % 2 else "Sul") for i in range(40)]
banco.executemany("insert into cliente values (?, ?)", regioes)
contador = []
banco.set_trace_callback(contador.append)

pedidos = [(n, n % 40) for n in range(198)]
pedidos += [(198, None), (199, 777)]


def um_por_um(pedidos):
    saida = {}
    for pedido, cliente in pedidos:
        sql = "select regiao from cliente where id = ?"
        linha = banco.execute(sql, (cliente,)).fetchone()
        saida[pedido] = linha[0] if linha else None
    return saida


def por_lote(pedidos):
    ids = sorted({c for _, c in pedidos if c is not None})
    marcas = ",".join("?" * len(ids))
    sql = f"select id, regiao from cliente where id in ({marcas})"
    regiao = dict(banco.execute(sql, ids))
    return {pedido: regiao.get(c) for pedido, c in pedidos}


respostas = []
for forma in (um_por_um, por_lote):
    contador.clear()
    respostas.append(forma(pedidos))
    print(forma.__name__, "| consultas:", len(contador))
print("mesma resposta:", respostas[0] == respostas[1])
print("sem cliente:", respostas[1][198])
print("sem cadastro:", respostas[1][199])
```

São 200 consultas contra 1, com a mesma resposta. Os dois casos chatos explicam a forma do segundo programa. O pedido sem cliente fica fora do conjunto, porque uma chave vazia na lista só gastaria espaço. O cliente inexistente não volta do banco, e `get` devolve `None` em vez de quebrar. Com colchetes no lugar de `get`, a versão agrupada falharia em um pedido em que a versão lenta funcionava. **Corrigir o desempenho e mudar o comportamento sem perceber** é o risco de toda reescrita, e a linha que compara as duas respostas é o teste mais barato contra ele.

O SQLite mora no mesmo processo que o programa. Aqui a viagem quase não custa nada, e por isso o programa mostra a contagem, e não o tempo. O que ele não reproduz é a rede, a permissão de cada pessoa e a fila do banco compartilhado.

## A partir de quantos registros compensa agrupar
Fora de um lugar com teto, a pergunta é de custo. Seja $r$ o tempo de uma viagem até o banco, $q$ o trabalho do banco por chave e $s$ o trabalho extra de montar o lote e desfazê-lo. Para $n$ chaves:

$$ T_{\text{um a um}}(n) = n\,(r + q) \qquad\qquad T_{\text{lote}}(n) = r + s + n\,q $$

As duas se igualam em

$$ n^{*} = 1 + \frac{s}{r} $$

Leia a fração. Se montar o lote custa o mesmo que uma viagem, compensa a partir de dois registros. Se o banco está ao lado e a viagem é quase de graça, $n^{*}$ cresce, e o um a um pode ganhar em listas pequenas. O modelo é da aula e supõe que o banco faz o mesmo trabalho por chave nos dois casos.

Os experimentos mostram os dois regimes. Guravannavar reescreveu um programa que inseria formulários um a um. Com 100 mil repetições, o tempo caiu de 77 para 18 segundos. Com dez, a versão agrupada foi um pouco **mais lenta**, por causa do trabalho de montar as tabelas de apoio, e a vantagem só aparecia a partir de cerca de mil [@guravannavar2009, p. 117]. Eram programas reais adaptados, com dados sintéticos, em um computador de 2009. O número mil não se transporta para lugar nenhum; a existência do cruzamento, sim.

Cinco anos depois, ele e colegas compararam duas saídas: agrupar as consultas ou disparar todas sem esperar uma pela outra. Com 40 mil repetições, agrupar reduziu o tempo total em cerca de 75%, e disparar em paralelo, com 12 linhas de execução, em cerca de 50% [@ramachandra2014, seção 6.3]. O agrupamento cobra um preço que a média esconde: a **primeira** resposta só sai quando o lote inteiro termina. Para quem olha uma tela esperando a primeira linha, o paralelo pode parecer mais rápido, mesmo demorando mais no total.

Dentro de um gatilho essa segunda saída não existe, porque ele não devolve nada antes do fim. Na borda do sistema ela existe, e a escolha volta em [aula:sfapis].

::: exemplo Quanto vale na prática, em um caso medido
Yang e colegas corrigiram uma página que fazia 51 consultas para listar 50 itens. Trocada por uma busca agrupada, a página inteira passou de 1,10 para 0,34 segundo [@yang2018, seção 5.1]. Já no exemplo pequeno de Chen, com 300 empresas, a correção do um a um rendeu 17% [@chen2014, seção 2.2]. O ganho depende de quanto do tempo total era viagem.
:::

# linhas
## Quando é seguro dividir o laço em três
A receita diz "junte as chaves, consulte uma vez, distribua". Por que ela dá a mesma resposta? Nem sempre dá. Vale escrever a condição, porque é ela que separa uma reescrita correta de um defeito novo.

O laço original faz, para cada pedido $p$ do grupo, três coisas: prepara a chave ($A_p$), consulta ($x_p = q(k_p)$) e usa a resposta ($B_p$). A versão agrupada faz todos os $A$, depois uma consulta com todas as chaves, depois todos os $B$.

::: teorema Divisão do laço
Suponha que:
1. nenhuma preparação $A_p$ usa algo produzido por $B_{p'}$ ou por $x_{p'}$ de um pedido anterior;
2. nada do que o laço grava altera as linhas que $q$ lê;
3. o que cada $B_p$ precisa de $A_p$ fica guardado por pedido, e os $B$ rodam na ordem original.

Então a versão agrupada termina com o mesmo resultado que a original.
:::
::: demonstracao
A execução original é $A_1\,q_1\,B_1\,A_2\,q_2\,B_2 \cdots A_n\,q_n\,B_n$. Queremos chegar a $A_1 \cdots A_n\, q_1 \cdots q_n\, B_1 \cdots B_n$ trocando vizinhos de lugar sem mudar o resultado.

Pela hipótese 1, $A_i$ não lê nada escrito por $B_j$ ou por $q_j$ com $j < i$. Pela hipótese 3, o que $A_i$ escreve fica em um espaço próprio de $i$, e assim não apaga o que $B_j$ ainda vai ler. Logo $A_i$ pode passar para a frente de $q_j$ e de $B_j$, um por vez. Depois dessas trocas, a sequência é $A_1 \cdots A_n\,q_1 B_1\,q_2 B_2 \cdots q_n B_n$.

Pela hipótese 2, $B_j$ não altera as linhas que $q_i$ lê, e portanto $q_i$ devolve o mesmo valor antes ou depois de $B_j$. Cada $q_i$ passa para a frente dos $B_j$ com $j < i$. Agora as consultas estão juntas e todas leem o mesmo estado do banco. Pela definição da forma agrupada, $q_b(\{k_1, \dots, k_n\})$ contém exatamente os pares $(k_i, q(k_i))$. Procurar $k_i$ nesse conjunto dá $x_i$. Os $B$ não trocaram de ordem entre si. O resultado final é o mesmo.
:::

A tese de Guravannavar traz a versão geral, com regras para laços aninhados, condições e reordenação de comandos, e a prova de cada uma. A condição decisiva é a mesma: não pode existir um valor que nasce em uma volta e é consumido em uma volta seguinte, antes do ponto do corte [@guravannavar2009, p. 91-92]. A demonstração acima é da aula, para o caso de um gatilho.

## O contraexemplo que promete quinze mudas de dez
Quebre a hipótese 2 e o lote erra em silêncio. O viveiro tem 10 mudas de ipê. No mesmo arquivo chegam três pedidos, de 6, 6 e 3. O gatilho consulta o saldo, aceita ou recusa, e baixa o estoque.

```python rodar
ESTOQUE = {"ipê": 10}
pedidos = [("P1", "ipê", 6), ("P2", "ipê", 6), ("P3", "ipê", 3)]


def um_por_um(pedidos):
    banco, aceitos = dict(ESTOQUE), []
    for pedido, muda, quantas in pedidos:
        if banco[muda] >= quantas:
            banco[muda] -= quantas
            aceitos.append(pedido)
    return aceitos, banco["ipê"]


def lote_ingenuo(pedidos):
    banco = dict(ESTOQUE)
    foto = {muda: banco[muda] for _, muda, _ in pedidos}
    aceitos = [p for p in pedidos if foto[p[1]] >= p[2]]
    for _, muda, quantas in aceitos:
        banco[muda] -= quantas
    return [p[0] for p in aceitos], banco["ipê"]


def lote_com_saldo(pedidos):
    banco = dict(ESTOQUE)
    saldo, aceitos = {m: banco[m] for _, m, _ in pedidos}, []
    for pedido, muda, quantas in pedidos:
        if saldo[muda] >= quantas:
            saldo[muda] -= quantas
            aceitos.append(pedido)
    banco.update(saldo)
    return aceitos, banco["ipê"]


for forma in (um_por_um, lote_ingenuo, lote_com_saldo):
    aceitos, sobra = forma(pedidos)
    print(f"{forma.__name__:15} aceita {aceitos}, sobram {sobra}")
```

A versão um a um recusa o segundo pedido, porque lê o saldo que o primeiro deixou. O lote ingênuo tira uma fotografia, compara os três com o saldo de 10 e aceita os três. O estoque termina em menos cinco. Nenhuma exceção, nenhum teto estourado: a reescrita feita para caber no limite passou a prometer mudas que não existem.

```svg alt="À esquerda, os três pedidos veem saldo 10 e são aceitos; à direita, o segundo vê 4 e é recusado, e o terceiro vê 4 e é aceito" legenda="Leia de cima para baixo. À esquerda, todos olham a mesma foto antiga. À direita, cada pedido vê o que o anterior deixou."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="16" y="26" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Dez mudas, três pedidos no mesmo lote</text><text x="100" y="54" fill="#fb8b8b" font-size="15" text-anchor="middle">Fotografia</text><text x="300" y="54" fill="#34d399" font-size="15" text-anchor="middle">Saldo na memória</text><path d="M200 42V226" stroke="#a9b7c6"/><rect x="16" y="68" width="168" height="32" rx="3" fill="#17202c" stroke="#fb8b8b"/><text x="26" y="89" fill="#e6edf3" font-size="15" text-anchor="start">pede 6</text><text x="174" y="89" fill="#fb8b8b" font-size="15" text-anchor="end">vê 10 ✓</text><rect x="216" y="68" width="168" height="32" rx="3" fill="#17202c" stroke="#34d399"/><text x="226" y="89" fill="#e6edf3" font-size="15" text-anchor="start">pede 6</text><text x="374" y="89" fill="#34d399" font-size="15" text-anchor="end">vê 10 ✓</text><rect x="16" y="110" width="168" height="32" rx="3" fill="#17202c" stroke="#fb8b8b"/><text x="26" y="131" fill="#e6edf3" font-size="15" text-anchor="start">pede 6</text><text x="174" y="131" fill="#fb8b8b" font-size="15" text-anchor="end">vê 10 ✓</text><rect x="216" y="110" width="168" height="32" rx="3" fill="#17202c" stroke="#a9b7c6"/><text x="226" y="131" fill="#e6edf3" font-size="15" text-anchor="start">pede 6</text><text x="374" y="131" fill="#a9b7c6" font-size="15" text-anchor="end">vê 4 ✗</text><rect x="16" y="152" width="168" height="32" rx="3" fill="#17202c" stroke="#fb8b8b"/><text x="26" y="173" fill="#e6edf3" font-size="15" text-anchor="start">pede 3</text><text x="174" y="173" fill="#fb8b8b" font-size="15" text-anchor="end">vê 10 ✓</text><rect x="216" y="152" width="168" height="32" rx="3" fill="#17202c" stroke="#34d399"/><text x="226" y="173" fill="#e6edf3" font-size="15" text-anchor="start">pede 3</text><text x="374" y="173" fill="#34d399" font-size="15" text-anchor="end">vê 4 ✓</text><text x="100" y="218" fill="#fb8b8b" font-size="15" text-anchor="middle">prometeu 15 de 10</text><text x="300" y="218" fill="#34d399" font-size="15" text-anchor="middle">prometeu 9 de 10</text></svg>
```

A terceira versão conserta sem voltar às viagens. Ela consulta uma vez e **leva o saldo na memória** de um pedido para o outro. O valor que atravessava as voltas do laço pelo banco passa a atravessar por uma variável. Para achar esse caso em uma revisão, faça uma pergunta ao código: *alguma linha deste laço lê o que uma volta anterior gravou?* Estoque, numeração em sequência, limite de crédito e "é o primeiro pedido deste cliente?" costumam responder que sim.

### E se a volta anterior for de outra pessoa
O saldo em memória resolve a disputa **dentro** do grupo. Entre dois salvamentos ao mesmo tempo, cada um tem a sua fotografia. A plataforma oferece uma consulta que trava as linhas lidas até o fim da transação, com a expressão `FOR UPDATE`; quem chega depois espera até 10 segundos e, se a trava não sair, recebe um erro [@apexguia68, p. 171]. O preço é a fila: um lote que trava 200 saldos segura todos os que vendem aquelas mudas. Travar sempre na mesma ordem evita que dois lotes fiquem um esperando o outro, e o próprio motor já ordena por identificador quando edita vários registros do mesmo tipo [@apexguia68, p. 172].

## Qual teto acaba primeiro
Depois de agrupar, a pergunta muda. Não é mais "quantas consultas por pedido?", e sim "quantos pedidos cabem em **uma** transação?". Um comando Apex que salva $N$ registros chama o gatilho $\lceil N/200 \rceil$ vezes, e os grupos dividem os contadores. Se cada grupo gasta $a$ consultas e $d$ gravações, se cada pedido gera $e$ linhas a mais e $c$ milissegundos de processador, então:

$$ N_{\max} = \min\left( 200\left\lfloor \frac{100}{a} \right\rfloor,\; 200\left\lfloor \frac{149}{d} \right\rfloor,\; \left\lfloor \frac{10{.}000}{1+e} \right\rfloor,\; \left\lfloor \frac{10{.}000}{c} \right\rfloor \right) $$

O 149 desconta a gravação que começou tudo. A conta trata cada recurso como uma corrente própria e devolve a que arrebenta antes.

```python rodar
def maximo(consultas, gravacoes, linhas_extras, ms):
    tetos = {
        "consultas": 200 * (100 // consultas),
        "gravações": 200 * (149 // gravacoes),
        "linhas gravadas": 10_000 // (1 + linhas_extras),
        "processador": 10_000 // ms,
    }
    nome = min(tetos, key=tetos.get)
    return tetos[nome], nome


casos = {
    "uma ficha por pedido": (1, 1, 1, 1),
    "seis consultas por grupo": (6, 1, 1, 1),
    "três fichas por pedido": (1, 3, 3, 1),
    "regra cara, 5 ms por pedido": (1, 1, 1, 5),
}
for nome, gasto in casos.items():
    pedidos, culpado = maximo(*gasto)
    print(f"{nome:28} {pedidos:>5} pedidos, para em {culpado}")
```

```svg alt="Barras com quantos pedidos cada teto permite: consultas 20.000, gravações 29.800, linhas gravadas 5.000 e processador 10.000" legenda="Cada barra diz quantos pedidos caberiam se aquele fosse o único teto. A mais curta, das linhas gravadas, é a que vale. Caso com uma consulta e uma gravação por grupo, uma ficha e 1 ms por pedido."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="16" y="26" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">O menor número decide</text><text x="16" y="61" fill="#a9b7c6" font-size="15" text-anchor="start">Consultas</text><rect x="144" y="44" width="128" height="24" rx="3" fill="#6aaeff" stroke="none"/><text x="280" y="61" fill="#e6edf3" font-size="15" text-anchor="start">20.000</text><text x="16" y="99" fill="#a9b7c6" font-size="15" text-anchor="start">Gravações</text><rect x="144" y="82" width="190" height="24" rx="3" fill="#6aaeff" stroke="none"/><text x="326" y="99" fill="#0f1419" font-size="15" text-anchor="end">29.800</text><text x="16" y="137" fill="#a9b7c6" font-size="15" text-anchor="start">Linhas gravadas</text><rect x="144" y="120" width="32" height="24" rx="3" fill="#fb8b8b" stroke="none"/><text x="184" y="137" fill="#e6edf3" font-size="15" text-anchor="start">5.000</text><text x="16" y="175" fill="#a9b7c6" font-size="15" text-anchor="start">Processador</text><rect x="144" y="158" width="64" height="24" rx="3" fill="#6aaeff" stroke="none"/><text x="216" y="175" fill="#e6edf3" font-size="15" text-anchor="start">10.000</text><text x="16" y="218" fill="#fb8b8b" font-size="15" text-anchor="start">Só a barra mais curta responde a melhorias.</text></svg>
```

O gatilho bem escrito da primeira linha aceita 5.000 pedidos por transação, e o que o para são as **linhas gravadas**. Trocar três consultas por uma não mudaria nada ali. Na segunda linha, o corte está nas consultas, e uma automação a menos por grupo rende centenas de pedidos. É a lógica de [aula:restricao]: só o ponto mais apertado responde a melhorias. Quem corrige o contador que já estava folgado trabalha de verdade e não ganha nada.

O modelo supõe que os gastos somam em linha reta e deixa a memória de fora, porque ela depende do tamanho de cada registro. O custo $c$ precisa ser medido na sua organização, com os métodos da classe `Limits`, que devolvem o gasto até aquele ponto e o teto [@apexguia68, p. 356].

## O contador zera, a memória do programa não
Uma defesa comum contra gatilho que se chama em círculo é uma bandeira: uma variável estática que diz "já rodei". Ela parece inofensiva. O guia registra um detalhe que a torna perigosa: quando um comando dispara o gatilho várias vezes, em grupos, **as variáveis estáticas continuam as mesmas entre os grupos** [@apexguia68, p. 70]. Na Bulk API acontece o mesmo, até quando os contadores recomeçam [@apexguia68, p. 71].

```python rodar
def salvar(pedidos, gatilho):
    memoria = {"ja_rodou": False, "vistos": set()}
    feitos = []
    for inicio in range(0, len(pedidos), 200):
        gatilho(pedidos[inicio : inicio + 200], memoria, feitos)
    return len(feitos)


def com_bandeira(grupo, memoria, feitos):
    if memoria["ja_rodou"]:
        return
    memoria["ja_rodou"] = True
    feitos.extend(grupo)


def com_conjunto(grupo, memoria, feitos):
    novos = [p for p in grupo if p not in memoria["vistos"]]
    memoria["vistos"].update(novos)
    feitos.extend(novos)


for quantidade in (1, 200, 450):
    pedidos = list(range(quantidade))
    a = salvar(pedidos, com_bandeira)
    b = salvar(pedidos, com_conjunto)
    print(f"{quantidade} pedidos: bandeira {a}, conjunto {b}")
```

Com 1 e com 200 pedidos, a bandeira funciona. Com 450, os 250 dos grupos seguintes encontram "já rodei" e passam sem ficha de separação. Ninguém recebe erro. O conserto troca a pergunta "este gatilho já rodou?" por "**este registro** já foi tratado?", guardando identificadores em um conjunto.

É a segunda vez que o caso de 200 passa e o de 201 falha. Um teste com o grupo cheio acha a consulta no laço. Só um teste com **mais de um grupo** acha a bandeira.

### As tentativas que você não pediu
Há mais um caminho para o gatilho rodar outra vez. Quando a gravação aceita sucesso parcial e alguns registros falham, o motor separa os que deram erro e tenta de novo com os restantes, até três vezes. A cada tentativa os contadores voltam ao começo, e os gatilhos disparam de novo sobre os que sobraram [@apexguia68, p. 168]. O banco fica com o resultado da tentativa que vale. O que saiu do banco não volta: um aviso já entregue a outro sistema continuaria entregue. Por isso o efeito externo deve sair depois da confirmação, assunto de [aula:outbox].

## A consulta única também precisa de um caminho até as linhas
Trocar 200 consultas por uma não serve se a única precisar varrer a tabela inteira. Em objetos grandes, a consulta de um gatilho tem de ser **seletiva**: filtrar por um campo com índice e sobrar com uma parte pequena das linhas. Como boa prática, o guia usa menos de 10% do total. Têm índice de fábrica os identificadores, o nome, o dono, os campos que apontam para outro registro, as datas de criação e de alteração e os campos marcados como chave externa ou únicos [@apexguia68, p. 178-179].

O filtro do padrão "junte os identificadores e procure com `IN`" cai no melhor caso: identificador tem índice, e 200 chaves são poucas. A armadilha aparece no contrário, quando alguém "agrupa" trocando o `IN` por um filtro frouxo, do tipo "todos os pedidos abertos". Uma consulta só, dentro do teto de consultas, e 50 mil linhas na conta. Filtros de negação, como "diferente de", em geral não usam o índice [@apexguia68, p. 179]. [aula:indice] explica por quê.

# quebre
## Na terça-feira, o frete foi o último a entrar
O Umbuzeiro já tinha reescrito o gatilho da região. Em uma terça, Iara, contratada havia dois meses, publicou o cálculo de frete. Na quarta, o primeiro arquivo grande do plantio parou na consulta 101. Às 9h12 a mensagem no canal dizia: "o frete derrubou os pedidos". Iara voltou atrás na publicação, o arquivo entrou, e para todo mundo a investigação acabou ali.

Ela pediu quinze minutos e o registro de execução de um grupo de 200. O que estava escrito nele:

| Automação | De quem é | Consultas no grupo |
|---|---|---|
| Região do caminhão | Breno, da casa | 38 |
| Comissão do vendedor | Rute, da consultoria | 45 |
| Frete por município | Iara, da casa | 22 |
| **Total** | | **105** |

Nenhuma das três consulta por pedido. A de Breno faz uma por município presente no grupo, a de Rute uma por vendedor e faixa. São reescritas pela metade, e com grupos pequenos não apareciam. Todas foram aceitas em teste. Quem causou a falha?

### Uma conta para a culpa
A resposta do canal foi "quem chegou por último". Existe um jeito de examinar essa regra. Lloyd Shapley e Martin Shubik propuseram em 1954 um índice para medir o poder em comitês: imagine todas as ordens em que as pessoas poderiam votar e conte em quantas delas cada uma dá o voto que faz a proposta passar [@shapley1954]. Troque "proposta passa" por "teto estoura" e o índice mede em quantas ordens de chegada cada automação seria a última gota.

```python rodar
from itertools import permutations

TETO = 100


def quem_estoura(gastos):
    vezes = dict.fromkeys(gastos, 0)
    ordens = list(permutations(gastos))
    for ordem in ordens:
        soma = 0
        for nome in ordem:
            soma += gastos[nome]
            if soma > TETO:
                vezes[nome] += 1
                break
    return {n: f"{v} de {len(ordens)}" for n, v in vezes.items()}


tres = {"região": 38, "comissão": 45, "frete": 22}
print("total", sum(tres.values()), quem_estoura(tres))
quatro = tres | {"brinde": 4}
print("total", sum(quatro.values()), quem_estoura(quatro))
for nome, gasto in tres.items():
    outros = sum(tres.values()) - gasto
    print(f"{nome}: caberia gastando até {TETO - outros}")
```

```svg alt="Três barras empilhadas com 38, 45 e 22 consultas em ordens diferentes; nas três, só o último pedaço cruza a linha do teto de 100" legenda="Cada barra é uma ordem de publicação. Olhe qual pedaço cruza a linha tracejada: muda a ordem, muda o acusado, e o total continua 105."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="16" y="26" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">O mesmo total, três últimas gotas</text><rect x="16" y="62" width="123" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="78" y="82" fill="#0f1419" font-size="15" text-anchor="middle">região 38</text><rect x="141" y="62" width="146" height="30" rx="3" fill="#c084fc" stroke="none"/><text x="215" y="82" fill="#0f1419" font-size="15" text-anchor="middle">comissão 45</text><rect x="290" y="62" width="71" height="30" rx="3" fill="#facc15" stroke="none"/><text x="325" y="82" fill="#0f1419" font-size="15" text-anchor="middle">22</text><rect x="16" y="124" width="123" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="78" y="144" fill="#0f1419" font-size="15" text-anchor="middle">região 38</text><rect x="141" y="124" width="71" height="30" rx="3" fill="#facc15" stroke="none"/><text x="177" y="144" fill="#0f1419" font-size="15" text-anchor="middle">22</text><rect x="214" y="124" width="146" height="30" rx="3" fill="#c084fc" stroke="none"/><text x="287" y="144" fill="#0f1419" font-size="15" text-anchor="middle">comissão 45</text><rect x="16" y="186" width="146" height="30" rx="3" fill="#c084fc" stroke="none"/><text x="89" y="206" fill="#0f1419" font-size="15" text-anchor="middle">comissão 45</text><rect x="164" y="186" width="71" height="30" rx="3" fill="#facc15" stroke="none"/><text x="200" y="206" fill="#0f1419" font-size="15" text-anchor="middle">22</text><rect x="237" y="186" width="123" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="299" y="206" fill="#0f1419" font-size="15" text-anchor="middle">região 38</text><path d="M346 46V226" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><text x="340" y="50" fill="#fb8b8b" font-size="15" text-anchor="end">teto 100</text><text x="16" y="112" fill="#a9b7c6" font-size="15" text-anchor="start">frete por último</text><text x="16" y="174" fill="#a9b7c6" font-size="15" text-anchor="start">comissão por último</text><text x="16" y="236" fill="#a9b7c6" font-size="15" text-anchor="start">região por último</text><text x="16" y="266" fill="#e6edf3" font-size="15" text-anchor="start">Quem chega por último cruza a linha.</text></svg>
```

Duas em seis para cada uma. O frete gasta metade do que a comissão gasta e tem o mesmo índice, porque nenhuma dupla passa de 100: as três são **igualmente necessárias** para a falha. Se Rute tivesse publicado na terça, o canal diria "a comissão derrubou os pedidos". A segunda linha da saída acrescenta uma automação de brinde com 4 consultas e índice zero: ela gasta, e em nenhuma ordem muda o desfecho.

O índice não encerra a conversa, e seria um erro usá-lo como sentença. Ele responde "quem poderia ter sido a gota". Pelo **gasto**, a resposta seria outra: a comissão usa 43% do total. E a pergunta que importa para sexta-feira é uma terceira, a das últimas três linhas da saída: a região voltaria a caber gastando 33, a comissão 40, o frete 17. Qualquer uma das três resolveria sozinha. Causa, tamanho e conserto têm donos diferentes, e a palavra "culpado" junta os três.

### O que cada um defendia
Breno sabia que a sua parte estava pela metade. Tinha avisado em março e ninguém separou tempo. Ficar calado na quarta era escolher entre parecer descuidado e parecer cobrador. Rute tem contrato até o fim do mês, com entregas aceitas e assinadas. Admitir que a comissão pesa podia reabrir a entrega, sem pagamento. O silêncio dela é o de quem protege um acordo, e não o de quem esconde um crime. Nildo, de vendas, prometeu o arquivo do plantio a quarenta clientes; para ele, tirar o frete foi a decisão certa, e naquela manhã foi mesmo. Iara entrou há pouco e descobriu que publicar na terça é um risco que os outros não correram.

A pesquisa sobre como distribuímos culpa ajuda a prever essa quarta-feira. Tobias Gerstenberg e David Lagnado mostraram a 41 pessoas equipes de três atletas que se apresentavam em sequência. O último levava **menos** culpa quando o resultado já estava decidido antes dele, e o que ele fez continuava pesando. Em um segundo experimento, com 78 pessoas, os atletas não sabiam a pontuação dos colegas. Aí o desconto praticamente sumiu [@gerstenberg2012, p. 731-735]. As pessoas julgavam também pelo que cada um **podia saber**.

É um jogo inventado, com estudantes e participantes de internet, e não um time de software. A aula tira dele uma hipótese modesta: diante da frase "o frete derrubou", o fato que mais muda o julgamento talvez não seja a conta de 105. É este: *Iara não tinha como ver que já havia 83 gastos*. Nenhuma tela mostrava. Ela publicou às cegas, e as outras pessoas também.

### O que ela escreveu
A resposta que o canal esperava era "não fui eu". Ela escreveu outra:

"O arquivo entrou, e o frete está fora até sexta. Medi um grupo de 200: região 38, comissão 45, frete 22. Dá 105, e o teto é 100. Nenhuma das três sozinha passa, e nenhuma dupla. Quem publicasse por último cairia, e qualquer uma de nós pode resolver. Breno, a região cai para 1 consulta com meio dia de trabalho, certo? Se for isso, voltamos a 68 sem mexer na comissão. Rute, a comissão continua aceita como está; quero combinar com você e com o Nildo como ela entra no próximo contrato."

Repare no que a mensagem faz. Ela põe o número antes da defesa. Diz "nenhuma sozinha" em vez de "não fui eu". Escolhe para consertar primeiro **quem consegue antes**, e não quem gasta mais. E tira a consultoria da defensiva, separando o que foi aceito do que vem depois.

A escolha tem preço, e ele deve ser dito. O frete, que gastava menos, atrasa três dias. A casa paga meio dia de Breno para acomodar um trabalho que comprou de fora. Rute, dona da maior fatia, não faz nada nesta semana. Havia outra saída razoável: exigir a correção da comissão agora, com base em "o contrato supõe que funcione com volume". Ela seria mais justa pela conta do gasto. Custaria uma discussão de cláusula com o arquivo do plantio parado, e a cláusula sobre volume não existia. Uma terceira apareceu em tom de brincadeira e merece resposta séria: comprar um pacote certificado para o frete, que teria as suas próprias 100 consultas. Funciona, e transforma um problema de convivência em uma mensalidade, sem tocar em processador e memória, que continuam divididos.

### A regra que nasceu na sexta
Na sexta, as quatro pessoas combinaram três linhas. Cada automação do pedido tem uma **cota de 10 consultas por grupo de 200**. Um teste salva 200 pedidos com tudo ligado, publica o gasto de cada parte e falha acima de 60. Quem quiser mais pede, e quem cede escreve quanto cedeu.

Recurso dividido por quem depende dele tem uma literatura própria. Elinor Ostrom reuniu princípios encontrados em grupos que cuidam por muito tempo de pastos, águas e florestas. Michael Cox e colegas conferiram esses princípios em 91 estudos. O que saiu mais bem apoiado foi este: quem vigia o uso é gente do próprio grupo ou responde a ele. Em 38 casos, a presença dessa condição e o sucesso andaram juntos em cerca de doze casos para cada um que contrariou [@cox2010, tabela 3]. Regras ajustadas ao lugar também tiveram apoio forte. Os autores codificaram relatos que já existiam, e sucesso publicado pode ser mais comum do que fracasso.

Levar isso de um pasto para um gatilho é analogia da aula, e não resultado do estudo. O paralelo útil é pequeno e concreto. O teste que imprime 38, 45 e 22 é o vigia, e pertence às quatro pessoas. Se o mesmo relatório chegasse à diretoria com nomes em vermelho, viraria outra coisa, e a próxima medida seria escondida.

::: exercicio Quem conserta primeiro
Em outra organização, três automações do mesmo salvamento gastam 60, 45 e 20 consultas em um grupo de 200. A de 60 é do time de finanças, em férias coletivas até segunda. A de 45 é sua. A de 20 foi publicada hoje por um colega. A carga é amanhã às 8h.

Escreva a mensagem ao grupo, em até oito frases. Antes, calcule em quantas das seis ordens cada automação seria a última gota.
:::
::: solucao
O total é 125. As duplas somam 105, 80 e 65. A única dupla que já estoura é a de 60 com a de 45. Conte ordem por ordem:

- 60, 45, 20 e 60, 20, 45: a gota é a de 45.
- 45, 60, 20 e 45, 20, 60: a gota é a de 60.
- 20, 60, 45: a de 45. E 20, 45, 60: a de 60.

Dá 3 para a de 60, 3 para a de 45 e **zero** para a de hoje. Tirar a publicação do colega deixaria 105, e a carga cairia do mesmo jeito. Quem está presente e pode agir é você: baixar a sua de 45 para 20 ou menos deixa o total em 100, sem folga; melhor chegar a 1.

**Correção, de 0 a 5.** A conta mostra que voltar atrás na publicação de hoje não resolve (2). A mensagem diz isso sem ironia com quem acusou (1). Você assume o conserto com hora marcada e um teste de 200 antes da carga (1). Finanças recebe o número e um pedido para segunda, sem ser tratada como culpada na ausência (1).
:::

**Um degrau acima.** Uma principal lê 105 e pergunta por que três pessoas competentes entregaram meias reescritas: nenhuma tinha um lugar onde ver a soma. O conserto de verdade é o relatório, e não a região. Uma diretora encontra o seu próprio nome na história. Foi ela quem aprovou o contrato da consultoria por **entrega aceita**, sem uma linha sobre volume, e foi ela quem não deu a Breno o meio dia pedido em março. A manhã de quarta custou mais do que esse meio dia.

## Agrupar demais também trava
Quem apanhou do teto de consultas tende a buscar tudo de uma vez. Yang e colegas descrevem o defeito oposto em uma loja virtual aberta: para mostrar 405 produtos, a busca antecipada trouxe 13.811 variações e 276.220 valores de opção, e a página congelou. O conserto foi **adiar** parte da busca [@yang2018, seção 5.1].

Na Salesforce, o equivalente é a consulta única que carrega campos longos e filhos de filhos "para garantir". Cada tipo de filho buscado junto conta como mais uma consulta, em um contador próprio de três vezes o teto principal, e as linhas dos filhos entram na soma das 50.000 [@apexguia68, p. 355]. O guia avisa ainda que memória e processador se misturam: com muita memória ocupada, a plataforma gasta mais processador para conferi-la [@apexguia68, p. 356].

O teto de memória síncrono passou de 6 para 10 MB no Winter '27, e o assíncrono, de 12 para 25 [@winter27]. O próprio anúncio sugere rever código que dividia o trabalho só para caber no número antigo. É um bom momento para lembrar que um limite decorado tem prazo de validade.

## Mais lotes em paralelo, mais gente na mesma porta
Gravar um registro trava também registros ligados a ele [@apexguia68, p. 171]. Em uma carga grande, isso significa que dois lotes com pedidos do **mesmo cliente** podem disputar a ficha daquele cliente. O guia da Bulk API descreve o caso e recomenda organizar o arquivo para que registros do mesmo pai fiquem no mesmo lote. Quando a trava não sai em alguns segundos, o registro é marcado como falho, e precisa ser mandado de novo [@bulk68, p. 91].

Quanto a ordem do arquivo muda? O programa sorteia 5.000 pedidos de 400 clientes e os corta em dez lotes de 500.

```python rodar
import random


def sortear(quantos, clientes):
    random.seed(7)
    return [(n, random.randrange(clientes)) for n in range(quantos)]


def disputados(fila, tamanho=500):
    lotes = {}
    for posicao, (_, cliente) in enumerate(fila):
        lotes.setdefault(cliente, set()).add(posicao // tamanho)
    return sum(len(onde) > 1 for onde in lotes.values())


pedidos = sortear(5_000, 400)
por_chegada = disputados(pedidos)
por_cliente = disputados(sorted(pedidos, key=lambda p: p[1]))
print("clientes em mais de um lote, por chegada:", por_chegada)
print("clientes em mais de um lote, por cliente:", por_cliente)
```

Na ordem de chegada, **todos** os 400 clientes aparecem em mais de um lote. Ordenado por cliente, só 8, os que ficam na emenda entre dois lotes, e no máximo 9 emendas existem. Nada mudou no gatilho nem no volume. O programa conta disputas possíveis, e não esperas reais: ele não sabe em que instante cada lote roda.

O modo em série, um lote por vez, também evita a disputa e demora mais. Ordenar primeiro é a saída mais barata, e quase nunca é tentada, porque o erro que aparece fala de trava e ninguém associa trava a ordem de linhas em um arquivo.

## "Passa para assíncrono" muda o contador, e às vezes o tamanho da conta
A execução assíncrona dá 200 consultas, 60 segundos de processador e 25 MB. Dobrar o teto e manter uma consulta por registro só adia a parada. E abre outra conta, que é da organização inteira: 250.000 execuções assíncronas em 24 horas, ou 200 por licença, o que for maior [@apexguia68, p. 357].

| 30.000 pedidos à noite | Execuções | Parte das 250.000 |
|---|---|---|
| Uma tarefa por pedido | 30.000 | 12% |
| Uma tarefa por grupo de 200 | 150 | 0,06% |

A mesma confusão de antes, um andar acima: trabalho por registro em vez de por grupo, em um contador diferente. A Salesforce oferece em versão beta uma folga para esse limite diário, com processamento mais lento acima do teto [@apexguia68, p. 362]. Beta não é base para desenho de produção.

Assíncrono é boa escolha por outros motivos: o trabalho é pesado de verdade mesmo depois de agrupado, chama um sistema de fora ou não precisa estar pronto quando a tela responde. O preço é um intervalo em que o pedido existe sem o seu complemento, e alguém precisa dizer o que a tela mostra nesse meio-tempo.

## O ganho anunciado é o do melhor caso
O artigo de Chen traz no resumo "até 98%" de melhora. O número é verdadeiro, e é o máximo entre todos os testes e os dois padrões estudados. A média foi 35%. Para o um a um, em uma loja aberta de comércio, a melhora teve significância em 4 de 9 conjuntos de teste, e ficou entre 20% e 32%; nos outros cinco o tempo já era curto e não havia o que ganhar. No sistema de uma grande empresa, foi 69% [@chen2014, seção 4]. Os próprios autores concluem que **nem todo caso merece conserto**, e a tese que nasceu do trabalho gasta páginas em como ordenar os que merecem [@chen2016, capítulo 5].

Traduza para o seu lado. Um relatório de análise automática vai apontar dezenas de consultas dentro de laços. As que estão em gatilhos de objetos com carga em massa podem parar a empresa. A que roda uma vez por mês, com três registros, em uma tela de administração, pode ficar. Tratar as duas com a mesma urgência gasta a paciência de quem precisa aprovar a próxima.

# agora
## Exercícios, do contador à qualificação
::: exercicio 1. Leia o registro
Um grupo de 200 pedidos gastou 7 consultas, 3 gravações, 640 linhas gravadas e 900 ms de processador, já contada a parte dele na gravação dos pedidos. Um comando Apex vai salvar 3.000 pedidos do mesmo tipo. Passa? Qual contador fica mais perto do teto?
:::
::: solucao
São 15 grupos. Consultas: 105, acima de 100. **Não passa.** Gravações: 45. Linhas: 9.600, abaixo de 10.000 por pouco. Processador: 13.500 ms, acima de 10.000. Há dois tetos estourados, e o primeiro a cair é o de processador: 10.000 ÷ 900 dá 11 grupos completos, contra 14 pelas consultas. O maior comando que cabe tem 11 grupos, ou 2.200 pedidos.

Quem respondeu só "consultas" achou o defeito mais famoso, e não o que para a carga.
:::

::: exercicio 2. Ache a volta anterior
Diga, para cada gatilho, se dá para consultar uma vez no começo. Se não der, diga o que levar na memória.
1. Preencher a transportadora do pedido pelo estado do cliente.
2. Marcar "primeira compra" quando o cliente não tem pedidos.
3. Numerar os pedidos do dia: 1, 2, 3.
4. Recusar o pedido quando o total em aberto do cliente passa do limite de crédito.
:::
::: solucao
1. Dá. O gatilho não altera o estado do cliente nem a tabela de transportadoras.
2. Não direto. Dois pedidos do mesmo cliente novo no mesmo grupo seriam ambos "primeira compra". Leve um conjunto dos clientes que já receberam a marca neste grupo.
3. Não direto. Consulte o último número uma vez e some na memória. Entre dois salvamentos ao mesmo tempo, é preciso travar a linha do contador ou aceitar buracos usando a numeração automática da plataforma.
4. Não direto. Consulte o total em aberto por cliente e some cada pedido aceito. Decida também o que fazer com a ordem: o pedido maior primeiro ou o que chegou antes? É regra de negócio, e o lote obriga a escrevê-la.
:::

::: exercicio 3. Todos igualmente necessários
Prove: se a soma de $n$ automações passa do teto, e a soma de quaisquer $n-1$ delas não passa, então o índice de cada uma é $1/n$, seja qual for o seu gasto.
:::
::: solucao
Fixe uma ordem de chegada. Antes da última, a soma parcial é a de $n-1$ automações ou menos. Como os gastos não são negativos, ela não ultrapassa a soma de algum conjunto de $n-1$, que cabe no teto. Logo ninguém estoura antes da última posição. Com a última, a soma é a total, que passa. Portanto a gota é sempre quem chega por último. Cada automação é a última em $(n-1)!$ das $n!$ ordens, uma fração $1/n$. O tamanho do gasto não entrou na conta.

Consequência para a conversa: nesse caso, "quem chegou por último" mede o calendário de publicações, e nada sobre as automações.
:::

::: exercicio 4. O menor número de transações
Com o modelo da seção "Qual teto acaba primeiro", $a = 2$, $d = 2$, $e = 3$ e $c = 1$, quantas transações são necessárias para 30.000 pedidos? E se um colega reduzir $a$ para 1?
:::
::: solucao
Consultas: $200 \times 50 = 10.000$. Gravações: $200 \times 74 = 14.800$. Linhas: $10.000 \div 4 = 2.500$. Processador: 10.000. O mínimo é 2.500, e são **12 transações**. Reduzir $a$ para 1 leva o teto de consultas a 20.000 pedidos e não muda nada: continuam 12. Para mudar, é preciso gravar menos linhas por pedido.
:::

## Um caso com mais de uma resposta defensável
::: exercicio Qualificação: a carga da véspera
A cooperativa Mandacaru, fictícia, vai carregar 30.000 pedidos na noite de domingo, com 20 dias de prazo até lá. Você recebe quatro documentos:

- **Laudo da consultoria:** "o gatilho gasta 1 consulta; aprovado". O teste anexo salva um pedido.
- **Registro de execução** de um grupo de 200 criado por alguém da casa: 101 consultas, transação desfeita.
- **Mensagem do fornecedor do carregador:** "use a Bulk API, os limites recomeçam a cada 200, e o problema some".
- **Pedido de finanças:** a comissão pode sair na segunda ao meio-dia, "se isso ajudar".

Reescrever custa 5 dias da consultoria, 4.000 reais. O carregador já está pago. Escreva a recomendação em uma página: o que fazer, o que confirmar antes, o que dizer à consultoria e em que condição você mudaria de ideia.
:::
::: solucao
**Os documentos não se contradizem.** O laudo está certo para um pedido e não testou o que importa. O registro mostra que existe consulta dentro de um laço, em caminho síncrono. A frase do fornecedor é verdadeira pela metade: na Bulk API o contador recomeça e o teto é 200, e uma consulta por pedido caberia **sem folga**. O registro tem 101 porque parou ali, e não porque o gasto seja 101. Ninguém sabe ainda qual seria o total com 200 pedidos. Esse é o dado que falta.

**Primeiro passo, em um dia.** Rodar o grupo de 200 pela Bulk API no ambiente de ensaio, com todas as automações ligadas, e ler o gasto.

**Resposta A, reescrever.** Vinte dias cabem cinco de trabalho e uma repetição. Tira a causa, serve à tela, à integração e à carga. É a recomendação da aula se o gasto medido passar de uns 100, porque qualquer automação nova derrubaria a carga.

**Resposta B, carregar pela Bulk API agora e mover a comissão para a segunda.** Defensável se a medição der folga real depois que a comissão sair, se a carga for única e se a reescrita ficar **marcada**, com dono e data. Sem a data, é a resposta A adiada para o dia do acidente.

**O que não se sustenta:** aceitar a B só pela mensagem do fornecedor, ou recusar o laudo como má-fé.

**À consultoria:** "o teste com um pedido passou, e aqui está o de 200. Vamos combinar que o aceite inclui 200 e 201 registros. Quanto custa incluir isso nesta entrega?". A cooperativa também assinou um aceite sem volume, e a frase reconhece.

**Mudaria de ideia** se a medição mostrasse que o teto apertado é o de processador ou o de linhas: agrupar consultas não ajudaria, e o caminho seria dividir a carga em mais transações.

**Critérios, de 0 a 10.** Percebe que 101 é o ponto da parada, e não o gasto (2). Usa as duas regras da Bulk API, a do recomeço e a do teto maior (2). Pede a medição antes de decidir (1). Escolhe com condição e preço (2). Marca dono e data para o que ficou provisório (1). A conversa com a consultoria muda o critério de aceite sem acusar (1). Diz o que mudaria a decisão (1).
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** Em projetos Apex abertos, quantos gatilhos têm consulta ou gravação dentro de laço, e com que frequência os testes que os acompanham salvam mais de um registro?

**Método.** Sortear repositórios públicos com metadados da Salesforce, com regra de inclusão escrita antes. Um analisador percorre a árvore do código e marca consultas alcançáveis a partir de um laço, inclusive por meio de chamadas a outros métodos. Para os testes, extrair o tamanho da lista gravada. Duas pessoas conferem à mão uma amostra de 100 marcações e medem a concordância.

**O que esperar.** Se a hipótese da aula estiver certa, projetos com defeito terão testes de um registro com mais frequência do que projetos sem defeito.

**Ameaças.** Código aberto de Apex tem muito exemplo de curso e pouco sistema de empresa. Uma consulta em laço que nunca recebe mais de três registros não é defeito. Associação entre teste pequeno e defeito não mostra que um causa o outro: as duas coisas podem vir da pressa.

**Custo.** Uma pessoa, um semestre, nenhuma organização paga. A leitura do código respeita a licença de cada projeto.

# lembrar
## O que está firme, o que é razoável e o que é aposta
**Firme.** Os números e as regras do contador, com data: guia do Apex na versão 68.0, atualizado em 23/10/2026 e lido em 30/12/2026. A prova da divisão do laço, dentro das três hipóteses. As contas dos programas, que você pode repetir.

**Razoável, com limite conhecido.** Que o teste de volume médio encontra os problemas graves: vem de três sistemas Java. Que agrupar acelera: vem de programas reescritos por quem propôs a técnica, em máquinas de outra época. Que o teto isola pior do que a reserva: vem de um protótipo, medido pelos autores.

**Aposta da aula.** Que mostrar o gasto de cada automação ao grupo reduz a caça ao culpado. O estudo de responsabilidade é de laboratório e o de recursos comuns fala de pastos e águas. Nenhum dos dois observou uma equipe de software.

Até onde lemos. A obra de Shapley e Shubik foi lida só no resumo; a definição do índice foi refeita no programa. Procuramos pesquisa independente sobre os limites do Apex em si e não encontramos nesta busca. O que existe de público é do fornecedor ou de quem vende serviço em volta dele.

## Onde a discussão está aberta
**Dá para corrigir isso sem gente?** A tese de 2009 já reescrevia laços com regras provadas, e parava onde um valor passa de uma volta para outra. Em 2026, pesquisadores da própria Salesforce publicaram um sistema que pede mudanças a um modelo de linguagem e fica só com as que passam nos testes, inclusive em uma verificação de limites do Apex. A versão completa produziu em média 19,5 programas válidos em 20 tentativas, contra 7,9 da versão de partida [@borra2026, seção 4]. O artigo é um texto preliminar, escrito por funcionários do fornecedor. Para o Apex, a nota é um índice que o próprio sistema calcula, e não consultas a menos em uma organização real.

O ponto que a aula acrescenta vem do estoque de ipê. A versão ingênua passaria em qualquer teste que não tivesse dois pedidos da mesma muda. Um corretor automático é tão bom quanto os testes que o julgam, e o teste que falta costuma ser justamente o do caso que ninguém imaginou.

**Teto ou reserva?** Uma empresa que paga por milhares de licenças pode preferir garantia a limite. Reserva exige medir e prestar contas de cada promessa, e fica cara quando o reservado não é usado. A proposta de Narasayya inclui a medição como parte do contrato: sem ela, quem aluga não sabe se recebeu pouco ou se pediu pouco [@narasayya2013, seção 1]. Para o Apex, faltaria um estudo que medisse, por semanas, a variação do tempo de uma mesma transação em organizações diferentes. A ameaça é óbvia: só o fornecedor vê os vizinhos.

**De quem é a cota dentro da empresa?** A plataforma divide por transação, a empresa se organiza por time, e os dois mapas não coincidem. Dar cotas por automação funciona enquanto alguém as confere. Não encontramos estudo que compare cotas, revisão central e relatório aberto. Seria possível com três equipes, dois trimestres e a contagem de paradas, com a ressalva de que quem aceita participar já se importa com o assunto.

## O que faria esta aula mudar de ideia
Uma versão do Apex em que a consulta em laço fosse agrupada pela própria plataforma tiraria metade do que foi dito, e a outra metade ficaria: linhas, memória, processador e a dependência entre voltas não dependem de quem agrupa. Um teste em organização real que mostrasse a Bulk API parando em 100 consultas corrigiria a tabela dos quatro caminhos.

## Para a segunda-feira
1. Escolha o objeto mais movimentado. Liste **tudo** o que roda no salvamento dele, com um nome ao lado.
2. Salve 1, 200 e 201 registros no ambiente de ensaio, com tudo ligado. Anote consultas, linhas, processador e quantos registros saíram **completos**.
3. Calcule o maior comando que cabe e qual teto o decide.
4. Para cada laço que você agrupar, responda por escrito: alguma volta lê o que a anterior gravou?
5. Mostre a tabela ao grupo antes de mostrá-la a quem manda.
6. Escreva "200 e 201 registros" no próximo critério de aceite, também nos seus.

O passo 5 é o que mais custa. A tabela que ajuda um time a repartir 100 consultas é a mesma que serve para apontar alguém, e a diferença está em quem a recebe primeiro.
