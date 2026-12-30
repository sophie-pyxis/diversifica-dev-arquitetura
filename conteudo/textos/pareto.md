# ideia
## Uma lista em ordem carrega três decisões que ninguém anunciou
A primeira passada mostrou que a ordem muda quando a medida muda. Quem desenha o gráfico toma outras duas decisões antes disso, e quase nunca as diz em voz alta. A primeira é o que conta como um caso. A segunda é onde uma causa termina e a outra começa. Só depois vem a medida.

Leland Wilkinson descreveu o gráfico em um artigo que propõe consertá-lo: barras de frequência ordenadas, a maior à esquerda, com uma linha que vai somando as alturas. Ele registra que o desenho é muito usado para achar os fatores críticos de um defeito e que tem problemas a corrigir [@wilkinson2006]. O desenho é tão conhecido que parece neutro. Ele parece mostrar o que há, e mostra o que alguém decidiu contar, agrupar e pesar.

::: definicao Análise de Pareto, nesta aula
Uma ordenação de categorias por uma consequência. Ela depende de quatro escolhas: a **unidade** (o que é um caso), a **partição** (como os casos viram categorias), o **peso** (quanto vale cada caso) e a **janela** (de quando a quando). Trocar qualquer uma pode trocar a campeã, sem que nenhum dado mude.
:::

A definição é da aula. Ela serve para que uma discussão sobre "qual é o maior problema" vire uma discussão sobre quatro perguntas que têm resposta.

## Pareto não inventou o princípio, e o autor do nome confessou
A história é boa e ensina humildade. Quem batizou o princípio foi Joseph Juran, engenheiro de qualidade. Em 1974, ele publicou uma retratação com o título em latim: minha culpa. Conta que, nos anos 1920, notou que poucos tipos de defeito respondiam pela maior parte das falhas, como muita gente já tinha notado. Viu o mesmo em faltas ao trabalho e em causas de acidentes [@juran1974, p. 1].

Anos depois, em uma visita à General Motors, conheceu o trabalho de Vilfredo Pareto sobre a distribuição da riqueza. No fim dos anos 1940, escrevendo um manual, precisou de um nome curto e usou o do economista. A legenda da figura dava a entender que Pareto tinha enunciado uma lei geral. Não tinha. Os modelos dele tratavam de riqueza e não foram feitos para outros campos [@juran1974, p. 2-3].

O segundo erro foi com o desenho. A curva que sobe somando fatias é de Max Lorenz, que a criou em 1905 para medir concentração de riqueza. Juran admite que deveria ter dado o crédito a ele [@juran1974, p. 3]. Então o "gráfico de Pareto" junta uma ideia de Juran, uma curva de Lorenz e o nome de um terceiro.

Há um último detalhe na mesma página. Juran falava em poucos vitais e muitos **triviais**. Mais tarde trocou por muitos **úteis** [@juran1974, p. 3]. A mudança de uma palavra tem consequência. "Trivial" diz a Jair que as sessenta portas não importam. "Útil" diz que elas podem esperar, e que alguém continua cuidando delas.

## Oitenta e vinte são dois números de coisas diferentes
A versão popular diz que 80% dos efeitos vêm de 20% das causas. Repare que os dois números medem coisas distintas: um é parte do efeito, o outro é parte das causas. Eles não precisam somar 100. Podiam ser 80 e 10, ou 60 e 20. O par ficou famoso porque a soma redonda ajuda a memória.

A primeira passada tem quatro causas. Vinte por cento de quatro causas é menos de uma. Com poucas categorias, a regra nem pode ser enunciada. O motor é 25% das causas e responde por 58% das horas. Isso é concentração, e a palavra já diz tudo o que o dado permite.

E quando há muitas causas? Existe um modelo em que o 80/20 é exato, e ele é útil para mostrar como o caso é particular. Mark Newman, físico, explica que muitas quantidades do mundo seguem aproximadamente uma **lei de potência**: valores enormes são raros, mas não tão raros quanto em uma curva de sino. Se a riqueza segue essa lei com certo expoente, a parte $W$ que cabe à fração $P$ dos mais ricos é uma potência de $P$ [@newman2005, p. 11]. Na forma mais usada:

$$ W(P) = P^{\,(a-1)/a} $$

O número $a$ mede a desigualdade. Quanto mais perto de 1, mais concentrado.

::: exemplo O que é preciso para dar 80/20
Queremos $W(0{,}2) = 0{,}8$. Tirando logaritmos, $a = \ln 5 / \ln 4 \approx 1{,}16$. Com $a = 1{,}5$, os 20% de cima ficam com 58%. Com $a = 2$, com 45%. Com $a = 3$, com 34%.

Quando vale 80/20 exato, a regra se repete dentro do topo: os 4% de cima ficam com 64%, e o 0,8% de cima, com 51%.
:::

Oitenta e vinte é, portanto, um ponto em uma escala contínua. O modelo também não vale em toda parte. Aaron Clauset, Cosma Shalizi e Newman testaram com rigor 24 conjuntos de dados em que se dizia haver lei de potência. Em 17, a lei era plausível. Em 7, pôde ser descartada com firmeza. Entre os descartados está a riqueza, o assunto do próprio Pareto [@clauset2009, p. 23].

## O que se encontra quando alguém conta
A pergunta "é 80/20?" tem sido feita com dados. As respostas variam bastante.

| Onde | O que se contou | Os 20% de cima |
|---|---|---|
| Software de telecomunicação, 5 versões | Defeitos achados antes da entrega | 63% a 80% dos defeitos [@grbac2013, p. 11] |
| O mesmo, depois da entrega | Defeitos achados em uso | 58% a 81% [@grbac2013, p. 13] |
| Gastos com saúde, revisão de 55 estudos | Custo por pessoa em um ano | Os 10% de cima ficam com 68% [@wammes2018] |
| Gastos com saúde nos Estados Unidos, 2021 | Custo por pessoa em um ano | O 1% de cima fica com 24%, e a metade de baixo, com menos de 3% [@hernandezviver2024] |
| Cinco grandes ensaios em terapia intensiva | Pacientes recrutados por hospital | Para chegar a 80%, foi preciso de 41% a 70% dos hospitais [@ramanan2020] |

A concentração aparece em toda linha. A proporção exata, não. O último caso é o mais didático. Mahesh Ramanan e colegas esperavam encontrar a regra, porque todo mundo a repete. Concluíram que a distribuição era desigual **e** que o princípio não valia em nenhum dos cinco ensaios.

A postura correta é tratar 80/20 como pergunta. "Está concentrado?" pode ser respondido com o seu dado em dez minutos. "Quanto?" também. Nenhuma das duas precisa de um número decorado.

## Com mais gavetas que casos, a concentração é obrigatória
Há uma fonte de falso 80/20 que não depende de lei nenhuma. Suponha 500 arquivos em um sistema e 60 defeitos, cada um caindo em um arquivo ao acaso. No melhor dos casos, 60 arquivos têm defeito. Logo 100% dos defeitos estão em, no máximo, 12% dos arquivos. Ninguém escreveu código ruim. Havia mais gavetas que bolinhas.

A conta vale para ruas e acidentes, escolas e prêmios, clientes e reclamações. Sempre que os casos forem poucos diante das categorias, a maioria das categorias terá zero, e a minoria terá tudo. Antes de anunciar concentração, compare com o que o acaso faria com a mesma quantidade de casos e de gavetas. Se o sorteio der quase o mesmo desenho, você descobriu o tamanho da amostra.

O gráfico da garagem não sofre disso: são quatro categorias e cem casos. Uma lista de quarenta causas com cinquenta ocorrências sofre, e é uma lista comum.

## Por que tanta coisa se concentra
Se a concentração é tão comum, deve haver razões. Há várias, e saber qual delas age muda o que fazer.

**Causa comum.** Dez portas do mesmo lote de dobradiças falham juntas. A barra é alta porque um só motivo se repetiu. É a melhor notícia possível: um conserto resolve muitos casos.

**Quem tem recebe mais.** Newman descreve processos em que cada novidade se liga ao que já é grande. Um artigo muito citado é mais encontrado, e por isso mais citado. O mecanismo tem nomes diferentes em cada área, como vantagem acumulada [@newman2005, p. 18]. Em sistemas, um módulo cheio de regras atrai a próxima regra, porque é ali que as pessoas estão acostumadas a mexer. Retirar a barra de hoje resolve pouco, porque o processo constrói outra.

**Exposição.** A linha mais usada quebra mais. A concentração está no uso, e não no defeito. Dividir pelo uso a faz desaparecer.

**Registro.** Uma equipe anota tudo, e outra, nada. A barra mede disciplina.

As quatro produzem o mesmo desenho. Antes de gastar, pergunte qual delas fez a primeira barra. A primeira pede um conserto. A segunda pede mudar a regra que faz crescer. A terceira pede outro denominador. A quarta pede uma folha igual para todos.

## O outro Pareto, que ajuda mais do que se imagina
O mesmo economista dá nome a uma segunda ideia, que muita gente confunde com a primeira. Uma opção é **dominada** quando outra é pelo menos tão boa em tudo e melhor em alguma coisa. As que sobram formam a fronteira de Pareto.

Aplique à folha dos ônibus, com vezes e horas como duas medidas de gravidade. O painel tem 10 vezes e 5 horas. A porta tem 60 e 18. A porta é pior nas duas, então o painel pode ficar para depois sem discussão. O pneu tem 20 e 20. O motor tem 10 e 60. A porta tem mais vezes, o motor tem mais horas, e o pneu fica no meio: mais horas que a porta, mais vezes que o motor. Nenhum dos três domina o outro.

Esse passo é modesto e honesto. Ele tira da mesa o que ninguém defende e deixa visível o que é escolha de valor. A lista ordenada, ao contrário, sempre produz uma campeã, mesmo quando a vitória vem de uma preferência que ninguém declarou.

## Vizinhos com que o Pareto se confunde
| Ideia | Pergunta | Diferença |
|---|---|---|
| Análise de Pareto | Onde está o peso? | Descreve o que já aconteceu |
| [aula:wsjf] | O que fazer primeiro? | Põe na conta o esforço e o custo de esperar |
| [aula:matrizrisco] | O que pode acontecer? | Fala de eventos que talvez nem tenham ocorrido |
| [aula:restricao] | O que limita o conjunto? | Melhorar o maior peso pode não aumentar a vazão |
| [aula:percentil] | Como é o pior caso de quem usa? | Olha a distribuição dentro de uma categoria |

O Pareto costuma ser uma peça da etapa de análise de um projeto maior, como o de [aula:dmaic]. Ele diz onde cavar. Os outros dizem se vale a pena, com que ferramenta e quando parar.

