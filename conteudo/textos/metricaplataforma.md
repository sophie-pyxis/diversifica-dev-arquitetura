# ideia
## Uma plataforma vende tempo, e o cliente não pode ir embora
A primeira passada mandou medir a espera, o autosserviço e a comparação com quem está fora. Falta dizer por que essas três, e não a quantidade de recursos ou de usuários.

Uma padaria sabe que erra quando a fila some. A clientela tem dinheiro na mão e outra padaria na esquina. Uma plataforma interna não tem nenhum dos dois sinais. Quem usa não paga na hora, e muitas vezes não pode escolher outra. Ela é, na linguagem da economia, uma fornecedora única de clientes presos. Nessa situação o uso mede obediência, e o silêncio pode ser desistência.

A medida entra no lugar do mercado que falta. Ela precisa responder ao que o preço e a saída responderiam: isto me poupa algo? O quê, quanto, e para quem?

::: definicao O valor de uma plataforma interna, nesta aula
A diferença entre o que as outras equipes gastam em tempo, atenção e risco para entregar **com** a plataforma e o que gastariam **sem** ela, menos o que a plataforma custa. O primeiro termo se observa. O segundo não se observa nunca: ele precisa ser estimado, com uma comparação e com premissas escritas.
:::

A definição é da aula. O "sem ela" é o que separa medir de provar. Quem mostra um gráfico que cai está medindo. Quem diz que a plataforma o derrubou está afirmando algo sobre um mundo que não aconteceu.

O que faz uma plataforma dar autonomia, e como contar os pedidos de ajuda, está em [aula:plataformatime]. As medidas de entrega de um serviço estão em [aula:dora]. Aqui o assunto é a espera, o que ela vale e o que se pode atribuir à plataforma. As fórmulas aparecem com um exemplo ao lado; quem quiser pode ler o exemplo primeiro.

## Quatro relógios que recebem o mesmo nome
"Tempo de entrega" aparece em slides com pelo menos quatro sentidos. Trocar um pelo outro produz melhora sem que nada mude.

| Relógio | Começa | Para | O que a plataforma controla |
|---|---|---|---|
| Espera por um recurso | a pessoa precisa | a pessoa consegue usar | quase tudo |
| Primeira entrega | a equipe chega à plataforma | algo dela está em produção | muito, e também o que a equipe já sabia |
| Tempo de mudança | começa o trabalho na mudança | a mudança está em produção | uma parte: do código pronto em diante |
| Ideia até o cliente | alguém pede | alguém usa | pouco |

A rede de lojas britânica John Lewis relata ter usado, no começo da sua plataforma, três relógios parecidos: criar o espaço da equipe, publicar pela primeira vez e atender o primeiro cliente. Uma observação do relato vale mais do que os números. Medir quem demorava para publicar dava à equipe da plataforma uma razão para ir conversar. Muitas vezes o que travava era um processo de aprovação, e não uma ferramenta [@jlp2026]. É um texto da própria equipe, no blog de quem vende a nuvem usada por ela.

Quanto mais longe o relógio vai, mais gente está dentro dele. A plataforma do Banco Alameda pode responder pela espera do ambiente. Pelo tempo da ideia ao cliente, responde junto com vinte outras coisas.

Onde o relógio começa muda também de quem é a espera, e o que isso esconde está demonstrado em [aula:littleproc]. A regra curta é: **meça do lado de quem precisa, e guarde o interno para achar a causa.**

## A média é uma mistura, e isso diz onde trabalhar
A aula mostrou que 30,6 horas não descrevem ninguém. O número tem outro uso. Seja $p$ a fração que se serve sozinha, $m_1$ a espera média dela e $m_2$ a espera média do guichê. Então

$$ m = p\,m_1 + (1-p)\,m_2 $$

No Alameda, $p = 0{,}7$, $m_1 = 10/7 \approx 1{,}4$ hora e $m_2 = 296/3 \approx 98{,}7$ horas. A fórmula responde a uma pergunta que a equipe de Nilo faz toda semana: melhorar o quê?

- **Passar mais gente para o autosserviço.** Cada ponto percentual vale $(m_2-m_1)/100$, perto de 1 hora na média. De 70% para 80%, a média cai de 30,6 para 20,9.
- **Encurtar o guichê.** Cada hora a menos ali vale $(1-p)$, ou 0,3 hora. Cortar o guichê pela metade leva a média a 15,8.
- **Deixar o botão mais rápido.** Zerar por completo a espera do balcão tira 1 hora da média.

```svg alt="Quatro barras com a média de espera: hoje 30,6 horas; botão instantâneo 29,6; autosserviço em 80% 20,9; guichê pela metade 15,8" legenda="Cada barra é a média do mês se só aquela mudança acontecesse. Acelerar o botão, que é o que mais aparece na demonstração, quase não muda nada."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="20" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">média de espera, em horas</text><text x="20" y="54" font-size="15" fill="#e6edf3" text-anchor="start">hoje</text><rect x="20" y="62" width="294" height="18" rx="4" fill="#a9b7c6"/><text x="321.76" y="77" font-size="16" fill="#a9b7c6" text-anchor="start" font-weight="700">30,6</text><text x="20" y="106" font-size="15" fill="#e6edf3" text-anchor="start">botão instantâneo</text><rect x="20" y="114" width="284" height="18" rx="4" fill="#6aaeff"/><text x="312.16" y="129" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">29,6</text><text x="20" y="158" font-size="15" fill="#e6edf3" text-anchor="start">autosserviço de 70% para 80%</text><rect x="20" y="166" width="201" height="18" rx="4" fill="#34d399"/><text x="228.64" y="181" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">20,9</text><text x="20" y="210" font-size="15" fill="#e6edf3" text-anchor="start">guichê na metade do tempo</text><rect x="20" y="218" width="152" height="18" rx="4" fill="#facc15"/><text x="179.68" y="233" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">15,8</text></svg>
```

Dois avisos. A conta supõe que quem migra para o balcão passa a esperar como quem já estava lá. Os três pedidos do guichê podem ser justamente os difíceis. E, se só os fáceis migrarem, $m_2$ **sobe**, porque ficaram os piores. Um guichê que parece ter piorado depois de uma automação pode estar funcionando igual, com outra clientela.

Por isso o guichê nunca se mede sozinho. Publique $p$, $m_1$ e $m_2$ juntos, com a lista do que cada lado atende.

## O governo britânico já tinha quatro medidas para o mesmo problema
Serviço público tem a mesma dificuldade da plataforma: o cidadão não troca de governo. O manual de serviços do Reino Unido manda calcular quatro coisas, e as duas menos conhecidas são as que mais servem aqui.

A **taxa de conclusão** divide quem terminou por quem começou. Falhou quem desistiu no meio, inclusive quem saiu de uma página de erro [@gdscompl]. Uma plataforma que só conta ambientes criados não enxerga quem abriu a tela e foi embora.

O **custo por transação** divide o custo total pelos casos concluídos, **somando todos os canais**, com o apoio a quem não consegue sozinho [@gdscost]. A regra impede uma mágica comum: anunciar que o autosserviço custa quase nada e deixar a hora de Rute na conta de outra área.

As outras duas são a satisfação e a parcela que usa o canal digital. A última é a mais fácil de subir por decreto, e a que menos diz.

## O mesmo número serve a duas conversas, e elas puxam para lados opostos
A espera de ponta a ponta entra em duas reuniões. Na primeira, a equipe de Nilo quer saber o que consertar. Na segunda, quer convencer a diretoria a manter a verba. As duas usam o mesmo gráfico e pedem coisas contrárias dele.

| | Para melhorar | Para prestar contas |
|---|---|---|
| Quem lê | quem constrói | quem paga |
| O que se procura | o pior caso | a tendência do conjunto |
| Erro mais tolerável | alarme falso | silêncio sobre um risco |
| O que acontece com um número ruim | vira trabalho da semana | vira ameaça à verba |
| Precisa de comparação? | quase nunca | sempre |

A tabela é da aula. O perigo está na última linha do meio. Se o número ruim ameaça a verba, a equipe aprende a não produzi-lo, e a primeira reunião fica cega. Duas saídas ajudam: fazer a conversa de melhoria com mais frequência e sem a diretoria, e combinar antes quais poucos números sobem, com que comentário. O que o medo faz com um número está em [aula:medonumero], e a folha que sobe, em [aula:execpainel].

## Três perguntas em ordem, porque cada uma depende da anterior
1. **O que aconteceu?** Espera, conclusão, estabilidade, com o relógio escrito e os casos ainda abertos na conta.
2. **A plataforma causou?** Comparação, com a premissa escrita e o que a derrubaria.
3. **Valeu o que custou?** Tempo devolvido, transformado em algo que a organização reconhece, contra o custo inteiro.

Muita apresentação responde à primeira e pula para a terceira. O salto é onde mora a frase "a plataforma economizou quatro dias".

# imagine
## A cozinha mostra a fila e esconde quem paga o aluguel
**Onde acerta.** O relógio da cozinha é o de quem cozinha: chegou, serviu. A panela mais cara do mundo não encurta esse tempo se a pessoa espera no guichê por uma faca.

**Onde engana.** Na cozinha compartilhada, a fila do guichê se vê. Na plataforma, a fila é invisível. Tainá esperou cinco dias em silêncio, em outra sala, e Nilo só soube porque ela riu na hora certa. O que na cozinha é cena, na empresa precisa ser registro.

**O que esconde.** Alguém paga o aluguel, lava o forno e repõe o tempero. A história não diz quanto, nem se as pessoas cozinhariam mais barato em casa. Também não diz quem entrou primeiro. Se as melhores cozinheiras do bairro foram as primeiras a usar o espaço, os pratos bons de lá provam pouco sobre o forno.

