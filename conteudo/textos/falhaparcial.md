# ideia
## "Desconhecido" é uma propriedade de quem observa
O serviço de pagamento sabe se debitou. O aplicativo é que não sabe. O estado desconhecido, portanto, não descreve o pagamento: descreve a relação entre o pagamento e quem pergunta por ele. Halpern e Moses deram a essa ideia uma forma que se pode calcular. Eles modelam o sistema como o conjunto de todas as suas execuções possíveis. Em cada instante, um participante tem uma **visão**: o que ele enviou, recebeu e mediu até ali [@halpern1990].

::: definicao Saber e não saber
Um participante $i$ **sabe** o fato $\varphi$ em uma execução $r$, no instante $t$, quando $\varphi$ é verdadeiro em todas as execuções e instantes em que $i$ teria exatamente a mesma visão que tem em $(r,t)$. O resultado de uma operação é **desconhecido** para $i$ quando existem duas execuções possíveis com a mesma visão de $i$: em uma a operação produziu efeito, na outra não.
:::

A definição explica por que olhar melhor não resolve. Se as duas execuções produzem a mesma visão, qualquer programa determinístico que rode do lado do aplicativo faz a mesma coisa nas duas. Só há duas saídas: receber uma informação nova, que separe as execuções, ou agir de um modo que seja correto em ambas. O resto da aula é sobre como fazer uma coisa e a outra.

```svg alt="Duas execuções lado a lado: na primeira o pedido se perde e o saldo fica em 100; na segunda a resposta se perde e o saldo cai para 70; embaixo, uma única caixa mostra a mesma visão do aplicativo nas duas" legenda="As duas execuções são mundos diferentes para o serviço e um mundo só para o aplicativo. Leia de cima para baixo: o que aconteceu, depois o que o aplicativo consegue ver."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="10" y="12" width="184" height="140" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><rect x="206" y="12" width="184" height="140" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="102" y="38" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">Execução 1</text><text x="298" y="38" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">Execução 2</text><path d="M30 78H88" stroke="#6aaeff" stroke-width="3"/><path d="M94 68L112 88M112 68L94 88" stroke="#fb8b8b" stroke-width="4"/><text x="102" y="122" font-size="16" fill="#e6edf3" text-anchor="middle">pedido perdido</text><text x="102" y="142" font-size="15" fill="#a9b7c6" text-anchor="middle">saldo 100</text><path d="M226 66H366" stroke="#6aaeff" stroke-width="3"/><path d="M366 66L356 60V72Z" fill="#6aaeff"/><path d="M366 92H312" stroke="#34d399" stroke-width="3"/><path d="M288 82L306 102M306 82L288 102" stroke="#fb8b8b" stroke-width="4"/><text x="298" y="124" font-size="16" fill="#e6edf3" text-anchor="middle">resposta perdida</text><text x="298" y="143" font-size="15" fill="#a9b7c6" text-anchor="middle">saldo 70</text><path d="M102 156L170 190M298 156L230 190" stroke="#94a3b8" stroke-width="2"/><rect x="60" y="192" width="280" height="64" rx="10" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="200" y="218" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">visão do aplicativo</text><text x="200" y="242" font-size="16" fill="#e6edf3" text-anchor="middle">enviei, esperei, nada chegou</text></svg>
```

## A falha é parcial porque um lado sobrevive para fazer a pergunta
Em uma chamada de função comum, quem chama e quem é chamado estão no mesmo processo. Se a máquina cai, caem os dois, e não sobra ninguém em dúvida. Bruce Nelson fez essa observação na tese que organizou o estudo da chamada remota de procedimento: na chamada local os dois lados são levados juntos pela queda; na remota, um deles costuma continuar rodando [@nelson1981, p. 25]. É esse sobrevivente que precisa decidir sem saber.

Waldo e seus coautores levaram a observação ao desenho de interfaces. Para eles, latência e acesso à memória também separam o local do distribuído, mas a falha parcial e a concorrência são de outra natureza: obrigam o programa a lidar com **indeterminação**. Uma interface que esconde isso não elimina a indeterminação, só tira de quem programa o lugar de tratá-la [@waldo1997].

Vale separar o assunto desta aula de três vizinhos:

- **Falha definitiva.** O serviço respondeu "saldo insuficiente". Isso é um resultado conhecido. Repetir não muda nada.
- **Falha parcial de um processo.** Lou, Huang e Smith usam o mesmo nome para outra coisa: um programa que continua vivo, mas com uma de suas funções quebrada [@lou2020]. É uma das causas do silêncio, não o silêncio.
- **Falha cinzenta.** Huang e outros descrevem componentes degradados que um observador percebe e outro não. Eles chamam isso de observabilidade diferencial: o detector diz que está tudo bem enquanto o cliente sofre [@huang2017].

## Quatro promessas que uma chamada pode fazer
A literatura de chamadas remotas classificou o que se pode garantir sobre o número de execuções. Os nomes continuam em uso, e nem sempre com o sentido original.

| Promessa | O que quem chama fica sabendo | Preço |
|---|---|---|
| No máximo uma vez | Se houve resposta, executou uma vez. Sem resposta, zero ou uma | O servidor precisa lembrar o que já atendeu |
| Pelo menos uma vez | Se houve resposta, executou uma ou mais vezes | A operação precisa suportar repetição |
| A última de muitas | O resultado que chegou é o da última execução | Execuções antigas podem continuar rodando, órfãs |
| Exatamente uma vez | Executou uma vez, com resposta | Só vale sob hipóteses sobre quedas e memória durável |

Nelson mostra que "exatamente uma vez" descreve a chamada local apenas enquanto nada cai. Com quedas, até a chamada local vira outra coisa, que ele chama de última execução: o programa reinicia, repete e fica com os efeitos da última passagem, sem apagar os das anteriores [@nelson1981, p. 25]. A terceira linha da tabela vem de Butler Lampson, e Nelson aponta o ponto fraco dela: com três máquinas em cadeia, uma chamada órfã ainda em execução pode interferir na nova [@nelson1981, p. 43-45].

## Cada mensagem entregue compra um degrau de conhecimento
Halpern e Moses organizam o conhecimento de um grupo em degraus: alguém sabe, todos sabem, todos sabem que todos sabem, e assim por diante, até o conhecimento comum, que exige todos os degraus de uma vez [@halpern1990]. Aplicada a um pagamento, a escada mostra o que cada mensagem permite fazer. A tabela é da aula.

| Mensagem que chegou | O que passou a ser sabido | O que isso autoriza |
|---|---|---|
| Pedido | O serviço sabe o que foi pedido | Executar |
| Resposta | O aplicativo sabe que foi executado | Mostrar "pago" |
| Aviso de recebimento da resposta | O serviço sabe que o aplicativo sabe | Apagar o registro da chave |
| Confirmação do aviso | O aplicativo sabe que o serviço sabe que ele sabe | Nada de útil para o pagamento |

O projeto não precisa do topo da escada. Precisa parar no degrau que a próxima ação exige. Mostrar "pago" pede o segundo. Apagar o registro com segurança pede o terceiro, e é por isso que limpar chaves é mais difícil do que parece: exige uma mensagem que quase nenhuma interface de pagamento prevê.

::: debate Esconder ou mostrar a rede
Birrell e Nelson queriam que a chamada remota se parecesse ao máximo com a local. Por isso o sistema deles **não tinha prazo**: se a outra máquina continuasse respondendo às sondagens, quem chamou esperava indefinidamente, porque chamadas locais também não têm prazo [@birrell1984, p. 43]. Waldo e coautores defendem o contrário: tratar objeto remoto como local produz sistemas frágeis, e a diferença deve aparecer na interface [@waldo1997].

