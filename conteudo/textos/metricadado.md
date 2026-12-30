# ideia
## Quatro relógios marcam horas diferentes para o mesmo dado
A primeira passada separou o dado recente do dado a tempo. São duas ideias, e faltam outras duas. Sem as quatro, a reunião sobre "atraso" junta gente que mede coisas diferentes e acha que discorda sobre o resultado.

As agências de estatística enfrentaram o problema antes das equipes de dados, porque publicam com calendário e o público cobra. O manual europeu de relatórios de qualidade dá um nome a cada medida. **Tempestividade** (*timeliness*) é o tempo entre o acontecimento e o dado disponível [@ess2020, p. 141]. **Pontualidade** (*punctuality*) é o tempo entre a entrega real e a data prometida, resumido na porcentagem de entregas feitas no prazo [@ess2020, p. 143]. Um instituto pode ser muito pontual e nada tempestivo: publica no dia marcado, um ano depois do fato.

Falta a medida que interessa a Genaro. Ele não perguntou quando a lista ficou pronta nem quando a equipe prometeu. Perguntou se ela estava lá às 6h.

::: definicao Quatro medidas de tempo, nesta aula
**Idade** é o tempo entre o fato e o momento em que alguém olha o dado.
**Demora** é o tempo entre o fato e o dado disponível.
**Pontualidade** compara a entrega com a promessa.
**Serventia** compara a entrega com a decisão: o dado estava disponível, inteiro o suficiente, quando a pessoa precisou escolher?
:::

Os três primeiros nomes têm tradição. O quarto é da aula. A saúde pública brasileira usa a palavra **oportunidade** em sentido próximo, e ela é boa: o dado oportuno chega enquanto ainda há o que fazer.

| Medida | Compara a entrega com | Quem consegue medir sozinho | O que ela não vê |
|---|---|---|---|
| Idade | o momento da leitura | quem tem o carimbo de hora do fato | se alguém leu |
| Demora | o fato | a equipe de dados | se a demora atrapalha |
| Pontualidade | a promessa | a equipe de dados | se a promessa serve |
| Serventia | a hora da decisão | ninguém; é preciso perguntar | o valor da decisão |

Repare na terceira coluna. As duas medidas do meio saem do registro do processo, sem conversa. A última exige falar com o padeiro. Essa é uma explicação possível para o que se vê nos painéis: mede-se o que o registro entrega. É leitura da aula, e a verificação está ao seu alcance. Abra o painel da sua equipe e conte quantos indicadores têm, no denominador, uma decisão.

```svg alt="Uma linha com quatro momentos: a encomenda às 23h, a lista pronta às 5h30, a promessa às 5h45 e a decisão às 6h. Abaixo, setas para demora, idade no uso, pontualidade e serventia" legenda="Cada seta começa e termina em um momento diferente. Demora e pontualidade acabam antes de o padeiro entrar na história. Serventia acaba na decisão. As distâncias não estão em escala."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M20 70H384" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="36" cy="70" r="8" fill="#6aaeff"/><text x="40" y="48" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">23h</text><text x="50" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">encomenda</text><circle cx="172" cy="70" r="8" fill="#34d399"/><text x="172" y="48" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">5h30</text><text x="172" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">pronta</text><circle cx="246" cy="70" r="8" fill="#c084fc"/><text x="246" y="48" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">5h45</text><text x="246" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">prometida</text><circle cx="330" cy="70" r="8" fill="#facc15"/><text x="330" y="48" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">6h</text><text x="330" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">decisão</text><path d="M36 116H163" stroke="#34d399" stroke-width="3"/><path d="M172 116l-11 -6v12z" fill="#34d399"/><text x="104.0" y="108" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">demora</text><path d="M36 156H321" stroke="#6aaeff" stroke-width="3"/><path d="M330 156l-11 -6v12z" fill="#6aaeff"/><text x="183.0" y="148" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">idade no uso</text><path d="M172 188H246" stroke="#c084fc" stroke-width="3"/><path d="M246 188l-11 -6v12z" fill="#c084fc"/><text x="256" y="193" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">pontualidade</text><path d="M172 226H330" stroke="#facc15" stroke-width="4"/><path d="M330 226l-12 -7v14z" fill="#facc15"/><text x="251" y="218" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">serventia</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M36 70H330"/></circle><text x="200" y="262" font-size="15" text-anchor="middle" fill="#e6edf3">só a última seta exige falar com o padeiro</text></svg>
```

## A qualidade foi definida por quem usa, e a definição quase não chegou aos painéis
A frase "um dado é bom quando serve" tem endereço. Em 1996, Richard Wang e Diane Strong perguntaram a quem consome dados o que qualidade queria dizer. Mandaram 1.500 questionários e receberam 355 aproveitáveis, 24% do que chegou ao destino [@wang1996, p. 12]. As pessoas deram nota a 118 atributos, que os autores reduziram a vinte dimensões e depois agruparam em quatro famílias [@wang1996, p. 22].

Dois resultados costumam ser contados pela metade. A exatidão continuou no topo da lista: quem usa quer, sim, o número certo. E apareceu uma família que a literatura não reconhecia como tal, a **qualidade contextual**, que só pode ser avaliada diante da tarefa. Completude e prazo estão nela.

Isso tem uma consequência forte. "Completude de 98%" não é uma propriedade da lista, como o peso é uma propriedade do pão. É uma relação entre a lista e o que alguém vai fazer com ela. Mude a tarefa, e o mesmo arquivo muda de qualidade sem que uma célula tenha sido tocada.

::: limite O que o estudo de 1996 permite dizer
Três em cada quatro pessoas não responderam. A amostra é norte-americana, de antes da web comercial, e mede opinião sobre importância, e não efeito sobre decisões. Ele mostra que quem usa tem uma ideia de qualidade mais larga que a de quem produz. Não mostra que atender a essa ideia melhora o resultado.
:::

A mesma linha de pesquisa registrou o desencontro da padaria em um banco. Leo Pipino, Yang Lee e Richard Wang contam que, em um grande banco dos Estados Unidos, quem cuidava dos dados os considerava muito tempestivos, e quem os consumia discordava [@pipino2002, p. 211]. A proposta deles foi pôr as duas medidas lado a lado, a objetiva e a percebida, e investigar justamente onde elas divergem [@pipino2002, p. 215]. Priscila e Genaro fizeram isso com uma folha e um caderno.

## O dado vale o que ele muda
A ideia de "servir" ainda está vaga. A teoria da decisão a torna exata, e a conta cabe em uma linha.

Chame de $s$ o que o dado diz, de $a$ a ação e de $u(a,\theta)$ o resultado da ação quando o mundo está no estado $\theta$. Sem o dado, a pessoa escolhe a ação que é melhor na média. Com o dado, escolhe depois de olhar. O valor do dado é a diferença:

$$ V = \mathbb{E}\Big[\max_a \mathbb{E}[u(a,\theta) \mid s]\Big] - \max_a \mathbb{E}[u(a,\theta)] $$

::: teorema Dado que não muda nenhuma ação vale zero
Se quem decide segue a regra acima e pode ignorar o que leu, então $V \ge 0$. E $V = 0$ exatamente quando existe uma mesma ação $a^*$ que continua sendo a melhor para toda mensagem $s$ que pode aparecer.
:::

::: demonstracao
Seja $a^*$ a melhor ação sem o dado. Para cada mensagem $s$, vale $\max_a \mathbb{E}[u(a,\theta)\mid s] \ge \mathbb{E}[u(a^*,\theta)\mid s]$, porque $a^*$ é uma das opções. Tire a média dos dois lados sobre as mensagens. O lado direito vira $\mathbb{E}[u(a^*,\theta)]$, que é o valor sem o dado. Logo $V \ge 0$.

A diferença é a média de parcelas que nunca são negativas. Ela só é zero se todas as parcelas de probabilidade positiva forem zero, ou seja, se $a^*$ empatar com a melhor ação em toda mensagem possível. No outro sentido, se uma mesma ação é a melhor para toda mensagem, ela também é a melhor sem o dado, e a diferença desaparece.
:::

O resultado é antigo e conhecido. Ele abre a porta para um teorema de David Blackwell, dos anos 1950, que responde a uma pergunta de quem compra dados: quando um dado é melhor do que outro **para qualquer decisão**? A resposta: quando o segundo pode ser obtido do primeiro embaralhando, sem informação nova sobre o mundo [@tamuz, p. 3]. Fora desse caso, a ordem depende da decisão. Uma lista completa às 6h15 e uma lista parcial às 5h50 não têm vencedora universal. Para o contador que fecha o mês, ganha a primeira. Para o forno, a segunda.

::: exemplo A tabela de clima da primeira passada
Clima era usada em 300 decisões por mês, com 2% de falha. Suponha que Genaro asse a mesma quantidade com sol ou com chuva, porque o forno já está na capacidade máxima. A tabela é consultada todo dia, tem ótima qualidade e vale zero para essa decisão. "Usada em 300 decisões" era, na verdade, "aberta antes de 300 decisões". O número não distingue as duas coisas, e a seção sobre os degraus do uso volta a isso.
:::

A premissa do teorema é que ler não custa e não confunde. Na vida real, custa minutos e às vezes confunde. Por isso um dado a mais pode valer menos do que zero, e isso já foi observado em laboratório, como você verá em "Preveja".

## De onde vem a ideia de medir o prazo
Três ofícios chegaram à mesma pergunta por caminhos separados, e cada um deixou uma ferramenta.

**A engenharia da informação** tratou o dado como um produto que envelhece na prateleira. Donald Ballou e colegas propuseram, em 1998, uma nota que cai com a idade:

$$ T = \max\Big(0,\ 1 - \frac{\text{idade}}{\text{validade}}\Big)^{s} $$

A validade é o tempo durante o qual o dado continua verdadeiro, e o expoente $s$ é escolhido por quem analisa [@pipino2002, p. 215]. A nota fica entre 0 e 1 e cabe em um painel. O que significa 0,64, ninguém sabe dizer.

**A gestão de clientes** respondeu com uma probabilidade. Bernd Heinrich, Marcus Kaiser e Mathias Klier supõem que cada valor de um campo "vence" a uma taxa que dá para estimar. Se 20% dos telefones de contato vencem por ano, a chance de um telefone guardado há um ano e meio ainda valer é

$$ e^{-0{,}20 \times 1{,}5} \approx 0{,}74 $$

Data de nascimento tem taxa zero e nunca envelhece [@heinrich2007, p. 92-93]. Aqui o número quer dizer alguma coisa: de cada cem contatos dessa idade, espere 74 válidos.

**A engenharia de redes** estudou carros que avisam uns aos outros onde estão. Dali nasceu a **idade da informação**, o tempo desde que foi gerado o aviso mais novo que você tem. Ela cresce um minuto por minuto e despenca quando chega um aviso novo, em formato de dente de serra [@yates2020, p. 1]. A parte "Veja acontecer" usa um resultado surpreendente dessa área.

