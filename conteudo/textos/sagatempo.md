# ideia

## Um nome só esconde três perguntas

A primeira passada separa os estilos por quem comanda. Na literatura, a palavra "estilo" costuma juntar três decisões que podem ser tomadas em separado:

1. **Quem decide o próximo passo?** Um componente ou cada participante.
2. **Quem conhece o estado do pedido?** Um registro ou ninguém em particular.
3. **Como se comunicam?** Chamada que espera a resposta ou mensagem que segue sem esperar.

Megargel, Poskitt e Shankararaman descrevem a coreografia como troca assíncrona de mensagens e a orquestração como um controlador que conduz o processo de modo síncrono [@megargel2021]. Nessa descrição, a terceira pergunta vem amarrada à primeira. Não precisa ser assim. O motor Durable Functions roda orquestrações cujo progresso fica em disco enquanto um passo demora, sem manter ninguém esperando na linha [@burckhardt2021, p. 4]. É orquestração com comunicação assíncrona. A clínica do nosso caso usa essa combinação, porque o convênio pode levar horas. Os três autores também a reconhecem, com outro nome: chamam de híbrido, ou coreografia com motor de processo, o desenho em que um controlador publica e escuta eventos [@megargel2021, p. 5 do PDF]. Antes de discordar de alguém sobre o estilo, confira se a pessoa não está dando outro nome ao mesmo desenho.

A pesquisa de Laigner e coautores explica de onde vem a confusão: na prática relatada por profissionais, os mecanismos com centro eram síncronos e sobre HTTP, e as coreografias eram na maioria assíncronas e por eventos [@laigner2021, p. 5]. A associação é um fato sobre **aquelas empresas**, não uma lei.

::: definicao Orquestração e coreografia
Numa **orquestração**, existe um componente cuja memória contém o estado de cada pedido e cujas decisões determinam o próximo comando. Numa **coreografia**, a decisão de cada participante depende só do que ele mesmo viu, e o estado do pedido é a união de memórias que ninguém junta.
:::

A definição é desta aula. Ela usa as perguntas 1 e 2 e deixa a 3 livre, de propósito.

```svg alt="Tabela de dois por dois: nas colunas, chamada que espera e mensagem; nas linhas, com centro e sem centro. A célula com centro e mensagem está destacada como o caso da clínica" legenda="Duas decisões independentes geram quatro desenhos. Leia a linha para saber quem decide e a coluna para saber se alguém fica esperando. O destaque amarelo é a escolha da clínica: há um centro, e ninguém espera na linha."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="172" y="28">chamada que espera</text><text x="320" y="28">mensagem</text></g><g font-size="16" font-weight="700" fill="#e6edf3"><text x="12" y="88">Com</text><text x="12" y="108">centro</text><text x="12" y="194">Sem</text><text x="12" y="214">centro</text></g><rect x="92" y="44" width="150" height="92" rx="9" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><rect x="252" y="44" width="136" height="92" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="3"/><rect x="92" y="150" width="150" height="92" rx="9" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><rect x="252" y="150" width="136" height="92" rx="9" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><g font-size="15" fill="#e6edf3" text-anchor="middle"><text x="167" y="84">centro chama</text><text x="167" y="106">e aguarda</text><text x="320" y="78">centro anota</text><text x="320" y="98">e dorme</text><text x="320" y="122" fill="#facc15" font-weight="700">a clínica</text><text x="167" y="190">um serviço</text><text x="167" y="212">chama o outro</text><text x="320" y="190">cada um reage</text><text x="320" y="212">a eventos</text></g></svg>
```

## "Coreografia" quer dizer duas coisas quase opostas

Este é o desencontro mais caro do vocabulário. Para muitos times, coreografia é a **ausência** de uma descrição central: cada serviço escuta e publica. Para quem estuda linguagens, é o contrário: uma **descrição global** de quem fala com quem.

O W3C usou o segundo sentido em 2005. A linguagem WS-CDL descreve colaborações entre pares definindo, de um ponto de vista global, o comportamento observável comum, em que trocas ordenadas de mensagens cumprem um objetivo [@wscdl2005]. A página do W3C ainda o mostra como Candidate Recommendation, a etapa em que se pedem implementações. A tese de Montesi vai na mesma direção: uma coreografia é um programa que dá a visão global das mensagens, e dela se geram os programas de cada participante [@montesi2013, p. 3 e 21 do PDF].

A diferença tem consequência prática. No primeiro sentido, ninguém sabe dizer qual é o fluxo. No segundo, o fluxo está escrito e o que não existe é um **componente que o execute**. Você pode ter o melhor dos dois: sem centro na execução e com um documento único do fluxo, mantido e testado.

| Fonte | O que chama de coreografia | Existe descrição do todo? |
|---|---|---|
| Azure, 2026 | Serviços trocam eventos sem controlador central | Não é exigida |
| Megargel e coautores, 2021 | Comunicação por mensagens assíncronas | Não é o critério |
| WS-CDL, 2005 | Descrição global de colaborações entre pares | Sim, é a própria coreografia |
| Montesi, 2013 | Programa global do qual saem os locais | Sim, e é executável |

A linha da Azure vem da página do padrão Saga [@azuresaga], e a de Megargel, da seção que descreve os padrões [@megargel2021, p. 3-4 do PDF]. Quando a reunião travar em "orquestrar ou coreografar", pergunte primeiro em qual dos dois sentidos cada pessoa está falando.

## O que a prática mostra, com a ressalva de quem respondeu

Laigner e coautores perguntaram a profissionais como coordenam operações entre serviços. De 162 respostas, 37 marcaram orquestração, 24 saga com coordenador e 24 um serviço de fachada que chama os outros. Juntas, são 52% das respostas. Os autores estimam em cerca de 20% as que cabem à coreografia, depois de corrigir respostas trocadas [@laigner2021, p. 5].

O mesmo artigo achou o oposto no código aberto e nos artigos: ali predominam fluxos por eventos, e só um dos nove projetos analisados usava orquestração parecida com saga [@laigner2021, p. 4]. A explicação não está medida. Uma hipótese desta aula: projetos de demonstração não têm prazo combinado com cliente, nem uma pessoa ligando para saber onde está o pedido.

# imagine

## A ola não tem prazo, e a quadrilha tem uma só marcadora

A analogia mostra bem a perda de visão. Na ola, quem está no setor 12 não sabe se ela morreu ou se está dando a volta. Ela engana em três pontos.

**A ola aceita falhar.** Ninguém é prejudicado se ela some. Um exame perdido tem dona. O estilo sem centro parece leve na analogia porque nela não existe obrigação de terminar.

**A marcadora é uma pessoa só, e o coordenador não deveria ser.** Se ela perde a voz, a quadrilha para. Um coordenador de software pode ter várias cópias que leem o mesmo registro. O que não pode ter cópias divergentes é o **registro**.

**A marcadora não dança pelos pares.** Ela diz a ordem, e cada par sabe o próprio passo. Quando o coordenador passa a calcular o preço do exame ou a regra do convênio, ele começou a dançar pelos outros. É o vazamento de regras que a decisão da primeira passada cita como risco.

# preveja

## Quatro previsões que costumam sair erradas

Não achei estudo que meça esses erros de intuição. A lista é inferência da aula, com a razão de cada um.

**"Se não houve erro, andou."** Uma coreografia parada não gera exceção. A ausência de um evento só vira informação quando alguém sabia que ele deveria chegar.

**"Está atrasado" é uma observação.** Parece uma medida, como temperatura. É uma decisão. Veja a razão exata.

::: teorema Atraso e perda são indistinguíveis até qualquer instante
Suponha que a rede não garanta tempo máximo de entrega. Para qualquer vigia e qualquer instante $t$, existem duas execuções, uma em que a mensagem se perdeu e outra em que ela chega depois de $t$, que são idênticas para o vigia até $t$.
:::

::: demonstracao
Tome uma execução em que a mensagem se perde, e seja $V$ tudo o que o vigia viu até $t$. Construa outra igual, exceto que a mensagem é entregue em $t+1$. Isso é permitido, porque não há tempo máximo de entrega. Até $t$, nenhum participante recebeu nada diferente nas duas, então todos agiram do mesmo modo e o vigia viu o mesmo $V$. Qualquer regra que decida com base em $V$ responde igual nas duas.
:::

O argumento de indistinguibilidade é clássico em sistemas distribuídos, e [aula:falhaparcial] trata do caso com um cliente só. Para a escolha do estilo, a consequência é direta: **alguém precisa escolher o prazo**. Na orquestração, a escolha tem lugar para morar. Na coreografia, costuma não ter.

**"Sem centro, sem acoplamento."** Nadeem e Malik apontam que, em sistemas coreografados maiores, o fluxo fica embutido no código de vários serviços, com suposições sobre entradas, saídas e acordos de nível de serviço que dificultam a mudança [@nadeem2022, p. 4]. O acoplamento não some. Ele sai do código de um lugar e vai para o **formato e o significado dos eventos**.

**"O último evento a chegar é o mais recente."** O desafio da primeira passada mostra o contraexemplo. [aula:relogio] explica por que nem o carimbo de hora resolve sempre.

# rodar

## O prazo ótimo equilibra dois arrependimentos

