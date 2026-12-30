# ideia
## Vazão útil é a medida que decide
Um serviço cheio pode estar ocupadíssimo e não ajudar ninguém. Por isso a conversa sobre descarte começa separando duas medidas.

::: definicao Vazão e vazão útil
**Vazão** é quanto trabalho passa pelo serviço por segundo. **Vazão útil** (*goodput*) é a parte que termina certa e dentro do prazo de quem pediu.
:::

A biblioteca de engenharia da Amazon usa essa distinção e descreve o teste ideal: conforme a carga oferecida passa da capacidade, a vazão útil chega a um patamar e fica ali, plana [@awsshed2019]. O serviço sem proteção faz o contrário. A espera passa do prazo do cliente, o trabalho fica pronto tarde demais, e a vazão útil cai enquanto o processador segue em 100%.

::: definicao Descarte, degradação e controle de admissão
**Controle de admissão** é a decisão, na porta, de aceitar ou não um pedido. **Descarte** é responder não a uma parte do trabalho para proteger o resto. **Degradação** é responder sim com um resultado mais barato.
:::

As três atacam lados diferentes da mesma desigualdade. A sobrecarga acontece quando a demanda vezes o custo médio passa da capacidade: $\lambda\,\bar c > C$. Descartar reduz $\lambda$. Degradar reduz $\bar c$. Comprar máquina aumenta $C$. A lista de Meza e coautores, na Meta, acrescenta uma quarta opção honesta, não fazer nada, com impacto muito alto para as pessoas [@meza2023, p. 609].

## Uma ideia com três origens
**Sistemas operacionais.** Mogul e Ramakrishnan mostraram um computador que, com pacotes de rede demais, passa o tempo todo atendendo interrupções e não termina nada. Ele não está travado, mas a vazão vai a zero. Eles chamaram isso de *receive livelock* [@mogul1996]. O trabalho mais prioritário para a máquina, receber, era o menos útil para as pessoas.

**Servidores web.** Welsh, em sua tese de doutorado em Berkeley, pôs um controle de admissão em cada fila interna do servidor e fez dele um laço de retorno: mede o percentil 90 do tempo de resposta e ajusta a entrada para ficar na meta. No teste mais duro, a carga pula de 3 para 1.000 clientes. Sem controle, a espera cresce sem parar. Com controle, há um aumento pequeno e a espera se estabiliza [@welsh2002, p. 154-156].

**Controle automático.** Klein, Maggio, Årzén e Hernández-Rodriguez deram nome à degradação contínua: *brownout*, a queda de tensão que deixa a lâmpada fraca em vez de apagada. Um número entre 0 e 1, o regulador, diz com que frequência a parte opcional da página é calculada. Um controlador mexe nele para manter a latência na meta [@klein2014, p. 1-2 do PDF].

Repare que cada origem escolheu um sinal: ciclos gastos, percentil do tempo de resposta, latência máxima. A escolha do sinal é metade do projeto, e volta na parte das linhas.

Welsh acrescenta uma distinção de Brewer e Fox que organiza o resto. A **colheita** é a parte dos dados que entra na resposta. O **rendimento** é a chance de haver resposta [@welsh2002, p. 45]. Descartar gasta rendimento. Degradar gasta colheita. Na manhã de 11 de setembro de 2001, a CNN trocou a primeira página por uma que cabia em um só pacote de rede: colheita quase zero para salvar o rendimento, e tudo feito à mão [@welsh2002, p. 45]. O mesmo trecho lembra o limite: muitos serviços não têm um botão de qualidade. Um correio eletrônico "de qualidade menor" não quer dizer nada, e recusar é o nível mais baixo que lhe resta.

## Importância não é urgência, e nenhuma das duas é custo
Três propriedades de um pedido se misturam na conversa.

| Propriedade | Pergunta | Exemplo que separa |
|---|---|---|
| Importância | Que dano causa não atender? | Pagar salário: alta |
| Urgência | Em quanto tempo a resposta perde o valor? | Sugestão enquanto a pessoa digita: décimos de segundo |
| Custo | Quanto da capacidade consome? | Relatório de um ano: alto |

O capítulo do Google sobre sobrecarga insiste no primeiro par com esse exemplo: sugestões de busca durante a digitação podem ser descartadas à vontade e, ainda assim, exigem latência baixíssima. O mesmo texto usa quatro classes de importância e relata que elas bastaram para quase todos os serviços; a classe viaja com o pedido e é herdada pelas chamadas que ele provoca [@forero2016]. O WeChat faz igual com outra forma: uma tabela com algumas dezenas de ações priorizadas, e tudo o que não está nela cai na classe mais baixa [@zhou2018, p. 6].

A escolha do padrão é uma decisão política disfarçada. No Google, o padrão dos pedidos de produção é a segunda classe mais alta. No WeChat, é a mais baixa. O primeiro protege quem esqueceu de classificar. O segundo obriga cada equipe a justificar a prioridade.

# imagine
## O gerador do prédio esconde três coisas
A analogia acerta no essencial: a lista foi feita antes, e o que se apaga foi escolhido. Mas o prédio facilita o que o software complica.

**No prédio, desligar é de graça.** A piscina apagada não gasta nada. Um pedido recusado gasta: alguém leu a mensagem, conferiu a identidade, escreveu a recusa. Com muita recusa, a própria recusa vira o trabalho.

**A piscina não insiste.** Pessoas e programas recusados tentam de novo.

**A luz da escada não depende do salão de festas.** No software, o pagamento pode chamar um serviço que foi classificado como opcional por outra equipe. A lista só vale se a prioridade acompanhar o pedido até o último serviço.

# preveja
## O que costuma surpreender
Não encontramos estudo sobre os palpites de quem prevê o efeito de um descarte. Estas são surpresas que a conta mostra.

**Descartar ao acaso parece justo e pode ser desastroso.** Se cada tarefa precisa de duas chamadas ao mesmo serviço cheio, e ele recusa metade ao acaso, só um quarto das tarefas sai inteira. Os autores do sistema do WeChat chamam o fenômeno de **sobrecarga subsequente** e dão esse exemplo [@zhou2018, p. 4].

**A mediana melhora quando o serviço piora.** Com 60% dos pedidos recusados em um milésimo de segundo, a mediana do tempo de resposta fica ótima. Ela mede recusas. A Amazon alerta para não misturar a latência das recusas com a dos atendidos [@awsshed2019].

**O descarte pode impedir a ajuda de chegar.** Se as máquinas novas entram quando o processador passa de 70% e o descarte começa nos mesmos 70%, o processador nunca passa, e nenhuma máquina entra. O alerta é do mesmo texto [@awsshed2019]; os 70% são um exemplo nosso.

# rodar
## Quanto custa dizer não
O programa curto supõe que recusar é grátis. Vamos cobrar. Atender custa 10 ms de processador, e a máquina tem 1.000 ms por segundo. Toda recusa custa $r$.

::: teorema A recusa come a capacidade
Se atender custa $s$, recusar custa $r<s$, a capacidade é $C$ e chegam $\lambda$ pedidos por segundo com $\lambda s>C$, a vazão útil máxima é $\max\{0,\ (C-r\lambda)/(s-r)\}$. Ela chega a zero quando $\lambda = C/r$.
:::

::: demonstracao
Se $g$ são atendidos, $\lambda-g$ são recusados, e o gasto é $gs+(\lambda-g)r\le C$. Isolando, $g\le (C-r\lambda)/(s-r)$. Quando $r\lambda\ge C$, as recusas sozinhas consomem tudo.
:::

```python rodar
def util(chegam, atender=10, recusar=1, capacidade=1000):
    if chegam * atender <= capacidade:
        return chegam
    return max(0, (capacidade - recusar * chegam) / (atender - recusar))


print("chegam por segundo:   100   150   200   500  1000")
for recusar in (0.1, 1, 5):
    linha = "".join(f"{util(c, recusar=recusar):6.0f}" for c in (100, 150, 200, 500, 1000))
    print(f"recusa custa {recusar:>3} ms: {linha}")
```

