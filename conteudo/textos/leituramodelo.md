# ideia
## Um modelo de leitura é uma conta, um resultado e uma posição
A tabela da tela tem três partes, e a equipe costuma nomear só uma. Dar nome às três separa os defeitos.

::: definicao Modelo de leitura
Seja $h_n$ a história com os $n$ primeiros registros da fonte e $Q$ uma função que leva uma história a uma tabela. Um modelo de leitura é um trio $(Q, M, p)$: a **conta** $Q$, o **resultado** guardado $M$ e a **posição** $p$, com $p \le n$.

O modelo é **fiel** quando $M = Q(h_p)$. O seu **atraso** em registros é $n - p$. O seu atraso em tempo é a idade do registro mais antigo que ainda falta aplicar.
:::

O painel da aula mostrava 1 para a turma 7A com $p = 2$ e $n = 3$. Ele era fiel e atrasado. O painel do defeito mostrava 3 com posição 2: era infiel, com atraso zero. São doenças diferentes. A primeira passa sozinha quando a projeção trabalha. A segunda não passa nunca, e nenhum alarme de atraso a percebe.

## Quarenta anos de um mesmo problema
Os bancos de dados chamam a tabela de visão materializada. Gupta e Mumick, em um levantamento de 1995, a comparam a um cache: uma cópia de acesso rápido que fica suja quando a base muda. Chamam de manutenção incremental calcular só a mudança da visão, e avisam que isso se apoia em uma heurística, a da inércia, segundo a qual pouca coisa muda por vez. Quando muda muito, refazer pode sair mais barato [@gupta1999, p. 3 da versão de 1995].

O CQRS chegou à mesma tabela por outro caminho. Young partiu do código: montar a tela a partir dos objetos que protegem as regras obriga a carregar demais, e uma camada fina de leitura, ligada direto ao banco, resolve isso. Só depois ele propõe dois modelos de dados, sincronizados por eventos [@young2010, p. 20-24]. No event sourcing, a função que constrói a tabela se chama projeção, e a tabela pode ser refeita dos eventos a qualquer momento [@overeem2021, p. 9].

As três tradições dividem o trabalho de modos diferentes:

| | Quem escreve $Q$ | Quem calcula a mudança | Quem guarda $p$ |
|---|---|---|---|
| Visão mantida pelo banco | A equipe, em SQL | O banco | O banco |
| Projeção | A equipe, em código | A equipe | A equipe |
| Cache da aplicação | A equipe, em código | Ninguém: apaga e recalcula | Ninguém |

A terceira linha explica por que cache dá trabalho. Sem posição, não existe a pergunta "até onde esta cópia está certa?". Gjengset descreve o preço em sua tese: a aplicação passa a carregar a lógica de invalidar, de evitar que todos consultem o banco ao mesmo tempo quando falta uma resposta, e de lidar com acessos simultâneos [@gjengset2021, p. 17-18]. Ele cita um levantamento de 2016 em que o código de cache ocupa de 0,3% a 3% das linhas e responde por 1% a 5% dos defeitos registrados [@gjengset2021, p. 87]. O padrão com validade e invalidação está em [aula:cache].

## O índice também é um modelo de leitura
Um índice é uma cópia de parte da tabela, em outra ordem, mantida para responder mais rápido. Ele cabe na definição, com uma vantagem enorme: o banco o atualiza na mesma transação, e portanto $p = n$ sempre. É por isso que a aula manda tentar o índice primeiro. Você ganha uma leitura mais rápida sem ganhar um atraso.

O índice para de ajudar quando a resposta exige **juntar ou somar** muitas linhas. Ele acha as 300 presenças da turma rapidamente, e ainda é preciso contá-las. Uma tabela de resumo, atualizada na mesma transação da escrita, é o degrau seguinte: também não tem atraso, e cobra o preço em cada gravação. Só o terceiro degrau, o modelo atualizado depois, traz $p < n$. Suba um degrau por vez.

Kleppmann põe esses recursos em uma linha só. Índice, visão e cache movem a fronteira entre o trabalho feito quando o dado chega e o trabalho feito quando alguém pergunta [@kleppmann2017, p. 510-511]. A fronteira não tem um lugar certo. Depende de quantas vezes cada lado acontece, e essa é a conta a seguir.

## Quando o modelo se paga
Dá para estimar antes de construir. Cada abertura da tela economiza a diferença entre ler da fonte, $c_f$, e ler do modelo, $c_m$. Cada registro novo custa $a$ para aplicar. Com $q$ aberturas e $w$ registros no mesmo período, o banco trabalha menos quando
$$ q\,(c_f - c_m) > w\,a $$

Tome a escola da aula, com números inventados: 40 ms para contar na fonte, 1 ms para ler o painel, 1 ms para aplicar cada presença e 12 mil presenças na manhã. Manter o painel custa 12 segundos de banco. Com 9 mil aberturas, a economia é de 351 segundos. Com 200 aberturas, é de 7,8 segundos, e o modelo consome mais do que poupa.

A conta esquece dois custos que não aparecem no banco. Um é de gente: código, alarme e ensaio existem mesmo que ninguém abra a tela. O outro é o benefício que ela também não vê, tirar a leitura pesada do horário em que as pessoas gravam. Use a desigualdade para descartar os casos ruins, e não para aprovar os bons.

A conta tratou o painel inteiro como uma decisão só. Ela pode ser refeita **por chave**. Algumas turmas são abertas o dia todo, e outras, uma vez por mês. Silberstein e coautores estudaram o caso extremo, o das telas em que cada pessoa segue várias fontes, e provaram que a escolha pode ser feita par a par.

::: teorema Decidir por par é decidir bem
Para cada par de fonte $j$ e leitor $i$, escolha entre **empurrar**, com custo $H$ por evento novo, e **puxar**, com custo $L$ por leitura. Se os custos somam e a escolha de um par não restringe a de outro, o menor custo total se obtém escolhendo, em cada par, a opção mais barata. Com $\varphi_i$ leituras e $\varphi_j$ eventos por hora, empurre quando $\varphi_i / \varphi_j \ge H / L$.
:::

::: demonstracao
O custo total é a soma dos custos dos pares. Em cada par, empurrar custa $H\varphi_j$ por hora e puxar custa $L\varphi_i$. O menor é empurrar exatamente quando $H\varphi_j \le L\varphi_i$, que é a condição dada. Seja uma escolha qualquer com um par na opção mais cara. Trocar esse par diminui o seu custo e não altera nenhum outro, por hipótese. Logo, só a escolha em que todos os pares estão na opção mais barata não pode ser melhorada.
:::

O resultado é de [@silberstein2010, lema 1 e teorema 1], aqui em versão simplificada. O programa compara a regra local com a tentativa de todas as combinações:

```python rodar
from itertools import product

EMPURRAR, PUXAR = 1, 2
pares = [
    ("Ana", "avisos", 30, 2),
    ("Ana", "sensores", 30, 900),
    ("Bia", "avisos", 1, 2),
    ("Bia", "sensores", 1, 900),
]


def custo(escolhas):
    return sum(
        eventos * EMPURRAR if e == "empurra" else leituras * PUXAR
        for e, (_, _, leituras, eventos) in zip(escolhas, pares)
    )


local = ["empurra" if l / e >= EMPURRAR / PUXAR else "puxa" for _, _, l, e in pares]
melhor = min(product(["empurra", "puxa"], repeat=4), key=custo)
for (quem, fonte, *_), escolha in zip(pares, local):
    print(f"{quem} e {fonte}: {escolha}")
print("Regra local:", custo(local), "| melhor de 16:", custo(melhor))
print("Só empurrar:", custo(["empurra"] * 4), "| só puxar:", custo(["puxa"] * 4))
```

A mesma fonte recebe tratamentos diferentes conforme quem lê. Os avisos valem ser empurrados para Ana, e para Bia, que abre a tela uma vez por hora, as duas opções empatam. Nos experimentos do artigo, a mistura reduziu a carga em relação às duas estratégias puras, de 14% a 30% conforme a concentração dos acessos [@silberstein2010, p. 10]. O limite do teorema está na hipótese: quando um modelo alimenta outro, as escolhas deixam de ser independentes, e os autores avisam que a prova não vale mais [@silberstein2010, p. 7].

# imagine
## O que o painel da rodoviária não mostra
A analogia acerta no principal: o painel é uma cópia feita para uma pergunta. Ela engana ao sugerir que cada aviso troca uma linha inteira. Trocar a linha "plataforma 4" por "plataforma 7" pode ser repetido sem dano. Somar uma presença não pode. A maior parte dos defeitos de projeção vem de tratar uma soma como se fosse uma troca.

O painel também tem uma falha educada, a tela apagada, que todo mundo vê. Uma projeção parada continua mostrando números bonitos. Imagine um painel congelado às 9h, aceso, em uma rodoviária sem relógio. É esse o caso que o horário na tela evita.

# preveja
## Atrasado, fora de ordem e impossível são coisas distintas
Quem prevê o painel da aula costuma pensar em um erro só: "está velho". Vale separar três garantias, que a literatura de *data warehouse* ordena da mais fraca à mais forte. Agner as descreve assim em sua dissertação na UFPR [@agner2000, p. 11 do texto]:

- **Convergência.** Quando a fonte para de mudar, a visão acaba concordando com ela.
- **Consistência forte.** Além disso, cada estado mostrado corresponde a um estado que a fonte teve, e na mesma ordem.
- **Consistência completa.** Além disso, todo estado da fonte aparece na visão.