Os dois lados têm razão em condições diferentes. O sistema de Birrell e Nelson atendia sobretudo a uma rede local de pesquisa, com pouca carga, e os autores dizem que esse ambiente influenciou o projeto [@birrell1984, p. 40-41]. Ali, a espera infinita era rara e uma pessoa podia abortar. Em um pagamento com alguém olhando a tela, esperar sem limite já é uma resposta errada. Esta conclusão é da aula: o prazo não cria a incerteza, só decide **quando** ela deixa de ser espera e vira um estado que o programa precisa tratar.
:::

# imagine
## O que o bilhete na porta esconde
A analogia acerta no principal: o silêncio é o mesmo nos dois casos, e perguntar "já foram regadas?" é melhor que mandar regar de novo. Ela engana em três pontos.

- A vizinha é uma testemunha confiável do próprio passado. Um servidor que caiu pode ter perdido a memória do que fez.
- Um bilhete perdido não reaparece. Na rede, uma mensagem dada como perdida pode chegar depois da sua pergunta, e a planta é regada logo após a resposta "ainda não".
- Regar de novo faz um dano pequeno e visível. Um débito em dobro só aparece quando alguém reclama.

O segundo ponto é o que derruba a solução mais intuitiva, e a seção do código por dentro mostra a sequência exata.

# preveja
## O palpite "sem resposta, então não aconteceu" tem probabilidade calculável
Suponha que cada pedido se perca com probabilidade $p$ e cada resposta com probabilidade $q$, de modo independente. Quem vê silêncio está em um de dois casos: pedido perdido, com probabilidade $p$, ou pedido executado e resposta perdida, com probabilidade $(1-p)q$. Pela regra de Bayes:

$$ \Pr[\text{executou} \mid \text{silencio}] = \frac{(1-p)\,q}{p + (1-p)\,q} $$

Com $p=q=0{,}01$ o resultado é 0,4975. O silêncio não diz quase nada: é cara ou coroa. Com $p=0{,}001$ e $q=0{,}02$ passa a 0,9523, ou seja, em quase todos os silêncios o dinheiro saiu.

O segundo cenário merece atenção porque é plausível. A resposta só é gerada depois do trabalho, então tudo o que dá errado durante ou após a execução (lentidão no banco de dados, queda do processo antes de responder, prazo curto demais) empurra $q$ para cima sem mexer em $p$. Esta leitura é da aula, não de um estudo. Para o seu serviço, a proporção se mede: conte, entre as operações que terminaram sem resposta, quantas o servidor registrou como executadas.

```svg alt="Gráfico: no eixo horizontal, quantas vezes a perda de resposta é mais comum que a perda de pedido, de um décimo a dez; no vertical, a chance de o pagamento ter acontecido, que sobe de 9 por cento a 91 por cento e passa por 50 por cento quando as duas perdas são iguais" legenda="Chance de o pagamento ter acontecido, dado o silêncio, para perdas pequenas. O eixo horizontal é q dividido por p, em escala logarítmica. O ponto amarelo marca perdas iguais."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M60 30V210H380" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M60 120H380" stroke="#334155" stroke-width="1.5" stroke-dasharray="5 5"/><path d="M60 193.6L100 183.3L140 166.8L180 144.9L220 120L260 95.1L300 73.2L340 56.7L380 46.4" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="220" cy="120" r="7" fill="#facc15"/><text x="52" y="126" font-size="15" fill="#e6edf3" text-anchor="end">50%</text><text x="52" y="198" font-size="15" fill="#e6edf3" text-anchor="end">9%</text><text x="52" y="52" font-size="15" fill="#e6edf3" text-anchor="end">91%</text><text x="60" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">1/10</text><text x="220" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">iguais</text><text x="372" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">10</text><text x="220" y="257" font-size="15" fill="#a9b7c6" text-anchor="middle">perda da resposta ÷ perda do pedido</text><text x="70" y="26" font-size="15" fill="#a9b7c6">chance de ter pago</text></svg>
```

## Quanto mais o silêncio dura, menos ele é lentidão
A conta anterior ignora o tempo. Vamos incluí-lo. Seja $\pi$ a probabilidade de a resposta nunca chegar, por qualquer motivo, e $S(t)$ a probabilidade de uma resposta que virá demorar mais que $t$. Depois de $t$ segundos de silêncio:

$$ \Pr[\text{nunca vem} \mid \text{silencio ate } t] = \frac{\pi}{\pi + (1-\pi)\,S(t)} $$

Tome $\pi=0{,}001$ e tempos de resposta exponenciais com média de 0,2 segundo (números inventados). Depois de meio segundo, a chance de a resposta nunca vir é de 1,2%. Depois de 1 segundo, 13%. Depois de 1,5 segundo, 64%. Depois de 2, 96%. A crença vira em um intervalo curto, e antes dele o prazo acusa quase só inocentes.

A virada depende da **cauda** da distribuição, não da média. Se as respostas lentas forem mais comuns do que a exponencial prevê, $S(t)$ cai devagar e o mesmo segundo de silêncio diz muito menos. Por isso não existe um bom prazo copiado de outro serviço.

## Os erros que equipes experientes cometem têm padrão
Quatro estudos de defeitos reais, todos em sistemas de código aberto, ajudam a prever onde a intuição falha.

| Estudo | Amostra | O que interessa aqui |
|---|---|---|
| Yuan e outros [@yuan2014] | 198 falhas relatadas por usuários, 5 sistemas | 92% das falhas catastróficas vieram de tratar mal um erro que o programa já tinha sinalizado |
| Alquraan e outros [@alquraan2018] | 136 falhas ligadas a partições de rede, 25 sistemas | 88% podem ocorrer com o isolamento de um único nó |
| Dai e outros [@dai2018] | 156 defeitos de prazo, 11 sistemas | 60% não produzem mensagem de erro; 12% produzem uma mensagem enganosa |
| Stoica e outros [@stoica2024] | 70 defeitos de repetição, 8 aplicações Java | As causas se dividem quase por igual entre se, quando e como repetir |

O primeiro número fala diretamente desta aula: o `TimeoutError` chegou, estava no código, e o que veio depois dele estava errado. O caso mais próximo do nosso está em Alquraan e outros. No Elasticsearch, uma réplica encaminha a escrita à principal. A principal grava, mas a confirmação se perde. A réplica conclui que falhou e devolve erro ao cliente. A leitura seguinte mostra o valor que "falhou", e se o cliente repetir, a operação é executada duas vezes [@alquraan2018, p. 57].

# rodar
## Repetir sem chave cobra um preço que só depende da volta
Quantas vezes o pagamento acontece se o aplicativo repete com uma chave nova até receber resposta? Seja $E$ o número esperado de execuções. A tentativa chega ao servidor com probabilidade $1-p$. Depois dela, o aplicativo para apenas se a resposta também chegar, o que ocorre com probabilidade $(1-p)(1-q)$. O número esperado de tentativas é $1/((1-p)(1-q))$, e cada uma executa com probabilidade $1-p$. Logo:

$$ E = \frac{1-p}{(1-p)(1-q)} = \frac{1}{1-q} $$

A perda de pedidos some da conta. Ela gasta tempo, mas não duplica. Cada duplicata nasce de uma resposta perdida. Com $q=0{,}01$, são cerca de 1,01 execuções por pagamento: um efeito extra a cada 99 pagamentos.

::: experimento Conferir a fórmula com sorteio
Rode e troque $p$. O resultado quase não muda. Depois troque $q$. A semente é fixa, para a sua saída ser igual à daqui.