Nenhuma das três pergunta a hora da decisão. A primeira pede uma validade, a segunda uma taxa, a terceira um carimbo de hora. A pergunta da padaria continua sendo trabalho seu.

## O que fica com as aulas vizinhas
As dimensões da qualidade, uma a uma, estão em [aula:dimensoes]. Os alertas de atraso, volume e formato, em [aula:frescor]. O acordo escrito entre quem produz e quem usa, em [aula:contrato], e o selo para quem consome, em [aula:confiardado]. Metas com tolerância e orçamento de erro são de [aula:slo]. Como escolher um indicador é assunto de [aula:bomkpi]; como a meta distorce o comportamento, de [aula:goodhart]; e como ler ruído e sazonalidade, de [aula:lermetrica]. Esta aula cuida de uma ligação só: a do prazo e da qualidade com o uso.

# imagine
## O que o forno ensina e o que ele esconde
**Onde acerta.** O forno tem hora. Depois das seis, a informação perde quase todo o valor de uma vez, e nenhuma perfeição a recupera. Muitas decisões são assim: o fechamento da folha, a compra do leilão, a escala do plantão, o pedido ao fornecedor que sai às 17h.

**Onde engana.** Nem toda decisão tem forno. O preço de um seguro, a escolha do bairro da próxima loja e o relatório anual aceitam uma semana de atraso com pouca perda. Quem aprende só com o padeiro passa a exigir tudo "em tempo real", e paga caro por minutos que ninguém usa. A forma da perda precisa ser perguntada, caso a caso.

**O que esconde.** A lista das seis não serve às seis e quinze **para o forno**. Ela ainda serve para Valdir saber quantos pães vai receber, para o caixa cobrar as encomendas e para a compra de farinha da semana. O mesmo dado tem vários relógios, um por decisão. Jogar fora a lista atrasada seria outro erro.

A história também cala sobre Lúcia. Ela encomenda às onze da noite, quando fecha o caixa. A lista só existe porque ela digitou depois de um dia inteiro de trabalho. Quando a equipe de dados fala em "dado de entrada atrasado", quase sempre está falando do fim do expediente de alguém.

# preveja
## A média só serve quando os minutos se trocam
A resposta da primeira passada foi três. Quase todo mundo sente que a média enganou, e poucos sabem dizer quando ela **não** enganaria. Dá para provar.

Chame de $x$ o minuto em que a lista chega, negativo se for antes das 6h, e de $\ell(x)$ a perda que isso causa. Para o padeiro, a perda é um degrau: zero até as 6h, 120 pães depois. Para uma equipe que paga hora extra enquanto espera, a perda sobe minuto a minuto.

::: teorema A média é suficiente se, e somente se, a perda é uma reta
Suponha que a perda esperada dependa somente do atraso médio, para qualquer distribuição de chegadas. Então $\ell(x) = c + kx$ para constantes $c$ e $k$. E o contrário também vale.
:::

::: demonstracao
Se $\ell(x) = c + kx$, a perda esperada é $c + k\,\mathbb{E}[x]$ e só depende da média.

No outro sentido, escolha dois minutos quaisquer $x$ e $y$ e um peso $\lambda$ entre 0 e 1. Compare duas rotinas. Na primeira, a lista chega em $x$ com probabilidade $\lambda$ e em $y$ com probabilidade $1-\lambda$. Na segunda, chega sempre em $z = \lambda x + (1-\lambda) y$. As duas têm a mesma média, logo, por hipótese, têm a mesma perda esperada:

$$ \ell(\lambda x + (1-\lambda)y) = \lambda\,\ell(x) + (1-\lambda)\,\ell(y) $$

Isso vale para todo par e todo peso. Uma função com essa propriedade coincide com a corda em qualquer intervalo, e portanto é uma reta.
:::

O teorema diz mais do que "cuidado com a média". Ele diz qual pergunta fazer antes de escolher o indicador: **se a lista chegar dez minutos antes na segunda e dez minutos depois na terça, a pessoa fica igual?** Se a resposta for sim, use a média. Se for não, use a contagem do lado de lá da linha.

```svg alt="Dois gráficos de perda por hora de chegada. À esquerda, um degrau: zero antes das 6h e alta depois. À direita, uma reta. Em cada um, um dia adiantado e um atrasado, com um anel na perda média" legenda="Verde é um dia adiantado, vermelho um atrasado, e o anel fica na hora média dos dois. À direita, o anel cai sobre a reta: a hora média conta a perda. À esquerda, o anel flutua no vazio: nenhum dia real se parece com a média."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><path d="M28 44V164H180" fill="none" stroke="#64748b" stroke-width="2"/><path d="M28 140H100V60H172" fill="none" stroke="#facc15" stroke-width="4"/><text x="104" y="30" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">degrau</text><text x="104" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">forno</text><path d="M100 44V164" stroke="#e6edf3" stroke-width="1.5" stroke-dasharray="4 5"/><text x="100" y="184" font-size="15" text-anchor="middle" fill="#e6edf3">6h</text><path d="M228 44V164H380" fill="none" stroke="#64748b" stroke-width="2"/><path d="M228 164L372 60" fill="none" stroke="#6aaeff" stroke-width="4"/><text x="304" y="30" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">reta</text><text x="304" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">equipe à espera</text><path d="M300 44V164" stroke="#e6edf3" stroke-width="1.5" stroke-dasharray="4 5"/><text x="300" y="184" font-size="15" text-anchor="middle" fill="#e6edf3">6h</text><circle cx="60" cy="140" r="7" fill="#34d399"/><circle cx="120" cy="60" r="7" fill="#fb8b8b"/><circle cx="260" cy="140.9" r="7" fill="#34d399"/><circle cx="320" cy="97.6" r="7" fill="#fb8b8b"/><circle cx="290" cy="119.2" r="8" fill="none" stroke="#e6edf3" stroke-width="3"/><circle cx="90" cy="100" r="8" fill="none" stroke="#e6edf3" stroke-width="3"/><text x="200" y="240" font-size="15" text-anchor="middle" fill="#e6edf3">anel: perda média dos dois dias</text><text x="200" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">na reta, ela cai sobre a hora média</text></svg>
```

| Forma da perda | Exemplo | Medida que combina |
|---|---|---|
| Degrau | forno, leilão, folha de pagamento | parte das decisões com o dado a tempo |
| Reta | equipe parada esperando | atraso médio, ou total de minutos |
| Curva que acelera | multa progressiva, contágio | percentis altos e pior caso |
| Curva que amortece | relatório de tendência | idade média |

## Dez dias dizem menos do que parecem
Priscila riscou a média e escreveu 70%. Melhorou a pergunta. Agora vem outro erro de previsão: tratar 7 de 10 como se fosse a verdade do processo.

Com dez dias, um processo cuja taxa verdadeira é 70% mostra 9 ou 10 acertos em 15% das janelas de dez dias. Um processo que acerta 90% das vezes mostra 7 ou menos em 7% delas. O programa abaixo calcula a faixa de taxas compatíveis com o que se viu, pelo método de Wilson, e refaz a conta de "e se o processo começasse mais cedo?".

```python rodar
from math import sqrt

minutos = [-30, -40, -25, 15, -35, -50, 20, -30, -45, 10]


def faixa(k, n, z=1.96):
    p, d = k / n, 1 + z * z / n
    meio = (p + z * z / (2 * n)) / d
    raio = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return meio - raio, meio + raio


print("começar antes | a tempo | faixa de 95%")
for antes in (0, 10, 15, 20):
    k = sum(m - antes <= 0 for m in minutos)
    a, b = faixa(k, len(minutos))
    print(f"{antes:>9} min | {k:>2} de 10 | {a:.0%} a {b:.0%}")

for k, n in ((21, 30), (63, 90)):
    a, b = faixa(k, n)
    print(f"{k} de {n}: {a:.0%} a {b:.0%}")
```

Sete em dez é compatível com qualquer taxa entre 40% e 89%. Até dez acertos em dez deixam aberta a possibilidade de uma falha em cada quatro dias. Com noventa dias e a mesma proporção, a faixa cai para algo entre 60% e 78%.

::: exemplo A regra dos três
Se nada falhou em $n$ dias, um limite rápido para a taxa de falha é $3/n$. Vinte dias sem falha permitem dizer "menos de 15%". Sessenta dias, "menos de 5%". O cálculo exato para vinte dias dá 13,9%, e para sessenta, 4,9%. Serve para esfriar comemorações de segunda semana.
:::

As duas contas supõem que um dia não influencia o outro. Atrasos costumam vir em grupo, na virada do mês ou na véspera de feriado, e então a faixa verdadeira é ainda mais larga.

## Avisar que o dado é ruim ajuda? Dois estudos discordam
A terceira opção da decisão pedia que a estimativa viesse marcada como estimativa. Parece óbvio que o aviso melhora a escolha. A pesquisa não é tão tranquila.

Craig Fisher, InduShobha Chengalur-Smith e Donald Ballou estudaram etiquetas de qualidade ao lado dos dados. O uso da etiqueta cresceu com a experiência, do novato ao profissional, e o grupo recomenda oferecê-la a quem gerencia sem conhecer de perto o assunto [@fisher2003]. Oito anos depois, Rosanne Price e Graeme Shanks desenharam etiquetas com mais cuidado e não encontraram mudança na opção preferida. Encontraram decisões mais demoradas e indícios de menos consenso [@price2011].

Lemos os dois resumos, e não os textos completos. Eles não se anulam: um pergunta quem usa a etiqueta, o outro, o que ela faz com a escolha. A leitura da aula é que o aviso custa atenção, e só compensa quando vem com uma instrução. "Confiabilidade: 0,82" pede que Genaro pare e pense às 5h58. "Estimativa pela terça passada; costuma errar até 40 pães" já diz o que fazer.

# rodar
## A padaria tem nome na literatura
A conta de Genaro é estudada há décadas como o **problema do jornaleiro**: decidir uma quantidade antes de conhecer a procura, sabendo que a sobra se perde e a falta também custa. Não é só metáfora. Jakob Huber e colegas testaram métodos para essa decisão com os dados de caixa de uma grande rede alemã de padarias. No resumo, contam que o aprendizado de máquina superou os métodos tradicionais quando havia dados suficientes, e que o ganho veio sobretudo de prever melhor, mais do que de outras sofisticações do método [@huber2019].

Vamos usar o modelo para pôr preço em um dia de atraso. Sejam $h$ o custo de um pão que sobra e $p$ o de um pão que falta. A melhor quantidade não é a procura média. É a que atende a procura em uma fração $q = p/(p+h)$ dos dias. Se faltar dói três vezes mais que sobrar, $q = 0{,}75$, e o padeiro sensato assa **mais** do que espera vender. Sobra de pão pode ser sinal de boa conta, e não de erro.

