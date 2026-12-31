# ideia
## Uma função que se muda um ponto por vez
A primeira passada definiu o armazenamento de objetos como pares de chave e conteúdo. Dá para dizer isso com precisão, e a precisão explica quase todas as surpresas do assunto.

::: definicao Armazenamento de objetos
O balde é uma função $B$ que leva cada chave de um conjunto finito de textos a um conteúdo. As operações são:
- **gravar** $(k, v)$: a função passa a valer $v$ em $k$, e nada muda nas outras chaves;
- **ler** $k$: devolve $B(k)$ ou avisa que $k$ não está no conjunto;
- **apagar** $k$: tira $k$ do conjunto, se estava lá;
- **listar** $p$: devolve, em ordem, as chaves que começam com o texto $p$.
:::

Repare no que **não** aparece. Não há operação que altere um pedaço do conteúdo: quem quer mudar um byte grava o objeto inteiro de novo. Não há operação que mude duas chaves juntas. E não há nada chamado pasta.

O guia do S3 promete as duas metades dessa definição com todas as letras. Mudanças em uma chave são atômicas: quem lê recebe o valor antigo ou o novo, nunca uma mistura. E não existe mudança atômica entre chaves [@s3bemvindo]. Guarde a segunda frase. "Veja rodar" mostra o que ela custa, e [aula:tabelaaberta] é a história de como contorná-la.

## Por que alguém jogaria fora as pastas
Um sistema de arquivos comum guarda uma árvore. Para achar `fotos/2026/coro.jpg`, ele abre a raiz, procura `fotos`, abre, procura `2026`, abre, procura o arquivo. Cada passo é uma consulta. Em troca, renomear `fotos` mexe em um lugar só.

O armazenamento de objetos inverte a troca. A chave inteira é o endereço, e achar é uma consulta. Renomear, em compensação, mexe em cada chave.

| | Árvore de pastas | Mapa de chaves |
|---|---|---|
| achar algo com 10 níveis | 10 passos, ou um cache | 1 passo |
| renomear uma pasta com $n$ arquivos | 1 mudança | ao menos $n$ gravações |
| criar mil arquivos no mesmo lugar, ao mesmo tempo | disputam a mesma pasta | não têm pasta para disputar |
| listar o que há "dentro" | ler a pasta | percorrer um trecho da lista |

A ideia é de pesquisa, dos anos 1990, e mais de dez anos depois ainda procurava adoção ampla na indústria, segundo a equipe da IBM que ajudou a normatizá-la [@factor2006]. Lemos o resumo. O que a tornou comum foi a nuvem.

## A pasta está voltando, por outra porta
Quem analisa dados sente falta da árvore, e os fornecedores a devolveram como opção. No Azure, liga-se um **espaço de nomes hierárquico**, e renomear um diretório vira a atualização de uma entrada. O guia avisa que, uma vez ligado, não se desliga [@azurehns]. O Google oferece baldes em que a pasta existe e se renomeia em uma operação atômica [@gcshns]. A Amazon tem um tipo especial de balde, de uma zona só, com uma operação de renomear **objeto** [@s3renomear].

Então a frase "armazenamento de objetos não tem pasta" vale para o balde comum, e não para todo produto da prateleira. Pergunte qual dos dois você tem antes de repetir a conta desta aula.

E a árvore em escala de nuvem cobra. Pesquisadores e engenheiros do Baidu mediram cinco espaços de nomes reais do serviço da empresa: a profundidade média dos caminhos passava de 10, e a máxima chegava a 95. Só resolver o caminho podia tomar 89% do tempo de uma operação de metadados. No desenho que usavam antes, muitos programas criando diretórios no mesmo lugar derrubavam a vazão em 99,7% [@li2025, p. 928, 931-932]. Eles construíram um sistema novo para isso. Os números são da empresa que o vende.

## Vizinhos com que a chave se confunde
- **Partição de tabela.** `dia=2/` na chave é uma promessa sobre o conteúdo, feita por quem grava. O armazenamento não a conhece. Veja [aula:particao].
- **Classe de armazenamento.** Quanto custa guardar e reler cada objeto está em [aula:classearmaz].
- **Endereço pelo conteúdo.** Alguns sistemas calculam a chave a partir dos bytes. O mesmo arquivo cai sempre no mesmo lugar, e um arquivo mudado ganha outro. Uma dissertação da UnB propôs esse arranjo para os documentos do Tribunal de Contas do Tocantins, para conferir a integridade e evitar cópias repetidas [@ferreira2014, p. 11-12, 23]. No S3, quem escolhe a chave é você.

# imagine
## A chapelaria em que você escreve a ficha
A cena acerta no principal: a ficha inteira é o endereço, e "azul" não é uma sala. Ela engana em quatro pontos.

**Na chapelaria, a atendente dá a ficha. Aqui, quem a escreve é você.** Se duas pessoas escreverem o mesmo texto, o segundo casaco toma o lugar do primeiro, e ninguém é avisado. "Linha a linha" mostra como pedir o aviso.

**Existe uma lista de fichas, e ela está em ordem.** É por isso que "todas as que começam com azul" tem resposta rápida. A sala azul não existe. O trecho azul da lista, sim.

**O casaco sai pronto ou não sai.** Você não troca um botão pelo balcão. Devolve o casaco inteiro com a mesma ficha.

**A ficha circula.** Alguém a copiou em um e-mail, em um relatório, em um cartaz. A chapelaria não sabe quem tem cópias. Quando você muda o texto da ficha, essas pessoas ficam com um papel que não leva a lugar nenhum. É a parte que mais dói, e é assunto de "Quebre de propósito".

# preveja
## A barra que falta traz gente a mais
Uma escola guarda trabalhos por turma. O pedido é "liste a turma 1". Quantos arquivos vêm?