```python rodar
import random


def execucoes(p, q, sorteio):
    feitas = 0
    while True:
        if sorteio.random() < p:
            continue
        feitas += 1
        if sorteio.random() >= q:
            return feitas


sorteio = random.Random(7)
for p, q in ((0.01, 0.10), (0.40, 0.10), (0.01, 0.30)):
    media = sum(execucoes(p, q, sorteio) for _ in range(100_000)) / 100_000
    print(f"p={p:.2f} q={q:.2f}: simulado {media:.2f}, fórmula {1 / (1 - q):.2f}")
```
:::

O modelo supõe perdas independentes, e isso é otimista. Em uma queda real as respostas se perdem em sequência, durante minutos. A média esconde o pior dia: todas as duplicatas do mês podem cair nos mesmos dez minutos, sobre as mesmas pessoas.

## O prazo troca espera por dúvida
Um prazo curto transforma respostas lentas em silêncio. Se o prazo é igual ao percentil 99,9 do tempo de resposta, uma em cada mil chamadas saudáveis vira estado desconhecido. A orientação publicada pela Amazon parte exatamente daí: escolher a taxa aceitável de falsos prazos, por exemplo 0,1%, e ler o percentil correspondente [@brooker2019].

Faça a conta do volume. Em um serviço com 10 milhões de pagamentos por dia (número inventado), 0,1% são 10 mil estados desconhecidos por dia **sem nenhuma falha**. Quem trata o desconhecido como exceção rara, com um alerta para uma pessoa resolver, contratou 10 mil alertas diários. O tratamento precisa ser automático e barato, porque o caso é rotineiro.

O outro extremo também tem registro. Em um dos defeitos estudados por Dai e outros, o prazo padrão do cliente do HBase era o maior inteiro de 32 bits, em milissegundos. Quando o servidor caía, o cliente ficava preso por cerca de 24 dias [@dai2018, p. 4].

## O melhor instante para perguntar sai de uma derivada
Esperar custa: uma pessoa parada, uma conexão ocupada. Perguntar também custa: uma chamada a mais, talvez à toa. Quando vale trocar uma coisa pela outra?

::: teorema Pergunte quando a chance de a resposta chegar agora ficar pequena
Seja $T$ o tempo até a resposta, com densidade $f$, $S(t)=\Pr[T>t]$ e taxa de chegada $h(t)=f(t)/S(t)$. Cada segundo de espera custa $w$ e cada consulta custa $k$. Se $h$ é decrescente e cruza o valor $w/k$ no instante $t^*$, o custo esperado de esperar até $t$ e então consultar é mínimo em $t=t^*$.
:::

::: demonstracao
A espera dura o menor valor entre $T$ e $t$, cuja média é $\int_0^t S(u)\,du$. A consulta acontece se $T>t$. O custo esperado é
$$ C(t) = w\int_0^t S(u)\,du + k\,S(t) $$
Como a derivada de $S$ é $-f$, temos $C'(t) = w\,S(t) - k\,f(t) = S(t)\,\bigl(w - k\,h(t)\bigr)$. O sinal é o de $w/k - h(t)$: negativo enquanto $h(t) > w/k$ e positivo depois. O custo cai até $t^*$ e sobe em seguida. ∎
:::

A taxa $h(t)$ responde à pergunta de quem espera: já que não chegou até agora, qual a chance de chegar no próximo instante? Para uma cauda pesada do tipo Pareto, $h(t)=\alpha/t$, e o melhor instante é $t^*=\alpha k/w$. Com $\alpha=1{,}5$ e uma consulta que custa o mesmo que 2 segundos de espera, pergunte aos 3 segundos. Para tempos exponenciais, $h$ é constante, e o teorema não dá um instante. Mas inclua a chance $\pi$ de a resposta nunca vir: a taxa passa a cair até zero, e o instante finito volta a existir.

O resultado trata de **consultar**, que é seguro. Ele não autoriza repetir sem chave nem declarar fracasso no instante $t^*$.

## Pendências são uma fila, e a idade delas avisa antes da quantidade
Pela lei de Little, a quantidade média de pendências é a taxa de chegada vezes o tempo para resolver cada uma. Dez mil por dia, resolvidas em 30 segundos, dão em média 3,5 pendências abertas. Se o processo que as resolve parar por 6 horas, haverá 2.500, todas silenciosas, porque cada tela mostra a sua como normal.

Por isso o alerta útil é a **idade da pendência mais antiga**. Ela cresce um segundo por segundo assim que o processo para, com movimento alto ou baixo. A contagem só chama atenção muito depois, e em um dia de pouco movimento talvez nem chame.

# linhas
## Nenhuma troca finita de confirmações elimina a dúvida dos dois lados
Uma ideia recorrente é confirmar a confirmação. Jim Gray usou o paradoxo dos dois generais para mostrar que isso não termina: dois exércitos só vencem se atacarem juntos e só se comunicam por mensageiros que podem se perder [@gray1978]. Halpern e Moses provaram uma versão mais forte, em termos de conhecimento comum: em um sistema em que a comunicação não é garantida, nada passa a ser conhecimento comum por causa de mensagens [@halpern1990]. A demonstração abaixo é escrita para esta aula e segue a mesma ideia.

::: teorema Não existe última mensagem
Dois participantes executam um protocolo determinístico, por um canal que pode perder qualquer mensagem. Suponha que (a) em toda execução os dois decidem, e decidem igual; (b) se nenhuma mensagem é entregue, os dois decidem não agir. Então os dois decidem não agir em **todas** as execuções.
:::

::: demonstracao
Por indução no número $k$ de mensagens entregues até os dois decidirem.

**Base.** Com $k=0$, a hipótese (b) dá a conclusão.

**Passo.** Suponha a afirmação válida para execuções com menos de $k$ entregas, e seja $r$ uma execução com $k \ge 1$. Chame de $m$ a última mensagem entregue, de $X$ quem a recebeu e de $Y$ o outro. Construa $r'$ igual a $r$ até logo antes da entrega de $m$. Dali em diante, em $r'$, a mensagem $m$ e todas as seguintes se perdem. O canal permite isso.

Compare a visão de $Y$. Em $r$, depois de $m$, nada mais é entregue, porque $m$ é a última. Em $r'$, também nada mais é entregue. Antes de $m$, as execuções são idênticas. Portanto $Y$ tem a mesma visão nas duas e, como o protocolo é determinístico, decide o mesmo. A execução $r'$ tem menos de $k$ entregas, então nela $Y$ decide não agir. Logo $Y$ decide não agir também em $r$, e por (a) $X$ faz o mesmo. ∎
:::

O resultado parece condenar qualquer pagamento, e é importante ver por que não condena. O teorema exige uma decisão **conjunta e definitiva dos dois lados**. O pagamento pede menos. A verdade mora em um lugar só, o registro do serviço, e o aplicativo pode ficar em "pendente" por quanto tempo for preciso, até aprender o que já foi decidido lá. Trocamos "os dois concordam agora" por "um decide e o outro descobre depois". É por isso que o estado pendente aparece na tela do aplicativo: ele não é um remendo, é o que torna o problema solúvel.

## Um servidor sem memória durável não pode prometer uma vez só
A chave de idempotência só funciona se o servidor lembrar dela. O próximo resultado mostra que essa lembrança precisa sobreviver à queda **e** nascer junto com o efeito.

::: teorema A janela entre o efeito e o registro
Considere um servidor determinístico que produz um efeito externo ao receber um pedido e que, ao cair, perde tudo o que sabia sobre ele. Nenhum protocolo de repetição garante ao mesmo tempo que (a) o efeito nunca acontece duas vezes e (b) se o cliente insiste e as falhas param, o efeito acontece.
:::