O código da primeira passada usa prazo de 30 minutos. De onde vem esse número? Um prazo curto dispara por respostas que só estavam lentas. Um prazo longo deixa a paciente esperando por uma resposta que não vem.

Seja $p$ a chance de a resposta se perder e $R$ o tempo das que chegam. Um alarme falso custa $a$. Cada minuto de demora em perceber uma perda custa $b$. Com prazo $d$, o custo esperado por pedido é:

$$ K(d) = a\,(1-p)\,\Pr[R > d] + b\,p\,d $$

::: teorema Prazo ótimo com resposta exponencial
Se $R$ tem distribuição exponencial de média $m$ e $a(1-p) > b\,p\,m$, o custo $K$ é mínimo em

$$ d^* = m \,\ln\!\left(\frac{a\,(1-p)}{b\,p\,m}\right) $$
:::

::: demonstracao
Com $\Pr[R>d] = e^{-d/m}$, temos $K'(d) = -\frac{a(1-p)}{m}e^{-d/m} + bp$ e $K''(d) = \frac{a(1-p)}{m^2}e^{-d/m} > 0$. A função é convexa, então o ponto em que $K'=0$ é o mínimo. Resolva $e^{-d/m} = \frac{bpm}{a(1-p)}$. A condição do enunciado garante que o lado direito é menor que 1, e então $d^*>0$.
:::

```python rodar
from math import exp, log

media, perda = 10, 0.02
alarme_falso, por_minuto = 5, 1


def custo(prazo):
    engano = alarme_falso * (1 - perda) * exp(-prazo / media)
    demora = por_minuto * perda * prazo
    return engano + demora


formula = media * log(alarme_falso * (1 - perda) / (por_minuto * perda * media))
busca = min(range(121), key=custo)
print(f"fórmula: {formula:.1f} min; busca: {busca} min")
for prazo in (10, busca, 60):
    falsos = 100 * exp(-prazo / media)
    print(
        f"prazo de {prazo} min: {falsos:.1f}% das respostas boas viram alarme, custo {custo(prazo):.3f}"
    )
```

Com os números inventados do exemplo, o prazo fica em 32 minutos, mais de três vezes a média. Usar a própria média como prazo, um hábito comum, transforma em alarme 36,8% das respostas que chegariam.

```svg alt="Curva de custo por prazo em forma de vale: alta perto de zero, mínima em 32 minutos e subindo devagar até 80" legenda="O eixo horizontal é o prazo em minutos e o vertical é o custo esperado. À esquerda do mínimo, a curva despenca: encurtar demais sai caro. À direita, sobe devagar: errar para mais dói menos."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M44 200H386M44 200V20" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M44 24.1L52 54.5L60 79.2L68 99.2L76 115.2L84 128.1L96 142.7L108 153.0L124 161.8L140 166.8L156 169.2L172 169.9L196 168.8L220 166.2L244 162.9L268 159.1L292 155.1L316 151.0L340 146.8L364 142.5L380 139.6" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="172" cy="169.8" r="7" fill="#facc15"/><path d="M172 177V200" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><g font-size="15" fill="#a9b7c6"><text x="44" y="222" text-anchor="middle">0</text><text x="172" y="222" text-anchor="middle" fill="#facc15" font-weight="700">32</text><text x="284" y="222" text-anchor="middle">60</text><text x="386" y="242" text-anchor="end">prazo em minutos</text><text x="54" y="34">custo</text></g><text x="172" y="150" font-size="16" font-weight="700" fill="#e6edf3" text-anchor="middle">menor custo</text></svg>
```

::: limite A curva real tem cauda
Respostas de parceiros raramente são exponenciais. Costumam ter cauda longa: poucas demoram muito mais que a média. O método continua, com $\Pr[R>d]$ medido nos seus dados em vez da fórmula. O que muda é o resultado. Com cauda pesada, prazos longos compram menos certeza. E $p$ e $a$ mudam com o tempo: um convênio que troca de sistema invalida o prazo sem avisar.
:::

Prazos mal escolhidos são defeito estudado. O trabalho TFix+ separa dois tipos em sistemas de nuvem: o prazo **mal usado** e o prazo **ausente**. O sistema corrigiu 15 de 16 defeitos reais testados [@he2021, p. 1]. A amostra é pequena e foi escolhida por conter esse defeito, então ela mostra que a categoria existe, não com que frequência ocorre.

## O prazo prometido precisa ser repartido, e partes iguais desperdiçam

A clínica promete resposta em 3 horas. O pedido passa por agenda, convênio e aviso, cada um com o seu tempo. Quanto dar a cada passo antes de agir?

Seja $D$ o prazo total e $m_i$ o tempo médio do passo $i$, com respostas exponenciais. Queremos dividir $D$ em $d_1 + \dots + d_n$ de modo a ter o menor número esperado de passos que estouram, $\sum_i e^{-d_i/m_i}$.

::: teorema Divisão que menos estoura
Se todos os $d_i$ da solução são positivos, ela satisfaz, para uma mesma constante $\lambda$,

$$ \frac{1}{m_i}\, e^{-d_i/m_i} = \lambda \quad\text{para todo } i, \qquad\text{ou seja,}\qquad d_i = m_i \ln\frac{1}{\lambda\, m_i} $$
:::

::: demonstracao
Cada parcela é convexa em $d_i$, e a restrição é linear. Então um ponto em que nenhuma troca pequena de tempo entre dois passos melhora a soma é o mínimo. Passar um tempo $\varepsilon$ do passo $j$ para o passo $i$ muda a soma, em primeira ordem, em $\varepsilon\left(\frac{1}{m_j}e^{-d_j/m_j} - \frac{1}{m_i}e^{-d_i/m_i}\right)$. Isso é zero para todo par exatamente quando a expressão $\frac{1}{m_i}e^{-d_i/m_i}$ é igual em todos.
:::

```python rodar
from math import exp, log

medias = {"agenda": 5, "convênio": 40, "aviso": 10}
total = 180


def estouros(prazos):
    return 100 * sum(exp(-prazos[p] / m) for p, m in medias.items())


def dividir(total):
    baixo, alto = 1e-12, 1.0
    for _ in range(200):
        taxa = (baixo * alto) ** 0.5
        prazos = {p: max(0, m * log(1 / (taxa * m))) for p, m in medias.items()}
        baixo, alto = (taxa, alto) if sum(prazos.values()) > total else (baixo, taxa)
    return prazos


iguais = {p: total / len(medias) for p in medias}
proporcionais = {p: total * m / sum(medias.values()) for p, m in medias.items()}
for nome, prazos in (
    ("iguais", iguais),
    ("proporcionais", proporcionais),
    ("teorema", dividir(total)),
):
    print(
        f"{nome}: {[round(d) for d in prazos.values()]} -> {estouros(prazos):.1f} estouros a cada 100 pedidos"
    )
```

Partes iguais dão ao convênio, o passo lento, só 60 minutos, e quase todo o estouro vem dele. A divisão proporcional às médias melhora muito. A do teorema melhora um pouco mais, porque percebe que os passos rápidos precisam de folga em relação à própria média.

```svg alt="Três barras empilhadas de 180 minutos divididas entre agenda, convênio e aviso: 60, 60 e 60 com 22,6 estouros; 16, 131 e 33 com 11,4; 25, 113 e 42 com 8,1" legenda="Cada barra é o mesmo prazo de 180 minutos, repartido de um modo. Os números dentro são minutos, na ordem agenda, convênio e aviso. À direita, os estouros a cada 100 pedidos."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><g font-size="16" font-weight="700" fill="#e6edf3"><text x="14" y="26">partes iguais</text><text x="14" y="104">proporcionais à média</text><text x="14" y="182">pelo teorema</text></g><g stroke="#0f1419" stroke-width="2"><rect x="14" y="36" width="100" height="34" fill="#2f5d94"/><rect x="114" y="36" width="100" height="34" fill="#8a6d10"/><rect x="214" y="36" width="100" height="34" fill="#1f7a5a"/><rect x="14" y="114" width="27" height="34" fill="#2f5d94"/><rect x="41" y="114" width="218" height="34" fill="#8a6d10"/><rect x="259" y="114" width="55" height="34" fill="#1f7a5a"/><rect x="14" y="192" width="42" height="34" fill="#2f5d94"/><rect x="56" y="192" width="188" height="34" fill="#8a6d10"/><rect x="244" y="192" width="70" height="34" fill="#1f7a5a"/></g><g font-size="16" font-weight="700" fill="#ffffff" text-anchor="middle"><text x="64" y="59">60</text><text x="164" y="59">60</text><text x="264" y="59">60</text><text x="27.5" y="137">16</text><text x="150" y="137">131</text><text x="286" y="137">33</text><text x="35" y="215">25</text><text x="150" y="215">113</text><text x="279" y="215">42</text></g><g font-size="17" font-weight="700" fill="#facc15" text-anchor="end"><text x="388" y="59">22,6</text><text x="388" y="137">11,4</text><text x="388" y="215">8,1</text></g><text x="388" y="26" font-size="15" fill="#a9b7c6" text-anchor="end">estouros</text></svg>
```