# preveja
## Quase todo mundo acha que acelerou; metade acelerou
João Helis Bernardo, Daniel Alencar da Costa, Uirá Kulesza e Christoph Treude fizeram as duas perguntas que raramente andam juntas: o que o registro mostra e o que as pessoas acham. O caso é a integração contínua, a prática de juntar e testar o código a cada envio, com um serviço automático. É uma peça típica de plataforma.

Eles mediram 162.653 contribuições de código em 87 projetos abertos, antes e depois de adotar o serviço. Entre os 72 projetos em que o tempo de entrega mudou de modo detectável, só 37, ou 51,3%, ficaram **mais rápidos** [@bernardo2023, p. 12-13]. Depois ouviram participantes desses projetos. De 441 que responderam, 338, ou 77%, concordaram que a prática encurta a entrega [@bernardo2023, p. 20].

```svg alt="Duas barras: 77% das pessoas acham que a entrega acelerou; 51,3% dos projetos com mudança detectável aceleraram" legenda="A linha tracejada marca a metade, o que uma moeda daria. As duas barras vêm do mesmo estudo e medem coisas diferentes: opinião de participantes e relógio dos projetos."
<svg viewBox="0 0 400 200" font-family="system-ui"><rect width="400" height="200" fill="#0f1419"/><text x="20" y="34" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">pessoas que acham que acelerou</text><rect x="20" y="46" width="300" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="20" y="46" width="231" height="30" rx="5" fill="#c084fc"/><text x="328" y="68" font-size="17" fill="#c084fc" text-anchor="start" font-weight="700">77%</text><text x="20" y="118" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">projetos que aceleraram</text><rect x="20" y="130" width="300" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="20" y="130" width="153.89999999999998" height="30" rx="5" fill="#34d399"/><text x="328" y="152" font-size="17" fill="#34d399" text-anchor="start" font-weight="700">51%</text><path d="M170 42V80M170 126V164" stroke="#e6edf3" stroke-width="2" stroke-dasharray="5 4"/><text x="170" y="186" font-size="15" fill="#a9b7c6" text-anchor="middle">metade</text></svg>
```

As pessoas não estão mentindo. Depois da adoção, cada versão passou a levar 31,7 contribuições na mediana, contra 9,2 antes [@bernardo2023, p. 14]. Entrava muito mais trabalho, e cada item podia esperar mais. Quem participa sente o ritmo e a confiança. O relógio de cada item conta outra coisa. **Perceber que melhorou e ter ficado mais rápido são duas medidas, e as duas interessam.**

## Dez pedidos cabem em quase qualquer história
A mediana do Alameda é de 2 horas. Quanto se pode confiar nela para o mês que vem? Existe um intervalo que não supõe nada sobre a forma dos dados. Ponha os dez valores em ordem: 1, 1, 1, 1, 2, 2, 2, 80, 96, 120. Se os pedidos são independentes e vêm do mesmo processo, a mediana verdadeira está entre o segundo e o nono valor com confiança de pelo menos 97,9%.

O segundo valor é 1. O nono é **96**. Dez pedidos não distinguem uma plataforma de 2 horas de uma de 4 dias. A demonstração está em "Linha a linha".

Isso não torna o mês inútil. Três pessoas esperaram dias, e isso é fato. O que não se pode fazer é comparar a mediana de outubro com a de novembro e comemorar.

## Facilitar um pedido costuma aumentar os pedidos
A previsão de quem monta o orçamento é que o autosserviço troca atendimento caro por atendimento barato, na mesma quantidade. Um banco permite conferir.

Dennis Campbell e Frances Frei, de Harvard, acompanharam por 30 meses clientes de um grande banco dos Estados Unidos que passaram a usar o banco pela internet. Eles deixaram de usar parte dos canais automáticos. Usaram **mais** a agência e a central de atendimento, que são os canais caros. O total de transações subiu bastante, e o custo médio estimado para atender cada cliente também. O ganho apareceu em outro lugar: quem usava o canal digital permanecia mais tempo no banco, mesmo com correção para o fato de que essa clientela se escolheu [@campbell2010].

É outro país, outra época e outro tipo de cliente. O mecanismo atravessa bem: quando pedir fica barato, pede-se mais. No Alameda, um botão que cria ambientes em uma hora pode dobrar os ambientes, e cada um custa dinheiro por mês enquanto ninguém o desliga. Isso pode ser ótimo, se as equipes estavam deixando de testar. Pode ser desperdício. Antes de lançar, escreva a previsão dos dois números: a espera e a **quantidade**.

## A espera que se sente tem forma, e não só tamanho
Prevê-se que a insatisfação acompanha as horas. Acompanha, e com uma curva. Robert Bray analisou 4,68 milhões de entregas da rede logística do Alibaba, em que a pessoa via cada etapa do pacote e dava uma nota. Etapa parada no fim irritava mais do que etapa parada no começo. Em uma entrega de 100 horas, ter o movimento concentrado mais perto do fim valia, na nota, quase o mesmo que chegar 27 horas antes [@bray2023, p. 812].

Pacote não é ambiente de teste, e consumidor não é colega. A sugestão para o guichê ainda é razoável: mostrar a etapa em que o pedido está, e não o deixar parado depois da última aprovação. Tainá esperou 119 horas sem saber se alguém tinha visto.

Cuidado com o passo seguinte. Ryan Buell e Michael Norton mostraram, em cinco experimentos simulados, que as pessoas podem preferir um site que demora mais, desde que ele pareça estar se esforçando [@buell2011]. Uma equipe pode subir a satisfação só melhorando a tela de espera. A satisfação sobe, e a mudança continua cinco dias atrasada. É um motivo para nunca publicar a nota sem as horas.

# rodar
## O mês fecha, e os piores pedidos ainda não terminaram
O slide de Nilo tinha um privilégio: os dez pedidos já estavam resolvidos. Mude um detalhe. No último dia do mês, Tainá e outra pessoa ainda esperam. Uma está há 120 horas na fila; a outra, há 96. O sistema de chamados calcula o tempo de quem fechou, e as duas ficam de fora.

```python rodar
def curva(pedidos):
    fica, passos = 1.0, []
    for t in sorted({t for t, saiu in pedidos if saiu}):
        esperando = sum(h >= t for h, _ in pedidos)
        sairam = sum(h == t and saiu for h, saiu in pedidos)
        fica *= 1 - sairam / esperando
        passos.append((t, esperando, sairam, fica))
    return passos


fechados = [1, 1, 1, 1, 2, 2, 2, 80]
abertos = [96, 120]
pedidos = [(h, True) for h in fechados]
pedidos += [(h, False) for h in abertos]

media = sum(fechados) / len(fechados)
print(f"media so dos fechados: {media:.1f} horas")
for t, esperando, sairam, fica in curva(pedidos):
    print(f"ate {t:>2} h: {sairam} de {esperando} saem,", end=" ")
    print(f"{fica:.0%} seguem esperando")
```

A média dos fechados é de 11 horas. A média verdadeira, quando todos terminarem, será de pelo menos 30,6. O relatório melhora **porque** duas pessoas continuam presas. Quanto pior o guichê no fim do mês, mais bonito fica o número.

::: teorema A média dos fechados nunca conta a história pior
Seja $X$ a espera de um pedido e $\tau$ o tempo, igual para todos, que ele teve para terminar até o fechamento, com chance positiva de terminar. Então $E[X \mid X \le \tau] \le E[X]$, e a igualdade só vale quando todo pedido termina a tempo.
:::

::: demonstracao
Escreva $q = \Pr[X \le \tau]$. A média total é $E[X] = q\,E[X \mid X \le \tau] + (1-q)\,E[X \mid X > \tau]$. O segundo valor esperado é maior que $\tau$, e o primeiro é no máximo $\tau$. Uma média ponderada entre um número e outro maior fica acima do menor. Se $q = 1$, as duas coincidem.

Na vida, cada pedido abre em um dia e tem um tempo diferente. A primeira parte continua valendo se esse tempo não depende da espera. A chance de um pedido já ter terminado, $g(x) = \Pr[\tau \ge x]$, nunca cresce com a espera $x$. A média dos fechados é $E[X\,g(X)]/E[g(X)]$, que dá menos peso às esperas longas, e por isso não passa de $E[X]$.
:::

O remédio tem mais de sessenta anos. Edward Kaplan e Paul Meier o publicaram em 1958 para estudos em que parte das pessoas ainda está viva quando a pesquisa acaba [@kaplan1958]. A ideia cabe em uma frase: a cada momento em que alguém sai, divida quem saiu por quem ainda estava esperando, **contando os abertos entre os que esperam**. Quem está aberto há 96 horas é prova de que uma espera passou de 96.

A saída do programa diz o que o slide deveria dizer: 7 em cada 10 resolvem em até 2 horas; 2 em cada 10 passam de 80 horas, e não sabemos ainda por quanto.

