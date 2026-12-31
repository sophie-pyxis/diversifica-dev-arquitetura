# ideia
## Uma tabela com três coisas que o banco não tem
A primeira passada disse que o DataFrame é uma tabela com nomes de colunas e um rótulo em cada linha. Falta dizer em que ele difere da tabela de um banco, porque é dessa diferença que nascem quase todos os acidentes desta aula.

Em 2020, Petersohn e colegas, de Berkeley, notaram que existiam muitas implementações de DataFrame e nenhuma definição formal. Propuseram uma [@petersohn2020, p. 4 e 5 da versão aberta]. Com as palavras desta aula:

::: definicao DataFrame
Uma quádrupla $(A, R, C, D)$: uma grade de valores $A$ com $m$ linhas e $n$ colunas; um vetor $R$ de $m$ rótulos de linha; um vetor $C$ de $n$ rótulos de coluna; e um vetor $D$ com o tipo de cada coluna. Um tipo pode ficar sem declaração, e nesse caso uma função $S$ o descobre olhando os valores.
:::

```svg alt="Tabela de três atletas com quatro partes marcadas: rótulos 0, 1 e 2 à esquerda, tipos no alto, valores no centro e uma faixa lateral que mostra a ordem das linhas" legenda="Cada cor é uma parte do DataFrame. Uma tabela de banco tem os valores e os tipos; o rótulo e a ordem das linhas são a novidade."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="14" y="26" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">Rótulos</text><text x="386" y="26" fill="#34d399" font-size="15" text-anchor="end" font-weight="700">Tipos</text><rect x="18" y="84" width="68" height="126" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><rect x="96" y="40" width="290" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="96" y="84" width="290" height="126" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="52" y="109" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">0</text><text x="108" y="109" fill="#e6edf3" font-size="15" text-anchor="start">Ana</text><text x="222" y="109" fill="#e6edf3" font-size="15" text-anchor="start">61.0</text><text x="312" y="109" fill="#e6edf3" font-size="15" text-anchor="start">Maré</text><text x="52" y="151" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">1</text><text x="108" y="151" fill="#e6edf3" font-size="15" text-anchor="start">Bia</text><text x="222" y="151" fill="#e6edf3" font-size="15" text-anchor="start">NaN</text><text x="312" y="151" fill="#e6edf3" font-size="15" text-anchor="start">Serra</text><text x="52" y="193" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">2</text><text x="108" y="193" fill="#e6edf3" font-size="15" text-anchor="start">Caio</text><text x="222" y="193" fill="#e6edf3" font-size="15" text-anchor="start">58.0</text><text x="312" y="193" fill="#e6edf3" font-size="15" text-anchor="start">Maré</text><text x="108" y="63" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">str</text><text x="222" y="63" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">float64</text><text x="312" y="63" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">str</text><path d="M96 126H386M96 168H386" fill="none" stroke="#2b3a4d" stroke-width="1.5"/><path d="M8 88V204" fill="none" stroke="#c084fc" stroke-width="3"/><text x="14" y="236" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">Ordem das linhas</text><text x="386" y="236" fill="#6aaeff" font-size="15" text-anchor="end" font-weight="700">Valores</text><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="3s" repeatCount="indefinite" path="M8 88V204"/></circle></svg>
```

Compare com a tabela de um banco, que a aula [aula:rel] descreve:

| | Tabela de banco | DataFrame |
|---|---|---|
| ordem das linhas | não existe, até você pedir com `ORDER BY` | faz parte do dado |
| nome da linha | só se houver uma coluna para isso | o rótulo, que viaja com a linha |
| tipo da coluna | declarado antes | descoberto depois, pelos valores |
| linhas e colunas | papéis diferentes | dá para trocar umas pelas outras |

O artigo traz a comparação completa, também com matrizes [@petersohn2020, p. 5 da versão aberta]. A conclusão dos autores é que o DataFrame tem raízes nos dois mundos e não é nem uma coisa nem outra.

Cada diferença ajuda quem explora e cobra um preço de quem automatiza. A ordem fixa deixa você comparar a tabela com o arquivo, linha por linha. O tipo descoberto dispensa declarar o que você ainda não conhece. O rótulo junta linhas sem que você peça. As três ajudas dependem de olhar o resultado. Num programa que roda sozinho de madrugada, ninguém olha.

## De onde veio, e uma regra que mudou no caminho
O DataFrame nasceu na estatística, e não nos bancos. Ele entrou na linguagem S, dos Bell Labs, em 1990, e passou para a R, sua herdeira de código aberto [@petersohn2020, p. 4 e 5 da versão aberta]. Wes McKinney começou o pandas em abril de 2008, à noite e nos fins de semana, e conta que sabia pouco de engenharia de software na época [@mckinney2017]. O artigo de 2010 apresenta a biblioteca a cientistas. A melhoria que ele destaca sobre a R é o **alinhamento automático** pelos rótulos [@mckinney2010, p. 57].

Há um detalhe nesse artigo que vale guardar. Os rótulos ficavam em um dicionário que levava cada um à sua posição, e por isso *precisavam* ser únicos [@mckinney2010, p. 57]. A documentação atual diz que eles não precisam [@pandasinternals]. A regra afrouxou, e a operação que dependia dela continuou. Veremos em "Veja rodar" o que acontece quando dois rótulos iguais se encontram.

::: debate O rótulo ajuda ou atrapalha?
McKinney defende o alinhamento com um caso: séries com datas ou empresas diferentes. Sem rótulo, a pessoa precisa conferir à mão que cada valor encontrou o seu par, e o artigo diz que costuma ser melhor não ter de pensar nisso [@mckinney2010, p. 57].

O Polars, uma biblioteca mais nova, não tem rótulo de linha. A sua documentação dá o motivo: o sentido de uma consulta não deveria mudar conforme o estado do índice, nem por causa de uma chamada a `reset_index` [@polarsmigra].

Os dois descrevem a mesma propriedade. Para McKinney, o rótulo carrega informação que a posição perderia. Para o Polars, ele é um dado escondido, que muda o resultado sem aparecer no código. A leitura desta aula é que a resposta depende de onde veio o rótulo. Uma data ou um código escolhido por você é informação. O 0, 1, 2 que o pandas criou sozinho é a posição em um arquivo que talvez nem exista mais.
:::

## Vizinhos com que o DataFrame é confundido
| Vizinho | Em que se parece | Em que difere |
|---|---|---|
| Tabela de banco | colunas com nome e tipo | sem ordem própria; o sistema cuida de transação e permissão |
| Planilha | rótulos dos dois lados, tipo descoberto | mistura fórmula, comentário e dado na mesma grade |
| Matriz do NumPy | grade na memória, conta por coluna inteira | um tipo só, sem rótulos |
| DataFrame do Spark | o nome e muitos métodos | espalhado em várias máquinas e avaliado só no fim |

A última linha engana muita gente. Dois objetos com o mesmo nome podem discordar sobre ter ordem. O nome `DataFrame` diz a forma, e não a regra.

# imagine
## A prancheta acerta a conferência e esconde o que a folha faz sozinha
A cena acerta o essencial: olhar a folha antes de calcular. Ela engana em três pontos.

**A folha de papel não se alinha sozinha.** Se a treinadora puser duas folhas lado a lado, em ordens diferentes, ela vai ver que Ana ficou ao lado de Caio. O pandas junta pelo rótulo antes de você olhar. Quase sempre é um favor. Quando o rótulo é só o número da linha em cada folha, o favor junta Ana com Caio, e em silêncio.

**O quadrado em branco não muda os outros.** Na prancheta, os tempos de Ana e de Caio continuam como foram escritos. No DataFrame, a ausência de Bia trocou o tipo da coluna inteira.

**A folha guarda as rasuras.** Quem corrige um tempo a caneta deixa marca. `tempos.loc[1, "tempo"] = 60` não deixa nenhuma: o valor antigo some, e com ele quem mudou e por quê. A parte "Quebre de propósito" conta o que isso custou a uma cidade fictícia.

# preveja
## Quatro apostas que parecem seguras
Antes de ler a saída, responda:
1. Um número de nota com 16 algarismos sobrevive à leitura, se outra nota estiver em branco?
2. Se cada país está em um grupo, a soma dos grupos é a soma da tabela?
3. "Não é menor que 60" e "é maior ou igual a 60" escolhem as mesmas linhas?
4. Qual é a soma de uma coluna em que falta tudo? E a média?