Há um modo ainda melhor, que só existe quando alguém guarda o todo. Em vez de fixar as partes no começo, passe adiante o **instante final** e recalcule a cada passo com o tempo que sobrou. Se a agenda respondeu em 2 minutos, os 23 que restaram vão para o convênio. Na orquestração, o coordenador faz a conta. Na coreografia, o instante final precisa viajar dentro de cada evento, e cada serviço precisa respeitá-lo. É um acordo a mais no formato dos eventos. O modelo e a prova são da aula, e valem para respostas exponenciais e independentes.

## O que se paga em mensagens e em estado guardado

Para $n$ passos, um coordenador troca um comando e uma resposta com cada participante: $2n$ mensagens. Na cadeia de eventos, cada passo publica um: $n$ mensagens. A conta favorece a coreografia até alguém pedir acompanhamento. O vigia que escuta tudo recebe também os $n$ eventos, e o total de entregas volta a $2n$.

O estado guardado segue a lei de Little, que você já conhece. Com 3.000 pedidos por dia e espera média de 6 horas, há $3000/24 \times 6 = 750$ pedidos abertos em média. É esse o tamanho da tabela que o coordenador precisa consultar, e não os milhões do histórico. Um índice sobre "abertos com prazo vencido" costuma ser suficiente.

## O que foi medido sobre depurar cada estilo

Nadeem e Malik levaram um sistema de referência de venda de passagens para um motor de fluxos e compararam o tempo para depurar 22 defeitos com o do estudo original [@nadeem2022, p. 3-4]. Refiz as médias a partir da tabela deles. Deixei de fora os cinco defeitos de ambiente, porque dois deles não têm tempo no estudo original: aparecem como falha.

```python rodar
from statistics import mean

interacao = [
    (13.6, 2.4),
    (13.9, 3.6),
    (12.6, 5.2),
    (5.9, 6),
    (12, 5.3),
    (12.2, 4.8),
    (10.6, 6.1),
    (13.9, 4.8),
    (19.3, 8.1),
    (16, 7.6),
]
interno = [(1.8, 0.9), (2.9, 3), (5.9, 4.1), (3.4, 3.9), (0.7, 0.7), (1.6, 1.5), (0.4, 0.5)]
for nome, horas in (("entre serviços", interacao), ("dentro de um serviço", interno)):
    antes, depois = mean(a for a, _ in horas), mean(d for _, d in horas)
    print(f"{nome}: {len(horas)} defeitos, {antes:.1f} h no original, {depois:.1f} h com o motor")
```

A diferença está nos defeitos **entre** serviços. Nos internos, quase não há. Isso combina com a teoria: o motor mostra a ordem e o estado do fluxo, e não o que há dentro de cada passo.

::: limite Uma pessoa não é uma amostra
O estudo se apresenta como preliminar. Uma única pessoa depurou no motor, com mais de dois anos de experiência, sem conhecer os defeitos e com treino na ferramenta [@nadeem2022, p. 3]. O tempo original veio de outro estudo. A diferença mistura estilo, ferramenta e pessoa. Leia como indício de direção, nunca como "orquestração é 2,4 vezes mais rápida de depurar".
:::

## Quatro estudos medem coisas diferentes e discordam

Pouca gente comparou os dois estilos com método declarado. Os quatro trabalhos que lemos usam medidas distintas, e a ordem de preferência muda com a medida.

| Estudo | O que comparou | O que mediu | Quem saiu na frente |
|---|---|---|---|
| Rudrabhatla, 2018 | Sagas que falham no último serviço, de 2 a 8 serviços, 5 rodadas | Tempo de ida e volta | Coreografia; em um caso com muitos eventos, a orquestração levou cerca de 40 vezes mais |
| Tikir, 2024 | O mesmo sistema de pedidos em três versões, 10 rodadas | Vazão e resposta | Coreografia: 74,6 pedidos por segundo contra 53,6 |
| Haj Ali, 2021 | Seis cenários de comércio modelados em BPMN | Tamanho e complexidade do modelo | Coreografia: diâmetro 22 contra 49 no fluxo completo |
| Nadeem e Malik, 2022 | 22 defeitos em um sistema de referência | Horas até achar o defeito | Orquestração, nos defeitos entre serviços |

Os números estão em [@rudrabhatla2018, p. 21], [@tikir2024, p. 52-53], [@hajali2021, p. 59-60] e [@nadeem2022, p. 4]. Três leituras ajudam a não errar.

**A diferença de 40 vezes não é do estilo.** Pela descrição do primeiro estudo, o coordenador conversa por filas de um servidor de mensagens, e na coreografia o evento chama direto o método do próximo serviço. Havia uma só cópia de cada serviço [@rudrabhatla2018, p. 20-21]. No segundo, os dois estilos usam o mesmo servidor de mensagens, e a diferença cai para 39%. Boa parte do fator 40 parece vir da montagem. Esta comparação é da aula.

**A carga inverte parte do resultado.** O mesmo Rudrabhatla multiplicou a frequência de eventos por dez. O tempo de resposta cresceu 8,2 vezes na coreografia e 6,4 vezes na orquestração [@rudrabhatla2018, p. 21]. Quem parte mais rápido não é quem melhor aguenta.

**Modelo menor não é sistema mais compreensível.** Haj Ali conclui que a coreografia é mais fácil de modificar e entender, mas não testou isso com pessoas: apoiou-se em uma correlação publicada entre tamanho e compreensão de modelos [@hajali2021, p. 61-63]. Nadeem e Malik observaram uma pessoa depurando e viram o contrário. As duas conclusões cabem juntas. O desenho de cada parte fica menor na coreografia, e o comportamento do conjunto fica mais difícil de achar.

::: debate O que vale medir
**Rudrabhatla e Tikir** medem velocidade em milissegundos. Para a clínica, que espera horas pelo convênio, isso não decide nada. **Haj Ali** mede o desenho antes de existir operação. **Nadeem e Malik** medem o trabalho de quem conserta, com uma pessoa só. Nenhum mede atraso percebido por quem espera, que é o critério desta aula. A escolha continua sendo de julgamento, com indícios.
:::

# linhas

## Um coordenador que cai precisa lembrar sem repetir

A primeira passada diz que o coordenador grava o que espera, desde quando e até quando. Há dois modos de fazer isso. O primeiro é o da conta do `UPDATE`: uma linha por pedido, com o estado atual. O segundo guarda o **histórico** e reexecuta o código sobre ele. Motores como Durable Functions usam o segundo: gravam os eventos do fluxo e, ao retomar, rodam a função desde o começo, usando os resultados gravados em vez de refazer as tarefas concluídas [@burckhardt2021, p. 4].

O mecanismo cabe em poucas linhas. O programa cai depois do segundo passo e retoma com a mesma versão do código e, depois, com uma versão nova.

```python rodar
class Queda(Exception):
    pass


class Motor:
    def __init__(self):
        self.historico, self.mundo = [], []

    def rodar(self, fluxo, cai_apos=None):
        posicao = 0

        def fazer(atividade):
            nonlocal posicao
            if posicao < len(self.historico):
                if self.historico[posicao] != atividade:
                    raise RuntimeError(
                        f"o histórico diz {self.historico[posicao]}, o código pediu {atividade}"
                    )
            else:
                self.mundo.append(atividade)
                self.historico.append(atividade)
            posicao += 1
            if posicao == cai_apos:
                raise Queda

        fluxo(fazer)


def versao_1(fazer):
    for passo in ("reservar", "autorizar", "avisar"):
        fazer(passo)


def versao_2(fazer):
    for passo in ("reservar", "conferir cadastro", "autorizar", "avisar"):
        fazer(passo)


for nome, nova in (("mesma versão", versao_1), ("versão nova", versao_2)):
    motor = Motor()
    try:
        motor.rodar(versao_1, cai_apos=2)
    except Queda:
        pass
    try:
        motor.rodar(nova)
        print(nome, "-> terminou; no mundo:", motor.mundo)
    except RuntimeError as erro:
        print(nome, "-> parou:", erro)
```

Com a mesma versão, `reservar` e `autorizar` aparecem uma vez só no mundo, embora o código tenha passado por eles duas vezes. Com a versão nova, o motor recusa continuar. É a escolha segura: a alternativa seria entregar ao passo "conferir cadastro" a resposta de outra atividade.

O modelo esconde uma dificuldade. Aqui, agir no mundo e gravar no histórico são uma coisa só. De verdade há um instante entre os dois, o mesmo que [aula:saga] derruba em todos os pontos. Os autores de Durable Functions dizem com clareza que a garantia de processar exatamente uma vez não é possível em geral, porque refazer trabalho depois de uma queda pode repetir um efeito irreversível em um serviço externo [@burckhardt2021, p. 5].

A tese de Li, no MIT, chega a uma crítica mais dura. Os motores de execução durável garantem **pelo menos uma vez** e pedem duas coisas de quem programa: tarefas idempotentes e lógica determinística. Na leitura da tese, a abstração vaza, porque a segurança depende de promessas que o sistema não confere [@li2025, p. 19]. A proposta é subir o nível: passos atômicos que recebem mensagens, mudam o estado e enviam outras, sem exigir determinismo [@li2025, p. 15 e 18].

::: exemplo Três linhas que quebram a reexecução
Dentro do código do coordenador, evite: ler a hora atual, sortear um número e consultar um serviço direto. Na reexecução, as três podem responder outra coisa, e o caminho muda. A saída é transformar cada uma em atividade, para que o resultado entre no histórico. Os autores do motor dão esse mesmo conselho: encapsular o que não é determinístico em atividades [@burckhardt2021, p. 4].
:::