Na nossa definição, a consistência forte é ser fiel o tempo todo, com $p$ que só cresce. A convergência promete muito menos. Ela permite que, no caminho, a tela mostre números que **nunca existiram**. No exemplo, uma pessoa muda da turma 7A para a 7B, e dois trabalhadores atualizam o painel, um para cada turma.

```python rodar
from itertools import permutations

mudanca = [("7A", -1), ("7B", +1)]
for ordem in permutations(mudanca):
    painel = {"7A": 15, "7B": 15}
    vistos = [sum(painel.values())]
    for turma, delta in ordem:
        painel[turma] += delta
        vistos.append(sum(painel.values()))
    print("primeiro", ordem[0][0], "-> total da escola:", vistos)
```

A escola sempre teve 30 pessoas, e a tela mostrou 29 ou 31 por um instante. Os dois caminhos convergem. Nenhum é fiel no meio. Gjengset documenta o mesmo tipo de efeito em um sistema de pesquisa com vários caminhos paralelos: uma leitura pode ver parte dos efeitos de uma mudança e não ver o resto [@gjengset2021, p. 34-36].

Isso importa pouco para um contador de curtidas e muito para um fechamento de caixa. A pergunta de projeto é: **a tela pode mostrar um total que nunca aconteceu, ou só um total que já passou?** Se a resposta for a segunda, as duas metades da mudança precisam entrar na mesma transação do modelo de leitura.

# rodar
## Aplicar só a mudança dá o mesmo que contar tudo
Por que a projeção pode somar 1 em vez de contar de novo? A resposta tem uma forma geral. Represente uma tabela por pesos: cada linha tem um número, 1 se está presente, e uma mudança pode ter pesos negativos, para remover. Com isso, inserir e remover viram a mesma operação, a soma. Budiu e coautores constroem sobre essa ideia uma teoria inteira, em que manter uma visão é calcular $Q^{\Delta} = D \circ Q \circ I$: integrar as mudanças, aplicar a consulta e tirar a diferença [@budiu2023, p. 1602-1604].

::: teorema Contas que somam se mantêm sem reler a base
Seja $Q$ uma função entre tabelas com pesos tal que $Q(a + b) = Q(a) + Q(b)$. Se $M = Q(T)$ e chega a mudança $\delta$, então $M + Q(\delta) = Q(T + \delta)$.
:::

::: demonstracao
É a propriedade aplicada com $a = T$ e $b = \delta$: $Q(T + \delta) = Q(T) + Q(\delta) = M + Q(\delta)$. O cálculo usa $M$ e $\delta$, e $T$ não aparece.
:::

A frase curta esconde um critério de projeto. Contar por turma soma. Somar valores por mês soma. Filtrar linhas também. Uma média não soma, e se resolve guardando duas contas que somam, o total e a quantidade, e dividindo na hora de mostrar. O **máximo** é o caso que derruba equipes:

```python rodar
from collections import Counter

chegadas = [("Ana", 3), ("Bruno", 12), ("Caio", 7)]
total = sum(m for _, m in chegadas)
maior = max(m for _, m in chegadas)
pesos = Counter(m for _, m in chegadas)

nome, minutos = chegadas.pop(1)
total -= minutos
pesos[minutos] -= 1
print(f"Registro de {nome} anulado")
print("total mantido:", total, "| refeito:", sum(m for _, m in chegadas))
print("maior mantido:", maior, "| refeito:", max(m for _, m in chegadas))
print("maior pelos pesos:", max(m for m, peso in pesos.items() if peso > 0))
```

O total se corrigiu sozinho. O maior atraso ficou em 12 minutos, de um registro que não existe mais, e nada na tabela da tela permite descobrir que o novo maior é 7. Gupta e Mumick mostram a mesma impossibilidade em uma visão de peças caras: com a visão sozinha, nenhum algoritmo trata a remoção, e a saída que eles descrevem é guardar quantas derivações sustentam cada linha [@gupta1999, p. 5 e 7-8 da versão de 1995]. É o que os pesos fazem no programa. O preço é estado a mais, que a tela não mostra e que alguém precisa manter.

## Quanto custa cada tipo de conta
O artigo do DBSP dá o custo de manter cada operação, por mudança recebida. Abaixo, $\Delta$ é o tamanho da mudança e $B$, o da base [@budiu2023, p. 1607].

| Operação | Trabalho por mudança | Estado que precisa guardar |
|---|---|---|
| Filtrar, projetar, somar | Proporcional a $\Delta$ | Nenhum, além do resultado |
| Tirar repetidos | Proporcional a $\Delta$ | A entrada inteira, com contagens |
| Juntar duas tabelas | Até $B \times \Delta$ | As duas entradas inteiras |

O máximo fica fora da tabela porque não soma. Feito à força, custa reler tudo a cada mudança. Com uma árvore de valores bem mantida, custa em média algo proporcional ao logaritmo da base [@budiu2023, p. 1610].

A coluna da direita surpreende mais do que a do meio. Uma visão que junta presenças e alunos precisa ter as duas tabelas ao alcance, mesmo que a tela mostre dez linhas. É esse estado que enche a memória de um processador de fluxos, assunto de [aula:estadofluxo].

O mesmo artigo dá uma regra de composição que justifica escrever projeções em etapas: a versão incremental de uma consulta feita de partes é a composição das versões incrementais das partes. E dá um aviso de operação: o plano incremental tem estado, e trocá-lo exige reconstruir esse estado, por exemplo entregando a base atual como uma única mudança enorme [@budiu2023, p. 1604 e 1607]. É a reconstrução, com outro nome.

## Guardar também a mudança da mudança
Uma escola quer o valor total dos pedidos de material: quantidade vezes preço, somada sobre todos os itens. São duas tabelas que mudam. Quando um preço muda, a mudança do total é a diferença de preço vezes a quantidade pedida daquele item. Calcular essa quantidade exige varrer os pedidos. A saída é **manter também** a quantidade por item.

```python rodar
pedidos = [("lápis", 200), ("caderno", 50), ("lápis", 100)]
precos = {"lápis": 2, "caderno": 15}

total = sum(q * precos[item] for item, q in pedidos)
quantidade = {}
for item, q in pedidos:
    quantidade[item] = quantidade.get(item, 0) + q


def novo_pedido(item, q):
    global total
    pedidos.append((item, q))
    total += q * precos[item]
    quantidade[item] = quantidade.get(item, 0) + q


def novo_preco(item, preco):
    global total
    total += quantidade[item] * (preco - precos[item])
    precos[item] = preco


novo_pedido("caderno", 10)
novo_preco("lápis", 3)
print("Mantido:", total, "| refeito:", sum(q * precos[i] for i, q in pedidos))
```

Nenhuma das duas funções percorre os pedidos. Ahmad e coautores generalizaram o truque no DBToaster: a mudança de uma consulta é também uma consulta, que pode ser guardada e mantida, e assim por diante. O processo termina, porque cada passo reduz o grau da consulta em um, como a derivada de um polinômio, até sobrar algo que não depende do banco [@ahmad2012, p. 969 e teorema 1]. Uma junção de duas tabelas tem grau 2: a primeira mudança depende de uma tabela, e a segunda, de nenhuma.

O preço são as visões auxiliares. Os próprios autores mostram casos em que guardar tudo é demais e propõem escolher por custo o que materializar e o que recalcular [@ahmad2012, p. 969]. Para quem escreve à mão, a pergunta útil é: **que soma intermediária transforma esta varredura em uma busca por chave?**

## Quando a visão depende dela mesma
"Quem responde, direta ou indiretamente, à diretoria?" é uma visão recursiva: a resposta para uma pessoa depende da resposta para outra. Aqui a contagem de derivações, que salvou o máximo, falha.

```python rodar
liga = {("diretoria", "norte"), ("norte", "turmas"), ("turmas", "norte")}


def alcancados(liga):
    vistos, fila = set(), ["diretoria"]
    while fila:
        de = fila.pop()
        for a, b in sorted(liga):
            if a == de and b not in vistos:
                vistos.add(b)
                fila.append(b)
    return vistos


visao = alcancados(liga)
apoios = {b: sum(1 for a, x in liga if x == b and (a == "diretoria" or a in visao)) for b in visao}
print("Apoios antes:", dict(sorted(apoios.items())))
liga.remove(("diretoria", "norte"))
apoios["norte"] -= 1
print("Pela contagem:", sorted(b for b, n in apoios.items() if n > 0))
print("Refeito:", sorted(alcancados(liga)))
```

Norte e turmas se apoiam mutuamente e continuam com contagem positiva, embora ninguém mais as ligue à diretoria. Hu, Motik e Horrocks registram essa limitação: a contagem não trata regras recursivas. O algoritmo DRed trata, em dois tempos: apaga tudo o que **poderia** depender do que saiu e depois procura outra prova para cada apagado. Essa segunda busca pode custar mais do que calcular tudo do começo, e eles propõem combinar as duas ideias [@hu2018, p. 1, 3 e 4].

Na prática de projeções, hierarquias e permissões herdadas são os casos comuns. Prefira refazer a parte afetada, por exemplo a árvore da unidade que mudou, a manter contagens que um ciclo engana.

## Uma junção precisa do passado certo
Suponha que a tela liste cada inscrição com o horário da atividade. O resultado depende de duas tabelas. Se as duas mudam, a mudança do resultado tem três partes, em que $\bowtie$ é a junção [@budiu2023, p. 1604]:
$$ \Delta(A \bowtie B) = \Delta A \bowtie B + A \bowtie \Delta B + \Delta A \bowtie \Delta B $$