```python rodar
chaves = [
    "turma/1/ana.pdf",
    "turma/1/bia.pdf",
    "turma/10/caio.pdf",
    "turma/11/duda.pdf",
    "turma/2/eva.pdf",
    "Turma/1/fabio.pdf",
]
for prefixo in ("turma/1", "turma/1/"):
    achadas = [c for c in chaves if c.startswith(prefixo)]
    print(f"{prefixo!r:11} {len(achadas)}", achadas)

datas = ["9-abril", "10-abril", "2026-04-09", "2026-04-10"]
print(sorted(datas))
nomes = ["zebra", "água", "Zoe", "abelha"]
print(sorted(nomes, key=lambda n: n.encode("utf-8")))
```

Com o prefixo `turma/1`, vêm quatro: dois da turma 1, um da 10 e um da 11. O serviço não sabe onde termina um número. Ele compara letra por letra. A barra no fim é o que diz "acabou aqui".

O erro aparece em listagem, onde é cômico, e em outros três lugares, onde não é: a rotina que apaga, a regra de permissão e a regra de expiração. Todas usam prefixo.

Repare também em `Turma`, com maiúscula. Para o S3 é outra chave. Quem espera que `turma/1/` traga o trabalho de Fábio vai achar que ele não entregou.

## A ordem é a dos bytes
A segunda metade do programa mostra outra previsão que falha. `10-abril` vem antes de `9-abril`, porque a comparação começa pelo primeiro caractere, e 1 é menor que 9. Escrita como `2026-04-09`, a data fica em ordem, porque todo campo tem tamanho fixo e o maior vem primeiro.

Com letras, a surpresa é outra: `Zoe` vem antes de `abelha`, e `água` vai para o fim. A ordem é a dos bytes em UTF-8. A norma que define o UTF-8 diz que essa ordem coincide com a dos números dos caracteres, e acrescenta que ela quase nunca é a ordem que uma cultura usaria [@rfc3629, seção 1]. Não ordene nomes de pessoas pela chave.

## Sucesso não quer dizer que achou
Três respostas educadas que escondem um engano:

| O que você pede | O que o serviço responde | O que você entende |
|---|---|---|
| listar um prefixo que ninguém usa | sucesso, com lista vazia | "não há dados hoje" |
| apagar uma chave que não existe | sucesso | "apagado" |
| gravar por cima de outra pessoa | sucesso | "guardado" |

A primeira é a mais cara. Alguém renomeia `vendas/` para `vendas-loja/`. A rotina da noite lista `vendas/`, encontra zero arquivos e termina verde. O painel de manhã mostra zero venda, ou, pior, repete o número de ontem. Trate lista vazia como suspeita sempre que o normal for haver algo.

## Gente pensa em pastas
Se a pasta não existe, por que não abandoná-la também na conversa? Porque ela funciona para as pessoas. Bergman e colegas acompanharam o uso de pastas e de etiquetas por 75 pessoas em um serviço de e-mail e 23 em um computador comum. Nos dois casos, as pessoas preferiram pastas, para guardar e para achar. Em uma tarefa controlada, com etiquetas, acharam menos e mais devagar [@bergman2013]. Lemos o resumo, e são arquivos pessoais, não acervos de uma empresa.

O consolo é que não é preciso escolher. O armazenamento guarda chaves, e a tela desenha pastas. O problema começa quando quem usa a tela acredita que renomear ali é barato.

# rodar
## Como uma pasta que não existe é listada depressa
A parte curta disse que o serviço calcula o grupo na hora. Se há dez mil fotos em `fotos/2025/` e `fotos/2026/`, ele leu as dez mil para resumir em duas linhas? Não precisa. A lista está em ordem, e as chaves de um grupo são vizinhas. Achado o grupo, dá para pular para depois dele.

::: experimento Dez mil chaves em três passos
`bisect_left` acha uma posição em lista ordenada cortando-a ao meio, sem percorrê-la.
```python rodar
from bisect import bisect_left


def monta():
    velhas = [f"fotos/2025/{i:04}.jpg" for i in range(4000)]
    novas = [f"fotos/2026/{i:04}.jpg" for i in range(6000)]
    soltas = ["atas/maio.txt", "fotos/capa.jpg"]
    return sorted(velhas + novas + soltas)


chaves = monta()


def depois_de(texto):
    return texto[:-1] + chr(ord(texto[-1]) + 1)


def listar(prefixo, barra):
    objetos, grupos, passos = [], [], 0
    i = bisect_left(chaves, prefixo)
    while i < len(chaves) and chaves[i].startswith(prefixo):
        passos += 1
        resto = chaves[i][len(prefixo) :]
        if barra and barra in resto:
            grupo = prefixo + resto.split(barra)[0] + barra
            grupos.append(grupo)
            i = bisect_left(chaves, depois_de(grupo))
        else:
            objetos.append(chaves[i])
            i += 1
    return objetos, grupos, passos


objetos, grupos, passos = listar("fotos/", "/")
print(objetos, grupos, "em", passos, "passos")
print("sem delimitador:", listar("fotos/", "")[2], "passos")
```
:::