```svg alt="Duas fitas de histórico comparadas: no alto, o gravado com reservar e autorizar; embaixo, o que a versão nova pede, com conferir cadastro na segunda posição marcada em vermelho" legenda="Compare as fitas posição por posição. A primeira combina. Na segunda, o histórico tem uma atividade e o código novo pede outra. O motor para ali, porque qualquer resposta gravada estaria errada."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><g font-size="15" fill="#a9b7c6"><text x="14" y="28">gravado antes da queda</text><text x="14" y="132">pedido pela versão nova</text></g><g stroke-width="2"><rect x="14" y="40" width="112" height="48" rx="8" fill="#16273d" stroke="#6aaeff"/><rect x="138" y="40" width="120" height="48" rx="8" fill="#16273d" stroke="#6aaeff"/><rect x="14" y="144" width="112" height="48" rx="8" fill="#173a30" stroke="#34d399"/><rect x="138" y="144" width="120" height="48" rx="8" fill="#4a2327" stroke="#fb8b8b" stroke-dasharray="6 4"/><rect x="270" y="144" width="116" height="48" rx="8" fill="#17202c" stroke="#64748b"/></g><g font-size="16" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="70" y="70">reservar</text><text x="198" y="70">autorizar</text><text x="70" y="174">reservar</text><text x="198" y="165">conferir</text><text x="198" y="184">cadastro</text><text x="328" y="174">autorizar</text></g><text x="70" y="216" font-size="15" fill="#34d399" text-anchor="middle">combina</text><text x="198" y="216" font-size="15" fill="#fb8b8b" text-anchor="middle">não combina</text></svg>
```

## "Exatamente uma vez" vale dentro do motor e para na porta

Vendedores e artigos usam a mesma expressão para coisas diferentes. O trabalho sobre Netherite separa as camadas com cuidado.

**Dentro do motor.** Cada passo consome mensagens, muda o estado da instância e produz novas mensagens, tudo em uma gravação que se comporta como transação serializável. Se a gravação falha, nada aconteceu, e o motor tenta de novo. Por isso, para o estado interno, cada mensagem parece processada uma vez só [@netherite2022, p. 1595-1596].

**Na porta.** Uma chamada a um serviço externo pode sair mais de uma vez, porque o passo pode rodar de novo antes de ser gravado. Os autores chamam isso de propriedade inevitável de motores que permitem chamadas externas, e indicam as saídas conhecidas: conferir se o efeito já ocorreu ou mandar um identificador único [@netherite2022, p. 1596].

Uma versão anterior do mesmo trabalho evita a expressão e define uma garantia mais honesta: se um passo falha, são abortados também os que dependem dele, e o que foi abortado pode ter deixado rastro no mundo [@burckhardt2021, p. 2 e 6]. A outra base é a semântica formal do modelo. Um artigo de 2021 descreve um modelo ideal, sem falhas, e prova que a execução com queda e releitura do histórico equivale a ele [@burckhardtsem2021]. É essa prova que permite escrever o fluxo como se nada caísse.

**Isolamento é outra pergunta.** Durar não isola. O Durable Functions oferece seções críticas, que travam várias entidades em uma ordem global fixa para evitar impasse [@netherite2022, p. 1595]. É a mesma ordem total do exercício de qualificação de [aula:saga]. Ela só alcança dados guardados no próprio motor. Para o banco do convênio, você continua com sagas e contramedidas.

## O histórico cresce, e a versão nova pode mudar sem avisar

Reler do começo tem custo. Sem guardar nada em memória, o passo $k$ relê $k-1$ eventos, e um fluxo de $n$ eventos lê $n(n-1)/2$ no total. Recomeçar com um histórico novo a cada $c$ eventos troca a conta quadrática por uma que cresce com $n \cdot c/2$.

```python rodar
def relidos(eventos, recomeca_a_cada=None):
    total = historico = 0
    for _ in range(eventos):
        total += historico
        historico += 1
        if historico == recomeca_a_cada:
            historico = 0
    return total


for eventos in (10, 1_000, 20_000):
    print(
        eventos,
        "eventos:",
        relidos(eventos),
        "lidos sem recomeçar,",
        relidos(eventos, 500),
        "recomeçando a cada 500",
    )
```

O modelo é pessimista: motores mantêm fluxos ativos em memória e só releem depois de uma queda ou de uma pausa. Mesmo assim, há um teto. O Temporal avisa a partir de 10.240 eventos e **encerra** a execução que passa de 51.200 eventos ou 50 MB; a documentação recomenda continuar em uma execução nova [@temporallimites]. Um pedido que consulta o convênio a cada minuto passa de 10 mil eventos em poucos dias. Prefira esperar por uma mensagem ou por um alarme.

A documentação do Temporal também mostra um buraco na proteção do nosso experimento. Ao reler, o motor compara o **tipo** e o identificador de cada atividade, e não os argumentos nem o resultado [@temporaldef]. Se a versão nova chama a mesma atividade com outro valor, não há erro. O que já rodou mantém o resultado antigo, e o que falta usa o valor novo. É o terceiro modo de falha da parte seguinte: comportamento que muda sem avisar.

## Nem todo fluxo desenhado pode ser coreografado

Suponha o seguinte desenho global: a agenda avisa o convênio que reservou; **depois** o caixa cobra a paciente. Parece uma coreografia de dois passos. Ela não pode ser realizada. O caixa não participa da primeira troca e não tem como saber que ela ocorreu.

Lanese, Montesi e Zavattaro usam o mesmo formato de exemplo, com dois pares sem participante em comum, e chamam a coreografia de **não conectada**. O trabalho deles a conserta de modo automático, acrescentando comunicações ou reduzindo a concorrência [@lanese2013, p. 34-35].

::: teorema Quando a ordem de dois envios se mantém sozinha
Considere duas interações em sequência: $a$ envia a $b$, depois $c$ envia a $d$. Sem outras mensagens, sem relógio comum e sem limite de velocidade, a ordem dos dois envios é garantida se e somente se $c = a$ ou $c = b$.
:::

::: demonstracao
**Se** $c=a$, o mesmo participante faz os dois envios e segue a própria ordem. Se $c=b$, ele só envia depois de receber de $a$, e uma mensagem só é recebida depois de enviada.

**Somente se.** Suponha que $c$ não é $a$ nem $b$. Antes do seu envio, $c$ não recebe mensagem nenhuma. O que ele faz não depende do que $a$ fez. Tome a execução em que $a$ demora o quanto for preciso e $c$ segue no seu passo. Ela é possível, porque não há limite de velocidade. Nela, $c$ envia primeiro.
:::

```python rodar
from itertools import permutations


def ordens_de_envio(trocas):
    eventos = [(i, tipo) for i in range(len(trocas)) for tipo in ("envia", "recebe")]

    def dono(evento):
        i, tipo = evento
        return trocas[i][0] if tipo == "envia" else trocas[i][1]

    achadas = set()
    for ordem in permutations(eventos):
        quando = {evento: k for k, evento in enumerate(ordem)}
        entrega = all(quando[i, "envia"] < quando[i, "recebe"] for i in range(len(trocas)))
        local = all(
            quando[a] < quando[b]
            for a in eventos
            for b in eventos
            if a[0] < b[0] and dono(a) == dono(b)
        )
        if entrega and local:
            achadas.add(tuple(trocas[i][2] for i, tipo in ordem if tipo == "envia"))
    return sorted(achadas)


solta = [("agenda", "convênio", "reservou"), ("caixa", "paciente", "cobrou")]
ligada = [
    ("agenda", "convênio", "reservou"),
    ("convênio", "caixa", "autorizou"),
    ("caixa", "paciente", "cobrou"),
]
print("solta: ", ordens_de_envio(solta))
print("ligada:", ordens_de_envio(ligada))
```

O programa enumera tudo o que a rede permite. No desenho solto, cobrar antes de reservar é possível. A mensagem extra do convênio ao caixa elimina essa ordem. O teste cabe em uma revisão: para cada seta do desenho, pergunte **como o remetente ficou sabendo que era a vez dele**. Se a resposta for "pelo desenho", falta uma mensagem.

Na orquestração a pergunta não aparece, porque o coordenador participa de todas as trocas. É um ganho pouco citado do centro: por construção, a ordem é sempre conhecida por alguém.

## Quem escolhe precisa contar a todos que dependem da escolha

A condição anterior trata de sequência. O caso mais comum de coreografia quebrada é a **escolha**. O convênio autoriza ou nega. A agenda fica sabendo. O caixa, que deve cobrar em um caso e isentar no outro, não.

A teoria dos **tipos de sessão** organiza esse raciocínio. Um tipo global descreve o protocolo inteiro. A **projeção** calcula o que cada participante vê e faz. O protocolo é **implementável** quando os participantes, cada um só com a sua parte, produzem as trocas descritas e não travam [@listutz2023, p. 1-2]. O programa abaixo faz a verificação para dois ramos: tira de cada participante o que ele não vê e procura quem teria de agir de modo diferente sem ter recebido informação para isso.

