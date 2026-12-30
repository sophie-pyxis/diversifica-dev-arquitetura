# ideia
## O que Cunningham disse, e o que fizeram com a frase
A metáfora nasceu em um relato de duas páginas, de 1992, sobre um programa de carteiras de investimento. Ward Cunningham defendia escrever cedo, com o entendimento que se tem, e **reescrever logo** quando o entendimento melhora. Entregar a primeira versão é como contrair uma dívida. Um pouco dela acelera, desde que seja paga depressa. O perigo é não pagar: cada minuto gasto com código que ainda não está certo conta como juros [@cunningham1992].

Repare no que não está ali. Ele não fala de código malfeito por pressa. Fala de código que estava bom para o que se sabia. A dívida é a distância entre o programa e o que a equipe *passou a entender*.

O uso cresceu para muito além disso. Martin Fowler propôs separar em dois eixos: a dívida pode ter sido assumida de propósito ou sem querer, e pode ter sido prudente ou imprudente. O canto mais interessante é o prudente e sem querer, o da boa equipe que termina o projeto e só então percebe qual teria sido o desenho certo [@fowler2009]. É o caso original de Cunningham.

::: definicao Dívida técnica (Dagstuhl, 2016)
Em 2016, um seminário reuniu pesquisa e indústria e chegou a uma definição de trabalho. Dívida técnica é um conjunto de construções de desenho ou de implementação que convêm no curto prazo e criam um contexto técnico capaz de tornar mudanças futuras mais caras ou impossíveis. Ela é uma obrigação, real ou *contingente*, e seu efeito se limita a qualidades internas do sistema, em especial a facilidade de manter e de evoluir [@avgeriou2016, p. 112].
:::

Três palavras fazem trabalho pesado nessa frase. **Contingente**: talvez nunca seja cobrada. **Internas**: um botão que falta não é dívida, mesmo que doa. **Construções**: a dívida mora em algo que se pode apontar.

## Um principal, dois tipos de juros
O mesmo seminário separou partes que a conversa do dia a dia mistura [@avgeriou2016, p. 113].

| Parte | O que é | Na goteira |
|---|---|---|
| principal inicial | o que se poupou ao tomar o atalho | o telhado barato |
| principal atual | o que custa consertar hoje | a obra de hoje |
| juros recorrentes | o extra que se paga a cada mudança | o balde |
| juros que se acumulam | o custo de construir mais coisas em cima do que não está certo | a mancha que se espalha |

As duas primeiras linhas quase nunca são iguais. O atalho que poupou três dias pode custar trinta para desfazer, porque muita coisa passou a depender dele. As duas últimas pedem contas diferentes. O programa da aula trata os juros como recorrentes e constantes: 8 por mês, todo mês. A parte "Veja rodar" mostra o que muda quando eles crescem.

## Onde a metáfora engana quem entende de finanças
Klaus Schmid dedicou um artigo aos limites da metáfora e ao risco de esticá-la demais [@schmid2013]. Três diferenças mudam decisões.

**Os juros não correm com o tempo.** Fowler aponta que eles só são cobrados quando alguém mexe naquela parte. Um código horrível em que ninguém toca custa zero [@fowler2019]. Por isso a primeira pergunta sobre uma dívida é quantas vezes por mês se passa por ali.

**Ninguém assinou o contrato.** Um banco diz a taxa antes. Aqui, principal e juros são estimativas, feitas muitas vezes por quem quer consertar.

**Dá para não pagar nunca.** Se o sistema for desligado, a dívida some com ele. Um credor financeiro não aceita essa saída. É ela que torna a vida restante do sistema o número mais importante da conta.

## Vizinhas que não são a mesma coisa
**Cheiro de código** é um sinal visível no texto do programa, assunto de [aula:cheiro]. Pode indicar uma dívida ou não custar nada.

**Defeito** é um comportamento errado. Tem quem reclame dele.

**Dívida própria do aprendizado de máquina** tem formas que o código comum não tem, como o dado que muda sem aviso. Está em [aula:dividaml].

**Exceção registrada a uma regra** é o que se escreve quando a decisão é "aceitar". A aula seguinte, [aula:dividaregistro], cuida de como escrever isso para que alguém volte.

# imagine
A goteira acerta em separar o conserto, que se faz uma vez, do balde, que se esvazia sempre. Acerta também em perguntar quanto tempo a associação vai ficar na sede.

Ela esconde quem paga. Quem adiou o telhado foi a diretoria. Quem esvazia o balde é a pessoa da limpeza. Em software é parecido: a decisão de adiar é tomada em uma reunião, e os juros aparecem no dia de outra equipe, às vezes anos depois. Uma conta que não diz *de quem* é o tempo convence pouco.

Ela também sugere que toda goteira se vê. Boa parte da dívida aparece como lentidão, e lentidão tem muitas causas. Ninguém olha para uma tarefa de seis dias e enxerga que seriam quatro.

# preveja
## A dívida mais feia raramente é a mais cara
Muita gente aponta primeiro o relatório antigo, porque ele é o pior código. A conta manda pagar o cadastro. O erro tem uma causa simples de nomear: o principal é *visível*, está no arquivo aberto, e os juros são o produto de dois números que não estão ali.

$$ \text{juros por mês} = (\text{mudanças por mês}) \times (\text{extra em cada mudança}) $$

O relatório pode cobrar dois dias a mais por mudança. Com uma mudança a cada dois meses, isso dá um dia por mês. O cadastro cobra um dia a mais, oito vezes por mês. Um código duas vezes pior cobra oito vezes menos.

A vantagem dessa separação é que o primeiro fator se mede. O histórico do projeto diz quantas vezes cada arquivo mudou no último ano. O segundo continua sendo estimativa.

## Pessoas valorizam pouco o que se ganha longe
Suponha que uma semana de trabalho agora vá poupar dias no futuro. Quantos dias ela precisa poupar para valer a pena? Se só a conta importasse, a resposta não mudaria com a distância do ganho. Christoph Becker e colegas perguntaram isso a 33 pessoas de duas empresas gregas, com prazos de 1 a 10 anos. Quase todas exigiram economia maior para prazos maiores [@becker2019, p. 6]. Houve grande variação: uma pessoa pediu, para dois anos, trinta vezes o esforço investido [@becker2019, p. 7]. Três não descontaram nada.