```svg alt="Uma faixa com as chaves em ordem; dois blocos cheios, 2025 e 2026, são pulados por arcos amarelos" legenda="Os riscos são chaves. O programa toca a primeira de cada bloco, anota o grupo e salta para depois dele. O ponto faz o caminho."
<svg viewBox="0 0 400 210" font-family="system-ui"><rect width="400" height="210" fill="#0f1419"/><text x="12" y="24" fill="#a9b7c6" font-size="15" text-anchor="start">a lista em ordem</text><rect x="12" y="70" width="26" height="44" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="25.0" y="136" fill="#a9b7c6" font-size="15" text-anchor="middle">atas</text><rect x="41" y="70" width="140" height="44" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><path d="M57 74V110" stroke="#6aaeff" stroke-width="1.5" opacity=".6"/><path d="M72 74V110" stroke="#6aaeff" stroke-width="1.5" opacity=".6"/><path d="M88 74V110" stroke="#6aaeff" stroke-width="1.5" opacity=".6"/><path d="M103 74V110" stroke="#6aaeff" stroke-width="1.5" opacity=".6"/><path d="M119 74V110" stroke="#6aaeff" stroke-width="1.5" opacity=".6"/><path d="M134 74V110" stroke="#6aaeff" stroke-width="1.5" opacity=".6"/><path d="M150 74V110" stroke="#6aaeff" stroke-width="1.5" opacity=".6"/><path d="M165 74V110" stroke="#6aaeff" stroke-width="1.5" opacity=".6"/><text x="111.0" y="136" fill="#6aaeff" font-size="15" text-anchor="middle">fotos/2025/</text><rect x="184" y="70" width="150" height="44" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><path d="M201 74V110" stroke="#34d399" stroke-width="1.5" opacity=".6"/><path d="M217 74V110" stroke="#34d399" stroke-width="1.5" opacity=".6"/><path d="M234 74V110" stroke="#34d399" stroke-width="1.5" opacity=".6"/><path d="M251 74V110" stroke="#34d399" stroke-width="1.5" opacity=".6"/><path d="M267 74V110" stroke="#34d399" stroke-width="1.5" opacity=".6"/><path d="M284 74V110" stroke="#34d399" stroke-width="1.5" opacity=".6"/><path d="M301 74V110" stroke="#34d399" stroke-width="1.5" opacity=".6"/><path d="M317 74V110" stroke="#34d399" stroke-width="1.5" opacity=".6"/><text x="259.0" y="136" fill="#34d399" font-size="15" text-anchor="middle">fotos/2026/</text><rect x="337" y="70" width="50" height="44" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="362.0" y="136" fill="#facc15" font-size="15" text-anchor="middle">capa</text><path d="M47 66Q118.5 26 190 66" fill="none" stroke="#facc15" stroke-width="3"/><path d="M190 66Q274.5 26 359 66" fill="none" stroke="#facc15" stroke-width="3"/><text x="12" y="172" fill="#e6edf3" font-size="15" text-anchor="start">dez mil chaves, três passos</text><text x="12" y="196" fill="#facc15" font-size="15" text-anchor="start">cada salto pula um grupo inteiro</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M47 66Q118.5 26 190 66Q274.5 26 359 66"/></circle></svg>
```

::: teorema O salto não perde nada
Em uma lista ordenada, as chaves com um mesmo começo $p$ ocupam um trecho contínuo. Por isso, o programa acima devolve todos os objetos e todos os grupos do prefixo, cada um uma vez, e dá um passo por item da resposta.
:::
::: demonstracao
**O trecho é contínuo.** Sejam $a < b < c$ em ordem de caracteres, com $a$ e $c$ começando por $p$. Se $b$ não começasse por $p$, ou $b$ seria um pedaço próprio do começo de $p$, e então $b < a$; ou $b$ diferiria de $p$ em alguma posição, a primeira delas com uma letra menor, e então $b < a$, ou maior, e então $b > c$. Os três casos contrariam $a < b < c$.

**O salto é seguro.** Um grupo $g$ termina na barra. As chaves que começam com $g$ são um trecho contínuo, e o programa vai para a primeira chave que não é menor que "$g$ com a última letra trocada pela seguinte". Toda chave que começa com $g$ é menor que esse texto, e nenhuma chave maior que o trecho e menor que ele existe, porque teria de começar com $g$. Logo o salto cai exatamente no fim do trecho.

**Um passo por item.** Cada volta do laço acrescenta um objeto ou um grupo, e nenhum grupo volta, porque o salto passou por todas as chaves dele.
:::

O programa é um modelo desta aula. O S3 não publica como faz, e o guia afirma o efeito: o total de chaves no balde e o uso de prefixo ou delimitador não afetam muito o desempenho da listagem [@s3listar].

O que afeta é o tamanho da **resposta**. Cada página traz até 1.000 chaves [@s3listar]. Um milhão de chaves são mil páginas, e cada página só pode ser pedida depois da anterior, porque traz a senha para continuar. Com 100 milissegundos por página, um valor inventado, são 100 segundos olhando nomes. Se você souber dividir o prefixo em dez, dá para pedir dez filas ao mesmo tempo.

## Renomear tem um piso, e ele é o número de objetos
::: teorema O preço mínimo de trocar um prefixo
Suponha que cada pedido de gravação ou cópia crie no máximo uma chave, e que cada pedido de exclusão apague no máximo $d$. Trocar o prefixo de $n$ objetos custa ao menos
$$ n + \left\lceil \frac{n}{d} \right\rceil $$
pedidos, e esse número é suficiente.
:::
::: demonstracao
No fim, $n$ chaves novas existem e antes não existiam. Cada pedido cria no máximo uma, então são ao menos $n$. As $n$ antigas precisam sumir, e cada exclusão tira no máximo $d$: são ao menos $\lceil n/d \rceil$. Um pedido não faz as duas coisas. Copiar cada objeto e depois apagar em grupos de $d$ usa exatamente esse total.
:::

O S3 aceita apagar até 1.000 objetos em um pedido [@s3apagar]. O exercício da parte curta apagava um por um. Compare:

| Objetos | Apagando um a um | Apagando em grupos de 1.000 | Pasta de verdade |
|---|---|---|---|
| 3 | 6 | 4 | 1 |
| 1.000 | 2.000 | 1.001 | 1 |
| 1.000.000 | 2.000.000 | 1.001.000 | 1 |

O agrupamento corta quase metade e não muda a natureza do problema. A última coluna explica por que os fornecedores trouxeram a pasta de volta. A cópia tem ainda um limite por objeto: até 5 GB em uma operação atômica; acima disso, é preciso copiar em partes [@s3copiar].

## O que se paga por fingir que há pastas
Programas de análise nasceram em sistemas de arquivos. Gravam em um lugar provisório e, no fim, renomeiam para o definitivo. Sobre objetos, cada fingimento vira pedido.

Vernik e colegas contaram. Um programa Spark com **uma** tarefa, que produz **um** objeto, fazia 48 pedidos com um dos conectores da época e 117 com o outro. O conector que eles propuseram fazia 8, porque grava direto no nome final [@vernik2017, p. 5]. Em cargas que gravam muito, foi até 18 vezes mais rápido [@vernik2017, p. 1]. São medidas dos autores do conector, de 2017, e os outros mudaram desde então.