A última linha explica por que recusar cedo importa tanto. Quem recusa depois de autenticar, ler o corpo e abrir uma transação gasta talvez metade do custo total. Com o dobro da carga, a vazão útil é zero: o serviço passa o segundo inteiro recusando com capricho. O capítulo do Google relata esse fim, um serviço sobrecarregado cuja maior parte do processador é gasta recusando [@forero2016].

## Quando o cliente também se segura
A saída é não deixar o pedido chegar. No esquema que o Google descreve, cada cliente guarda, dos últimos dois minutos, quantos pedidos tentou e quantos o serviço aceitou. Enquanto as tentativas forem menos de $K$ vezes os aceitos, tudo passa. Além disso, o cliente recusa localmente uma parte [@forero2016].

::: teorema O freio no cliente cria um piso
Se os clientes, juntos, só enviam até $K$ vezes o que é aceito, então, com qualquer excesso grande o bastante, o serviço em equilíbrio atende $g = C/(s+(K-1)r)$, um valor que não depende de $\lambda$.
:::

::: demonstracao
Em equilíbrio chegam $Kg$ pedidos: $g$ são atendidos e $(K-1)g$ recusados. O gasto é $gs+(K-1)gr=C$. Isolando $g$ sai a fórmula, sem $\lambda$.
:::

Com $K=2$, há uma recusa por atendimento, que é o que o texto do Google relata [@forero2016]. Com $s=10$ e $r=1$, a vazão útil fica em 90,9 por segundo, com mil ou com um milhão de tentativas. Sem o freio, mil tentativas levavam a zero. Com $K=1{,}1$ o piso sobe para 99, e o preço é demorar mais a perceber que o serviço melhorou, porque quase ninguém bate na porta.

```svg alt="Gráfico de vazão útil contra chegada, de 100 a 1000 por segundo. Sem freio no cliente, a linha desce reta de 100 até zero. Com freio, ela desce até 91 e fica plana." legenda="Eixo horizontal: pedidos que chegam por segundo. Vertical: pedidos atendidos. Compare o fim das duas linhas."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M60 30V210H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M60 60H380" stroke="#32404f" stroke-width="1.5" stroke-dasharray="4 5"/><text x="50" y="65" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><text x="50" y="215" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><path d="M60 60L380 210" stroke="#fb8b8b" stroke-width="4"/><path d="M60 60L92 74H380" fill="none" stroke="#34d399" stroke-width="4"/><text x="376" y="98" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">com freio: 91</text><text x="176" y="164" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">só recusando</text><text x="60" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">100</text><text x="380" y="234" font-size="15" fill="#a9b7c6" text-anchor="end">1.000 por segundo</text></svg>
```

## Uma tarefa, várias chamadas
Agora o caso do WeChat. Uma tarefa precisa de $m$ chamadas ao serviço cheio, e todas têm de dar certo. O serviço recebe o dobro do que aguenta.

```python rodar
def ao_acaso(m, cabem=100, desiste=False):
    tarefas = 2 * cabem / m
    menor, maior = 0, 1
    for _ in range(60):
        passa = (menor + maior) / 2
        chamadas = tarefas * (sum(passa**i for i in range(m)) if desiste else m)
        menor, maior = (passa, maior) if passa * chamadas < cabem else (menor, passa)
    return tarefas * passa**m


for m in (1, 2, 3, 4):
    print(
        f"{m} chamadas: ao acaso {ao_acaso(m):5.1f}, desistindo no primeiro não {ao_acaso(m, desiste=True):5.1f}, coerente {100 / m:5.1f}"
    )
```

Com duas chamadas, o acaso entrega 25 tarefas onde caberiam 50. É o exemplo do artigo. Se a tarefa desiste no primeiro não, sobra lugar para as outras, e o número melhora para 38. **Coerente** quer dizer que quem foi aceito uma vez é aceito nas seguintes. Quanto mais chamadas, maior a distância: com quatro, 3 contra 25.

```svg alt="Duas colunas com quatro tarefas de duas chamadas cada. Nas duas, quatro das oito chamadas passam. Ao acaso, só a tarefa 3 tem as duas chamadas aceitas. Na coerente, as tarefas 1 e 3 têm as duas aceitas." legenda="Cada linha é uma tarefa com duas chamadas. Os dois lados aceitam quatro chamadas de oito; conte quantas linhas ficam inteiras."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M200 14V246" stroke="#32404f" stroke-width="2"/><text x="100" y="30" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">ao acaso</text><text x="18" y="70" font-size="15" fill="#a9b7c6">tarefa 1</text><rect x="92" y="46" width="40" height="34" rx="6" fill="#34d399"/><path d="M103 64l7 8 12-17" fill="none" stroke="#14181d" stroke-width="3.5"/><rect x="142" y="46" width="40" height="34" rx="6" fill="#fb8b8b"/><path d="M154 55l16 16m0-16l-16 16" fill="none" stroke="#14181d" stroke-width="3.5"/><text x="18" y="114" font-size="15" fill="#a9b7c6">tarefa 2</text><rect x="92" y="90" width="40" height="34" rx="6" fill="#fb8b8b"/><path d="M104 99l16 16m0-16l-16 16" fill="none" stroke="#14181d" stroke-width="3.5"/><rect x="142" y="90" width="40" height="34" rx="6" fill="#34d399"/><path d="M153 108l7 8 12-17" fill="none" stroke="#14181d" stroke-width="3.5"/><text x="18" y="158" font-size="15" fill="#a9b7c6">tarefa 3</text><rect x="92" y="134" width="40" height="34" rx="6" fill="#34d399"/><path d="M103 152l7 8 12-17" fill="none" stroke="#14181d" stroke-width="3.5"/><rect x="142" y="134" width="40" height="34" rx="6" fill="#34d399"/><path d="M153 152l7 8 12-17" fill="none" stroke="#14181d" stroke-width="3.5"/><text x="18" y="202" font-size="15" fill="#a9b7c6">tarefa 4</text><rect x="92" y="178" width="40" height="34" rx="6" fill="#fb8b8b"/><path d="M104 187l16 16m0-16l-16 16" fill="none" stroke="#14181d" stroke-width="3.5"/><rect x="142" y="178" width="40" height="34" rx="6" fill="#fb8b8b"/><path d="M154 187l16 16m0-16l-16 16" fill="none" stroke="#14181d" stroke-width="3.5"/><text x="100" y="244" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">1 tarefa inteira</text><text x="300" y="30" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">coerente</text><text x="218" y="70" font-size="15" fill="#a9b7c6">tarefa 1</text><rect x="292" y="46" width="40" height="34" rx="6" fill="#34d399"/><path d="M303 64l7 8 12-17" fill="none" stroke="#14181d" stroke-width="3.5"/><rect x="342" y="46" width="40" height="34" rx="6" fill="#34d399"/><path d="M353 64l7 8 12-17" fill="none" stroke="#14181d" stroke-width="3.5"/><text x="218" y="114" font-size="15" fill="#a9b7c6">tarefa 2</text><rect x="292" y="90" width="40" height="34" rx="6" fill="#fb8b8b"/><path d="M304 99l16 16m0-16l-16 16" fill="none" stroke="#14181d" stroke-width="3.5"/><rect x="342" y="90" width="40" height="34" rx="6" fill="#fb8b8b"/><path d="M354 99l16 16m0-16l-16 16" fill="none" stroke="#14181d" stroke-width="3.5"/><text x="218" y="158" font-size="15" fill="#a9b7c6">tarefa 3</text><rect x="292" y="134" width="40" height="34" rx="6" fill="#34d399"/><path d="M303 152l7 8 12-17" fill="none" stroke="#14181d" stroke-width="3.5"/><rect x="342" y="134" width="40" height="34" rx="6" fill="#34d399"/><path d="M353 152l7 8 12-17" fill="none" stroke="#14181d" stroke-width="3.5"/><text x="218" y="202" font-size="15" fill="#a9b7c6">tarefa 4</text><rect x="292" y="178" width="40" height="34" rx="6" fill="#fb8b8b"/><path d="M304 187l16 16m0-16l-16 16" fill="none" stroke="#14181d" stroke-width="3.5"/><rect x="342" y="178" width="40" height="34" rx="6" fill="#fb8b8b"/><path d="M354 187l16 16m0-16l-16 16" fill="none" stroke="#14181d" stroke-width="3.5"/><text x="300" y="244" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">2 tarefas inteiras</text></svg>
```