O terceiro termo costuma ser esquecido. Kleppmann compara a junção à regra do produto das derivadas e escreve só os dois primeiros [@kleppmann2017, p. 475]. A comparação vale quando as mudanças entram **uma por vez**: junte $\Delta A$ ao $B$ antigo e depois $\Delta B$ ao $A$ já atualizado. O terceiro termo aparece dentro do segundo, porque $(A + \Delta A) \bowtie \Delta B = A \bowtie \Delta B + \Delta A \bowtie \Delta B$. Em lote, com os dois estados antigos, ele precisa ser somado à parte. Uma inscrição nova em uma atividade nova, no mesmo lote, é a linha que some.

O $A$ e o $B$ da fórmula são os estados **antes** da mudança. Aqui mora um defeito clássico. Uma projeção recebe o evento da inscrição e consulta a fonte para buscar o horário. A fonte já está adiante da projeção.

```python rodar
eventos = [("inscricao", "Davi", "coral"), ("horario", "coral", "terça")]


def juntar(inscricoes, horarios):
    return [(quem, a, dia) for quem, a in inscricoes for b, dia in horarios if a == b]


def projetar(consulta_a_fonte):
    fonte = {
        "inscricao": [e[1:] for e in eventos if e[0] == "inscricao"],
        "horario": [e[1:] for e in eventos if e[0] == "horario"],
    }
    proprio = {"inscricao": [], "horario": []}
    tela = []
    for tipo, *linha in eventos:
        lado = fonte if consulta_a_fonte else proprio
        if tipo == "inscricao":
            tela += juntar([tuple(linha)], lado["horario"])
        else:
            tela += juntar(lado["inscricao"], [tuple(linha)])
        proprio[tipo].append(tuple(linha))
    return tela


print("Consultando a fonte:", projetar(True))
print("Com estado próprio:", projetar(False))
```

Davi aparece duas vezes. O primeiro evento encontrou um horário que, para a projeção, ainda não tinha acontecido, e o segundo encontrou a inscrição de novo. A dissertação de Agner mostra outra versão do mesmo defeito, em que uma remoção chega enquanto a consulta está a caminho e a visão termina com uma linha que a fonte já não tem. Ela percorre as famílias de algoritmos criadas para compensar isso e propõe mais uma [@agner2000, p. 3-7 do texto].

Para quem escreve projeções, a regra que evita o defeito é curta: **uma projeção só lê o próprio estado e o evento da vez**. Se ela precisa do horário, mantém a sua cópia dos horários, alimentada pelo mesmo fluxo, na mesma ordem.

## O atraso depois de uma parada dura mais do que a parada
A projeção caiu por dez minutos. Em quanto tempo a tela volta ao normal? A intuição responde "dez minutos". Chame de $\lambda$ os registros que chegam por segundo e de $\mu$ os que a projeção consegue aplicar. Uma parada de duração $D$ acumula $\lambda D$ registros. Na volta, a fila diminui $\mu - \lambda$ por segundo, porque os novos continuam chegando:
$$ T = \frac{\lambda D}{\mu - \lambda} $$

```python rodar
def simular(chegam, aplica, parada):
    fila = chegam * parada
    pico, segundos = fila, 0
    while fila > 0:
        fila += chegam - aplica
        segundos += 1
    return pico, segundos / 60


for aplica in [220, 250, 400, 1000]:
    pico, minutos = simular(200, aplica, 600)
    print(f"aplica {aplica:>4}/s: pico {pico}, recupera em {minutos:.1f} min")
```

```svg alt="Gráfico da fila ao longo de uma hora. A fila está em zero até o minuto 10, sobe em linha reta até 120 mil no minuto 20, durante a parada, e desce devagar até zero no minuto 60." legenda="A subida é a parada, com 10 minutos. A descida é a recuperação, com 40 minutos, quando a projeção aplica 250 registros por segundo e chegam 200. A folga entre os dois números decide a inclinação da descida."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><rect x="105" y="40" width="55" height="190" fill="#3a1d24"/><path d="M50 30V230H388" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M50 230H105L160 80L380 230" fill="none" stroke="#facc15" stroke-width="3.5"/><text x="132" y="58" font-size="15" fill="#fb8b8b" text-anchor="middle">parada</text><circle cx="160" cy="80" r="6" fill="#facc15"/><text x="172" y="78" font-size="16" fill="#e6edf3">120 mil na fila</text><text x="338" y="134" font-size="15" fill="#34d399" text-anchor="middle">recuperação</text><text x="105" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="160" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><text x="378" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">60</text><text x="219" y="272" font-size="16" fill="#e6edf3" text-anchor="middle">minutos</text></svg>
```

Com 10% de folga, dez minutos de parada custam uma hora e quarenta. Os números são inventados, e a forma da conta não é. Ela supõe taxas constantes, e em um pico de manhã a recuperação é ainda pior. Duas decisões saem daí. Dimensione a projeção pela **recuperação** que você aceita, e não pela chegada média. E escreva no roteiro de operação quanto tempo a tela ficará atrasada, para que ninguém reinicie de novo uma projeção que estava se recuperando.

A mesma conta dá o tempo de uma reconstrução. Refazer 50 milhões de registros a 20 mil por segundo, com 200 chegando, leva $50\,000\,000 / 19\,800$, cerca de 2.525 segundos ou 42 minutos.

## A projeção voltou às 10h25, e a tela só às 12h30
A recuperação que a fórmula calcula não é um número abstrato. Durante ela, a tela está acesa, bonita e velha, e alguém a lê em voz alta para um cliente. A distribuidora de gás de cozinha, as pessoas e os números daqui são fictícios.

É sábado. Chegam 30 mudanças de entrega por minuto: saiu, entregou, cancelou, trocou de rota. A projeção que alimenta a tela do atendimento aplica 36. Ela para às 10h.

| Hora | A projeção | Idade da tela | Quem sabe |
|---|---|---|---|
| 10h00 | para | 0 | ninguém |
| 10h25 | volta, com 750 mudanças na fila | 25 min | Tércio, que cuida dela, encerra o incidente como "resolvido" |
| 11h15 | ainda faltam 450 | 15 min | Marilda, no telefone, desconfia |
| 12h30 | alcança a fonte | 0 | ninguém |

Nessas duas horas e meia, quatro atendentes receberam 220 ligações. Marilda disse "está a caminho" a um homem que tinha cancelado às 10h40. Disse "ainda não saiu" a uma mulher com o botijão na cozinha. As duas frases estavam na tela. Na segunda-feira, a nota dela caiu, com o comentário "mal informada", e a gerente Gilda marcou uma reciclagem.

### Três pessoas certas dentro do próprio relógio
**Tércio** mede a projeção, e ela voltou mesmo às 10h25. A meta dele é tempo parado: foram 25 minutos. A fila que sobrou não aparece em nenhum painel que ele precise olhar.

**Gilda** é cobrada pela nota e pela duração das ligações. Ela viu quatro notas ruins no mesmo dia e supôs a causa mais próxima.

**Marilda** percebeu às 10h50 que algo não batia. Não falou, porque o aviso do sistema dizia "normalizado", e quem diz a um cliente "a minha tela pode estar errada" ouve que devia saber o próprio trabalho.

Madeleine Elish deu nome ao lugar em que ela ficou. Em um carro, a zona de deformação absorve a batida para proteger quem dirige. Nos acidentes de sistemas automatizados que a autora analisou, a pessoa mais próxima, com pouco controle, absorve a culpa e protege a imagem do **sistema** [@elish2019, p. 40 e 41]. Ela também diz quando isso não acontece: em um caso em que as investigações vieram antes da notícia, a responsabilidade foi parar no fabricante [@elish2019, p. 50 e 51]. São acidentes graves, de aviação e energia, lidos em documentos e na imprensa. Levar a ideia a uma central de gás é inferência nossa. Dela tiramos uma pergunta: quem fica sabendo primeiro, e com que prova na mão?

### O que mudar, e quem paga cada mudança
Tércio refaz a conta da seção com Gilda ao lado. Para recuperar 25 minutos parados em outros 25, a projeção teria de aplicar 60 por minuto, e não 36. Isso custa uma máquina maior todos os dias, por causa de poucos sábados. As alternativas:

1. **Apagar a tela** quando a idade passar de 10 minutos. Ninguém repete informação velha, e ninguém responde nada.
2. **Mostrar a idade em cima do dado** e, acima de 10 minutos, liberar um botão que consulta a fonte para **aquela** entrega. Cada ligação fica uns 40 segundos mais longa. Em um sábado como esse, são quase duas horas e meia a mais de conversa, divididas por quatro pessoas.
3. **Comprar a folga**, e continuar sem avisar ninguém no próximo defeito de outro tipo.

Escolheram a segunda. O botão tem limite de uso, para que a tela velha não derrube a fonte, que é o motivo de a tela existir. O custo cai no número pelo qual Gilda é cobrada, e por isso ela pôs uma condição: ligação feita com a tela atrasada não entra na média de duração nem na nota de quem atendeu.

Mudou também a palavra "resolvido". O incidente agora só fecha quando a idade fica abaixo de 2 minutos, e quem confirma é o atendimento. Tércio perdeu uma estatística bonita. O mesmo sábado, medido assim, passa de 25 para 140 minutos.

::: exercicio Fale por uma tela em que você não confia
A tela que você lê está 15 minutos atrasada, e um cliente pergunta se o pedido saiu. Escreva o que você diz a ele, em até três frases, e o aviso que gostaria de ter recebido da equipe técnica às 10h25, em até três frases.
:::
::: solucao
Ao cliente: "O último registro que vejo é das 11h, e ele diz que o pedido ainda não saiu. Isso pode ter mudado, então vou conferir direto na entrega; leva menos de um minuto. Se a ligação cair, eu volto a chamar neste número."