```python rodar
def visao(papel, ramo):
    return [troca for troca in ramo if papel in troca[:2]]


def quem_decide(a, b):
    x, y = next((x, y) for x, y in zip(a, b) if x != y)
    return x[0] if x[0] == y[0] else "dois remetentes"


def sem_informacao(a, b):
    perdidos = []
    for papel in sorted({p for troca in a + b for p in troca[:2]}):
        va, vb = visao(papel, a), visao(papel, b)
        while va and vb and va[0] == vb[0]:
            va, vb = va[1:], vb[1:]
        proximos = [v[0] if v else None for v in (va, vb)]
        envia = any(p and p[0] == papel for p in proximos)
        if envia and proximos[0] != proximos[1] and papel != quem_decide(a, b):
            perdidos.append(papel)
    return perdidos


sim, nao = ("convênio", "agenda", "sim"), ("convênio", "agenda", "não")
cobrar, isentar = ("caixa", "paciente", "cobrança"), ("caixa", "paciente", "isenção")
casos = {
    "caixa sem aviso": ([sim, cobrar], [nao, isentar]),
    "caixa avisado": (
        [sim, ("agenda", "caixa", "cobre"), cobrar],
        [nao, ("agenda", "caixa", "libere"), isentar],
    ),
    "com prazo": (
        [sim, ("agenda", "paciente", "marcado")],
        [("agenda", "convênio", "desisti"), ("agenda", "paciente", "sem vaga")],
    ),
}
for nome, (a, b) in casos.items():
    print(f"{nome}: decide {quem_decide(a, b)}; sem informação: {sem_informacao(a, b)}")
```

No primeiro caso, o caixa teria de adivinhar. No segundo, uma mensagem resolve. O terceiro é o mais instrutivo. Quando existe prazo, **dois** participantes podem abrir ramos diferentes: o convênio responde ou a agenda desiste. Cada um pode agir sem saber do outro, que é a corrida da próxima seção.

A teoria dá nome a essa fronteira. Na escolha **dirigida pelo remetente**, em cada ponto um único participante decide o ramo. Os resultados mais fortes valem sob essa condição, e sem ela a implementabilidade é indecidível em geral [@liwies2026, p. 5]. A consequência a seguir é inferência da aula: todo fluxo com prazo sai, no papel, do terreno em que a verificação automática é completa. Trazer o prazo de volta exige que um só participante transforme "chegou" e "venceu" em uma decisão, e esse é o trabalho do coordenador.

## Um só lugar decide a corrida entre cancelar e enviar

A primeira passada resolve a corrida com um `UPDATE` condicional. Vale ver por que qualquer solução correta tem esse formato. Cancelar e enviar são incompatíveis: só um pode ser aceito. Se duas cópias do coordenador pudessem aceitar comandos sem consultar um lugar comum, cada uma veria "em análise" e aceitaria o seu. É o mesmo argumento de indistinguibilidade: para cada cópia, o mundo em que a outra não recebeu nada é igual ao mundo em que recebeu e ainda não contou.

Logo, a decisão passa por **um ponto que ordena os comandos daquele pedido**. Pode ser uma linha no banco, uma partição de fila com a chave do pedido ou um acordo por maioria. A orquestração já tem esse ponto. Na coreografia, ele precisa ser escolhido: algum serviço será o dono do estado "enviado ou cancelado". Escolher o dono de cada decisão exclusiva é a parte do projeto coreografado que mais se esquece.

O prazo entra na mesma corrida. "Venceu" é um comando como os outros, enviado pelo relógio. Ele disputa com a resposta do convênio que chega no último segundo. A tabela completa evita surpresa:

| Estado | Chega "autorizado" | Chega "venceu" | Chega "cancelar" |
|---|---|---|---|
| Esperando | Vai para autorizado | Vai para compensando | Vai para compensando |
| Autorizado | Ignora, é repetição | Ignora, chegou tarde | Vai para compensando |
| Compensando | Registra e pede ao convênio que desfaça | Ignora | Ignora, é repetição |
| Cancelado | Registra e pede ao convênio que desfaça | Ignora | Ignora, é repetição |

A terceira linha é a que costuma faltar. O convênio autorizou depois que você desistiu. Do lado dele, há uma autorização aberta. Ignorar a mensagem deixa um compromisso preso, o mesmo problema da volta que chega antes da ida.

A linguagem WS-BPEL já trazia o relógio como ramo do fluxo: uma escolha entre a chegada de uma mensagem e um alarme, com exemplo de prazo de 3 dias e 10 horas [@wsbpel2007]. A LRA dá prazo à ação inteira e avisa que o cancelamento pode ocorrer enquanto o método ainda roda, e que o código precisa aguentar isso [@lra2023].

## Uma tabela de pesos decide menos do que parece

Megargel e coautores propõem escolher com uma pontuação ponderada. São seis fatores: distribuição em rede de longa distância, tempo de resposta previsível, acoplamento, reuso, complexidade e visibilidade. Cada estilo recebe uma nota de 1 a 5 por fator, cada fator recebe uma prioridade de 1 a 5, e os produtos se somam. Se os totais ficam a até 10 pontos um do outro, a sugestão é o híbrido [@megargel2021, p. 5-6 do PDF]. Eles aplicam o método a três casos conhecidos e avisam que isso é demonstração, e que a avaliação com a indústria fica para depois [@megargel2021, p. 6 do PDF].

O método tem um mérito: obriga a escrever o que importa. Tem também uma armadilha, que dá para medir. Use quatro critérios e notas inventadas, incluindo o prazo, que não está na lista deles:

```python rodar
from collections import Counter
from itertools import product

criterios = ["acoplamento", "conversa", "visibilidade", "prazo"]
notas = {"orquestrar": (2, 2, 5, 5), "coreografar": (5, 4, 2, 1)}


def vence(pesos):
    pontos = {nome: sum(p * n for p, n in zip(pesos, linha)) for nome, linha in notas.items()}
    if pontos["orquestrar"] == pontos["coreografar"]:
        return "empate"
    return max(pontos, key=pontos.get)


todos = list(product(range(1, 6), repeat=len(criterios)))
print("pesos da equipe (3, 2, 4, 4):", vence((3, 2, 4, 4)))
for nome, vezes in Counter(vence(p) for p in todos).most_common():
    print(f"{nome}: {vezes} de {len(todos)} combinações de pesos")
```

A equipe discute pesos por uma hora, e a orquestração já ganhava em 453 das 625 combinações possíveis. Quem decidiu foi a tabela de **notas**, preenchida em cinco minutos. Antes de discutir pesos, conte em quantas combinações cada opção vence. Se uma ganha em quase todas, a discussão deve ser sobre as notas.

Outra saída é não somar. Prazo com dono é uma **exigência**, não um ponto: se ninguém pode responder pelo atraso, a opção está fora, por melhor que seja nos outros critérios.

## Quem fica com o coordenador fica sabendo de todos
A conta de pesos esconde outra pergunta, que costuma travar a reunião sem ser dita. Um coordenador registra onde cada pedido parou. Logo, a área que cuida dele passa a ver o atraso das outras. A cena é composta e fictícia, com números inventados.

Um provedor de internet por fibra instala 1.900 casas por mês e promete sete dias. Em 209 casos, o prazo estoura. O pedido passa por três áreas: Comercial vende e agenda, Campo puxa o cabo, Rede ativa a porta. Aurora, a arquiteta, recomenda um coordenador, com os argumentos desta aula. Ninguém discorda da técnica. A discussão começa em "e onde ele fica?".

| Onde mora o coordenador | Argumento a favor | O que as outras áreas ouvem |
|---|---|---|
| No Comercial | é quem fala com o cliente | "vão cobrar o nosso atraso e esconder o deles" |
| No Campo | é onde o pedido passa mais tempo | "vão mudar a regra para caber na agenda deles" |
| Em um grupo comum, com uma pessoa de cada área | nenhuma área é juíza da outra | "mais uma reunião, e ninguém manda" |
| Em lugar nenhum: eventos e um vigia | cada área segue autônoma | "de novo, ninguém responde ao cliente" |

### O que cada pessoa sabe e não diz
Perpétua, do Comercial, quer o coordenador porque é a equipe dela que ouve "já faz doze dias". Edson, do Campo, defende a coreografia. Fala de acoplamento e de ponto único de falha, e os argumentos são corretos. Ele também tem 60 técnicos na rua e lembra do ano em que um painel de rotas virou lista de punição. Mei, da Rede, não se manifesta. Ela sabe que faltam portas em três bairros, e que ninguém pediu esse número.

A objeção de Edson é técnica **e** é medo de vigilância. As duas partes merecem resposta. Responder só à primeira dá uma vitória no quadro branco e um coordenador alimentado com horários inventados.

### O receio dele tem apoio em pesquisa
Daniel Ravid e colegas reuniram 94 amostras sobre monitoramento eletrônico do trabalho, com 23.461 pessoas. Não encontraram evidência de que ele melhore o desempenho, e encontraram mais estresse [@ravid2022, p. 2 e 28-29 do manuscrito]. As atitudes foram melhores quando o monitoramento era transparente e quando a pessoa tinha algum controle sobre ele [@ravid2022, p. 31-33 do manuscrito].

O estudo trata de vigiar **quem trabalha**. Um coordenador de saga acompanha **pedidos**, e os autores não falam dele. A separação, porém, depende de escolhas de projeto: se cada evento leva o nome do técnico e a hora, o registro de pedidos vira registro de pessoas sem que nenhuma linha de código mude. E o próprio resumo serve de aviso a quem promete ganho: "vamos medir e todos vão correr mais" não tem esse apoio.