::: experimento Quatro linhas que merecem conferência
```python rodar
import io

import pandas as pd

notas = "nota,valor\n9007199254740993,5\n,7\n"
t = pd.read_csv(io.StringIO(notas))
print("1.", int(t["nota"][0]))
t = pd.read_csv(io.StringIO(notas), dtype={"nota": "Int64"})
print("   com Int64:", t["nota"][0])

paises = "pais,barcos\nBR,4\nNA,3\nPT,2\n"
t = pd.read_csv(io.StringIO(paises))
print(
    "2.",
    t["barcos"].sum(),
    t.groupby("pais")["barcos"].sum().sum(),
)
t = pd.read_csv(io.StringIO(paises), keep_default_na=False)
print("   sem a lista:", t.groupby("pais")["barcos"].sum().sum())

tempos = pd.Series([61, None, 58])
print("3.", (tempos >= 60).sum(), (~(tempos < 60)).sum())
print("4.", tempos[[1]].sum(), tempos[[1]].mean())
```
:::

**1. O número mudou.** O arquivo dizia `...993`, e a tabela diz `...992`. A nota em branco levou a coluna para `float64`, que tem 53 bits para os algarismos. Acima de $2^{53}$, nem todo inteiro cabe, e o vizinho mais próximo ocupa o lugar. A documentação avisa que isso é um problema justamente em identificadores [@pandasintna]. Um código não é uma quantidade: ninguém soma números de nota. Peça `Int64` ou `str` ao ler.

**2. Três barcos sumiram.** `NA` é a sigla da Namíbia. O leitor de CSV tem uma lista de textos que considera ausência, e `NA` está nela [@pandasio]. Depois, `groupby` descarta as linhas cuja chave é ausente, a não ser que você passe `dropna=False` [@pandasgroupby]. São dois padrões razoáveis, e juntos eles apagaram um país. Com `keep_default_na=False`, a soma volta a 9.

**3. Uma linha separa as duas perguntas.** Bia não tem tempo. Para `NaN`, toda comparação de ordem dá falso, e a negação de falso é verdadeiro. Por isso `~(tempos < 60)` traz Bia e `tempos >= 60` não. A parte "Linha a linha" mostra a regra.

**4. Zero e nada.** A soma do vazio é 0, e a média é `NaN`. A soma tem um elemento neutro; a média de nenhum valor não tem o que devolver. O SQL responde `NULL` às duas. Um painel que soma pode mostrar 0 vendas quando o certo seria "não recebemos o arquivo".

## O que as pessoas perguntam sobre pandas
Sajib Joy e colegas separaram em temas os títulos de 236.711 perguntas sobre pandas feitas em um site de programação, até fevereiro de 2022 [@joy2022, p. 5]. Mais da metade, 53,93%, trata de operações na tabela: juntar, atualizar, filtrar, ordenar, agrupar. Ausência ficou com 3,69% e erros de índice, com 3,90% [@joy2022, p. 7].

Leia esses números com cuidado. Quem pergunta em um site percebeu que havia algo errado. Os quatro casos de cima não geram mensagem, e quem não desconfia não pergunta. O estudo conta dúvidas, e não defeitos. Ele também tem um descuido: a parcela da categoria de erros aparece como 15,01% na figura e 18,01% no texto [@joy2022, p. 7 e 10]. Usamos os temas, e não essa categoria.

Não encontramos nesta busca um estudo que peça a pessoas que prevejam a saída de trechos de pandas. Seria um bom experimento, e o roteiro de "Agora você" mostra como chegar perto dele.

# rodar
## Somar duas colunas é uma junção que você não pediu
O rótulo 2, ao lado de Caio, parecia um enfeite. Ele é uma chave. Quando duas colunas se encontram em uma conta, o pandas procura os pares por ele.

::: experimento A mesma soma, por rótulo e por posição
```python rodar
import pandas as pd

manha = pd.Series({"Norte": 10, "Sul": 20, "Leste": 30})
tarde = pd.Series({"Leste": 1, "Norte": 2, "Oeste": 3})
print(manha + tarde)
print("por posição:", (manha.to_numpy() + tarde.to_numpy()).tolist())
print(manha.add(tarde, fill_value=0))
```
:::

```svg alt="Duas séries com rótulos em ordens diferentes. Linhas ligam Norte com Norte e Leste com Leste. Sul e Oeste, sem par, viram NaN" legenda="Siga cada ponto até o meio: quem decide o par é o nome, e não a altura na lista. Vermelho é rótulo que ficou sem par."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="56" y="24" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">manha</text><text x="344" y="24" fill="#f472b6" font-size="15" text-anchor="middle" font-weight="700">tarde</text><text x="200" y="24" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">soma</text><rect x="8" y="38" width="98" height="38" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="16" y="62" fill="#e6edf3" font-size="15" text-anchor="start">Norte</text><text x="98" y="62" fill="#6aaeff" font-size="16" text-anchor="end" font-weight="700">10</text><rect x="8" y="90" width="98" height="38" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="16" y="114" fill="#e6edf3" font-size="15" text-anchor="start">Sul</text><text x="98" y="114" fill="#6aaeff" font-size="16" text-anchor="end" font-weight="700">20</text><rect x="8" y="142" width="98" height="38" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="16" y="166" fill="#e6edf3" font-size="15" text-anchor="start">Leste</text><text x="98" y="166" fill="#6aaeff" font-size="16" text-anchor="end" font-weight="700">30</text><rect x="294" y="38" width="98" height="38" rx="6" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="302" y="62" fill="#e6edf3" font-size="15" text-anchor="start">Leste</text><text x="384" y="62" fill="#f472b6" font-size="16" text-anchor="end" font-weight="700">1</text><rect x="294" y="90" width="98" height="38" rx="6" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="302" y="114" fill="#e6edf3" font-size="15" text-anchor="start">Norte</text><text x="384" y="114" fill="#f472b6" font-size="16" text-anchor="end" font-weight="700">2</text><rect x="294" y="142" width="98" height="38" rx="6" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="302" y="166" fill="#e6edf3" font-size="15" text-anchor="start">Oeste</text><text x="384" y="166" fill="#f472b6" font-size="16" text-anchor="end" font-weight="700">3</text><rect x="146" y="38" width="108" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="154" y="61" fill="#e6edf3" font-size="15" text-anchor="start">Leste</text><text x="247" y="61" fill="#34d399" font-size="16" text-anchor="end" font-weight="700">31</text><rect x="146" y="84" width="108" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="154" y="107" fill="#e6edf3" font-size="15" text-anchor="start">Norte</text><text x="247" y="107" fill="#34d399" font-size="16" text-anchor="end" font-weight="700">12</text><rect x="146" y="130" width="108" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="154" y="153" fill="#e6edf3" font-size="15" text-anchor="start">Oeste</text><text x="247" y="153" fill="#fb8b8b" font-size="16" text-anchor="end" font-weight="700">NaN</text><rect x="146" y="176" width="108" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="154" y="199" fill="#e6edf3" font-size="15" text-anchor="start">Sul</text><text x="247" y="199" fill="#fb8b8b" font-size="16" text-anchor="end" font-weight="700">NaN</text><path d="M106 57C126 57 126 102 146 102" fill="none" stroke="#6aaeff" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.2s" repeatCount="indefinite" path="M106 57C126 57 126 102 146 102"/></circle><path d="M106 109C126 109 126 194 146 194" fill="none" stroke="#6aaeff" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M106 109C126 109 126 194 146 194"/></circle><path d="M106 161C126 161 126 56 146 56" fill="none" stroke="#6aaeff" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M106 161C126 161 126 56 146 56"/></circle><path d="M294 57C274 57 274 56 254 56" fill="none" stroke="#f472b6" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.2s" repeatCount="indefinite" path="M294 57C274 57 274 56 254 56"/></circle><path d="M294 109C274 109 274 102 254 102" fill="none" stroke="#f472b6" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M294 109C274 109 274 102 254 102"/></circle><path d="M294 161C274 161 274 148 254 148" fill="none" stroke="#f472b6" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M294 161C274 161 274 148 254 148"/></circle></svg>
```