Quando a incerteza sobre a procura tem forma de sino, com desvio $\sigma$, o custo esperado da melhor escolha é

$$ C(\sigma) = (h+p)\,\varphi(z_q)\,\sigma $$

em que $z_q$ é o ponto do sino correspondente a $q$ e $\varphi$ é a altura do sino nesse ponto. O importante é o formato: **o custo é proporcional à incerteza que sobrou**. O dado não vale por ser dado. Vale pelo tanto de $\sigma$ que ele elimina antes das 6h.

```python rodar
from statistics import NormalDist

sino = NormalDist()
sobra, falta = 1, 3
q = falta / (falta + sobra)
z = sino.inv_cdf(q)


def custo(desvio):
    return (sobra + falta) * desvio * sino.pdf(z)


lista, semana_passada, memoria = custo(20), custo(50), custo(100)
print(f"lista {lista:.1f} | terça passada {semana_passada:.1f} | memória {memoria:.1f}")

for taxa in (0.70, 0.80, 0.90, 1.00):
    so_lista = taxa * lista + (1 - taxa) * memoria
    com_plano = taxa * lista + (1 - taxa) * semana_passada
    print(f"{taxa:.0%} a tempo: {so_lista:.1f} por dia, com plano B {com_plano:.1f}")

igual = (memoria - (0.7 * lista + 0.3 * semana_passada)) / (memoria - lista)
print(f"o plano B equivale a chegar a tempo em {igual:.0%} dos dias")
```

Os desvios (20, 50 e 100 pães) e os custos são inventados. O que o modelo ensina não depende deles.

```svg alt="Três barras. 70% a tempo sem plano B custa 55,9 pães por dia; 90% a tempo sem plano B, 35,6; 70% com plano B, 36,9" legenda="Compare as duas barras de baixo. Subir a pontualidade de 70% para 90% e escrever um plano B dão quase o mesmo alívio. Números do modelo da aula, com entradas inventadas."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="12" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">custo esperado por dia, em pães</text><text x="12" y="60" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">70% a tempo, sem plano B</text><rect x="12" y="68" width="302" height="24" rx="5" fill="#fb8b8b"/><text x="323.86" y="86" font-size="18" text-anchor="start" fill="#fb8b8b" font-weight="700">55,9</text><text x="12" y="122" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">90% a tempo, sem plano B</text><rect x="12" y="130" width="192" height="24" rx="5" fill="#6aaeff"/><text x="214.24" y="148" font-size="18" text-anchor="start" fill="#6aaeff" font-weight="700">35,6</text><text x="12" y="184" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">70% a tempo, com plano B</text><rect x="12" y="192" width="199" height="24" rx="5" fill="#34d399"/><text x="221.26000000000002" y="210" font-size="18" text-anchor="start" fill="#34d399" font-weight="700">36,9</text></svg>
```

Com 70% dos dias a tempo, o custo é de 55,9 por dia. Um plano B modesto o derruba para 36,9. Para obter o mesmo só com pontualidade, a equipe teria de sair de 70% para 89%. **Melhorar o pior dia pode render tanto quanto torná-lo raro**, e muitas vezes custa menos. É a versão com números da terceira opção de "Veja acontecer".

O modelo também mostra o limite do plano B. Com 100% dos dias a tempo, ele não rende nada. E ele só presta se a terça passada for parecida com esta terça. Na véspera de feriado, o desvio de 50 vira 150, e a estimativa fica pior que a memória de Genaro, que lembra dos feriados.

## A folga certa depende de dois preços
A primeira opção da decisão adiantava o fechamento das encomendas. Quanto adiantar? Ganha-se segurança e perde-se quem encomenda tarde. Chame de $g$ a folga, em minutos, de $a$ o custo de cada minuto de folga e de $b$ o custo de um dia sem lista. Se $F$ descreve a distribuição dos atrasos,

$$ \text{custo}(g) = a\,g + b\,\big(1 - F(g)\big) $$

A derivada se anula quando $f(g) = a/b$: aumente a folga enquanto o próximo minuto resgatar atrasos em proporção maior do que a razão dos preços. Quando os dados são poucos, a comparação direta resolve melhor.

Na padaria, meia hora de folga custa 15 pães por dia, os encomendados tarde demais. Um dia no escuro custa 120. A folga empata quando $120 \times \text{taxa} = 15$, ou seja, com atrasos em 12,5% dos dias. Com 30%, ela compensa. Mas repare na terceira opção: com o plano B, cada dia ruim custa 40, e o empate sobe para 37,5%. **Com 30% de atrasos, ter o plano B torna a folga desnecessária.** As opções da decisão não são independentes, e escolher duas pode ser pagar duas vezes.

A conta trata o pão que Lúcia não conseguiu encomendar como igual ao pão que sobrou. Se ela perder a freguesia da manhã, não é.

## Inteiro mais tarde ou parcial agora?
Há uma quarta saída que a decisão da primeira passada não ofereceu: fechar a lista às 5h50 com o que houver. Para avaliar, junte duas curvas. Uma diz quanto da lista já chegou em cada minuto. A outra diz quanto custa decidir com aquela parte.

Suponha que a parte dos pães já conhecida cresça assim, com números inventados, e que o desvio do que falta encolha na mesma proporção. O custo usa a fórmula do jornaleiro, com desvio de 100 sem lista e de 20 com a lista inteira.

| Corte | Pães já na lista | Desvio que sobra | Custo por dia |
|---|---|---|---|
| 5h20 | 60% | 52 | 66,1 |
| 5h35 | 80% | 36 | 45,8 |
| 5h50 | 95% | 24 | 30,5 |
| espera a última linha | 100%, em 70% dos dias | 20 ou 100 | 55,9 |

O corte fixo às 5h50 custa 30,5 por dia, todos os dias. Esperar a lista perfeita custa 55,9, porque a espera às vezes falha. **Uma lista quase inteira e certa vence uma lista perfeita e incerta.** O resultado depende da curva: se a loja do centro for sempre a última a chegar, às 5h50 faltam justamente os pães que pesam, e a segunda coluna despenca. Por isso ela conta pães, e não linhas.

O corte tem uma obrigação junto. A lista das 5h50 precisa dizer o que não está nela: "faltam bairro norte e estação". Uma parcial sem esse aviso é lida como total, e o erro muda de lugar em vez de sumir.

## Atualizar mais vezes pode envelhecer o dado
Se a lista das 6h chega tarde, alguém vai propor: "vamos rodar de cinco em cinco minutos". A teoria da idade da informação mostra por que isso pode piorar.

Imagine atualizações que entram em uma fila, uma de cada vez, com chegadas e tempos de processamento irregulares. Se $\rho$ é a parte do tempo em que o processador está ocupado e o processamento médio dura 1 minuto, a idade média do dado é

$$ \Delta = 1 + \frac{1}{\rho} + \frac{\rho^2}{1-\rho} $$

| Ocupação | Idade média, em minutos |
|---|---|
| 10% | 11,0 |
| 30% | 4,5 |
| 53% | 3,5 |
| 80% | 5,5 |
| 95% | 20,1 |

O melhor ponto fica perto de 53%, com o processador parado quase metade do tempo [@yates2020, p. 7]. Com poucas atualizações, o dado envelhece esperando a próxima. Com muitas, envelhece **na fila**, atrás das anteriores. Quem persegue 100% de ocupação da máquina entrega informação velha com a máquina cheia.

::: limite Quando o resultado não se aplica
A fórmula vale para uma fila única, atendida por ordem de chegada, com chegadas e tempos aleatórios sem memória. Se a atualização nova puder descartar a que está esperando, o problema quase desaparece. Se o processo for um lote diário, a fila é outra. A lição que viaja é qualitativa: frequência e frescor não são sinônimos. As filas em geral estão em [aula:littleproc].
:::

## Um roteiro de meia hora com quem decide
Os números acima só existem depois de uma conversa. Esta é a que Priscila teria com Genaro, com as perguntas na ordem em que uma ajuda a outra.

1. **"Qual foi a última escolha que você fez com isto?"** Peça a última, e não o caso geral. A última teve data, hora e resultado.
2. **"A que horas você não pode mais esperar?"** Anote a hora e o motivo. Se não houver motivo, talvez não haja prazo.
3. **"O que você faz quando não chega?"** A resposta é o plano B que já existe. Quase sempre há um, e ninguém o tinha medido.
4. **"Quanto custou da última vez?"** Aceite pães, horas, reclamações. Não force reais.
5. **"Se viesse pela metade, qual metade você queria?"** Aqui nasce o peso de cada linha.
6. **"O que nesta lista você nunca olha?"** Pergunta gentil para achar trabalho que pode acabar.

Leve a resposta escrita de volta para a pessoa, em três frases, e pergunte se é isso. As aulas [aula:contrato] e [aula:papeldado] mostram como o combinado vira documento e quem assina.

# linhas
## Linha 1: achar o zero da régua quando ninguém sabe a hora
"Hora da decisão: 6h" é a linha mais valiosa da folha e a que menos aparece na vida real. Três situações pedem cuidado.

**A decisão não tem hora.** Alguém abre o painel "quando precisa". Olhe os registros de acesso e marque o horário em que nove de cada dez leituras já aconteceram, ou o da primeira leitura do dia. É um palpite com dado. Leve o palpite para a pessoa confirmar.

**Há várias decisões.** O forno às 6h, o caixa às 9h, a compra de farinha na sexta. Meça uma serventia por decisão importante. Uma única hora "para todos" vira a mais cedo, que custa caro, ou a mais tarde, que falha com alguém.

**Quem decide é um programa.** Um modelo de risco consome a tabela às 3h, sem reclamar. Se o dado não chegar, ele usa o de ontem e segue. Nithya Sambasivan e colegas entrevistaram 53 profissionais de inteligência artificial na Índia, em países da África e nos Estados Unidos. Nada menos que 92% tinham vivido ao menos uma **cascata de dados**: um problema na origem que se acumula, em silêncio, até aparecer lá na frente [@sambasivan2021, p. 2]. As mais demoradas levavam até dois ou três anos para se manifestar [@sambasivan2021]. São relatos de profissionais, e não falhas contadas em registros. Ainda assim, a lição para a régua é direta: onde não há um Genaro, o aviso precisa ser programado.

## Linhas 2 e 3: um atraso medido contra qual entrega?
"30 antes, 15 depois" supõe que a lista chega uma vez, inteira. Muitos dados chegam em pedaços. As lojas fecham em horas diferentes, os exames voltam em dias diferentes, as notas fiscais entram o mês todo. "Chegou às 5h30" pode significar a primeira linha, a última ou o arquivo vazio que o processo criou para não quebrar.