Da equipe técnica: "A tela voltou a andar às 10h25, mas mostra o que valia às 10h. Ela deve ficar em dia por volta das 12h30; até lá, usem o botão de consulta antes de confirmar entrega ou cancelamento. Aviso de novo às 11h30, com a idade da tela."

**Correção, de 0 a 5.** Diz a hora do dado, sem culpar "o sistema" nem fingir certeza (2). Oferece um próximo passo com tempo (1). O aviso separa "voltou a funcionar" de "está em dia" (1) e diz até quando vale o cuidado e o que fazer nesse intervalo (1).
:::

**Um degrau acima.** Uma principal põe no desenho de todo modelo de leitura uma linha que quase sempre falta: **quem fala com o cliente usando esta tela, e o que essa pessoa pode fazer quando ela atrasar**. Uma diretora repara que comprou a projeção para aliviar o banco e nunca perguntou ao atendimento quanto atraso cabia em uma ligação. A economia apareceu no relatório de tecnologia. O custo foi para a nota de Marilda, onde ninguém o reconheceu como custo de arquitetura.

## Quando refazer tudo sai mais barato
Aplicar mudanças custa mais por linha do que varrer em bloco, porque cada uma procura o seu lugar. Se atualizar uma linha custa $a$ e refazer custa $b$ por linha da base, com $n$ linhas na base e $d$ mudanças, o caminho incremental ganha quando $a\,d < b\,n$, ou seja:
$$ \frac{d}{n} < \frac{b}{a} $$

Se a atualização avulsa for vinte vezes mais cara, valor inventado, a virada acontece com 5% de linhas alteradas. O artigo do Enzyme, motor de atualização de visões da Databricks, mostra o efeito em um teste padronizado. Seis das oito tabelas ganharam com a manutenção incremental. A que foi pior tinha uma coluna com a data mais recente de cada cliente, e mais de 95% das linhas mudavam a cada lote [@yadav2026, p. 11]. O modelo de custo do sistema escolheu o melhor caminho em 7 das 8. É o relato do próprio fabricante, e os números servem como ilustração, e não como comparação entre produtos.

A lição de desenho está naquela coluna. **Uma coluna que muda em todas as linhas destrói o ganho da manutenção incremental.** "Atualizado em" por linha é o exemplo comum. Guarde a hora em um lugar só, para a tabela inteira.

Há um meio-termo. Winter e coautores dividem o trabalho: parte da conta é feita a cada gravação, e o resto, quando alguém consulta. Eles relatam até uma ordem de grandeza a mais de gravações por segundo em relação a técnicas de manutenção com que compararam [@winter2020, p. 2620]. A ideia serve também a quem escreve à mão: some por minuto na gravação, e deixe que a tela some os sessenta minutos.

## A idade de uma tela refeita de hora em hora
A opção recusada na aula, refazer de tempos em tempos, merece uma conta justa. Suponha que a tabela é refeita a cada $T$ minutos e que cada obra leva $b$ minutos, lendo a fonte no instante em que começa. Quando o resultado aparece, ele já tem idade $b$. Ele fica na tela até o próximo aparecer, com idade $T + b$. A idade média é
$$ \frac{b + (T + b)}{2} = \frac{T}{2} + b $$

De hora em hora, com obra de 10 minutos, a tela tem em média 40 minutos de idade, e chega a 70. Quem lê "atualizado de hora em hora" imagina no máximo 60. A duração da obra entra inteira na idade, e por isso acelerar a obra vale mais do que parece.

A conta também mostra quando a projeção contínua é exagero. Se a decisão da tela tolera duas horas, um trabalho agendado cumpre a promessa com folga e dispensa posição, repetição e alarme de fila.

## Lotes: um pouco de atraso compra muita vazão
Confirmar uma transação custa caro em relação a somar 1. Se a confirmação leva $c$ segundos e cada registro leva $a$, um lote de $k$ registros aplica $k / (c + a\,k)$ por segundo.

```python rodar
confirmar, cada_um = 0.020, 0.001
for lote in [1, 5, 20, 100]:
    duracao = confirmar + cada_um * lote
    print(
        f"lote de {lote:>3}: {lote / duracao:>4.0f} registros/s, uma confirmação a cada {duracao * 1000:.0f} ms"
    )
```

Com esses valores inventados, confirmar um por um não acompanha os 200 registros por segundo do exemplo anterior: a fila cresce para sempre. Cinco por lote empatam. Vinte dão folga de duas vezes e meia, e a confirmação passa de 21 para 40 milissegundos, que ninguém percebe em uma tela. O lote não ameaça o efeito único, desde que os $k$ registros e a nova posição entrem na mesma transação: a prova da próxima parte vale com blocos no lugar de registros.

Deixe o tamanho variar. Pegue o que houver na fila, até um teto. Em dia calmo o lote tem um registro e a tela é rápida, e na recuperação ele cresce sozinho e a vazão sobe quando mais importa.

## Dividir a projeção esbarra na chave mais movimentada
Quando os lotes não dão conta, divide-se o trabalho por chave: cada turma vai sempre para o mesmo trabalhador, o que preserva a ordem dentro da turma. Cada trabalhador guarda a sua posição.

O ganho tem teto. Se uma chave concentra a fração $s$ dos registros, algum trabalhador recebe pelo menos essa fração, e o conjunto termina, no melhor caso, $1/s$ vezes mais rápido, com qualquer número de máquinas. Uma loja com 25% das vendas limita o ganho a quatro. Meça a maior chave antes de comprar a décima máquina.

A divisão tem ainda um preço de coerência: uma mudança que toca duas chaves passa por dois trabalhadores, e volta o total impossível da parte de previsão. Se a tela soma as chaves, ou ela aceita isso, ou as duas metades precisam ir juntas.

# linhas
## A posição na mesma transação, e por que isso prova alguma coisa
O conserto da aula colocou total e posição na mesma transação. Dá para enunciar o que se ganha.

::: teorema Efeito único com entrega repetida
Suponha que (1) a projeção lê a partir de $p + 1$, em ordem e sem pular; (2) cada transação leva $M$ de $Q(h_p)$ a $Q(h_{p+1})$ e grava $p + 1$ como nova posição; e (3) uma transação interrompida não deixa efeito. Então $M = Q(h_p)$ em todo instante confirmado, com qualquer número de quedas e repetições.
:::

::: demonstracao
Por indução no número de transações confirmadas. No começo, $p = 0$ e $M = Q(h_0)$. Suponha $M = Q(h_p)$. A próxima transação confirmada aplica o registro $p + 1$, por (1), e deixa $M = Q(h_{p+1})$ com posição $p + 1$, por (2). Entre as duas, pode ter havido tentativas interrompidas. Por (3), elas não mudaram $M$ nem $p$, e a releitura começa do mesmo lugar.
:::

Quando $M$ e $p$ moram em lugares diferentes, a hipótese (2) é impossível, e sobram dois caminhos. Se a posição é gravada antes, uma queda pula um registro. Se é gravada depois, uma queda repete. Escolha repetir e torne a repetição inofensiva: em vez de somar 1, grave o valor junto com o número do registro que o produziu, e ignore qualquer registro com número menor ou igual ao já gravado na linha. Kleppmann e coautores chegam à mesma exigência para sistemas construídos sobre logs: como um evento pode ser processado mais de uma vez, a atualização precisa ser idempotente [@kleppmann2019, p. 4 do PDF].

Gravar o número junto do valor tem três condições que passam despercebidas: a repetição entrega os mesmos registros na mesma ordem, a conta é determinística, e ninguém mais escreve naquele valor ao mesmo tempo [@kleppmann2017, p. 478]. A terceira falha na troca de máquina. Um trabalhador dado como morto acorda e grava junto com o substituto. Quem precisa recusá-lo é o assunto de [aula:lockdist].

## O registro que a posição pula para sempre
O mesmo buraco ameaça quem publica avisos, e [aula:outbox] o trata do lado da escrita. Aqui ele aparece do lado de quem lê.

A hipótese (1) parece inocente: ler em ordem e sem pular. Em um banco relacional, ela falha do modo mais comum de numerar. A sequência entrega o número **antes** de a transação confirmar. Duas transações simultâneas recebem 5 e 6, e a do 6 pode confirmar primeiro.

```python rodar
confirmados = [1, 2, 3, 4]
posicao = 4
aplicados = list(confirmados)


def projetar(limite):
    global posicao
    for n in sorted(confirmados):
        if posicao < n <= limite:
            aplicados.append(n)
            posicao = n


confirmados.append(6)
projetar(limite=6)
confirmados.append(5)
projetar(limite=6)
print("Sem cuidado:", aplicados, "| faltou:", set(confirmados) - set(aplicados))

confirmados, posicao, aplicados = [1, 2, 3, 4], 4, [1, 2, 3, 4]
confirmados.append(6)
projetar(limite=4)
confirmados.append(5)
projetar(limite=6)
print("Esperando o 5:", aplicados)
```

O registro 5 nunca entra no painel. Não há erro no log, o atraso medido pela posição é zero, e o total fica errado em uma unidade até a próxima reconstrução. Em testes o defeito quase não aparece, porque precisa de duas gravações sobrepostas com uma leitura no meio.

Esperar que o buraco se feche também não resolve sozinho. A documentação do PostgreSQL avisa que uma transação desfeita não devolve o número, e que por isso a sequência pode ter buracos permanentes [@pgseq2026]. A projeção que espera o 5 pode esperar para sempre. As saídas usadas têm preço conhecido:

- **Ler só até o ponto seguro**, abaixo da transação mais antiga ainda aberta. Uma transação esquecida segura todas as telas.
- **Numerar com uma trava**, para que a ordem dos números seja a da confirmação. As gravações passam uma por vez nesse ponto.
- **Ler o log do banco**, que já está na ordem de confirmação. É uma peça a mais para operar.