O Norte da manhã encontrou o Norte da tarde, embora estivessem em linhas diferentes. Sul e Oeste ficaram sem par e viraram `NaN`. Somar por posição, com `to_numpy()`, dá três números sem reclamar, e o primeiro mistura o Norte com o Leste. `add` com `fill_value=0` trata a falta como zero. Use quando a falta quer dizer mesmo zero: posto fechado à tarde, sim; relatório que não chegou, não. A aula [aula:null] discute essa troca.

Quem leu [aula:join] já reconhece a operação: é uma junção externa completa pelo rótulo, seguida de uma soma. Com isso dá para prever a quantidade de linhas.

::: teorema Linhas de uma soma alinhada
Sejam $a(k)$ e $b(k)$ quantas vezes o rótulo $k$ aparece em cada coluna, e suponha que as duas listas de rótulos sejam diferentes. O resultado tem

$$ \sum_{k} \max(1, a(k)) \cdot \max(1, b(k)) $$

linhas, com a soma sobre os rótulos que aparecem em ao menos uma delas.
:::
::: demonstracao
A junção externa trata cada rótulo em separado. Se $k$ aparece dos dois lados, cada uma das $a(k)$ linhas encontra cada uma das $b(k)$, e saem $a(k)\,b(k)$. Se aparece só na primeira, as $a(k)$ linhas saem uma vez cada, com `NaN` do outro lado, e $\max(1, b(k)) = 1$. O caso contrário é simétrico. Rótulos diferentes não geram linha juntos, então as parcelas se somam.
:::

A hipótese "listas diferentes" parece uma formalidade. Veja o que acontece sem ela.

::: experimento Rótulos repetidos, na mesma ordem e em outra
A função confere a fórmula em 300 pares sorteados.
```python rodar
import random
from collections import Counter

import pandas as pd


def previsto(a, b):
    if a == b:
        return len(a)
    ma, mb = Counter(a), Counter(b)
    return sum(max(ma[k], 1) * max(mb[k], 1) for k in ma | mb)


def conferir(vezes):
    sorteio = random.Random(8)
    erros = 0
    for _ in range(vezes):
        a = sorteio.choices("xyz", k=sorteio.randint(1, 5))
        b = sorteio.choices("xyzw", k=sorteio.randint(1, 5))
        soma = pd.Series(1, index=a) + pd.Series(1, index=b)
        erros += len(soma) != previsto(a, b)
    return erros


p = pd.Series([1, 2, 3], index=["x", "x", "y"])
mesma_ordem = pd.Series([10, 20, 30], index=["x", "x", "y"])
outra_ordem = pd.Series([10, 30, 20], index=["x", "y", "x"])
print("mesma ordem:", (p + mesma_ordem).tolist())
print("outra ordem:", (p + outra_ordem).tolist())
print("erros da fórmula em 300 sorteios:", conferir(300))
```
:::

Os mesmos valores e os mesmos rótulos deram três linhas em um caso e cinco no outro. Quando as duas listas de rótulos são idênticas, na mesma ordem, o pandas pula a junção e soma posição com posição. Uma única linha fora do lugar já faz os repetidos se multiplicarem. O programa que passou no teste com o arquivo de ontem pode mudar de tamanho com o de hoje, que tem as mesmas linhas em outra ordem.

É o defeito da aula [aula:joindup], sem nenhum `merge` no código para alguém procurar. A defesa é barata: `tabela.index.is_unique` antes de contas entre tabelas, ou `set_flags(allows_duplicate_labels=False)`, que faz o pandas recusar rótulos repetidos [@pandasduplicates].

## Ler não copia; gravar copia uma vez
A parte "Quebre de propósito" mostrou que gravar no resultado de um filtro não muda a original. Desde o pandas 3, a regra vale para tudo: qualquer pedaço tirado de uma tabela se comporta como cópia [@pandas30]. Se fosse cópia de verdade a cada passo, a memória não aguentaria. O truque se chama **cópia na escrita**.

::: experimento Quem divide memória com quem
`_mgr` é uma parte interna do pandas. Ela serve aqui para olhar, e não para usar em programa seu: pode mudar em qualquer versão.
```python rodar
import numpy as np
import pandas as pd


def mesma_memoria(x, y):
    return bool(np.shares_memory(x.to_numpy(), y.to_numpy()))


t = pd.DataFrame({"a": range(5), "b": range(5), "c": [0.5] * 5})
print("blocos:", t._mgr.nblocks)

coluna = t["a"]
fatia = t[1:3]
filtro = t[t["a"] > 1]
print("coluna:", mesma_memoria(coluna, t["a"]))
print("fatia:", mesma_memoria(fatia["a"], t["a"]))
print("filtro:", mesma_memoria(filtro["a"], t["a"]))

coluna.iloc[0] = 99
print("depois de gravar:", mesma_memoria(coluna, t["a"]))
print("cópia:", coluna[0], " original:", t.loc[0, "a"])
```
:::

```svg alt="À esquerda, os nomes t e coluna apontam para o mesmo bloco de memória. À direita, depois de gravar 99, cada nome aponta para o seu bloco" legenda="Ler não custa cópia. A primeira gravação custa uma, e só a de quem gravou."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><text x="96" y="24" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">Antes de gravar</text><text x="304" y="24" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">Depois de gravar</text><path d="M200 12V216" fill="none" stroke="#2b3a4d" stroke-width="1.5"/><rect x="10" y="42" width="60" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="40" y="64" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">t</text><rect x="92" y="42" width="92" height="34" rx="6" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="138" y="64" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">coluna</text><rect x="218" y="42" width="60" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="248" y="64" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">t</text><rect x="300" y="42" width="92" height="34" rx="6" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="346" y="64" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">coluna</text><rect x="54" y="140" width="28" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="68" y="163" fill="#e6edf3" font-size="15" text-anchor="middle">0</text><rect x="82" y="140" width="28" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="96" y="163" fill="#e6edf3" font-size="15" text-anchor="middle">1</text><rect x="110" y="140" width="28" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="124" y="163" fill="#e6edf3" font-size="15" text-anchor="middle">2</text><path d="M40 76L80 138" fill="none" stroke="#6aaeff" stroke-width="2"/><path d="M138 76L112 138" fill="none" stroke="#f472b6" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M40 76L80 138"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M138 76L112 138"/></circle><text x="96" y="200" fill="#a9b7c6" font-size="15" text-anchor="middle">uma memória, dois nomes</text><rect x="212" y="116" width="28" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="226" y="139" fill="#e6edf3" font-size="15" text-anchor="middle">0</text><rect x="240" y="116" width="28" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="254" y="139" fill="#e6edf3" font-size="15" text-anchor="middle">1</text><rect x="268" y="116" width="28" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="282" y="139" fill="#e6edf3" font-size="15" text-anchor="middle">2</text><rect x="304" y="156" width="28" height="34" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="318" y="179" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">99</text><rect x="332" y="156" width="28" height="34" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="346" y="179" fill="#e6edf3" font-size="15" text-anchor="middle">1</text><rect x="360" y="156" width="28" height="34" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="374" y="179" fill="#e6edf3" font-size="15" text-anchor="middle">2</text><path d="M248 76V114" fill="none" stroke="#6aaeff" stroke-width="2"/><path d="M346 76V154" fill="none" stroke="#f472b6" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M248 76V114"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M346 76V154"/></circle><text x="304" y="214" fill="#a9b7c6" font-size="15" text-anchor="middle">a cópia nasce na escrita</text></svg>
```

Siga as linhas da saída. As três colunas moram em dois **blocos**, porque o pandas guarda juntas as do mesmo tipo. A coluna e a fatia dividem memória com a tabela. O filtro não divide: as linhas escolhidas podem estar espalhadas, e foi preciso juntá-las em outro lugar. Ao gravar 99, a coluna ganhou memória própria, e a original ficou com 0.

O pandas sabe quando copiar porque cada bloco participa de um registro dos blocos que dividem os mesmos valores. Antes de gravar, ele consulta o registro. Se há outro bloco vivo, copia; se não há, grava no lugar [@pandascow].