::: demonstracao
Considere duas execuções. Na execução A, o servidor recebe o pedido, produz o efeito e cai antes de responder. Na execução B, o servidor cai logo antes de produzir o efeito. Nas duas, o cliente vê silêncio, e o servidor volta ao mesmo estado inicial. Daí em diante as falhas param e o cliente insiste. Como cliente e servidor têm nas duas execuções o mesmo estado e recebem as mesmas mensagens, fazem o mesmo. Se em algum momento o servidor produz o efeito, a execução A fica com dois efeitos e viola (a). Se nunca produz, a execução B fica com zero e viola (b). ∎
:::

Fekete, Lynch, Mansour e Spinelli provaram um resultado mais profundo para a camada de comunicação: nenhum protocolo de entrega confiável tolera quedas que apagam a memória das estações, mesmo quando se exige pouco dele e o canal só perde mensagens, sem duplicar nem trocar a ordem [@fekete1993]. Os autores listam o que os sistemas reais fazem diante disso: aceitar erros raros, guardar em disco algo como um número de encarnação, ou supor um tempo máximo de vida para as mensagens [@fekete1993, p. 1090]. As três saídas reaparecem adiante, com outros nomes.

A demonstração indica o remédio. O servidor precisa distinguir A de B depois da queda. Para isso, efeito e registro devem mudar em um único passo indivisível. Se o efeito é um débito no próprio banco de dados, uma transação resolve. Se o efeito é externo (enviar um e-mail, liberar uma catraca), a janela continua aberta, e a única defesa é o sistema externo também reconhecer a chave. A aula O problema da escrita dupla trata desse caso.

## O resultado de Fischer, Lynch e Paterson não fala de mensagem perdida
Essa citação costuma ser usada para justificar qualquer dificuldade com prazos. Vale ler o que o artigo supõe. No modelo dele, **as mensagens são entregues corretamente e uma única vez** [@fischer1985, p. 375]. O que falta é limite de tempo: não há relógio, a mensagem pode demorar qualquer período finito, e nenhum processo distingue outro que morreu de outro muito lento. Nessas condições, nenhum protocolo determinístico de consenso garante terminar se um único processo puder parar.

A prova usa a mesma ferramenta que usamos aqui. No passo central, os autores consideram uma execução em que certo processo $p$ não dá passo algum. Os demais precisam decidir, porque $p$ pode ter morrido. Mas $p$ pode estar apenas lento, e o passo que ele ainda não deu mudaria a decisão [@fischer1985, p. 378-379]. O silêncio de $p$ admite duas histórias.

Os próprios autores avisam que isso não impede soluções na prática e pede modelos mais finos [@fischer1985, p. 381]. Dois caminhos ficaram clássicos:

- **Sincronia parcial.** Dwork, Lynch e Stockmeyer supõem que existe um limite de atraso, mas ele é desconhecido, ou só passa a valer depois de um instante que ninguém sabe qual é. O ponto metodológico deles vale para o seu serviço: separar **segurança** (nada errado acontece, com qualquer atraso) de **progresso** (algo termina, quando a rede se comporta) [@dwork1988, p. 290].
- **Detectores que erram.** Chandra e Toueg aceitam que o detector suspeite de quem está vivo e depois volte atrás. Pedem dele duas propriedades abstratas: completude, que é acabar suspeitando de quem caiu, e precisão, que limita os erros [@chandra1996]. A dissertação de Lívia Sampaio, na Universidade Federal da Paraíba, é um bom caminho em português: ela resume o resultado de impossibilidade com dois processadores e usa esses detectores para simplificar serviços tolerantes a faltas [@sampaio2000, p. 74-77].

Um prazo esgotado é um detector dessa segunda família. Ele suspeita, e pode errar. A regra de projeto que sai daí: **a correção do pagamento não pode depender de o prazo estar certo**. O prazo decide quando perguntar de novo. Quem decide se houve pagamento é o registro.

## Encerrar funciona porque um só lugar decide, e decide uma vez
O desafio da aula cria a função `encerrar`. Aqui está o argumento de que ela é correta, com as hipóteses à mostra.

::: definicao Registro de decisão única
Para cada chave há uma posição que começa vazia. A única operação de escrita é "grave este valor se estiver vazia e devolva o que ficou gravado", executada de forma indivisível e durável. Os valores possíveis são `pago` e `cancelado`. O débito ocorre na mesma transação que grava `pago`.
:::

::: teorema Correção de pagar e encerrar
Com um registro de decisão única que nunca esquece, em qualquer ordem de entrega, com perdas, atrasos, repetições e quedas: (1) há no máximo um débito por chave; (2) toda resposta que chega ao aplicativo diz o valor final; (3) se o aplicativo recebe `cancelado`, nenhum débito ocorrerá depois com aquela chave; (4) se as falhas param e o aplicativo insiste, ele acaba sabendo o resultado.
:::

::: demonstracao
A posição sai de vazia no máximo uma vez, porque a única escrita exige que ela esteja vazia. O débito acompanha a gravação de `pago`, então acontece no máximo uma vez, o que prova (1). Toda resposta é o conteúdo da posição depois da operação, já não vazio, e esse conteúdo não muda mais, o que prova (2). Se a resposta é `cancelado`, a posição nunca será `pago`, e não há débito sem essa gravação, o que prova (3). Para (4), quando as falhas param, alguma repetição de `encerrar` e sua resposta são entregues, e por (2) o conteúdo é o final. ∎
:::

Note o que não aparece no enunciado: nenhum prazo, nenhum relógio, nenhuma suposição sobre velocidade. A segurança vale sempre. Só o item (4) precisa que a rede volte. É a separação de Dwork, Lynch e Stockmeyer aplicada a um pagamento.

Em um banco de dados relacional, a operação indivisível é uma inserção com chave única. O exemplo roda no DuckDB, com uma conexão. Em produção, com pedidos simultâneos, a garantia vem da restrição de unicidade e do isolamento do banco usado, e precisa ser testada nele.

```sql rodar
create table decisao (chave text primary key, valor text not null);
insert into decisao values ('k-1', 'cancelado') on conflict do nothing;
insert into decisao values ('k-1', 'pago') on conflict do nothing;
insert into decisao values ('k-2', 'pago') on conflict do nothing;
insert into decisao values ('k-2', 'cancelado') on conflict do nothing;
select chave, valor from decisao order by chave;
```

O Pix usa a mesma estrutura em escala nacional. No canal principal, uma ordem que não for liquidada em 40 segundos é rejeitada. O manual do Banco Central acrescenta o detalhe decisivo: depois que o sistema de liquidação recebe a ordem, a rejeição é **sempre efetivada por ele** e comunicada aos participantes [@bcb2025, p. 3]. Nenhum banco conclui sozinho, pelo próprio relógio, que o pagamento morreu. Há prazo, mas quem transforma o prazo em fato é o mesmo lugar que poderia ter liquidado.

## Testar todas as ordens possíveis é barato para um caso pequeno
Provas convencem sobre o modelo. Para achar o defeito de uma regra, ajuda enumerar todas as sequências de entrega, perda e prazo. O programa a seguir faz isso para um pedido e uma única reação ao prazo. Ele procura dois defeitos: mais de um débito, e um aplicativo que afirma "não pago" quando houve débito.