```svg alt="Curva em degraus: 100% esperando no início, 30% depois de 2 horas, 20% depois de 80 horas, e dois pedidos ainda abertos em 96 e 120 horas" legenda="Cada degrau é alguém que saiu da fila. Os círculos vermelhos são pedidos abertos: a curva passa por eles sem descer. A média dos fechados não enxerga esse trecho."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><path d="M52 30V188H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="46" y="193" font-size="15" fill="#a9b7c6" text-anchor="end">0%</text><text x="46" y="118.0" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><text x="46" y="43" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><text x="52.0" y="208" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="156.0" y="208" font-size="15" fill="#a9b7c6" text-anchor="middle">40</text><text x="260.0" y="208" font-size="15" fill="#a9b7c6" text-anchor="middle">80</text><text x="364.0" y="208" font-size="15" fill="#a9b7c6" text-anchor="middle">120</text><path d="M52.0 38H54.6V98.0H57.2V143.0H260.0V158.0H364.0" fill="none" stroke="#facc15" stroke-width="3.5"/><circle cx="301.6" cy="158.0" r="7" fill="#0f1419" stroke="#fb8b8b" stroke-width="3"/><circle cx="364.0" cy="158.0" r="7" fill="#0f1419" stroke="#fb8b8b" stroke-width="3"/><text x="74" y="72" font-size="15" fill="#34d399" text-anchor="start">7 de 10 saem</text><text x="74" y="92" font-size="15" fill="#34d399" text-anchor="start">em até 2 horas</text><text x="332.8" y="142.0" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">ainda abertos</text><text x="218" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">horas desde o pedido</text><text x="14" y="18" font-size="15" fill="#a9b7c6" text-anchor="start">quem segue esperando</text></svg>
```

::: limite Quando a curva também engana
O método supõe que os pedidos abertos no fechamento não são diferentes dos outros por um motivo ligado ao tempo que ainda vão levar. Se o sistema fecha sozinho os chamados sem resposta, ou se a equipe segura os difíceis, a hipótese cai. E com dez pedidos a curva é um desenho grosseiro. A relação entre a idade dos abertos e o tempo dos concluídos é assunto de [aula:littleproc].
:::

Há um jeito mais silencioso de sumir com uma espera. Antonio Castellanos, Galit Yom-Tov e Yair Goldberg estudaram atendimento por mensagem de texto em 33 empresas. Entre as pessoas que abandonavam a fila, 69,5% iam embora **sem avisar**, e o sistema as tratava como atendidas ou perdia o tempo de quem ia responder [@castellanos2024, p. 1]. Chamado interno tem dono e endereço, e por isso o caso é mais ameno. A pergunta cabe assim mesmo: dos chamados fechados como "sem retorno", quantas pessoas tinham resolvido por fora?

## Dois dias de ganho que ninguém produziu
O desafio da primeira passada chegou a 2 dias, com um aviso: se as equipes mais organizadas entraram primeiro, até esses 2 dias podem ter outra origem. Veja o caso contrário, que é mais traiçoeiro. As equipes que entraram foram as que estavam **em crise**.

A simulação cria 2.000 equipes. Cada uma tem um ritmo próprio, em torno de 9 dias, e uma sorte que muda a cada trimestre. No segundo trimestre, todas melhoram 2 dias, por um motivo geral. A plataforma **não faz nada**. As 600 equipes com pior tempo no primeiro trimestre são convencidas a entrar.

```python rodar
import random


def equipes(quantas, semente):
    sorte = random.Random(semente)
    lista = []
    for _ in range(quantas):
        ritmo = sorte.gauss(9, 1.5)
        antes = ritmo + sorte.gauss(0, 1.65)
        depois = ritmo - 2 + sorte.gauss(0, 1.65)
        lista.append((antes, depois))
    return sorted(lista, reverse=True)


def media(grupo, coluna):
    return sum(e[coluna] for e in grupo) / len(grupo)


todas = equipes(2000, 1)
usam, fora = todas[:600], todas[600:]
quedas = []
for nome, grupo in (("usam", usam), ("fora", fora)):
    a, d = media(grupo, 0), media(grupo, 1)
    quedas.append(a - d)
    print(f"{nome}: de {a:.1f} para {d:.1f} dias")
print(f"diferenca: {quedas[0] - quedas[1]:.1f} dias")
```

Quem usa caiu mais de 3 dias. Quem está fora, menos de 1,5. A diferença é de 2,1 dias, quase igual à da aula, e a plataforma é um botão desligado.

O que aconteceu? Parte das equipes escolhidas estava em um trimestre de azar. O azar não se repete, e elas voltam ao próprio ritmo. Quem estava fora tinha um pouco de sorte, e também volta. A conta de subtrair um grupo do outro não remove isso, porque o defeito está na **escolha** de quem entra.

É a regressão à média, a mesma que faz uma diretoria achar que bronca funciona, em [aula:execpainel]. O guia de Baker e colegas descreve a condição em geral: se a escolha de quem entra depende de um choque passageiro no período de antes, a comparação só vale com hipóteses mais fortes [@baker2025, p. 10].

Três perguntas pegam esse erro antes do slide:

1. **Por que estas equipes entraram agora?** "Porque estavam atrasadas" é a resposta perigosa.
2. **Como elas estavam há um ano?** Se o tempo de antes já era de 9 dias e só no último trimestre foi a 11,6, a linha de base é um pico.
3. **O que aconteceu com equipes igualmente atrasadas que não entraram?** Esse é o grupo de comparação.

## Quando todo mundo usa, compare com a linha que já vinha caindo
O banco da primeira passada obrigou as cinco equipes. Não sobrou ninguém fora, e a conta de subtrair grupos fica impossível. Resta o tempo.

O caminho ingênuo compara a média de antes com a de depois. Veja um caso inventado, com o tempo de mudança em dias, mês a mês. A obrigação começou no sétimo mês.

| Seis meses antes | Seis meses depois |
|---|---|
| 12,0 · 11,8 · 11,3 · 11,2 · 10,7 · 10,5 | 10,1 · 9,6 · 9,2 · 8,9 · 8,6 · 8,2 |

A média cai de 11,25 para 9,1. São 2,15 dias, e dá um belo slide. Mas o tempo **já caía** antes, perto de 0,31 dia por mês. Prolongue essa reta: sem nenhuma plataforma, ela chegaria ao décimo segundo mês em 8,6. O observado foi 8,2. Em média, os seis meses ficaram só 0,28 dia abaixo da reta. Quase todo o ganho anunciado é a continuação do que vinha acontecendo.

A técnica se chama **série temporal interrompida**, e a saúde pública a usa quando uma lei vale para o país inteiro. O tutorial de James Lopez Bernal, Steven Cummins e Antonio Gasparrini traz as regras que evitam o autoengano. A data da mudança precisa ser clara. O formato esperado do efeito, um degrau, uma inclinação nova ou um atraso, é escolhido **antes** de olhar os dados. Estações do ano e outros acontecimentos da mesma época precisam ser considerados. Não há número mágico de pontos, e séries curtas têm pouca força [@bernal2017].

Seis meses de cada lado é pouco. O maior inimigo é o que aconteceu no mesmo mês: uma reorganização, um congelamento de fim de ano, uma equipe nova. Uma segunda medida ajuda a pegá-lo. Escolha algo que a plataforma **não** deveria mudar, como o tempo de contratação de fornecedores. Se ele também caiu, a causa mora em outro lugar.

Essa é uma boa razão prática contra a obrigação no primeiro dia. Quem obriga todos de uma vez perde, junto com a escolha, a chance de saber se deu certo.

## Entrar em ondas complica a conta de subtrair
Quase nenhuma plataforma chega a todos no mesmo dia. Uma equipe entra em janeiro, outra em abril, e há quem nunca entre. Parece ótimo para comparar. Também arma uma cilada que a economia só descreveu bem há poucos anos.

Veja três equipes fictícias, com o tempo de mudança em dias.

| Equipe | 1º trimestre | 2º trimestre | 3º trimestre |
|---|---|---|---|
| Cartões, entra no 2º | 10 | 8 | 4 |
| Seguros, entra no 3º | 10 | 10 | 8 |
| Agência, nunca entra | 10 | 10 | 10 |

A plataforma ajudou as duas, e o ganho de Cartões cresceu com a prática. Alguém quer saber o efeito em Seguros e usa Cartões como comparação, porque "Cartões já era usuária e não mudou de situação". Seguros caiu 2 dias no 3º trimestre. Cartões caiu 4. A conta dá $-2-(-4) = +2$: a plataforma teria **atrasado** Seguros em dois dias.

O erro é usar como régua alguém que ainda está mudando por causa da mesma plataforma. Com Agência na comparação, o efeito em Seguros é de 2 dias a menos, e em Cartões, de 2 e depois de 6.

A solução de Brantly Callaway e do brasileiro Pedro Sant'Anna é organizar a conta por turma de entrada. Cada turma se compara só com quem ainda não entrou ou nunca entrou, e depois se juntam os resultados com pesos declarados [@callaway2021, p. 1]. O guia prático de Andrew Baker e colegas resume o espírito: mesmo desenhos complicados são somas de comparações de dois grupos em dois momentos, e cada uma precisa fazer sentido sozinha [@baker2025, p. 2].

::: debate Quanto isso atrapalha na prática?
A descoberta causou alarme. Peter Hull refez 1.430 análises de 116 artigos de economia com o método antigo e com os novos. O sinal do resultado trocou em 12% a 14,9% dos casos, parte disso por puro ruído, e ele conclui que o problema pode ser menos grave na prática do que na teoria [@hull2026, p. 1-2]. É um texto de novembro de 2026, ainda sem revisão por pares, feito com ajuda de inteligência artificial.

As duas coisas convivem. Na média dos artigos, o susto foi grande demais. Na sua empresa, com quatro equipes e um efeito que cresce, a cilada da tabela acontece com facilidade, e evitá-la custa escolher outra linha para comparar.
:::

# linhas
## Quanto dez pedidos permitem dizer, com a conta aberta
A quarta linha resume os dez com uma mediana. Este é o intervalo prometido em "Preveja".

::: teorema Intervalo para a mediana sem supor a forma dos dados
Sejam $n$ esperas independentes, da mesma origem, com mediana $\theta$ e distribuição contínua. Em ordem, $X_{(1)} \le \dots \le X_{(n)}$. Então, para $k < n/2$,
$$ \Pr\left[X_{(k)} \le \theta \le X_{(n+1-k)}\right] = 1 - 2\sum_{i=0}^{k-1}\binom{n}{i}\frac{1}{2^n} $$
:::