# imagine
## O caderno acerta na troca de pergunta e engana na facilidade
**Onde acerta.** Café e geladeira estão no mesmo caderno e contam histórias opostas. Quem ordena por linhas corta o café e se frustra no fim do mês. A troca de medida é uma troca de pergunta, e o caderno não avisa.

**Onde engana.** No caderno, a consequência tem uma unidade só, o dinheiro, e ela está anotada ao lado. Em uma empresa, a consequência de um ônibus parado é tempo de quem espera, salário de quem conserta, multa, medo e, às vezes, um emprego perdido por atraso. Pôr tudo na mesma coluna exige uma troca que o caderno nunca pediu: quantas horas de espera valem um conserto?

**O que esconde.** O conserto da geladeira já aconteceu. Ser o maior gasto não o torna evitável. O café é menor e está inteiro ao alcance de quem anota. A lista mede peso. Ela não mede quanto desse peso pode ser retirado, e essa é a diferença entre um bom gráfico e uma boa decisão.

# preveja
## O que se repete parece maior do que é
Jair troca porta quase todo dia. Pergunte a ele qual é o maior problema, e a resposta virá pronta e sincera. Quem faz o trabalho vê a **frequência** de perto. A duração ele vê uma vez por ocorrência, e o passageiro no ponto ele não vê.

Solange tem o viés contrário. Ninguém liga para contar que a porta demorou. Ligam quando o ônibus não vem. O telefone dela é um filtro que só deixa passar o grave. Cada pessoa da reunião tem uma amostra verdadeira e parcial, e a lista de cada uma sai diferente.

Peter Knights, estudando equipamentos de mineração no Chile, separou os dois jeitos de ser grave com nomes que ajudam a conversa. Uma falha é **crônica** quando acontece muito e custa pouco por vez. É **aguda** quando acontece pouco e custa muito. A barra do gráfico soma tudo e apaga a diferença: mostra o total e esconde se ele veio de muitas vezes ou de muito tempo [@knights2001].

```svg alt="Mapa com vezes no eixo de baixo e horas por vez no eixo da esquerda. Motor no alto à esquerda, porta embaixo à direita, pneu no meio, painel embaixo à esquerda" legenda="Quanto mais à direita, mais frequente; quanto mais alto, mais demorada cada parada. Os eixos multiplicam em vez de somar. Motor e porta são graves de modos opostos."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="60" y="20" width="160" height="100" fill="#33202a"/><rect x="220" y="120" width="165" height="100" fill="#1a2a3d"/><path d="M60 20V220H385" fill="none" stroke="#64748b" stroke-width="2"/><text x="212" y="40" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">agudas</text><text x="378" y="140" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">crônicas</text><circle cx="118" cy="53" r="18" fill="#fb8b8b" fill-opacity=".85"/><text x="141.72688004119703" y="57.801121488347746" font-size="15" text-anchor="start" fill="#e6edf3">motor</text><circle cx="306" cy="187" r="13" fill="#6aaeff" fill-opacity=".85"/><text x="306.3865521760472" y="215.30631836431445" font-size="15" text-anchor="middle" fill="#e6edf3">porta</text><circle cx="191" cy="133" r="13" fill="#34d399" fill-opacity=".85"/><text x="209.23766648012813" y="137.77777777777777" font-size="15" text-anchor="start" fill="#e6edf3">pneu</text><circle cx="118" cy="164" r="10" fill="#a9b7c6" fill-opacity=".85"/><text x="118.33333333333331" y="189.2946805405755" font-size="15" text-anchor="middle" fill="#e6edf3">painel</text><text x="118.33333333333331" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="191.0822489521288" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="306.3865521760472" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">60</text><text x="54" y="57.801121488347746" font-size="15" text-anchor="end" fill="#a9b7c6">6 h</text><text x="54" y="137.77777777777777" font-size="15" text-anchor="end" fill="#a9b7c6">1 h</text><text x="54" y="191.51809326492358" font-size="15" text-anchor="end" fill="#a9b7c6">0,3</text><text x="222" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">vezes no trimestre</text><text x="200" y="287" font-size="15" text-anchor="middle" fill="#e6edf3">O tamanho do círculo é o total de horas.</text></svg>
```

A saída dele é desenhar os dois eixos. Um mostra quantas vezes; o outro, quanto dura cada vez. As duas famílias pedem tratamentos distintos. A crônica costuma ceder a uma peça melhor ou a uma mudança de uso. A aguda pede diagnóstico, estoque de peça e plano para o dia em que acontecer.

## Um hospital em que o mais frequente não era o mais caro
O caso da garagem é inventado. Um parecido foi medido. Em um hospital universitário de Taiwan, Yu-Wen Kuo e colegas examinaram 14.181 eventos de segurança registrados em 424.635 internações, de 2010 a 2015. As três categorias mais comuns foram queda (26,4%), problemas com tubos e cateteres (18,8%) e medicação (15,9%) [@kuo2020].

A lista por quantidade manda começar pelas quedas. Depois eles compararam cada grupo com pacientes parecidos que não tiveram evento. Nas quedas, custo e tempo de internação ficaram iguais em todos os 14 dias de referência. Nos tubos e cateteres, o custo foi maior em 86% deles. A segunda colocada em número era a primeira em consequência.

Leia com cuidado. O estudo mede custo para o hospital e dias de internação. Uma queda pode deixar medo de andar, e isso não está na conta. E associação não prova que o tubo causou o gasto. O que o caso mostra com firmeza é que a ordem por frequência e a ordem por custo eram diferentes, e que só se soube disso porque alguém mediu a segunda.

## Em uma mina, o maior desperdício era um mal-entendido
Nicolás Velásquez e colegas, de universidades do Chile e dos Estados Unidos, estudaram a manutenção das carregadeiras da maior mina subterrânea de cobre do Chile. Eles listaram onze situações que atrasam o conserto, com casos e horas por ano. Quatro delas mostram a troca de ordem [@velasquez2023, p. 15].

| Situação | Casos por ano | Horas por ano | Lugar por casos | Lugar por horas |
|---|---|---|---|---|
| Esperar a volta à operação | 2.590 | 2.978 | 1º | 3º |
| Achar que dava para consertar no local, e não dava | 2.516 | 679 | 2º | 6º |
| Pedir reboque sem precisar | 2.267 | 8.076 | 3º | 1º |
| Conserto interrompido por outra emergência | 1.854 | 7.600 | 4º | 2º |

As duas maiores por horas somam dois terços das 23.851 horas perdidas. Nenhuma é uma peça quebrada. A primeira é um diagnóstico trocado entre quem opera e quem conserta. A segunda é a emergência de um roubando o tempo do outro. Quem só tivesse uma lista por componente, com motor, pneu e freio, jamais as veria: a categoria não existia.

O estudo sugere treinar operadores e aproximar as duas equipes. Leia os números com uma reserva importante: parte dos dados foi simulada a partir de entrevistas, porque a mina não registrava tudo. A ordem é uma boa hipótese de trabalho, e a coluna decimal não merece confiança.

## A regra decorada faz ver o que não está lá
Quem aprendeu 80/20 costuma encontrá-lo. A razão está na forma: em qualquer lista ordenada, a curva acumulada sobe rápido e depois achata. Ela tem essa forma por construção, porque as maiores foram postas na frente.

A parte de exercícios da primeira passada mostrou um número que vale repetir de outro jeito. Com cinco causas **iguais** e 20 casos, a maior tem 6 ou mais em 80% das vezes. Ver uma campeã com 30% não informa quase nada. Para que a surpresa seja rara, com menos de 5% ou perto disso, ela precisaria ter 9 dos 20.

Existe também a previsão contrária, igualmente errada: a de que a distribuição seja uniforme e todos mereçam a mesma parte da verba. A terceira opção do desafio, dividir por quatro, supõe isso sem dizer. Entre a fé no 80/20 e a fé na igualdade, o caminho é contar.

# rodar
## Cada barra é um produto, e o gráfico só mostra o resultado
Kelly multiplicou antes de ordenar. Vale escrever o que ela fez, porque a conta explica por que duas listas verdadeiras discordam. Chame de $n_i$ o número de casos da causa $i$ e de $m_i$ a consequência média de cada um. O peso da causa é

$$ C_i = n_i \times m_i $$

Ordenar por vezes usa $n_i$. Ordenar por horas usa $C_i$. As duas listas coincidem quando a consequência média é parecida em todas as causas. Na folha dos ônibus, $m$ vai de 0,3 a 6 horas, vinte vezes de diferença. A lista por vezes supõe, sem dizer, que esse número seria 1.

Isso dá um teste rápido para o seu caso. Se a maior consequência média for pouco maior que a menor, conte e pronto. Se for cinco ou dez vezes maior, contar é escolher errado com dados certos.

## A campeã depende de onde se corta
Agora a escolha menos discutida, a das categorias. "Motor" reúne óleo, correia e sensor. Suponha que cada um tenha custado 20 horas. Se a oficina registrar os três separados, a lista fica assim: óleo 20, correia 20, sensor 20, pneu 20, porta 18, painel 5. A campeã sumiu. Nenhum ônibus parou menos.

::: teorema A partição decide quem é a primeira
Sejam três ou mais causas com pesos positivos. (a) Juntar duas causas nunca diminui o peso da maior categoria. (b) Dividir a maior nunca o aumenta. (c) Se uma causa $x$ não tem a maior barra, sempre existe uma forma de juntar as **outras** que a deixa ainda mais para trás, e uma forma de dividi-las que a põe em primeiro, desde que cada uma possa ser repartida em pedaços tão pequenos quanto se queira.
:::

::: demonstracao
**(a)** A categoria nova pesa a soma das duas, e a soma é maior que cada parcela. As demais não mudam. O máximo, portanto, não diminui. **(b)** Cada pedaço pesa no máximo o que pesava o todo, e as outras barras são menores ou iguais à maior original. O novo máximo não passa do antigo. **(c)** Juntando todas as outras, obtém-se uma barra maior que a maior de antes. Para o segundo caso, reparta cada causa maior ou igual a $x$ em pedaços menores que $x$. Nenhuma barra restante alcança $x$, e ela passa a ser a primeira.
:::

O resultado parece pequeno e tem uma consequência séria. **Quem define as categorias pode escolher a campeã.** Não é preciso mentir sobre um único caso. A oficina que não quer ver o motor em primeiro abre a categoria. A área que quer verba para o motor a mantém fechada.