O estudo é pequeno e usa um caso imaginado. Ele não diz se descontar é um erro. Um projeto de dez anos pode mesmo ser cancelado antes, e exigir mais dele é prudência. O que ele mostra é que **duas pessoas razoáveis, com os mesmos dias na mesa, chegam a decisões opostas** porque discordam sobre o futuro, e não sobre o código. Escrever a vida suposta do sistema, como o programa da aula obriga, traz essa discordância para a mesa.

## Os motivos de não pagar quase nunca são técnicos
A tese de Sávio Freire, na UFBA, reuniu respostas de 653 profissionais de seis países, entre eles o Brasil. Cerca de 60% disseram que a dívida que tinham em mente não foi paga. Entre as 261 pessoas que explicaram por quê, os motivos mais citados foram foco em metas de curto prazo (26%), falta de interesse da organização (18%), falta de tempo (16%) e custo (13%). A complexidade da própria dívida ficou em 5% [@freire2023, p. 93-94].

São opiniões de quem respondeu, sobre um caso escolhido por elas. Ainda assim, a lista tem uma lição para quem vai pedir tempo: a discussão que decide é sobre prazo e interesse. Levar um argumento sobre elegância do código responde a uma pergunta que ninguém fez.

## Quando a dívida tem autora, e ela está na sala
Prazo e interesse decidem mais do que a complexidade. Há mais uma coisa na mesa, que nenhuma das respostas da pesquisa nomeia: a dívida foi feita por alguém. A cena é composta e fictícia, com números inventados.

Uma empresa de manutenção de câmaras frias contratou Murilo para liderar a tecnologia. Na quinta semana, ele apresenta uma lista de onze dívidas. A primeira diz: "Despacho de técnicos: gambiarra absurda, feita sem pensar". Conserto de 30 dias, juros de 5 dias por mês. A conta é boa: empata em seis meses.

Rosângela escreveu o despacho. Está sentada a duas cadeiras dele. Ninguém olha para ela, e por isso todo mundo percebe.

### Os 19 dias que não estão na lista
Em 2020, uma concorrente fechou, e 1.200 câmaras passaram para a empresa em uma noite. Os chamados eram distribuídos por telefone. Rosângela fez o despacho em 19 dias, com três atalhos, e mandou um e-mail dizendo quais eram. Pediu duas vezes para voltar a eles. As duas respostas foram "depois do trimestre". Hoje são 4.700 câmaras.

É o caso de Cunningham que abre esta aula, com um agravante: ela **sabia** quais eram os atalhos e avisou. Faltou quem pagasse.

Murilo não leu o e-mail, porque ninguém contou que existia. Ele foi contratado para acelerar entregas e tem um trimestre para mostrar resultado. Já aprendeu, em outros lugares, que texto morno não ganha verba.

Rosângela também não está limpa na história. Desde março, a tabela fixa de técnicos, um dos três atalhos, manda chamados para uma pessoa que saiu. Ela corrige à mão toda segunda e não contou a ninguém. Depois daquele slide, conta menos ainda.

### O adjetivo funciona, e esse é o problema
Nathan Cassee e colegas mostraram a 59 pessoas que desenvolvem software descrições de dívidas técnicas, com e sem linguagem negativa. Entre quem concorda em ler negatividade como sinal de prioridade, o tom negativo tornou quase duas vezes mais provável a nota de urgência subir do que cair. Entre quem discorda, o efeito ficou perto de nenhum. E 67% disseram ser inaceitável escrever assim para ganhar prioridade [@cassee2025, p. 18 a 22]. São quatro descrições, em um experimento, com muita incerteza nas estimativas. O estudo avalia o tom sobre o **código**, e não sobre quem o fez.

Murilo tem, então, um pouco de razão sobre a verba. O que ele não contabilizou é o preço. Quem fez o próximo atalho vai escondê-lo, e uma lista de dívidas depende de quem as conhece.

| O que fazer com a linha | Ganha | Perde |
|---|---|---|
| Deixar como está | atenção rápida de quem decide | as informações de quem sabe |
| Tirar da lista, para poupar Rosângela | paz por uma semana | 5 dias por mês, e a verdade |
| Reescrever com data, contexto e número | uma conta que se sustenta, e o e-mail volta à mesa | tempo, e a imagem de quem chega vendo tudo |

Murilo procura Rosângela a sós e pergunta: "o que você sabia em 2020 que eu não sei?". Ela mostra o e-mail. No dia seguinte, mostra a tabela. Os juros sobem para 6 dias, porque a correção de segunda não estava na conta.

A linha nova: "Despacho. Feito em 19 dias, em 2020, para receber 1.200 câmaras. Três atalhos declarados na época. Com 4.700, custam 6 dias por mês. Conserto: 30 dias". Na reunião seguinte, ele diz que a frase anterior era dele e estava errada.

Falta decidir quem conserta. Murilo quer Rosângela, que conhece tudo. Ela não quer: seria mais um ano como a dona do despacho. Acertam que outra pessoa conserta e ela responde perguntas, quatro horas por semana. O conserto passa de 30 para 38 dias. É o preço de o conhecimento deixar de morar em uma cabeça só.

::: exercicio Reescreva a linha
Na lista está escrito: "Relatório de peças: um horror, ninguém sabe quem deixou isso passar". Você sabe que ele foi feito em 2022, em oito dias, para uma fiscalização, e que hoje custa 2 dias por mês. Reescreva a linha em até quatro frases e diga o que perguntaria antes.
:::
::: solucao
Uma versão: "Relatório de peças. Feito em 2022, em oito dias, para atender a uma fiscalização, que foi atendida. Hoje custa cerca de 2 dias por mês, porque cada peça nova exige mexer em três lugares. Conserto: a estimar com quem mantém". Antes, eu perguntaria a quem fez: "que atalhos vocês escolheram, e algum deles ainda protege alguma coisa?".