A prioridade por classe já ajuda, porque a mesma tarefa carrega a mesma classe. Falta desempatar **dentro** da classe. O WeChat usa um número calculado a partir da identidade da pessoa: na mesma hora, as mesmas pessoas passam em todos os serviços. A conta muda a cada hora, para que a sorte circule [@zhou2018, p. 6].

Nos testes dos autores, com uma chamada só, os métodos comparados empatam. Com duas, a taxa de sucesso do sistema deles ficou cerca de 50% acima de CoDel e SEDA, dois métodos que olham a fila sem saber da tarefa [@zhou2018, p. 11]. O teste foi feito por quem criou o sistema, com a prioridade de negócio fixada para isolar o efeito.

# linhas
## A ordem certa divide valor por custo
A linha 5 do programa percorre os tipos por importância. Isso é ótimo se todos custam igual. Se não custam, a pergunta vira um problema de mochila.

::: teorema Descarte ótimo com valores e custos
Sejam tipos $i$ com demanda $d_i$, valor $v_i>0$ e custo $c_i>0$ por pedido, e capacidade $C$. Se frações são permitidas, a escolha que maximiza o valor total atende os tipos em ordem decrescente de $v_i/c_i$ até a capacidade acabar.
:::

::: demonstracao
Suponha uma solução ótima que atende algo de $j$ e deixa demanda de $i$ sem atender, com $v_i/c_i>v_j/c_j$. Tire de $j$ uma quantidade pequena de trabalho, $\varepsilon$ unidades de capacidade. Isso perde $\varepsilon v_j/c_j$ de valor. Dê a mesma capacidade a $i$ e ganhe $\varepsilon v_i/c_i$, que é maior. O total aumentou sem gastar mais, contra a hipótese. Logo, em uma solução ótima, nenhum tipo recebe capacidade enquanto outro de razão maior espera.
:::

A regra parece resolver tudo, e tem duas fraquezas sérias.

**Ela exige pôr preço em tudo.** Quantas ofertas valem um salário não pago? Se a resposta é "nenhuma quantidade", o valor é infinito e a ordem correta é a **lexicográfica**: primeiro tudo o que é essencial, custe o que custar. É o que o programa curto faz. A escolha entre as duas ordens é de negócio, e errar tem consequência: uma classe essencial cara passa para o fim da fila se alguém aplicar a divisão sem pensar.

**Ela premia quem é barato.** Um tipo barato e volumoso, com valor modesto, pode ocupar tudo.

Quando existem versões baratas, a mesma ideia vale para **acréscimos**. Primeiro se compra a versão barata; depois, se sobrar, a diferença até a completa. Isso é ótimo enquanto cada acréscimo render menos por unidade que o anterior. Os valores abaixo são inventados.

```python rodar
passos = [
    ("pagar", 60, 1.0, 10.0),
    ("saldo barato", 80, 0.25, 2.0),
    ("ofertas baratas", 90, 0.1, 0.2),
    ("saldo completo", 80, 0.75, 0.5),
    ("ofertas completas", 90, 0.9, 0.3),
]
livre, valor = 100.0, 0.0
for nome, demanda, custo, ganho in sorted(passos, key=lambda p: -p[3] / p[2]):
    quantos = min(demanda, livre / custo)
    livre -= quantos * custo
    valor += quantos * ganho
    print(f"{nome:<18} rende {ganho / custo:5.2f} por unidade: {quantos:5.1f} de {demanda}")
print(f"valor {valor:.0f}; pagar e saldo completos, sem versão barata: {60 * 10 + 40 * 2.5:.0f}")
```

As ofertas em versão barata passam na frente da melhoria do saldo. Ninguém fica sem resposta, e 14 pessoas ainda recebem o saldo completo. A degradação bem feita não é um plano B: ela muda a ordem ótima.

## Guardar lugar para quem ainda não chegou
A mochila supõe que se conhece a demanda do segundo inteiro. Na porta, os pedidos chegam um a um. Aceitar uma oferta agora pode tirar o lugar do pagamento que chega daqui a pouco. Quantos lugares deixar vazios de propósito?

::: teorema Reserva por limiares
Um serviço tem $c$ lugares e nenhuma fila. O tipo $j$ chega como um processo de Poisson de taxa $\lambda_j$ e vale $v_j$ quando aceito. Todos ocupam o lugar por um tempo exponencial de mesma média $1/\mu$. A regra que maximiza o valor médio por segundo dá a cada tipo um limiar: aceite o tipo $j$ enquanto houver menos de $t_j$ lugares ocupados, com limiares maiores para tipos mais valiosos.
:::

::: demonstracao
Seja $g$ o maior valor médio por segundo e $\Delta_n$ quanto se perde do futuro por passar de $n$ para $n+1$ lugares ocupados. Vale aceitar o tipo $j$ no estado $n$ quando $v_j>\Delta_n$. A equação de ótimo desse tipo de problema diz que, em cada estado, o ganho das chegadas mais o alívio das saídas é igual a $g$:

$$ g = S(\Delta_n) + n\mu\,\Delta_{n-1}, \qquad S(x)=\sum_j \lambda_j\max(v_j-x,\,0) $$

A função $S$ diminui quando $x$ aumenta, enquanto for positiva. No estado vazio, $S(\Delta_0)=g\le\sum_j\lambda_jv_j=S(0)$, logo $\Delta_0\ge0$. Suponha $\Delta_{n-1}\ge\Delta_{n-2}\ge0$. Então $n\mu\Delta_{n-1}\ge(n-1)\mu\Delta_{n-2}$, e a equação obriga $S(\Delta_n)\le S(\Delta_{n-1})$, ou seja, $\Delta_n\ge\Delta_{n-1}$. O custo de ocupar mais um lugar cresce com a ocupação. Por isso cada tipo é aceito até o ponto em que $\Delta_n$ alcança $v_j$, e nunca mais depois dele. Quem vale mais chega mais longe.
:::

O resultado é conhecido há décadas em telefonia como **reserva de troncos**. Wu e Ayhan atribuem a prova para vários tipos, sem custo de espera nem desistência, a Lewis e coautores [@wuayhan2025, p. 2]. A versão acima é a da aula. O programa procura o melhor limiar por tentativa, com 40 lugares, pagamento valendo 10 e oferta valendo 1.

```python rodar
def resultado(limite_oferta, lugares=40, pagamento=20, oferta=30):
    peso = [1.0]
    for n in range(lugares):
        entra = pagamento + (oferta if n < limite_oferta else 0)
        peso.append(peso[-1] * entra / (n + 1))
    chance = [p / sum(peso) for p in peso]
    aceita_pagamento = 1 - chance[lugares]
    aceita_oferta = sum(chance[:limite_oferta])
    valor = pagamento * 10 * aceita_pagamento + oferta * 1 * aceita_oferta
    return valor, 1 - aceita_pagamento, 1 - aceita_oferta


melhor = max(range(41), key=lambda t: resultado(t)[0])
for nome, limite in (("sem reserva", 40), ("sem ofertas", 0), ("melhor limiar", melhor)):
    valor, recusa_p, recusa_o = resultado(limite)
    print(
        f"{nome:<14} ofertas até {limite:>2}: valor {valor:.0f}, recusa {recusa_p:.1%} dos pagamentos e {recusa_o:.0%} das ofertas"
    )
```

Reservar **cinco** lugares em 40 leva a recusa de pagamentos de 25% para 1% e ainda aceita quase metade das ofertas. O valor passa de 173 para 212, e supera também a proibição total de ofertas. É a prioridade na chegada, para quem não pode expulsar quem já entrou. A aula [aula:breaker] usa o mesmo modelo para decidir tetos por dependência.