A defesa é escrever a lista de categorias **antes** de ver os totais e usar um critério que não dependa do resultado. Um bom critério é o da ação: ficam juntos os casos que seriam resolvidos pelo mesmo conserto. Óleo e correia pedem coisas diferentes. Separe. Porta da frente e porta de trás usam a mesma peça de reforço. Junte.

## A primeira é mesmo maior que a segunda?
Antes de usar o computador, há um teste que cabe na margem da folha. Ele compara as duas maiores barras, quando elas são **contagens**.

::: teorema A diferença que o acaso explica
Se duas causas têm a mesma chance, e uma teve $a$ casos e a outra $b$, com $a + b$ fixo, então $a - b$ tem média zero e desvio-padrão $\sqrt{a+b}$.
:::

::: demonstracao
Dado que um caso é de uma das duas, ele é da primeira com chance 1/2. Com $n = a + b$ casos independentes, $a$ tem média $n/2$ e variância $n/4$. Como $a - b = 2a - n$, a média é $2(n/2) - n = 0$ e a variância é $4 \times n/4 = n$. O desvio-padrão é $\sqrt{n}$.
:::

A regra que sai daí: **só leve a sério uma diferença maior que o dobro da raiz da soma**. Porta e pneu, 60 e 20: a diferença é 40, e o dobro da raiz de 80 é cerca de 18. Não é acaso. Agora 9 e 4: a diferença é 5, e o limite, 7,2. Pode ser acaso. Mesmo 20 contra 10 fica abaixo do limite, 11.

O teste tem dois cuidados. As duas barras foram escolhidas **por serem** as maiores, e isso infla a diferença; trate o limite como mínimo. E ele não serve para horas ou dinheiro, em que um caso pode pesar cem vezes outro. Para esses, a próxima seção usa outra saída.

## A mesma garagem, outro trimestre
O motor teve dez paradas que somam 60 horas. Média de 6. O que a média não conta é como as horas se repartiram. O programa supõe, com números inventados, que nove casos foram moderados e um levou 33 horas, porque a peça veio de longe. Depois repete o trimestre mil vezes, sorteando cem paradas entre as que aconteceram. A técnica se chama **reamostragem**: usa a própria folha para imaginar as folhas que poderiam ter saído.

```python rodar
import random

# Horas de cada parada. O motor soma 60 em dez casos,
# e um deles, sozinho, levou 33.
motor = [1, 1, 2, 2, 2, 3, 4, 5, 7, 33]
paradas = (
    [("porta", 0.3)] * 60
    + [("pneu", 1.0)] * 20
    + [("motor", h) for h in motor]
    + [("painel", 0.5)] * 10
)


def primeira(lista):
    soma = {}
    for causa, horas in lista:
        soma[causa] = soma.get(causa, 0) + horas
    return max(sorted(soma), key=soma.get)


def repetir(lista, vezes=1000):
    dado = random.Random(17)
    conta = {}
    for _ in range(vezes):
        outro = [lista[int(dado.random() * len(lista))] for _ in lista]
        quem = primeira(outro)
        conta[quem] = conta.get(quem, 0) + 1
    return {c: round(100 * n / vezes) for c, n in sorted(conta.items(), key=lambda x: -x[1])}


print("como foi:", primeira(paradas))
print("repetindo o trimestre:", repetir(paradas))
sem = [p for p in paradas if p[1] != 33]
print("sem a parada de 33 h:", primeira(sem), repetir(sem))
```

O motor continua em primeiro em 88 de cada 100 trimestres imaginados. A conclusão da reunião se sustenta. Ela só não é certa: em 12 de cada 100, outra causa venceria por puro acaso. Tirando a parada de 33 horas, o motor ainda lidera, com 27 horas contra 20 do pneu, e a segurança cai para 68 em 100.

Esse é o tipo de número que muda o tom da conversa. "O motor é o maior problema" vira "o motor provavelmente é o maior, e mais da metade do peso dele está em uma única parada". A pergunta seguinte fica boa: aquela parada pode se repetir? Se a causa foi falta de peça, o conserto é no estoque, e o motor nem precisa ser aberto.

::: limite O que a reamostragem não vê
Ela só sorteia o que já aconteceu. Se a falha mais grave da garagem ainda não ocorreu, nenhuma repetição a mostrará. E supõe paradas independentes: se dez portas quebraram por causa do mesmo lote de dobradiças, há menos informação do que parece.
:::

## Uma hora de espera não é doze esperas de cinco minutos
Somar horas supõe que o incômodo cresce em linha reta. Sessenta paradas de porta, com 18 minutos cada, valem 18 horas. Uma parada de 18 horas valeria o mesmo. Para a planilha de custo, talvez. Para quem espera, não.

Há duas maneiras de corrigir. A primeira é um **limiar**: contar só o que passa do intervalo entre dois ônibus. Se o próximo chega em 20 minutos, uma parada de 18 não deixou ninguém para trás, e a porta sai da lista de quem usa o serviço. A segunda é fazer o peso crescer mais depressa que o tempo. Elevar a duração ao quadrado, por exemplo, faz uma parada de 4 horas valer dezesseis vezes uma de 1 hora.

Com a folha da simulação, a soma dos quadrados dá 1.202 para o motor, 20 para o pneu, 5,4 para a porta e 2,5 para o painel. A ordem é a mesma da lista por horas. A distância mudou de três para sessenta vezes, e quase tudo vem de uma parada só. O quadrado é uma escolha tão discutível quanto qualquer outra. O exercício útil é trocar a curva e ver se a campeã resiste. Se resistir a todas as curvas razoáveis, você pode parar de discutir a curva.

## Do peso à verba: a conta que põe a campeã por último
O desafio da primeira passada perguntou para onde vai o dinheiro. O gráfico responde onde está o peso. Para decidir, faltam três números: quanto do peso dá para tirar, com que chance e a que preço. O ganho esperado de atacar a causa $i$ é

$$ G_i = C_i \times r_i \times q_i $$

em que $r_i$ é a parte removível e $q_i$ a chance de o conserto funcionar. O programa testa todas as combinações que cabem em cada verba. Os valores são inventados, e os preços estão em milhares de reais.

```python rodar
from itertools import combinations

# causa: (horas, parte que da para tirar, chance, preco)
causas = {
    "motor": (60, 0.4, 0.50, 30),
    "porta": (18, 0.9, 0.95, 8),
    "pneu": (20, 0.5, 0.80, 5),
    "painel": (5, 0.8, 0.90, 4),
}


def horas(c):
    h, parte, chance, _ = causas[c]
    return h * parte * chance


def melhor(verba):
    todos = [
        g
        for n in range(5)
        for g in combinations(causas, n)
        if sum(causas[c][3] for c in g) <= verba
    ]
    return max(todos, key=lambda g: sum(map(horas, g)))


for c in causas:
    v, r = horas(c), horas(c) / causas[c][3]
    print(f"{c:<8}{v:5.1f} h, {r:.2f} por mil reais")
for verba in (10, 17, 30, 47):
    g = melhor(verba)
    print(f"verba {verba}: {' + '.join(g)},", f"{sum(map(horas, g)):.1f} h")
```

Com 30 mil, a empresa poderia pagar a investigação do motor e tirar 12 horas esperadas. Pelo mesmo dinheiro, consertar porta, pneu e painel tira 27, e ainda sobram 13 mil. **A maior barra do gráfico dá o pior retorno por real.** Ela só entra quando há dinheiro para tudo.

```svg alt="Duas listas de barras. Por peso: motor 60, pneu 20, porta 18, painel 5. Por retorno: porta 1,92, pneu 1,6, painel 0,9, motor 0,4" legenda="Siga o motor da esquerda para a direita: ele vai do primeiro ao último lugar. Os preços e as chances são inventados para a aula."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="100" y="26" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">peso, em horas</text><text x="300" y="26" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">horas por mil reais</text><rect x="12" y="62" width="132" height="18" rx="4" fill="#fb8b8b"/><text x="12" y="57" font-size="15" text-anchor="start" fill="#e6edf3">Motor</text><text x="150.0" y="76" font-size="15" text-anchor="start" fill="#a9b7c6">60 h</text><rect x="12" y="112" width="44" height="18" rx="4" fill="#34d399"/><text x="12" y="107" font-size="15" text-anchor="start" fill="#e6edf3">Pneu</text><text x="62.0" y="126" font-size="15" text-anchor="start" fill="#a9b7c6">20 h</text><rect x="12" y="162" width="40" height="18" rx="4" fill="#6aaeff"/><text x="12" y="157" font-size="15" text-anchor="start" fill="#e6edf3">Porta</text><text x="57.6" y="176" font-size="15" text-anchor="start" fill="#a9b7c6">18 h</text><rect x="12" y="212" width="11" height="18" rx="4" fill="#a9b7c6"/><text x="12" y="207" font-size="15" text-anchor="start" fill="#e6edf3">Painel</text><text x="29.0" y="226" font-size="15" text-anchor="start" fill="#a9b7c6">5 h</text><rect x="214" y="62" width="119" height="18" rx="4" fill="#6aaeff"/><text x="214" y="57" font-size="15" text-anchor="start" fill="#e6edf3">Porta</text><text x="339.03999999999996" y="76" font-size="15" text-anchor="start" fill="#a9b7c6">1,92</text><rect x="214" y="112" width="99" height="18" rx="4" fill="#34d399"/><text x="214" y="107" font-size="15" text-anchor="start" fill="#e6edf3">Pneu</text><text x="319.2" y="126" font-size="15" text-anchor="start" fill="#a9b7c6">1,6</text><rect x="214" y="162" width="56" height="18" rx="4" fill="#a9b7c6"/><text x="214" y="157" font-size="15" text-anchor="start" fill="#e6edf3">Painel</text><text x="275.8" y="176" font-size="15" text-anchor="start" fill="#a9b7c6">0,9</text><rect x="214" y="212" width="25" height="18" rx="4" fill="#fb8b8b"/><text x="214" y="207" font-size="15" text-anchor="start" fill="#e6edf3">Motor</text><text x="244.8" y="226" font-size="15" text-anchor="start" fill="#a9b7c6">0,4</text><path d="M200 40V240" stroke="#334155" stroke-width="2"/><text x="200" y="266" font-size="15" text-anchor="middle" fill="#e6edf3">A primeira do peso é a última do retorno.</text><text x="200" y="288" font-size="15" text-anchor="middle" fill="#e6edf3">As duas listas usam a mesma folha.</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M188 71C200 90 188 200 208 221"/></circle></svg>
```

::: teorema Quando a ordem por retorno é a melhor
Se cada conserto puder ser feito em parte, com ganho e preço na mesma proporção, gastar primeiro onde $G_i/p_i$ é maior dá o maior ganho possível para qualquer verba.
:::