A lição de projeto sobrevive aos números: **escolha o nome final antes de gravar**. Foi essa a ideia que as tabelas abertas levaram ao limite.

# linhas
## Linha 14: a chave mora em um lugar, e os bytes em outro
`put_object` parece uma ação só. Por dentro, são dois sistemas. Um guarda os bytes. O outro guarda a lista que diz onde os bytes de cada chave estão.

Os autores do nó de armazenamento do S3 descrevem essa divisão. O objeto é cortado em pedaços, e os pedaços são copiados em vários nós. Cada nó é, ele mesmo, um guardador de chave e valor, em que a chave é o número do pedaço. Quem liga o pedido do cliente aos pedaços é um subsistema separado, de metadados [@bornholt2021, p. 2]. O disco de cada nó é dividido em trechos em que só se acrescenta, e um pedaço apagado deixa um buraco que uma limpeza recolhe depois [@bornholt2021, p. 2-3].

```svg alt="À esquerda, uma lista liga cada chave aos números dos seus pedaços; à direita, três discos guardam pedaços numerados, repetidos" legenda="Os pedaços 7 e 12 formam coro.jpg, e cada um está em dois discos. Nenhum disco conhece a palavra fotos. As cópias são um exemplo."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><text x="12" y="24" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">lista de chaves</text><rect x="12" y="36" width="204" height="122" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="22" y="64" fill="#e6edf3" font-size="15" text-anchor="start">…/coro.jpg</text><text x="206" y="64" fill="#facc15" font-size="15" text-anchor="end" font-weight="700">7, 12</text><text x="22" y="100" fill="#e6edf3" font-size="15" text-anchor="start">…/palco.jpg</text><text x="206" y="100" fill="#facc15" font-size="15" text-anchor="end" font-weight="700">3, 9</text><text x="22" y="136" fill="#e6edf3" font-size="15" text-anchor="start">capa.jpg</text><text x="206" y="136" fill="#facc15" font-size="15" text-anchor="end" font-weight="700">5</text><text x="388" y="24" fill="#34d399" font-size="16" text-anchor="end" font-weight="700">discos</text><rect x="262" y="36" width="126" height="34" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="268" y="41" width="34" height="24" rx="4" fill="#facc15"/><text x="285" y="58" fill="#10151c" font-size="15" text-anchor="middle">7</text><rect x="308" y="41" width="34" height="24" rx="4" fill="#33445a"/><text x="325" y="58" fill="#e6edf3" font-size="15" text-anchor="middle">3</text><rect x="348" y="41" width="34" height="24" rx="4" fill="#33445a"/><text x="365" y="58" fill="#e6edf3" font-size="15" text-anchor="middle">5</text><rect x="262" y="78" width="126" height="34" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="268" y="83" width="34" height="24" rx="4" fill="#facc15"/><text x="285" y="100" fill="#10151c" font-size="15" text-anchor="middle">12</text><rect x="308" y="83" width="34" height="24" rx="4" fill="#facc15"/><text x="325" y="100" fill="#10151c" font-size="15" text-anchor="middle">7</text><rect x="348" y="83" width="34" height="24" rx="4" fill="#33445a"/><text x="365" y="100" fill="#e6edf3" font-size="15" text-anchor="middle">9</text><rect x="262" y="120" width="126" height="34" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="268" y="125" width="34" height="24" rx="4" fill="#33445a"/><text x="285" y="142" fill="#e6edf3" font-size="15" text-anchor="middle">3</text><rect x="308" y="125" width="34" height="24" rx="4" fill="#facc15"/><text x="325" y="142" fill="#10151c" font-size="15" text-anchor="middle">12</text><rect x="348" y="125" width="34" height="24" rx="4" fill="#33445a"/><text x="365" y="142" fill="#e6edf3" font-size="15" text-anchor="middle">9</text><path d="M216 60H258M216 60L258 98" stroke="#facc15" stroke-width="2.5" fill="none"/><text x="12" y="186" fill="#6aaeff" font-size="15" text-anchor="start">o nome só existe na lista</text><text x="12" y="210" fill="#34d399" font-size="15" text-anchor="start">os discos guardam pedaços numerados</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M216 60H284"/></circle><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M216 60L258 98H284"/></circle></svg>
```

Isso explica duas coisas da aula. O nome `fotos/2026/coro.jpg` só existe na lista. Os discos nunca o veem, e por isso não haveria pasta para renomear neles. E explica por que renomear **poderia** ser barato: trocar o nome na lista não exige mover byte nenhum. O balde comum não oferece essa operação, e o balde especial da Amazon oferece, para um objeto por vez [@s3renomear]. O preço de copiar é da interface, e não da física.

A mesma equipe conta como confia nesse código. Para cada parte, escreveu um modelo pequeno do comportamento esperado, cerca de 1% do tamanho do original, e compara os dois com sequências sorteadas de operações, inclusive com quedas no meio. Isso segurou 16 defeitos antes da produção [@bornholt2021, p. 2]. O modelo de referência de uma peça complicada, conta o artigo, é um mapa de chaves e valores. É a definição do começo desta aula.

## A leitura forte tem data de nascimento
"Depois de gravar, quem lê vê a versão nova" não foi sempre verdade. O artigo do Stocator, de 2017, dedica seções a se defender de listagens que não mostravam um objeto recém-criado, ou que ainda mostravam um recém-apagado [@vernik2017, p. 4]. Bermbach e Tai mediram esse atraso no S3 ao longo de dois anos e viram o comportamento mudar sem aviso, a ponto de recomendar que se meça sempre [@bermbach2014]. Lemos o resumo.

Hoje o guia promete leitura forte para gravar, apagar e listar, em todas as regiões [@s3bemvindo]. Muito conselho antigo, do tipo "espere alguns segundos antes de listar", envelheceu com essa mudança. Outros continuam: as **configurações** do balde ainda podem demorar a valer, e o mesmo guia avisa disso.

## Duas pessoas, a mesma chave
O guia também diz o que acontece quando duas gravações disputam uma chave: vence a de horário mais recente, e quem quiser outra coisa constrói a própria trava [@s3bemvindo]. Ou usa uma **condição**.