**Correção, de 0 a 5.** Diz o que o atalho comprou (1). Traz o custo de hoje com uma causa que se pode conferir (1). Não inventa o que não sabe, como o principal (1). Não julga pessoa nem usa adjetivo no lugar de número (1). Pergunta a quem fez antes de publicar (1). A causa "três lugares" é exemplo: se você não a verificou, escreva "causa a confirmar".
:::

**Um degrau acima.** Uma principal acrescenta à lista de dívidas uma coluna: "o que isto comprou, e quem aceitou". Uma diretora lê essa coluna e acha a própria assinatura. Foi ela quem disse "depois do trimestre", duas vezes. Uma dívida sem o nome de quem a autorizou parece sempre culpa de quem digitou.

# rodar
## Quando os juros crescem, a pergunta muda de "se" para "de quanto em quanto tempo"
A conta da aula supõe juros constantes. Eles podem crescer, porque código novo copia e contorna o que encontra. William Levén e colegas testaram isso em um experimento com 29 pessoas, que estenderam sistemas com muita ou pouca dívida. No sistema com muita dívida, a chance de duplicar uma lógica que já existia foi estimada em 102% maior, para alguém com dez anos de experiência, e a ferramenta de análise achou 117% mais problemas no que foi escrito [@leven2024, p. 22-23]. As pessoas estavam, em parte, cientes disso [@leven2024, p. 26].

Suponha, então, que os juros mensais comecem em zero depois de uma limpeza e cresçam $g$ dias a cada mês. Uma limpeza custa $P$. De quanto em quanto tempo limpar?

::: teorema O intervalo que custa menos
Limpando a cada $T$ meses, com tempo contínuo, o custo médio por mês é
$$ C(T) = \frac{P}{T} + \frac{g\,T}{2} $$
e o mínimo está em $T^* = \sqrt{2P/g}$, com custo $C(T^*) = \sqrt{2Pg}$.
:::

::: demonstracao
Em um ciclo de $T$ meses, os juros no instante $t$ são $g\,t$, e a soma deles é $g\,T^2/2$. Somando a limpeza e dividindo por $T$, sai $C(T)$. Pela desigualdade entre média aritmética e geométrica,
$$ \frac{P}{T} + \frac{gT}{2} \;\ge\; 2\sqrt{\frac{P}{T}\cdot\frac{gT}{2}} = \sqrt{2Pg} $$
com igualdade quando $P/T = gT/2$, ou seja, $T = \sqrt{2P/g}$.
:::

No ponto ótimo, os dois pedaços são iguais: gasta-se com limpeza o mesmo que com juros. Isso dá uma regra que cabe em uma reunião. Se em um ano a equipe gastou muito mais dias com atrito do que com melhoria, está limpando pouco. Se for o contrário, está limpando demais.

```python rodar
from math import sqrt


def custo_por_mes(intervalo, conserto, piora):
    juros = sum(piora * mes for mes in range(1, intervalo + 1))
    return (conserto + juros) / intervalo


conserto = 12
print("piora/mês  melhor intervalo  conta  custo/mês  limpar só aos 24")
for piora in [0.1, 0.5, 2.0]:
    melhor = min(range(1, 61), key=lambda t: custo_por_mes(t, conserto, piora))
    conta = sqrt(2 * conserto / piora)
    custo = custo_por_mes(melhor, conserto, piora)
    tarde = custo_por_mes(24, conserto, piora)
    print(f"{piora:9} {melhor:11} meses {conta:6.1f} {custo:10.2f} {tarde:14.2f}")
```

O programa conta em meses inteiros, e por isso o melhor intervalo sai perto da fórmula, e não igual. A última coluna mostra o preço de esperar dois anos. Com piora lenta, quase nada: 1,75 contra 1,60. Com piora rápida, o triplo. **A pressa de limpar depende da velocidade da piora, e não do tamanho da bagunça.**

```svg alt="Dois gráficos em dente de serra ao longo de 24 meses: em cima, limpezas a cada 7 meses mantêm os juros baixos; embaixo, sem limpeza até o mês 24, os juros sobem sem parar" legenda="A altura são os juros do mês, e a área colorida é o que se pagou. Compare a área de cima com a de baixo e conte os pontos: cada um custa uma limpeza."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M46 110H380M46 222H380" stroke="#94a3b8" stroke-width="2"/><polygon points="46,110 141,88 141,110 236,88 236,110 332,88 332,110 372,100 372,110 46,110" fill="#1f3a5f" stroke="none"/><polyline points="46,110 141,88 141,110 236,88 236,110 332,88 332,110 372,100" fill="none" stroke="#6aaeff" stroke-width="3"/><polygon points="46,222 372,145 372,222 46,222" fill="#43262a" stroke="none"/><polyline points="46,222 372,145" fill="none" stroke="#fb8b8b" stroke-width="3"/><g fill="#facc15"><circle cx="141" cy="110" r="6"/><circle cx="236" cy="110" r="6"/><circle cx="332" cy="110" r="6"/><circle cx="372" cy="222" r="6"/></g><text x="46" y="28" font-size="15" fill="#6aaeff">a cada 7 meses: juros sempre baixos</text><text x="46" y="48" font-size="15" fill="#facc15">ponto = uma limpeza</text><text x="46" y="148" font-size="15" fill="#fb8b8b">a cada 24 meses: juros sobem muito</text><text x="46" y="246" font-size="15" fill="#94a3b8">0</text><text x="372" y="248" font-size="15" text-anchor="middle" fill="#94a3b8">24</text><text x="205" y="248" font-size="15" text-anchor="middle" fill="#94a3b8">meses</text></svg>
```

## Como a dívida é paga na vida real
Georgios Digkas e colegas seguiram, semana a semana, 57 projetos Java da Apache. Entre os problemas que chegaram a ser consertados, quase 20% saíram no primeiro mês e mais da metade no primeiro ano. O resto tem uma cauda que passa dos dez anos [@digkas2018, p. 10]. Na maioria dos projetos, porém, menos de 30% dos problemas foram consertados [@digkas2018, p. 11]. Quem lê só a primeira frase conclui que a dívida é paga depressa. Ela descreve os que foram pagos.