::: demonstracao
Conte quantas das $n$ esperas ficaram abaixo de $\theta$. Cada uma fica com chance $1/2$, por definição de mediana, e a contagem $B$ é binomial. O valor $X_{(k)}$ passa de $\theta$ exatamente quando menos de $k$ esperas ficaram abaixo, isto é, $B \le k-1$. Do outro lado, $X_{(n+1-k)}$ fica abaixo de $\theta$ quando menos de $k$ ficaram acima, e isso tem a mesma chance, por simetria. Os dois eventos não ocorrem juntos. Subtraia as duas chances de 1.
:::

Com $n = 10$ e $k = 2$, a conta dá $1 - 2 \times 11/1024 = 97{,}9$%. Horas arredondadas geram empates, e aí a confiança é pelo menos essa. O intervalo do Alameda vai de 1 a 96 horas.

Mude só o tamanho. Com 100 pedidos e as mesmas proporções, o intervalo fica preso entre os valores baixos, e "2 horas" vira uma afirmação sustentada. A lição para o painel é direta: **ao lado de toda mediana, escreva de quantos casos ela veio.** Abaixo de uns trinta pedidos, mostre os pontos, e não o resumo. O trinta é um costume da aula, e não um limite provado.

A cauda pede ainda mais dados. Para falar do p99, o tempo que só 1 em cada 100 ultrapassa, dez pedidos não dizem quase nada. O assunto está em [aula:percentil].

## O que a conta de subtrair grupos mede de verdade
Sejam $U_0, U_1$ os tempos médios de quem usa, antes e depois, e $F_0, F_1$ os de quem está fora. Chame de $U_1^{*}$ o tempo que quem usa **teria** no segundo período sem a plataforma. Ninguém viu $U_1^{*}$.

::: teorema A diferença das diferenças é o efeito mais um erro com nome
$$ (U_1 - U_0) - (F_1 - F_0) = \underbrace{(U_1 - U_1^{*})}_{\text{efeito em quem usa}} + \underbrace{(U_1^{*} - U_0) - (F_1 - F_0)}_{\text{diferença de tendência}} $$
:::

::: demonstracao
Some e subtraia $U_1^{*}$ no primeiro parêntese do lado esquerdo e reagrupe.
:::

É só álgebra, e decide a discussão. O número calculado é igual ao efeito **se, e somente se**, a segunda parcela for zero: sem a plataforma, os dois grupos teriam mudado a mesma quantidade. O nome dessa hipótese é **tendências paralelas**. Ela não exige que os grupos sejam parecidos. Exige que mudem parecido [@baker2025, p. 8]. E não se prova, porque envolve o que não aconteceu.

```svg alt="Quem usa cai de 10 para 6 dias; quem está fora, de 9 para 7; uma linha tracejada paralela à de fora leva quem usa de 10 a 8" legenda="A linha tracejada nunca foi observada: é a de fora, deslocada. O efeito de 2 dias é a distância entre ela e a verde. Se a tracejada fosse mais inclinada, o efeito encolheria."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M70 82L270 146" stroke="#6aaeff" stroke-width="3.5"/><path d="M70 50L270 114" stroke="#a9b7c6" stroke-width="3" stroke-dasharray="7 5"/><path d="M70 50L270 178" stroke="#34d399" stroke-width="3.5"/><path d="M282 114V178" stroke="#facc15" stroke-width="4"/><path d="M276 114h12M276 178h12" stroke="#facc15" stroke-width="3"/><circle cx="70" cy="50" r="6" fill="#34d399"/><circle cx="70" cy="82" r="6" fill="#6aaeff"/><circle cx="270" cy="114" r="6" fill="#a9b7c6"/><circle cx="270" cy="146" r="6" fill="#6aaeff"/><circle cx="270" cy="178" r="6" fill="#34d399"/><text x="58" y="55" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">10</text><text x="58" y="87" font-size="16" fill="#6aaeff" text-anchor="end" font-weight="700">9</text><text x="296" y="118" font-size="15" fill="#a9b7c6" text-anchor="start">8, suposto</text><text x="296" y="151" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">2 dias</text><text x="256" y="200" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">quem usa: 6</text><text x="78" y="165" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">fora: de 9 para 7</text><text x="70" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">antes</text><text x="270" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">depois</text><text x="14" y="20" font-size="15" fill="#a9b7c6" text-anchor="start">tempo de mudança, em dias</text></svg>
```

A hipótese fica fraca justamente quando alguém escolhe quem entra. Se a escolha depende de um trimestre especialmente ruim, ela falha, como a simulação mostrou [@baker2025, p. 10].

**"Mas eu olhei o passado, e as linhas andavam juntas."** Ajuda, e prova menos do que parece. Jonathan Roth, Pedro Sant'Anna, Alyssa Bilinski e John Poe explicam por quê. Com poucos dados, o teste do passado deixa passar diferenças importantes. Uma diferença de tendência que o teste só pegaria metade das vezes faz também encontrar um efeito falso metade das vezes [@roth2023, p. 30]. Em simulações com base em artigos publicados, desvios desse tamanho geravam erros tão grandes quanto o efeito estimado, ou maiores [@roth2023, p. 31].

O que fazer, então, com os 2 dias do Alameda? Diga quanto de erro o derrubaria.

| Se, sem a plataforma, quem usa melhorasse... | O efeito seria de |
|---|---|
| o mesmo que os outros | 2 dias |
| meio dia a mais que os outros | 1,5 dia |
| 1 dia a mais | 1 dia |
| 2 dias a mais | nenhum |

E ponha ao lado o que se sabe: no ano anterior, quem usa melhorou mais do que os outros em quanto? Se foi em meio dia, a frase honesta é "de 1,5 a 2 dias, se o passado servir de guia". É menos vistosa e aguenta uma pergunta.

### A conta é mais velha do que a planilha
O guia de Baker e colegas data as primeiras aplicações da ideia nos anos 1840, com o médico Ignaz Semmelweis, e em 1855, com John Snow [@baker2025, p. 1]. São dois nomes da história da saúde pública, de uma época sem computador e sem regressão. A conta cabia em quatro médias, e ainda cabe.

O que mudou desde então foi a exigência de dizer **por que** o grupo de comparação serve de régua. Para o Alameda, essa história precisa responder a três coisas: como as equipes de fora foram parar lá, se algo mais mudou só para um dos lados e se elas usaram a plataforma por tabela, pedindo favor a um colega. Uma tabela de quatro números sem essa história é aritmética.

## Quantos pedidos são precisos para enxergar meio dia
A diretoria pergunta em dezembro se a mudança de outubro funcionou. Antes de responder, calcule se haveria como saber. Suponha dois grupos de mesmo tamanho $n$, com desvio-padrão $\sigma$, e um efeito verdadeiro $\delta$. Para detectar $\delta$ em 80% das vezes, com o critério usual de 5% de alarme falso, a conta aproximada é

$$ n \approx \frac{2\,(1{,}96 + 0{,}84)^2\,\sigma^2}{\delta^2} \approx \frac{16\,\sigma^2}{\delta^2} $$

Ela vem de uma ideia simples. A diferença entre duas médias oscila com desvio $\sigma\sqrt{2/n}$. Para ser vista, precisa valer umas 2,8 vezes essa oscilação. Isolar $n$ dá a fórmula.

Ponha o tempo de mudança do banco com desvio de 3 dias. Para enxergar 1 dia de diferença, são uns 141 trabalhos em cada grupo. Para enxergar meio dia, 565. Cortar o efeito pela metade **quadruplica** a amostra.

Com o guichê acontece o contrário. A espera caiu de 4 dias para 2 horas em uma parte dos casos: o efeito é enorme, e poucas dezenas bastam para vê-lo. A regra prática é dizer, junto com a medida, o menor efeito que ela conseguiria mostrar. "Não vimos diferença" e "não havia como ver uma diferença menor que 2 dias" são frases muito diferentes para quem vai cortar uma verba.

Esperas têm cauda longa, e a fórmula supõe médias bem-comportadas. Com caudas assim, ela é otimista. Trate o resultado como piso.

## Uma hora de espera não é uma hora perdida
A terceira pergunta pede dinheiro. O atalho é multiplicar horas de espera pelo salário. Está errado nos dois sentidos. Enquanto Tainá esperou 120 horas, ela não ficou olhando a parede: fez outra coisa. E, ao mesmo tempo, algo que dependia dela parou, o que pode custar muito mais do que o salário.

Separe três parcelas:

- **Atenção**: minutos de gente gastos para pedir, cobrar, explicar de novo e retomar o que ficou pela metade. Multiplica por custo de hora.
- **Atraso**: o que a entrega deixou de render enquanto esperava. É o custo de atraso, de [aula:atrasocusto].
- **Trabalho do guichê**: a hora de Rute, mais o que ela deixou de fazer.

A parcela da atenção é a mais difícil de ver, e há uma armadilha nela. Parece natural supor que a pessoa interrompida por um chamado parado demore mais. Gloria Mark, Daniela Gudith e Ulrich Klocke fizeram um experimento com tarefas de escritório e acharam o contrário: quem foi interrompido terminou **mais rápido**, sem perda detectável de qualidade, e relatou mais estresse, mais frustração, mais pressão de tempo e mais esforço [@mark2008, p. 107]. As pessoas compensam correndo. O estresse já aparecia depois de vinte minutos [@mark2008, p. 110].

É um experimento de laboratório, curto, com tarefas de responder mensagens. Ele não mede um projeto de três meses. O que ele tira da mesa é a certeza de que o custo de ficar cobrando um pedido aparecerá nas horas trabalhadas. Pode aparecer no cansaço de quem cobra. Por isso, em vez de converter interrupção em dinheiro com um fator tirado de um slide, conte as cobranças por pedido, "perguntei quatro vezes", e pergunte a cinco pessoas como foi a semana. É um dado menor e verdadeiro.