::: lema Uma cópia por dono, no máximo
Se um bloco é dividido por $p$ tabelas e todas gravam nele, ocorrem no máximo $p - 1$ cópias por causa da divisão.
:::
::: demonstracao
Cada gravação em bloco dividido cria uma cópia e tira do grupo a tabela que gravou. O grupo começa com $p$ participantes e perde um por cópia. Quando sobra um, ele não divide com ninguém, e a gravação é no lugar. Foram $p - 1$ saídas. Se alguma tabela deixa de existir antes, o grupo encolhe sem cópia, e o número só cai.
:::

A consequência prática é o contrário do que muito código antigo faz. Espalhar `.copy()` para silenciar um aviso deixou de ser preciso: a documentação diz que essas cópias defensivas não são mais necessárias [@pandas30].

## Quanto de memória a tabela pede
O tipo decide o tamanho. A medida conta os bytes por linha de duas colunas de cem mil linhas.

::: experimento O preço de cada tipo
```python rodar
import numpy as np
import pandas as pd

n = 100_000
numeros = pd.Series(np.arange(n))
bairros = pd.Series(np.array(["Norte", "Sul", "Leste"])[np.arange(n) % 3])

for coluna, tipos in (
    (numeros, ["int64", "int32", "Int64"]),
    (bairros, ["object", "str", "category"]),
):
    for tipo in tipos:
        total = coluna.astype(tipo).memory_usage(index=False, deep=True)
        print(f"{tipo:>9}: {round(total / n):>3} bytes por linha")
```
:::

- `Int64` custa um byte a mais que `int64`. É a marca de ausência, guardada à parte, e é por ela que o inteiro continua inteiro.
- `object` guarda um objeto do Python para cada texto. Era o padrão até o pandas 2. O tipo `str`, padrão desde o 3 [@pandas30], guarda os textos em sequência e ocupa cerca de um quarto disso neste exemplo.
- `category` guarda cada nome uma vez e um número pequeno por linha. Compensa quando há poucos valores diferentes, e deixa de compensar quando quase todos são únicos.

O tamanho da tabela é o começo da conta. O pandas executa cada passo por inteiro antes do seguinte, e os resultados intermediários ocupam memória [@petersohn2020, p. 1 da versão aberta]. Em 2017, McKinney dava como regra de bolso ter de 5 a 10 vezes mais memória do que o tamanho dos dados [@mckinney2017]. É a experiência do autor, com os textos em `object`, e não uma medida da versão 3. Use a ordem de grandeza, e meça a sua tabela com `memory_usage(deep=True)`.

Um estudo do Instituto Indiano de Tecnologia de Bombaim mostra o efeito. Com um conjunto de 12,6 GB, só 2 de 10 programas terminaram com o pandas; com o sistema dos autores, que adia e reorganiza os passos, terminaram 9 [@singh2025, p. 2]. Quem mediu foi quem construiu a alternativa, e os dez programas são poucos. O mecanismo, porém, é o que a teoria prevê: quem vê o programa inteiro antes de rodar consegue ler só as colunas que serão usadas.

## Quem faz o laço: você ou o pandas
A conta `tempos["tempo"] < 60` não tem laço no seu código. O laço existe, e roda dentro da biblioteca, em código compilado. Quando você usa `apply` por linha, traz o laço de volta para o Python. Tempo muda de máquina para máquina; a quantidade de chamadas, não.

::: experimento A mesma função, chamada mil vezes ou uma
```python rodar
import pandas as pd

vendas = pd.DataFrame({"preco": range(1000), "quantos": [2] * 1000})
chamadas = 0


def total(linhas):
    global chamadas
    chamadas += 1
    return linhas["preco"] * linhas["quantos"]


por_linha = vendas.apply(total, axis=1)
print("linha a linha:", chamadas, "chamadas")
chamadas = 0
de_uma_vez = total(vendas)
print("coluna inteira:", chamadas, "chamada")
print("iguais:", por_linha.equals(de_uma_vez))
```
:::

O resultado é igual. A função só usa contas entre colunas, e por isso aceita a tabela inteira no lugar de uma linha. Stefanos Baziotis e colegas fizeram um programa que acha trechos assim e os troca sozinho. Em células de cadernos reais, o ganho chegou a 57 vezes; em cadernos inteiros, a média foi de 1,31 [@baziotis2024, p. 3]. As duas medidas juntas contam a história: a linha lenta fica muito mais rápida, e o caderno, um pouco.

"Fuja do laço em Python" também tem exceção. Os mesmos autores mostram um caso em que separar textos com um laço comum venceu a função pronta do pandas da época [@baziotis2024, p. 5 e 6]. Meça a sua linha lenta antes de reescrever.

E há uma razão melhor do que a pressa. Hadley Wickham, ao descrever o padrão *separar, aplicar, combinar*, diz que o problema do laço não costuma ser a velocidade. É que ele mistura a intenção com a contabilidade, e quem lê precisa separar as duas [@wickham2011, p. 2]. O `groupby` do pandas é esse padrão. Os seus cuidados estão na aula [aula:groupby].

# linhas
## Linha 5: o tipo pertence aos dados de hoje, e não ao arquivo
`read_csv` olhou os valores e escolheu `float64`. Chame essa escolha de $S$. Para números e textos comuns, ela sobe uma escada de três degraus: `int64`, `float64`, `str`. Fica no degrau mais baixo que aceita todos os valores, e um campo vazio exige pelo menos o segundo.

::: teorema O tipo do todo é o maior dos tipos das partes
Para duas listas de valores $u$ e $v$, dentro da escada acima, $S(u \cup v) = \max(S(u), S(v))$.
:::
::: demonstracao
Cada valor $x$ tem um degrau mínimo $g(x)$ que o aceita, e cada degrau aceita tudo o que os de baixo aceitam. O menor degrau que aceita uma lista é, então, o maior $g(x)$ dela: $S(u) = \max_{x \in u} g(x)$. O máximo sobre a união é o maior dos dois máximos.
:::

Duas consequências, e a segunda é uma surpresa.

**O tipo só sobe quando chegam linhas.** Um teste com dez linhas limpas prova pouco: a décima primeira pode levar a coluna a outro degrau, e nenhuma linha a traz de volta.

**Saber o tipo das partes dá o tipo do todo, mas ler as partes não dá os valores do todo.** Quem lê um arquivo grande em pedaços converte cada um antes de conhecer o próximo.

::: experimento O código que perdeu os zeros
A função confere o teorema em 100 sorteios. Depois, o mesmo arquivo de quatro códigos é lido inteiro e em dois pedaços.
```python rodar
import io
import random

import pandas as pd

ORDEM = {"int64": 0, "float64": 1, "str": 2}


def ler(valores):
    texto = "v,resto\n" + "".join(f"{v},0\n" for v in valores)
    return pd.read_csv(io.StringIO(texto))["v"]


def altura(valores):
    return ORDEM[str(ler(valores).dtype)]


def conferir(vezes):
    sorteio = random.Random(3)
    erros = 0
    for _ in range(vezes):
        a = sorteio.choices(["1", "7", "2.5", "", "x"], [6, 6, 1, 1, 1], k=4)
        b = sorteio.choices(["1", "7", "2.5", "", "x"], [6, 6, 1, 1, 1], k=4)
        erros += altura(a + b) != max(altura(a), altura(b))
    return erros


print("erros em 100 sorteios:", conferir(100))
codigos = ["007", "012", "B15", "020"]
print("de uma vez:", ler(codigos).tolist())
juntas = pd.concat([ler(codigos[:2]), ler(codigos[2:])])
print("em duas partes:", juntas.tolist(), juntas.dtype)
```
:::

Lido inteiro, o `B15` avisou que a coluna é texto, e `007` ficou como estava. Em pedaços, os dois primeiros códigos pareciam números, e os zeros sumiram antes de o `B15` aparecer. A coluna final tem inteiros e textos misturados. Procurar `"007"` nela não acha nada.

O remédio é o mesmo das apostas: declare com `dtype` o que você já sabe. O tipo descoberto serve para explorar. Em um programa que roda todo dia, o tipo é parte do combinado com quem manda o arquivo, e a aula [aula:contrato] mostra como escrevê-lo. O caso dos separadores e das datas está em [aula:duckdb].