Os consertos grandes são outra espécie. James Ivers e colegas ouviram 107 profissionais sobre refatorações que tomam equipes inteiras. O esforço médio relatado passou de 1.500 dias de trabalho, e 71% já quiseram fazer uma e não puderam, quase sempre porque funcionalidades novas vieram na frente [@ivers2022, p. 5]. A média é puxada pelos maiores casos, que variam de dezenas a milhares de dias. A mensagem para o modelo é que $P$ não tem uma escala só. Os consertos do dia a dia cabem dentro das tarefas. Os outros disputam orçamento com produtos.

## Pagar aos poucos, onde se passa
Fowler sugere pagar o principal em parcelas: a cada mudança, gastar um pouco mais e deixar aquele trecho melhor. O argumento é bonito porque se organiza sozinho. As partes mais mexidas recebem mais cuidado, e são elas que cobram mais [@fowler2019].

A regra tem um limite, que o modelo ajuda a ver. Ela funciona quando o conserto se divide. Renomear, extrair uma função, cobrir com teste: cada pedaço já rende. Trocar o formato de um dado que vinte lugares leem não se divide assim. Metade dessa troca não reduz os juros pela metade; aumenta, porque agora há dois formatos. Para esse caso existe a aula anterior, [aula:paralela], que transforma um conserto indivisível em passos com fim marcado.

# linhas
## E se ninguém souber quanto tempo o sistema vai viver?
A linha `vida = 12` é a mais frágil do programa. Projetos morrem cedo e sobrevivem demais. Dá para decidir bem sem conhecer esse número?

O problema já foi estudado com outro nome. Quem vai esquiar sem saber por quantos dias pode alugar o equipamento a cada dia ou comprar de uma vez. Alugar é pagar juros; comprar é pagar o principal; a neve que acaba é o sistema desligado. Zvi Lotker, Boaz Patt-Shamir e Dror Rawitz o chamam de dilema fundamental entre alugar e comprar [@lotker2008, p. 503]. A ideia é comparar a decisão com a de alguém que soubesse o futuro, e medir a pior razão possível entre os dois custos.

::: teorema A regra do empate
Seja o principal igual a $n$ meses de juros, com $n \ge 1$ inteiro. A estratégia de pagar juros por $n-1$ meses e, se o sistema continuar vivo, consertar nunca custa mais do que $2 - 1/n$ vezes o custo de quem sabe o futuro. Nenhuma outra escolha fixa de mês garante uma razão menor.
:::

::: demonstracao
Conte em unidades de um mês de juros, de modo que o principal vale $n$. Quem sabe que o sistema viverá $v$ meses gasta $\min(v, n)$. Quem decide consertar depois de $k$ meses gasta $v$, se $v \le k$, e $k + n$, se $v > k$.

Fixe $k$. Se $v \le k$ e $v \le n$, a razão é 1. A pior situação para $k < n$ é o sistema durar um mês além da decisão, $v = k+1$: o custo já saltou para $k+n$, e o ideal ainda é o menor possível, $k+1$. A razão é
$$ \frac{k+n}{k+1} = 1 + \frac{n-1}{k+1} $$
que diminui quando $k$ cresce. O menor valor com $k \le n-1$ está em $k = n-1$, e é $(2n-1)/n = 2 - 1/n$.

Se $k \ge n$, tome $v = k+1$: o ideal gasta $n$, e a razão é $(k+n)/n \ge 2$. É pior.
:::

```python rodar
def custo(vida, paga_no_mes, principal, juros):
    if vida <= paga_no_mes:
        return juros * vida
    return juros * paga_no_mes + principal


def pior_razao(paga_no_mes, principal, juros):
    razoes = []
    for vida in range(1, 241):
        ideal = min(principal, juros * vida)
        razoes.append(custo(vida, paga_no_mes, principal, juros) / ideal)
    return max(razoes)


principal, juros = 20, 2
print("paga após  pior caso")
for mes in [0, 5, 10, 20, 40]:
    print(f"{mes:3} meses {pior_razao(mes, principal, juros):8.1f} vezes o ideal")
melhor = min(range(61), key=lambda m: pior_razao(m, principal, juros))
print("menor pior caso: pagar após", melhor, "meses")
```

Com principal 20 e juros 2, temos $n = 10$. Pagar no primeiro dia pode custar dez vezes o ideal, se o sistema morrer no mês seguinte. Nunca pagar não tem limite. Pagar depois de nove meses garante, no pior caso, 1,9 vez.

```svg alt="Gráfico de custo total pela vida do sistema: pagar já é uma linha reta em 20; nunca pagar sobe sem limite; a regra do empate sobe com os juros até o mês 9, salta para 38 e fica ali" legenda="Escolha uma vida no eixo de baixo e suba. A linha mais baixa é a melhor decisão para aquela vida. A verde nunca é a melhor depois do mês 9, e nunca passa do dobro da melhor."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M50 26V206H384" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M50 134.0H375" stroke="#facc15" stroke-width="3" stroke-dasharray="9 5"/><path d="M50 206.0L362 33.19999999999999" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="3 5"/><path d="M50 206.0L167 141.2V69.19999999999999H375" fill="none" stroke="#34d399" stroke-width="3.5"/><g font-size="15" fill="#e6edf3" text-anchor="end"><text x="42" y="139.0">20</text><text x="42" y="74.19999999999999">38</text><text x="42" y="210.0">0</text></g><text x="167" y="225" font-size="15" text-anchor="middle" fill="#34d399">9</text><text x="362" y="225" font-size="15" text-anchor="middle" fill="#e6edf3">24</text><text x="216" y="246" font-size="15" text-anchor="middle" fill="#94a3b8">meses de vida do sistema</text><text x="271" y="154.0" font-size="15" text-anchor="middle" fill="#facc15">pagar já: 20</text><text x="163" y="60.19999999999999" font-size="15" fill="#34d399">regra do empate</text><text x="343" y="39.19999999999999" font-size="15" text-anchor="end" fill="#fb8b8b">nunca pagar</text></svg>
```