Agora o ponto em que a plataforma se paga. Seja $F$ o custo mensal da equipe da plataforma, $N$ os pedidos por mês, $c_g$ o custo de gente por pedido no guichê e $c_s$ no autosserviço, $d$ o custo de um dia de atraso por pedido e $\Delta$ os dias poupados. Compensa quando

$$ N\,(c_g - c_s + d\,\Delta) \ge F $$

Ponha números inventados. A plataforma custa 180 mil por mês. Um pedido no guichê consome 900 em horas de gente; no balcão, 40. Sem contar atraso, são precisos $180.000/860 \approx 210$ pedidos por mês. O Alameda tem **dez**.

Com dez pedidos, a economia de trabalho é de 8,6 mil. Os outros 171,4 mil precisam vir do atraso evitado. São perto de 4 dias por pedido, e cada dia teria de valer uns 4.200. Pode valer, se cada ambiente destrava um produto. Pode não valer. O certo é que "poupamos horas de trabalho" não sustenta essa plataforma, e a diretora financeira vai fazer essa conta em dois minutos.

::: exemplo A frase que sobrevive à diretora financeira
"A plataforma custa 180 mil por mês. O trabalho que ela evita paga 8,6 mil. O restante se justifica se cada dia de espera por um ambiente custar pelo menos 4.200. Nos três últimos pedidos, a área de produto estima 9 mil, 6 mil e zero. Com dez pedidos por mês, estamos no limite. Com trinta, compensa com folga."
:::

O custo inteiro inclui quem usa: tempo para aprender, para migrar e para manter o que a plataforma ainda não cobre. O manual britânico pede o mesmo, somar todos os canais e o apoio [@gdscost]. O custo por unidade do que o cliente recebe continua em [aula:unitario] e em [aula:custotransacao].

O número de pedidos manda mais do que qualquer outra premissa. Com os mesmos custos e cerca de 4 dias poupados por pedido, este é o valor que um dia de atraso precisaria ter para a plataforma empatar:

| Pedidos por mês | Trabalho evitado | Quanto cada dia precisa valer |
|---|---|---|
| 10 | 8,6 mil | 4.230 |
| 30 | 25,8 mil | 1.269 |
| 100 | 86 mil | 232 |
| 300 | 258 mil | nada: o trabalho já paga |

Mostre a tabela, e não a linha que mais agrada. Ela transforma uma discussão sobre fé em plataforma em uma pergunta verificável: quantos pedidos esperamos no ano que vem, e por quê?

## Abrir a espera em etapas mostra quem não está na sala
Rute trabalhou 1 hora e o pedido levou 120. A fração de trabalho é menor que 1%. Contratar outra Rute reduziria no máximo a parte da fila que é falta de gente. Para saber, registre quatro horários por pedido, e só quatro: pediu, alguém olhou, ficou pronto, a pessoa usou.

| Trecho | Pergunta que ele responde | Conserto provável |
|---|---|---|
| pediu até alguém olhar | O pedido sabe para onde ir? | formulário, fila única, aviso |
| olhou até ficar pronto | É trabalho ou é ida e volta por informação? | pedir tudo de uma vez, regra escrita |
| pronto até usar | A pessoa soube? Conseguiu? | aviso, instrução na tela |

O terceiro trecho quase nunca é medido. Um ambiente pronto na sexta à noite e descoberto na terça tem quatro dias de espera que a plataforma jura não existir. O mapa completo, com trabalho e fila de cada etapa, está em [aula:vsm].

Uma dissertação brasileira mostra o efeito de abrir o número. Emanuel Galhardo de Oliveira mediu a entrega de software em uma grande instituição financeira, na Universidade de Brasília. O tempo de mudança era de 9 dias em média, e a maior parte ficava na fase de implantação, depois do código pronto [@galhardo2025, p. 92]. Processos de liberação com várias aprovações manuais seguravam a evolução [@galhardo2025, p. 92]. Uma equipe que só visse os 9 dias poderia pedir programação mais rápida.

## Prometa uma faixa, e diga o que acontece fora dela
A quinta linha transformou a mediana em promessa. Uma promessa honesta tem três pedaços: para quem, em quanto tempo na maioria dos casos, e o que fazer quando passar disso.

| Versão | O que diz | O que quem lê entende |
|---|---|---|
| Slide original | "aqui, um ambiente sai em 2 horas" | o meu sai em 2 horas |
| Com a média | "em média, 30,6 horas" | o meu sai amanhã |
| Com a faixa | "pedido comum: até 2 horas em 9 de cada 10 vezes. Com dados de clientes: até 5 dias. Passou disso, chame Rute, que responde no mesmo dia" | sei em qual fila estou e o que fazer |

A terceira só pode ser escrita depois de separar os tipos de pedido, e obriga a plataforma a dizer **antes** em que fila cada pessoa cairá. Isso resolve boa parte da raiva de Tainá. Ela não reclamou de esperar cinco dias. Reclamou de ler "2 horas". Quando a promessa vira meta com consequência, o vocabulário certo é o de [aula:slxkpi].

## A espera se divide entre equipes de um jeito que a média não mostra
Some as horas por equipe, e não por pedido. No Alameda, imagine que os três pedidos do guichê sejam todos de câmbio. Então câmbio carrega 97% das horas de espera do banco. A plataforma tem um problema com **uma** equipe, provavelmente porque ela lida com dados que as outras não têm.

Se os três fossem de três equipes, o conserto seria outro. A soma é igual nos dois casos. Por isso, ao lado do tempo, publique a parcela de espera da equipe que mais espera, com a pergunta "o que ela tem de diferente?".

Cuidado com a leitura apressada. A equipe que mais espera pode ser a que mais pede, a que tem o trabalho mais delicado ou a que tem menos gente com tempo de aprender o botão. Uma unidade distante, um horário diferente ou uma tela sem versão acessível aparecem aqui antes de aparecer em uma reclamação. O número indica com quem conversar. Ele não diz de quem é a falta.

## A ficha da medida, preenchida
| Campo | Alameda, outubro |
|---|---|
| Decisão | Automatizar a aprovação dos casos comuns ou reservar uma hora diária de Rute |
| Relógio | Do pedido até o primeiro uso, em horas corridas |
| Casos | 10 pedidos; nenhum aberto no fechamento |
| Balcão | 7 de 10; de 1 a 2 horas |
| Guichê | 3 de 10; 80, 96 e 120 horas; parados na aprovação |
| Abandonos | 1 tela iniciada e não terminada; motivo desconhecido |
| Ao lado | Falha nas mudanças: 2 de 31; satisfação: conversa com 5 equipes |
| Comparação | Equipes fora da plataforma; entraram antes as que tinham mais prazo vencendo |
| O que não dizemos | Que a plataforma causou a queda no tempo de mudança |
| Custo | 180 mil por mês, mais 3 horas de Rute |
| Rever | Em janeiro, com pelo menos 30 pedidos |

A linha "o que não dizemos" é a mais rara em relatórios e a que mais compra confiança.

# quebre
## A ferramenta que "todo mundo sabe que acelera" acelerou metade
O uso obrigatório da primeira passada produz um número que não podia ser outro. Existe um erro mais educado: escolher uma medida em que se tem certeza do resultado e parar no primeiro gráfico favorável. O estudo da integração contínua mostra o que aparece quando alguém não para.

Só metade dos projetos com mudança detectável passou a entregar mais rápido. Na etapa anterior, a de aceitar a contribuição, foi pior: entre os 63 projetos com diferença significativa, em 46, ou 73%, a aceitação era mais rápida **antes** do serviço [@bernardo2023, p. 13]. As versões não saíram com mais frequência. Cada uma ficou maior [@bernardo2023, p. 14].

Então o serviço não presta? As autorias não dizem isso. O ganho principal, para elas, é processar mais contribuições no mesmo período e decidir melhor sobre cada uma [@bernardo2023, p. 1, 15]. A ferramenta melhorou uma coisa valiosa que não era a que se prometia. **Quem mede só a promessa conclui que falhou; quem não mede a promessa repete o anúncio.**

O estudo tem uma fraqueza que os próprios autores apontam. Projetos amadurecem, e um projeto mais velho é mais lento com ou sem serviço. Yunfang Guo e Philipp Leitner foram conferir. Refizeram as contas com os mesmos dados, depois com um método que separa a tendência anterior, depois com projetos novos e, por fim, com 28 projetos que nunca adotaram o serviço. O achado principal resistiu: o tempo de entrega muda pouco com a adoção. O grupo de comparação acrescentou uma peça. Só quem adotou passou a lidar com mais contribuições por versão. E apareceu uma explicação mais forte do que a ferramenta: contribuição aceita pouco antes de uma versão sai logo, e a que chega logo depois espera a próxima [@guo2019].

Ou seja, o que mais mandava no relógio era **de quanto em quanto tempo se publicava**. Uma equipe de plataforma que só olhasse a própria ferramenta otimizaria o pedaço errado.

O trabalho começou como dissertação de mestrado na Universidade Federal do Rio Grande do Norte, em 2017. Ela mediu também quantas contribuições já aceitas perdiam a próxima versão e ficavam para outra: 13,8% na mediana antes, 24% depois [@bernardo2017]. É um bom exemplo de medida que uma plataforma poderia copiar, porque descreve o que a pessoa sente: "ficou pronto, e não saiu".