### A decisão, e quem paga por ela
Aurora recomenda o grupo comum, com três condições escritas antes de ligar:

1. O registro guarda a **etapa** e a hora, e não o nome de quem executou.
2. A etapa conta o tempo de espera de cada área, inclusive o que ela espera das outras.
3. Usar o registro para avaliar alguém exige a concordância das três áreas.

O custo aparece logo. Mudar uma regra passa a pedir três assinaturas, e a primeira mudança leva 16 dias. Cada área cede uma pessoa boa. Perpétua esperava responder ao cliente em uma semana e vai esperar um mês. E a condição 3 tem um lado ruim: se um técnico não aparece, o coordenador não dirá quem foi. O Campo assume essa conversa, por outros meios.

::: exercicio Responda em voz alta, em dois minutos
Na reunião, Edson pergunta: "isso é para vigiar o meu pessoal?". Grave a sua resposta e ouça uma vez antes de corrigir.
:::
::: solucao
Uma versão: "A pergunta é justa, porque o mesmo registro poderia servir para isso. O que proponho guarda a etapa e a hora do pedido, e não o nome do técnico. Ele vai mostrar quando um pedido espera pelo Campo. Vai mostrar também quando o Campo espera pelo Comercial ou pela Rede, e isso hoje não aparece em lugar nenhum. Não posso prometer que ninguém vai querer usar de outro jeito daqui a dois anos. Por isso a regra de uso fica escrita, e mudar a regra pede a sua assinatura. O que mais precisaria estar nela para você confiar?"

**Correção, de 0 a 5.** Aceita que a pergunta tem fundamento, sem ironia (1). Diz o que será visto **do Campo**, em vez de prometer que nada será (2). Nomeia o risco que continua e o que o limita (1). Termina com uma pergunta que pode mudar o desenho (1). Perde ponto "quem não deve não teme" e toda variação dessa frase.
:::

### O que a primeira contagem mostrou
Depois de um mês, os 209 atrasos têm endereço. Em 96, o pedido esperava o cliente confirmar a data, etapa do Comercial. Em 71, esperava um técnico. Em 42, esperava uma porta de rede. Cada diretor, antes, jurava que o problema era da área vizinha. Quem mais defendia o coordenador ficou com a maior fatia.

**Um degrau acima.** Uma principal percebe que "orquestrar ou coreografar" era, em parte, "quem vai poder me cobrar", e põe a regra de uso na mesma folha do desenho. Uma diretora vê o que plantou anos antes: o painel de rotas que virou punição não afetou só aquele ano. Ele ensinou o Campo a combater, com bons argumentos técnicos, qualquer coisa que mostrasse onde o pedido parou.

# quebre

## O silêncio precisa de um vigia, e o vigia conhece o fluxo

A dissertação de Phocco Diaz, na USP, enfrenta o problema de vigiar sem centro. Ela propõe monitorar coreografias sem interferir nelas, com contratos probabilísticos de nível de serviço, e detecta violação comparando distribuições com o teste de Kolmogorov-Smirnov de um lado [@phocco2013, p. 4 e 78 do PDF]. A escolha é instrutiva. Em vez de perguntar "este pedido atrasou?", ela pergunta "os tempos deste serviço ainda parecem os combinados?".

As duas perguntas servem a pessoas diferentes. A segunda atende quem opera o serviço e percebe a degradação antes do desastre. A primeira atende a paciente no telefone, e estatística nenhuma responde a ela. O autor avisa que os testes foram feitos em um simulador e que não comparou com outras propostas [@phocco2013, p. 78-79 do PDF].

Repare também no que o vigia do seu desafio precisou saber: quais são os eventos, qual é o final e quanto tempo é demais. Isso é o fluxo. Quem mantém uma coreografia vigiada mantém o conhecimento central, com uma diferença: ele fica **fora** do caminho e pode desatualizar sem que nada pare. Um evento novo que o vigia não conhece vira pedido "parado" que está andando.

## Um rastro técnico não é o estado do pedido

"Temos rastreamento distribuído, então sabemos onde está cada pedido." A frase mistura duas ferramentas. Um rastro segue uma **requisição** por dentro dos serviços, com um identificador que viaja junto. A recomendação Trace Context, do W3C, padroniza esse identificador em cabeçalhos HTTP [@tracecontext2021]. O estado do pedido é outra coisa, por três razões.

**O pedido dorme.** Um exame que espera seis horas gera vários rastros curtos, um por mensagem processada. Se ninguém gravou o número do exame em cada um, juntá-los vira investigação.

**O rastro é amostra.** O artigo de Dapper, sistema interno do Google, mediu que rastrear toda requisição de busca aumentava a latência média em 16,3%, e relata amostragem de até 1 em 1.024 em serviços de muito volume [@dapper2010, p. 7]. Para achar um gargalo, isso serve. Para achar **o** exame parado, a chance de ele estar na amostra é de cerca de 0,1%.

**O lote confunde a culpa.** O mesmo artigo avisa que, quando várias requisições rastreadas são processadas juntas, só uma aparece como responsável pelo trabalho [@dapper2010, p. 12-13]. Fluxos por mensagens processam lotes o tempo todo.

A dificuldade é comum. Em uma pesquisa com 106 profissionais, 45,3% apontaram o rastreamento distribuído como desafio ao monitorar microsserviços [@waseem2021, p. 33]. A saída é registrar **eventos de negócio**, todos, com o número do pedido, a hora e o passo, em um lugar próprio. O rastro técnico aponta para eles, e não os substitui.

## O processo real pode ser descoberto nos registros

Com eventos de negócio guardados, dá para inverter a pergunta. Em vez de perguntar se o sistema segue o desenho, pergunte **que desenho o sistema segue**. A área se chama mineração de processos. Ela parte de registros com três campos, caso, atividade e hora, e produz modelos ou compara o ocorrido com o previsto [@weisenseel2025, p. 2]. O ponto de partida mais usado é contar quem vem logo depois de quem.

```python rodar
from collections import Counter

eventos = [
    ("p1", 1, "pedido"),
    ("p1", 2, "reserva"),
    ("p1", 5, "autorização"),
    ("p1", 6, "aviso"),
    ("p2", 1, "pedido"),
    ("p2", 3, "reserva"),
    ("p2", 9, "autorização"),
    ("p2", 10, "aviso"),
    ("p3", 2, "pedido"),
    ("p3", 4, "reserva"),
    ("p3", 5, "aviso"),
    ("p3", 8, "autorização"),
    ("p4", 3, "pedido"),
    ("p4", 4, "reserva"),
]
casos = {}
for caso, _, atividade in sorted(eventos, key=lambda e: (e[1], e[0])):
    casos.setdefault(caso, []).append(atividade)

segue = Counter((a, b) for passos in casos.values() for a, b in zip(passos, passos[1:]))
for (antes, depois), vezes in segue.most_common():
    print(f"{antes} -> {depois}: {vezes}")
print("último passo de cada caso:", dict(Counter(p[-1] for p in casos.values())))
```

O desenho oficial tem três setas. O registro mostra cinco. Em um caso, a paciente foi avisada **antes** da autorização, e ninguém tinha percebido. Outro parou na reserva. Repare no que o método não diz: se `p4` está atrasado ou começou há um minuto. Isso continua exigindo um prazo.

```svg alt="Grafo com quatro caixas em coluna: pedido, reserva, autorização e aviso. Setas azuis descem com 4, 2 e 2 casos; duas setas rosa tracejadas à direita ligam reserva a aviso e aviso a autorização com 1 caso cada" legenda="O processo que o registro revela. Setas azuis estão no desenho oficial, com o número de casos. As rosas tracejadas não estão: um caso foi avisado antes de ser autorizado."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><g fill="#16273d" stroke="#6aaeff" stroke-width="2"><rect x="40" y="14" width="150" height="46" rx="9"/><rect x="40" y="96" width="150" height="46" rx="9"/><rect x="40" y="178" width="150" height="46" rx="9"/><rect x="40" y="260" width="150" height="46" rx="9"/></g><g font-size="16" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="115" y="43">pedido</text><text x="115" y="125">reserva</text><text x="115" y="207">autorização</text><text x="115" y="289">aviso</text></g><g stroke="#6aaeff" stroke-width="2.5"><path d="M115 60V90"/><path d="M115 142V172"/><path d="M115 224V254"/></g><g fill="#6aaeff"><path d="M115 95l-6 -10h12z"/><path d="M115 177l-6 -10h12z"/><path d="M115 259l-6 -10h12z"/></g><g font-size="16" font-weight="700" fill="#6aaeff"><text x="126" y="82">4</text><text x="126" y="164">2</text><text x="126" y="246">2</text></g><g fill="none" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="6 4"><path d="M190 112H330V292H198"/><path d="M190 272H250V206H198"/></g><g fill="#f472b6"><path d="M191 292l11 -6v12z"/><path d="M191 206l11 -6v12z"/></g><g font-size="16" font-weight="700" fill="#f472b6"><text x="340" y="208">1</text><text x="260" y="246">1</text></g></svg>
```