A regra em palavras: **quando os juros já pagos chegarem perto do preço do conserto, conserte**. Ela não exige prever a vida do sistema. Exige anotar os juros, o que é bem mais modesto. É também um bom argumento em uma reunião parada, porque transforma "um dia" em um número que se aproxima.

Sorteando o mês da decisão com a distribuição certa, a razão esperada cai para cerca de 1,58, e esse é o melhor valor possível [@lotker2008, p. 504]. Ninguém vai sortear o mês da refatoração. O resultado importa por outro motivo: mostra quanto da perda vem de não saber o futuro, e não de decidir mal.

## Quando esperar vale, e quando é só adiamento
A regra do empate protege contra o pior caso. Se você tem alguma ideia das chances, dá para fazer melhor. A pergunta que separa os casos é: **esperar vai ensinar alguma coisa?**

::: lema Sem informação nova, não há razão para esperar
Suponha que a cada mês o sistema tenha a mesma chance de ser desligado, qualquer que seja sua idade, e que juros e principal sejam constantes. Então a melhor decisão é consertar já ou nunca.
:::

::: demonstracao
Se o sistema está vivo no mês $t$, o futuro que ele tem pela frente é igual, em probabilidade, ao que tinha no mês 0. Logo a comparação entre consertar e seguir pagando é a mesma em todo mês. Se consertar é melhor no mês $t$, já era no mês 0, e esperar só acrescentou $t$ meses de juros. Se não é melhor no mês 0, não será em mês nenhum.
:::

Resta saber qual das duas. Seja $q$ a chance mensal de desligamento. O sistema chega a cobrar o $t$-ésimo mês de juros com probabilidade $(1-q)^{t-1}$, e o total esperado de juros é

$$ j + j(1-q) + j(1-q)^2 + \dots = \frac{j}{q} $$

Conserte já quando $P < j/q$. O número $1/q$ é a vida média em meses, e ocupa exatamente o lugar de `vida` no programa da aula. Repare também na forma da soma: cada mês vale um pouco menos que o anterior, por um fator fixo. É a mesma conta de quem desconta o futuro a uma taxa constante. **Descontar pode ser só outro jeito de dizer que o projeto talvez não chegue lá.** Uma equipe que desconta 5% ao mês age como quem espera, em média, vinte meses de vida. Pergunte se é isso mesmo que ela espera.

Agora o caso contrário. Em seis meses a empresa decide se compra um sistema pronto. Há metade de chance de o atual ser desligado ali e metade de ele viver 36 meses.

```python rodar
def esperado(principal, juros, paga_em, cenarios):
    total = 0
    for chance, vida in cenarios:
        if vida <= paga_em:
            total += chance * juros * vida
        else:
            total += chance * (juros * paga_em + principal)
    return total


cenarios = [(0.5, 6), (0.5, 36)]
for principal, juros in [(30, 3), (40, 2), (90, 2)]:
    planos = {"agora": 0, "decidir no mês 6": 6, "nunca": 36}
    custos = {n: esperado(principal, juros, m, cenarios) for n, m in planos.items()}
    texto = ", ".join(f"{n} {c:.0f}" for n, c in custos.items())
    print(f"conserto {principal}, juros {juros}: {texto} -> {min(custos, key=custos.get)}")
```

São três dívidas e três respostas. Com conserto barato, pague já: esperar custa mais do que ensina. Com conserto muito caro, aceite. No meio, a melhor escolha é **marcar a decisão para o mês 6**. Ela é melhor que as duas outras por oito dias ou mais, e não aparece em uma conversa que só admite "pagar" e "não pagar".

O lema e o exemplo dizem quando "vamos esperar" é uma decisão. É uma decisão quando alguém sabe dizer *o que* vai ficar claro e *em que data*. Sem isso, é adiamento com nome melhor.

## Várias dívidas, um orçamento
O programa trata cada dívida sozinha. Com vinte dias de folga e quatro candidatas, a escolha é conjunta. O hábito é ordenar pelo retorno por dia investido e ir pegando.

```python rodar
from itertools import combinations

itens = {"cadastro": (12, 30), "relatório": (10, 24), "login": (10, 23), "busca": (4, 5)}
folga = 20


def por_razao():
    ordem = sorted(itens, key=lambda i: itens[i][1] / itens[i][0], reverse=True)
    escolha, usado = [], 0
    for item in ordem:
        if usado + itens[item][0] <= folga:
            escolha.append(item)
            usado += itens[item][0]
    return escolha


def exata():
    grupos = [
        g for n in range(5) for g in combinations(itens, n) if sum(itens[i][0] for i in g) <= folga
    ]
    return max(grupos, key=lambda g: sum(itens[i][1] for i in g))


for nome, escolha in [("maior retorno primeiro", por_razao()), ("melhor conjunto", exata())]:
    print(nome, list(escolha), "poupa", sum(itens[i][1] for i in escolha))
```

A ordem perde aqui por 12 dias. O cadastro tem o melhor retorno por dia, e ocupa tanto espaço que impede a dupla melhor. Isso é o problema da mochila, e com poucas opções dá para testar todos os conjuntos, como o programa faz. Com dívidas pequenas perto da folga total, ordenar funciona bem, porque o espaço que sobra é pouco. Desconfie da ordem quando um item sozinho toma mais da metade do trimestre.

O número que falta na conta costuma ser outro. Rodrigo Almeida e colegas acompanharam por cinco meses uma empresa brasileira de pagamentos e pediram prioridades às equipes de negócio e de tecnologia. Das 58 dívidas ligadas ao que o negócio considerava mais importante, só 21 tinham prioridade técnica alta [@almeida2020, p. 6]. As duas listas eram honestas. Uma media o esforço, e a outra, o que parava se desse errado.

# quebre
## O número mais citado, lido com calma
"Desenvolvedores perdem 23% do tempo com dívida técnica." A frase vem de um estudo sério, de Terese Besker, Antonio Martini e Jan Bosch. Vale ver o que ele fez.