## O maior questionário do setor encontrou ganho e perda na mesma página
O relatório DORA de 2024 perguntou sobre plataformas internas. As pessoas que usam uma relataram produtividade individual 8% maior, desempenho de equipe 10% maior e desempenho da organização 6% maior. Na mesma análise, a vazão de mudanças foi 8% **menor**, e a estabilidade, 14% **menor** [@dora2024, p. 49]. O relatório chama isso de surpreendente.

As explicações oferecidas são hipóteses, e o texto as apresenta assim. Mais sistemas no caminho podem somar passagens de mão. A facilidade de corrigir pode encorajar mudanças mais arriscadas. Ou a seta aponta ao contrário: organizações instáveis criam plataformas para se curar [@dora2024, p. 53-54]. A última é a armadilha das equipes em crise, dita por quem fez a pesquisa.

Um detalhe conversa com o banco que obrigou as cinco equipes. Entre quem era obrigado a usar **só** a plataforma para tudo, a vazão foi 6% menor [@dora2024, p. 53].

::: limite Como ler um relatório desses
São respostas a um questionário, em um momento só. Oitenta e nove por cento das pessoas disseram usar uma plataforma, com uma definição que o próprio relatório chama de ampla [@dora2024, p. 50]. O grupo "sem plataforma" é pequeno e provavelmente diferente. A linguagem do texto é de causa; o desenho permite falar de associação. O Google, que publica o relatório, vende nuvem. Use-o para escolher o que medir em casa: se você só acompanhar satisfação e produtividade percebida, a queda de estabilidade passa por baixo.
:::

## Dentro do Google, trocar de ferramenta também cansa
Lan Cheng e colegas acompanharam as mesmas pessoas ao longo do tempo, no Google, com 39 fatores e a pergunta sobre a própria produtividade. Comparar cada pessoa com ela mesma elimina o que nela não muda. Dezesseis fatores se ligaram à produtividade percebida [@cheng2022, p. 7].

Três deles interessam a uma equipe de plataforma. Compilações demoradas pesam contra. Ter que aprender plataforma, ferramenta ou infraestrutura nova pesa contra. E o ritmo de mudança das ferramentas atrapalha dos dois lados: rápido demais e lento demais [@cheng2022, p. 8].

O segundo achado raramente entra na conta. Toda migração promovida pela plataforma é custo de aprendizado para dezenas de equipes, e ele chega antes do ganho. O maior efeito do estudo, aliás, não foi de ferramenta: foi a satisfação com a qualidade do código [@cheng2022, p. 8].

O limite é duplo. A medida é o que a pessoa diz de si. E o modelo explica perto de 10% da variação [@cheng2022, p. 7]. Produtividade continua sendo, na maior parte, coisa que esses 39 fatores não alcançam.

## O ganho que some em dois meses e a conta que fica
Um caso recente mostra por que o mês seguinte não serve de prova. Hao He e colegas compararam projetos abertos que adotaram um assistente de programação com inteligência artificial, o Cursor, com projetos parecidos que não adotaram.

No primeiro mês, as linhas adicionadas subiram 281%. No segundo, 48%. Depois, o ganho de velocidade deixou de aparecer. Os avisos de problema no código subiram 30%, a complexidade, 42%, e esses aumentos **ficaram** [@he2026, p. 8]. As autorias ligam uma coisa à outra: o código mais complexo freia o que vem depois [@he2026, p. 2].

São projetos abertos no GitHub, com uma ferramenta que muda depressa. Os grupos podem ter usado outros assistentes sem deixar rastro, como o artigo reconhece [@he2026, p. 7]. A lição de método serve para qualquer plataforma: **marque a data da segunda medição antes da primeira**, a seis meses ou mais, e ponha uma medida de qualidade ao lado da de velocidade.

O caminho inverso também existe. Erik Brynjolfsson, Daniel Rock e Chad Syverson propõem que uma tecnologia ampla parece render pouco no começo, porque a organização está gastando em aprendizado e em processos que ninguém contabiliza, e parece render demais depois, quando colhe [@brynjolfsson2021]. O desenho lembra a letra J. O modelo deles é da economia de um país. Aplicado a plataformas internas, o J ainda é uma hipótese: a revisão de Mateen Ali Anjum, com 88 fontes, não achou nenhuma que o medisse [@anjum2026, seção 4.5.2].

Isso cria um problema de honestidade. "Vai piorar antes de melhorar" pode ser verdade e pode ser a desculpa perfeita. A diferença está em escrever antes: quanto pode piorar, até quando, e o que nos faria parar.

## O antes e o depois que ninguém consegue separar
Na instituição financeira estudada na UnB, uma tabela compara a situação antes e depois de adotar as métricas DORA. O prazo de mudança era de "semanas a meses" e passou a "dias ou poucas semanas" [@galhardo2025, p. 89]. O texto atribui a transformação à adoção das métricas.

Leia com as perguntas desta aula. Antes, o prazo não era medido, e a linha de base é memória. Não há grupo que ficou sem. As métricas chegaram depois de anos de trabalho com DevOps, priorizado em 2018 [@galhardo2025, p. 1]. E a parte mais valiosa do trabalho são as vozes que contrariam a tabela. Uma pessoa do desenvolvimento disse que agora há métricas, e que as práticas e a cultura não mudaram de forma significativa. Uma pessoa da operação disse que as respostas continuam demoradas [@galhardo2025, p. 92-93].

O autor registra as duas coisas, e esse é o mérito. O erro seria do leitor que levasse só a tabela para a diretoria. A revisão de Anjum considera a atribuição um problema não resolvido no campo inteiro: ferramenta nova, equipe reorganizada e processo revisto acontecem ao mesmo tempo [@anjum2026, seção 4.5.3].

## A plataforma mais antiga do governo, medida por auditoria
Muito antes da nuvem, governos tentaram a mesma ideia com folha de pagamento, compras e contabilidade: juntar em um centro o que cada ministério fazia sozinho. O nome é **centro de serviços compartilhados**. É uma plataforma interna com vinte anos de auditoria independente, algo que a engenharia de software ainda não tem.

No Reino Unido, cinco centros examinados deveriam custar 0,9 bilhão de libras. Custaram 1,4 bilhão. A economia prevista até 2011 era de 159 milhões. Os dois centros que ainda acompanhavam os benefícios registravam um custo líquido de 255 milhões, e só um dos cinco conseguia mostrar que se pagou [@nao2012, p. 4, 6].

Os motivos soam familiares. Os serviços foram personalizados demais para cada cliente. Os centros preferiram atrair clientes e trocar programas a melhorar quem já estava lá. E faltaram referências de custo e desempenho para saber se ia bem [@nao2012, p. 6-7]. A recomendação aos auditados cabe em um cartaz de equipe de plataforma: medir custos e benefícios **no centro e nos clientes**, a partir de uma linha de base clara [@nao2012, p. 8].

Uma nova estratégia veio depois. Em 2016, a economia estimada era de 90 milhões, para um investimento de 94, e só 2 de 26 organizações tinham adotado o sistema comum até abril de 2016, o prazo combinado. Havia 888 pedidos de mudança pendentes nos dois centros [@nao2016, p. 4]. Em 2026, o programa seguia, em sua terceira versão, com 1,15 bilhão de libras comprometidos desde 2021 [@nao2026, p. 4].

O Brasil tem o seu. O ColaboraGov presta serviços administrativos a 13 ministérios. Um estudo publicado pelo próprio Ministério da Gestão, em junho de 2026, relata ganhos, como conciliações contábeis que passaram de dias para minutos ou horas [@colaboragov2026, p. 32]. Relata também o que falta: os sistemas de acompanhamento são fragmentados, e isso dificulta comparar indicadores e medir ganho de eficiência. Não há ligação direta entre a quantidade de serviço prestado e a avaliação de quem usou [@colaboragov2026, p. 34]. É raro um órgão escrever isso sobre si, e é a lista certa por onde começar.

::: debate Obrigar ou não obrigar?
As duas maiores evidências desta aula discordam. Entre as pessoas ouvidas pelo DORA, a obrigação de usar só a plataforma anda com menos vazão [@dora2024, p. 53]. A auditoria britânica viu o oposto: como a participação era voluntária, três dos cinco centros não atraíram os clientes esperados, dois tinham perto de metade da capacidade ociosa, e o texto recomenda buscar autoridade para tornar o uso obrigatório [@nao2012, p. 7-8].

A diferença parece estar na natureza do serviço, e isto é leitura da aula. Folha de pagamento tem ganho de escala e quase nenhuma vantagem em ser diferente. Entregar software tem o contrário: a variedade é parte do trabalho. Antes de obrigar, pergunte se o ganho vem de **todos fazerem igual**. Se vem, a obrigação pode ser o que falta. Se não vem, ela esconde o defeito.
:::

## Cada medida tem um jeito barato de melhorar sem melhorar nada
O comportamento geral de quem é medido por uma meta está em [aula:goodhart]. Aqui interessa a lista específica, porque quem constrói a plataforma também controla o registro. A revisão de Anjum lembra dois casos: a frequência de publicação sobe quando alguém divide uma publicação em várias, e a taxa de falha depende de quem define "falha" [@anjum2026, seção 4.4.4]. Os outros são exemplos da aula.

| Medida | Como melhora sem melhorar | O que denuncia |
|---|---|---|
| Espera do pedido | fechar e reabrir o chamado | pedidos repetidos da mesma pessoa em poucos dias |
| Autosserviço | tirar da tela o pedido difícil | queda na quantidade de tipos oferecidos |
| Adoção | contar quem entrou uma vez | quem voltou no mês seguinte |
| Conclusão | contar o início só na última tela | início registrado depois do meio do caminho |
| Falha nas mudanças | chamar de "ajuste" | correções publicadas em menos de um dia |
| Satisfação | perguntar logo depois de um sucesso | parcela que respondeu, e em que momento |