A vigilância de doenças respiratórias no Brasil publica uma resposta exemplar. O boletim InfoGripe, da Fiocruz, traz em cada edição uma seção chamada "oportunidade de digitação". Ela não informa uma média. Informa quantas semanas é preciso esperar para que 80%, 90% e 95% das internações de cada semana estejam no sistema [@infogripe2025, p. 16]. Quem lê sabe quanto do retrato ainda falta revelar.

::: definicao Prazo de completude
Para um dado que chega aos poucos, $T_{90}$ é o tempo, a partir do fato, até que 90% dos registros daquele período tenham chegado. A serventia se escreve com dois números: "às 6h, com pelo menos 90% dos pães".
:::

O segundo número evita um truque involuntário. Sem ele, a meta de 6h se cumpre publicando o que houver.

```svg alt="Tabela com quatro semanas de casos nas linhas e semanas de atraso nas colunas. As células do alto à esquerda têm contagens; o triângulo de baixo à direita tem interrogações" legenda="Cada linha é uma semana de casos. As células verdes já chegaram. As vermelhas tracejadas já aconteceram e ninguém digitou ainda. Ler a semana 4 como completa dá a impressão de queda. Números inventados."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><text x="236" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">semanas até ser digitado</text><text x="146" y="50" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">0</text><text x="208" y="50" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">1</text><text x="270" y="50" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">2</text><text x="332" y="50" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">3</text><text x="12" y="87" font-size="15" text-anchor="start" fill="#e6edf3">semana 1</text><rect x="118" y="62" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="146" y="86" font-size="16" text-anchor="middle" fill="#e6edf3">60</text><rect x="180" y="62" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="208" y="86" font-size="16" text-anchor="middle" fill="#e6edf3">25</text><rect x="242" y="62" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="270" y="86" font-size="16" text-anchor="middle" fill="#e6edf3">10</text><rect x="304" y="62" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="332" y="86" font-size="16" text-anchor="middle" fill="#e6edf3">5</text><text x="12" y="129" font-size="15" text-anchor="start" fill="#e6edf3">semana 2</text><rect x="118" y="104" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="146" y="128" font-size="16" text-anchor="middle" fill="#e6edf3">55</text><rect x="180" y="104" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="208" y="128" font-size="16" text-anchor="middle" fill="#e6edf3">28</text><rect x="242" y="104" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="270" y="128" font-size="16" text-anchor="middle" fill="#e6edf3">12</text><rect x="304" y="104" width="56" height="36" rx="6" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="332" y="128" font-size="16" text-anchor="middle" fill="#fb8b8b">?</text><text x="12" y="171" font-size="15" text-anchor="start" fill="#e6edf3">semana 3</text><rect x="118" y="146" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="146" y="170" font-size="16" text-anchor="middle" fill="#e6edf3">62</text><rect x="180" y="146" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="208" y="170" font-size="16" text-anchor="middle" fill="#e6edf3">24</text><rect x="242" y="146" width="56" height="36" rx="6" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="270" y="170" font-size="16" text-anchor="middle" fill="#fb8b8b">?</text><rect x="304" y="146" width="56" height="36" rx="6" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="332" y="170" font-size="16" text-anchor="middle" fill="#fb8b8b">?</text><text x="12" y="213" font-size="15" text-anchor="start" fill="#e6edf3">semana 4</text><rect x="118" y="188" width="56" height="36" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="146" y="212" font-size="16" text-anchor="middle" fill="#e6edf3">58</text><rect x="180" y="188" width="56" height="36" rx="6" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="208" y="212" font-size="16" text-anchor="middle" fill="#fb8b8b">?</text><rect x="242" y="188" width="56" height="36" rx="6" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="270" y="212" font-size="16" text-anchor="middle" fill="#fb8b8b">?</text><rect x="304" y="188" width="56" height="36" rx="6" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="332" y="212" font-size="16" text-anchor="middle" fill="#fb8b8b">?</text><text x="200" y="256" font-size="15" text-anchor="middle" fill="#e6edf3">hoje: a semana 4 mostra 58, e não acabou</text></svg>
```

## Linha 4: dá para somar qualidades?
A média dos dez dias somou minutos que não se somavam. Os painéis de qualidade fazem algo parecido em escala maior: 98% de completude, 91% de validade, 70% de pontualidade, "índice geral de 86%".

Pipino, Lee e Wang avisaram em 2002 que um índice único herdaria todos os defeitos de índices como o Dow Jones: pesos subjetivos e escalas que não combinam [@pipino2002, p. 217]. Heinrich e colegas foram além e defenderam, uma a uma, propriedades que uma medida precisa ter para apoiar decisão. Três ajudam no dia a dia.

**A escala tem de ter intervalos que signifiquem algo.** Um exemplo deles mostra o estrago. Uma medida conhecida compara o sobrenome gravado com o certo, letra por letra. "Jefersonn" no lugar de "Jefferson" recebe 16,67%. "Jones" no lugar de "Adams" recebe 20% [@heinrich2018, p. 2]. O erro de digitação tirou nota pior que a pessoa trocada. Quem mandasse carta para todos a partir de 20% escreveria para a pessoa errada.

**A soma das partes tem de dar o todo.** Se você divide a tabela em lojas de bairro e loja do centro, a nota do conjunto não pode depender da divisão. A média simples das notas falha nisso; a média com pesos passa [@heinrich2018, p. 20].

::: exemplo A mesma lista, duas divisões
Por linhas, 98 preenchidas em 100. Separe em dois grupos: bairro (98 de 98, 100%) e centro (0 de 2, 0%). A média simples dos grupos diz 50%. Separe em três: bairro norte (49 de 49), bairro sul (49 de 49) e centro. A média simples passa a 67%. Nada mudou na lista. Com pesos iguais ao número de linhas, as duas divisões dão 98%. Com pesos em pães, as duas dão 33%. O peso é uma escolha; a divisão não pode ser.
:::

**Medir tem de valer a pena.** O ganho esperado de usar a medida precisa superar o custo de obtê-la [@heinrich2018, p. 14]. Existe uma medida de exatidão que exige conhecer o valor verdadeiro de cada campo. Quem já o conhece deveria corrigir o campo, e não calcular a nota.

A regra prática que sai daqui: **não publique um índice geral de qualidade.** Publique, por decisão, a pior das condições necessárias. Se a lista está completa, válida e atrasada, para o forno ela está ruim. O mínimo diz isso, e a média esconde.

## Linha 5: a meta escrita do lado de quem produz
"Chegar, em média, antes das 6h" tem dono, prazo e número. Passaria em uma conferência apressada de bom indicador. O defeito está no verbo: **chegar** é o que o processo faz. **Decidir com a lista** é o que a padaria precisa.

Um teste rápido para qualquer meta de dados é trocar o sujeito da frase.

| Meta do lado de quem produz | A mesma, do lado de quem usa |
|---|---|
| O processo termina às 5h40 em 99% dos dias | Genaro decide com a lista em 95% dos dias |
| 98% das linhas preenchidas | A lista cobre 90% dos pães, incluindo o centro |
| Zero erros de formato | Nenhuma fornada refeita por erro da lista |
| 40 tabelas documentadas | 40 decisões sabem de onde veio o número |

A coluna da direita é mais difícil de medir e pode ter número menor. Ela também traz um risco: a equipe de dados passa a responder por coisas que não controla. Se Lúcia fecha o caixa mais tarde em dezembro, a meta cai sem que ninguém tenha falhado. Por isso as duas colunas convivem. A da esquerda serve para a equipe achar o defeito. A da direita, para saber se vale consertar. Uma que nunca apareça ao lado da outra é meia medida.

## Os degraus do uso
"Quem usa?" foi a última pergunta de Priscila, e os sistemas respondem a ela depressa demais. O registro de acessos diz quem **abriu**. Entre abrir e melhorar uma decisão há degraus, e cada um perde gente.

1. **Existe:** a tabela está publicada.
2. **Foi aberta:** alguém ou algum programa a leu.
3. **Foi entendida:** a pessoa sabe dizer o que o número inclui.
4. **Pesou:** ela considerou o número antes de escolher.
5. **Mudou:** sem o dado, teria escolhido outra coisa.
6. **Melhorou:** a escolha diferente deu resultado melhor.

```svg alt="Seis degraus que se estreitam ao subir: existe, aberta, entendida, pesou, mudou, melhorou" legenda="Leia de baixo para cima. Em azul, o que o sistema registra sozinho. Em roxo, o que só aparece perguntando. Em amarelo, onde o dado começa a valer alguma coisa. As larguras ilustram a ideia e não são medidas."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><rect x="14" y="212" width="252" height="29" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="26" y="232" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">1. existe</text><rect x="14" y="178" width="226" height="29" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="26" y="198" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">2. aberta</text><rect x="14" y="144" width="200" height="29" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="26" y="164" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">3. entendida</text><rect x="14" y="110" width="174" height="29" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="26" y="130" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">4. pesou</text><rect x="14" y="76" width="148" height="29" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="26" y="96" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">5. mudou</text><rect x="14" y="42" width="122" height="29" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="26" y="62" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">6. melhorou</text><text x="386" y="198" font-size="15" text-anchor="end" fill="#6aaeff">o registro para aqui</text><text x="386" y="96" font-size="15" text-anchor="end" fill="#facc15">o valor começa no 5</text></svg>
```

O teorema da parte "A ideia" fala do quinto degrau: é ali que o valor começa. O registro de acessos para no segundo. O que está entre eles só aparece perguntando, e a aula [aula:cincodecisoes] ensina a seguir uma decisão até o fim.

Existe uma saída barata para estimar o quinto degrau. Nos dias em que a lista falhou, o que aconteceu? Cada atraso é um experimento que ninguém planejou. Compare as sobras dos três dias no escuro com as dos sete dias com lista: 120 pães a mais. **Esse é o valor da lista, medido.** Guarde o resultado dos dias ruins antes que alguém os trate como dias a esquecer.

::: limite O cuidado com esse experimento
Os dias de atraso podem ser diferentes dos outros por um motivo que também muda a venda. Se a lista atrasa quando há encomendas demais, os dias no escuro são justamente os dias cheios. A comparação honesta usa dias parecidos: a mesma terça, o mesmo mês. Com três atrasos, trate o número como primeira pista.
:::

## O prazo do fim é feito dos prazos do meio
A lista de Priscila passa por mãos e máquinas: as lojas digitam, o sistema junta, o processo limpa, o arquivo é enviado. Cada etapa tem alguém que diz "eu cumpro 95% das vezes". A promessa final não é 95%.

::: teorema Em série, os prazos se multiplicam ou, no pior caso, as falhas se somam
Se o dado só chega a tempo quando as $n$ etapas cumprem o seu prazo, com probabilidades $p_1, \dots, p_n$, então a chance de chegar a tempo é pelo menos $1 - \sum (1-p_i)$. Se as etapas forem independentes, ela é o produto $p_1 p_2 \cdots p_n$.
:::