## Linha 9: uma ausência, duas lógicas
A máscara de `tempos["tempo"] < 60` tem `False` para Bia. Com o tipo `Int64`, o mesmo lugar teria `<NA>`. São duas lógicas na mesma biblioteca.

| | `float64` com `NaN` | `Int64` com `<NA>` |
|---|---|---|
| ausência `< 60` | `False` | `<NA>` |
| negação disso | `True` | `<NA>` |
| filtro com a máscara | fica fora | fica fora |
| filtro com a negação | **entra** | fica fora |

Na coluna da esquerda, um filtro e a sua negação dividem a tabela em dois, e quem não tem valor cai no lado da negação. Na da direita, a tabela se divide em três, como no SQL, e a terceira parte só aparece se você perguntar por ela com `isna()`. A documentação chama a regra pelo nome, lógica de Kleene, e avisa que alguns casos do `<NA>` ainda podem mudar em versões futuras [@pandasmissing]. A aula [aula:null] prova o que essa lógica garante.

A escolha entre as duas importa menos do que saber em qual você está. Trocar o tipo de uma coluna muda o resultado de uma negação escrita cem linhas abaixo.

## pandas e SQL discordam sobre a chave que falta
Muita gente aprende uma das duas ferramentas pela outra. As palavras são as mesmas, e em três pontos a resposta é diferente.

::: experimento As mesmas tabelas, nas duas ferramentas
```python rodar
import duckdb
import pandas as pd

tempos = pd.DataFrame({"clube": ["Maré", None], "tempo": [61, 58]})
sedes = pd.DataFrame({"clube": ["Maré", None], "cidade": ["Natal", "?"]})

print("junção, pandas:", len(tempos.merge(sedes, on="clube")))
sql = "SELECT count(*) FROM tempos JOIN sedes USING (clube)"
print("junção, SQL:", duckdb.sql(sql).fetchall()[0][0])

print(
    "grupos, pandas:",
    tempos.groupby("clube")["tempo"].sum().tolist(),
)
sql = "SELECT sum(tempo)::INT FROM tempos GROUP BY clube ORDER BY 1"
print("grupos, SQL:", [x for (x,) in duckdb.sql(sql).fetchall()])

print("soma de nada, pandas:", tempos["tempo"][:0].sum())
sql = "SELECT sum(tempo) FROM tempos WHERE false"
print("soma de nada, SQL:", duckdb.sql(sql).fetchall()[0][0])
```
:::

| Pergunta | pandas | SQL |
|---|---|---|
| duas chaves ausentes formam par na junção? | sim | não |
| a chave ausente vira um grupo? | não, por padrão | sim |
| soma de nenhuma linha | 0 | `NULL` |

Repare que a diferença se inverte. No `merge`, a documentação avisa que as ausências se encontram, ao contrário do SQL [@pandasmerge]. No `groupby`, é o pandas que as deixa de fora. Quem traduz uma consulta de um lado para o outro precisa conferir as duas pontas.

O risco cresce com a repetição. Se 200 vendas e 300 cadastros estão sem código, o `merge` por esse código cria $200 \times 300 = 60.000$ linhas, cada uma ligando uma venda a um cadastro que nada tem com ela. O `validate="many_to_one"` da aula pega esse caso, porque a ausência também conta como chave repetida. O teste `len(juntos) == len(tempos)` pega também.

## Linha 10: a ordem faz parte da resposta
O resultado do filtro manteve Caio com o rótulo 2, na ordem original. Parece natural, e tem consequência: operações que se podem trocar de lugar em um banco não se podem trocar aqui. Petersohn dá como exemplo a escolha de linhas pela posição [@petersohn2021, p. 31]. `head(2)` antes de um filtro e depois dele são perguntas diferentes. O exercício 6 acha a condição exata em que dão o mesmo resultado.

Isso limita quem quer acelerar o pandas. Um banco reorganiza a consulta à vontade, porque ninguém prometeu ordem. Um sistema que imita o pandas precisa carregar a ordem junto. A proposta de Petersohn é adiar: guardar a ordem como informação e só ordenar o que a pessoa for olhar, em geral o começo e o fim da tabela [@petersohn2021, p. 31].

## Mais de duzentos métodos, quatorze operações
Decorar o pandas é uma tarefa sem fim: o DataFrame tinha mais de 200 operações em 2020. Petersohn e colegas mostraram que um núcleo de quatorze dá conta da maior parte. Dez vêm dos bancos: escolher linhas, escolher colunas, juntar, agrupar, ordenar e outras. Quatro são próprias do DataFrame: trocar linhas por colunas, aplicar uma função a cada linha, transformar uma coluna em rótulo e transformar o rótulo em coluna [@petersohn2020, p. 6 a 8 da versão aberta]. Os autores não afirmam que o conjunto seja mínimo.

As duas últimas são `set_index` e `reset_index`, e nelas está o que o SQL não faz: um **dado** passa a ser **nome**. É assim que uma tabela comprida vira uma larga, com um mês em cada coluna, sem que ninguém liste os meses antes.

::: experimento Ida e volta não devolve a mesma tabela
```python rodar
import pandas as pd

vendas = pd.DataFrame(
    {
        "ano": [2025, 2025, 2026],
        "mes": ["jan", "fev", "jan"],
        "total": [10, 20, 30],
    }
)
larga = vendas.set_index(["ano", "mes"])["total"].unstack()
print(larga)
volta = larga.stack().rename("total").reset_index()
print(volta)
```
:::

A volta trouxe quatro linhas, e a original tinha três. Fevereiro de 2026 apareceu, com ausência no total, e os inteiros viraram decimais por causa dela. A tabela larga precisa de uma célula para cada combinação de ano e mês. Com $r$ anos, $c$ meses e $n$ pares sem repetição, ela inventa $rc - n$ células: aqui, $2 \times 2 - 3 = 1$.

Às vezes a célula nova é a informação que faltava: em fevereiro de 2026 ninguém registrou venda. Às vezes é só um mês que ainda não aconteceu. A tabela larga mostra os dois casos do mesmo jeito, e quem lê decide. Guarde a comprida e gire só para apresentar.

# quebre
## Uma coluna colada pelo rótulo pode embaralhar a tabela
O erro da aula perdia o valor. Este guarda o valor no lugar errado. Alguém ordenou os tempos, numerou os lugares e trouxe a coluna de volta.

::: experimento Quem chegou em primeiro?
```python rodar
import pandas as pd

provas = pd.DataFrame({"atleta": ["Ana", "Bia", "Caio"], "tempo": [61, 60, 58]})
fila = provas.sort_values("tempo").reset_index(drop=True)
fila["lugar"] = ["1º", "2º", "3º"]

provas["lugar"] = fila["lugar"]
print(provas)

chave = fila[["atleta", "lugar"]]
certo = provas.drop(columns="lugar").merge(chave, on="atleta", how="left", validate="one_to_one")
print(certo)
```
:::

A primeira tabela dá o primeiro lugar a Ana, a mais lenta das três. O `reset_index` criou rótulos novos, 0, 1 e 2, e a tabela original também tinha 0, 1 e 2. Os rótulos combinaram, e o pandas fez exatamente o que promete. Só que o 0 de uma quer dizer "a mais rápida", e o 0 da outra, "a primeira linha do arquivo".

Não há aviso, ausência nem linha a mais. Contar linhas não pega o defeito. O que pega é juntar por uma chave que tenha sentido, como na segunda tabela, ou conferir uma regra do assunto: o primeiro lugar precisa ser do menor tempo.

A regra geral desta aula: **atribua coluna entre tabelas só quando as duas vêm da mesma, sem `reset_index` no caminho**. No resto, use `merge` com `validate`.

## Quatorze linhas mudadas à mão
Gravar um valor com `.loc` leva segundos. Dizer por que ele mudou leva mais, e quase nunca há quem peça. A cidade, as pessoas e os números desta cena são fictícios.

Uma cidade paga quatro oficinas pelos consertos das bicicletas compartilhadas, a R\$ 40 cada um. Todo dia 5, Zuleica abre um caderno de código, roda as células e envia o total. Em outubro, foram 2.310 consertos. Breno, que chegou há um mês, recebeu a tarefa de fazer aquilo rodar sozinho à noite. Ele executou o caderno de cima a baixo e obteve 2.367.