::: demonstracao
Suponha um plano ótimo que gasta um valor $\varepsilon$ na causa $j$ enquanto ainda há o que comprar na causa $i$, com $G_i/p_i > G_j/p_j$. Passe esse $\varepsilon$ de $j$ para $i$. O ganho muda em $\varepsilon\,(G_i/p_i - G_j/p_j)$, que é positivo. O plano não era ótimo, o que contradiz a hipótese. Logo todo plano ótimo esgota as causas na ordem do retorno.
:::

Consertos raramente se dividem: não se instala meia peça de reforço. Aí a regra vira uma boa aproximação, que pode errar. Com verba de 10 mil, ela sugere a porta e deixa 2 mil parados. Se houvesse dois consertos de 5 mil valendo 8 horas cada um, juntos dariam 16 e venceriam a porta. Com poucas opções, teste todas, como faz o programa. O custo de esperar, que esta conta ignora, está em [aula:wsjf].

Isso significa que o Pareto estava errado? Não. Ele respondeu a outra pergunta. E há um argumento a favor do motor que a tabela não mostra: a chance de 50% e a parte de 40% são palpites. Uma investigação pequena, de 3 mil, pode dizer se elas são 90% ou 5%. A melhor compra talvez seja a resposta, e não o conserto.

## A saúde pública já teve esta discussão
Peso ou parte removível? A pergunta divide a economia da saúde há décadas. De um lado, ordenar doenças pela carga que causam, em mortes e em anos vividos com limitação. Do outro, ordenar **ações** pelo que cada real consegue evitar.

Virginia Wiseman e Gavin Mooney são os críticos mais diretos da primeira. Para definir prioridade de serviços, escrevem, a estimativa da carga é irrelevante, salvo talvez como parte de um critério de equidade. Se a necessidade for entendida como capacidade de se beneficiar, ela importa menos ainda [@wiseman1998]. Traduzindo para a garagem: a altura da barra do motor não diz quanto o próximo real faz por ele.

Kristian Hansen e Glyn Chapman trabalharam com as duas coisas no Zimbábue, em 1997. Calcularam o custo de 65 ações de saúde. O HIV era uma das maiores cargas do país. Dentro dele, tratar outras infecções sexualmente transmissíveis, para evitar novos contágios, custava 129 dólares do Zimbábue por ano de vida saudável ganho. Dar remédio para prevenir infecções oportunistas em quem já tinha a doença custava 9.959, no hospital distrital [@hansen2008]. A mesma barra continha ações com custo 77 vezes diferente. Escolhendo por carga e por custo, o pacote proposto evitaria 26% da carga com um décimo do orçamento.

O número não encerra a questão, e é bom que não encerre. A ação cara era para pessoas que já estavam doentes. Uma conta que só compra o mais barato as deixaria sem nada, e o preço dos remédios de 1997 não é o de hoje. Eficiência e dever com quem sofre agora são dois critérios. O método mostra o preço de cada escolha. Ele não tem autoridade para escolher.

## Quando a consequência tem duas medidas
E se a empresa quiser considerar vezes e horas? A tentação é criar uma nota. Dê peso $w$ às vezes e $1-w$ às horas, com cada medida em fração do total. A porta fica com $0{,}60w + 0{,}175(1-w)$, e o motor, com $0{,}10w + 0{,}583(1-w)$. As duas se igualam quando

$$ 0{,}50\,w = 0{,}408\,(1-w) \quad\Rightarrow\quad w \approx 0{,}45 $$

Com $w = 0{,}4$, ganha o motor. Com $w = 0{,}5$, ganha a porta. Todo o debate entre Jair e Solange cabe na distância entre 0,4 e 0,5, e ninguém na reunião saberia defender um contra o outro.

```svg alt="Duas retas que se cruzam. A do motor desce e a da porta sobe conforme cresce o peso da quantidade; o cruzamento fica em 45%" legenda="À esquerda do ponto amarelo, vence o motor. À direita, a porta. Quem escolhe o peso escolhe a campeã."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M56 24V214H380" fill="none" stroke="#64748b" stroke-width="2"/><path d="M56 163L376 40" stroke="#6aaeff" stroke-width="4"/><path d="M56 45L376 185" stroke="#fb8b8b" stroke-width="4" stroke-dasharray="10 5"/><path d="M200 108V214" stroke="#facc15" stroke-width="2" stroke-dasharray="4 5"/><circle cx="200" cy="108" r="7" fill="#facc15"/><text x="370" y="32" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">porta</text><text x="84" y="38" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">motor</text><text x="207.68" y="206" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">45%</text><text x="56" y="234" font-size="15" text-anchor="start" fill="#a9b7c6">só horas</text><text x="380" y="234" font-size="15" text-anchor="end" fill="#a9b7c6">só vezes</text><text x="218" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">importância dada à quantidade</text><text x="200" y="284" font-size="15" text-anchor="middle" fill="#e6edf3">A nota não decide: o peso decide.</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M56 45L200 108L376 40"/></circle></svg>
```

A primeira passada recusou a nota única porque ela esconde a escolha dentro dos pesos. A conta mostra o tamanho do esconderijo. Se for obrigada a usar uma nota, publique o ponto de virada junto: "a porta vence se dermos mais de 45% de importância à quantidade". Quem discordar do peso passa a discordar em público, e isso é um progresso.

# linhas
## A unidade: o que é uma linha da folha
A primeira passada trocou avisos por paradas, e a ordem mudou. O problema é mais geral que um sistema que repete mensagens. Toda contagem escolhe uma unidade, e às vezes a conclusão inteira mora nessa escolha.

O melhor exemplo vem do software. Neil Walkinshaw e Leandro Minku examinaram cem sistemas públicos para saber se 20% dos arquivos concentram 80% dos defeitos. A resposta foi sim, com uma condição que muda tudo: o princípio vale **se** um defeito consertado em vários arquivos for contado uma vez em cada um deles. Contando cada defeito uma vez só, a regra não se sustenta do mesmo modo. Eles viram também que os arquivos do topo costumam ser consertados junto com muitos outros menos frequentes, e concluem que concentrar a atenção nos 20% seria provavelmente um engano [@walkinshaw2018].

A dupla contagem é um defeito comum e quase invisível. Na garagem, uma parada pode ter duas causas anotadas: o painel apagou porque a bateria falhou. Há três regras possíveis, e cada uma serve a um fim.

| Regra | Como conta | Serve para |
|---|---|---|
| Uma causa por parada | Escolhe-se a que iniciou | Somar horas sem repetir; os totais fecham |
| Todas as causas | A parada entra em cada uma | Planejar a oficina; os totais passam de 100% |
| Dividida | Meia parada para cada | Orçamento; difícil de explicar |

Escreva a regra no rodapé do gráfico. Se a soma das barras passar do total de casos, diga por quê. Quem lê supõe a primeira.

## A partição: causa, sintoma e lugar não se misturam
Uma lista comum em oficinas é assim: porta, motor, linha 12, chuva, motorista novo. São quatro naturezas diferentes. Porta e motor são partes do ônibus. Linha 12 é lugar. Chuva é condição. Motorista novo é pessoa, e quase sempre é também um jeito de encerrar a conversa.

Uma parada pode ser de porta, na linha 12, com chuva. Ela cabe em três barras, e a escolha de quem anota decide qual delas cresce. O conserto é usar uma coluna para cada pergunta: **o que** falhou, **onde**, **em que condição**. Cada coluna dá o seu gráfico, e a mesma folha responde a todas.

Para categorias bem-feitas, três testes:

- **Um caso cabe em uma só?** Peça a duas pessoas que classifiquem as mesmas vinte paradas. Onde discordarem, a definição está frouxa. O método está em [aula:operacional].
- **A categoria sugere uma ação?** "Falha elétrica" não diz a ninguém o que fazer. "Conector solto" diz.
- **"Outros" é pequeno?** Se for a segunda maior barra, a lista está pronta pela metade. Deixe-a sempre no fim, mesmo quando for grande, e abra-a antes de decidir.

## O peso: a consequência de quem
Horas fora da rua é uma boa medida. Ela ainda trata igual uma hora às três da tarde e uma às seis da manhã, uma linha com ônibus a cada cinco minutos e outra com um por hora. Na segunda, perder um ônibus significa chegar atrasada ao trabalho.

A escolha do peso define **de quem** é o problema. Veja a mesma folha com três pesos possíveis.

| Peso | Quem é ouvido | O que tende a subir |
|---|---|---|
| Horas de oficina | Quem conserta e quem paga o salário | A porta |
| Horas fora da rua | A operação | O motor |
| Pessoas que ficaram no ponto, vezes minutos | Quem depende do ônibus | O que falha no pico e em linhas sem alternativa |

O terceiro peso é mais trabalhoso. Uma estimativa grosseira já ajuda: lotação média do horário vezes intervalo até o próximo ônibus. Um número aproximado da coisa certa costuma decidir melhor que um número exato da coisa errada. Diga que é estimativa e mostre a conta.

## A janela: quando começa e quando acaba
Um trimestre com chuva forte tem mais falhas elétricas. Um ano dilui a onda, e também esconde que o problema acabou em março. Três cuidados resolvem quase tudo.

1. **Fixe o período antes** de olhar o resultado. "Desde que a frota nova chegou" é uma janela. "Desde abril, que é quando fica pior" é uma conclusão disfarçada.
2. **Compare duas janelas.** Se a campeã for outra no trimestre anterior, diga isso antes de pedir dinheiro.
3. **Divida pelo uso.** A linha A teve 30 paradas, e a B, 15. Se a A rodou 300 mil quilômetros e a B, 75 mil, são 10 e 20 paradas por 100 mil quilômetros. A linha com menos paradas falha o dobro.

O terceiro ponto derruba muitos rankings. Quem trabalha mais aparece mais. O ônibus que nunca sai da garagem é o mais confiável da frota.

## Dividir pelo uso cria uma armadilha nova
O terceiro cuidado tem um efeito colateral que surpreende até quem trabalha com números. Ao ordenar por **taxa**, as unidades pequenas ocupam os dois extremos da lista.

Suponha que todas as linhas tenham exatamente a mesma qualidade, 10 paradas por 100 mil quilômetros. Uma linha curta rodou 20 mil e deveria ter 2. Por acaso, ela terá 4 ou mais em 14% dos trimestres, o que daria o dobro da taxa e o primeiro lugar entre as piores. Em outros 14%, terá zero, e será premiada como exemplo. Uma linha longa, com 1 milhão de quilômetros, deveria ter 100. Chegar a 200 por acaso é praticamente impossível.