Durante sete semanas, 43 pessoas informaram, duas vezes por semana, que parte do tempo tinham perdido. A média foi 23,1%. O desvio-padrão foi 21,1%, a mediana 17,1%, e a faixa mais comum foi de 0 a 10% [@besker2019, p. 16]. Entre empresas, a média foi de 18,1% a 51,5% [@besker2019, p. 18]. Ou seja, usar "23%" para a *sua* equipe é um chute com aparência de medida.

A mesma equipe repetiu o estudo em outra empresa, com 47 pessoas, perguntando por tarefa. A média foi 28,5% [@besker2019, p. 28]. A grandeza se manteve. Um detalhe não se manteve: a atividade mais associada à perda, que era teste adicional, passou para o último lugar entre as nomeadas [@besker2019, p. 29].

::: limite O que esses números medem
Medem **percepção**. Ninguém viu a versão sem dívida do mesmo trabalho para comparar. As pessoas estimaram uma diferença entre o que viveram e o que imaginam. Isso não invalida o dado: quem trabalha no código é a melhor testemunha disponível. Impede de somar esses dias como se fossem horas de um relógio.
:::

## Código ruim demora mais? Quatro respostas publicadas
::: debate O tamanho confunde tudo
**Sim, e muito.** Adam Tornhill e Markus Borg analisaram 39 bases de código fechadas. Nos arquivos que a ferramenta classificou como piores, resolver uma tarefa levou em média 124% mais tempo, e havia 15 vezes mais defeitos [@tornhill2022, p. 7].

**Não, depois de descontar o tamanho.** Dag Sjøberg e colegas contrataram seis profissionais para manter quatro sistemas equivalentes, com um programa medindo o tempo em cada arquivo. Nenhum dos 12 cheiros estudados aumentou o esforço de modo significativo quando se levou em conta o tamanho do arquivo e o número de mudanças [@sjoberg2013].

**Sim, e o custo está nas ligações.** Daniel Sturtevant, em tese no MIT, seguiu 178 pessoas de uma empresa por oito versões do produto. Ele comparou cada pessoa com ela mesma, conforme trabalhasse mais ou menos no núcleo muito interligado do sistema. No núcleo, a mesma pessoa produziria cerca de um terço a menos de linhas na mistura comum de tarefas, e pouco mais de 40% a menos em funcionalidades [@sturtevant2013, p. 128-129]. O resumo arredonda para 50%.

**Quase nada, para as regras de uma ferramenta comum.** Valentina Lenarduzzi, Nyyti Saarimäki e Davide Taibi olharam 33 projetos Java da Apache. Classes com violações mudavam um pouco mais, com efeito desprezível, e não tinham mais defeitos [@lenarduzzi2019, p. 19 e 21].
:::

Os quatro podem estar certos. Eles medem coisas diferentes: uma nota composta por arquivo, doze cheiros isolados, a posição do arquivo na rede de dependências, regras de estilo e de erro. Os desenhos também diferem. O de Sjøberg registrou o tempo de verdade, com seis pessoas. O de Sturtevant desconta as diferenças entre pessoas, em uma empresa só, e mede linhas escritas, que não são valor entregue; ele mesmo lembra que complexidade também traz benefícios, e que não os contou [@sturtevant2013, p. 151-152]. O de Tornhill tem milhares de arquivos e não controla o tamanho nos testes principais; seus autores verificaram que linhas *acrescentadas* tinham pouca relação com o tempo [@tornhill2022, p. 2], o que não é o mesmo que o tamanho do arquivo. Eles próprios apontam que a causa pode correr ao contrário, com defeitos piorando o código, e um deles trabalha na empresa que vende a ferramenta [@tornhill2022, p. 1 e 8].

O programa mostra como o tamanho engana. Nele, por construção, os cheiros **não têm efeito nenhum** sobre as horas. Arquivos grandes têm mais cheiros e tomam mais horas, e é só.

```python rodar
import random
from statistics import correlation


def arquivos(n):
    sorteio = random.Random(7)
    lista = []
    for _ in range(n):
        linhas = sorteio.lognormvariate(5, 1)
        cheiros = linhas / 60 + sorteio.gauss(0, 1)
        horas = linhas / 40 + sorteio.gauss(0, 2)
        lista.append((linhas, cheiros, horas))
    return lista


def parcial(xy, xz, yz):
    return (xy - xz * yz) / ((1 - xz**2) * (1 - yz**2)) ** 0.5


linhas, cheiros, horas = zip(*arquivos(3000))
bruta = correlation(cheiros, horas)
limpa = parcial(bruta, correlation(cheiros, linhas), correlation(horas, linhas))
print(f"cheiros e horas: {bruta:.2f}")
print(f"cheiros e horas, com o mesmo tamanho: {limpa:.2f}")
```

A correlação de 0,95 some quando se compara no mesmo tamanho. Um gráfico de cheiros contra horas, sem essa correção, convenceria qualquer diretoria de uma causa que não existe. Isso não prova que os cheiros são inocentes no mundo real. Prova que **esse gráfico não sabe a resposta**.

```svg alt="Três caixas: tamanho do arquivo aponta para cheiros e para horas; entre cheiros e horas há uma seta tracejada com interrogação" legenda="Siga as setas cheias: o tamanho aumenta as duas coisas. A tracejada é a causa que se imagina ao ver cheiros e horas subirem juntos."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><rect x="125.0" y="24" width="150" height="48" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="53" font-size="15" text-anchor="middle" fill="#e6edf3">tamanho do arquivo</text><rect x="17.0" y="154" width="130" height="48" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="82" y="183" font-size="15" text-anchor="middle" fill="#e6edf3">cheiros</text><rect x="253.0" y="154" width="130" height="48" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="318" y="183" font-size="15" text-anchor="middle" fill="#e6edf3">horas</text><path d="M164 72L108 146" stroke="#6aaeff" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#6aaeff" transform="translate(108 146) rotate(127)"/><path d="M236 72L292 146" stroke="#6aaeff" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#6aaeff" transform="translate(292 146) rotate(53)"/><path d="M147 178H243" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M0 -6L10 0L0 6z" fill="#fb8b8b" transform="translate(243 178)"/><text x="200" y="166" font-size="24" text-anchor="middle" fill="#fb8b8b">?</text><text x="200" y="228" font-size="15" text-anchor="middle" fill="#fb8b8b">a seta que o gráfico sugere</text><text x="118" y="106" font-size="15" text-anchor="end" fill="#a9b7c6">aumenta</text><text x="282" y="106" font-size="15" fill="#a9b7c6">aumenta</text></svg>
```