::: demonstracao
O dado falha quando alguma etapa falha. A probabilidade de que ao menos uma falhe é no máximo a soma das probabilidades de cada falha, o que dá o limite. Quando as etapas são independentes, a chance de todas cumprirem é o produto.
:::

Com cinco etapas de 95%, o produto é 77%. Com oito, 66%. Para prometer 95% no fim de cinco etapas independentes, cada uma precisa de 99%. Duas consequências práticas. A primeira: **meça a etapa pelo que ela deve ao fim**, e não por um número redondo igual para todas. A segunda: tirar uma etapa do caminho melhora o prazo sem que ninguém corra. O caminho até a origem dos dados, e quem responde por cada trecho, está em [aula:papeldado].

O produto supõe que cada etapa só atrapalha com a própria falha. Se uma etapa adiantada compensa a seguinte, a realidade é melhor que a conta. Se todas dependem do mesmo servidor, as falhas vêm juntas, e o limite da soma é mais prudente.

## Quem paga pelo atraso, e quem poderia evitá-lo
Por que a meta de Priscila ficou do lado de quem produz? Descuido explica pouco. A equipe de dados gasta horas para adiantar a lista. Os 120 pães que sobram pesam na conta da padaria. Quem pode evitar o atraso não sente o atraso.

A economia chama isso de **externalidade**: um custo que cai sobre quem não participou da escolha. Ela não some com boa vontade, e há três caminhos conhecidos. O primeiro é informar: pôr os pães perdidos no mesmo painel que os minutos. O segundo é combinar: um acordo em que a padaria aceita fechar mais cedo e a equipe garante a hora. O terceiro é juntar: uma pessoa responde pela lista inteira, da digitação à fornada, como em um produto de dados ([aula:dataproduct]). Cobrar multa entre áreas é o quarto, e costuma sair caro, porque as duas passam a discutir de quem foi a culpa.

A aplicação ao prazo de dados é da aula. Um teste rápido: pergunte à equipe que produz quanto custou o último atraso. Se ninguém souber, o custo está invisível para quem poderia reduzi-lo.

## Uma ficha para cada dado importante
Estas são as linhas da folha de Priscila, reescritas. Cabe em meia página, e cada campo existe por um motivo já visto.

| Campo | Lista de encomendas |
|---|---|
| Decisão | Quantos pães assar |
| Quem decide | Genaro; no domingo, Alice |
| Hora limite | 6h, porque o forno leva 50 minutos e a loja abre às 7h |
| Inteira o suficiente | 90% dos pães, com a loja do centro presente |
| Forma da perda | Degrau: 120 pães por dia sem lista |
| Plano B | Terça passada, marcada como estimativa; costuma errar 40 pães |
| Medida principal | Dias com lista suficiente às 6h |
| Resultado | 21 de 30; faixa de 52% a 83% |
| Medida da equipe | Hora de término e $T_{90}$, por loja |
| Último efeito visto | Dia 12: sem a lista, sobraram 130 pães |
| Quem avisa se falhar | Mensagem automática às 5h45 para Genaro e Priscila |
| Revisão | Em três meses, ou quando mudar o horário do forno |

O campo mais esquecido é "inteira o suficiente". O mais útil para defender orçamento é "último efeito visto", porque ele conta o que o dado muda. Os números são do caso fictício. Quem quiser publicar as medidas junto do conjunto de dados, de modo que outras ferramentas leiam, encontra no vocabulário DQV, do W3C, um formato em que cada valor aponta para a medida que o gerou. O próprio documento diz que não define qualidade: dá meios para cada pessoa julgar se o dado serve ao seu fim [@dqv].

# quebre
## Quinze mil casos completos, no lugar errado
O exemplo da padaria tem um irmão real e grave. No fim de setembro de 2020, a autoridade de saúde da Inglaterra juntava resultados de testes de covid-19 em planilhas. Um arquivo chegou ao limite de linhas, e o que passava do limite foi cortado sem aviso. Entre 25 de setembro e 2 de outubro, 15.841 casos positivos ficaram fora das estatísticas e do sistema que procurava os contatos de cada pessoa doente. Eram cerca de 20% dos casos do período [@fetzer2021].

Veja quem usava o dado. **As pessoas testadas receberam o resultado normalmente.** Para elas, a serventia foi perfeita. As equipes de rastreio não receberam nada, e cerca de 48 mil contatos próximos deixaram de ser avisados a tempo. O mesmo dado, no mesmo dia, serviu a uma decisão e faltou a outra. Um painel que medisse "resultados entregues" teria ficado verde.

Thiemo Fetzer e Thomas Graeber perceberam que o corte atingiu regiões diferentes ao acaso, e que isso permitia medir o preço do atraso. Compararam 315 áreas, antes e depois, conforme a parte dos casos que chegou tarde. A estimativa conservadora: o rastreio em tempo normal esteve associado a 63% menos infecções posteriores e 66% menos mortes, nas seis semanas seguintes, em relação aos casos que chegaram com 6 a 14 dias de atraso [@fetzer2021].

::: limite Como ler esse número
O estudo é o mais próximo de um experimento que o assunto oferece, e tem limites declarados: vale para a Inglaterra, com um sistema centralizado, naquele momento da epidemia. A estimativa mede o efeito do **rastreio** que deixou de acontecer, e não o do dado em si. O dado atrasado foi a causa da causa. Um país sem equipe de rastreio poderia ter a planilha perfeita e resultado nenhum.
:::

A última frase é a mais importante para quem trabalha com dados. O prazo só vale o que a ação do outro lado vale. E há um alarme simples que teria soado: comparar a contagem na saída do laboratório com a contagem na entrada do rastreio. Conferir totais entre as duas pontas custa uma linha, e o tema está em [aula:frescor] e [aula:disjuntordados].

## Quando o dado não chega, dá para estimar o que falta
Nem todo atraso se conserta. Uma internação em um município pequeno pode levar semanas para ser digitada, porque a ficha viaja em papel ou porque a mesma pessoa atende, interna e digita. O boletim InfoGripe lista essas causas, sem culpar quem digita [@infogripe2025, p. 16].

Leonardo Bastos, da Fiocruz, e colegas atacaram o problema por outro lado. Se o padrão do atraso é conhecido, dá para estimar quantos casos já aconteceram e ainda não apareceram. A técnica tem parentesco com a das seguradoras, que reservam dinheiro para acidentes ocorridos e não avisados. O nome é *nowcasting*, prever o agora.

No outono de 2017, no Paraná, o número de casos digitados de síndrome respiratória grave ainda estava abaixo do limite de alerta. A estimativa corrigida já indicava que ele fora ultrapassado. O dado oficial só confirmou duas semanas depois [@bastos2019]. O trabalho foi escrito por quem criou o método e mostra um episódio favorável. Mesmo assim, o caminho é instrutivo: **a equipe não acelerou a digitação; mudou o que se podia decidir com o que já tinha chegado.** É o plano B da padaria, com estatística.

A condição para funcionar está no mesmo boletim: o perfil do atraso precisa ser estável. Um lugar que ora digita em três dias, ora em trinta, estraga a estimativa. Um atraso constante e conhecido é mais útil que um atraso menor e imprevisível. Isso inverte uma intuição comum e tem consequência no orçamento: às vezes o melhor investimento é tornar o processo regular, e não rápido.

## O usuário que descobriu sozinho
Em 10 de dezembro de 2021, sistemas do Ministério da Saúde saíram do ar, em um episódio atribuído a um ataque. A variante ômicron estava chegando. Especialistas ouvidos pela Agência FAPESP disseram que a falta de testes e o "apagão" de dados impediam estimar o tamanho da onda. Um grupo do Imperial College de Londres, que calculava a velocidade de contágio de vários países, deixou de calcular a do Brasil em dezembro e retomou depois. Quando voltou, o número era o mais alto desde julho de 2020 [@fapesp2022].

Trata-se de reportagem, e não de estudo, e ela não mede o dano. Fica um ensinamento sobre uso. Na lista de quem dependia daquele dado, quase com certeza não estava escrito "um grupo de Londres". Todo dado público tem usuários que o dono desconhece. Dentro de uma empresa acontece o mesmo, com outro nome: a planilha de alguém que copia a tabela toda manhã.

Duas defesas custam pouco. A primeira é um lugar fixo onde se diz "o dado de hoje não chegou, e a previsão é tal", que qualquer pessoa consegue consultar sem ser da lista. A segunda é a data dentro do próprio dado. Uma tabela parada sem data parece uma tabela em dia. **O pior atraso é o que se parece com normalidade.**

## O preço da pressa, medido no PIB
Do outro lado da balança está a exatidão. Rafael Cusinato, André Minella e Sabino Pôrto Júnior montaram, no Banco Central, a coleção de tudo o que se publicou sobre o PIB brasileiro entre 1996 e 2008, na versão de cada data. Depois compararam a primeira divulgação com a última.

A revisão média do crescimento trimestral, para cima ou para baixo, foi de 0,7 ponto percentual [@cusinato2010, p. 3]. O efeito em cadeia foi maior. O hiato do produto, uma medida derivada que orienta a decisão sobre juros, trocou de **sinal** em 30% dos casos ou mais, em três dos quatro métodos testados [@cusinato2010, p. 6]. Economia aquecida virou economia fria, ou o contrário, só porque o dado amadureceu.

Os autores dizem com clareza que revisar não é errar: a instituição escolhe entre divulgar cedo e divulgar preciso, e quem decide precisa do dado cedo [@cusinato2010, p. 7]. Para a sua ficha, três práticas saem daí.

- **Guarde a versão que foi vista.** Uma decisão de março deve ser julgada pelo número de março. Sem as versões, toda escolha antiga parece burra.
- **Meça a revisão.** "O primeiro número costuma mudar 0,7 ponto" é informação de qualidade mais útil que qualquer nota de exatidão.
- **Olhe a medida derivada.** Um erro pequeno na origem pode trocar o sinal lá na frente. Teste a decisão, e não a tabela.

## Completo na média, vazio onde dói
As duas linhas vazias da loja do centro podem ser azar. Muitas vezes não são. O dado falta por um motivo, e o motivo costuma ter relação com o que se quer medir.

O registro de mortes no Brasil oferece um caso bem estudado e, em parte, feliz. Entre 2000 e 2015, a falta da informação de raça ou cor nos óbitos de pessoas idosas caiu de 8,4% para 2,8%, na média do país. Pela régua do estudo, excelente. No mesmo ano de 2015, 1.622 municípios, 29% do total, continuavam fora dessa faixa, com mais dificuldade nos pequenos e nos do Nordeste [@racasim2019]. Quem olha a média conclui que o problema acabou. Quem estuda a desigualdade em uma cidade pequena descobre que falta justamente o dado de que precisa.