O resultado é uma lista em que as piores e as melhores são quase sempre pequenas, sem que haja diferença nenhuma entre elas. Visitar a campeã para aprender o segredo dela é visitar a sorte.

Duas defesas funcionam. Mostre o número de casos ao lado da taxa, e não ordene o que tem menos de umas dez ocorrências esperadas. Ou junte trimestres até que a linha pequena tenha casos suficientes. Se nada disso for possível, trate as pequenas em conversa, uma a uma.

## Abra a maior barra antes de gastar
Quando a primeira barra for escolhida, faça um segundo Pareto **dentro** dela. Foi o que a reunião decidiu ao dizer que "motor" ainda não era um conserto. O segundo gráfico usa casos, e não opiniões: abra as dez ordens de serviço e leia.

Com dez casos, ler é melhor que contar. Uma tabela com data, ônibus, o que foi trocado, quanto esperou por peça e quanto durou o conserto mostra o que o gráfico não mostra. A parada de 33 horas pode ter tido 2 de conserto e 31 de espera. Nesse caso, o nome verdadeiro da maior barra é "peça que não havia".

Separar o tempo em **espera** e **trabalho** é quase sempre a descoberta mais útil dessa etapa. O caminho para achar esperas está em [aula:vsm].

## Uma reunião de quarenta minutos que chega a uma decisão
O gráfico costuma aparecer pronto, e a sala discute a primeira barra. Uma ordem melhor começa antes dele. O roteiro é proposta desta aula.

1. **Cinco minutos, sem gráfico.** Cada pessoa escreve qual acha que é a maior causa e em que medida pensou. As respostas revelam os pesos escondidos. Jair escreverá "porta, em vezes". Solange, "ônibus que não vem".
2. **Cinco minutos para a regra.** Quem preparou lê a unidade, as categorias e o período. Só se corrige a regra agora, enquanto ninguém viu a ordem.
3. **Dez minutos para as duas listas**, por quantidade e por consequência, lado a lado. A pergunta é "o que mudou de lugar, e por quê?".
4. **Cinco minutos para o que falta.** O que não foi anotado? O que sai da fila?
5. **Dez minutos para a verba.** De cada candidata: quanto dá para tirar, a que preço, com que certeza.
6. **Cinco minutos para o preço.** Quem fica esperando ouve isso na sala, com data de revisão.

O primeiro passo é o que mais muda a conversa. Quem escreveu um palpite descobre que estava medindo outra coisa, e não que estava errado.

## Quando a folha é um sistema de alertas
Em tecnologia, a contagem vem de graça, e com ela um cuidado a mais. Um defeito só pode gerar centenas de alertas, porque vinte serviços dependem do que caiu. Um Pareto de alertas põe em primeiro lugar o serviço mais **ligado**, e não o mais frágil.

A correção tem três partes. Agrupe alertas que começaram na mesma janela e têm a mesma origem, e conte o grupo uma vez. Registre a duração do ponto de vista de quem usa, e não a do alerta, que pode ter sido silenciado. E mantenha uma categoria para o alerta que não pedia ação nenhuma. Se ela for a maior barra, o primeiro conserto é no próprio sistema de alertas. Investigar o que se repete é assunto de [aula:itil].

Há uma vantagem que a garagem não tem: a folha pode ser refeita toda noite. O risco vem junto. Um painel que se reordena sozinho muda a prioridade da equipe a cada manhã, por acaso. Fixe a revisão em uma data, como na folha de papel.

## O desenho honesto
O gráfico clássico tem duas escalas: a altura das barras à esquerda e a porcentagem acumulada à direita. Ele tem armadilhas conhecidas por quem o usa.

- **Comece as barras no zero.** Cortar a base transforma uma diferença pequena em abismo.
- **Escreva os números.** Com seis barras, há espaço. Quem lê não deve estimar.
- **Faça as duas escalas terminarem no mesmo ponto.** O total à esquerda na altura dos 100% à direita. Assim a linha começa no topo da primeira barra, e a figura fecha.
- **Diga unidade, período, regra e quantidade de casos** no rodapé.
- **Ponha os casos de segurança fora**, em uma lista ao lado, com data e responsável.
- **Duvide do corte em 80%.** Nada acontece ali. A linha não muda de natureza quando cruza esse número.

A linha acumulada responde a uma pergunta: quantas causas eu precisaria resolver para chegar a tanto? Se a pergunta não for essa, uma lista só com barras comunica melhor.

## Uma folha preenchida
O modelo abaixo cabe em uma página e acompanha o gráfico. O caso é o da garagem fictícia.

| Campo | Preenchido |
|---|---|
| Pergunta que a lista responde | Onde a frota perde mais horas de rua? |
| Unidade | Uma parada: ônibus fora de serviço por mais de 10 minutos |
| Regra para duas causas | Fica a que começou; a outra vai para observação |
| Categorias | Porta, pneu, motor, painel; definidas em janeiro, antes da contagem |
| Peso | Horas entre a saída e a volta à rua |
| Janela | Abril a junho; o trimestre anterior está no verso |
| Casos | 100 paradas; 103 horas |
| O maior caso sozinho | Motor, 33 horas; retirado, o motor segue em primeiro |
| Firmeza da liderança | 88 em 100 na reamostragem |
| Fora da fila | Freio, direção, incêndio e elevador de acesso: tratados no dia |
| Quem perde com esta ordem | A oficina, com mais um trimestre de portas |
| Próxima leitura | 5 de outubro, com a mesma regra |

As linhas "o maior caso sozinho", "fora da fila" e "quem perde" são acréscimos da aula. Elas respondem às três objeções mais comuns antes que apareçam.

## O que oito empresas de ônibus tinham e não tinham
Oscar Melgar, em dissertação na Universidade Federal de Santa Catarina, avaliou a manutenção de oito empresas de ônibus urbano em Salvador e Florianópolis. As práticas mais presentes, tanto nas melhores quanto nas piores, eram sistemas de informação e serviços terceirizados. As menos usadas, também nos dois grupos, eram **treinamento** e política de incentivos. E a maior distância de resultado entre líderes e retardatárias estava nas reclamações dos motoristas, bem menores nas primeiras [@melgar2008, p. 85].

O autor usou esses dados para comparar empresas, e não para montar um Pareto. A leitura seguinte é da aula. Uma lista de paradas por peça jamais teria uma barra chamada "treinamento", porque ninguém escreve isso em uma ordem de serviço. E quem dirige percebe o defeito antes que ele vire parada. A reclamação de motorista é um dado que chega cedo, de graça, e que costuma ser tratado como ruído. Vale uma coluna.

## Um caso brasileiro: o mesmo gráfico, duas construtoras
Daniel Cruz, em dissertação na Universidade Federal de Goiás, analisou os pedidos de assistência técnica depois da entrega de prédios residenciais em Goiânia. Em uma empresa, as instalações de água e esgoto lideravam com 28% dos pedidos, e as portas de madeira tinham 14%. Na outra, era o contrário: portas com 27%, água e esgoto com 19% [@cruz2013].

Duas lições saem daí. A primeira é não importar a lista do vizinho. Mesmo setor, mesma cidade, campeãs diferentes. A segunda está no passo seguinte da pesquisa: depois do Pareto por quantidade, ele avaliou gravidade, custo provável e dificuldade de cada conserto, porque a contagem sozinha não indicava a prioridade. Um vazamento e uma porta que raspa no chão não são o mesmo incômodo para quem mora ali.

# quebre
## O gráfico conta o que foi anotado
A primeira passada tratou do sistema que anota demais. O caso oposto é mais comum e mais perigoso: o que ninguém anotou. Uma causa sem registro tem barra de altura zero, e o gráfico fica com cara de completo.

Elena Ramírez e colegas avaliaram o sistema de notificação de incidentes de um grande hospital na Espanha. Compararam as notificações com a taxa de eventos adversos estimada em um estudo nacional e concluíram que cerca de **82%** não eram notificados [@ramirez2018]. Um Pareto feito com aquela base ordena os 18% que apareceram. Se todas as causas fossem omitidas na mesma proporção, a ordem ainda estaria certa. Não há motivo para supor isso. Notifica-se mais o que é visível, o que não dá punição e o que tem um campo pronto no formulário.

No mesmo hospital, a taxa de notificação subiu de 0,39 para 3,4 por mil dias de internação em três anos. O número de notificações acompanhou as oficinas sobre segurança. O próprio estudo lê o aumento como sinal de uma cultura melhor, e não de um hospital mais perigoso [@ramirez2018]. Quem olhasse só as barras veria um desastre.

::: exemplo Três perguntas para a barra que não existe
**O que nós consertamos sem anotar?** Jair aperta um parafuso em dois minutos e segue. Isso nunca vira linha.
**Quem teria problema se anotasse?** Uma batida leve no pátio some da folha se o salário for descontado.
**Que queixa não tem campo no formulário?** "O motorista não esperou eu sentar" não é porta, nem pneu, nem motor.
:::

## Quem não aparece na base não aparece na fila
A omissão tem direção. Joanne Goldman e colegas iniciaram no Canadá um estudo sobre isso. O ponto de partida deles é que os danos a pacientes atingem mais certos grupos, e que os sistemas de notificação não foram desenhados para enxergar essa desigualdade; podem até escondê-la ou reforçá-la [@goldman2025]. É um protocolo, com resultados ainda por vir. A pergunta já serve.

Pense na garagem. O elevador de acesso para cadeira de rodas falhou três vezes no trimestre, somando duas horas. Na lista por vezes, ele fica atrás do painel. Na lista por horas, também. Em qualquer Pareto feito com o conjunto da frota, ele é o último, porque poucas pessoas usam. E poucas usam, em parte, porque ele falha.

Aqui a lei decide antes do gráfico. A Lei Brasileira de Inclusão, nos artigos 46 e 48, determina que os veículos de transporte coletivo em operação sejam acessíveis, para garantir o uso por todas as pessoas, e assegura o direito ao transporte em igualdade de oportunidades [@lei13146]. Uma obrigação não compete por verba com uma conveniência. O elevador sai da fila pela mesma porta que o freio.

::: definicao Fora da fila
Um item sai da ordenação quando a consequência não pode ser trocada por horas ou dinheiro: risco à vida, direito garantido em lei, dano que não se desfaz. Ele ganha responsável e prazo próprios. A lista desses itens é curta, escrita antes e assinada por quem pode ser cobrado. Se tudo entra nela, ela não protege nada.
:::