```python rodar
from collections import deque


def servidor(tipo, chave, registro):
    r = dict(registro)
    if tipo == "consultar":
        return registro, 0, r.get(chave, "não achei")
    novo = "pago" if tipo == "pagar" else "cancelado"
    efeito = int(chave not in r and novo == "pago")
    r.setdefault(chave, novo)
    return tuple(sorted(r.items())), efeito, r[chave]


def vizinhos(estado, regra):
    rede, registro, efeitos, app = estado
    for i, m in enumerate(rede):
        resto = rede[:i] + rede[i + 1 :]
        yield resto, registro, efeitos, app
        if m[0] == "resposta":
            fala = app if app.startswith("diz") else "diz " + m[1]
            yield resto, registro, efeitos, fala
        else:
            reg, e, valor = servidor(*m, registro)
            yield tuple(sorted(resto + (("resposta", valor),))), reg, efeitos + e, app
    if app == "espera 1":
        yield tuple(sorted(rede + (regra["depois"],))), registro, efeitos, "espera 2"
    if regra.get("esquece") and registro:
        yield rede, (), efeitos, app


def explorar(regra):
    inicio = ((("pagar", "k1"),), (), 0, "espera 1")
    vistos, fila = {inicio}, deque([inicio])
    while fila:
        for v in vizinhos(fila.popleft(), regra):
            if v not in vistos:
                vistos.add(v)
                fila.append(v)
    duplo = any(e > 1 for _, _, e, _ in vistos)
    engano = any(e and app in ("diz não achei", "diz cancelado") for _, _, e, app in vistos)
    return len(vistos), duplo, engano


regras = {
    "repete com chave nova": {"depois": ("pagar", "k2")},
    "repete com a mesma chave": {"depois": ("pagar", "k1")},
    "mesma chave, servidor esquece": {"depois": ("pagar", "k1"), "esquece": True},
    "consulta e acredita": {"depois": ("consultar", "k1")},
    "encerra": {"depois": ("encerrar", "k1")},
}
for nome, regra in regras.items():
    estados, duplo, engano = explorar(regra)
    print(f"{nome}: {estados} estados, débito duplo {duplo}, app enganado {engano}")
```

Três linhas da saída merecem leitura lenta. "Consulta e acredita" engana o aplicativo: a consulta chega antes do pedido atrasado, responde "não achei", e o débito acontece depois. "Mesma chave, servidor esquece" volta a duplicar: a chave certa não vale nada se o registro foi apagado cedo demais. "Encerra" passa nas duas verificações. O modelo tem um pedido e uma reação. Ele encontra defeitos com certeza, mas a ausência de defeito aqui não substitui a demonstração.

## Por quanto tempo guardar a chave
Guardar para sempre é correto e caro. Com 500 pagamentos por segundo e 200 bytes por registro (números inventados), um dia ocupa 8,64 GB. A pergunta útil é qual o menor período seguro.

::: lema Período mínimo de retenção
Suponha que o cliente só repita uma chave até $H$ segundos depois do primeiro envio e que nenhuma mensagem fique mais de $D$ segundos na rede. Se o servidor guarda cada registro por $V \ge H + D$ segundos, um registro nunca é apagado antes de chegar a última cópia. Se $V < H + D$, existe uma execução com efeito duplo.
:::

::: demonstracao
Conte o tempo a partir do primeiro envio. O registro nasce no instante 0 ou depois, então só é apagado em $V$ ou depois. A última cópia sai até $H$ e chega até $H+D \le V$. Isso prova a primeira parte. Para a segunda, faça o primeiro envio chegar de imediato, com o registro apagado em $V$, e a repetição enviada em $H$ demorar $D$. Ela chega em $H+D > V$, não encontra registro e produz novo efeito. ∎
:::

Quando relógios diferentes medem $H$ e $V$, some a diferença máxima entre eles. O ponto frágil é $D$: na internet ninguém o garante. Se não há limite, nenhum $V$ finito é seguro, e o servidor precisa de outro sinal. Há dois na literatura:

- **Confirmação do cliente.** O cliente avisa quais respostas já recebeu, e o servidor apaga até ali. Birrell e Nelson faziam isso com um número de sequência crescente por processo, e descartavam o estado depois de um intervalo como cinco minutos, contando que nenhuma cópia antiga chegaria mais tarde [@birrell1984, p. 51].
- **Concessão com prazo.** O RIFL, de Lee e outros, dá a cada cliente uma concessão renovável e verifica a validade dela em **cada** chamada. Se expirou, a repetição é recusada em vez de executada. A dúvida pode reaparecer, mas é detectada e informada, nunca vira duplicata silenciosa [@lee2015]. O custo medido pelos autores foi de 530 nanossegundos sobre uma escrita durável de 13,5 microssegundos, no sistema RAMCloud.

A tese de Seo Jin Park, um dos autores, registra os dois casos em que nem assim há exatamente uma vez: o cliente cai e não volta, ou uma mensagem fica retida por um tempo extraordinário, como mais de 24 horas [@park2019, p. 10].

```svg alt="Linha do tempo: o primeiro envio cria o registro; a última repetição sai em H; a cópia mais lenta chega em H mais D; o registro deve ser guardado até depois disso" legenda="O registro (faixa verde) precisa cobrir a última repetição mais o atraso máximo da rede. Se a faixa termina antes do ponto vermelho, a cópia atrasada vira um segundo débito."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><path d="M24 130H384" stroke="#94a3b8" stroke-width="2"/><rect x="40" y="52" width="320" height="30" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="73" font-size="16" fill="#e6edf3" text-anchor="middle">registro guardado (V)</text><circle cx="40" cy="130" r="7" fill="#6aaeff"/><circle cx="190" cy="130" r="7" fill="#6aaeff"/><circle cx="318" cy="130" r="7" fill="#fb8b8b"/><path d="M190 118Q254 92 312 120" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><text x="254" y="122" font-size="15" fill="#facc15" text-anchor="middle">D</text><path d="M40 146H184" stroke="#6aaeff" stroke-width="2"/><text x="112" y="164" font-size="15" fill="#6aaeff" text-anchor="middle">H</text><text x="24" y="190" font-size="15" fill="#e6edf3">primeiro</text><text x="24" y="208" font-size="15" fill="#e6edf3">envio</text><text x="190" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">última</text><text x="190" y="208" font-size="15" fill="#e6edf3" text-anchor="middle">repetição</text><text x="318" y="190" font-size="15" fill="#fb8b8b" text-anchor="middle">cópia lenta</text><text x="318" y="208" font-size="15" fill="#fb8b8b" text-anchor="middle">chega</text><text x="200" y="32" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">V tem de cobrir H + D</text></svg>
```

## A repetição que chega no meio pede uma quarta resposta
Entre "nunca vi" e "já terminei" existe "estou fazendo". O servidor que só procura resultados prontos trata esse caso como novo e executa em paralelo. A tabela junta os quatro estados do RIFL [@lee2015, p. 4] com a conduta que eles pedem em uma interface web. A coluna da direita é uma sugestão da aula.

| Estado da chave | O que o servidor faz | O que responde |
|---|---|---|
| Nova | Marca como em andamento e executa | O resultado |
| Em andamento | Não executa | Conflito, ou "aguarde e consulte" |
| Concluída | Não executa | O mesmo resultado da primeira vez |
| Vencida | Não executa | Recusa explícita, para a dúvida ficar visível |

O rascunho do `Idempotency-Key` também recomenda um erro de conflito para a repetição concorrente [@idemkey2026, seção 2.6]. A marca "em andamento" cria um problema próprio: se o servidor cai depois dela, a chave fica presa. Se a marca e o efeito estão na mesma transação, a queda desfaz os dois e a chave volta a ser nova. Se não estão, é preciso um prazo para a marca, e o teorema da janela reaparece: quando o prazo vence, ninguém sabe se o efeito saiu.

## O que a norma do HTTP diz sobre o silêncio
A RFC 9110 trata o caso com precisão. Um cliente que perde a conexão antes da resposta pode repetir sozinho um método idempotente, como `PUT` ou `DELETE`. Para os demais, não deve repetir, a menos que saiba que a semântica é idempotente **ou** que o pedido original nunca foi aplicado. Um intermediário não pode repetir por conta própria um pedido não idempotente [@rfc9110, seção 9.2.2]. A segunda exceção é a definição de "desconhecido" pelo avesso: só repete quem tem como separar as duas execuções.