Se a sua projeção consulta "me dê os registros com número maior que o último", pergunte hoje qual das três está em uso. Quando ninguém sabe responder, costuma ser nenhuma.

Khononov enuncia a mesma condição: depois de ler até o 10, nada novo pode aparecer com número menor. Para bancos sem uma coluna pronta para isso, ele sugere um contador [@khononov2021, p. 131-132]. O programa acima mostra que o contador sozinho não cumpre a condição quando as gravações se sobrepõem.

## Projeção síncrona quer dizer duas coisas
Em Kleppmann, atualizar a visão de modo síncrono é gravá-la na mesma transação do evento. Não há atraso, e os dois precisam morar no mesmo armazenamento ou dividir uma transação distribuída [@kleppmann2017, p. 462]. Em Khononov, a projeção síncrona consulta a base a partir da última posição e aplica o que falta. A assíncrona recebe mensagens de uma fila [@khononov2021, p. 130-132]. A síncrona dele tem atraso, com $p < n$. Duas pessoas podem aprovar o mesmo adjetivo pensando em promessas opostas. Escreva no desenho a posição e a transação.

Lido assim, o conselho dele faz sentido: comece sempre pela que consulta e, se precisar, some a fila por cima. Mensagens repetidas ou fora de ordem estragam a visão, e refazê-la fica mais difícil [@khononov2021, p. 132-133]. Ele desfaz ainda um mal-entendido do CQRS: um comando pode devolver dados, desde que venham do modelo de escrita [@khononov2021, p. 133]. Quem registra uma presença a vê confirmada na própria resposta, sem esperar o painel.

## Quanto custa copiar um nome
Para abrir com uma busca só, a tela da coordenação quer o nome da professora ao lado de cada turma. Copiar o nome para o modelo evita a junção na leitura e cria uma dívida na escrita: quando o nome muda, todas as linhas que o copiaram precisam mudar. Helland lembra que a normalização existe para evitar esse tipo de anomalia de atualização, e que ela perde a razão de ser quando o dado nunca muda [@helland2015, p. 3].

O critério sai daí. Copie o que muda pouco ou aparece em poucas linhas. Guarde por referência o que muda muito e aparece em muitas. Um nome repetido em 10 mil linhas, trocado uma vez por ano, é barato. O status de um voo repetido em 300 passagens, trocado vinte vezes em uma tarde, são 6 mil atualizações.

Antes de decidir por custo, decida por significado. O recibo de março deve mostrar o nome da professora **em março** ou o nome de hoje? No primeiro caso, a cópia é o dado certo, e não deve ser corrigida. No segundo, a cópia é um cache. Projeções que não registram essa escolha produzem reconstruções que "corrigem" o passado.

## Testar a projeção contra a sua própria definição
A definição do começo é também um teste: para qualquer história, manter aos poucos deve dar o mesmo que calcular tudo. Um programa pode percorrer as histórias curtas e procurar a primeira diferença.

```python rodar
from collections import Counter
from itertools import product


def manter(historia, limpar):
    painel = {}
    for turma, delta in historia:
        painel[turma] = painel.get(turma, 0) + delta
        if limpar and painel[turma] == 0:
            del painel[turma]
    return painel


def refazer(historia):
    contas = Counter()
    for turma, delta in historia:
        contas[turma] += delta
    return {turma: total for turma, total in contas.items() if total != 0}


def primeira_diferenca(limpar):
    for tamanho in range(6):
        for historia in product([("7A", 1), ("7A", -1), ("7B", 1)], repeat=tamanho):
            if manter(historia, limpar) != refazer(historia):
                return historia
    return "nenhuma em 364 histórias"


print("Sem limpar:", primeira_diferenca(False))
print("Limpando o zero:", primeira_diferenca(True))
```

O teste achou um defeito que ninguém escreveria de propósito: depois de uma presença anulada, a turma continua no painel com total zero, e a reconstrução não a mostra. A diferença parece cosmética até a tela dividir por esse total. O levantamento de Gupta e Mumick descreve a regra que faltava no código: a linha cuja contagem chega a zero é apagada [@gupta1999, p. 8 da versão de 1995].

Rode o mesmo teste com repetição de mensagens, com queda no meio e com os lotes de tamanhos diferentes. São as três variações que os testes de exemplo costumam deixar de fora.

## Refazer ao lado, alcançar e trocar
A aula montou a tabela nova ao lado da antiga. Com registros chegando durante a obra, o roteiro ganha uma ordem que não pode ser trocada:

1. Crie a tabela nova, vazia, com posição zero.
2. Aplique a história com a projeção nova, enquanto a antiga continua servindo a tela.
3. Quando o atraso da nova ficar pequeno, compare as duas **na mesma posição**.
4. Troque o nome ou o ponteiro em uma transação só.
5. Guarde a antiga até ter certeza, e continue alimentando-a se quiser poder voltar.

A troca do passo 4 tem uma condição que raramente está escrita: a posição da nova precisa ser **maior ou igual** à da antiga. Se a antiga está em 1.040 e a nova em 1.000, uma pessoa que viu 1.040 atualiza a tela e vê o passado. Cada tabela é fiel sozinha, e a sequência anda para trás. É a quebra de uma garantia de sessão, a de leituras monotônicas, e [aula:lerescrita] mostra como proteger a pessoa com um número de versão. O mesmo cuidado vale para voltar à antiga no passo 5: ela só serve se continuou sendo alimentada.

O passo 3 é o mais esquecido. Comparar a nova na posição 1.000 com a antiga na posição 1.040 acusa diferenças que não são defeitos. Pare as duas na mesma posição ou compare só as linhas que não mudaram no intervalo.

```svg alt="Duas faixas horizontais. A de cima é a tabela antiga, na posição 1040, ligada à tela. A de baixo é a tabela nova, com uma barra que avança de zero até perto de 1040. Uma seta tracejada mostra que a tela passará a ler a nova depois da troca." legenda="A faixa de cima atende as pessoas enquanto a de baixo é construída. A troca só acontece quando as duas chegam à mesma posição e a comparação foi lida por alguém."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="20" y="34" font-size="16" fill="#e6edf3" font-weight="700">Tabela antiga</text><rect x="20" y="46" width="250" height="34" rx="6" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="258" y="69" font-size="16" fill="#e6edf3" text-anchor="end">posição 1040</text><path d="M270 63H306" stroke="#6aaeff" stroke-width="2.5"/><path d="M316 63l-11-6v12z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M270 63H306"/></circle><rect x="316" y="36" width="70" height="54" rx="8" fill="#0b0f14" stroke="#facc15" stroke-width="3"/><text x="351" y="69" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">tela</text><text x="20" y="142" font-size="16" fill="#e6edf3" font-weight="700">Tabela nova</text><rect x="20" y="154" width="250" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="22" y="156" width="190" height="30" rx="5" fill="#173a30"/><text x="116" y="177" font-size="16" fill="#e6edf3" text-anchor="middle">refazendo</text><path d="M270 171H351V104" fill="none" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M351 93l-6 11h12z" fill="#34d399"/><text x="340" y="194" font-size="15" fill="#34d399" text-anchor="middle">troca no fim</text><path d="M20 226H380" stroke="#475569" stroke-width="2"/><text x="20" y="250" font-size="15" fill="#a9b7c6">0</text><text x="270" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">1040</text><path d="M270 220V232" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="276" font-size="16" fill="#e6edf3" text-anchor="middle">posição na história</text></svg>
```

Quando a visão é do banco, parte disso vem pronta. No PostgreSQL 19, atualizar uma visão materializada refaz o conteúdo inteiro. A opção `CONCURRENTLY` deixa as leituras seguirem durante a troca, exige um índice único e aceita uma atualização por vez em cada visão [@postgres2026]. O nome engana quem espera manutenção incremental. A visão continua sendo refeita, e a diferença está em como o resultado novo entra.

Trocar o formato do modelo com o código no ar pede o mesmo cuidado que trocar o formato de um evento. O protocolo do F1, banco usado pelo Google AdWords, parte de um limite útil para lembrar: servidores podem estar em versões diferentes do esquema, desde que nenhum fique mais de uma versão atrás [@rae2013].

## Guardar só o que alguém pergunta
Um modelo completo guarda também o que ninguém abre. A tese de Gjengset, no MIT, propõe visões com lacunas. Uma entrada que falta é marcada como ausente, e a primeira consulta dispara um pedido que sobe pelo caminho dos dados, recalcula só aquela entrada e a deixa pronta. Entradas pouco usadas podem ser despejadas. Nos experimentos da tese, isso reduziu a memória em até dois terços diante de visões completas [@gjengset2021, p. 3 e 20]. Contando só os dados guardados pelos operadores, em uma cópia do site Lobsters, foram 214 MB no lugar de 16,2 GB [@gjengset2021, p. 83].

A dificuldade está em um detalhe que serve a qualquer cache. Uma mudança que chega para uma entrada ausente pode ser descartada, porque o recálculo a incluirá. Uma mudança que chega **durante** o recálculo não pode se perder nem ser contada duas vezes. Quem já viu um cache guardar para sempre um valor velho conhece essa corrida.

A tese organiza a defesa em três regras. Cada mudança da base aparece no máximo uma vez em uma leitura. Quem vê uma mudança vê também as anteriores do mesmo caminho. E, se uma mudança é descartada por falta de estado, tudo o que depende dela mais adiante precisa ser despejado também [@gjengset2021, p. 55-57]. A terceira é a menos intuitiva, e dá para prová-la no caso de uma fila de visões.