::: experimento Três formas de gravar a mesma reserva
O programa imita, em memória, as respostas que o guia descreve. As gravações acontecem uma depois da outra, sem a disputa real entre máquinas.
```python rodar
from hashlib import md5

balde = {}


def marca(chave):
    if chave in balde:
        return md5(balde[chave].encode()).hexdigest()[:6]
    return None


def gravar(chave, quem, se_ausente=False, se_marca=None):
    if se_ausente and chave in balde:
        return 412
    if se_marca and marca(chave) != se_marca:
        return 412
    balde[chave] = quem
    return 200


r = "reserva.txt"
print("sem condição: ", gravar(r, "Ana"), gravar(r, "Bia"), balde[r])
balde.clear()
print(
    "se não existe:", gravar(r, "Ana", se_ausente=True), gravar(r, "Bia", se_ausente=True), balde[r]
)
visto = marca(r)
print(
    "se não mudou: ", gravar(r, "Caio", se_marca=visto), gravar(r, "Duda", se_marca=visto), balde[r]
)
```
:::

Sem condição, Ana gravou, recebeu sucesso e perdeu a reserva sem saber. Com a condição "só se ainda não existir", que no `boto3` se escreve `IfNoneMatch="*"`, Bia recebe o código 412 e fica sabendo que chegou depois. Com "só se não mudou", ou `IfMatch`, Caio grava só se o objeto ainda for o que ele leu, e Duda, que leu a mesma versão, é recusada.

O guia descreve as duas condições e o resultado em caso de disputa: a primeira gravação que termina vence, e as seguintes recebem 412 [@s3condicional]. Parece pouco. É a peça que permite construir quase todo o resto, e [aula:tabelaaberta] constrói uma tabela com ela.

## No meio da troca, quem lê vê os dois mundos
Trocar um prefixo leva tempo. O que existe se o programa parar na metade?

::: experimento A troca interrompida
```python rodar
def renomear(chaves, de, para, para_em=None):
    loja, pedidos = set(chaves), 0
    for antiga in sorted(c for c in chaves if c.startswith(de)):
        nova = para + antiga[len(de) :]
        for acao in ("copia", "apaga"):
            if pedidos == para_em:
                return loja, pedidos
            if acao == "copia":
                loja.add(nova)
            else:
                loja.discard(antiga)
            pedidos += 1
    return loja, pedidos


chaves = {f"fotos/{i}.jpg" for i in range(4)}
for corte in (None, 3, 4):
    loja, pedidos = renomear(chaves, "fotos/", "imagens/", corte)
    velhas = sum(c.startswith("fotos/") for c in loja)
    print(
        f"parou em {str(corte):>4}: {velhas} em fotos/, "
        f"{len(loja) - velhas} em imagens/, total {len(loja)}"
    )
loja, _ = renomear(chaves, "fotos/", "imagens/", 3)
velhas = {c for c in loja if c.startswith("fotos/")}
fim, pedidos = renomear(velhas, "fotos/", "imagens/")
print("recomeçando:", sorted(fim | (loja - velhas)), pedidos)
```
:::

Parado depois do terceiro pedido, há 3 objetos em um lugar e 2 no outro. São quatro fotos, e quem somar os dois lados conta cinco.

::: teorema Copiar antes de apagar nunca perde
Se cada objeto é copiado para a chave nova e só depois a antiga é apagada, então, em qualquer ponto em que o programa pare, todo conteúdo está em pelo menos uma chave. E recomeçar do zero sobre as antigas que restam termina o serviço.
:::
::: demonstracao
Olhe um objeto. Antes da cópia, a chave antiga existe. Entre a cópia e a exclusão, existem as duas. Depois da exclusão, existe a nova. Em nenhum momento faltam as duas. Ao recomeçar, os que ainda têm a antiga são copiados outra vez, com o mesmo conteúdo na mesma chave nova, o que não muda nada, e então apagados.
:::

A garantia vale se ninguém gravar na chave antiga durante a troca. Se alguém gravar entre a cópia e a exclusão, a gravação dessa pessoa some. Na prática, a troca segura tem três fases: copiar tudo, mudar quem lê e quem grava, e só depois de alguns dias apagar o antigo. O nome sofisticado disso está em [aula:strangler].

# quebre
## O prefixo curto demais apaga o vizinho
A parte curta mostrou o apagar que não apaga nada. O contrário é pior. O programa lista `turma/1`, sem a barra, e apaga tudo o que veio: some também a turma 10 e a 11. Nenhum pedido falha, porque cada chave existia.

Há uma versão extrema. O prefixo vem de uma variável, e a variável chega vazia. Toda chave começa com o texto vazio. A rotina apaga o balde. A aula [aula:custodados] conta um caso real de limpeza que apagou o diretório errado em um supercomputador.

Quatro defesas, da mais barata à mais segura:
1. **Recuse prefixo vazio ou sem barra no fim.** Duas linhas de código, em um lugar só.
2. **Conte antes e pare se passar do esperado.** "Ia apagar 40, achei 4.000" é a melhor mensagem de erro que existe.
3. **Separe listar de apagar.** Grave a lista em um arquivo, deixe alguém olhar, e apague o que está nela, e não o que uma nova listagem trouxer.
4. **Ligue o versionamento.** Apagar passa a esconder, e dá para voltar. Quem ensina a fazer é [aula:s3].

A regra automática de expiração merece a mesma atenção, porque roda sem ninguém olhar. O guia avisa que ela não aceita exceções por prefixo: não dá para dizer "tudo em `fotos/`, menos `fotos/capas/`" [@s3expirar]. E o que ela apaga de um balde sem versões não volta.

## A pasta que é um arquivo vazio
Ao clicar em "criar pasta" na tela da AWS, você grava um objeto de zero byte cuja chave termina em barra [@s3chaves]. Ele não aparece na tela. Aparece para os programas, e estraga três contas: a contagem de arquivos dá um a mais, a rotina que espera um CSV recebe um vazio, e o teste "a pasta tem algo?" responde sim. Filtre chaves que terminam em barra e têm tamanho zero.