**Onde a regra quebra.** Wu e Ayhan incluem o que acontece em qualquer serviço com prazo: quem espera pode desistir, e a desistência custa. O limiar único deixa de ser ótimo. A política ótima passa a ter dois limiares por tipo, um mínimo e um máximo, e em parte dos casos testados a melhor regra de limiar único vai mal [@wuayhan2025, p. 1, 4 e 8]. A intuição é nossa: com fila e desistência, um sistema mais cheio esvazia mais depressa, e o custo de ocupar mais um lugar deixa de só crescer. Na prova acima, é a linha do $n\mu\Delta_{n-1}$ que perde a forma.

## Quem está embaixo pode nunca ser atendido
Prioridade estrita não promete nada ao fim da lista. Com 60 pagamentos e 80 saldos para 100 lugares, as ofertas recebem zero, hoje e em todos os picos. Isso se chama **fome**. Às vezes é a intenção. Vira defeito quando a classe baixa tem trabalho que se acumula e um dia fica urgente, como um relatório com prazo legal.

Três respostas, com custos diferentes:

1. **Piso.** Reserve uma fração $\varphi$ para a classe baixa. A essencial só perde se precisar de mais que $1-\varphi$ da capacidade. Com 60 pagamentos em 100 lugares, um piso de 10% não custa nada a eles.
2. **Rigor regulável.** Teixeira, em tese na USP sobre servidores web com classes, propõe um mecanismo de prioridades que ajusta o quão rigorosa é a ordem conforme a carga, e conclui que o controle de admissão continua fundamental para a estabilidade [@teixeira2004].
3. **Contas de consumo.** Atenda primeiro quem recebeu menos trabalho até agora. É a família da fila justa, que volta adiante com os modelos de linguagem.

Dentro da mesma classe, a fome tem outro nome: azar. Compare duas regras para um pico de quatro horas em que 30% das pessoas são recusadas, em um milhão. Com um sorteio fixo por pessoa, as mesmas 300 mil ficam de fora as quatro horas. Com o sorteio refeito a cada hora, como no WeChat, ficam de fora as quatro horas $0{,}3^4$, ou 0,81%: 8.100 pessoas. A média de recusas é idêntica. O Breakwater, por sua vez, admite que favorece os clientes que já está atendendo quando há menos créditos que clientes [@cho2020, p. 311]. É eficiente, e é a versão técnica de "quem está dentro fica".

## O que a prioridade garante a quem está no alto
A classe essencial está protegida mesmo se o excesso for de dez vezes? Com uma condição, sim.

::: teorema A espera da classe alta não depende do excesso
Em um servidor que atende um pedido por vez, sem interromper quem já começou, com chegadas de Poisson e atendimento exponencial de média $s$ para todos, a classe mais alta, de taxa $\lambda_1$ com $\lambda_1s<1$, espera em média no máximo $s/(1-\lambda_1s)$, por maior que seja a chegada das outras.
:::

::: demonstracao
Quem chega da classe alta espera duas coisas: o fim do atendimento em curso e os colegas de classe que já estão na fila. O atendimento em curso, se houver, ainda dura $s$ em média, porque a exponencial não tem memória. Pela lei de Little há em média $\lambda_1W_1$ colegas na fila, e cada um custa $s$. Então $W_1\le s+\lambda_1sW_1$, e isolando vem $W_1\le s/(1-\lambda_1s)$. A igualdade vale quando o servidor nunca para.
:::

Com 60 pagamentos por segundo e 10 ms cada, são 25 ms de espera média, com 230 ou com 2.300 pedidos na porta. O programa confere com um sorteio de semente fixa.

```python rodar
import random
from collections import deque


def espera_dos_pagamentos(com_prioridade, pedidos=100_000):
    sorteio = random.Random(3)
    chegadas, relogio = [], 0.0
    for _ in range(pedidos):
        relogio += sorteio.expovariate(230)
        chegadas.append((relogio, sorteio.random() < 60 / 230))
    altos, outros, agora, soma, contados, i = deque(), deque(), 0.0, 0.0, 0, 0
    while i < pedidos:
        while i < pedidos and chegadas[i][0] <= agora:
            hora, pagamento = chegadas[i]
            (altos if pagamento and com_prioridade else outros).append((hora, pagamento))
            i += 1
        if not altos and not outros:
            agora = chegadas[i][0]
            continue
        hora, pagamento = (altos or outros).popleft()
        if pagamento:
            soma += agora - hora
            contados += 1
        agora += sorteio.expovariate(100)
    return 1000 * soma / contados


print(f"com prioridade: {espera_dos_pagamentos(True):.0f} ms de espera média (fórmula: 25)")
print(f"fila única: {espera_dos_pagamentos(False) / 1000:.0f} s de espera média, e subindo")
```

A condição $\lambda_1s<1$ é toda a política em um símbolo. Se tudo vira essencial, ela é violada, e a garantia some. E a prova supõe que a classe alta só disputa o servidor. Se ela também precisa de uma trava de banco segura por um pedido de baixa prioridade, espera por ele.

## Qual sinal diz que está cheio
Zhou e coautores defendem o **tempo médio na fila** contra o tempo de resposta e contra o uso de processador. O argumento é de causa. O tempo de resposta inclui os serviços que você chama: se um deles fica lento, você parece sobrecarregado sem estar. O tempo na fila só depende da sua capacidade de dar conta [@zhou2018, p. 5]. Eles mediram: com o tempo de resposta como sinal, o descarte começava com 630 pedidos por segundo; com o tempo na fila, só com 750 [@zhou2018, p. 10]. A diferença é trabalho recusado sem necessidade. No WeChat, o limite é de 20 ms na fila, para um prazo de 500 ms [@zhou2018, p. 5].

| Sinal | A favor | Contra |
|---|---|---|
| Uso de processador | Sempre disponível | Alto não significa atraso; não vê espera por disco ou trava |
| Tempo de resposta | É o que a pessoa sente | Culpa você pela lentidão dos outros |
| Tempo na fila | Mede o seu próprio excesso | Exige uma fila visível e medida; em código assíncrono ela pode estar escondida |
| Pedidos em andamento | Barato de contar | O limite certo muda quando o tempo de cada pedido muda |

O Google relata outra escolha, também local: número de threads ativas comparado com os processadores disponíveis, suavizado no tempo para ignorar picos curtos [@forero2016]. A divergência com o WeChat é menor do que parece. Os dois recusam sinais que dependem de outro serviço.

A primeira linha da tabela tem um motivo concreto: medir capacidade em pedidos por segundo engana, porque o custo de cada pedido muda com o tempo e com a versão do programa. O mesmo capítulo recomenda medir em recursos, e diz que a equipe aprendeu isso com dificuldade [@forero2016].

## Ajustar sem oscilar
O limite de admissão precisa se mover. O do WeChat desce rápido e sobe devagar: com sobrecarga, a próxima janela aceita 5% a menos do que a atual aceitou; sem sobrecarga, a meta sobe 1% do que chegou. A janela é de um segundo ou de 2.000 pedidos, o que vier antes [@zhou2018, p. 8]. A assimetria é prudência: aceitar demais custa mais que recusar demais.

O brownout segue a teoria de controle. Com custo $c_0$ para a parte obrigatória e $c_1$ para a opcional, o regulador ideal em regime seria

$$ \Theta = \min\left\{1,\ \max\left\{0,\ \frac{C/\lambda-c_0}{c_1}\right\}\right\} $$

Klein e coautores não usam essa conta, porque $C$ e os custos mudam e não são conhecidos. Eles modelam a latência como proporcional ao regulador, com um fator estimado durante a execução, e provam a convergência do controlador para esse modelo [@klein2014, p. 3-4 do PDF]. A mudança nos dois sistemas de teste pediu menos de 170 linhas em cada um [@klein2014, p. 5 do PDF].

::: teorema Quanto o controlador pode estar enganado
No modelo deles, a latência seguinte é $\alpha\Theta$, e o controlador corrige $\Theta$ somando $(1-p)/\tilde\alpha$ vezes a distância até a meta, com $0<p<1$ e $\tilde\alpha$ a estimativa de $\alpha$. Se $\alpha=\tilde\alpha\,\delta$, a latência converge para a meta quando $0<\delta<2/(1-p)$.
:::