**Sem um número comum, o método não começa.** Na coreografia, a agenda conhece o exame pelo próprio código, e o convênio usa outro. Hernandez-Resendiz, Tello-Leal e Sepúlveda, do México e do Chile, atacam o caso entre organizações. Juntam os registros de cada participante a partir das mensagens trocadas e descobrem a coreografia. Em quatro registros reais e dois artificiais, a precisão média das relações foi de 0,86 e a cobertura, de 0,89 [@hernandez2024, p. 1]. Em miúdos: perto de uma relação em sete, entre as encontradas, estava errada. Para entender um processo, é um ótimo começo. Para decidir sobre um pedido, não serve. Combinar um identificador antes custa muito menos.

Weisenseel e coautores avisam que os pressupostos clássicos da área, um registro central, com eventos ordenados e agrupados por caso, deixam de valer quando os dados nascem espalhados e chegam em fluxo contínuo [@weisenseel2025, p. 1-3]. O foco deles são sensores. A dificuldade de ordenar e agrupar é a mesma das coreografias.

## O caso da clínica já foi defendido com a conclusão contrária

A dissertação de Besson, também na USP, usa uma clínica como exemplo de motivação e conclui o oposto desta aula. Com muitas chamadas em paralelo e muitos participantes, o orquestrador pode virar gargalo, e a coreografia seria mais adequada [@besson2012, p. 17 do PDF].

::: debate Clínica orquestrada ou coreografada
**Besson** olha o atendimento presencial: pacientes, atendentes, enfermagem e médicos no mesmo lugar, muitas interações curtas. Se um aviso se perde, alguém vê a pessoa na sala de espera. A visibilidade vem do mundo físico. **Esta aula** olha a marcação a distância, com convênio de fora, horas de espera e um prazo prometido. Ninguém vê o pedido parado.

O argumento do gargalo se confere com conta. Se cada decisão do coordenador ocupa 5 ms de um banco que trata uma por vez, o teto é de 200 decisões por segundo. Uma rede com 3.000 pedidos por dia e 8 decisões por pedido usa 24.000 por dia, menos de uma por segundo na média. Aqui, o gargalo não aparece. Em outra escala, pode aparecer, e a saída comum é dividir os pedidos por chave antes de abandonar o centro.

O mesmo autor reconhece que a orquestração é mais simples de implementar e gerenciar, e que o desenvolvimento de coreografias, com os testes incluídos, ainda não estava consolidado [@besson2012, p. 5 e 17 do PDF].
:::

Os testes de Štefanko e coautores vão na mesma direção da conta: com 10 mil pedidos, a coordenação da LRA somou 22 segundos a uma execução de quase 9 minutos [@stefanko2019, p. 490]. Ao mesmo tempo, os autores registram que o coordenador era um ponto único de falha naquela versão [@stefanko2019, p. 488]. São dois problemas diferentes. O primeiro é de **vazão**, e raramente é do coordenador. O segundo é de **disponibilidade**, e se resolve com mais de uma cópia lendo o mesmo registro durável.

## Mudar o fluxo com pedidos no meio do caminho

O experimento da versão nova parou com uma mensagem clara. Em produção, há três modos de dar errado, descritos em um trabalho de 2026 ainda sem revisão por pares [@maraschi2026, p. 2]:

- **O caminho diverge.** O código novo pede um passo que o histórico não tem. O pior caso é o motor não perceber e usar o resultado de outro passo.
- **O dado gravado não serve mais.** Um campo que o código novo usa não existia quando o passo rodou.
- **O comportamento muda sem erro.** A reexecução funciona e o resto do pedido segue uma regra que nenhuma das duas versões pretendia.

As saídas usuais são manter a versão antiga até os pedidos dela terminarem, ou marcar no código a partir de qual pedido vale o caminho novo. A primeira cobra caro quando o fluxo dura semanas, que é o argumento dos autores para estimar o risco de cada pedido em vez de tratar todos como perigosos [@maraschi2026, p. 1].

A coreografia não escapa disso. Lá, o fluxo antigo está nas mensagens já publicadas, e cada serviço muda na sua data. Só não há um motor que acuse a diferença. O erro alto da orquestração vira um comportamento estranho e distribuído.

## Um teorema que caiu depois de cinco anos

Em 2012, Basu, Bultan e Ouederni publicaram um teste automático para saber se uma coreografia pode ser realizada por participantes que trocam mensagens assíncronas. O argumento reduzia um problema com filas sem limite a uma comparação curta: se o comportamento com filas de tamanho um é igual ao comportamento síncrono, então seria igual para qualquer tamanho [@basu2012, p. 6-7].

Finkel e Lozes mostraram que essa redução é falsa, com contraexemplos de três participantes. A versão completa saiu em 2023, e a primeira apresentação foi em 2017. Para canais separados por par de participantes, eles provam que decidir a propriedade é **impossível em geral**. Ela volta a ser decidível em casos restritos, como a comunicação em anel [@finkel2023, p. 1-2]. Quando todas as mensagens chegam a uma caixa única por participante, a prova antiga de que se pode decidir a realizabilidade perde o apoio, e em 2023 os autores diziam não conhecer solução [@finkel2023, p. 24-25].

**A pergunta teve boas respostas depois.** O caminho foi mudar a definição e restringir a escolha. Stutz provou, em 2023, que a implementabilidade com filas por par é decidível quando a escolha é dirigida pelo remetente, e que uma generalização dela é indecidível [@stutz2023, p. 1]. No mesmo ano, Li e coautores apresentaram a primeira projeção correta, completa e eficiente para esses protocolos: se existe implementação, ela a encontra; se não existe, mostra um contraexemplo [@listutz2023, p. 1-2]. Um trabalho seguinte fixou o custo do problema para protocolos finitos, que é co-NP-completo [@listutz2024, p. 1].

Em fevereiro de 2026, Li e Wies trataram a rede como parâmetro. Para protocolos finitos com escolha dirigida pelo remetente, o problema é co-NP-completo em cinco tipos de rede, entre eles a caixa de entrada única por participante [@liwies2026, p. 1-2]. Isso responde à pergunta prática que Finkel e Lozes deixaram em 2023, com outra definição de realizabilidade: aqui se exige que ninguém trave e que o protocolo seja seguido. O texto ainda é uma versão preliminar.

Para o seu projeto, ficam duas lições. A primeira é sobre método: "testei com fila pequena e funcionou" não garante o comportamento com fila grande. A intuição enganou especialistas e passou por revisão. A segunda é sobre desenho: em vez de desenhar livremente e conferir depois, restrinja o desenho a formas que funcionam por construção. A tese de Montesi segue esse caminho, com participantes gerados a partir da descrição global e a prova de que não travam esperando uns pelos outros [@montesi2013, p. 21-22 do PDF].

::: limite O que a prova formal não cobre
A garantia de não travar fala da ordem das mensagens, e não de participantes que caem ou de mensagens perdidas. Esta leitura é da aula. Peters, Nestmann e Wagner notam que os tipos de sessão tradicionais não cobrem falhas, e os estendem com perda de mensagens, quedas e a possibilidade de **suspeitar** de um participante [@peters2023, p. 1-2]. Até ali, suspeitar é uma hipótese dada ao modelo, e não algo que ele calcula. Uma coreografia correta por construção ainda para em silêncio se o convênio sair do ar. A teoria da ordem e a prática do prazo se completam, e nenhuma substitui a outra.
:::

# agora

## Exercícios do básico à qualificação

::: exercicio Separe as três perguntas
Uma cooperativa de entregas tem um painel que escuta todos os eventos e mostra onde está cada pacote. Os serviços reagem uns aos outros. O painel não envia comandos. Quem decide? Quem conhece o estado? É orquestração?

::: solucao
Cada serviço decide o próprio passo. O painel conhece o estado. Não é orquestração, porque ele não determina o próximo comando. É uma coreografia com acompanhamento. Se amanhã o painel ganhar um botão que reenvia pedidos parados, ele passa a decidir em caso de atraso, e o sistema vira um híbrido: coreografia no caminho feliz, coordenação na exceção. Esse é um bom desenho, desde que o time saiba que o painel agora é crítico.
:::
:::

::: exercicio Calcule um prazo
Um parceiro responde em 4 minutos em média, com tempo exponencial. Perde 1% das mensagens. Um alarme falso custa 2, e cada minuto de demora em perceber uma perda custa 1. Ache o prazo ótimo e a fração de respostas boas que viram alarme.

::: solucao
$d^* = 4 \ln\frac{2 \cdot 0{,}99}{1 \cdot 0{,}01 \cdot 4} = 4 \ln 49{,}5 \approx 15{,}6$ minutos. A fração é $e^{-15{,}6/4} = 1/49{,}5 \approx 2{,}0\%$.

Repare: a fração de alarmes falsos no ótimo é $\frac{bpm}{a(1-p)}$ e não depende da forma do logaritmo. Se o alarme falso ficar dez vezes mais caro, a fração cai dez vezes e o prazo cresce só $4\ln 10 \approx 9{,}2$ minutos.
:::
:::

::: exercicio Ache a mensagem que falta
O desenho diz: o estoque avisa a loja que separou o item; depois a transportadora agenda a coleta com o motorista. A transportadora só escuta o tópico "pagamentos aprovados". Que execução dá errado, e qual é o menor conserto?