Existe o caso inverso, que assusta mais. Uma "pasta" sem esse marcador some da tela quando o último objeto sai dela. Alguém abre um chamado dizendo que a pasta foi apagada. Ninguém a apagou: ela era só o começo comum das chaves que havia.

## O nome que ficou no endereço
O acervo, a cidade, as pessoas e os números desta cena são fictícios.

Barra do Meio é uma vila de pesca. Nos anos 1970, um estudioso, o professor Prado, gravou ali cantos de trabalho, histórias e receitas de remédio. São 240 mil trechos, digitalizados em 2015 e guardados em um balde, com chaves assim:

```text
colecao-prado/1974/rolo-12/faixa-03.wav
```

Em abril, Zélia escreveu ao acervo em nome da associação da vila. Na faixa 3 do rolo 12, quem canta é Dona Ercília, mãe dela. "O nome da minha mãe não está em lugar nenhum. O dele está em 240 mil. Queremos que saia."

Amaro cuida do balde. Olhou para o pedido e fez a conta que você já sabe fazer: 240 mil cópias e 240 exclusões em grupo. Uma tarde de máquina. Respondeu que dava, e quase começou.

Lourdes, que atende pesquisadores, chegou antes. Uma busca em repositórios de universidades tinha achado 1.130 trabalhos que citam o endereço de alguma faixa. Trocada a chave, os 1.130 apontariam para nada. "Tem tese sobre a Barra do Meio feita por gente da Barra do Meio", ela disse. Uma era de uma sobrinha de Zélia.

```svg alt="O endereço antigo, com o nome do colecionador, aponta para um código neutro, que aponta para uma página com o nome de quem canta" legenda="O endereço deixa de dizer quem é quem. Quem diz é a página, e ela pode ser corrigida sem quebrar nada. O ponto segue uma citação antiga."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><rect x="12" y="14" width="376" height="50" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="24" y="45" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">colecao-prado/1974/rolo-12/faixa-03.wav</text><path d="M200 64V88" stroke="#a9b7c6" stroke-width="3" stroke-dasharray="6 4"/><text x="214" y="82" fill="#a9b7c6" font-size="15" text-anchor="start">leva ao novo</text><rect x="100" y="92" width="200" height="42" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="119" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">gravacao/0074-3121</text><path d="M200 134V158" stroke="#a9b7c6" stroke-width="3"/><rect x="12" y="160" width="376" height="76" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="24" y="186" fill="#e6edf3" font-size="15" text-anchor="start">quem canta:</text><text x="24" y="210" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">Ercília, mãe de Zélia</text><text x="24" y="229" fill="#a9b7c6" font-size="15" text-anchor="start">gravado por: Prado</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M200 64V160"/></circle></svg>
```

### O que cada um protegia
Zélia não falava de tecnologia. Falava de quem é dono de uma voz. Ela já tinha ouvido, em 2015, que o nome entraria "na próxima fase".

Lourdes defendia quem citou, e um princípio: referência que se quebra tira a prova do trabalho dos outros. Também defendia dez anos do próprio serviço, e disse isso.

Amaro queria resolver. Percebeu depois que tinha respondido "dá" a uma pergunta que não era só sua.

Otília dirige o acervo. A família de Prado paga parte da manutenção. Ela não contou isso na primeira reunião. Contou na segunda, quando Zélia perguntou por que o assunto parou.

### Endereço não é etiqueta
Tim Berners-Lee escreveu, em 1998, sobre endereços na Web, e o texto parece ter sido feito para esta mesa. Quem muda um endereço nunca sabe quem ficou com o antigo. E quase nada deveria entrar no nome: ele lista autoria, assunto e situação entre as coisas a deixar de fora, porque todas mudam [@bernerslee1998]. É a opinião de quem desenhou o sistema, e não um estudo.

O estrago tem medida em outro lugar. Klein e colegas examinaram mais de um milhão de referências a páginas da Web, tiradas de 3,5 milhões de artigos publicados entre 1997 e 2012. Um em cada cinco artigos tinha ao menos uma referência que não levava mais ao que o autor viu. Entre os artigos que citam a Web, eram sete em dez [@klein2014]. São artigos de ciência, tecnologia e medicina, e sobre páginas comuns.

Do lado de Zélia também há pesquisa. Hannah Turner estudou a história da catalogação em um grande museu de Washington e mostrou como as regras de descrição do século 19 deixaram de fora o saber dos povos de quem os objetos vieram [@turner2015]. Lemos o resumo. A omissão não foi esquecimento de uma pessoa: estava no formulário. Hoje existem etiquetas criadas para que comunidades acrescentem a sua informação ao registro de um acervo que não controlam [@iccrom2025]. Repare no verbo. Elas acrescentam ao **registro**, e não mexem no endereço.

### Três saídas e o que cada uma tira de alguém
| Saída | O que resolve | Quem perde |
|---|---|---|
| Trocar `colecao-prado` por `barra-do-meio` | o nome sai hoje | 1.130 trabalhos; e, no próximo desacordo, tudo de novo |
| Deixar a chave e pôr os nomes certos na página | ninguém quebra | Zélia: o nome de Prado continua em todo endereço copiado |
| Trocar uma última vez por um código sem significado, e manter um redirecionamento | nenhum nome no endereço, e os antigos funcionam | a equipe, que não entende mais nada olhando a chave; e alguém precisa cuidar do redirecionamento para sempre |

Zélia ouviu a terceira e fez a melhor pergunta da tarde: "Então vocês tiram o nome dele e também não põem o nosso?".

Não havia resposta técnica para isso. Um código neutro acaba com a briga pelo endereço e, com ela, com a chance de reparação naquele lugar. O reconhecimento teria de vir de outro. Combinaram o seguinte. A chave vira um código, como `gravacao/0074-3121`. O endereço antigo leva ao novo. A página de cada faixa abre com o nome de quem canta, escrito como a família quiser, e o de Prado passa para "gravado por". A associação decide sozinha o que mostrar, inclusive se uma faixa sai do ar: algumas são rezas que não deveriam ser públicas.