O comércio tem o seu exemplo. Nicole DeHoratius e Ananth Raman examinaram quase 370 mil registros de estoque em 37 lojas de um varejista e acharam 65% deles errados [@dehoratius2008]. Pelo resumo, a variação do erro estava muito mais entre categorias de produto (26,4%) do que entre lojas (2,7%). Um ranking de lojas "com melhor dado" teria apontado para o lado errado.

::: exemplo Quanto a falta esconde: limites sem adivinhar
As duas linhas do centro estão vazias. Quantos pães a lista cobre? Sem outra fonte, só se sabe que cada loja encomendou algo entre zero e o que cabe no forno, digamos 8.000. Então a cobertura está entre $4.900/4.900 = 100\%$ e $4.900/20.900 = 23\%$.

A faixa é enorme, e é a resposta honesta. Se o histórico diz que o centro pede entre 4.000 e 6.000 por loja, ela se estreita: entre 29% e 38%. Repare no que aconteceu. A informação que estreitou a faixa não veio da tabela. Veio de alguém que conhece a loja do centro.
:::

Três perguntas separam o azar do padrão. A falta se concentra em algum grupo? O grupo que falta é o que mais pesa na decisão? Quem deveria preencher tem tempo, tela e motivo para isso? A terceira costuma ter a resposta.

## Oportuno e inconsistente ao mesmo tempo
A dissertação de Otávio Lima, na Universidade Federal do Espírito Santo, avaliou os registros nacionais de tuberculose de 2015 a 2019 seguindo um guia dos Estados Unidos para sistemas de vigilância. Pelo critério adotado, uma dimensão era aceitável acima de 70%. O sistema foi considerado oportuno: 24,76% dos 360.344 registros entraram sete dias ou mais depois do diagnóstico, logo os demais entraram antes disso. Foi também considerado inconsistente [@lima2022, p. 28-30].

Olhe o outro lado da mesma porcentagem. São **89.223 registros** de tuberculose que demoraram uma semana ou mais. Aprovado pela régua de 70%, o número continua descrevendo muita gente. Um limite de aprovação escolhido por costume transforma pergunta em carimbo. A régua deveria sair da decisão: em quantos dias a equipe de saúde precisa saber para proteger quem mora na mesma casa?

Outra dissertação, de Laianny Pereira, na Universidade Federal do Rio Grande do Norte, mostra o que acontece quando o prazo perde para a rotina. Em Caicó, entre 2010 e 2015, 45,3% das mortes de bebês e fetos foram investigadas, a maioria muito depois dos 120 dias previstos [@pereira2016]. O prazo existia, estava em norma e tinha motivo nobre. São 55 óbitos em um município, e o estudo não pretende falar pelo país. Ele lembra que escrever o prazo é a parte barata.

## Loja sem encomenda e loja que não mandou parecem iguais
Uma linha que não chegou não deixa buraco visível. A lista fica mais curta, e o total, menor. Quem soma não tem como saber se a loja do porto não vendeu nada ou se não enviou nada.

A saúde pública resolveu isso com um gesto pequeno. No Brasil, uma portaria de 2016 define a **notificação compulsória negativa**: toda semana, o estabelecimento informa que **não** identificou nenhuma das doenças da lista [@portaria204, art. 2º]. O "nada aqui" vira um registro. Assim o silêncio passa a ter um só sentido, o de que o aviso falhou. A norma mudou de lugar ao longo dos anos; citamos a definição, e não o que vigora hoje.

Na prática da autora, a cobertura de quem coleta é uma medida à parte, com três partes escritas:

- **quem deveria mandar**, uma lista com nome, mantida por alguém;
- **quem mandou**, incluindo quem mandou zero;
- **quantos dias** do período foram coletados.

A primeira parte é a que costuma faltar, e ela é a única que não sai do próprio dado. Um processo que confere só o que recebeu dirá "100% das linhas válidas" no dia em que recebeu uma loja.

### "Então agora eu apareço em vermelho?"
Priscila monta a lista: 20 lojas esperadas, 17 enviaram, uma enviou zero, duas calaram. Uma delas é a do porto, de Denise, que cala uma vez por semana. O quadro vai para a parede da central com a loja em vermelho.

Denise liga. "Eu mando a lista às cinco e meia, sozinha, com a primeira cliente batendo na porta. Agora sou a atrasada da rede?" Priscila ouve má vontade. Genaro, que assa os pães, lembra o outro lado: na terça sobraram 60 pães da loja do porto, e ninguém soube explicar.

Os interesses são todos legítimos. Priscila precisa de um total em que se possa confiar. Genaro precisa saber quais lojas estão no escuro antes das 6h. Denise não quer que uma medida da coleta vire nota da pessoa. E há algo que ela só conta quando perguntam: o tablet da loja perde o sinal perto do forno, e a tela não avisa que o envio falhou.

| Caminho | Ganha | Perde |
|---|---|---|
| Quadro com as lojas em vermelho | A falta aparece hoje | Quem tem medo da cor manda qualquer número |
| Só a central sabe, e liga para quem faltou | Ninguém é exposto | Uma pessoa vira cobradora, todo dia às 5h45 |
| Botão "hoje não há encomenda", confirmação na tela e o quadro mostra só "18 de 20" | O silêncio ganha sentido e a falha aparece para quem envia | Desenvolver o botão, e um toque a mais para Denise |

Ficaram com a terceira. Sai mais cara nas primeiras semanas, e o nome da loja que falta vai para Genaro, que age, e não para a parede. O segundo caminho continua como plano para os dias em que faltar mais de uma.

Há um risco que a escolha não elimina. O botão pode virar reflexo: Denise aperta "não há" para se livrar da tela. Uma conferência por mês, comparando os zeros com a venda do caixa, mostra se o zero é verdadeiro.

::: exercicio O zero e o silêncio
Uma rede de hortas comunitárias soma a colheita semanal de 12 hortas. Nesta semana, o total caiu 30%. Chegaram nove relatos, um deles com zero. Escreva a linha de cobertura, diga se o total pode ser comparado com o da semana passada e redija a mensagem para as três que não responderam.
:::
::: solucao
"Hortas que relataram: 9 de 12, uma delas com colheita zero." O total não pode ser comparado inteiro. Compare as nove com elas mesmas na semana anterior, e mostre as três à parte. A mensagem: "Não recebemos o relato desta semana. Se a colheita foi zero, responda 'zero': isso também nos ajuda. Se algo atrapalhou o envio, conte, porque talvez seja igual nas outras duas".

**Correção, de 0 a 5.** Distingue zero de falta (2). Compara o mesmo grupo (1). A mensagem aceita zero como resposta (1). Pergunta pelo obstáculo em vez de cobrar (1).
:::

**Um degrau acima.** Quem é principal pede a lista de quem deveria mandar antes de discutir a qualidade do que chegou, e pergunta quem a mantém. Uma diretora nota quem carrega o custo: a loja digita, a central colhe o benefício. Se quer dado completo, ela paga por ele, com um tablet que funciona e cinco minutos na escala de Denise.

## O painel que quase ninguém abriu
A rede de saúde MetroHealth, em Cleveland, deu a cada profissional de atenção primária um painel com os seus pacientes e as pendências de cada um. Estava a um clique, dentro do prontuário. Houve treinamento presencial e lembrete mensal. O sistema também contava quantas vezes cada pessoa o abria.

Em cinco meses, 31 dos 120 profissionais nunca abriram o painel. A mediana foi de **duas** visitas. Uma pessoa abriu 222 vezes. E as visitas não tiveram relação com a melhora dos indicadores: correlação de 0,06 para o rastreio de câncer, com intervalo de $-0{,}13$ a $0{,}25$, e de $-0{,}05$ para diabetes [@twohig2019].

O próprio grupo aponta as limitações. Cinco meses é pouco, e ninguém mediu as visitas de enfermeiras e gestoras, que talvez fizessem o trabalho. Com 120 pessoas, uma relação fraca passaria despercebida. O que o estudo derruba é a promessa forte: publicar o dado não é suficiente para mudar o cuidado.

Um segundo estudo ajuda a entender o porquê. Natasha Alvarado e colegas acompanharam um painel de qualidade em cinco organizações de saúde inglesas, com 148,5 horas de observação e registros de acesso. Ele tinha sido desenhado **com** quem o usaria. Nos lugares que já tinham equipe de apoio e relatórios próprios, o painel ficou de lado. Um dos motivos: os dados dele eram menos atuais do que os do sistema local [@alvarado2021]. As pessoas compararam prazos e escolheram o melhor. O registro de acessos mostraria "baixa adesão". A observação mostrou uma decisão sensata.

## Por que se produz dado que ninguém usa
Se tanto dado fica parado, por que se pede mais? Martha Feldman e James March responderam em 1981, em um artigo que lemos só no resumo. As organizações colhem mais informação do que usam e continuam pedindo. Uma teoria simples da decisão, como a do teorema de "A ideia", não prevê isso. Para os dois, o uso da informação está preso a normas sociais, que o tornam muito simbólico [@feldman1981]. A tradução para o escritório é da aula: pedir um relatório mostra que a pessoa é cuidadosa, mesmo que ninguém o leia.

A tese de Alexander Kroll, na Universidade de Potsdam, mediu algo vizinho. Ele enviou questionários a 954 gestoras e gestores de cidades alemãs, com 29,8% de resposta, e perguntou o que usavam no dia a dia para decidir. Em uma escala de 1 a 7, as conversas internas tiraram 5,01. Os relatórios de desempenho, 3,49. Dentro dos relatórios, os dados de resultado para a população ficaram em último lugar, com 2,54 [@kroll2012, p. 85]. Outra descoberta é uma pista de projeto: quem participou cedo da construção da medida tendia a usá-la mais depois [@kroll2012, p. V].

São respostas sobre si mesmas, de uma administração específica, e a correlação não prova que participar cause o uso. Ainda assim, juntas, as duas leituras sugerem perguntas para a tabela de brindes.

| Suspeita | Sinal | O que fazer |
|---|---|---|
| Ninguém mais precisa | Quem pediu mudou de área | Combinar a data de desligar |
| Serve de prova, e não de guia | Só é aberta em auditoria ou no fim do ano | Manter barata, com a frequência certa |
| Serve de enfeite | Aparece na apresentação, e a decisão veio antes | Conversar com quem apresenta |
| A pessoa decide por outra fonte | "Eu ligo para o Valdir" | Aprender com Valdir o que falta na tabela |

::: debate Então medir uso é inútil?
**A favor de medir.** O registro de acessos custa quase nada e acha tabela morta. Sem ele, a fila de consertos obedece a quem reclama mais alto.

**Contra.** Abertura vira meta, e a equipe passa a enviar lembretes para subir o número. O dado aberto uma vez por ano, na investigação de um acidente, parece lixo.