::: solucao
A transportadora não é o estoque nem a loja, e a separação não chega a ela. O pagamento é aprovado, ela agenda, o motorista chega e o item ainda não foi separado. O menor conserto é uma mensagem: a transportadora passa a escutar também "item separado" e só agenda com os dois eventos. Agora ela precisa **guardar** o primeiro que chegar, em qualquer ordem, e definir quanto espera pelo segundo. A mensagem trouxe um estado, e o estado trouxe um prazo.
:::
:::

::: exercicio Preveja a reexecução
Um coordenador com histórico faz: `se hora() < 18: fazer("ligar") senão: fazer("escrever")`, e depois `fazer("registrar")`. Ele cai às 17h59, depois de ligar, e volta às 18h01. O que acontece com o motor desta aula? E com um motor que não confere o nome da atividade?

::: solucao
Na volta, a hora manda para `fazer("escrever")`, e o histórico diz `ligar`. O motor da aula para com erro. Um motor que não confere devolveria o resultado de "ligar" como se fosse o de "escrever" e seguiria em frente. A pessoa teria recebido a ligação, e o registro diria que foi uma mensagem escrita. O conserto é tornar a leitura da hora uma atividade gravada: na volta, ela responde 17h58 e o caminho é o mesmo.
:::
:::

::: exercicio Trocar o centro sem parar
Você herda uma coreografia de cinco serviços e quer um coordenador, sem parar o sistema. Proponha etapas em que cada uma já entrega valor e pode ser desfeita.

::: solucao
Primeiro, um vigia que só escuta: ele guarda o último evento e o prazo de cada pedido, como no desafio. Já responde "onde está?" e pode ser desligado sem efeito. Segundo, o vigia passa a tratar **só o atraso**, reenviando ou chamando uma pessoa. Terceiro, um serviço por vez troca "reajo ao evento do anterior" por "obedeço ao comando do coordenador", mantendo a publicação do evento para quem só quer saber. A cada troca, uma marca por pedido diz qual regra vale, e os pedidos antigos terminam na regra antiga. Pare quando o prazo e a visibilidade estiverem resolvidos. Talvez a segunda etapa já seja suficiente, e as outras não se paguem.
:::
:::

::: exercicio Nível de qualificação: prazo, corrida e dono da decisão
Um coordenador com duas cópias lê e grava em um registro que aceita gravação condicional por versão. O prazo de cada pedido é verificado pelas duas cópias. Respostas do convênio chegam a qualquer uma delas.

(a) Prove que, se toda transição é uma gravação condicional sobre a versão lida, no máximo uma entre "autorizado" e "venceu" é aceita a partir de "esperando". (b) Mostre que isso não impede que a compensação seja **enviada** duas vezes. (c) Dê uma condição que garanta efeito único da compensação e diga onde ela mora.

::: solucao
(a) As duas transições partem do estado "esperando" com a versão $v$. A gravação condicional só é aceita se a versão atual é $v$, e a muda para $v+1$. O registro trata as gravações de um mesmo pedido uma de cada vez. A primeira aceita muda a versão. Qualquer outra baseada em $v$ encontra versão maior e é recusada. Logo, no máximo uma é aceita. Quem é recusado relê e encontra um estado que já não é "esperando".

(b) A cópia 1 grava "compensando" e cai antes de enviar a ordem, ou logo depois de enviar e antes de anotar o envio. A cópia 2 lê "compensando" sem marca de envio e precisa enviar, porque não sabe em qual dos dois casos está. No segundo caso, a ordem sai duas vezes. Gravar a marca antes de enviar troca o problema: uma queda entre os dois faz a ordem não sair nunca.

(c) A ordem leva uma chave única por pedido e passo, e o **participante** guarda essa chave na mesma transação do efeito. A condição mora em quem executa, e não no coordenador, porque só ali o efeito e o registro dele podem ser um só passo. O registro do coordenador decide **o que** fazer. A chave no participante garante que se faça uma vez.
:::
:::

## Um roteiro de pesquisa que cabe em um semestre

**Pergunta.** Quanto do benefício da orquestração na depuração vem do centro e quanto vem de **ver** o fluxo?

**Por que importa.** O estudo de Nadeem e Malik compara um sistema com motor e outro sem. A diferença pode vir da ferramenta de visualização, que uma coreografia também poderia ter.

**Método.** Três versões do mesmo sistema: coreografia, coreografia com vigia e linha do tempo por pedido, e orquestração. Injete os mesmos defeitos de interação. Cada participante depura defeitos diferentes em versões diferentes, com a ordem sorteada, para que ninguém veja o mesmo defeito duas vezes.

**Medida.** Tempo até localizar a causa e proporção de diagnósticos corretos. Registre à parte o tempo que cada versão levou para ser construída.

**Ameaças à validade.** Estudantes não são profissionais. Defeitos injetados são mais limpos que os reais. A pessoa que construiu as versões pode ter caprichado mais em uma. Publique o código e os defeitos antes de recrutar.

**O que concluiria.** Se a segunda versão se aproximar da terceira, o conselho muda: antes de introduzir um centro, invista em visibilidade.

# lembrar

## O debate atual mudou de "qual estilo" para "quem garante"

Três posições convivem hoje.

::: debate Motor, linguagem ou plataforma
**Nadeem e Malik** apostam no motor de fluxos e comparam o momento ao da chegada dos bancos relacionais, que tiraram a gestão de dados do código de cada programa [@nadeem2022, p. 4]. É um artigo de posição, e os autores agradecem o apoio técnico recebido no motor que avaliaram [@nadeem2022, p. 5]. Isso não invalida o trabalho, mas entra na leitura. **Li** aceita o diagnóstico e recusa a forma: o motor transfere para as pessoas a obrigação do determinismo e da idempotência [@li2025, p. 19]. **Montesi** e a linha das coreografias globais querem as garantias na linguagem, sem centro na execução [@montesi2013, p. 21 do PDF].

Cada uma tem razão em um terreno. O motor serve quando os participantes são heterogêneos e o fluxo dura dias. A proposta de Li pede que as peças rodem em um ambiente que cumpra o modelo da tese. A linguagem global pede que todos os participantes sejam gerados da mesma fonte, o que é difícil com um convênio de fora. Esta avaliação é da aula.
:::

## Problemas em aberto, e como atacar cada um

::: aberto Verificar protocolos em que o prazo compete com a resposta
**Pergunta.** Que protocolos com escolha entre dois remetentes, como "responde ou vence", ainda admitem verificação automática? Sem a escolha dirigida pelo remetente, o caso geral é indecidível [@liwies2026, p. 5]. Di Giusto, Lozes e Urso tiram a restrição e decidem a realizabilidade quando o protocolo vem com o seu complemento, a descrição do que é proibido [@digiusto2025, p. 1].
**Método.** Reunir protocolos reais com prazo, descrever o permitido e o proibido e medir em quantos se consegue obter o complemento.
**Dado.** Regras de negócio com prazo, escritas por quem as opera.
**Ameaça.** Escolher só os protocolos que cabem na teoria.
**O que mudaria a conclusão.** Uma classe decidível que incluísse o padrão "espere a resposta até o prazo" sem exigir um decisor único.
:::

::: aberto Atualizar fluxos longos sem prender versões
**Pergunta.** Dá para saber, antes de publicar, quais pedidos abertos podem seguir na versão nova? Maraschi e Collina propõem um modelo de risco que usa a diferença entre versões e os históricos já gravados [@maraschi2026, p. 1].
**Método.** Aplique o modelo a mudanças passadas de um sistema, das quais se conhece o desfecho, e compare a previsão com o ocorrido.
**Dado.** Históricos e versões antigas do código, guardados juntos. Poucos times os têm.
**Ameaça.** Mudanças que deram muito errado foram desfeitas depressa e deixam pouco registro.
**O que mudaria a conclusão.** Um estudo independente com falhas reais. Os autores assinam por uma empresa, a Platformatic, e não por uma universidade, e o texto ainda não passou por revisão.
:::

::: aberto Descobrir processos com registros espalhados e contínuos
**Pergunta.** Dá para descobrir e vigiar o fluxo sem juntar todos os registros em um só lugar? Weisenseel e coautores propõem uma agenda para isso, com infraestrutura, dados e pessoas tratados em conjunto [@weisenseel2025, p. 1].
**Método.** Injetar desvios conhecidos em uma coreografia e medir quantos cada abordagem encontra, e em quanto tempo.
**Dado.** Eventos de negócio de vários serviços, com relógios que divergem, tema de [aula:relogio].
**Ameaça.** Registros artificiais são limpos demais.
**O que mudaria a conclusão.** Um método distribuído que perdesse pouco em relação ao central e revelasse menos dados pessoais.
:::

## O que levar para uma revisão de projeto

- Pergunte em que sentido a palavra coreografia está sendo usada. Peça o fluxo escrito nos dois casos.
- Para cada seta, pergunte como o remetente soube que era a vez dele.
- Para cada escolha, pergunte quem precisa saber dela e por qual mensagem fica sabendo.
- Para cada decisão exclusiva, peça o nome do único dono.
- Peça o registro de eventos de negócio com um número de pedido comum a todos os serviços.
- Peça a conta do prazo: chance de perda, custo do alarme falso e custo da demora.
- Pergunte o que acontece com os pedidos abertos na próxima mudança do fluxo.
- Conte em quantas combinações de pesos a opção preferida vence, antes de discutir os pesos.