Dois códigos de resposta ajudam a não mentir:

- `504 Gateway Timeout` diz que o intermediário não recebeu resposta a tempo. Não diz que a operação falhou. Tratar 504 como fracasso é repetir o erro do aplicativo.
- `202 Accepted` diz que o pedido foi aceito e pode ou não vir a ser executado. É o modo honesto de devolver "pendente", junto com um endereço de consulta.

O cabeçalho `Idempotency-Key` ainda é rascunho no IETF, sem força de norma. A versão 09, de novembro de 2026, manda publicar a política de expiração das chaves e descreve o uso de uma impressão digital do conteúdo, para recusar a mesma chave com outro pedido [@idemkey2026]. O diretório de chaves do Pix já usa a ideia: a criação de vínculo leva um `RequestId`, a repetição recebe resposta equivalente à primeira, e o mesmo identificador com parâmetros diferentes é recusado [@bcbdict].

# quebre
## Idempotente não quer dizer seguro para repetir a qualquer momento
Gravar "saldo = 2" duas vezes dá o mesmo que gravar uma. Mesmo assim, repetir tarde pode destruir o trabalho de outra pessoa. O exemplo é de Lee e outros: B grava 2, o servidor cai antes de responder, A grava 3, e então B repete o 2 [@lee2015, p. 2].

```python rodar
class Servidor:
    def __init__(self):
        self.valor, self.prontos = 0, {}

    def gravar(self, chave, valor, reconhece):
        if reconhece and chave in self.prontos:
            return self.prontos[chave]
        self.valor = valor
        self.prontos[chave] = f"gravei {valor}"
        return self.prontos[chave]


for reconhece in (False, True):
    s = Servidor()
    s.gravar("b-1", 2, reconhece)
    s.gravar("a-1", 3, reconhece)
    s.gravar("b-1", 2, reconhece)
    print(f"reconhece a repetição: {reconhece}; valor final {s.valor}")
```

Na primeira linha, a gravação de A sumiu. A operação é idempotente **isolada**, mas a repetição não está isolada: há outras no meio. O que se quer é que cada operação pareça acontecer uma vez, em um instante entre o pedido e a resposta. Isso exige reconhecer a repetição, e não só tolerá-la.

## A mesma chave também pode causar defeito
A aula recomenda uma chave por intenção. No Spark, tentativas diferentes de uma mesma etapa usavam o mesmo identificador em um mapa interno. Uma tentativa antiga, dada como morta, continuava viva e atualizava o mapa junto com a nova, até corrompê-lo [@stoica2024, p. 67]. A lição completa tem duas chaves:

- a chave da **intenção** impede o segundo efeito;
- o número da **tentativa** permite ignorar notícias de uma tentativa que já foi substituída.

O RIFL trata o mesmo ponto com quatro respostas possíveis para um pedido que chega: novo, concluído, em andamento e vencido [@lee2015, p. 4]. "Em andamento" é a que as implementações caseiras mais esquecem, na avaliação desta aula: a repetição chega enquanto a primeira ainda roda, não encontra resultado pronto e começa outra execução.

## Estornar na dúvida é apostar duas vezes
Outra saída comum é desfazer: "não sei se paguei, então mando um estorno". O estorno também viaja pela rede. Ele pode se perder, repetir ou **chegar antes** do pagamento atrasado. Se o serviço responde "não há o que estornar" e depois recebe o pagamento, o dinheiro sai. O estorno só é seguro quando carrega a mesma chave e, na ausência do pagamento, ocupa o lugar dele. Ou seja, quando é um `encerrar`. Desfazer etapas já confirmadas é o assunto da aula Saga e compensação.

## O prazo termina a espera, não o trabalho
Quando o aplicativo desiste, o serviço não fica sabendo. A chamada continua do outro lado, sem ninguém para receber o resultado. Nelson dá a ela o nome de órfã e discute dois destinos: exterminá-la, o que exige guardar em memória durável a lista de chamadas em aberto, ou deixá-la terminar e **adotar** o resultado quando a repetição chegar [@nelson1981, p. 47].

A adoção é o que a chave de idempotência faz: a repetição encontra o trabalho da órfã e fica com ele. O extermínio corresponde ao cancelamento, e o pedido de cancelar também é uma mensagem que pode se perder. Há ainda um defeito específico: Stoica e outros relatam um caso do Hive em que uma tarefa cancelada era tomada por fracassada e voltava para a fila [@stoica2024, p. 66]. Cancelar precisa ser um estado final, distinto de falhar.

## A dúvida sobe pela cadeia, e quem está no meio costuma apagá-la
Se A chama B, e B chama C, um silêncio de C deixa B em dúvida. O que B deve dizer a A? A regra abaixo é da aula e vale para uma operação feita de passos com efeito.

| O que B sabe dos passos | O que B pode afirmar |
|---|---|
| Todos concluídos | Sucesso |
| Um recusado, e nenhum outro teve efeito | Falha definitiva |
| Um recusado, e outro já teve efeito | Falha só depois de desfazer; até lá, pendente |
| Algum desconhecido | Desconhecido |

A última linha é absorvente: um passo desconhecido torna o todo desconhecido. Na prática, muitos serviços intermediários capturam o prazo esgotado e devolvem um erro genérico, e quem está acima lê "falhou". A informação se perde na tradução. Stoica e outros documentam a perda no sentido contrário, no Hadoop: um erro de permissão, que não se deve repetir, era embrulhado em uma exceção geral, sempre repetida [@stoica2024, p. 65]. Um tipo de erro próprio para "não sei", que atravesse as camadas sem ser convertido, evita os dois casos.

## Dizer "ainda não sei" quando alguém exige sim ou não
O tipo de erro próprio atravessa as camadas do programa. Falta a última camada, que é gente. Ali, o "desconhecido" costuma ser apagado por educação, por medo ou por pressa. A cena é composta e fictícia, com números inventados.

Em um porto pesqueiro, o leilão começa às 4h. Cada arremate é gravado por um serviço, que devolve "vendido". Às 5h40, a rede oscila, e 38 lotes ficam sem resposta. O serviço está sendo reiniciado, e a consulta ao registro só volta às 6h10. Baltazar, que comprou sete desses lotes, está com o caminhão ligado: "é meu ou não é?".

Jacira opera o leilão. Ela sabe calcular o que o silêncio diz. Naquele sistema, 0,2% dos pedidos se perdem na ida, e 1,8% das respostas se perdem na volta. Pela fórmula da aula, a chance de um lote sem resposta ter sido vendido é de **90%**.

### Dois pedidos sensatos que se chocam
Norberto, gerente do leilão, quer anunciar que está tudo vendido. Noventa por cento é muito. O peixe perde valor a cada meia hora, há 20 caminhões na doca, e da última vez que o leilão parou dois compradores foram para o porto vizinho.

Cidália vende pela cooperativa. Se um lote não foi gravado e o caminhão levar, ela terá entregado peixe sem venda registrada, e quem espera o pagamento é a tripulação de um barco. Se o lote ficar preso à toa, ela também perde. Quer uma resposta, qualquer que seja, que não mude depois.

Jacira faz a conta que ninguém pediu. Com 38 lotes a 90%, o esperado são 34 vendidos e 4 não. A chance de **todos** estarem vendidos é de 1,8%. Norberto está certo sobre cada lote e errado sobre o anúncio.