**Onde cada um tem razão.** O registro serve para **abrir a conversa** sobre as pontas: o que ninguém abre e o que todos abrem. Ele não serve para dar nota. Ausência de acesso é uma pergunta. Presença de acesso também.
:::

## E quando a informação a tempo vale pouco
Esta aula defendeu o prazo com casos escolhidos. Honestidade pede o contrário.

Gérard Cachon e Marshall Fisher calcularam quanto uma cadeia de abastecimento ganha quando o fornecedor passa a enxergar as vendas de cada loja. Pelo resumo, o ganho médio foi de 2,2% do custo, com máximo de 12,1%. Cortar quase pela metade o tempo de entrega das mercadorias rendeu 21%. Reduzir o tamanho dos lotes, 22% [@cachon2000]. O modelo supõe procura estável e lojas iguais, o caso em que o pedido de sempre já conta quase tudo. Nesse mundo, o caminhão mais rápido vence o dado mais rápido.

No polo oposto está um mercado de peixe. Robert Jensen estudou a chegada do telefone celular à costa de Kerala, na Índia, entre 1997 e 2001. Pelo resumo, a adoção do aparelho por pescadores e atacadistas veio com queda forte na diferença de preços entre mercados, fim do desperdício e ganho para quem vende e para quem compra [@jensen2007].

O contraste ajuda a prever onde o prazo vale, e a explicação a seguir é da aula. No peixe, o produto estraga, a procura varia de um mercado para outro e **ainda dá para mudar de destino**. No abastecimento estável, o pedido de amanhã se parece com o de ontem. Antes de prometer retorno, faça três perguntas: algo se perde se esperar? A resposta muda de um dia para o outro? A pessoa ainda pode agir de outro jeito? Três "sim" justificam investimento. Um "não" já pede cautela.

Uma revisão de doze anos de artigos sobre o valor da informação em cadeias de abastecimento confirma que o tema está mal coberto: quase tudo compara ter e não ter o dado, e o efeito do prazo foi pouco estudado [@nguyen2018, p. 1].

## Quem perde quando o dado vira meta
**Quem digita.** Exigir a lista mais cedo empurra trabalho para a noite de Lúcia. A meta melhora no painel da equipe central, e o custo aparece longe dali. Pergunte sempre quem vai trabalhar em outro horário para o número subir.

**Quem é difícil de contar.** Um peso por volume põe a loja do centro no topo e as lojas de bairro no fim. Está certo para o forno e errado para o bairro que ficou sem pão. Sempre que ponderar, escreva quem ficou com peso pequeno e dê a esse grupo um piso.

**Quem é observado.** Medir uso é registrar o que pessoas fizeram, com nome e hora. A lei brasileira de proteção de dados manda limitar o tratamento ao mínimo necessário para uma finalidade informada, e a mesma lista de princípios define a qualidade do dado como exatidão, clareza, relevância e atualização **de acordo com a necessidade e a finalidade** [@lgpd, art. 6º]. O texto legal chegou à mesma ideia de Wang e Strong. Para saber se uma tabela é usada, conte por equipe e por mês. Uma lista de quem não abriu o painel é outra coisa: é vigilância de trabalho, e pede outra conversa. Isto não é parecer jurídico; consulte a pessoa encarregada de proteção de dados.

## O que a evidência sustenta hoje
| Afirmação | Força | Por quê |
|---|---|---|
| Atraso pode ter efeito grave quando há ação esperando | boa, em um contexto | experimento natural na Inglaterra |
| Média de atraso engana quando a perda é um degrau | provada | demonstração em "Preveja" |
| A completude média esconde grupos | boa | registros nacionais, muitos municípios |
| Abrir o painel não garante melhora | moderada | um estudo pequeno, reforçado por observação |
| Avisar sobre a qualidade melhora a escolha | incerta | estudos discordam |
| Participar da criação da medida aumenta o uso | sugestiva | questionário, correlação |
| Mais frequência nem sempre é mais frescor | provada no modelo | fila simples, premissas fortes |

# agora
## As duas primeiras semanas
A conta da primeira passada pôs quatro tabelas em ordem. Em uma empresa real são quatrocentas, e ninguém tem as decisões anotadas. Este plano cabe em dez dias de trabalho de uma pessoa, e os tempos são sugestão da aula.

1. **Dia 1: corte.** Tire do registro de acessos as vinte tabelas mais lidas e as vinte nunca lidas em noventa dias. O resto espera.
2. **Dias 2 a 5: conversas.** Faça o roteiro de meia hora com quem usa as dez primeiras. Escreva a última decisão de cada uma.
3. **Dia 6: relógios.** Para cada decisão, registre a hora limite e o quanto é "inteira o suficiente". Comece a guardar, todo dia, a hora em que essa condição foi cumprida.
4. **Dia 7: passado.** Recalcule os últimos noventa dias com a régua nova. É aqui que a meta "cumprida" vira 70%.
5. **Dia 8: plano B.** Para cada dado com prazo, escreva o que se faz sem ele, e quanto isso costuma errar.
6. **Dia 9: as nunca lidas.** Pergunte a quem pediu. Proponha uma data de desligar, com aviso e com volta.
7. **Dia 10: uma página.** Três decisões, três medidas, um conserto escolhido e um recusado, com o motivo.

O passo 6 pede cuidado. Uma tabela sem leitura em noventa dias pode servir ao fechamento anual, a uma auditoria ou a uma obrigação de guarda. Desligue o **processo** antes de apagar o **dado**, deixe um aviso no lugar e espere um ciclo completo do negócio. A guarda e o descarte têm regras próprias, e a pergunta passa por jurídico e pela pessoa encarregada de dados.

## Como ordenar os consertos sem se enganar
A fila da primeira passada usou decisões vezes taxa de falha. A conta completa tem mais dois fatores, que vieram do teorema e do forno:

$$ \text{perda por mês} = \text{decisões} \times \text{taxa de falha} \times \text{chance de mudar a escolha} \times \text{custo do erro} $$

O terceiro fator é o que separa a tabela aberta da tabela usada. O quarto é o que impede mil decisões miúdas de passarem na frente de uma grande. Nenhum dos dois será conhecido com precisão. Escreva uma faixa, faça a conta nas duas pontas e veja se a ordem muda. Se não mudar, pare de discutir a precisão e comece o conserto. Se mudar, você descobriu a pergunta que vale investigar.

| Tabela | Decisões | Falha | Chance de mudar | Custo do erro | Perda por mês |
|---|---|---|---|---|---|
| Encomendas | 300 | 30% | 90% | 40 pães | 3.240 |
| Estoque | 60 | 40% | 50% | 500 pães | 6.000 |
| Clima | 300 | 2% | 5% | 40 pães | 12 |
| Brindes | 0 | 50% | ? | ? | 0 |

Com esses números inventados, estoque passa encomendas. A ordem da primeira passada supunha decisões iguais, e avisava isso.

## Quando não usar
- **Dado para explorar.** Quem procura uma pergunta nova não tem hora nem decisão. Medir serventia ali mata a curiosidade. Meça se foi possível encontrar e entender o dado.
- **Obrigação legal.** O relatório ao regulador vale pela entrega no prazo e pela exatidão, mude ou não alguma escolha interna.
- **Equipe de três pessoas.** Se Priscila e Genaro se veem todo dia, a conversa é o indicador.
- **Dado que protege alguém.** O registro de violência com cinco acessos por ano não compete com o de vendas. Número de usos não mede importância.

## Exercícios, do básico à qualificação

::: exercicio 1. Quatro relógios
Uma escola fecha a frequência do mês no último dia útil, promete publicá-la até o dia 5 e a publica no dia 4. A coordenadora liga para as famílias de quem faltou muito, e faz isso no dia 2, porque no dia 3 começam as provas. Calcule ou descreva idade, demora, pontualidade e serventia.
:::

::: solucao
A demora é de quatro dias para a última aula do mês e de mais de trinta para a primeira. A idade, no dia 4, vai de quatro a trinta e quatro dias, conforme a falta. A pontualidade é perfeita: entregou um dia antes da promessa. A serventia é zero: no dia 2 a lista não existia. A escola pode comemorar o prazo e a coordenadora, trabalhar no escuro. O conserto barato não é acelerar o fechamento. É entregar, no dia 1, uma parcial até o dia 25, que já aponta quem faltou muito.
:::

::: exercicio 2. Que medida combina?
Escolha entre atraso médio, parte das decisões a tempo e percentil 95 do atraso: (a) motoristas parados no pátio esperando a rota; (b) envio da lista de alergias para a cozinha do hospital às 10h; (c) aviso de vazamento de gás.
:::

::: solucao
(a) Atraso médio, ou o total de horas paradas: cada minuto custa mais ou menos igual, e vale a reta do teorema. (b) Parte das decisões a tempo: depois das 10h a comida já saiu. Some uma condição de inteireza de 100%, porque uma alergia faltando pesa mais que todas as outras presentes. (c) Percentil 95, e o pior caso ao lado: a perda acelera com o tempo, e a média esconde o único aviso que demorou uma hora.
:::

::: exercicio 3. Folga ou plano B
Cada minuto de folga custa meio pão. Um dia sem lista custa 120 pães, ou 40 com plano B. A chance de atraso cai com a folga: 30% sem folga, 18% com 10 minutos, 8% com 20, 3% com 30 e 2% com 40. Ache a melhor folga sem e com plano B.
:::

::: solucao
| Folga | Sem plano B | Com plano B |
|---|---|---|
| 0 | 36,0 | 12,0 |
| 10 | 26,6 | 12,2 |
| 20 | 19,6 | 13,2 |
| 30 | 18,6 | 16,2 |
| 40 | 22,4 | 20,8 |

Sem plano B, a melhor folga é de 30 minutos. Com ele, é nenhuma. O custo cai de 18,6 para 12,0 e ninguém precisou encomendar mais cedo. A ordem das perguntas importa: quem define a folga antes de perguntar pelo plano B compra segurança que não precisava.
:::

::: exercicio 4. Prove
Uma equipe quer resumir a semana pelo **pior** atraso. Mostre que, para uma perda em degrau, o pior atraso também não é suficiente. Dê duas semanas com o mesmo pior atraso e perdas diferentes.
:::

::: solucao
Semana A: quatro dias adiantados e um com 20 minutos de atraso. Semana B: cinco dias com 20 minutos de atraso. O pior atraso é 20 nas duas. Com o degrau, a perda é de 1 dia na primeira e de 5 na segunda. Logo não existe função do pior atraso que devolva a perda. Pelo mesmo caminho, nenhum percentil isolado serve, com uma exceção: saber **em que percentil** está a hora limite. Essa é outra forma de dizer "parte dos dias a tempo".
:::