## Nem as ferramentas nem as médias escapam
**A estimativa do conserto.** Uma ferramenta popular atribui minutos a cada violação e soma. Saarimäki e colegas pediram a 65 pessoas em formação que consertassem problemas em 15 projetos e compararam os tempos. A ferramenta em geral superestimava [@saarimaki2019]. Quem apresenta "temos 340 dias de dívida" tirados de um painel está somando estimativas ruins de coisas que talvez não cobrem juros.

**Os indicadores automáticos.** No Google, 117 medidas tiradas do código e do processo foram comparadas com o que as pessoas diziam atrapalhá-las. Nenhuma sozinha previu as respostas, e os modelos lineares explicaram menos de 1% da variação. Ciera Jaspan e Collin Green oferecem uma razão que vai além da qualidade das medidas: dívida é uma relação entre o estado atual e um estado *possível*, e o possível não está no repositório [@jaspan2023, p. 17]. Código em uma versão antiga da linguagem não é dívida até que exista uma razão para sair dela.

**A comparação entre projetos.** Jandisson de Jesus, em tese na USP, estimou juros comparando a produtividade de 1.814 projetos abertos, com pouca e com muita dívida. O resumo destaca projetos até 59% menos produtivos. O corpo do trabalho relata também o incômodo: em alguns grupos, como o de bibliotecas, os projetos com **mais** dívida foram os mais produtivos, e a correlação geral foi baixa [@jesus2019, p. 137 e 144-145]. É o tipo de honestidade que falta em muito painel. Um "até 59%" sem o resto da tabela engana.

## Erros de uso, além da conta
- **Contar juros que ninguém paga.** Um módulo sem mudanças no último ano não cobra. A revisão de Lenarduzzi e colegas, com 44 estudos sobre como priorizar, concluiu que a maioria deles discorda sobre quanto cada problema atrapalha, e recomenda juntar as medidas com o julgamento de quem conhece o sistema [@lenarduzzi2019slr, p. 29].
- **Chamar tudo de dívida.** Se todo pedido da engenharia leva o nome, a palavra deixa de separar o urgente do desejável. Ter de dizer o principal e os juros filtra bem.
- **Esquecer o risco.** Uma biblioteca sem correções de segurança cobra zero dias por mês até o dia em que cobra tudo. Isso não cabe em juros médios. Trate como risco, com probabilidade e dano.
- **Consertar e não conferir.** Se depois do conserto as mudanças continuam demorando o mesmo, os juros eram outros. Anote a previsão antes, para poder errar de modo útil.

# agora
## Exercícios
::: exercicio Quatro dias ou seis
Uma funcionalidade levaria 4 dias em um módulo arrumado e leva 6 no atual. Arrumar custa 5 dias. A partir de quantas funcionalidades parecidas arrumar primeiro compensa? O exemplo é de Fowler [@fowler2019]; refaça a conta supondo também que arrumar só elimina metade do extra.
:::
::: solucao
Sem arrumar, $n$ funcionalidades custam $6n$. Arrumando, $5 + 4n$. Compensa quando $2n > 5$: a partir da terceira.

Eliminando metade do extra, cada uma custa 5, e a conta vira $5 + 5n < 6n$, ou $n > 5$: a partir da sexta. O efeito esperado do conserto pesa tanto quanto o preço dele, e é o número em que se costuma ser mais otimista.
:::

::: exercicio De quanto em quanto tempo
Uma rodada de limpeza custa 8 dias. Depois dela, o atrito cresce 1 dia por mês a cada mês. Qual o melhor intervalo? Quanto se perde limpando com a metade ou com o dobro dele?
:::
::: solucao
$T^* = \sqrt{2 \times 8 / 1} = 4$ meses, com custo $\sqrt{16} = 4$ dias por mês. Com $T = 2$: $8/2 + 2/2 = 5$. Com $T = 8$: $8/8 + 8/2 = 5$. Errar por um fator de dois, para qualquer lado, custa 25% a mais.

Vale guardar essa tolerância. Você não precisa conhecer $g$ com precisão; precisa da ordem de grandeza.
:::

::: exercicio A regra do empate na prática
O conserto custa 24 dias e os juros são de 3 dias por mês. Em que momento a regra manda consertar? Qual é a garantia? Se você soubesse, com certeza, que o sistema vive ao menos dois anos, o que faria?
:::
::: solucao
$n = 24/3 = 8$. Paga-se juros por 7 meses e conserta-se em seguida, com custo no pior caso de $2 - 1/8 = 1{,}875$ vez o ideal. Sabendo que o sistema vive 24 meses, conserte já: 24 dias contra 72.

A garantia é o que se compra quando não há informação. Havendo informação, use-a.
:::

::: exercicio Um painel suspeito
Um painel mostra que as equipes com mais "dívida por arquivo" entregam mais devagar. Dê duas explicações em que a dívida não causa a lentidão e diga que dado separaria cada uma da explicação óbvia.
:::
::: solucao
**Tamanho ou idade.** Sistemas grandes acumulam mais avisos e são mais lentos de mudar por outros motivos. Compare arquivos ou sistemas de tamanho parecido, ou inclua o tamanho no modelo.

**Causa invertida.** Uma equipe com prazos impossíveis entrega devagar e deixa problemas pelo caminho. Olhe a ordem no tempo: a dívida cresceu antes ou depois da lentidão?

Nenhum dos dois ajustes equivale a um experimento. O mais convincente é sortear quais módulos serão consertados primeiro e comparar os dois grupos depois.
:::