A diferença estava em uma célula que não rodava mais, com quatorze linhas como esta, mostrada aqui só para leitura:

```python
ordens.loc[118, "consertos"] = 8
```

Breno escreveu no canal do time: "achei a gambiarra, o total de outubro está errado em 57". Nilza, que cuida do contrato, leu aquilo com o pagamento já autorizado. Zuleica não respondeu até o fim da tarde.

### O que cada um sabia
Zuleica não tinha inventado nada. Nilza ligava, dizia que uma oficina tinha cobrado o mesmo conserto duas vezes, e pedia para corrigir antes do fechamento. O que ela temia era a leitura que a mensagem convidava a fazer: que ela mexia no número da prefeitura.

Nilza também tinha razão no principal. Havia cobrança repetida. O contrato não dizia como contestar, e o jeito que ela achou de não pagar duas vezes foi o telefone.

Breno estava certo na conta e errado na palavra. Um programa que só dá o resultado se alguém lembrar de rodar uma célula apagada não pode ir para a madrugada. "Gambiarra", no canal de todos, disse outra coisa.

Faltava quem não estava na conversa. Otávio é dono de uma das oficinas. Ele recebia 12 consertos a menos do que tinha cobrado e nunca soube por quê.

Breno e Zuleica sentaram com as quatorze linhas. Nove tinham um e-mail de Nilza, somando 38 consertos. Cinco, com 19, não tinham registro. E uma dessas cinco tinha acertado a oficina errada. O 118 era o número da linha no arquivo do dia. Em outubro, o arquivo veio em outra ordem, e a correção pensada para uma oficina tirou 4 consertos de outra.

### Três fechamentos possíveis
| Caminho | A favor | O preço |
|---|---|---|
| Pagar 2.367, o que o arquivo diz | qualquer pessoa refaz a conta | R\$ 2.280 a mais, parte deles por consertos cobrados em dobro |
| Pagar 2.310, como já estava | o prazo é cumprido e ninguém se expõe | cinco descontos que ninguém sabe explicar, um deles na oficina errada |
| Aplicar as nove com registro e pagar 2.329; as outras cinco vão para verificação | cada desconto tem motivo, e a oficina pode contestar | até R\$ 760 pagos que talvez não fossem devidos, e três dias de atraso |

Escolheram o terceiro. O atraso caiu sobre as quatro oficinas, inclusive as que não tinham nada a ver com o problema. Nilza precisou ligar para Otávio e contar que descontava sem avisar, e a conversa foi ruim. Breno corrigiu a frase no mesmo canal em que a tinha escrito: "o total estava certo para o que foi pedido à Zuleica; o que falta é registrar os pedidos".

As correções viraram uma tabela. Cada uma aponta a ordem de serviço, e não a linha. Traz o valor que esperava encontrar, o novo, quem pediu e o motivo.

::: experimento Corrigir com registro
Quatro ordens e duas correções inventadas. A segunda esperava achar 8 consertos, e a ordem tem 6.
```python rodar
import pandas as pd

ordens = pd.DataFrame(
    {
        "ordem": ["A7", "B2", "C9", "D4"],
        "oficina": ["Pedal", "Corrente", "Pedal", "Corrente"],
        "consertos": [12, 9, 15, 6],
    }
)
correcoes = pd.DataFrame(
    {
        "ordem": ["A7", "D4"],
        "de": [12, 8],
        "para": [8, 5],
        "quem": ["Nilza", "Nilza"],
        "motivo": ["cobrança repetida", "sem registro"],
    }
)

t = ordens.merge(correcoes, on="ordem", how="left", validate="one_to_one")
vale = t["de"] == t["consertos"]
recusada = t["de"].notna() & ~vale
t["final"] = t["consertos"].where(~vale, t["para"]).astype(int)
print(t[["ordem", "consertos", "final", "motivo"]])
print("recusadas:", t.loc[recusada, "ordem"].tolist())
print("antes:", t["consertos"].sum(), " depois:", t["final"].sum())
```
:::

A `A7` foi corrigida. A `D4` foi **recusada**: o valor de partida não é mais o que alguém viu quando pediu a mudança. A coluna `de` é a parte que protege. Sem ela, a correção cairia sobre um dado que já mudou. E o número da ordem não muda quando o arquivo vem em outra sequência.

### O que a pesquisa ajuda a enxergar
Samir Passi e Steven Jackson passaram seis meses em uma empresa, com um deles trabalhando na equipe de dados. Uma das cenas é parecida. Um cientista de dados achou estranho que mais de 50 mil pessoas com renda alta pedissem um empréstimo para quem tem crédito ruim, e quis limpar aquilo como ruído. Dois diretores o impediram: renda alta e dívida andam juntas mais do que ele supunha [@passi2018, p. 14 da versão aberta]. Quem escreve o código vê o valor estranho. Quem conhece o assunto sabe se ele é erro. Uma correção honesta precisa dos dois, e de um lugar onde o motivo fique escrito.

É uma empresa só, dos Estados Unidos, e o estudo não mede com que frequência isso acontece. Também não diz que uma tabela de correções resolve. Essa parte é proposta da aula. E ela tem um limite: a tabela mostra quem pediu, e não prova que o pedido era justo.

::: exercicio Escreva a mensagem que Breno devia ter mandado
Você acaba de achar as quatorze linhas. O pagamento sai amanhã. Escreva, em até seis frases, o que manda, a quem e por qual canal.
:::
::: solucao
Uma versão, só para Zuleica: "Oi, Zuleica. Rodei o caderno de outubro do começo e deu 2.367, e o enviado foi 2.310. A diferença são quatorze linhas ajustadas com `.loc`, e imagino que cada uma tenha um motivo que eu não conheço. Você tem quinze minutos hoje para me contar de onde vieram? Pergunto hoje porque o pagamento sai amanhã, e, se alguma não tiver registro, a Nilza precisa decidir antes. Não falei com mais ninguém ainda."

**Correção, de 0 a 5.** Vai primeiro a quem fez, em particular (1). Dá os dois números e onde está a diferença (1). Supõe um motivo, sem afirmar que está certo (1). Diz o prazo e quem decide se a dúvida continuar (1). Não esconde o achado para poupar alguém: se Zuleica não responder a tempo, o aviso a Nilza sai do mesmo jeito (1).
:::

**Um degrau acima.** Uma principal repara que as quatorze linhas são um processo de contestação sem nome, e o leva para onde ele deveria morar: um registro que a oficina também vê, com prazo para responder. Uma diretora olha para o que cobrou. Zuleica era medida por fechar no dia 5, e fechava. Ninguém perguntou em dois anos quantas linhas ela mudava para conseguir, e o silêncio foi lido como sinal de que estava tudo bem.

## Rodar até o fim não é o mesmo que repetir o número
O caderno de Zuleica não é exceção. João Felipe Pimentel, da Universidade Federal Fluminense, e colegas estudaram cerca de 1,4 milhão de cadernos públicos [@pimentel2019, p. 1]. Entre os que tinham ordem de execução clara, 36,36% mostravam células rodadas fora da sequência da página [@pimentel2019, p. 6]. Eles tentaram executar 863.878 [@pimentel2019, p. 7].

```svg alt="Três barras: 863.878 cadernos executados, 24,11% terminaram sem erro e 4,03% deram o mesmo resultado" legenda="Compare a segunda barra com a terceira. Rodar até o fim é uma prova bem mais fraca do que repetir o número."
<svg viewBox="0 0 400 212" font-family="system-ui"><rect width="400" height="212" fill="#0f1419"/><text x="14" y="28" fill="#e6edf3" font-size="15" text-anchor="start">Cadernos que a equipe tentou executar</text><rect x="14" y="38" width="372" height="26" rx="5" fill="#17202c"/><rect x="14" y="38" width="372" height="26" rx="5" fill="#6aaeff"/><text x="300" y="57" fill="#0f1419" font-size="15" text-anchor="start" font-weight="700">863.878</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M14 51H284"/></circle><text x="14" y="94" fill="#e6edf3" font-size="15" text-anchor="start">Terminaram sem erro</text><rect x="14" y="104" width="372" height="26" rx="5" fill="#17202c"/><rect x="14" y="104" width="89.7" height="26" rx="5" fill="#facc15"/><text x="113.7" y="123" fill="#facc15" font-size="16" text-anchor="start" font-weight="700">24,11%</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.7s" repeatCount="indefinite" path="M14 117H103.7"/></circle><text x="14" y="160" fill="#e6edf3" font-size="15" text-anchor="start">Deram o mesmo resultado</text><rect x="14" y="170" width="372" height="26" rx="5" fill="#17202c"/><rect x="14" y="170" width="15" height="26" rx="5" fill="#34d399"/><text x="39" y="189" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">4,03%</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3.0s" repeatCount="indefinite" path="M14 183H29"/></circle></svg>
```