::: demonstracao
Seja $e_k$ a distância até a meta no passo $k$. A correção muda a latência em $\alpha(1-p)e_k/\tilde\alpha=\delta(1-p)e_k$, na direção da meta. Logo $e_{k+1}=[1-\delta(1-p)]\,e_k$. O erro some quando o fator entre colchetes fica entre $-1$ e $1$, o que equivale a $0<\delta<2/(1-p)$.
:::

O número $p$ compra segurança com lentidão. Com $p=0{,}9$, a estimativa pode errar 20 vezes; com $p=0{,}5$, quatro vezes. O preço apareceu no teste: quando o número de usuários quadruplicou de repente, o controlador rápido levou 22 segundos para se ajustar, e o prudente, 66 [@klein2014, p. 5 e 8 do PDF]. Os testes rodaram em uma máquina, com usuários simulados e um valor de receita atribuído por hipótese: 1 por página e mais 0,5 pela recomendação.

O controlador de Welsh é outro animal. Ele soma e multiplica a taxa de entrada com parâmetros achados por tentativa, e o próprio autor avisa que não há garantia de que sejam os melhores [@welsh2002, p. 149-150]. Sob 62 vezes a capacidade, manteve a meta de 1 segundo recusando de 70% a 80% dos pedidos [@welsh2002, p. 152-157]. Um tem prova sobre um modelo simplificado. O outro tem medida sem prova. Nenhum dos dois tem as duas coisas.

A garantia é a do modelo. Um sistema real tem atraso entre mexer no regulador e ver o efeito, e vários reguladores que se observam uns aos outros. Luz, em dissertação na USP, ataca um ponto que os testes comuns ignoram: a capacidade medida com carga constante não vale durante a transição, quando o esforço exigido pode passar do observado em regime. A proposta é medir a resposta a mudanças bruscas e usar isso para definir a admissão [@luz2014].

# quebre
## Fazer de tudo uma prioridade
O modo mais comum de perder o descarte não é técnico. Cada equipe tem um motivo sincero para ser essencial. A condição da parte anterior dá uma defesa objetiva: a soma das demandas essenciais no pico tem de caber com folga na capacidade. O Google escreve isso como obrigação: os serviços devem ter capacidade para todo o tráfego esperado das duas classes mais altas [@forero2016]. Quem quer entrar na classe alta paga a conta de máquina. A discussão muda de "quem é importante" para "quem reservou".

## Quem é a pessoa por trás do pedido descartado
Quem reservou entra, e quem não tem com que pagar a reserva fica de fora. Essa regra funciona entre equipes da mesma empresa. Quando o pedido vem de gente de fora, alguém precisa dizer quem é "a classe baixa" olhando para o rosto dela. A cena é composta e fictícia, com números inventados.

Um banco de alimentos recebe pedidos pela internet às segundas, às 8h. Chegam 240 de uma vez, e o sistema só consegue processar 100 antes de os caminhões saírem com os alimentos frescos. O resto fica para terça, com o que sobrou. Amaro, que cuida do sistema, aplicou a regra desta aula: valor dividido por custo. Cada pedido custa quase o mesmo para processar, então ele ordenou por **quilos**. O painel melhorou na mesma semana.

São 40 instituições grandes, de 700 kg em média, e 200 pequenas, de 30 a 90 kg. Entram as 40 grandes e as 60 maiores entre as pequenas: 32.860 kg, 82% do pedido total. Ficam de fora 140 cozinhas. Como a ordem depende do tamanho, são **sempre as mesmas 140**.

Uma delas é a de Tomásia, que faz almoço para 45 pessoas no salão de uma igreja. Ela pede 38 kg. Há sete segundas-feiras recebe "tente novamente mais tarde", e há sete segundas-feiras tenta. O programa a chama de "requisição de baixo valor".

### Ninguém decidiu isso, e todos ajudaram
**Gildo**, da logística, é cobrado por quilo entregue. Alimento fresco que não sai estraga, e um caminhão cheio para um lugar custa menos que dez paradas.

**Zoraide**, que visita as cozinhas, sabia. Falou em uma reunião que "as pequenas estão sofrendo", e a frase não virou número. Ela também depende de Gildo para as entregas dela.

**Amaro** resolveu o que lhe pediram: o sistema não cair. Ele nunca tinha ouvido o nome de Tomásia. Quando ouve, a primeira reação é defender a conta, que está certa. O que ele escolheu sem perceber foi o **valor**, ao trocar "almoço" por "quilo".

### Quando quem recebe ajuda a escrever a regra
Min Kyung Lee e colegas trabalharam com uma organização parecida, que leva doações de alimentos a entidades. Vinte e três pessoas, entre doadores, voluntários, entidades e funcionárias, montaram cada uma o seu modelo de quem deveria receber, e os modelos votavam. Aplicada a cinco meses de doações já feitas, a regra conjunta dividiu melhor do que o trabalho manual. A metade das entidades que menos recebia passou de cerca de 5% para cerca de 20% das doações. A distância percorrida não aumentou [@lee2019, p. 10, 24 e 25].

O limite é sério. Foi um teste sobre o passado, e não uma regra em uso, e as pessoas atendidas pelas entidades não participaram [@lee2019, p. 29]. O peso do voto também foi desigual, por escolha dos próprios participantes: 46% para a organização e 24% para as entidades [@lee2019, p. 16]. Participar não quer dizer mandar.

### Três regras, com o que cada uma tira
| Regra | Quilos na segunda | Quem fica de fora |
|---|---|---|
| Por quilo (hoje) | 32.860 | as mesmas 140, toda semana |
| Sorteio entre as pequenas | 31.600 em média | 140 diferentes; por azar, umas 48 passam quatro semanas sem entrar |
| Quem ficou de fora entra primeiro na semana seguinte | 31.600 em média | 140 por semana, e nenhuma por mais de quatro semanas |

A terceira custa 1.260 kg por segunda, quase 4%. É comida de verdade, e parte dela pode estragar. Gildo diz isso, e tem razão em dizer. Também são quatro paradas a mais por rota, com cozinhas longe umas das outras.

Eles escolhem a terceira, com três condições. A meta de Gildo passa a ter duas linhas, quilos e cozinhas atendidas no mês, porque sem isso ele seria punido por cumprir a regra. A recusa passa a dizer a verdade: "hoje não coube; a sua cozinha entra na próxima segunda". E a regra é mostrada a seis cozinhas antes de valer, com Zoraide na sala. Uma delas aponta o que ninguém viu: quem abre só às quartas não pode receber na segunda, e perderia a vez.

Uma pergunta continua sem resposta. Uma cozinha de 45 almoços e uma de 20 valem um lugar cada. Alguém vai achar injusto, e estará em parte certo.

::: exercicio Dê nome à classe mais baixa
O seu sistema descarta uma categoria de pedidos quando enche. Escreva para quem decide, em até seis frases, dizendo quem são essas pessoas e o que você propõe.
:::
::: solucao
Uma versão: "Gildo, às segundas recusamos 140 cozinhas, e pela regra atual são sempre as mesmas, as que pedem menos de 72 kg. Uma delas serve 45 almoços e está há sete semanas sem alimento fresco. A regra faz o que pedimos, que foi mais quilos. Proponho que quem ficou de fora entre primeiro na semana seguinte. Isso custa cerca de 1.260 kg por semana, perto de 4%, e mais paradas na sua rota. Se a sua meta não mudar junto, eu não acho justo começar."

**Correção, de 0 a 5.** Diz quem é recusado, em palavras que não sejam "baixa prioridade" (1). Mostra se são sempre os mesmos (1). Põe o custo da mudança em número (1). Reconhece o que a regra atual protege (1). Trata da meta de quem vai executar (1). Perde ponto quem expõe o nome de uma pessoa sem ter pedido a ela.
:::

**Um degrau acima.** Uma principal pergunta, diante de toda ordem de descarte, "quem nunca passa?", e pede a lista antes do gráfico. Uma diretora vê que os 82% que mostrou aos doadores no mês passado eram feitos de 140 ausências. Foi ela quem pediu "mais quilos com a mesma equipe". O sistema obedeceu, e o único aviso chegou como sentimento, em uma reunião em que ela pedia dados.