::: exercicio Quando os juros também são incertos (nível de qualificação)
O principal é $P$. Os juros mensais são altos, $a$, com probabilidade $p$, ou zero, com probabilidade $1-p$. Um mês de trabalho comum revela qual dos dois é o caso, ao preço dos juros daquele mês. O sistema vive $L$ meses, com $a L > P$. Para que valores de $p$ é melhor esperar um mês do que consertar já? Compare também com nunca consertar.
:::
::: solucao
**Consertar já** custa $P$.

**Esperar um mês e decidir** custa, se os juros são altos, $a$ mais o menor entre $P$ e $a(L-1)$. Suponha $a(L-1) \ge P$, para que consertar ainda compense. Se são zero, custa nada. O esperado é $p\,(a + P)$.

Esperar é melhor quando $p(a+P) < P$, isto é,
$$ p < \frac{P}{P+a} $$

**Nunca consertar** custa $p\,a L$. Como $aL = a + a(L-1) \ge a + P$, nunca consertar custa no mínimo tanto quanto esperar. Logo, entre as três, a escolha é só entre já e daqui a um mês.

Leia o limite. Com $P = 20$ e $a = 2$, ele vale $20/22 \approx 0{,}91$: mesmo com 90% de certeza de que a dívida é cara, medir por um mês é melhor. Com $a = 20$, cai para $0{,}5$. **Medir compensa quando o mês de juros é pequeno diante do conserto**, que é a situação comum. Fica demonstrada, no modelo, a resposta "medir antes" do desafio da aula. $\blacksquare$
:::

## Um roteiro de pesquisa que cabe em um semestre
**Pergunta.** As pessoas acertam quando estimam os juros de uma dívida?

**Dado.** Em uma equipe, escolha dez trechos que alguém quer consertar. Para cada um, peça a três pessoas uma faixa de juros por mês. Registre, por oito semanas, o tempo de cada mudança naqueles trechos e em dez trechos de tamanho parecido, sem queixas.

**Método.** Compare a diferença medida entre os pares com as faixas. Conte quantas faixas contêm o valor. Uma boa estimadora acerta perto da proporção que prometeu.

**Ameaças.** Vinte trechos são poucos. Quem anota o tempo muda o jeito de trabalhar. Os trechos sem queixas podem ser diferentes por outros motivos. Um resultado negativo ainda ensina: diria que a equipe deve pagar pelo que mede, e não pelo que sente.

# lembrar
## Medir ou perguntar?
::: debate Dois caminhos para saber quanto se deve
**Medir o código.** Tornhill e Borg defendem que uma boa nota por arquivo, ligada ao tempo das tarefas, dá à diretoria um número que ela entende [@tornhill2022]. Um estudo de 2026, do qual os dois também participam, vai além da nota e procura o *atrito* da mudança. As pessoas ouvidas reconheceram os lugares problemáticos, e ressalvaram que a utilidade depende muito do contexto [@tverdal2026, p. 1].

**Perguntar às pessoas.** Jaspan e Green tentaram as medidas, não conseguiram prever as respostas e ficaram com uma pesquisa trimestral. Relatam queda forte na parcela de pessoas que se dizem atrapalhadas depois de um esforço de gestão [@jaspan2023, p. 17 e 19]. Não há grupo de comparação: outras coisas mudaram na empresa no mesmo período.

**Por que divergem.** A nota mede o que está escrito. A pergunta mede o que atrapalha. Neil Ernst e colegas, ouvindo 1.831 pessoas de três organizações, acharam que a maior fonte de dívida são decisões de *arquitetura* [@ernst2015]. Essas quase não deixam rastro em um arquivo isolado.
:::

Uma combinação razoável, que é da aula: use o histórico do projeto para saber *onde se mexe*, pergunte às pessoas *onde dói*, e gaste a estimativa cuidadosa só onde as duas listas se encontram.

## O que ainda está em aberto
::: aberto Quanto valem os juros, de verdade
**Pergunta.** Qual é a diferença de tempo causada por uma dívida específica? O seminário de 2016 já dizia que os esforços para quantificar principal e juros se mostraram difíceis, e que faltam dados de esforço nos projetos abertos [@avgeriou2016, p. 131-132]. Os resultados opostos da parte anterior mostram que a questão continua.

**Como investigar.** Sortear a ordem dos consertos em um conjunto de módulos e medir o tempo das mudanças antes e depois. **Ameaça.** Quem conserta aprende o módulo, e o ganho pode vir disso. **Mudaria a conclusão** encontrar o mesmo ganho em pessoas que nunca viram o conserto.
:::

::: aberto Que taxa de desconto uma equipe deveria usar
**Pergunta.** O desconto observado por Becker e colegas é prudência ou viés? Eles deixam em aberto o que causa as diferenças entre pessoas [@becker2019, p. 8-9].

**Como investigar.** Comparar o desconto declarado com a frequência real com que projetos daquela empresa são cancelados. **Ameaça.** Projetos cancelados deixam poucos registros. **Mudaria a conclusão** achar que as pessoas descontam na mesma medida em que os projetos morrem.
:::

::: aberto Dívida escrita por máquina
**Pergunta.** Se escrever e reescrever código ficar muito mais barato, o principal cai. Os juros caem junto? A definição não responde: parte dos juros é *entender*, e isso continua sendo de alguém. Não encontramos nesta busca um estudo que separe os dois efeitos.

**Como investigar.** Repetir o experimento de Levén e colegas com um assistente de código, medindo tempo de compreensão à parte. **Ameaça.** As ferramentas mudam mais depressa que o estudo.
:::

## O que levar daqui
Dívida é uma afirmação sobre mudanças futuras. Por isso ela depende de quantas mudanças haverá, de quanto cada uma custa a mais e de quanto tempo resta. O primeiro número está no histórico. O segundo se anota. O terceiro quase nunca se sabe, e a regra do empate protege quem não sabe.

Se a decisão for esperar, diga o que vai ficar claro e quando. Se for aceitar, escreva. A próxima aula, [aula:dividaregistro], é sobre esse papel.