::: exercicio 5. O experimento que ninguém planejou
Nos 90 dias do trimestre, a lista atrasou em 27. Nesses dias sobraram, em média, 118 pães; nos outros, 31. A gerente conclui: "o atraso custa 87 pães por dia". Dê dois motivos para desconfiar e um jeito de melhorar a comparação.
:::

::: solucao
Primeiro motivo: causa comum. Vésperas de feriado têm mais encomendas, o que atrasa a lista, e venda mais incerta, o que aumenta a sobra mesmo com lista. Segundo: adaptação. Se Genaro percebe às 5h50 que a lista não vem, liga para o centro, e a sobra observada já inclui o plano B. O custo sem nenhuma reação seria maior.

Para melhorar, compare cada dia de atraso com dias sem atraso do mesmo dia da semana, tirando feriados. Se o atraso veio de uma falha sem relação com a venda, como uma queda de energia no servidor, separe esses dias: eles são o melhor experimento. É a lógica do estudo inglês, em que o acaso escolheu as regiões.
:::

## Um caso de qualificação: um conserto, três tabelas
::: exercicio 6. A rede Vila Serena
Vila Serena, fictícia, tem 12 postos de saúde e dinheiro para um conserto neste semestre. A secretária quer um "índice geral de qualidade dos dados" acima de 95% e uma recomendação de duas páginas. Os fatos, inventados:

- **Estoque de vacinas.** Serve para decidir, às 7h, que posto recebe reforço. Esteve pronto a tempo em 48 dos últimos 60 dias. Em cada dia de atraso, cerca de 30 famílias voltaram para casa sem vacina. O motorista diz que, quando a lista não vem, ele liga para "os dois postos de sempre".
- **Crianças com vacina atrasada.** Lista semanal, pronta a tempo em 57 de 60 semanas. Tem 960 das 1.000 crianças esperadas, completude de 96%. As 40 que faltam são todas do posto rural, que atende 50.
- **Painel da direção.** Atualizado todo dia, sem uma falha. Foi aberto 22 vezes no último mês, sempre pelo mesmo programa automático que gera um PDF.
- **Quem digita.** No posto rural, uma técnica de enfermagem atende, vacina e digita à noite, em casa, porque a internet do posto cai.

Escreva a resposta. Trate destes pontos: (1) o que o índice esconderia; (2) o que os números de prazo permitem afirmar; (3) qual tabela consertar e como; (4) o que fazer com o painel; (5) quem paga a conta do conserto.
:::

::: solucao Uma resposta defensável, comentada
**(1) O índice.** A média simples dos três indicadores (80%, 96% e 100%) dá 92%. Se o estoque subir de 80% para 89%, a média chega aos 95% da meta sem que ninguém olhe para o posto rural. O índice premia o conserto que mais mexe na média, e não o que mais mexe na vida de alguém. E a completude de 96% esconde que o posto rural tem 10 de 50 crianças na lista, **20%**. Recuse o índice com uma alternativa pronta: três frases, uma por decisão, cada uma com a pior condição.

**(2) O prazo.** 48 de 60 é 80%, com faixa de 68% a 88%. Dá para afirmar que o problema é real e não é raro. Não dá para dizer que piorou ou melhorou no mês. 57 de 60 semanas é bom, e responde à pergunta errada: a lista chega a tempo sem as crianças que mais precisam dela.

**(3) A escolha.** Em sessenta dias, os doze atrasos do estoque afetaram perto de 360 visitas. A falta do posto rural afeta 40 crianças, toda semana. Os dois números não se somam: uma visita perdida costuma ser remarcada; uma criança fora da lista não é procurada por ninguém. A resposta defendida aqui é **consertar o registro rural** e dar ao estoque um plano B imediato. O motorista já tem um. Falta escrevê-lo, trocar "os dois postos de sempre" por uma lista de estoque mínimo e fazer a ligação às 6h40. Custo quase zero. O dinheiro vai para o posto rural: aplicativo que guarda sem internet, e horas pagas de digitação.

**(4) O painel.** Vinte e duas aberturas por um programa são zero decisões humanas. Pergunte a quem recebe o PDF qual foi a última escolha que ele mudou. Sem resposta, passe para semanal, com data para desligar.

**(5) A conta.** A técnica já paga pela falha, com a própria noite. Um conserto que exija mais digitação dela melhora o número e piora o trabalho. A recomendação inclui horas dentro do expediente e a conferência da lista com as agentes comunitárias, que conhecem as famílias.

**Outra resposta também se sustenta:** consertar o estoque primeiro, se a busca ativa das 40 crianças puder começar amanhã, a pé, com um caderno. A lista resolvida em papel por uma pessoa vale mais que um sistema em agosto. O que não se sustenta é escolher pelo índice, ou tratar as 40 como 4%.

**O que mudaria a conclusão.** Saber quantas das 360 visitas voltaram na mesma semana. Saber se as 40 crianças estão mesmo atrasadas ou só não registradas.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Índice | Calcula e aceita | Recusa a média | Mostra que caminho barato a meta incentiva |
| Completude | Repete 96% | Acha o posto rural | Traduz em 20% e pergunta por que falta |
| Incerteza | Trata 80% como exato | Dá uma faixa | Separa o que os dados afirmam do que não afirmam |
| Decisão | "Melhorar tudo" | Escolhe uma | Escolhe, dá plano B à outra e diz o que mudaria a escolha |
| Pessoas | Não aparecem | Cita a técnica | Redesenha o trabalho dela em vez de cobrar |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Dizer a hora da decisão a quem produz o dado muda o prazo, sem mudar a tecnologia?

**Método.** Introdução escalonada. Reúna de 12 a 20 conjuntos de dados de uma organização, cada um com decisão conhecida. Sorteie a ordem em que cada equipe recebe uma ficha com a decisão, a hora e o efeito do último atraso. A cada duas semanas, mais um grupo recebe. Quem ainda não recebeu serve de comparação.

**Dado.** Hora diária em que a condição "inteira o suficiente" foi cumprida, por dezesseis semanas. Um diário curto de quem decide: usou, não usou, o que fez.

**Análise.** Compare a parte dos dias a tempo antes e depois, com efeito para cada conjunto e para cada semana. Declare antes qual diferença seria relevante. Com poucos conjuntos, só efeitos grandes aparecem: calcule o menor efeito detectável antes de começar.

**Ameaças à validade.** Equipes conversam, e a ficha vaza para quem ainda não a recebeu. Medir com diário já muda o comportamento. Quem aceita participar pode ser quem já cuidava do prazo. E a melhora pode vir de empurrar trabalho para outra hora: pergunte isso no diário.

**Ética.** Meça conjuntos de dados, e não pessoas. Combine por escrito que nada será usado em avaliação de desempenho.

# lembrar
## O que está em disputa hoje
**Qualidade é do dado ou do uso?** Wang e Strong defenderam que boa parte dela depende da tarefa. A objeção prática é séria: quem mantém mil tabelas não consegue medir mil usos, e a mesma tabela serve a decisões que ainda não existem. Pipino, Lee e Wang já separavam medidas que dependem da tarefa das que não dependem [@pipino2002, p. 211]. A posição desta aula é que as gerais servem de triagem e as ligadas ao uso servem de decisão. Se faltar tempo, sacrifique as gerais nas tabelas que têm um Genaro.

**Quem consome é um modelo.** Quando a máquina decide, some a pessoa que reclamaria às 6h05. Um experimento com 19 algoritmos sujou de propósito os dados em seis dimensões e mediu a queda. O efeito mudou conforme a dimensão, a tarefa e o algoritmo [@mohammed2022, p. 44]. A sujeira era artificial, e uma dimensão por vez, o que os autores declaram. Por enquanto, não há tabela que diga "completude de 95% é suficiente para um modelo". A saída é a mesma da padaria: teste com a decisão, e não com o dado. O assunto continua em [aula:slomodelo].

**Rápido ou regular?** O boletim de vigilância prefere um atraso estável. O forno prefere um atraso curto. A escolha depende de haver estimativa: com plano B bom, a regularidade vale mais; sem ele, vale a rapidez.

## Três perguntas abertas e como investigar cada uma
::: aberto Quanto vale a pontualidade de um dado?
**Por que está aberta:** a revisão de Nguyen Quoc Viet e colegas, com artigos de 2006 a 2017, diz que o efeito do prazo da informação foi pouco estudado [@nguyen2018, p. 1]. A busca desta aula achou modelos, como o da tese de Heung-Kyu Kim sobre informação compartilhada com atraso [@kim2003], e poucas medições.
**Método:** aproveitar falhas acidentais, como no caso inglês, em empresas que guardam a hora de chegada de cada dado.
**Dado:** hora de entrega, decisão tomada e resultado, por pelo menos cem dias.
**Ameaça:** o atraso pode ter a mesma causa que o resultado ruim.
**O que mudaria a conclusão:** se os dias de atraso tiverem resultado igual aos demais, depois de comparados por dia da semana, o prazo era costume.
:::

::: aberto A etiqueta de qualidade ajuda ou atrapalha?
**Por que está aberta:** Fisher e colegas a recomendam para parte do público [@fisher2003]; Price e Shanks não viram mudança na escolha e viram decisões mais lentas [@price2011].
**Método:** experimento com três versões do mesmo aviso: uma nota, uma palavra e uma instrução do que fazer.
**Dado:** escolha, tempo e acerto, com pessoas que decidem isso no trabalho.
**Ameaça:** no laboratório ninguém tem o forno aceso.
**O que mudaria a conclusão:** se a instrução vencer a nota em acerto sem custar tempo, o problema era o desenho da etiqueta.
:::

::: aberto Que parte das tabelas de uma empresa sustenta alguma decisão?
**Por que está aberta:** não encontramos, nesta busca, um estudo revisado que tenha contado tabelas sem uso e seguido o que aconteceu ao desligá-las. Há textos de fornecedores, que vendem a solução.
**Método:** sortear tabelas, e não escolher as suspeitas; entrevistar quem as abriu; subir os seis degraus.
**Dado:** último acesso, última decisão, custo mensal.
**Ameaça:** as pessoas lembram melhor do uso do que do desuso.
**O que mudaria a conclusão:** se quase toda tabela sorteada tiver uma decisão conhecida, a preocupação desta aula é exagero.
:::

## Leve isto para a segunda-feira
Escolha **um** dado que a sua equipe entrega e leve cinco perguntas em um papel:

1. Quem decide o quê com ele, e a que horas não dá mais para esperar?
2. O que essa pessoa faz quando ele não chega?
3. Quanto precisa estar lá para servir, e que parte pesa mais?
4. Nos últimos trinta dias, em quantos ele estava lá, assim, naquela hora?
5. Quem trabalha em outro horário para esse número subir?

Se você só puder fazer uma coisa, faça a segunda pergunta. Ela mostra o plano B que já existe, o valor do dado e a pessoa com quem você deveria estar falando.