Nenhum desses exige má-fé. Um sistema que fecha chamados parados há três dias faz o primeiro sozinho, com a melhor das intenções. A defesa é ter na folha, ao lado de cada número, a coluna da direita.

## Medir a espera pode virar medir a pessoa
Os horários que abrem a espera em etapas têm nomes. Quem olhou o pedido às 14h, quem demorou a responder, quem usou o ambiente e quem não usou. Em poucos cliques, a medida da plataforma vira a folha de ponto de Rute.

A equipe da Meta que criou uma medida do tempo gasto para escrever cada mudança enfrentou isso no projeto. A medida serve a ferramentas e fluxos, e não a avaliar pessoas. O artigo afirma que restrições de acesso e de privacidade impedem o uso em avaliação de desempenho [@beller2026, p. 4]. É a palavra da própria empresa, e a promessa que importa é a técnica: o acesso não existe, em vez de "pedimos que não olhem".

O mesmo trabalho mostra o que se ganha quando a confiança existe. Para saber se uma melhoria ajudava, a equipe **sorteou** onde aplicá-la. O tempo de escrita caiu 14% [@beller2026, p. 1]. Sem escolha de quem entra, sem tendência a discutir. Uma plataforma é um dos raros lugares da empresa em que o sorteio é barato: libere o recurso novo para metade das equipes nesta quinzena e para a outra metade na próxima.

No Brasil, dados sobre o trabalho de alguém identificável são dados pessoais. O que coletar, por quanto tempo e quem vê está em [aula:dadospessoastime]. O que acontece com quem é medido por tarefa está em [aula:prodindividual].

## Quando a plataforma vai bem e o banco vai mal
Há ainda a melhora que se paga em outra mesa. Se a terceira opção do dilema, liberar tudo e conferir na sexta, for a escolhida, a espera média cai para 1,6 hora. É o melhor número do ano. O risco de uma semana com dados de clientes em um ambiente errado não aparece em nenhuma linha.

Toda medida de rapidez precisa de uma vizinha que piore quando a rapidez é comprada com descuido: falhas nas mudanças, ambientes abertos sem dono, exceções pendentes. E toda medida da plataforma precisa de uma do lado de quem presta contas por ela. Pergunte a Rute que número a deixaria tranquila, e ponha esse no slide também.

# agora
## Exercícios, da conta do mês à prova
::: exercicio Que alavanca puxar?
Uma plataforma recebe 200 pedidos por mês. Sessenta por cento se servem sozinhos e esperam 3 horas em média. O resto espera 50. Há orçamento para uma das duas: levar o autosserviço a 75% ou cortar a espera do guichê para 30 horas. Qual baixa mais a média? O que pode dar errado em cada conta?
:::

::: solucao
Hoje: $0{,}6 \times 3 + 0{,}4 \times 50 = 21{,}8$ horas. Com 75%: $0{,}75 \times 3 + 0{,}25 \times 50 = 14{,}75$. Com guichê de 30: $1{,}8 + 12 = 13{,}8$. A segunda ganha por pouco.

A primeira supõe que os 30 pedidos que migram vão esperar 3 horas. Se forem um pouco mais complexos e levarem 8, a média vai a $(120 \times 3 + 30 \times 8 + 50 \times 50)/200 = 15{,}5$. E os 50 que ficam podem ser os mais difíceis, com espera maior que 50. A segunda supõe que a fila encurta por igual. A diferença entre as duas é menor do que a incerteza das premissas. Decida por outra coisa: qual delas ainda funciona quando os pedidos dobrarem?
:::

::: exercicio Reescreva a frase do slide
Um slide diz: "a plataforma atende 95% dos pedidos em 1 dia". Você descobre que o relógio começa na aprovação, que os pedidos cancelados saíram da conta e que são 40 pedidos por mês. Reescreva com o que você sabe e liste o que falta perguntar.
:::

::: solucao
"Depois de aprovados, 38 dos 40 pedidos de outubro foram atendidos em até 1 dia. Não medimos o tempo até a aprovação, nem quantos pedidos foram cancelados."

Faltam: quanto dura a aprovação; quantos cancelaram e por quê; quem são os outros 2 e quanto esperaram; e se o relógio para quando fica pronto ou quando a pessoa usa. A frase nova é menos bonita e aponta o próximo trabalho. Se a aprovação levar uma semana, o ganho possível está todo fora do número que o slide mostrava.
:::

::: exercicio O relatório que melhora no pior mês
Em novembro, 6 pedidos fecharam com 2, 2, 3, 4, 5 e 60 horas. Outros 4 estão abertos há 70, 90, 100 e 110 horas. Calcule a média dos fechados e a curva de quem segue esperando. Escreva a frase do relatório.
:::

::: solucao
A média dos fechados é $76/6 \approx 12{,}7$ horas.

Na curva, começam 10 esperando. Em 2 horas saem 2 de 10: 80% seguem. Em 3, sai 1 de 8: 70%. Em 4, sai 1 de 7: 60%. Em 5, sai 1 de 6: 50%. Em 60, sai 1 de 5: 40%. Depois disso não há saídas, e a curva para em 40%.

Frase: "metade dos pedidos se resolve em até 5 horas; 4 em cada 10 passaram de 60 horas e continuam abertos, o mais antigo há 110. A média dos fechados, 12,7, não vale como resumo deste mês."
:::

::: exercicio Quanto de tendência derruba o ganho?
Equipes na plataforma foram de 12 para 7 dias. As de fora, de 10 para 8. No ano anterior, sem plataforma para ninguém, as primeiras melhoraram 2 dias e as de fora, 1. Calcule a diferença simples, a corrigida pela tendência passada e diga o que cada uma supõe.
:::

::: solucao
Diferença simples: $(12-7)-(10-8) = 3$ dias. Supõe que os dois grupos mudariam o mesmo tanto.

No ano anterior, o primeiro grupo melhorou 1 dia a mais. Se isso continuasse, 1 dos 3 dias viria daí, e o efeito seria de 2. Essa versão supõe que a **diferença de tendência** se repete. Também é uma hipótese, e pode falhar: talvez o primeiro grupo já tivesse colhido o que era fácil, e a tendência fosse acabar.

A resposta defensável é uma faixa, de 2 a 3 dias, com as duas hipóteses escritas. Responder só "3" ou só "2" esconde a escolha.
:::

::: exercicio Todo mundo usa. E agora?
O uso da plataforma virou obrigatório em julho. O tempo de mudança, em dias, de janeiro a junho: 9,0 · 9,1 · 8,9 · 9,0 · 9,1 · 8,9. De julho a dezembro: 9,8 · 9,5 · 9,0 · 8,2 · 7,6 · 7,1. A gerente compara as médias, 9,0 e 8,5, e diz "meio dia de ganho". O que você diria?
:::

::: solucao
Antes, a linha é plana em 9,0. Depois, há duas coisas. Um salto para cima em julho, de 0,8 dia, e uma descida de mais de meio dia por mês. A média do segundo semestre, 8,53, mistura a piora e a melhora e não descreve nenhuma.

A frase melhor: "nos dois primeiros meses ficou até 0,8 dia pior; em dezembro estava 1,9 dia melhor que o patamar do primeiro semestre, e ainda caindo". É compatível com aprendizado, e o desenho lembra o J.

Falta descartar outra causa na mesma época: dezembro costuma ter mudanças menores ou um período de congelamento. Compare com dezembro do ano anterior e com uma medida que a plataforma não toca. E pergunte o que custaram julho e agosto, porque alguém atrasou uma entrega para a curva poder descer.
:::

::: exercicio Prove que a mistura pode piorar as duas partes e melhorar o todo
Mostre, com a fórmula $m = p\,m_1 + (1-p)\,m_2$, que a média geral pode cair enquanto as esperas do balcão e do guichê **sobem**. Dê um exemplo com números e a condição exata.
:::

::: solucao
Sejam $p, m_1, m_2$ antes e $p', m_1', m_2'$ depois, com $m_1' > m_1$ e $m_2' > m_2$. A média cai quando $p'm_1' + (1-p')m_2' < p\,m_1 + (1-p)\,m_2$. Isolando $p'$, com $m_2' > m_1'$:
$$ p' > \frac{m_2' - m}{m_2' - m_1'} $$
Existe $p'$ possível, isto é, menor ou igual a 1, sempre que $m_1' < m$: a espera nova do balcão precisa ser menor que a média antiga.

Exemplo: antes, 50% no balcão com 2 horas e 50% no guichê com 40, média 21. Depois, 80% no balcão com 4 e 20% no guichê com 50, média 13,2. O limite é $p' > (50-21)/(50-4) = 0{,}63$. Cada canal piorou, e o total melhorou quase 8 horas.

É o paradoxo de Simpson, de [aula:taxabase]. Nenhuma das leituras mente. Para quem decide onde investir, o total mostra que migrar compensou. Para quem está no guichê, o serviço piorou, e o total não a consola.
:::

## Um caso de qualificação: renovar ou encerrar a plataforma Baobá
A empresa de transporte Rota Clara e todos os números são inventados. A plataforma interna Baobá tem dois anos. A diretoria decide na quinta se renova o orçamento de 300 mil por mês. Escreva uma página.

**Fatos.**
1. O tempo de mudança das 14 equipes que usam caiu de 15 para 8 dias em dois anos. Nas 5 que não usam, caiu de 9 para 7.
2. As 14 entraram em três ondas. As da primeira tinham os piores tempos da empresa.
3. Desde o início, a empresa também trocou o processo de aprovação de mudanças, para todas as equipes.
4. São 260 pedidos por mês; 88% sem ajuda. O custo de gente por pedido no guichê é estimado em 700; no balcão, em 60.
5. As mudanças que causam falha foram de 6% para 11% nas equipes que usam. Nas outras, ficaram em 7%.
6. A pesquisa de satisfação deu 4,4 de 5, com 31 respostas em 160 pessoas.
7. Duas equipes grandes pediram para sair. O motivo registrado é "falta de flexibilidade".
8. Um fornecedor oferece serviço parecido por 190 mil por mês, sem contar a migração.