::: teorema Descartar é seguro quando a falta desce
Considere visões em fila, $V_1, V_2, \dots, V_m$, cada uma calculada por chave a partir da anterior, com contas que somam. Suponha que, para toda chave, se ela está presente em $V_i$, está presente em todas as anteriores. Então uma mudança descartada em $V_i$, por falta da chave, não deixa errada nenhuma entrada presente.
:::

::: demonstracao
Seja $k$ a chave ausente em $V_i$. Pela hipótese lida ao contrário, $k$ está ausente em toda $V_j$ com $j > i$: se estivesse presente em $V_j$, estaria em $V_i$. A mudança descartada só alteraria entradas da chave $k$ em $V_i$ e nas seguintes, e nenhuma delas está presente. As anteriores a $V_i$ já a aplicaram. Quando alguém pedir $k$, o recálculo parte de uma visão anterior, que contém a mudança.
:::

A hipótese quebra no despejo. Se a memória aperta e alguém remove a chave só da visão do meio, a seguinte continua presente, e a próxima mudança é descartada no meio do caminho. O número da tela congela para sempre, com a projeção andando. Há um segundo modo de quebrá-la, mais discreto: uma junção em que a tela é organizada por história e a busca é por autora. A história 7 está presente, muda de autora, e a autora nova está ausente. A tese trata esse caso à parte, com despejo do que depende da linha [@gjengset2021, p. 67-69]. O teorema acima não o cobre, porque nele a chave é a mesma em toda a fila. Quem mantém dois níveis de cache tem o mesmo dever: ao remover de um nível, remova dos que derivam dele.

O despejo troca memória por cauda. Quanto mais agressivo, mais pedidos caem em uma falta e esperam o recálculo [@gjengset2021, p. 89-90]. E há um ponto em que a troca deixa de valer: a um milhão de operações por segundo, o sistema precisou manter 28% das chaves, enquanto o modelo teórico da tese previa 1,4% [@gjengset2021, p. 103]. Uma das causas apontadas é o despejo sorteado, que joga fora chaves populares. O ganho depende também de concentração. Se todas as chaves são igualmente procuradas, guardar um décimo delas acerta um décimo das vezes.

## Duas visões na mesma página
A tela da coordenação mostra o total de presenças e, ao lado, a lista das últimas dez. São dois modelos, com posições diferentes. A lista mostra a presença de Davi, e o total ainda não a conta. Cada modelo é fiel. A página não é.

::: definicao Página coerente
Uma leitura de vários modelos $(Q_1, M_1, p_1), \dots, (Q_m, M_m, p_m)$ é coerente quando existe uma única posição $p$ com cada resposta igual a $Q_i(h_p)$.
:::

```svg alt="Uma linha com quatro registros numerados. O modelo do total cobre os registros 1 e 2. O modelo da lista cobre os quatro. Uma linha vertical tracejada marca a posição 2, comum aos dois." legenda="Cada barra vai até onde o modelo chegou. As duas estão certas, e juntas contam histórias diferentes. Na linha tracejada, a posição do mais atrasado, elas concordam."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><g font-size="16" fill="#e6edf3" text-anchor="middle"><rect x="40" y="24" width="70" height="34" rx="6" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="75" y="47">1</text><rect x="125" y="24" width="70" height="34" rx="6" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="160" y="47">2</text><rect x="210" y="24" width="70" height="34" rx="6" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="245" y="47">3</text><rect x="295" y="24" width="70" height="34" rx="6" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="330" y="47">4</text></g><rect x="40" y="92" width="155" height="38" rx="7" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="52" y="117" font-size="16" fill="#e6edf3">total: 2</text><rect x="40" y="150" width="325" height="38" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="212" y="175" font-size="16" fill="#e6edf3">lista: Caio, Davi</text><path d="M202 66V204" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="202" y="230" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">posição comum: 2</text></svg>
```

Se cada modelo guarda só a versão mais recente, a página é coerente quando as posições coincidem. Se cada um guarda as versões anteriores até a posição do mais atrasado, há sempre uma saída: ler todos em $p = \min(p_1, \dots, p_m)$. Todos já passaram por essa posição, e nenhum precisa esperar.

```python rodar
registros = ["Ana", "Bruno", "Caio", "Davi"]
total = {p: p for p in range(3)}
lista = {p: registros[:p][-2:] for p in range(5)}

print("Mais recentes:", max(total), "presenças,", lista[max(lista)])
comum = min(max(total), max(lista))
print(f"Na posição {comum}:", total[comum], "presenças,", lista[comum])
```

Bailis e coautores chamam de leitura fraturada o caso geral: ver parte dos efeitos de uma transação e não ver o resto. O algoritmo deles não bloqueia ninguém. Quem lê compara marcas gravadas junto com os dados, percebe que falta algo e busca a versão que falta [@bailisramp2014, p. 1 e 3-4]. A manutenção de visões é um dos usos que eles citam.

A escolha tem três níveis de preço. Aceitar a diferença e mostrar a hora de cada bloco. Atualizar os dois modelos na mesma transação, quando moram no mesmo banco. Ou guardar versões e ler na posição comum. O primeiro resolve a maior parte das telas, desde que a hora esteja mesmo lá.

## Um limite que vale para qualquer código
Até aqui, uma visão lenta parecia falta de engenho. Para algumas consultas, há razão para crer que o engenho não chega. Berkholz, Keppeler e Schweikardt separam as consultas de junção em duas classes [@berkholz2017, p. 6-8].

::: definicao Consulta hierárquica
Em uma consulta que só junta tabelas e devolve todas as variáveis, seja $\text{tab}(x)$ o conjunto das tabelas em que a variável $x$ aparece. A consulta é hierárquica quando, para quaisquer $x$ e $y$, um dos conjuntos $\text{tab}(x)$ e $\text{tab}(y)$ contém o outro, ou eles não têm tabela em comum.
:::

Se a consulta é hierárquica, depois de um preparo de tempo linear cada mudança custa tempo constante, e a contagem fica disponível na hora. Se não é, não existe algoritmo que mantenha a contagem com mudança e resposta em tempo $O(n^{1-\varepsilon})$, supondo verdadeiras duas conjecturas [@berkholz2017, teoremas 3.2 e 3.5]. Aqui, $n$ é o número de valores diferentes no banco.

O menor exemplo difícil é $S(x) \wedge E(x, y) \wedge T(y)$: pessoas ativas, inscrições e atividades abertas. $\text{tab}(x) = \{S, E\}$ e $\text{tab}(y) = \{E, T\}$ se cruzam sem que um contenha o outro. A dificuldade vem de um problema de matrizes, e a ponte cabe em um parágrafo.

::: demonstracao Se fosse rápido, multiplicaríamos matrizes rápido demais
Suponha um algoritmo que responda "existe algum par?" com mudança em tempo $n^{1-\varepsilon}$ e resposta em tempo $n^{2-\varepsilon}$. Receba uma matriz $M$ de zeros e uns, $n \times n$, e grave em $E$ os pares $(i, j)$ com $M_{ij} = 1$: até $n^2$ mudanças, tempo $n^{3-\varepsilon}$. Chegam então $n$ pares de vetores $(u, v)$, um de cada vez. Para cada um, ajuste $S$ às posições em que $u$ vale 1 e $T$ às de $v$: até $2n$ mudanças. Pergunte. A resposta é "sim" exatamente quando existe $i, j$ com $u_i = M_{ij} = v_j = 1$, ou seja, quando $u^{\top} M v = 1$. Cada rodada custa $2n \cdot n^{1-\varepsilon} + n^{2-\varepsilon}$, e as $n$ rodadas, da ordem de $n^{3-\varepsilon}$. Um resultado anterior mostra que resolver esse problema nesse tempo derrubaria a conjectura.
:::

A redução é do artigo [@berkholz2017, lema 5.3]. Repare no que ela sustenta. O próprio texto observa que essa conjectura não tem o prestígio de P diferente de NP, e que derrubá-la traria um avanço grande em multiplicação de matrizes [@berkholz2017, p. 11]. É um limite condicional: enquanto ninguém o derruba, uma equipe não deve planejar contando com isso.

# quebre
## Quatro defeitos que o alarme de atraso não vê
O alarme de atraso é necessário e cobre pouco. Compare o que cada defeito faz com $M$ e com $p$:

| Defeito | Posição | Resultado | O que denuncia |
|---|---|---|---|
| Projeção parada | Congelada | Fiel e velho | O atraso, se for medido por fora |
| Registro pulado | Avança | Infiel | Comparar com a fonte |
| Registro repetido | Avança | Infiel | Comparar com a fonte |
| Código da projeção errado | Avança | Infiel em relação à intenção | Pessoas, ou uma segunda implementação |

"Medido por fora" é a parte que falha. Quando a própria projeção informa o seu atraso, uma projeção morta não informa nada, e o gráfico fica liso. O atraso precisa ser calculado por outro processo, que compare o último registro da fonte com a posição gravada, e a ausência de medida precisa disparar o alarme.

Para os três seguintes, só a comparação resolve. Escolha uma amostra de chaves por dia, refaça a conta na fonte até a posição $p$ e compare. É o que a equipe do Enzyme relata em escala maior: além de testes gerados, uma checagem compara o conteúdo das visões com a consulta que as define [@yadav2026, p. 9]. Se até um motor dedicado precisa dessa rede, uma projeção escrita à mão também precisa.

## A leitura que virou escrita
Manter uma visão transfere trabalho da leitura para a escrita, e a escrita tem menos espaço para crescer. Leituras de um resultado pronto se espalham por muitas máquinas. Mudanças de uma mesma visão passam em ordem por um caminho só.