## Classificar a pessoa ou classificar a sessão
Dois trabalhos discordam em uma escolha que parece pequena. Mourão, em dissertação na USP, propôs admitir por **sessão**: um servidor web aceita uma sessão nova só quando estima que consegue levá-la até o fim, e os resultados dela indicam estabilidade e melhor atendimento das sessões [@mourao2006]. O raciocínio é bom: uma compra abandonada no último passo desperdiça todos os anteriores.

O WeChat testou prioridade por sessão e abandonou. As pessoas saíam e entravam de novo, recebiam outro sorteio, e às vezes passavam. O truque virou hábito e gerou mais carga ainda [@zhou2018, p. 7].

Quem tem razão? Os dois, em condições diferentes. A sessão serve quando criar outra custa algo ou não muda a sorte. Se a pessoa pode renovar a sessão de graça, o que se prioriza tem de ser estável: a conta, não a visita. E há um ponto que nenhum dos dois resolve: com a conta como chave, alguém tem azar por uma hora inteira.

Um estudo de 2026 sobre modelos de linguagem retoma a sessão com um argumento novo. Uma conversa tem muitas chamadas, e cada uma reaproveita o contexto guardado das anteriores. Se a recusa é sorteada por chamada, a parte que atinge conversas já começadas é $1-1/K$, com $K$ chamadas por conversa em média. Na carga dos autores, foram de 77% a 84% das recusas [@dai2026, p. 3]. Pior: com 10 chamadas por conversa e 10% de recusa por chamada, só 35% das conversas terminam inteiras. Recusando 10% **na primeira chamada** e nenhuma depois, terminam 90%.

O mesmo trabalho compara recusar com deixar esperando na porta. Esperar parece gentil e estende o desastre. Com os números deles, 0,16 conversa por segundo durante 15 minutos, capacidade de 0,088 e depois 0,06, sobram 65 conversas na porta, que levam 39 minutos para escoar; a conta é nossa. Eles provam que o acúmulo cresce com a duração do pico quando se espera, e que não depende dela quando se recusa na chegada [@dai2026, p. 4]. A exceção também está medida: a espera ganha para quem aceita ficar mais de seis minutos [@dai2026, p. 9]. A fila em si é assunto da aula [aula:pressao].

## A verificação de saúde, um nível abaixo
A falha da aula é descartar a verificação. A correção apressada cria a oposta: uma verificação que responde sempre, até com o serviço incapaz de trabalhar. Separe duas perguntas.

- **Estou vivo?** Só o processo responde. Um não reinicia a máquina.
- **Devo receber tráfego?** Pode olhar o estado interno. Um não tira a máquina do balanceamento.

A segunda não pode ser um não por estar cheia quando **todas** estão cheias. Retirar uma de quatro máquinas a 112% leva as outras a 150%. Uma defesa é o balanceador ignorar a verificação quando máquinas demais falham ao mesmo tempo. A aula [aula:breaker] mostra esse limite em um produto real.

## A versão degradada que ninguém testou
O caminho barato roda poucas vezes por ano. É nele que os defeitos envelhecem. O relato da Meta é o mais completo que encontramos, porque descreve três anos de operação e testes em produção.

O sistema, chamado Defcon, dá a cada parte opcional um botão com nome, dono e nível. O nível 1 é para emergências raras e mira 20% de economia; o nível 2 é para a perda de uma região e mira 10% [@meza2023, p. 613]. Os botões são ligados de verdade em testes regulares, inclusive desviando o tráfego de duas regiões no horário de pico [@meza2023, p. 618].

Dois achados deles mudam o modo de pensar a degradação.

**O efeito nas pessoas não se soma direito.** Um botão isolado reduziu o tempo de uso do aplicativo em 0,36%; o conjunto de botões do produto, em 11% [@meza2023, p. 616]. E houve número que **subiu**: sem uma parte, as pessoas foram para outra. Quem testa um botão por vez subestima o conjunto.

**A economia aparece longe.** Desligar partes do Facebook e do Instagram reduziu a carga no serviço de memória compartilhada, que não tinha botão nenhum [@meza2023, p. 616-617]. A mesma cadeia que espalha a sobrecarga espalha o alívio.

O estudo não tem grupo de comparação com outra empresa, vem de quem criou o sistema, e o tamanho da Meta torna baratos testes que um banco médio não consegue fazer. O método, sim, é transferível: botão com nome, nível, dono e teste marcado.

A leitura completa mostra ainda o que o resumo não conta. A economia medida varia com o estado das memórias temporárias: o mesmo conjunto de botões poupou menos no simulado de queda, porque o tráfego desviado chegava a memórias frias [@meza2023, p. 618]. E os botões **se gastam**: o programa muda, a economia some, e cada equipe tem de medir de novo ao menos a cada três meses [@meza2023, p. 620].

## O teste que falta é o da virada
Quase todo gráfico de descarte mostra regime constante. O momento perigoso é a mudança. Cho e coautores fizeram 1.000 clientes saltarem de metade da capacidade para 1,4 vez. O sistema do WeChat e o SEDA, bons em regime, **desabaram**: vazão útil perto de zero, com recuperação em meio segundo no primeiro e em 1,6 segundo no segundo. Nesse intervalo, a própria recusa demorava 220 ms para chegar ao cliente [@cho2020, p. 309]. A recusa rápida tinha virado mais uma resposta atrasada.

Leia o resultado com duas reservas. As implementações dos rivais são dos autores, e a escala é de microssegundos. O que se aproveita em qualquer escala é o desenho do teste: salto, patamar, volta, e medir **o tempo até a recusa chegar**. Junte a ele a dependência fora do ar e uma máquina a menos, que é como a sobrecarga costuma vir. A aula [aula:cascata] explica por que a volta pode não acontecer sozinha.

## Degradar sem dizer é mentir
Saldo de um minuto atrás com o horário na tela é um serviço honesto. O mesmo saldo sem aviso é uma informação errada. Três perguntas separam uma coisa da outra:

1. A pessoa consegue saber que recebeu a versão barata?
2. Alguma decisão irreversível pode ser tomada com ela?
3. Se outro programa consome a resposta, ele consegue saber?

A terceira é a mais esquecida. Uma lista de ofertas vazia por degradação e uma lista vazia porque não há ofertas são iguais para o programa que calcula a comissão do mês. Ponha a marca na resposta, não só na tela.

## O que a pessoa percebe
O projeto de degradação costuma supor que rápido e incompleto agrada mais que lento e completo. Há um experimento que põe isso em dúvida. Guse e coautores pediram a 28 pessoas que escolhessem 9 bicicletas entre 27 imagens, em uma página que ora demorava, ora vinha com falhas, e que dessem nota de 0 a 6 [@guse2015, p. 2-5].

| Página | Nota média | Tempo da tarefa |
|---|---|---|
| Completa, imediata | 5,5 | 7,6 s |
| Completa, em 8 s | 3,2 | 10,8 s |
| Sem o estilo visual, imediata | 4,1 | 10,8 s |
| Três imagens só aos 16 s | 2,2 e 2,3 | 19,5 e 20,4 s |
| Imediata, um terço das imagens trocado por texto | 2,1 | 14,0 s |
| Imediata, todas as imagens trocadas por texto | 1,2 | 17,1 s |

Leia as duas pontas. A página instantânea com um terço das imagens em falta recebeu nota igual, estatisticamente, à que atrasava 16 segundos. E perder o estilo custou pouco, com a maior discordância entre as pessoas. A diferença está em uma ideia do próprio estudo: as imagens eram **necessárias à tarefa**; o estilo, não.

A regra que sai daí é da aula: degrade o que não participa do que a pessoa veio fazer. Para quem veio conferir o saldo, a oferta some sem dano. Para quem veio procurar um empréstimo, a oferta é a tarefa. As ressalvas são sérias: um laboratório em Berlim, pessoas de 18 a 35 anos, uma única tarefa, sempre solúvel, e nenhum aviso de que a página estava em modo reduzido. Não encontramos, nesta busca, um experimento que comparasse avisar com não avisar.

Em escala, a Meta viu o mesmo por outro lado: com os botões ligados, os relatos de problema enviados pelas pessoas subiram acima do normal [@meza2023, p. 616]. A degradação é notada, mesmo quando o núcleo funciona.