::: solucao Uma resposta defensável, e onde outra boa resposta discordaria
**Recomendação.** Renovar por seis meses, com três condições escritas, e pedir ao fornecedor uma prova com uma das equipes que querem sair. Não anunciar que a plataforma reduziu o prazo em 7 dias.

**O que se pode dizer sobre o prazo.** A diferença simples é $(15-8)-(9-7) = 5$ dias. O fato 2 a enfraquece: quem estava pior tinha mais para voltar ao normal. O fato 3 não atrapalha se a nova aprovação ajudou os dois grupos por igual, e provavelmente ajudou mais quem tinha mais mudanças na fila. O efeito está entre algo pequeno e 5 dias. Comparar a terceira onda, antes de ela entrar, com a primeira ajudaria a estreitar a faixa.

**O que se pode dizer sobre o dinheiro.** O trabalho evitado é de $260 \times 0{,}88 \times 640 \approx 146$ mil por mês, se os pedidos do balcão existissem todos sem a plataforma. Alguns existem porque ficou cômodo pedir. Faltam ao menos 154 mil, que precisam vir de atraso evitado. São cerca de 670 por pedido do balcão. Peça à área de operações o valor de um dia para cinco entregas reais.

**O sinal mais sério** é o fato 5. A falha quase dobrou em quem usa e ficou parada em quem não usa. Pode ser mais mudança, mais risco ou teste fraco. A condição número um da renovação é explicar isso, com dez casos lidos um a um.

**O que o fato 6 vale.** Trinta e uma respostas em 160 dizem o que pensa quem respondeu. As duas equipes do fato 7 provavelmente não estão ali, e são a conversa da semana.

**Onde uma boa resposta pode discordar.** Encerrar é defensável: 300 contra 190 mil, falha em alta, clientes saindo. Quem defender isso precisa pôr na conta a migração de 14 equipes e o que elas perderiam de aprendizado. Renovar por dois anos também é defensável, com o argumento de que seis meses não atraem nem mantêm uma boa equipe. Nesse caso, a resposta precisa dizer o que faria parar no meio.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Causa | "Caiu 7 dias" | Chega a 5 e desconfia | Explica o que enfraquece os 5 e como estreitar a faixa |
| Dinheiro | Compara 300 e 190 | Calcula o trabalho evitado | Separa trabalho de atraso e diz quanto o atraso precisa valer |
| Risco | Não vê a falha | Cita a falha | Faz dela uma condição, com um modo de investigar |
| Pessoas | "Satisfação alta" | Nota as 31 respostas | Procura quem não respondeu e quem quer sair |
| Decisão | Sim ou não | Com condições | Com condições, data e o que faria mudar de ideia |

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** Mostrar ao solicitante em que etapa está o pedido reduz a espera do guichê, ou só a irritação?

**Método.** Sorteie, por duas quinzenas, quais pedidos exibem a etapa e quais mostram só "em andamento". Meça horas até o primeiro uso, mensagens de cobrança e uma nota de 1 a 5. Escreva antes o que conta como sucesso em cada uma.

**Dado.** Os quatro horários do pedido, o canal, o tipo. Sem nome de quem atende. Avise as equipes de que há um teste e o que será guardado.

**Ameaças à validade.** Poucos pedidos: calcule antes quantos seriam necessários para enxergar meio dia de diferença. Colegas conversam, e quem não vê a etapa pergunta a quem vê. Quem atende pode dar preferência aos pedidos visíveis, e aí os outros pagam a conta.

**O que mudaria a conclusão.** Se a nota subir e as horas não, a tela é um conforto e deve ser chamada assim. Se as horas caírem só porque os outros pedidos esperaram mais, não houve ganho.

# lembrar
## O que está firme e o que ainda é aposta
**Firme.** O resultado depende de onde o relógio começa e de incluir os pedidos abertos. Uma média de dois serviços não descreve nenhum. Subtrair um grupo do outro mede o efeito mais a diferença de tendência, e isso é álgebra. Escolher quem entra pelo pior trimestre fabrica um ganho. A impressão de quem usa e o relógio podem discordar, como na integração contínua.

**Provável.** Compilações e testes demorados, ferramenta que muda depressa demais e obrigação de aprender coisa nova pesam sobre quem desenvolve. A evidência vem de uma empresa muito particular, e por autorrelato.

**Aposta.** Que uma plataforma interna, em geral, acelera a entrega. O maior questionário do setor encontrou menos vazão e menos estabilidade em quem usa. A revisão de 2026 diz que as medidas próprias de plataforma, como a taxa de autosserviço, ainda não foram validadas por pesquisa independente [@anjum2026, seção 4.4.3].

## Três discussões que continuam
**Perguntar ou medir?** Nicole Forsgren e colegas defendem que produtividade tem várias dimensões e que nenhuma medida sozinha serve [@forsgren2021]. A equipe da Meta mostra o valor de um cronômetro preciso para testar uma ferramenta [@beller2026, p. 1]. As duas posições combinam se cada uma fica no seu lugar: o cronômetro responde a uma pergunta estreita, com sorteio; a conversa mostra quais perguntas fazer. O erro é usar a nota da pesquisa para provar horas, ou as horas para provar que o trabalho melhorou.

**Quanto método cabe em uma empresa?** Uma equipe de plataforma não vai publicar em revista de economia. Exigir o padrão acadêmico pode paralisar, e dispensá-lo permite qualquer slide. A posição da aula: escrever a premissa, procurar o grupo mais parecido que não usou e dizer que erro derrubaria a conclusão. Isso cabe em uma tarde. Quando a decisão é cara ou difícil de desfazer, vale sortear.

**Plataforma deve se pagar?** Uma leitura financeira cobra que sim. Outra diz que parte dela é como a rede elétrica: ninguém pergunta o retorno da tomada. A segunda tem razão para o que é obrigatório, como registrar acessos. Ela vira abuso quando tudo passa a ser chamado de fundamental. Separe as duas partes no orçamento, e cobre retorno só da segunda.

## O que nenhuma dessas medidas alcança
Uma plataforma também ensina. Quem aprende a criar um ambiente entende um pouco de rede, de custo e de segurança, e leva isso para outro lugar. Ela pode fazer o contrário, e deixar uma geração de pessoas que sabe apertar o botão e não sabe o que há atrás dele. Nenhum relógio desta aula distingue os dois casos.

Ela também muda relações. Antes do botão, câmbio conversava com segurança toda semana, mal ou bem. Depois, talvez só se falem quando algo dá errado. Pode ser um alívio. Pode ser a perda do único momento em que alguém explicava por que aquele dado é sensível.

Não invente um índice para isso. Pergunte, duas vezes por ano, a meia dúzia de pessoas de equipes diferentes: o que você aprendeu com a plataforma, e com quem deixou de falar por causa dela? Escreva as respostas ao lado dos números, com o mesmo tamanho de letra.

## Perguntas em aberto e como investigar cada uma
**Existe mesmo uma queda antes do ganho, e de que tamanho?** A revisão de Anjum aponta que ninguém mediu o J em plataformas e sugere acompanhar a produtividade ao longo da implantação [@anjum2026, seção 4.5.2]. *Método:* turmas de entrada em datas sorteadas, com pelo menos seis meses antes e doze depois. *Dado:* tempo de mudança, falhas, horas de aprendizado. *Ameaça:* as equipes conversam, e quem espera começa a mudar. *Mudaria a conclusão:* nenhuma queda nas turmas que entraram por sorteio.

**Por que a estabilidade cai em quem usa?** O relatório DORA oferece três hipóteses e não escolhe [@dora2024, p. 54]. *Método:* ler uma amostra de mudanças com falha, sem saber de que grupo vieram, e classificar a causa. *Ameaça:* a plataforma registra falhas que antes ninguém via. *Mudaria a conclusão:* a mesma quantidade de falhas, com registro melhor.

**A taxa de autosserviço prevê alguma coisa que importe?** *Método:* acompanhar trinta equipes por um ano e ver se a taxa de um trimestre antecipa o tempo de mudança e a permanência das pessoas no seguinte. *Ameaça:* equipes boas têm as duas coisas altas. *Mudaria a conclusão:* a ligação sumir quando se compara cada equipe com ela mesma.

## Uma folha para a segunda-feira
1. Escreva em uma frase onde o relógio começa e onde para, do lado de quem precisa.
2. Puxe os pedidos do último mês, **com os abertos**. Desenhe um ponto por pedido.
3. Separe balcão e guichê. Escreva $p$, a espera de cada um e quantos casos.
4. Escolha os três mais lentos e converse com quem esperou e com quem atendeu.
5. Registre quatro horários por pedido, sem ranking de pessoas.
6. Antes do próximo recurso, sorteie quem recebe primeiro.
7. Faça a conta $N\,(c_g - c_s + d\,\Delta)$ contra o custo. Diga qual parcela sustenta a plataforma.
8. Escreva a linha "o que não dizemos" e deixe-a no slide.

**Quando não medir assim.** Com meia dúzia de pedidos por mês, conversar com cada pessoa ensina mais do que qualquer curva. Nos primeiros meses de uma plataforma, a pergunta é se alguém quer aquilo, e não quantas horas poupa. E quando a decisão já foi tomada por outro motivo, como uma regra do regulador, a comparação serve para melhorar, e não para fingir que houve escolha.