A tese de Gjengset mostra onde isso estourou. No site simulado, a visão de notificações precisava saber quando cada pessoa viu cada história pela última vez. Assim, **abrir uma página** passou a gravar um registro que alimentava a visão. Cerca de 55,8% dos pedidos geravam essa mudança, e o caminho saturou por volta de 4.300 por segundo, com processadores e memória sobrando no servidor [@gjengset2021, p. 104-105].

A armadilha é comum em telas com "não lidas", "visto por último" e "recomendado para você". O pedido parece uma leitura, e o modelo o trata como fato novo. Antes de modelar, conte quantas mudanças cada tela **produz**, e não só quantas consome. Se a tela mais aberta também alimenta a visão mais cara, guarde a última visita fora dela e faça a comparação na hora de mostrar.

## A consulta que não dá o mesmo resultado duas vezes
Uma projeção que grava "processado agora" ou que sorteia um código produz outra tabela a cada reconstrução. O dano aparece longe da causa. Yadav e coautores dão um exemplo com sorteio: para remover uma linha, o sistema recalcula o que tinha inserido, o sorteio devolve outro valor, e a linha antiga fica. Eles observam que a literatura de manutenção incremental, em grande parte, ignora o não determinismo [@yadav2026, p. 5].

A regra prática é a mesma de [aula:sourcing]. Hora, sorteio e resposta de outro serviço entram como dado do registro. A projeção só transforma.

## A história que não está mais lá
Refazer supõe que a fonte guarda tudo. Três situações quebram a suposição em silêncio: a fila expira registros, uma migração antiga carregou os dados sem gerar eventos, e uma correção foi feita direto na tabela da tela. Nas três, a tabela em uso está **mais** certa do que a refeita.

Por isso, antes de trocar, explique cada diferença. Uma diferença sem explicação é um motivo para parar, mesmo quando a nova parece melhor. E o ensaio da reconstrução precisa acontecer enquanto a antiga ainda existe. O estudo de Overeem e coautores lista a lentidão da reconstrução entre as dificuldades relatadas. Uma das pessoas entrevistadas prefere agendá-la para o fim de semana a gastar esforço em otimizá-la [@overeem2021, p. 12]. É uma escolha legítima se o negócio aceita esperar até sábado.

## O dado de uma pessoa em cinco telas
Cada modelo de leitura é mais uma cópia. Quando alguém pede a eliminação dos dados, a fonte é só o começo. Schwarzkopf e coautores imaginam um banco em que retirar os dados de uma pessoa gera remoções que percorrem todas as visões derivadas. Eles reconhecem que nem toda conta sabe se desfazer, e dão como exemplo um modelo de aprendizado de máquina treinado com aqueles dados [@schwarzkopf2019, p. 6].

Aqui o teorema das contas que somam volta com outro papel. Uma projeção que só soma sabe esquecer: aplica a mudança com peso negativo. Uma que guarda um máximo ou um texto copiado precisa ser refeita. Mantenha uma lista dos modelos com a resposta a uma pergunta: **como esta tabela esquece uma pessoa?**

## O que os números publicados permitem dizer
::: limite Ganhos medidos em condições escolhidas
A tese de Gjengset relata até 20 vezes mais carga do que o MySQL em aplicações dominadas por leitura [@gjengset2021, p. 3]. "Até" é o melhor caso, em uma carga que favorece a ideia, com poucas chaves concentrando os acessos. A mesma tese diz com clareza que as leituras são consistentes só com o tempo, e que um caminho de escrita saturado aumenta o atraso [@gjengset2021, p. 117].

Não encontramos nesta busca uma medição independente do ganho de separar leitura e escrita em sistemas comuns de empresa. Antes de citar um número de artigo em uma proposta, meça a sua consulta com um bom índice. Essa é a comparação que decide.
:::

# agora
Resolva no papel antes de abrir. A dificuldade cresce.

::: exercicio Fiel, atrasado ou os dois
A fonte tem 10 registros. Diga o estado de cada modelo de contagem: **(a)** posição 10, total 10; **(b)** posição 7, total 7; **(c)** posição 10, total 9; **(d)** posição 7, total 8. Qual deles um alarme de atraso percebe?
:::

::: solucao
**(a)** fiel e sem atraso. **(b)** fiel, com atraso de 3. **(c)** infiel, sem atraso: um registro foi pulado. **(d)** infiel e atrasado: algo foi contado duas vezes. O alarme percebe (b) e (d), e em (d) só percebe o atraso. Quando (d) alcançar a posição 10, o total será 11, e o alarme ficará quieto.
:::

::: exercicio A folga de que você precisa
Chegam 500 registros por segundo. A equipe quer que uma parada de 15 minutos seja recuperada em no máximo 30. Quantos registros por segundo a projeção precisa aplicar? E se a chegada dobrar na hora da recuperação?
:::

::: solucao
De $T = \lambda D / (\mu - \lambda)$ sai $\mu = \lambda (1 + D/T) = 500 \cdot (1 + 15/30) = 750$ por segundo.

Se a chegada passa a 1.000 na recuperação, os 750 nem acompanham: a fila cresce 250 por segundo. A fila acumulada é $500 \cdot 900 = 450\,000$. Para zerá-la em 1.800 segundos com 1.000 chegando, são precisos $1000 + 450\,000/1800 = 1250$ por segundo. A folga deve ser calculada sobre a chegada do pior horário.
:::

::: exercicio Quais contas se mantêm sozinhas
Para cada tela, diga se dá para manter só com a tabela da tela e a mudança, quando registros podem ser anulados: **(a)** valor vendido por loja; **(b)** nota média por curso; **(c)** pessoas distintas que visitaram o museu no mês; **(d)** os três maiores pedidos do dia. Diga o estado extra que falta.
:::

::: solucao
**(a)** Sim: é uma soma. **(b)** Só a média, não. Guarde soma e quantidade. **(c)** Não: anulada uma visita, não se sabe se a pessoa teve outra. Guarde quantas visitas cada pessoa tem, e conte as que têm mais de zero. **(d)** Não: anulado um dos três, o quarto é desconhecido. Guarde todos os pedidos do dia em ordem, ou guarde alguns a mais e refaça quando a reserva acabar. O Noria guarda o dobro do que mostra, e a tese avisa que a reserva se esgota se muitos do topo forem removidos [@gjengset2021, p. 121].

Em (c) e (d), o estado extra pode ficar do tamanho da base. Então vale perguntar se a tela aceita um valor aproximado ou refeito de hora em hora.
:::

::: exercicio A fórmula da junção com o estado errado
Use a fórmula $\Delta(A \bowtie B) = \Delta A \bowtie B + A \bowtie \Delta B + \Delta A \bowtie \Delta B$, com contagem de linhas. **(a)** Prove-a a partir da distributividade. **(b)** Uma projeção processa $\Delta A$ e depois $\Delta B$, e nas duas vezes consulta a fonte, que já aplicou as duas mudanças. Mostre qual termo é contado a mais. **(c)** E se ela usar $B$ antigo no primeiro passo e $A$ novo no segundo?
:::

::: solucao
**(a)** A junção distribui sobre a soma nos dois lados. Então $(A + \Delta A) \bowtie (B + \Delta B) = A \bowtie B + A \bowtie \Delta B + \Delta A \bowtie B + \Delta A \bowtie \Delta B$. Subtraindo $A \bowtie B$, sobra a fórmula.

**(b)** O primeiro passo calcula $\Delta A \bowtie (B + \Delta B) = \Delta A \bowtie B + \Delta A \bowtie \Delta B$. O segundo calcula $(A + \Delta A) \bowtie \Delta B = A \bowtie \Delta B + \Delta A \bowtie \Delta B$. A soma tem $\Delta A \bowtie \Delta B$ duas vezes. É a inscrição repetida de Davi: nada existia antes, e todo o resultado vem desse termo.

**(c)** O primeiro passo dá $\Delta A \bowtie B$, e o segundo dá $A \bowtie \Delta B + \Delta A \bowtie \Delta B$. A soma é exatamente a fórmula. É o que acontece quando a projeção lê o próprio estado e aplica um evento por vez.
:::

::: exercicio Um limite que nenhum código vence
Use a definição de consulta hierárquica. **(a)** Considere "quantos pares (pessoa $x$, atividade $y$) existem em que $x$ está ativa, $x$ se inscreveu em $y$ e $y$ está aberta". Explique por que abrir uma atividade pode custar caro. **(b)** Diga por que isso não proíbe o seu sistema de funcionar. **(c)** Proponha uma mudança na tela que evite o caso ruim.
:::

::: solucao
**(a)** A consulta é $R(x) \wedge I(x, y) \wedge S(y)$, a mesma forma do exemplo difícil do texto. Quando $y$ abre, entram na conta as inscrições de $y$ cujas pessoas estão ativas. Se guardarmos, por atividade, quantas pessoas ativas se inscreveram, abrir $y$ fica barato. Mas então ativar uma pessoa obriga a atualizar o contador de todas as atividades em que ela se inscreveu. Cada resumo que barateia um lado encarece o outro. Ela não é hierárquica porque $x$ e $y$ aparecem juntos em $I$, e cada um aparece também em uma tabela onde o outro não está. Tirando o filtro das pessoas ativas, sobra $I(x, y) \wedge S(y)$: as tabelas de $x$ estão contidas nas de $y$, e a consulta passa a ser hierárquica.

**(b)** O limite fala do pior caso, com tabelas que crescem e qualquer sequência de mudanças. Se cada pessoa se inscreve em no máximo dez atividades, ativar alguém custa dez atualizações. O dado real tem limites que a teoria não supõe, e vale escrevê-los, porque o desempenho depende deles.