A medicina vive esse dilema com as doenças raras. Cerca de 80% das pessoas com doença rara têm uma de 149 doenças. Alexandra Berger e colegas examinaram o ensino médico alemão e recomendam que ele inclua as mais frequentes desse grupo, já que não cabe tudo. O argumento é sensato, e o próprio estudo reconhece o limite: as ultrarraras continuam de fora [@berger2024]. Para os outros 20%, a prioridade bem calculada tem o rosto de uma porta fechada. O Pareto ajuda a gastar bem a primeira verba. Alguém precisa responder pela segunda.

## "Divida a minha barra em três"
Uma central que compra flores de pequenos sítios e entrega a floristas perdeu 270 mil reais em um semestre. Caso fictício, números inventados. Este é o gráfico que iria para a diretoria na quinta.

| Causa | Perda (mil R\$) | Parte |
|---|---|---|
| Câmara fria | 96 | 36% |
| Colheita fora do ponto | 70 | 26% |
| Transporte | 60 | 22% |
| Pedido cancelado | 44 | 16% |

Na terça, Gaspar, que cuida da câmara, pede uma correção: "a câmara são três defeitos diferentes. Compressor, 38. Porta aberta, 33. Sensor, 25. Quem conserta um não conserta o outro". Berenice, que montou a folha, refaz o desenho. A nova primeira barra é a colheita, com 70.

Só que a colheita não tem ninguém na sala. Ela é feita por 37 famílias, e o conserto já está escrito na ata: descontar do pagamento a flor que chegar aberta demais.

### Gaspar está certo, e isso não encerra o assunto
O argumento dele é o desta aula: uma causa que se conserta de três modos são três causas. Ele tem ainda um motivo que não disse. No semestre passado, a primeira barra foi a dele, e a reunião terminou com a frase "a manutenção não dá conta". Ninguém perguntou pelo compressor, que tem 14 anos.

Berenice também tem um motivo para querer encerrar depressa. É a terceira versão da folha, e cada mudança depois de ver a ordem parece arranjo. Ela procura Honorina, que recebe as flores e fala com os sítios todo dia. "Descontar de quem?", pergunta Honorina. "Das 70, umas 34 são de gente que entrou neste ano e nunca recebeu a tabela do ponto de corte. Outras 21 foram na semana da chuva."

Berenice aplica então a mesma faca a todas as barras: **divide-se quando o conserto e quem conserta mudam**.

| Causa, com o mesmo corte | Perda (mil R\$) |
|---|---|
| Pedido cancelado | 44 |
| Compressor | 38 |
| Espera na doca | 36 |
| Sítios novos sem orientação | 34 |
| Porta da câmara aberta | 33 |
| Sensor | 25 |
| Caixa inadequada | 24 |
| Semana de chuva | 21 |
| Variedade frágil | 15 |

A campeã passou a ser uma linha que ninguém discutia: o cancelamento, que não se dividiu porque tem uma regra só, da área comercial. E a distância entre as primeiras é tão pequena que a ordem quase não decide nada. O que decide é o preço de cada conserto. Uma mola de porta custa 6 mil e ataca 33. Uma visita aos sítios novos custa menos.

**O preço da escolha.** O gráfico bonito, com uma barra alta, morreu. A diretoria queria um culpado e recebeu nove linhas. A área comercial, que achava a reunião assunto dos outros, saiu irritada. Gaspar ganhou a divisão e perdeu a proteção: o compressor de 14 anos está agora na lista com nome próprio, e a porta aberta é hábito da equipe dele.

### Escolher a regra depois de ver o resultado
Ninguém aqui mentiu. Linda Babcock e George Loewenstein reuniram estudos em que as pessoas julgavam o que é justo em uma disputa. O julgamento pendia para o próprio lado, e uma parte disso vinha de avaliar as informações de modo seletivo. O viés aparecia em laboratório e também em negociações de salário entre sindicatos de docentes e distritos escolares da Pensilvânia. Havia modos de reduzi-lo [@babcock1997]. Lemos o resumo. São negociações, e não gráficos. A ponte é nossa: um corte de categoria é uma decisão sobre quem paga, e cada um acha natural o corte que o poupa. Berenice inclusive, com pressa de fechar.

Daí uma ordem de trabalho. Escreva a regra do corte antes dos totais, como pede a folha preenchida. Se alguém contestar depois, a contestação é bem-vinda com duas condições: vale para todas as barras, e as duas versões ficam no verso.

::: exercicio Uma barra pede para sair de cena
Os atrasos de uma transportadora, em horas: triagem 80, trânsito 65, endereço errado 55. A chefe da triagem pede para dividir a sua barra em "esteira" (45) e "leitura de etiqueta" (35). O trânsito passaria a primeiro. Os motoristas, terceirizados, não estão na reunião. O que você responde, e o que faz com as outras barras?
:::
::: solucao
"A divisão faz sentido se quem conserta a esteira não é quem conserta a leitura. Vou aplicá-la, e vou aplicar a mesma pergunta às outras duas. No trânsito, quero separar o que é rota mal montada por nós do que é rua parada. No endereço, o que veio errado do cliente e o que digitamos errado. Mostro as duas versões, digo que a regra mudou depois de vermos a ordem, e chamo alguém dos motoristas antes de decidir qualquer coisa sobre eles."

**Correção, de 0 a 5.** Aceita o que há de certo no pedido (1). Aplica o mesmo corte a todas as barras (1). Diz que a regra mudou depois da ordem e guarda as duas versões (1). Percebe quem subiria ao topo sem estar presente, e o chama (1). Não acusa a chefe da triagem de manobra (1).
:::

**Um degrau acima.** Uma principal repara em quem fica com a primeira barra depois de cada mudança de corte; se for sempre alguém fora da sala, há um problema com a lista. Uma diretora se lembra de como recebeu a última. Ela perguntou à maior barra "por que vocês não dão conta?", e ensinou todos os gestores a chegar com uma faca.

## A primeira barra encolheu, e as outras "cresceram"
O motor foi consertado. No trimestre seguinte, ele custa 0, e o resto fica igual: pneu 20, porta 18, painel 5. Total, 43. O gráfico novo mostra a porta com 42% das horas. No anterior, ela tinha 17%.

A manchete errada se escreve sozinha: "problemas de porta mais que dobram". A porta custou as mesmas 18 horas. O que diminuiu foi o total. Porcentagem é uma fração, e o denominador mudou.

Por isso, ao comparar dois períodos, use **horas**, lado a lado, na mesma escala, e mantenha a ordem das causas do primeiro gráfico. Reordenar o segundo faz o leitor comparar posições, e a posição é a informação mais fraca da figura. A porcentagem serve dentro de um período. Entre períodos, ela engana.

Existe um fim natural para o método. Depois de alguns consertos, as barras ficam parecidas. O gráfico achatado parece um fracasso e é um sinal de êxito: as causas grandes acabaram. A partir dali, atacar uma causa por vez rende pouco, e a pergunta muda para o que todas têm em comum, como a idade da frota ou o tempo de treinamento.

## A campeã de ontem pode não ser a de amanhã
Priorizar pelo passado supõe que ele se repete. Às vezes repete, às vezes não.

A revisão de Joost Wammes e colegas sobre pacientes de alto custo reúne 55 estudos. Os 10% de cima concentravam 68% do gasto em um ano. No ano seguinte, só de 24% a 48% das pessoas continuavam no grupo [@wammes2018]. Um programa que escolha os mais caros deste ano vai acompanhar muita gente cujo gasto cairia sozinho. O gasto evitável foi estimado em, no máximo, 10%. É a diferença entre peso e parte removível, medida em um sistema de saúde inteiro. Essa queda automática tem nome e é tratada em [aula:dmaic].

Em software, há um caso mais surpreendente. Norman Fenton e Niclas Ohlsson estudaram duas versões de um grande sistema comercial. Poucos módulos concentravam a maior parte dos defeitos encontrados nos testes. Poucos concentravam a maior parte dos defeitos em uso. E não eram os mesmos. Os módulos com mais defeitos antes da entrega estavam entre os que menos davam problema depois, e o contrário também [@fenton2000].

Uma explicação possível é que os mais testados tiveram os defeitos retirados. Seja qual for a razão, o gestor que ordena por defeito achado em teste e manda reforçar o topo está protegendo quem já foi protegido. A replicação de Tihana Galinac Grbac e colegas, anos depois, em outro sistema, confirmou a concentração e avisou que ainda não há um bom modo de prever onde ela vai cair [@grbac2013].

## Resolver os pequenos evita os grandes?
Existe uma tradição que discorda desta aula, e ela merece uma audiência. Nos anos 1930, Herbert Heinrich propôs que acidentes graves são precedidos por muitos leves, em proporção mais ou menos estável, e que as causas são parecidas. A imagem é uma pirâmide. Se estiver certa, atacar o frequente é um modo de prevenir o grave, e Jair tem um argumento melhor do que pensava.

Dois estudos grandes testaram partes disso. Patrick Yorio e Susan Moore usaram dados de mais de 25 mil minas dos Estados Unidos ao longo de 13 anos. Mais incidentes leves em uma mina estavam ligados a maior chance de uma morte ali nos anos seguintes, e a forma de triângulo aparecia, dependendo de como se definia a gravidade [@yorio2018]. Pablo Marshall e colegas examinaram mais de 50 mil empresas no Chile durante 28 meses. A proporção fixa foi rejeitada pela estatística, com uma diferença tão pequena que, na prática, a pirâmide serve [@marshall2018]. Os autores lembram que a queda dos acidentes leves nem sempre foi seguida por queda igual dos graves.

O que fica: o frequente é um bom **sinal** do estado geral de um lugar. Isso é diferente de ser a **causa** do grave. Reduzir cortes nos dedos não impede uma explosão, se a explosão tem outro mecanismo. Para a garagem, a pergunta é concreta. Uma porta que falha e um motor que falha têm algo em comum, como manutenção adiada ou peça ruim? Se tiverem, tratar o comum resolve os dois. Se não tiverem, a porta é só porta.

## Números multiplicados que não são números
Quando faltam medidas, muita gente dá notas de 1 a 10 para gravidade, frequência e dificuldade de detectar, multiplica as três e ordena o resultado. O método é comum na indústria automotiva e tem nome: número de prioridade de risco.

John Bowles mostrou por que isso é falho. As notas são **ordens**: 8 é mais grave que 4, e nada garante que seja o dobro. Multiplicar supõe que sim. A escala final, de 1 a 1.000, tem buracos enormes, porque muitos valores não podem sair de produtos de 1 a 10. Itens muito diferentes empatam. E uma mudança de um ponto em uma nota pode mexer pouco ou muito no resultado, conforme as outras duas [@bowles2003].