### O que custa mais: hesitar ou ter de voltar atrás?
Quem fala com segurança convence mais. Isso é medido, e joga a favor de Norberto. Elizabeth Tenney e colegas acrescentaram o que acontece depois. Em dois experimentos sobre testemunhos, um erro tirou mais credibilidade de quem o tinha afirmado com certeza do que de quem tinha mostrado dúvida. Depois do erro, a pessoa menos segura podia até parecer mais confiável [@tenney2007].

Lemos o resumo. O estudo trata de testemunho, e não de um leilão com caminhão ligado, e nele o erro acaba aparecendo. Quando ninguém confere, a certeza falsa pode sair de graça para quem a disse. No porto, o registro volta às 6h10 e confere tudo.

### Três respostas possíveis às 5h45
| Resposta | Ganha | Perde |
|---|---|---|
| "Está tudo vendido" | os caminhões saem já | uns 4 lotes sairão sem venda, e ninguém saberá quais até as 6h10 |
| "Tudo parado até o sistema voltar" | nenhum erro | meia hora de peixe na doca, para 34 lotes que estavam certos |
| "Estes 38 estão em dúvida. O resto está confirmado e pode sair. Às 6h10 digo lote por lote" | só para o que precisa parar | 25 minutos, gelo, e a irritação de quem está com o motor ligado |

Jacira escolhe a terceira e diz isso no alto-falante. Baltazar grita que ela não sabe trabalhar. Norberto fica ao lado dela, e esse é o apoio que faltava, porque a frase sozinha não aguenta a pressão de vinte motoristas. Ele oferece o gelo da casa para os 38 lotes.

Às 6h10 o registro responde: 33 vendidos, 5 não. Os cinco voltam ao pregão, e um deles sai por menos. Baltazar perde um lote que dava como seu. Ele vai embora bravo, com a nota certa.

O que Jacira **não** disse também conta. Ela não falou "provavelmente está vendido". Baltazar teria ouvido a última palavra e carregado o caminhão.

::: exercicio Responda a quem exige sim ou não
Um cliente importante pergunta se a operação dele aconteceu. O sistema não respondeu, e você só saberá daqui a meia hora. Seu gerente está ouvindo. Escreva o que diria, em até quatro frases.
:::
::: solucao
Uma versão: "Baltazar, ainda não sei se estes sete lotes foram gravados, e ninguém aqui sabe. Às 6h10 o registro volta, e eu venho até você com a resposta de cada um. Até lá, eles ficam no gelo por nossa conta, e nada será vendido a outra pessoa. Os seus outros quatro estão confirmados e podem subir agora."

**Correção, de 0 a 5.** Diz "não sei" com todas as letras, sem "provavelmente" (1). Dá a hora e quem traz a resposta (1). Protege a pessoa durante a dúvida, com algo concreto (1). Separa o que já é certo (1). Não culpa a rede nem um colega (1). Se a hora for um palpite, diga que é, e marque quando volta a falar.
:::

**Um degrau acima.** Uma principal leva a cena para o desenho: a tela de Jacira só tem "vendido" e "não vendido", e o terceiro estado precisou sair da boca dela. Uma diretora pergunta o que fez "não sei" ser uma frase de coragem naquele porto. Se a última pessoa que parou a doca ouviu bronca e a que chutou certo ouviu elogio, foi ela quem retirou o terceiro estado do sistema, muito antes de a rede cair.

## O detector pode dizer "vivo" enquanto o trabalho está parado
Muitas equipes tentam reduzir a dúvida consultando a saúde do serviço. Lou, Huang e Smith analisaram 100 casos de falha parcial em cinco sistemas. Em 48% deles, alguma função ficou travada com o processo de pé [@lou2020]. Um sinal de vida emitido por outra linha de execução continua normal. Huang e outros relatam o mesmo na nuvem da Microsoft: máquinas virtuais sem rede, cujo detector recebia sinais por um caminho que não passava pela parte quebrada [@huang2017, p. 2]. Saber que o serviço está vivo não responde "o meu pagamento aconteceu?". Só o registro responde.

::: limite O que estes estudos permitem concluir
- As amostras vêm de defeitos **relatados e corrigidos** em projetos de código aberto, em geral de infraestrutura de dados. Aplicações de negócio podem ter outra distribuição.
- As porcentagens descrevem os defeitos encontrados, não a chance de um sistema falhar.
- A busca por palavras deixa casos de fora. Stoica e outros avisam que podem ter perdido problemas de repetição cujos relatos não usam as palavras procuradas [@stoica2024, p. 65].
- Números de artigo também precisam de conferência. Dai e outros atribuem 47% dos 156 defeitos ao mau uso do valor do prazo, mas o texto conta 65 defeitos nessa categoria [@dai2018, p. 3], e 65 de 156 são 41,7%. A ordem das causas não muda. O número exato merece cautela.
:::

## O lugar da garantia continua sendo a ponta
Diante de tudo isso, é tentador comprar uma fila ou um barramento que prometa "exatamente uma vez". Saltzer, Reed e Clark já respondiam a isso em 1984. A rede pode eliminar as cópias que ela mesma cria, mas não as que a aplicação cria ao repetir por conta própria, porque para a rede são mensagens diferentes. E a confirmação que interessa não é "chegou", é "fiz" ou "não fiz", que só a aplicação de destino pode dar [@saltzer1984]. A promessa do produto vale entre as fronteiras dele. O efeito no seu banco de dados fica do lado de fora.

# agora
## Exercícios
::: exercicio Classificar o que se sabe
Para cada situação, diga se o resultado é sucesso, falha definitiva ou desconhecido: (a) resposta "saldo insuficiente"; (b) `504` do intermediário; (c) a conexão foi recusada antes de o pedido ser enviado; (d) a conexão caiu depois de enviar o pedido inteiro; (e) `202`.
:::
::: solucao
(a) Falha definitiva: o serviço decidiu. (b) Desconhecido: o intermediário não sabe o que houve depois dele. (c) Falha definitiva para esta tentativa: nada foi enviado, então nada pode ter sido executado por ela. (d) Desconhecido. (e) Nem sucesso nem falha: pendente por declaração do servidor, que ficou responsável por informar o desfecho.
:::

::: exercicio Quanto vale o silêncio
Meça $p=0{,}02$ e $q=0{,}03$. Calcule a chance de o pagamento ter ocorrido, dado o silêncio.
:::
::: solucao
O numerador é $(1-0{,}02)\times 0{,}03 = 0{,}0294$. O denominador é $0{,}02+0{,}0294 = 0{,}0494$. O resultado é 0,595. Avisar "não foi pago" erraria em cerca de 60% dos silêncios.
:::

::: exercicio Repetir no máximo três vezes
Com os mesmos $p$ e $q$, o aplicativo faz até 3 tentativas com chaves novas. Qual o número esperado de débitos e a chance de terminar sem resposta?
:::
::: solucao
A chance de uma tentativa dar resposta é $s = 0{,}98 \times 0{,}97 = 0{,}9506$, e a de silêncio é $0{,}0494$. A tentativa $k$ acontece com probabilidade $0{,}0494^{k-1}$ e debita com probabilidade 0,98. O total esperado é $0{,}98\,(1 + 0{,}0494 + 0{,}0494^2) \approx 1{,}0308$. A chance de três silêncios é $0{,}0494^3 \approx 0{,}00012$. O limite de tentativas quase não reduz as duplicatas, porque elas nascem já na segunda tentativa.
:::