Ficou combinado também quem paga. O redirecionamento entrou no orçamento fixo, com o nome de Lourdes ao lado, porque era a parte que morreria primeiro.

O preço apareceu depressa. Amaro passou meses sem achar nada de olho, e uma tarde apagou o teste errado, porque `0074-3121` e `0074-3112` se parecem. A família de Prado reclamou, e Otília precisou dizer a eles o que tinha evitado dizer à vila. E, das 240 mil faixas, a associação tinha conseguido dar nome a 3.100 no fim do primeiro ano. O resto continua com "voz não identificada", o que é mais honesto do que era antes, e ainda dói.

::: exercicio A pasta com o nome da área
Sua empresa guarda contratos em `juridico-sul/2024/...`. As áreas foram reorganizadas, e "Jurídico Sul" não existe mais. O diretor novo pede que você troque o nome "até sexta". Doze sistemas leem esse prefixo; você sabe quais são sete. Responda em até sete linhas.
:::
::: solucao
Uma versão: "Dá para o nome antigo sumir da tela até sexta, e recomendo não mexer nas chaves. Doze sistemas leem esse prefixo, e hoje só sei dizer quais são sete. Se eu trocar, os outros cinco vão listar zero contratos, sem erro nenhum. Proponho: sexta, a tela mostra o nome novo. Até o fim do mês, ligo o registro de acessos e descubro os cinco. Os contratos novos já entram em `contrato/` com o número, sem nome de área, para a próxima reorganização não custar nada. Se houver um motivo legal para o nome antigo sair da chave, me diga, porque aí o plano muda."

**Correção, de 0 a 5.** Atende ao que a pessoa quer ver na data pedida (1). Explica que a falha seria silenciosa (1). Tem um jeito de descobrir os leitores desconhecidos (1). Tira da chave o que vai mudar de novo (1). Pergunta o que faria o plano mudar (1).
:::

**Um degrau acima.** Uma principal escreve uma regra de uma linha para o acervo e para a empresa: na chave entra o que não muda, e o resto entra em um catálogo. E guarda a lista de quem lê cada prefixo antes de precisar dela. Quem dirige olha para a segunda reunião. O assunto não parou por falta de técnica. Parou porque a dependência de um financiador ficou fora da conversa, e Zélia teve de adivinhar. Dito cedo, era uma restrição. Dito tarde, pareceu um segredo.

::: limite O que esta parte não garante
Os três estudos citados tratam de coisas vizinhas: páginas da Web, arquivos pessoais e catálogos de museu. A ligação com chaves em um balde é desta aula. Não encontramos, nesta busca, uma medida de quantas referências a objetos em nuvem se quebram por troca de chave. Direitos sobre gravações, imagem e saber tradicional pedem quem conheça a lei: a cena não é orientação jurídica.
:::

# agora
## Exercícios, do básico à qualificação
::: exercicio O que a listagem devolve
Um balde tem `a.txt`, `b/1.txt`, `b/2.txt`, `b/c/3.txt`, `bola.txt`. O que devolvem: (a) prefixo `b`, sem delimitador; (b) prefixo `b`, com delimitador `/`; (c) prefixo `b/`, com delimitador `/`?
:::
::: solucao
(a) Quatro objetos: os três de `b/` e `bola.txt`. (b) Um objeto, `bola.txt`, e um grupo, `b/`. Os três de dentro têm uma barra depois do prefixo e viram um grupo só. (c) Dois objetos, `b/1.txt` e `b/2.txt`, e um grupo, `b/c/`.
:::

::: exercicio Quantos pedidos?
Um balde tem 2,5 milhões de objetos sob um prefixo. Quantas páginas de listagem são precisas? Quantos pedidos para trocar o prefixo, com exclusão em grupos de 1.000? E, a 200 cópias por segundo, quanto demora?
:::
::: solucao
2.500 páginas. Cópias: 2.500.000. Exclusões: 2.500. Total de escrita: 2.502.500 pedidos. A 200 cópias por segundo, 12.500 segundos, perto de três horas e meia, só para copiar. O ritmo é inventado. Durante todo esse tempo existem dois mundos.
:::

::: exercicio Apagar antes de copiar
Uma colega propõe economizar espaço: ler o objeto para a memória, apagar o antigo e gravar o novo. Mostre em que ponto uma queda perde dados e diga o que muda se o balde tiver versionamento.
:::
::: solucao
Entre a exclusão e a gravação, o conteúdo existe só na memória do programa. Se ele cair ali, acabou. O teorema da aula depende de haver sempre uma chave com o conteúdo, e aqui há um intervalo sem nenhuma. Com versionamento, a versão antiga continua guardada, e a perda vira trabalho de recuperação. O espaço economizado também desaparece, porque a versão antiga ocupa lugar.
:::

::: exercicio Uma expiração que não sai como se pensa
Você quer apagar os registros de `logs/` com mais de 30 dias e manter para sempre `logs/auditoria/`. A regra de expiração usa prefixo e não aceita exceção. Dê duas soluções e o custo de cada uma.
:::
::: solucao
**Separar pelo nome:** gravar a auditoria fora de `logs/`, em `auditoria/`. O custo é mudar quem grava, e mover o que já existe. **Marcar os objetos:** pôr uma etiqueta "descartável" nos registros comuns e fazer a regra valer para a etiqueta. O custo é que todo programa que grava precisa lembrar da etiqueta, e o esquecimento falha para o lado seguro: guarda demais.

A primeira é mais robusta, porque o nome não se esquece. Não vale: criar uma regra separada para cada outra subpasta. No dia em que surgir uma pasta nova, ninguém lembrará.
:::

::: exercicio Trechos contínuos e o seu contrário
O teorema mostra que as chaves com um mesmo **começo** são vizinhas. Mostre, com um exemplo, que as que têm um mesmo **fim** não são. O que isso diz sobre listar "todos os `.csv`"?
:::
::: solucao
`a.csv`, `b.txt`, `c.csv`: a primeira e a terceira terminam igual, e há outra no meio. Não há trecho a que pular. Para achar todos os `.csv`, o serviço ou o seu programa precisa olhar todas as chaves. Se essa pergunta é comum, ponha o formato no começo da chave ou mantenha um catálogo à parte. É a mesma conversa de [aula:indice]: a ordem responde bem a uma pergunta.
:::