De cada cem, 24 terminaram, e 4 deram o mesmo resultado [@pimentel2019, p. 8]. As falhas mais comuns foram dependência ausente, estado escondido e arquivo que só existia na máquina de quem escreveu.

O número pede ressalvas. São cadernos públicos, e uma busca por palavras como "curso" e "lição" achou 21,83% que parecem exercício, sem intenção de durar [@pimentel2019, p. 9]. Só 13,72% declaravam as bibliotecas de que precisavam [@pimentel2019, p. 7]. E a equipe seguiu a ordem em que as células tinham sido rodadas, e não a da página, o que pode ter causado parte das falhas [@pimentel2019, p. 8]. Um estudo posterior, só com cadernos ligados a artigos de biomedicina, chegou a um quadro parecido: de 10.388 com as dependências instaladas, 1.203 rodaram sem erro, e 879 deram resultado idêntico [@samuel2024, resumo].

Outra equipe, da Bahia e de Pernambuco, com um colega da Califórnia, classificou defeitos em projetos com cadernos. Nos repositórios, o efeito mais comum foi o programa rodar e fazer a coisa errada: 57,3% dos casos [@santana2024, p. 15 da versão aberta]. Em um site de perguntas, a mesma categoria ficou em 13,5%. A diferença combina com o que vimos em "Preveja": o erro que avisa vira pergunta, e o que não avisa espera alguém achar.

O teste que vale para o seu caderno cabe em uma frase: reinicie, rode tudo de cima a baixo e compare o número com o que você enviou.

## Quando o pandas é a ferramenta errada
Angelo Mozzillo e colegas compararam o pandas com outras seis bibliotecas em quatro conjuntos de dados, com programas tirados de cadernos bem votados. Até cerca de 500 mil linhas, os tempos foram parecidos, e eles concluem que trocar de biblioteca pode não valer o trabalho. Acima de 20 milhões, recomendam outra. Nenhuma ganhou em tudo [@mozzillo2023, p. 11 e 12].

| Sinal | Caminho |
|---|---|
| os dados não cabem na memória com folga | [aula:duckdb], ou ler em pedaços com cuidado |
| a pergunta é uma junção e um resumo | SQL, perto de onde o dado mora |
| várias pessoas gravam ao mesmo tempo | um banco: [aula:mvcc] |
| o programa roda toda noite e alguém depende dele | tipos declarados, testes e contrato, em pandas ou não |
| exploração, com tabela que cabe e passos em Python | pandas |

Trocar de biblioteca tem custo escondido. Em uma amostra de 20 cadernos, 30% deixaram de rodar quando o pandas foi substituído pelo Modin, que se apresenta como compatível, e o pico de memória subiu 53 vezes na média [@baziotis2024, p. 4]. Quem mediu tinha uma proposta concorrente, e as versões já mudaram. A lição que fica é de método: teste a troca com o *seu* programa antes de prometer o ganho.

# agora
## Exercícios, do básico ao de qualificação
::: exercicio 1. Preveja o tipo
Diga o tipo que `read_csv` escolhe para cada coluna: (a) `3, 5, 8`; (b) `3, vazio, 8`; (c) `3, 5.0, 8`; (d) `3, 5, oito`; (e) `vazio, vazio`.
:::
::: solucao
(a) `int64`. (b) `float64`, por causa da ausência. (c) `float64`: um valor com ponto leva todos. (d) `str`: um texto leva todos, e nenhuma conta funciona até você decidir o que fazer com `oito`. (e) `float64`: a ausência sozinha já exige o segundo degrau, embora ninguém saiba o que a coluna deveria guardar.
:::

::: exercicio 2. Conte antes de somar
Uma coluna tem os rótulos `x, x, y`. A outra, `x, y, y, z`. Quantas linhas tem a soma, e quantas são `NaN`? Suponha que nenhum valor falte.
:::
::: solucao
Pelo teorema: $x$ dá $2 \times 1 = 2$, $y$ dá $1 \times 2 = 2$ e $z$ dá 1. São 5 linhas. Só a de $z$ é `NaN`, porque falta do lado esquerdo.
:::

::: exercicio 3. Prove o `assert` da aula
Mostre que, se a tabela da direita não repete chave, `merge(how="left")` devolve exatamente a quantidade de linhas da esquerda. Depois diga o que o `assert` sobre o tamanho não garante.
:::
::: solucao
Cada linha da esquerda, com chave $k$, gera uma linha por par encontrado na direita, ou uma linha com ausências se não houver par: $\max(1, r(k))$ linhas, em que $r(k)$ é quantas vezes $k$ aparece na direita. Sem repetição, $r(k) \in \{0, 1\}$, e o máximo é sempre 1. Somando sobre a esquerda, sai o tamanho dela.

O `assert` não garante que houve par. Se todas as chaves da direita estiverem escritas de outro modo, com um espaço no fim, o tamanho continua certo e a coluna nova vem toda ausente. Conte também as ausências que a junção criou, ou use `indicator=True`.
:::

::: exercicio 4. Média em pedaços
O arquivo não cabe na memória, e você o lê em partes. Por que guardar a média de cada parte não serve? O que guardar? E para a mediana?
:::
::: solucao
As partes podem ter quantidades diferentes de valores, e a média das médias dá o mesmo peso a todas. Guarde a soma e a quantidade.
```python rodar
import io

import pandas as pd

texto = "tempo\n61\n60\n58\n\n59\n64\n"
soma = quantos = 0
medias = []
partes = pd.read_csv(io.StringIO(texto), chunksize=4, skip_blank_lines=False)
for parte in partes:
    soma += parte["tempo"].sum()
    quantos += parte["tempo"].count()
    medias.append(parte["tempo"].mean())
print("certa:", round(soma / quantos, 3))
print("média das médias:", round(sum(medias) / len(medias), 3))
```
A mediana não tem um resumo pequeno que se possa juntar. Ela exige guardar os valores, contar quantas vezes cada um aparece, se forem poucos, ou aceitar uma aproximação. A aula [aula:groupby] explica quais resumos se juntam e quais não.
:::

::: exercicio 5. Vai caber?
Uma tabela tem 10 milhões de linhas, seis colunas `int64` e duas de texto curto, com cerca de 12 bytes por linha em `str`. O programa cria três tabelas intermediárias do mesmo tamanho e dá um nome a cada uma. Estime a memória. Depois proponha duas reduções. Os textos têm menos de 100 valores diferentes.
:::
::: solucao
Os inteiros ocupam $10^7 \times 6 \times 8 = 480$ MB. Os textos, $10^7 \times 2 \times 12 = 240$ MB. São 720 MB por tabela. Com a original e três intermediárias nomeadas, 2,88 GB, sem contar o que cada operação usa por dentro.

Primeira redução: `category` nos textos, que passa a cerca de 1 byte por linha. A tabela cai para uns 500 MB. Segunda: reusar o nome, ou encadear os passos, para que cada intermediária seja descartada quando a seguinte fica pronta. O pico fica perto de duas tabelas, cerca de 1 GB. Se os passos só acrescentam colunas, a cópia na escrita já evita parte da conta, porque as colunas intocadas são divididas.
:::

::: exercicio 6. Quando dá para trocar a ordem?
Seja `head(k)` ficar com as $k$ primeiras linhas, e $F$ um filtro que olha uma linha de cada vez. Ache a condição sobre a tabela para que filtrar e depois aplicar `head(k)` dê o mesmo que o contrário, para *todo* $k$. Prove.
:::
::: solucao
**Condição:** as linhas que passam no filtro ocupam as primeiras posições, sem buraco entre elas.

**Se a condição vale.** Passam as $p$ primeiras. Nos dois sentidos ficam as $\min(k, p)$ primeiras linhas.