::: exemplo O mesmo 120
Uma falha com gravidade 10, frequência 3 e detecção 4 vale 120. Outra com gravidade 2, frequência 10 e detecção 6 vale 120. A primeira pode matar e é rara. A segunda incomoda todo dia. O gráfico de Pareto dessas notas as põe lado a lado, com barras da mesma altura.
:::

Louis Anthony Cox encontrou problemas do mesmo tipo nas matrizes de risco coloridas. Elas podem dar nota maior a um risco menor, e, quando frequência e gravidade andam em sentidos opostos, podem ser piores que sortear [@cox2008]. Esse sentido oposto é justamente o da garagem: o que acontece muito dura pouco. Nijs Jan Duijm, mais conciliador, aceita as matrizes com cuidados de construção e propõe, como alternativa, um diagrama com escalas contínuas [@duijm2015, p. 2-3]. A conversa completa está em [aula:matrizrisco].

A regra prática cabe em uma linha: se existe medida, use a medida. Horas são ruins de coletar e honestas. Notas são rápidas e inventam precisão.

## O slogan que se cita sem conferir
Barry Boehm e Victor Basili publicaram em 2001 uma lista de dez afirmações sobre defeitos de software. Três têm forma de Pareto. Cerca de 80% do retrabalho evitável vem de 20% dos defeitos. Cerca de 80% dos defeitos vêm de 20% dos módulos, com estudos entre 60% e 90%. E cerca de 90% do tempo parado vem de, no máximo, 10% dos defeitos; em nove produtos de uma grande empresa, 0,3% dos defeitos respondiam por perto de 90% da parada [@boehm2001, p. 135-136].

A terceira é a mais útil e a menos repetida. É a história do motor: quase todos os defeitos são portas, e um punhado é motor. Se a lista de trabalho de uma equipe é ordenada por quantidade de chamados, ela está otimizando a parte que não derruba o sistema.

A segunda virou slogan e perdeu a faixa. Quem diz "80% dos defeitos estão em 20% dos arquivos" costuma apagar o "entre 60 e 90" e a pergunta sobre o que é um defeito. Os cem sistemas de Walkinshaw e Minku mostram que a unidade decide [@walkinshaw2018]. A frase continua útil como hipótese para conferir no seu sistema. Como argumento para cortar testes dos outros 80% dos arquivos, ela é perigosa.

No comércio acontece algo parecido, e a razão se vê sem modelo nenhum. Observe clientes idênticos por uma semana: alguns compram, outros não, e a lista já parece concentrada. Observe por um ano, e a diferença quase some.

## O fim da lista também pode ser o negócio
Na venda de produtos, cortar os 80% de baixo já pareceu a decisão natural. Erik Brynjolfsson, Yu Jeffrey Hu e Duncan Simester compararam os canais de um mesmo varejista. Pela internet, as vendas eram menos concentradas que no catálogo, **mesmo** com os mesmos produtos e preços. No catálogo impresso, os 80% de produtos menos vendidos somavam 43% das vendas; na internet, 47% [@brynjolfsson2011, p. 13]. As ferramentas de busca e de recomendação estavam associadas a uma parte maior dos produtos de nicho [@brynjolfsson2011].

A concentração, portanto, não era uma propriedade dos produtos. Dependia de quanto custava achá-los. Mude o ambiente, e a curva muda. Quem tivesse eliminado os itens pouco vendidos com base no catálogo antigo teria cortado o que a busca faria crescer.

A lição vale fora do comércio. Um relatório que ninguém abre pode ser inútil, ou pode estar escondido em um menu. Antes de aposentar o fim da lista, pergunte se ele é pequeno por falta de valor ou por falta de caminho.

## Quando a lista vira meta
Suponha que a direção passe a cobrar a oficina pelas horas de motor. Em dois meses, elas caem. Olhe de perto. O ônibus volta à rua em duas horas, para outra vez no dia seguinte, e cada parada é curta. As horas de motor caíram, e as pessoas continuam no ponto.

Ninguém trapaceou. A oficina respondeu ao que foi medido. Um gráfico usado para **entender** sobrevive a essa pressão melhor que um gráfico usado para **cobrar**, porque no segundo caso todo mundo tem um motivo para escolher a categoria, a hora de início e o que conta como parada.

Três regras seguram boa parte do problema. A parada do mesmo ônibus, pela mesma causa, em até 48 horas, é a mesma parada. A hora de início é a do aviso de quem dirige, e não a da entrada na oficina. E a medida de quem espera, como viagens não feitas, fica ao lado, coletada por outra área. As regras são sugestão da aula, e a terceira é a que mais protege: é difícil melhorar um número sem melhorar o outro.

## Os "triviais" têm nome
Volte ao fim da reunião. Jair perguntou se continuaria trocando porta por mais três meses, e a resposta foi sim. Essa é a parte do método que os manuais pulam. Toda prioridade cria uma despriorização, e ela cai sobre alguém.

A palavra pesa. Em muitas empresas, o que ficou abaixo da linha dos 80% passa a ser chamado de ruído. O trabalho de quem cuida daquilo também. A pessoa que mantém sessenta portas funcionando faz a frota rodar enquanto a verba vai para o motor. Se ela parar, a porta vira a primeira barra em uma semana.

Há um segundo efeito, mais lento. A causa que nunca chega ao topo nunca é consertada. Pequena a cada trimestre, ela pode ser a maior soma em cinco anos. Dezoito horas por trimestre são 360 em cinco anos, e mais de mil trocas de porta nas mãos da mesma equipe.

Três compromissos baratos reduzem o dano. São propostas da aula.

- **Data de revisão escrita**, como Jair pediu. Sem data, "depois" quer dizer nunca.
- **Uma parte pequena da verba**, por exemplo um décimo, para o que a oficina escolher. Ela conhece consertos de duas horas que nenhum gráfico mostra.
- **Um contador de anos.** Se uma causa está há oito trimestres na lista sem ação, ela sobe para decisão, seja qual for o tamanho da barra.

::: debate Vale a pena ordenar, ou é melhor consertar tudo aos poucos?
**A favor de concentrar.** Verba espalhada não termina nada. Um conserto inteiro no motor devolve mais ônibus que quatro consertos pela metade.

**A favor de espalhar.** O que é barato e certo deveria ser feito já, em qualquer posição da lista. A conta da verba mostrou três consertos pequenos vencendo o grande. E muitas melhorias pequenas ensinam a equipe a melhorar.

**Onde cada um tem razão.** Concentre quando o conserto só funciona inteiro e quando a mesma pessoa teria de tocar tudo. Espalhe quando os consertos são independentes, baratos e de gente diferente. O gráfico não resolve essa escolha, porque não conhece o preço nem a agenda de ninguém.
:::

# agora
## Exercícios, da folha à verba
::: exercicio 1. Refaça a ordem
Uma biblioteca anotou reclamações de um semestre: barulho, 80 casos, 5 minutos cada; computador lento, 30 casos, 40 minutos; livro não encontrado, 15 casos, 60 minutos; banheiro interditado, 2 casos, 3 dias cada. Ordene por vezes e por tempo. Que caso não deveria estar na lista?
:::

::: solucao
**Por vezes:** barulho, computador, livro, banheiro. **Por tempo, em minutos:** computador, $30 \times 40 = 1.200$; livro, $15 \times 60 = 900$; barulho, $80 \times 5 = 400$. O banheiro soma 6 dias; com 10 horas de funcionamento por dia, são 3.600 minutos, e ele salta para primeiro.

Ele também muda de natureza. As outras três medem o tempo de uma pessoa. O banheiro fechado atinge todo mundo que está no prédio, e pode expulsar quem tem uma condição de saúde, uma criança pequena ou um turno inteiro de estudo pela frente. É candidato a sair da fila. Se ficar, o peso certo é pessoas vezes tempo.
:::

::: exercicio 2. Monte a campeã que quiser
Paradas de um sistema, em horas: banco de dados 24, rede 20, certificado vencido 9, disco cheio 9, erro de publicação 18. (a) Junte categorias para que "falta de rotina" seja a primeira. (b) Divida para que a rede seja a primeira. (c) Qual das versões você defenderia?
:::

::: solucao
**(a)** Certificado vencido e disco cheio são tarefas de rotina esquecidas: 18. Some erro de publicação, dizendo que também faltou uma lista de conferência: 36. "Falta de rotina" vence. **(b)** Banco de dados pode ser "consulta lenta", 13, e "falta de espaço", 11. A rede fica em primeiro com 20. **(c)** Use o critério do conserto. Certificado e disco se resolvem com o mesmo alarme: juntar é justo, 18. Erro de publicação pede outra coisa e fica separado, 18. Banco de dados só se divide se os dois casos tiverem consertos diferentes. A resposta depende de abrir os casos, e não de preferir uma versão. Repare que nenhuma alteração foi mentira.
:::

::: exercicio 3. Que concentração é essa?
Em uma lei de potência com $a = 1{,}5$, que parte do efeito cabe aos 10% de cima? E aos 1%? Compare com os 68% e os 24% da revisão de gastos em saúde.
:::

::: solucao
O expoente é $(1{,}5 - 1)/1{,}5 = 1/3$. Então $W(0{,}1) = 0{,}1^{1/3} \approx 46\%$ e $W(0{,}01) = 0{,}01^{1/3} \approx 22\%$. Os dados de saúde têm 68% nos 10% e 24% no 1%. O topo se parece com o modelo, e o meio é muito mais concentrado. Para acertar 68% nos 10%, seria preciso expoente $\log_{10}(1/0{,}68) \approx 0{,}167$, e o 1% de cima teria então 46%, quase o dobro do observado. Um único número não descreve a distribuição. Conclusão: use o modelo para entender a ideia, e o dado para decidir.
:::

::: exercicio 4. O ponto de virada
Duas causas. Alfa: 40% dos casos, 20% do custo. Beta: 15% dos casos, 50% do custo. Com peso $w$ para casos e $1-w$ para custo, quando Alfa vence? O que você diria a quem propõe $w = 0{,}5$?
:::

::: solucao
Alfa vence se $0{,}40w + 0{,}20(1-w) > 0{,}15w + 0{,}50(1-w)$, ou seja, $0{,}25w > 0{,}30(1-w)$, e $w > 0{,}30/0{,}55 \approx 0{,}545$. Com 0,5, Beta vence, por 0,325 a 0,30. A margem é pequena. Diria duas coisas. O peso meio a meio parece neutro e é uma escolha: afirma que um ponto de participação nos casos vale o mesmo que um ponto no custo. E a decisão muda com $w = 0{,}55$; se ninguém sabe defender 0,50 contra 0,55, a nota não decide. Volte às duas listas e discuta a consequência.
:::