::: exercicio Nível de qualificação: desenhe as chaves
Uma rede de clínicas vai guardar 40 milhões de imagens de exame. As leituras são por paciente, na consulta. Um relatório mensal percorre tudo o que entrou no mês. A lei pode exigir a retirada das imagens de uma pessoa. Clínicas entram e saem da rede. Pacientes trocam de número de cadastro quando duas fichas são unidas. Proponha a chave e o que fica fora dela.
:::
::: solucao
**O conflito.** Agrupar por paciente serve à consulta e à retirada, e obriga o relatório a percorrer tudo. Agrupar por mês serve ao relatório, e espalha o paciente. Nenhuma chave faz os dois.

**Uma resposta defensável.** Chave: `exame/<código do exame>`, em que o código é gerado uma vez e não diz nada. Um catálogo em banco guarda exame, paciente, clínica, data e chave. A consulta e a retirada perguntam ao catálogo pelo paciente; o relatório pergunta pela data. Unir duas fichas muda uma linha do catálogo e nenhuma imagem. O nome da clínica e o do paciente ficam fora da chave: a clínica muda, e chave aparece em registros e endereços copiados, onde dado pessoal não deve estar.

**Outra.** Chave `paciente/<código interno>/<exame>`, com um código de paciente que não é o do cadastro. Funciona sem catálogo na consulta, o que ajuda se ele cair. Perde na união de fichas, que passa a mover objetos, e no relatório, que precisa de uma lista à parte.

**O preço da primeira.** O catálogo vira peça crítica. Sem ele, 40 milhões de imagens são anônimas. Precisa de cópia e de uma conferência periódica: chaves sem linha no catálogo e linhas sem chave.

**Correção, de 0 a 10.** Mostra que as duas leituras brigam (2). Deixa fora da chave o que muda, com o motivo (2). Trata a união de fichas (1). Trata a retirada, inclusive versões antigas e cópias (2). Assume o custo do catálogo e o protege (2). Não põe dado pessoal na chave (1).
:::

## Uma pesquisa que cabe em um mês
**Pergunta.** Que parte da informação contida nas suas chaves já deixou de ser verdade?

**Método.** Sorteie 300 chaves de um balde com mais de dois anos. Para cada pedaço entre barras, anote o que ele afirma: área, sistema, projeto, data, situação. Pergunte a quem conhece se ainda é verdade.

**Dado.** A parcela de pedaços falsos, por tipo e por idade.

**Ameaças.** Quem responde pode não saber que a área mudou de nome. Um balde só não representa os outros. E "falso" tem graus: `final-v2` já nasceu duvidoso.

**O que fazer com o resultado.** Se área e projeto envelhecem depressa e data não, você tem um argumento medido para a regra do que entra na chave.

# lembrar
## O que é prova, o que foi medido e o que é escolha
| Afirmação | De que tipo é |
|---|---|
| Chaves com o mesmo começo são vizinhas, e dá para pular um grupo | provado nesta aula |
| Trocar um prefixo custa ao menos uma gravação por objeto | provado, se cada pedido cria no máximo uma chave |
| Copiar antes de apagar nunca perde | provado, se ninguém grava no meio |
| A leitura é forte e a mudança vale por chave | promessa do fornecedor [@s3bemvindo] |
| Evitar a renomeação reduziu de 117 para 8 os pedidos | medido por quem fez a ferramenta, em 2017 [@vernik2017] |
| Uma árvore em escala de nuvem cobra na busca e na disputa | medido por quem opera uma [@li2025] |
| Deixar o significado fora da chave | escolha: ganha estabilidade e perde legibilidade |

**Até onde lemos.** Das 22 obras desta aula, quatro foram vistas só no resumo: Factor, Bergman, Bermbach e Turner. As páginas de documentação foram lidas em 30 de dezembro de 2026 e mudam sem aviso.

::: debate Devolver a pasta ou aprender a viver sem ela?
**Devolver.** A Microsoft argumenta que programas de análise gravam em um lugar provisório e renomeiam, e que sem diretório de verdade essa troca pode demorar mais do que a própria análise [@azurehns]. O Baidu construiu um sistema para ter as duas coisas em bilhões de objetos [@li2025].

**Viver sem.** Vernik e colegas respondem pelo outro lado: o problema é o hábito de renomear, e não a falta da pasta. Grave direto no nome final [@vernik2017]. As tabelas abertas seguem esse caminho.

**O que decide.** Se você controla os programas que gravam, mude o hábito. Se precisa rodar programas antigos que renomeiam, a pasta de verdade compra tempo. No Azure, leia antes a frase sobre não poder desligar.
:::

## Perguntas em aberto
::: aberto Quanto custa manter a árvore
Li e colegas mostram um ponto em que a árvore funciona, com um servidor de índice por espaço de nomes [@li2025, p. 928]. **Falta** uma comparação independente, com preço, entre a árvore e a lista plana na mesma carga. **Método:** a mesma sequência de operações nos dois modos de um fornecedor. **Ameaça:** licenças que proíbem publicar testes.
:::

::: aberto Referências que sobrevivem à troca
Klein e colegas mediram a perda para páginas da Web [@klein2014]. **Pergunta:** e para dados em nuvem citados em artigos e relatórios? **Dado:** endereços de baldes públicos em textos de várias idades. **Medida:** responde, responde com outro conteúdo, não responde. **Ameaça:** só se veem baldes públicos.
:::

## Para onde levar isto
- Em [aula:particao], quantos objetos criar e de que tamanho.
- Em [aula:tabelaaberta], como uma lista em um arquivo substitui a troca de nomes.
- Em [aula:s3], versões, exclusão com volta e permissão por prefixo.
- Em [aula:catalogo], onde pôr o significado que saiu da chave.

Duas perguntas para a segunda-feira. **"Que rotina nossa termina bem quando a lista vem vazia?"** e "que palavra nas nossas chaves já não é verdade?".