**(c)** Mostrar inscritos por atividade sem filtrar por pessoa ativa, com a contagem de ativos refeita a cada hora. Ou deixar a parte cara para a consulta, na atividade que alguém abriu, no espírito da manutenção dividida.
:::

::: exercicio Empurrar ou puxar
Empurrar um evento custa 3, e puxar de uma fonte custa 12 por leitura. **(a)** Uma pessoa abre a tela 5 vezes por dia e segue três fontes, com 2, 20 e 400 eventos diários. O que fazer com cada uma? **(b)** Qual é o custo diário da mistura, e o das duas estratégias puras? **(c)** A tela passa a exigir resposta em 100 ms, e cada fonte puxada acrescenta 60 ms, uma depois da outra. O que muda?
:::

::: solucao
**(a)** Empurre quando leituras sobre eventos for pelo menos $3/12 = 0{,}25$. As razões são $5/2 = 2{,}5$, $5/20 = 0{,}25$ e $5/400 = 0{,}0125$. Empurre a primeira. A segunda empata. Puxe a terceira.

**(b)** Na mistura: $2 \cdot 3 = 6$, mais $60$ pela segunda em qualquer das opções, mais $5 \cdot 12 = 60$ pela terceira, total **126**. Só empurrar: $(2 + 20 + 400) \cdot 3 = 1266$. Só puxar: $3 \cdot 60 = 180$.

**(c)** Com uma fonte puxada, a espera é 60 ms, dentro do limite. Se a segunda também fosse puxada, seriam 120 ms. O empate se desfaz: empurre a segunda. O custo não muda, e a espera cabe. Quando a troca custa dinheiro, escolher quais pares mover passa a ser um problema de mochila, e os autores usam uma aproximação gulosa [@silberstein2010, p. 6-7].
:::

::: exercicio O despejo que congela a tela
Três visões em fila: votos por história, pontos por autora e uma tela que mostra os pontos. Todas têm a autora Jane, com 7 pontos. **(a)** O sistema despeja Jane só da segunda visão. Chega um voto. O que a tela mostra daí em diante? **(b)** Que hipótese do teorema foi quebrada? **(c)** Dê dois consertos e o custo de cada um.
:::

::: solucao
**(a)** O voto encontra Jane ausente na segunda visão e é descartado. A tela continua com 7, agora e para sempre, porque a terceira visão tem a chave e nunca pede o recálculo.

**(b)** A chave está presente na terceira e ausente na segunda. A falta não desceu.

**(c)** Despejar em cascata: ao remover Jane da segunda, remover da terceira. O custo é uma falta a mais na próxima leitura. Ou recalcular na hora: ao encontrar a falta durante uma mudança, buscar o estado antes de seguir. O custo recai sobre a escrita, e o despejo perde o sentido, porque a chave volta à memória sem que ninguém a tenha pedido. A tese adota a primeira saída [@gjengset2021, p. 60].
:::

## Um roteiro de pesquisa pequeno
**Pergunta.** Em uma aplicação comum, a partir de que volume um modelo de leitura assíncrono supera um índice e uma tabela de resumo na mesma transação?

**Método.** Use um banco aberto, uma base sintética em cinco tamanhos e três desenhos: índice, resumo transacional e projeção. Varie a proporção entre leituras e gravações. Meça a mediana e o percentil 99 de leitura e de gravação, o atraso da projeção e as linhas de código de cada desenho. Repita cada ponto pelo menos dez vezes, em ordem sorteada, e publique os roteiros.

**Ameaças à validade.** Uma máquina só esconde a rede. Dados sintéticos sem concentração de acessos favorecem ou prejudicam caches. Quem implementa os três desenhos pode cuidar melhor do preferido, e por isso convém que outra pessoa revise as consultas.

**O que o resultado permite dizer.** Onde fica a virada **naquele** banco e **naquela** carga, e se a tabela de resumo, em geral esquecida no debate, cobre boa parte do intervalo.

# lembrar
## Quem deve calcular a diferença: a equipe ou o banco?
::: debate Duas respostas para a mesma tabela
**O banco.** Budiu e coautores mostram que a versão incremental de uma consulta composta se obtém tornando incremental cada parte, com um procedimento mecânico e provas conferidas por computador [@budiu2023, p. 1601-1602 e 1604]. Gjengset sustenta que o banco pode oferecer cache embutido, em vez de deixar cada aplicação reinventá-lo [@gjengset2021, p. 3]. Nesta visão, projeções à mão são um problema já resolvido que as equipes insistem em resolver de novo.

**A equipe.** Overeem e coautores encontram na projeção escrita em código a principal fonte de flexibilidade: cada uma escolhe a tecnologia, os dados e o formato que servem ao seu fim, seja uma busca de texto ou um grafo [@overeem2021, p. 9]. Uma visão em SQL não atualiza um índice de busca. Escolher entre visão, tabela e modelo incremental dentro de uma plataforma de dados é o assunto de [aula:material].
:::

Os dois lados falam de casos diferentes. Se a entrada, a saída e a conta cabem em SQL, no mesmo banco, a responsabilidade pela diferença deve ficar com ele, e a sua equipe deixa de manter código sujeito aos quatro defeitos da parte anterior. Se a saída mora em outra tecnologia, ou se a conta usa regra que o SQL expressa mal, a projeção se paga. O limite está mudando a favor do banco: DBToaster, já em 2012, relatava dezenas de milhares de atualizações completas de visão por segundo, ao manter também visões das próprias mudanças [@ahmad2012, p. 1].

## Quando um modelo separado é a resposta errada
Gjengset lista as condições em que o seu próprio sistema ajuda, e elas servem de filtro para qualquer modelo de leitura: muito mais leitura do que escrita, tolerância a atraso, acessos concentrados e uma conta que dê trabalho [@gjengset2021, p. 113-114]. Lidas ao contrário, dão quatro motivos para não construir:

1. **Escreve-se tanto quanto se lê.** A desigualdade do começo da aula falha, e cada gravação carrega um peso que ninguém aproveita.
2. **A decisão exige o valor de agora.** O atraso não some com mais máquinas. Leia na fonte.
3. **Ninguém repete a pergunta.** Relatórios feitos uma vez por mês, cada um com um filtro, não têm chave quente. Uma consulta sobre uma cópia atende melhor, como em [aula:replica].
4. **A conta é uma busca simples.** Se não há soma nem junção, um índice é o modelo de leitura, e o banco já o mantém.

Em plataformas de dados, a versão agendada dessa escolha está em [aula:cachepainel], e os alertas de idade, em [aula:frescor].

## Quantos modelos manter
Vinte telas não pedem vinte modelos. Mistry e coautores estudaram a manutenção de um conjunto de visões e ganham ao encontrar as contas que elas têm em comum, algumas guardadas só durante a atualização e outras para sempre [@mistry2000]. O equivalente manual é um modelo intermediário, por exemplo presenças por turma e por dia, do qual várias telas tiram a sua soma. A dissertação de Formiga, na Universidade Federal da Paraíba, seguiu um caminho próximo em 1999: separa os movimentos novos conforme a definição de cada visão e guarda uma tabela de dependências, que diz qual visão pode ser obtida de outra em vez da tabela de fatos [@formiga1999, p. 100-104 do texto]. O custo é uma dependência em cadeia: um defeito no intermediário chega a todas.

Uma lista com quatro colunas mantém isso governável: a pergunta que o modelo responde, a pessoa responsável, a última reconstrução ensaiada e a data em que alguém o abriu pela última vez. A última coluna é a que permite apagar.

## O que continua em aberto
::: aberto Escolher sozinho entre aplicar e refazer
**Por que está aberto.** Em 2026, o artigo do Enzyme acerta 7 de 8 escolhas em um teste padronizado e deixa o tratamento completo do seu modelo de custo para trabalho futuro [@yadav2026, p. 8 e 11].

**Como investigar.** Registre, por algumas semanas, o tempo dos dois caminhos para as mesmas visões e avalie regras simples, como a proporção de linhas alteradas, contra um modelo treinado. **Dado:** históricos de atualização. **Ameaça:** cargas de uma empresa só. **O que mudaria a conclusão:** se a regra da proporção errar pouco, a complexidade do modelo não se justifica.
:::

::: aberto Leituras fortes sobre vários modelos
**Por que está aberto.** Uma tela que lê dois modelos pode ver um adiantado e outro atrasado. Kleppmann e coautores escrevem que a abordagem baseada em logs não oferece isolamento para leituras feitas direto nos bancos e esperam que a pesquisa o traga [@kleppmann2019, p. 6 do PDF].

**Como investigar.** Implemente uma leitura que receba uma posição e espere que todos os modelos a alcancem. Meça a espera em função do atraso do mais lento. **Ameaça:** a espera depende da cauda, que ambientes de teste mostram mal. O caso de uma pessoa que lê o que acabou de gravar está em [aula:lerescrita].
:::

::: aberto Mudar a conta sem reler o mundo
**Por que está aberto.** Gjengset mostra que visões com lacunas tornam algumas mudanças quase imediatas, e deixa em aberto se o sistema nunca faz mais trabalho do que uma equipe faria à mão em um banco relacional [@gjengset2021, p. 97 e 119-120].

**Como investigar.** Colete mudanças reais de consultas em repositórios abertos e classifique quantas poderiam reaproveitar o modelo antigo. **Ameaça:** o repositório mostra a consulta e raramente mostra o volume.
:::

Se um banco comum passar a manter qualquer consulta de forma incremental, com posição visível e troca sem parada, boa parte desta aula vira história. A pergunta que fica continuará sendo de quem desenha: **para esta tela, quanto atraso é aceitável, e quem vai saber quando ele passar disso?**