::: exercicio Achar o período de retenção
O aplicativo repete por até 15 minutos. A fila intermediária pode reter uma mensagem por até 4 horas. Os relógios divergem em até 1 minuto. A equipe apaga chaves após 1 hora. Está certo? O que você mudaria?
:::
::: solucao
Não. O mínimo é $15 + 240 + 1 = 256$ minutos, pouco mais de 4 horas e 15 minutos. Há duas correções. A primeira é guardar por mais tempo, com folga. A segunda ataca $D$: colocar no pedido um horário limite e fazer o servidor recusar o que chegar depois dele, o que torna $D$ pequeno por decisão, e não por esperança. A segunda depende dos relógios, por isso a divergência entra na conta.
:::

::: exercicio Consulta com espera
Uma colega propõe: "consulte; se não achar, espere 30 segundos e consulte de novo; se ainda não achar, diga que não foi pago". Em que hipótese isso é correto? Construa uma execução em que falha.
:::
::: solucao
É correto se nenhuma mensagem puder chegar mais de 30 segundos depois de enviada e o servidor registrar no ato. Execução ruim: o pedido fica retido 31 segundos em um intermediário; as duas consultas respondem "não achei"; o aplicativo avisa que não pagou; o pedido chega e debita. A proposta transforma um problema de segurança em uma aposta sobre o tempo. Encerrar não precisa da aposta.
:::

::: exercicio Nível de qualificação: consulta não separa execuções
Prove: se a única operação além de `pagar` é uma consulta que não altera o servidor, e não há limite de atraso na rede, nenhum aplicativo determinístico garante ao mesmo tempo que (i) nunca afirma "não pago" sobre um pagamento que ocorre e (ii) quando o pedido se perde, acaba afirmando "não pago", mesmo com todas as consultas respondidas. Depois diga qual propriedade de `encerrar` quebra a prova.
:::
::: solucao
Suponha que exista um aplicativo assim. Tome a execução $r$ em que o pedido se perde e todas as consultas são respondidas com "não achei". Por (ii), em algum instante $t$ o aplicativo afirma "não pago". Construa $r'$ igual a $r$ até $t$, com uma diferença: o pedido não se perdeu, está retido na rede. As consultas não alteram o servidor, e ele ainda não recebeu nada, então responde o mesmo. A visão do aplicativo é idêntica até $t$, logo ele afirma "não pago" em $r'$. Depois de $t$, a rede entrega o pedido, permitido porque não há limite de atraso, e o débito ocorre. Isso viola (i).

A prova usa que a consulta deixa o servidor igual nas duas execuções **depois de** $t$. Encerrar escreve. Em $r'$, quando o pedido chega, a posição já está ocupada e não há débito. A impossibilidade não se aplica porque a pergunta passou a mudar a resposta futura.
:::

## Um roteiro de pesquisa para poucas semanas
**Pergunta.** Em um serviço pequeno com chave de idempotência, em quais pontos de queda ainda surge efeito duplo ou resposta errada?

**Método.** Escreva um serviço local com SQLite e um cliente que repete. Numere todos os pontos entre receber o pedido e responder. Para cada ponto, rode o serviço em um processo separado e encerre-o à força ali. Reinicie, deixe o cliente insistir e compare o total de débitos com o que o cliente afirma. Repita com o registro na mesma transação do débito, em transação separada antes e em transação separada depois.

**Dado.** Uma tabela de pontos por variante, com a contagem de efeitos e de afirmações erradas.

**Ameaças à validade.** Encerrar o processo não simula queda de energia, que também perde o que o sistema operacional ainda não gravou em disco. Um serviço de brinquedo tem menos pontos de queda que um real. Declare os dois limites. O resultado esperado pelo teorema da janela é que só a primeira variante passe em todos os pontos. Encontrar o contrário indicaria um defeito no experimento ou na leitura do teorema, e ambos valem a investigação.

# lembrar
## Onde ainda há disputa
::: debate "Exatamente uma vez" existe?
Quem nega se apoia em resultados como os desta aula: com quedas e sem memória durável, não há protocolo [@fekete1993]. Quem afirma tem sistemas funcionando, com medidas [@lee2015]. As duas frases são verdadeiras porque falam de coisas diferentes. A **entrega** exatamente uma vez não se garante. O **efeito** exatamente uma vez se obtém repetindo a entrega e reconhecendo a repetição, desde que o registro seja durável, indivisível com o efeito e guardado por tempo suficiente. Quando alguém disser a expressão em uma reunião, pergunte: de qual fronteira até qual fronteira, e o que acontece quando o registro expira?
:::

::: aberto Compor garantias entre sistemas diferentes
**Situação.** Beldi dá tolerância a falhas e transações a funções sem servidor que guardam estado, com registros em cima de serviços existentes [@zhang2020]. O ExoFlow separa a recuperação da execução em fluxos de tarefas. Seus autores afirmam que integrar várias técnicas de recuperação em um mesmo sistema ainda é raro e difícil, e que saídas externas às vezes não podem ser desfeitas, então se costuma exigir de quem programa que elas sejam idempotentes [@zhuang2023].

**Como investigar.** *Pergunta:* em uma cadeia com um banco de dados, uma fila e uma interface de terceiros, qual é a menor informação que cada fronteira precisa expor para o conjunto ter efeito único? *Método:* modelar as fronteiras como no programa de enumeração desta aula e retirar uma hipótese por vez. *Dado:* o conjunto mínimo de hipóteses por topologia. *Ameaça:* o modelo pode omitir um modo de falha real. *O que mudaria a conclusão:* uma fronteira que nem reconhece chave nem permite consulta, mas ainda assim admite efeito único por outro meio.
:::

::: aberto Encontrar defeitos de repetição antes da produção
**Situação.** Stoica e outros combinaram injeção de falhas, análise estática e um modelo de linguagem e acharam mais de 100 defeitos novos em oito aplicações. Nenhuma técnica cobriu as outras: 42 por testes, 87 por análise, 20 em comum [@stoica2024, p. 64]. Eles tratam a repetição como algo que continua difícil de implementar e testar.

**Como investigar.** *Pergunta:* quantos defeitos de "como repetir" (estado não limpo, tentativas misturadas) um explorador de sequências encontra que a injeção de falhas simples não encontra? *Método:* aplicar os dois ao mesmo conjunto de defeitos conhecidos. *Dado:* defeitos encontrados, tempo e alarmes falsos. *Ameaça:* escolher defeitos que favorecem uma das ferramentas. *O que mudaria a conclusão:* um conjunto de defeitos sorteado, e não escolhido, com resultado inverso.
:::

::: aberto Verificar quem só viu parte da história
**Situação.** Quem testa bancos de dados por fora enfrenta o mesmo desconhecido. O verificador Elle registra a transação sem resposta como indeterminada, nem confirmada nem abortada, e o artigo mostra que quanto menos transações assim, mais anomalias se consegue detectar [@kingsbury2020]. Tratar o indeterminado como fracasso geraria acusações falsas contra o banco testado.

**Como investigar.** *Pergunta:* quanto poder de detecção se perde a cada ponto percentual de operações indeterminadas? *Método:* injetar um defeito conhecido, variar a taxa de respostas perdidas e medir quantas vezes o verificador o encontra. *Dado:* uma curva de detecção por taxa. *Ameaça:* o resultado depende do tipo de defeito e da carga. *O que mudaria a conclusão:* defeitos que só aparecem justamente quando há respostas perdidas, o que faria a curva subir antes de cair.
:::

## O que levar para a próxima decisão
1. Dê ao desconhecido um estado próprio, gravado antes do primeiro envio.
2. Deixe um único lugar decidir, uma única vez, e faça todos os outros aprenderem com ele.
3. Use o prazo para decidir quando perguntar, nunca para decidir o que aconteceu.
4. Prefira a operação que transforma a dúvida em fato à consulta que descreve um instante.
5. Escreva por quanto tempo a chave vale e o que acontece com quem chega depois.