::: exercicio 5. Prove ou derrube
"Se a causa A está à frente da B em dois trimestres separados, em horas por parada, então está à frente quando se juntam os dois." Verdadeiro ou falso?
:::

::: solucao
Falso. Contraexemplo. Primeiro trimestre: A tem 2 paradas de 10 horas em média, e B, 20 paradas de 9. Segundo: A tem 20 paradas de 2 horas, e B, 2 paradas de 1. A vence nos dois, 10 contra 9 e 2 contra 1. Juntando: A tem $(20 + 40)/22 \approx 2{,}7$ horas por parada, e B, $(180 + 2)/22 \approx 8{,}3$. B passa à frente. A média conjunta depende de quantas paradas cada trimestre teve.

Para **somas** de horas, a afirmação é verdadeira: se $A_1 > B_1$ e $A_2 > B_2$, então $A_1 + A_2 > B_1 + B_2$. É mais um motivo para ordenar por total e guardar as médias para o diagnóstico.
:::

## Um caso de qualificação: a lista do Banco Alameda
::: exercicio 6. Onde pôr a única equipe
O Banco Alameda é fictício, e os números também. Há uma equipe livre por um trimestre para reduzir incidentes. A área de suporte trouxe este quadro do semestre.

| Causa | Incidentes | Horas paradas | Clientes afetados por incidente |
|---|---|---|---|
| Senha e acesso | 420 | 210 | 1 |
| Lentidão no aplicativo | 90 | 180 | 4.000 |
| Falha no Pix | 6 | 9 | 250.000 |
| Relatório interno atrasado | 60 | 300 | 15 |
| Leitor de tela não funciona | 11 | não medido | não medido |

Outros fatos:

- O suporte defende começar por senha: "são 72% dos chamados".
- Um dos seis incidentes do Pix durou 6 das 9 horas.
- "Lentidão" reúne duas telas e três versões do aplicativo.
- O sistema de chamados exige a senha para abrir um chamado.
- As 11 queixas sobre o leitor de tela, usado por pessoas cegas, chegaram por carta e pela ouvidoria.
- Reduzir pela metade os casos de senha custa duas semanas. Os outros consertos não têm estimativa.

Escreva uma página para a diretoria: a ordem que você propõe, o que sai da fila, o que não se sabe e como a equipe usa as doze semanas.
:::

::: solucao Uma proposta defensável, comentada
**A ordem depende do peso, e o peso certo é gente vezes tempo.** Supondo que a duração média valha para cada incidente: senha, 210 pessoas-hora. Relatório, $300 \times 15 = 4.500$. Lentidão, $180 \times 4.000 = 720.000$. Pix, $9 \times 250.000 = 2.250.000$. A lista se inverte: o que tem 72% dos chamados passa a último entre os medidos. O cálculo é grosseiro, porque lentidão não é parada completa. Se ela incomodar um décimo do que uma parada incomoda, o Pix lidera por ainda mais.

**A ressalva sobre o Pix.** Um incidente concentra 6 das 9 horas. Tirando-o, restam 750 mil pessoas-hora, e o Pix empata com a lentidão. A liderança é provável, e não certa. Seis casos são poucos: leia os seis, em vez de contá-los.

**O que sai da fila.** O leitor de tela. Sem ele, pessoas cegas não usam o banco. A Lei Brasileira de Inclusão trata de acessibilidade também em serviços digitais, e o jurídico deve dizer o que se aplica e com que prazo. O número 11 não mede o problema: as queixas chegaram por carta porque o canal comum não funcionava para quem se queixava.

**O que não se sabe.** Quem não consegue entrar não abre chamado de senha, porque o sistema exige senha. Os 420 podem ser poucos. "Lentidão" pode ser uma tela só. Faltam o preço e a chance de quase todos os consertos.

**As doze semanas.** Semanas 1 e 2: o conserto da senha, barato e certo, que devolve tempo ao suporte. Em paralelo, uma pessoa lê os seis casos do Pix e outra testa o aplicativo com quem usa leitor de tela, pagando por esse trabalho. Semana 3: decisão com esses achados. Semanas 4 a 12: Pix ou a tela mais lenta, conforme o que se encontrou. **Preço:** o relatório interno segue atrasando, e a área dele precisa ouvir isso agora, com data de revisão. **O que mudaria a ordem:** uma exigência do regulador, ou a descoberta de que os seis casos do Pix vieram de fora do banco.

**Outra resposta se sustenta:** as doze semanas no Pix, sem a senha, se a equipe perder muito ao trocar de assunto. O que não se sustenta é abrir com "72% dos chamados" e parar ali.
:::

| Critério | Fraco | Bom | Excelente |
|---|---|---|---|
| Peso | Usa a contagem | Calcula pessoas-hora | Declara a suposição e testa a ordem |
| Dado | Aceita o quadro | Nota o caso de 6 horas | Mostra quem não consegue aparecer na base |
| Direitos | Leitor de tela em último | Tira da fila | Explica por que 11 não mede e envolve quem usa |
| Decisão | "Começar pelo maior" | Combina barato e grave | Dá preço, data e o que mudaria a ordem |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Com que frequência a primeira causa de um Pareto publicado continua em primeiro quando se troca a contagem pela consequência?

**Método.** Revisão de dissertações e artigos brasileiros que tragam, na mesma tabela, quantidade e tempo ou custo por causa. A base nacional de teses devolveu 90 resultados para "diagrama de Pareto" em nossa busca de 28 de dezembro de 2026. Defina antes os critérios de inclusão e o que é empate.

**Dado.** Para cada tabela: número de categorias, total de casos, a ordem nas duas medidas e o peso do maior caso, quando houver. Duas pessoas extraem em separado.

**Análise.** Proporção de trocas no primeiro lugar, com intervalo. Relacione com a razão entre a maior e a menor consequência média. A previsão desta aula é que as trocas cresçam com essa razão.

**Ameaças à validade.** Quem publica as duas medidas pode já desconfiar da contagem. Trabalhos acadêmicos mostram casos que deram certo. E custo estimado pela própria empresa carrega o interesse de quem estimou.

**Ética.** Os trabalhos são públicos. Critique tabelas, e não pessoas, e avise as autorias se achar um erro que mude a conclusão.

# lembrar
## O que está em disputa hoje
**A concentração é uma lei ou um hábito de olhar?** Juran dizia ter reconhecido um padrão universal [@juran1974, p. 2]. Os estudos em software encontram concentração de novo e de novo [@grbac2013]. Ramanan e colegas mostram um caso desigual que não obedece à proporção [@ramanan2020], e Clauset e colegas descartam a lei de potência onde ela parecia mais segura [@clauset2009]. As posições se acomodam assim: desigualdade é comum, a proporção de 80 por 20 não é, e a forma matemática exata precisa de teste.

**Dá para agir sobre o topo?** Saber que poucos módulos concentram defeitos só ajuda se eles puderem ser apontados **antes**. Fenton e Ohlsson, Grbac e colegas, e Walkinshaw e Minku chegam por caminhos diferentes ao mesmo aviso: as medidas simples não apontam bem [@fenton2000; @grbac2013; @walkinshaw2018]. Boehm e Basili são mais otimistas e listam fatores que costumam ajudar em cada contexto [@boehm2001, p. 136].

**Somar consequências diferentes é técnica ou política?** Quem trabalha com risco discute há anos se vale a pena manter as notas e as cores, com ajustes [@duijm2015], ou se elas podem piorar a decisão [@cox2008]. A aula fica do lado de mostrar as duas listas e discutir a troca em voz alta. Isso custa uma reunião mais longa. A nota única a encurta e transfere a escolha para quem fez a planilha.

## Três perguntas abertas e como investigar cada uma
::: aberto O que falta na base muda a ordem?
**Por que está aberta:** sabe-se que a omissão é grande [@ramirez2018], e um estudo em curso pergunta como ela se distribui entre grupos de pacientes [@goldman2025].
**Método:** comparar, no mesmo lugar e período, a lista feita com notificações e a lista feita por observação direta de uma amostra de turnos.
**Dado:** as mesmas categorias nos dois métodos, com a taxa de omissão de cada uma.
**Ameaça:** ser observado muda o comportamento, e a observação cara cobre poucos dias.
**O que mudaria a conclusão:** se a omissão for parecida em todas as categorias, a ordem das notificações serve, mesmo com os totais errados.
:::

::: aberto As pessoas decidem melhor com a incerteza no gráfico?
**Por que está aberta:** o artigo de Wilkinson propõe revisões no desenho para melhorar o diagnóstico [@wilkinson2006]. Não encontramos, nesta busca, um experimento que compare as decisões tomadas com cada versão.
**Método:** experimento com sorteio. Metade recebe o gráfico comum, e metade recebe o gráfico com a firmeza da liderança escrita ao lado.
**Dado:** a escolha feita, a confiança declarada e o arrependimento depois de ver o trimestre seguinte simulado.
**Ameaça:** quem participa sem verba em jogo pode arriscar mais.
**O que mudaria a conclusão:** se as escolhas forem iguais, a frase "88 em 100" serve à honestidade, e não à decisão.
:::

::: aberto O que acontece com as causas que nunca chegam ao topo?
**Por que está aberta:** os estudos lidos aqui olham para o começo da lista. Não encontramos, nesta busca, um que acompanhe o fim dela por anos.
**Método:** acompanhar listas trimestrais de uma organização por cinco anos.
**Dado:** custo somado de cada causa, quantos trimestres esperou e quem cuidou dela.
**Ameaça:** as categorias mudam de nome no caminho; será preciso uma tabela de correspondência.
**O que mudaria a conclusão:** se o custo somado das pequenas for menor que o de uma única grande, esperar foi a escolha certa.
:::

## Leve isto para a segunda-feira
Diante de um gráfico de Pareto, seu ou de outra pessoa, faça oito perguntas:

1. O que é um caso, e um caso pode aparecer duas vezes?
2. Quem definiu as categorias, e foi antes de ver os totais?
3. A altura da barra é a consequência para quem?
4. Quanto da primeira barra vem de um único caso?
5. O que não está aqui porque ninguém anotou?
6. O que saiu da fila, e quem responde por isso?
7. Quanto dessa barra pode ser retirado, a que preço, com que chance?
8. Quem vai continuar com o trabalho das barras pequenas, e até quando?

**Quando não usar.** Com menos de umas vinte ocorrências, leia cada caso. Quando as categorias se misturam, arrume a folha antes de desenhar. Quando a decisão é sobre risco raro e grave, o passado curto não ensina. E quando a verba já tem dono, não peça um gráfico para confirmá-la: alguém na sala trocou sessenta portas neste trimestre e vai saber.