## O dever de avisar
Em pagamentos, avisar não é só cortesia. No Brasil, o manual de experiência do Pix, na versão 7.3, obriga a mensagem de erro a deixar evidente que a transação não foi feita e qual foi o problema. Se a causa é processamento, indisponibilidade do participante ou tempo esgotado, a pessoa tem de entender que o erro é da própria instituição [@bcbux, p. 15]. Um descarte que devolve "tente mais tarde", sem dizer se o dinheiro saiu, não cumpre isso.

O manual de tempos fixa metas mensais de disponibilidade por porte: 99,5%, 99,0%, 98,5% e 95,0%. O índice divide as horas de funcionamento efetivo para o usuário final pelas horas do período, conta só o serviço transacional e inclui as falhas dos parceiros da instituição [@bcbtempos, p. 18-20]. Duas consequências, na nossa leitura. Desligar ofertas não mexe no índice; recusar Pix, sim. E 99,5% de um mês de 30 dias são 3 horas e 36 minutos de folga. O texto mede horas, e nas páginas que lemos não diz como contar um minuto em que metade dos pedidos é recusada. Essa pergunta vai para a área de conformidade antes do pico.

No Reino Unido, a regra da autoridade financeira é geral: em uma interrupção operacional, a empresa deve dar às partes interessadas informação clara, em tempo e relevante, e escolher o meio considerando as vulnerabilidades dos clientes [@fca2021, p. 71 do PDF]. Este trecho descreve os textos consultados em 26 de dezembro de 2026 e não substitui orientação jurídica.

## Quando o pedido é para um modelo de linguagem
Os princípios valem, e três contas mudam.

**O custo varia dezenas de vezes e só se conhece no fim.** Yuan e coautores mediram um serviço comercial com carga baixa e ajustaram a reta 3,3 segundos mais 18,7 ms por palavra-pedaço (*token*) gerado [@yuan2026, p. 7]. Uma resposta de 50 leva 4 segundos, e uma de 2.800, quase um minuto. Foram só 18 pedidos, de um fornecedor. A direção é o que importa: limitar **pedidos** por minuto não limita trabalho. Sheng e coautores criticam por isso o limite por contagem, que também deixa máquina parada quando há folga. Eles contam o trabalho recebido por cliente, com peso maior para o que é gerado, atendem primeiro quem recebeu menos e provam um teto para a diferença entre dois clientes com fila [@sheng2024, p. 1-6]. É a fila justa, com outra moeda.

**Recusar pelo tamanho protege o curto.** Com uma estimativa grosseira do tamanho da resposta, Yuan e coautores adiam ou recusam primeiro os pedidos longos e nunca os curtos [@yuan2026, p. 4]. A avaliação usou um fornecedor simulado. É a mochila desta aula, com valor igual e custo estimado, e a mesma injustiça: quem precisa de uma resposta longa paga pelos outros.

**Degradar pode ser trocar de modelo.** No Proteus, quando a demanda sobe, os pedidos vão para variantes menos exatas do modelo, e voltam às melhores quando ela desce. Os autores relatam queda de exatidão até 3 vezes menor e de 2 a 10 vezes menos prazos perdidos que as alternativas comparadas [@ahmad2024, p. 1]. Eles assumem que todo pedido prefere uma resposta pior a tempo [@ahmad2024, p. 2]. Para recomendar um filme, é razoável. Para explicar um contrato a um cliente, a resposta pior tem a mesma aparência da boa, e a primeira pergunta da lista anterior, "a pessoa consegue saber?", fica sem resposta. Aqui recusar pode ser mais honesto que degradar.

## O que os experimentos dizem, e onde discordam
::: debate Descartar ou degradar primeiro?
**Meza e coautores** criticam o descarte: ele sacrifica disponibilidade e atinge a experiência de modo amplo, enquanto a degradação mantém o núcleo para todos. Na tabela deles, o descarte no serviço tem impacto médio, e a degradação, baixo [@meza2023, p. 609-610].

**Zhou e coautores** trabalham com descarte e o defendem como neutro para cada serviço: ninguém precisa conhecer o negócio dos outros, e a prioridade viaja no pedido [@zhou2018, p. 6].

**A diferença está no tempo e em quem age.** Os botões da Meta são ligados por operadores, em minutos. O descarte do WeChat se ajusta a cada segundo, sozinho. A sobrecarga que mata em dez segundos não espera uma reunião. Um projeto maduro usa os dois: descarte automático para sobreviver ao primeiro minuto e degradação para atravessar a hora. Essa composição é conclusão da aula.
:::

Cho e coautores, no Breakwater, põem em dúvida o descarte na chegada quando os pedidos são minúsculos, de microssegundos: recusar custa quase o mesmo que atender. A proposta é o servidor distribuir créditos, e o cliente só enviar quando tem um. Eles relatam vazão útil 6,6% maior e percentil 99 da latência 1,9 vez menor que o sistema do WeChat, com demanda de duas vezes a capacidade, em carga sintética [@cho2020, p. 300]. É o nosso primeiro teorema na prática: com $r$ perto de $s$, a única recusa barata é a que nem sai do cliente. A tese de Cho, no MIT, reúne esse sistema e uma ferramenta para achar a causa da latência de cauda [@cho2023].

Para um banco com pedidos de dezenas de milissegundos, $r/s$ é pequeno, e a complexidade dos créditos provavelmente não compensa. O número que decide é a razão, e ela se mede em uma tarde.

# agora
## Exercícios
::: exercicio A recusa cara
Atender custa 20 ms e recusar custa 4 ms de processador. A máquina tem 4 processadores. Qual é a capacidade? Quantos são atendidos com 400 pedidos por segundo? Com que chegada a vazão útil vai a zero?
:::
::: solucao
$C=4.000$ ms por segundo, e a capacidade é $4.000/20=200$ por segundo. Com 400, $(4.000-4\times400)/(20-4)=2.400/16=150$. Zera em $4.000/4=1.000$ por segundo. Com o dobro da carga, um quarto da capacidade virou recusa.
:::

::: exercicio Escolher o K
Com os mesmos custos, compare o freio no cliente com $K=2$ e com $K=1{,}2$. O que se perde com o menor?
:::
::: solucao
$g=C/(s+(K-1)r)$. Com $K=2$: $4.000/24=166{,}7$. Com $K=1{,}2$: $4.000/20{,}8=192{,}3$. O menor atende 15% mais. Perde-se informação: só uma recusa a cada cinco atendidos chega ao serviço, então os clientes demoram mais a descobrir que a capacidade voltou.
:::

::: exercicio Duas chamadas e um número famoso
Uma tarefa faz duas chamadas ao mesmo serviço, que recebe tarefas suficientes para o dobro da capacidade se nenhuma desistisse. As recusas são ao acaso e a tarefa desiste no primeiro não. Ache a chance de uma chamada passar e a fração das tarefas que termina.
:::
::: solucao
Seja $C$ a capacidade em chamadas. Chegam $C$ tarefas por segundo. Cada uma faz a primeira chamada e, se passar, a segunda: $C(1+q)$ chamadas. O serviço aceita $C$ delas, então $q\,C(1+q)=C$, ou $q^2+q-1=0$. A raiz positiva é $q=(\sqrt5-1)/2\approx0{,}618$, o inverso da razão áurea. Terminam $q^2\approx38{,}2\%$ das tarefas, contra 25% sem desistir e 50% com admissão coerente.
:::

::: exercicio O regulador
A página do extrato custa 6 ms na parte obrigatória e 14 ms nas recomendações. A máquina tem 1.000 ms por segundo. Que fração das páginas pode ter recomendações com 40, 80 e 200 pedidos por segundo?
:::
::: solucao
$\Theta=(1000/\lambda-6)/14$. Com 40: $(25-6)/14=1{,}36$, limitado a 1, todas. Com 80: $(12{,}5-6)/14=46\%$. Com 200: $(5-6)/14<0$, portanto zero, e nem a parte obrigatória cabe: a capacidade é $1000/6=167$. Aí a degradação acabou e começa o descarte de 33 por segundo.
:::