**Se não vale.** Existe uma linha que não passa antes de alguma que passa. Seja $i$ a posição da primeira que não passa. Antes dela há $i - 1$ linhas, todas aprovadas, e depois dela há ao menos uma aprovada. Tome $k = i$. Cortar primeiro e filtrar depois deixa $i - 1$ linhas. Filtrar primeiro deixa ao menos $i$ aprovadas, e o corte fica com $i$. Os resultados têm tamanhos diferentes.

Com os tempos da aula, 61, ausente e 58, o filtro `< 60` só aprova a terceira. `head(2)` antes do filtro devolve nada; depois, devolve Caio. A condição vale quando a tabela está ordenada pela própria coluna do filtro, e é por isso que ordenar antes de pegar o começo é uma pergunta bem formada.
:::

::: exercicio 7. A troca que parece perfeita
Nível de qualificação. Um otimizador troca `s.sort_values().head(5)` por `s.nsmallest(5)`, que não ordena tudo. O sistema de Baziotis e colegas tem essa regra, e a condição que ele confere é que `s` seja uma `Series` [@baziotis2024, p. 8]. Em que sentido os dois programas são equivalentes? Dê a condição que falta, ou mostre que nenhuma falta.
:::
::: solucao
Depende do que se chama de resultado: os valores ou a `Series` inteira, com os rótulos.

**Os valores são sempre iguais**, se todos podem ser comparados e nenhum falta. Os cinco menores de uma lista, com repetição e em ordem crescente, formam uma sequência única. Qualquer algoritmo correto chega a ela.

**Os rótulos podem diferir quando há empate.** Se seis linhas têm o menor valor, alguma fica de fora, e os dois métodos podem discordar sobre qual. `nsmallest` promete ficar com as primeiras que aparecem [@pandasnsmallest]. `sort_values` usa por padrão um algoritmo que não promete manter a ordem dos empates; só `mergesort` e `stable` prometem [@pandassort].

```python rodar
import random

import pandas as pd


def comparar(vezes, kind):
    sorteio = random.Random(1)
    valores = rotulos = True
    for _ in range(vezes):
        s = pd.Series(sorteio.choices(range(6), k=60))
        a = s.sort_values(kind=kind).head(5)
        b = s.nsmallest(5)
        valores &= a.tolist() == b.tolist()
        rotulos &= a.index.tolist() == b.index.tolist()
    return valores, rotulos


print(
    "padrão: valores e rótulos iguais?",
    comparar(100, "quicksort"),
)
print("estável: valores e rótulos iguais?", comparar(100, "stable"))
```

Com a ordenação estável, os rótulos também coincidem. A prova: ela ordena pelo par (valor, posição), e `nsmallest` escolhe os menores pelo mesmo par. Sem empate de pares, a ordem é única.

A condição que falta é, então, uma destas: não haver empate na fronteira, a ordenação ser estável, ou ninguém usar os rótulos depois. A última depende do resto do programa. É por isso que o rótulo pesa para quem otimiza: um dado que ninguém pediu precisa ser preservado, porque alguém *pode* olhar para ele. Há ainda uma falha menor: para uma coluna de textos, na versão que usamos, `sort_values` funciona e `nsmallest` dá `TypeError`.

**Critérios.** Separar valor de rótulo (2). Dar o contraexemplo do empate (2). Provar o caso estável (3). Notar que a equivalência depende de quem observa (3).
:::

## Um roteiro de pesquisa que cabe em quatro semanas
**Pergunta.** Em cadernos públicos que usam pandas, com que frequência uma conta entre duas tabelas depende de rótulos criados pelo próprio pandas, e não por quem escreveu?

1. **Semana 1, amostra.** Sorteie 200 cadernos públicos com pandas, com semente e data registradas. Guarde a versão de cada um e a licença. Descarte cópias do mesmo caderno.
2. **Semana 2, instrumento.** Escreva um programa que registre cada alinhamento durante a execução: tamanho dos dois lados, rótulos iguais ou não, repetidos ou não. Teste-o em trechos cuja resposta você conhece.
3. **Semana 3, execução.** Rode os que terminarem, em ambiente isolado, sem rede. Conte os que não rodaram e diga por quê.
4. **Semana 4, leitura.** Duas pessoas leem, sem conversar, 50 alinhamentos sorteados e classificam: intencional, sem efeito, ou suspeito. Meça a concordância antes de discutir.

**Ameaças.** Só entram os cadernos que rodam, e Pimentel e colegas mostram que são minoria. Eles podem ser os mais cuidados, e a taxa de defeito sairia menor que a real. "Suspeito" é juízo de quem lê, e não prova de erro. Caderno público não representa o programa que fecha a conta de uma empresa.

# lembrar
## O que está provado, o que foi medido e o que é escolha
| Afirmação | De que tipo é | Vale quando |
|---|---|---|
| A soma alinhada tem $\sum \max(1,a)\max(1,b)$ linhas | provada, e conferida em sorteios | as listas de rótulos são diferentes |
| O tipo do todo é o maior dos tipos das partes | provada | números e textos comuns, na escada de três degraus |
| Uma ausência leva `int64` a `float64` | documentada, e vista nesta aula | tipos padrão, pandas 3.1.2 |
| Ausências formam par no `merge` | documentada | pandas; o SQL faz o contrário |
| 4,03% dos cadernos repetiram o resultado | medida | cadernos públicos [@pimentel2019] |
| Até 500 mil linhas, a biblioteca pouco importa | medida | quatro conjuntos de dados, em um servidor [@mozzillo2023] |
| "Tenha de 5 a 10 vezes a memória dos dados" | experiência do autor, em 2017 | ordem de grandeza [@mckinney2017] |
| Correção manual com motivo e valor esperado | proposta desta aula | quando alguém responde pelo número |

**Até onde lemos.** Das treze obras de autoria citadas aqui, uma foi lida só no resumo e duas por inteiro, as de McKinney. Das outras dez, lemos partes, e a lista de fontes diz quais.

## Problemas em aberto
::: aberto Ordem sem o preço da ordem
Petersohn lista como desafio um sistema que preserve a ordem que a pessoa vê sem manter ordenado tudo o que ela não vê [@petersohn2021, p. 31 e 32]. *Como investigar:* registrar, em programas reais, quais resultados intermediários alguém olhou, e calcular quanta ordenação era dispensável. *Ameaça:* quem não imprimiu a tabela pode ter dependido da ordem mais adiante. *O que mudaria a conclusão:* achar que quase toda ordenação é usada.
:::

::: aberto Provar que dois programas em pandas são iguais
Trocar um trecho por outro mais rápido exige garantir que nada mudou. Baziotis e colegas lembram que o Python não tem semântica formal e conferem condições durante a execução [@baziotis2024, p. 3]. O exercício 7 mostra que até uma regra curta esconde uma pergunta: igual para quem? *Como investigar:* gerar tabelas pequenas com empates, ausências e rótulos repetidos, e comparar os dois lados de cada regra. *Ameaça:* o sorteio só acha diferenças; não prova que faltam.
:::

::: aberto Um só jeito de dizer "não há valor"
O pandas convive com `NaN`, `NaT`, `None` e `<NA>`, e a documentação avisa que casos do último ainda podem mudar [@pandasmissing]. *Como investigar:* rodar o conjunto de testes de projetos que usam pandas com os tipos anuláveis no lugar dos padrão, e classificar as falhas. *Dado:* projetos abertos com boa cobertura de testes. *Ameaça:* projeto bem testado não representa o caderno sem teste nenhum.
:::

## Como continuar
Leia o artigo de Petersohn e colegas até a seção 4: é a melhor explicação do que um DataFrame é [@petersohn2020]. Depois, as seis páginas de McKinney, para ver quais decisões de 2010 ainda moram na biblioteca [@mckinney2010]. E o texto dele de 2017, raro caso de um autor que lista o que não gosta na própria obra [@mckinney2017].

Antes de seguir, escolha um caderno seu que gerou um número que alguém usou. Reinicie, rode tudo e compare. Se o número for outro, procure as linhas com `.loc` e um valor escrito à mão. Para cada uma, escreva quem pediu e por quê. A que ficar sem resposta é a primeira conversa a marcar.