::: exercicio Nível de qualificação: quando a ordem de importância é ótima
Tipos $1,\dots,n$ estão em ordem de importância, com valores finitos $v_1>v_2>\dots>v_n$ e custos $c_i$. (a) Dê a condição exata para que atender por importância maximize o valor para **toda** capacidade e **toda** demanda. (b) Mostre que, se os valores puderem ser escolhidos, sempre existe uma escolha que torna a ordem de importância ótima. (c) O que isso diz sobre pedir ao negócio "um valor para cada tipo"?
:::
::: solucao
(a) A condição é $v_1/c_1\ge v_2/c_2\ge\dots\ge v_n/c_n$. Ela é suficiente pelo teorema da mochila. É necessária: se $v_i/c_i<v_{i+1}/c_{i+1}$ para algum $i$, tome demanda zero para os outros tipos, demanda alta para esses dois e capacidade menor que a pedida por $i$. A ordem de importância gasta tudo em $i$ e rende $Cv_i/c_i$, menos que $Cv_{i+1}/c_{i+1}$.

(b) Escolha $v_n=1$ e, voltando, $v_i > \max\{v_{i+1},\ v_{i+1}c_i/c_{i+1}\}$. As duas ordens passam a coincidir.

(c) Uma lista ordenada e uma tabela de valores contêm informações diferentes. A tabela diz quanto de um tipo compensa outro. Se o negócio só sabe a ordem, qualquer tabela que você invente embute trocas que ninguém aprovou. Use a ordem lexicográfica e peça valores apenas dentro de uma mesma classe.
:::

::: exercicio Nível de qualificação: a reserva em um serviço de dois lugares
Um serviço tem 2 lugares e nenhuma fila. Pagamentos e ofertas chegam cada um à taxa 1, com atendimento de média 1. O pagamento vale 10, e a oferta, $v$. Compare "aceitar tudo" com "aceitar oferta só com o serviço vazio". Para que valores de $v$ a reserva compensa?
:::
::: solucao
**Aceitar tudo.** Os pesos dos estados 0, 1 e 2 são $1$, $2$ e $2^2/2=2$; a soma é 5. O serviço está cheio $2/5$ do tempo, então aceita $3/5$ de cada tipo. Valor: $0{,}6\,(10+v)=6+0{,}6v$.

**Reservar.** No estado 1 só entra pagamento, à taxa 1. Os pesos são $1$, $2$ e $2\cdot1/2=1$; a soma é 4. O pagamento é aceito fora do estado 2, $3/4$ do tempo. A oferta, só no estado 0, $1/4$. Valor: $7{,}5+0{,}25v$.

A reserva compensa quando $7{,}5+0{,}25v>6+0{,}6v$, ou $v<1{,}5/0{,}35\approx4{,}29$. Mesmo uma oferta que vale 40% de um pagamento deve ser recusada com um lugar livre. A intuição de "há vaga, aceite" erra por ignorar quem está para chegar.
:::

## Um roteiro de pesquisa pequeno
**Pergunta.** Em um serviço comum, em que ponto do caminho a recusa deve acontecer?

**Método.** Um serviço HTTP seu, com quatro etapas: aceitar a conexão, autenticar, ler e validar, consultar o banco. Ponha a decisão de recusar em cada uma, uma por vez. Aplique de 50% a 500% da capacidade.

**Medidas.** Custo de processador por recusa em cada ponto, vazão útil e percentil 99 dos atendidos, com as recusas em uma série separada. Compare a vazão medida com $(C-r\lambda)/(s-r)$.

**Ameaças.** O gerador de carga pode saturar antes do serviço. Rode-o em outra máquina e confira a carga que ele de fato ofereceu. Recusar antes de autenticar impede saber a classe do pedido: esse é o conflito que o estudo precisa mostrar, não esconder.

**O que seria novidade.** Um mapa de $r/s$ por etapa em tecnologias usadas hoje, com dados e código abertos. Não o encontramos na leitura feita para esta aula, o que não prova que não exista.

# lembrar
## O que está em debate
::: debate Uma pessoa decide ou o sistema decide?
**Pessoa.** No Defcon, gente define e aciona os botões, e os autores apresentam isso como escolha: o julgamento sobre o que é essencial não é um dado de telemetria [@meza2023, p. 608].

**Sistema.** Klein e coautores consideram inviável ligar e desligar código opcional à mão, porque a capacidade varia mais rápido que o operador [@klein2014, p. 3 do PDF].

**Como conciliar.** O que é opcional é decidido por pessoas, antes. Quando desligar pode ser automático se a volta também for, e se cada mudança deixar registro. É interpretação da aula.
:::

## Problemas em aberto
::: aberto Justiça durante a sobrecarga
**Pergunta.** Quem arca com o descarte? Por classe, sempre os mesmos usos. Por sorteio de pessoa, alguém por uma hora. Wu, em tese no MIT, trata a justiça na sobrecarga de redes e mostra que políticas que equilibram o excesso com filas ilimitadas podem falhar quando as filas têm limite [@wu2024].

**Como investigar.** Simule um dia de pico com perfis de uso diferentes e meça a distribuição das recusas por pessoa, não só a média. Verifique se quem tem conexão pior, e por isso repete mais, é recusado mais vezes.

**Ameaça.** Dados reais de recusa revelam comportamento de pessoas; use dados sintéticos ou agregados. **O que mudaria a conclusão:** se o rodízio por hora já distribuir bem em um mês, a política atual é suficiente.
:::

::: aberto Vários laços de controle ao mesmo tempo
**Pergunta.** Descarte, regulador, novas tentativas do cliente e escala automática reagem ao mesmo excesso com sinais e ritmos diferentes. O alerta da Amazon sobre descarte que cega a escala automática é um caso [@awsshed2019]. Há uma ordem de ritmos que garanta estabilidade?

**Como investigar.** Modele cada laço por seu tempo de reação e simule pares. Hipótese a testar: a combinação é estável quando cada laço é várias vezes mais lento que o anterior.

**Ameaça.** O resultado depende do atraso das métricas, que varia por produto. Meça o seu.
:::

::: aberto Avisar ajuda ou assusta?
**Pergunta.** Dizer "estamos em modo reduzido" melhora a avaliação e as decisões da pessoa, ou diminui a confiança em um número que estava certo? O estudo de Guse e coautores pede trabalhos além das poucas condições que testou, inclusive com tarefas que ficam impossíveis [@guse2015, p. 6].

**Como investigar.** Duas telas de saldo de um minuto atrás, uma com o horário e outra sem. Tarefa: decidir se um pagamento cabe. Meça acerto, tempo e confiança declarada, com pessoas de idades e familiaridade variadas.

**Ameaça.** Em laboratório ninguém perde dinheiro de verdade, e a cautela muda. **O que mudaria a conclusão:** se o aviso não alterar o acerto, ele continua devido por honestidade e por norma, mas não conta como proteção.
:::

::: aberto Várias camadas, um só descarte
**Pergunta.** Cho e coautores deixam em aberto coordenar o controle entre camadas: quando a sobrecarga aparece no meio da cadeia, o trabalho das camadas anteriores já foi gasto [@cho2020, p. 311]. Que informação mínima precisa subir para a recusa acontecer na primeira porta?

**Como investigar.** Três serviços em linha, com a capacidade menor no último, no meio e no primeiro. Compare três avisos: nenhum, um sim ou não, e o limiar de prioridade, como o WeChat envia nas respostas. Meça trabalho desperdiçado por tarefa concluída.

**Ameaça.** Cadeias reais se abrem em leque, e a primeira porta não sabe por onde o pedido vai passar.
:::

## Para levar
1. Meça $r/s$, o custo de recusar sobre o custo de atender. Ele diz se a recusa pode morar no serviço ou tem de ir para o cliente.
2. Verifique $\lambda_1s<1$ para a classe essencial no pior pico, com folga.
3. Faça a classe viajar com o pedido e desempate por uma chave estável.
4. Separe nos gráficos: oferecido, atendido, recusado por classe, latência só dos atendidos.
5. Marque um dia por trimestre para ligar a versão degradada de propósito.
