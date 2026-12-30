# ideia
## Três coisas diferentes atendem pelo mesmo nome
Quando alguém diz "fizemos a PERT", pode estar falando de três objetos. Vale separá-los antes de discutir se a técnica funciona, porque cada um falha de um jeito.

1. **A rede.** Um desenho das tarefas e de quem espera por quem. A data final é o comprimento do caminho mais longo.
2. **O palpite em três pontos.** Para cada tarefa, o melhor caso, o mais provável e o pior.
3. **A conta de probabilidade.** Uma receita que transforma os três pontos em média e desvio, soma os dois ao longo do caminho mais longo e lê a chance de cumprir um prazo na curva normal.

O artigo de 1959 que apresentou a técnica já traz os três: uma rede de eventos ligados em sequência, tempos informados por pessoas com responsabilidade técnica e a tradução desses tempos em probabilidade [@malcolm1959]. A clínica Aroeira usou o segundo e o terceiro. A rede dela é uma linha reta, e por isso quase não apareceu.

::: definicao O modelo PERT, por inteiro
Um projeto é um conjunto de tarefas com ordem de precedência. A tarefa $i$ dura $X_i$, uma quantidade incerta entre $a_i$ (melhor caso) e $b_i$ (pior caso), com valor mais provável $m_i$. A PERT faz seis escolhas:

1. a curva de $X_i$ é uma **beta** entre $a_i$ e $b_i$, com pico em $m_i$;
2. a média é $\mu_i = (a_i + 4m_i + b_i)/6$;
3. o desvio padrão é $\sigma_i = (b_i - a_i)/6$;
4. as durações são independentes;
5. o projeto dura o que durar o caminho de maior soma de médias, chamado crítico;
6. a soma nesse caminho segue a curva normal.
:::

O desenho da tarefa, os três números e as seis escolhas têm donos diferentes. A equipe responde pelos números. As seis escolhas vêm prontas, e quem usa a fórmula assina embaixo sem ter sido avisado. Esta aula examina uma por uma: o que dizem, quando valem e quanto custa errar.

## Por que a curva beta, e não outra
Richard Nicholson, em um trabalho da Universidade de Maryland feito com apoio da Nasa em 1971, resumiu os três motivos que levaram à beta. Ela tem um pico só. Ela é contínua, sem saltos. E ela tem começo e fim: a tarefa consome algum tempo, e existe um máximo que ela não passa, salvo catástrofe [@nicholson1971, p. 7]. A curva normal, que vai de menos infinito a mais infinito, perde no terceiro ponto. O ônibus nunca leva menos vinte minutos.

São motivos de conveniência. Nenhum deles é uma medição. Ninguém tinha cronometrado tarefas de pesquisa e achado betas. Há ainda uma lacuna que o próprio Nicholson aponta: mínimo, pico e máximo **não determinam** uma beta. Existem infinitas com os mesmos três valores, e só as fórmulas da média e do desvio escolhem uma delas [@nicholson1971, p. 7].

```svg alt="Três curvas com o mesmo mínimo 6, o mesmo pico 10 e o mesmo máximo 26, de concentrações diferentes, com médias 10,7, 12 e 14" legenda="As três curvas respondem do mesmo jeito às três perguntas da PERT. A mais pontuda, em verde, tem média 10,7; a do meio, amarela, 12; a mais espalhada, roxa, 14. A fórmula escolhe a amarela por você."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M40.0 210.0L45.3 175.4L50.7 170.8L56.0 168.1L61.3 166.2L66.7 164.9L72.0 163.9L77.3 163.1L82.7 162.6L88.0 162.2L93.3 162.0L98.7 161.8L104.0 161.8L109.3 161.8L114.7 161.9L120.0 162.1L125.3 162.4L130.7 162.7L136.0 163.0L141.3 163.4L146.7 163.9L152.0 164.3L157.3 164.9L162.7 165.4L168.0 166.0L173.3 166.6L178.7 167.3L184.0 168.0L189.3 168.7L194.7 169.5L200.0 170.2L205.3 171.1L210.7 171.9L216.0 172.8L221.3 173.6L226.7 174.6L232.0 175.5L237.3 176.5L242.7 177.5L248.0 178.5L253.3 179.6L258.7 180.6L264.0 181.7L269.3 182.9L274.7 184.0L280.0 185.2L285.3 186.5L290.7 187.7L296.0 189.0L301.3 190.3L306.7 191.7L312.0 193.1L317.3 194.6L322.7 196.1L328.0 197.7L333.3 199.3L338.7 201.0L344.0 202.8L349.3 204.8L354.7 207.0L360.0 210.0" fill="none" stroke="#c084fc" stroke-width="3" stroke-dasharray="6 5"/><path d="M40.0 210.0L45.3 189.8L50.7 176.7L56.0 166.4L61.3 158.1L66.7 151.4L72.0 146.1L77.3 141.9L82.7 138.7L88.0 136.4L93.3 134.8L98.7 134.0L104.0 133.7L109.3 133.9L114.7 134.7L120.0 135.8L125.3 137.3L130.7 139.1L136.0 141.2L141.3 143.4L146.7 145.9L152.0 148.6L157.3 151.3L162.7 154.2L168.0 157.1L173.3 160.0L178.7 163.0L184.0 166.0L189.3 168.9L194.7 171.8L200.0 174.7L205.3 177.5L210.7 180.2L216.0 182.8L221.3 185.3L226.7 187.7L232.0 190.0L237.3 192.2L242.7 194.2L248.0 196.1L253.3 197.9L258.7 199.5L264.0 201.0L269.3 202.4L274.7 203.6L280.0 204.7L285.3 205.7L290.7 206.5L296.0 207.3L301.3 207.9L306.7 208.4L312.0 208.9L317.3 209.2L322.7 209.5L328.0 209.7L333.3 209.8L338.7 209.9L344.0 210.0L349.3 210.0L354.7 210.0L360.0 210.0" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray=""/><path d="M40.0 210.0L45.3 209.3L50.7 204.9L56.0 195.0L61.3 180.0L66.7 161.4L72.0 141.1L77.3 121.2L82.7 103.3L88.0 88.6L93.3 78.0L98.7 71.8L104.0 69.8L109.3 71.6L114.7 76.8L120.0 84.6L125.3 94.4L130.7 105.4L136.0 117.1L141.3 128.9L146.7 140.3L152.0 151.1L157.3 161.0L162.7 169.8L168.0 177.6L173.3 184.2L178.7 189.8L184.0 194.5L189.3 198.2L194.7 201.2L200.0 203.6L205.3 205.4L210.7 206.7L216.0 207.7L221.3 208.5L226.7 209.0L232.0 209.3L237.3 209.6L242.7 209.7L248.0 209.8L253.3 209.9L258.7 209.9L264.0 210.0L269.3 210.0L274.7 210.0L280.0 210.0L285.3 210.0L290.7 210.0L296.0 210.0L301.3 210.0L306.7 210.0L312.0 210.0L317.3 210.0L322.7 210.0L328.0 210.0L333.3 210.0L338.7 210.0L344.0 210.0L349.3 210.0L354.7 210.0L360.0 210.0" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="2 4"/><path d="M30 210H372" stroke="#94a3b8" stroke-width="2.5"/><path d="M104 60V216" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="3 4"/><text x="40" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="104" y="232" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">10</text><text x="360" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">26</text><text x="200" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">dias da migração (extremos e pico iguais)</text><text x="192" y="56" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">média 10,7</text><text x="192" y="82" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">média 12</text><text x="192" y="108" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">média 14</text></svg>
```

Pare no desenho por um instante. As três perguntas da oficina, "melhor, provável, pior?", receberam as mesmas respostas nas três curvas. A média vai de 10,7 a 14 dias. A diferença está em uma quarta informação, que ninguém pediu à equipe: **quão confiantes estamos no valor provável?** A PERT responde por você, com o peso 4.

Os colegas da época também estranharam. Em 1962, Charles Clark, um dos quatro autores do artigo original, publicou uma nota de duas páginas para responder à pergunta que mais recebia: de onde vieram as afirmações sobre a curva de uma tarefa? O resumo da nota admite que os detalhes analíticos do primeiro artigo confundiam muitos analistas [@clark1962]. No mesmo ano, Frank Grubbs mostrou que as condições para a média e a variância da PERT valerem são bastante restritivas, e discutiu a natureza subjetiva do problema [@grubbs1962]. Mais adiante, "Linha a linha" demonstra exatamente que condições são essas: sobram três formas de curva em um universo infinito.

## O que quer dizer "52% de chance" para uma coisa que só acontece uma vez
A clínica vai trocar de agenda uma vez. Não haverá 5.000 trocas. Então o que significa dizer que 52 em cada 100 terminariam até o dia 25?

Há duas leituras, e elas não são equivalentes.

**Frequência.** A chance é a fração de vezes em que algo acontece quando se repete a experiência. É a leitura do ônibus, que passa todo dia. Ela pede um conjunto de casos parecidos.

**Grau de crença.** A chance mede o quanto uma pessoa informada apostaria naquilo. É a única leitura que cabe em um projeto inédito. Ela não é "opinião solta": pode ser cobrada, desde que a mesma pessoa dê muitas chances sobre muitas coisas e alguém confira quantas aconteceram.

A PERT nasceu para o segundo caso. Nicholson reserva o caminho crítico com durações fixas, o CPM, para projetos com muita experiência acumulada, e a PERT para tarefas únicas, em que é preciso, nas palavras dele, estimar criatividade [@nicholson1971, p. 2]. A conta, porém, é feita com as ferramentas do primeiro caso: somas de variâncias, curva normal, percentuais. **O número final tem a aparência de uma frequência e o conteúdo de uma crença.** Quem o recebe raramente é avisado da troca.

Isso tem uma consequência prática. Um percentual de crença só merece confiança se alguém o confere depois. A clínica precisa guardar os nove números e anotar o que aconteceu. Sem esse registro, a segunda troca de sistema começará do zero, com a mesma aparência de método.

## O que cada disciplina vê nos mesmos três números
A PERT é ensinada como assunto de gestão. Quem a estudou com seriedade veio de pelo menos quatro lugares, e cada um enxerga um problema próprio.

**A estatística** vê uma aproximação. Pergunta quanto a média e a variância calculadas se afastam das verdadeiras. É a tradição de Grubbs, de Keefer e Bodily e de quase toda a parte "Linha a linha".

**A psicologia do julgamento** vê um questionário. Para ela, os três números são respostas a perguntas, e respostas mudam com a redação, com a ordem e com quem está na sala. O erro da fórmula é pequeno diante do erro da entrada. É a tradição de Connolly, Dean e Jørgensen.

**A computação** vê um problema de contagem em uma rede, difícil no caso geral. Ela nem discute de onde vieram as curvas. Curiosamente, é a parte da PERT que mais viajou: prever se um sinal elétrico atravessa um circuito a tempo, quando cada trecho do chip tem uma demora incerta, é a mesma conta do caminho mais longo [@ando2026].

**A ciência política** vê um instrumento de poder. Pergunta quem ganha quando um plano sai com probabilidade ao lado. É a tradição de Sapolsky.

As quatro raramente se citam. O resultado é que cada uma melhora a sua parte supondo as outras resolvidas. O estatístico afina o peso 4 com pontos "perfeitos". O psicólogo melhora os pontos e os entrega à mesma fórmula. Esta aula tenta manter as quatro na mesa, porque a clínica precisa das quatro respostas no mesmo dia.

## Vizinhos que se confundem com a PERT
| Técnica | O que entra por tarefa | O que sai | Quando se encaixa |
|---|---|---|---|
| Caminho crítico (CPM) | uma duração | uma data e as folgas | trabalho repetido, com medida |
| PERT | três pontos | data média e uma chance | trabalho novo, caminho único dominante |
| Média triangular | três pontos | média e desvio | igual à PERT, com mais peso nas pontas |
| Simulação da rede | três pontos ou uma curva | a distribuição da data | caminhos paralelos, causas comuns |
| Histórico do time | itens concluídos | a distribuição da data | trabalho parecido com o passado |

A última linha é assunto de [aula:previsao]. A escolha da faixa e o jeito de dizê-la a quem decide estão em [aula:faixa]. O lugar de guardar a margem é tema de [aula:buffer] e [aula:critico]. Aqui ficamos com a fórmula, a rede e o que elas escondem.

Repare na terceira linha. A média triangular divide por três: $(a+m+b)/3$. Na clínica, ela dá 14, 8 e 7 dias, total 29. A PERT dá 25. Os nove palpites são os mesmos, e a escolha entre duas fórmulas de livro move o prazo em quatro dias. É a mesma distância que separava o 21 de Helena do 25 de Tomás. A discussão na sala foi sobre a primeira diferença. Ninguém percebeu a segunda.

## A técnica que ficou famosa por um projeto que não a usou
A PERT foi criada para o Polaris, o programa da marinha dos Estados Unidos que pôs mísseis em submarinos no fim dos anos 1950. O artigo original descreve um sistema para informar à direção o progresso, a validade dos planos e o efeito de mudanças [@malcolm1959]. O Polaris deu certo, e a técnica ficou com boa parte do crédito.

Harvey Sapolsky, cientista político do MIT, entrevistou quem participou e publicou em 1972 uma versão diferente. A apresentação oficial do livro resume: a PERT, que deu ao programa fama mundial de inovação em gestão, serviu tanto para proteger o programa de interferência externa quanto como ferramenta de gestão [@sapolsky1972]. Quarenta anos depois, Mats Engwall releu o estudo e foi mais direto: a PERT nunca teve no Polaris o papel que se costuma atribuir a ela. Engwall pergunta por que a pesquisa em gestão de projetos ignorou isso por tanto tempo [@engwall2012].

A história não prova que a conta esteja errada. Prova que **o sucesso do Polaris não serve de evidência a favor dela**. É uma distinção que vale para quase todo método de gestão com uma história de origem heroica.

Engwall também oferece uma saída para quem se pergunta por que a técnica sobreviveu. Um plano cumpre três funções além de prever: coordena grupos que não falam a mesma língua, dá legitimidade a quem o apresenta e ajuda as pessoas a imaginar juntas um futuro [@engwall2012]. A reunião da Aroeira cumpriu a primeira. A pergunta de Tomás fez Lia contar dos cadastros repetidos. Esse resultado não dependeu do peso 4.

::: debate Conversa ou cálculo?
**Para um lado,** o valor da PERT está na pergunta sobre o pior caso. A fórmula é um pretexto, e qualquer outra serviria.
**Para o outro,** sem a conta a conversa não chega ao contrato. Alguém precisa dizer um número, e um número com regra conhecida pode ser auditado.
**A posição desta aula:** as duas coisas são úteis e devem ser avaliadas em separado. Uma oficina que revela um risco escondido valeu a pena mesmo com a fórmula errada. Uma probabilidade de 95% precisa se defender sozinha, por mais agradável que tenha sido a reunião.
:::

# imagine
## O que o ônibus ensina e o que ele esconde
**Onde acerta.** O tempo de viagem tem um piso e quase não tem teto. Trânsito livre economiza cinco minutos; um acidente custa quarenta. Uma quantidade que pode piorar muito mais do que melhorar tem a média acima do valor de costume. É a razão de a soma dos prováveis enganar.

**Onde engana.** Você conhece o ônibus. Já fez a viagem centenas de vezes, e o "de costume" veio da memória de muitos dias. A clínica nunca trocou de agenda. O "mais provável" de Tomás é uma imagem do que ele espera, e não o pico de um gráfico de medições. As duas frases usam a mesma palavra para coisas de qualidade muito diferente.

**O que esconde.** Sessenta minutos é o pior dia de que você se lembra. O pior dia possível é outro: a greve, a enchente, a linha extinta. A PERT pede o **máximo**, e as pessoas respondem com o pior de que se lembram. A distância entre os dois é um dos maiores defeitos da técnica, e a próxima seção mostra quanto ela mede.

Há mais um detalhe. O ônibus chega e pronto. Em um projeto, quem está atrasado reage: corta escopo, pede ajuda, trabalha à noite. A duração de uma tarefa é, em parte, uma decisão. Nenhuma curva beta sabe disso.

# preveja
## Três intuições que falham do mesmo jeito em quase todo mundo
A pergunta da primeira passada pega a primeira: **somar os mais prováveis parece neutro**. Cada parcela é razoável, então o total também deveria ser. A falha é que o pico de uma soma não é a soma dos picos. Médias se somam; valores mais prováveis, não.

A segunda: **a faixa do total parece ser a soma das faixas**. Se cada tarefa pode ir ao pior caso, o projeto poderia ir à soma dos piores: 26 + 14 + 13 = 53 dias. Poderia, e quase nunca vai. Para chegar lá, as três tarefas precisam dar errado ao mesmo tempo. O colega de Tomás cometeu uma versão branda desse erro ao somar desvios.

A terceira vai no sentido contrário: **se cada unidade tem 52%, o conjunto parece ter 52%**. É o desafio das duas unidades. A chance do conjunto cai para menos de 30%, sem que nada tenha ficado mais difícil.

Quem erra as três costuma ficar com uma imagem coerente e falsa: a de um plano em que os desvios se acumulam em linha e os paralelos não custam nada. A realidade é quase o inverso.

## "Pior caso" e "90% de certeza" saem estreitos demais
A fórmula divide a faixa por seis. Se a faixa informada for curta, tudo o que vem depois encolhe junto. A pesquisa mediu quanto ela costuma ser curta.

Terry Connolly e Doug Dean pediram a pessoas que programavam estimativas do próprio tempo de trabalho. Quase **metade** dos resultados caiu nas pontas de 1% das curvas informadas, onde deveriam cair 2 em cada 100. O aperto não melhorou com a divisão em partes, com outra ordem de perguntas nem com treino. Melhorou quando o procedimento levava a pessoa a pensar em limites generosos [@connolly1997].

Magne Jørgensen, Karl Halvor Teigen e Kjetil Moløkken foram a projetos reais. Olharam mais de 100, em 6 organizações, e só em 3 encontraram registro que permitisse comparar o intervalo com o realizado. Nesses três, os mínimos e máximos, que segundo as equipes dificilmente seriam ultrapassados, contiveram o esforço real em 33%, 44% e 21% das 49 atividades [@jorgensen2004, p. 7-8]. São só três projetos, e os autores avisam que é pouco para medir o tamanho do problema na indústria. A direção é a mesma dos outros estudos.

O mesmo trabalho traz um dado que quase ninguém cita e que interessa muito a esta aula. O **total** dos três projetos se desviou da estimativa em 15%, 6% e 13% [@jorgensen2004, p. 7]. As partes erraram feio e as somas ficaram razoáveis. É a compensação entre tarefas em ação: um excesso aqui, uma sobra ali. A soma perdoa o que as parcelas não acertam, contanto que os erros não apontem todos para o mesmo lado.

::: exemplo Quanto a faixa curta custa na fórmula
Suponha uma tarefa cuja duração segue a curva normal com desvio de 10 dias. Alguém informa o "melhor" e o "pior" e, sem saber, dá os pontos que deixam 10% de fora em cada lado. A distância entre eles é de 25,6 dias. A PERT calcula 25,6 ÷ 6 = 4,3 dias de desvio. O verdadeiro é 10. **A fórmula vê menos da metade da incerteza.**
Se a pessoa der os pontos que deixam 5% de cada lado, o cálculo sai em 5,5. Continua perto da metade.
:::

Por isso os manuais posteriores trocaram o divisor. Quando os pontos informados deixam 5% de cada lado, divide-se por algo perto de 3,25; quando deixam 10%, por algo perto de 2,65 [@keefer1983, p. 597]. O conserto não exige mais trabalho da equipe. Exige que a pergunta diga o que quer: "um valor que só 1 em cada 10 trocas passaria" em vez de "o pior caso".

## Mudar a pergunta ajuda mais do que pedir cuidado
Jørgensen testou uma troca na forma de perguntar. No modo tradicional, a pessoa recebe a confiança e fornece os limites: "dê um mínimo e um máximo com 90% de certeza". No modo invertido, recebe os limites e fornece a confiança: "qual é a chance de passar do dobro da estimativa?". Em 70 projetos de duas empresas norueguesas, distribuídos ao acaso, o modo tradicional prometeu 90% e acertou 74%. O invertido prometeu, em média, 88% e acertou 87% [@jorgensen2004b, p. 7-13].

O artigo cita a PERT pelo nome como exemplo do modo tradicional [@jorgensen2004b, p. 3]. Há limites a respeitar: o grupo invertido tinha 23 projetos, contra 47 do outro, e os dois modos foram igualmente fracos em separar projetos mais incertos de menos incertos. A troca corrige o nível geral de confiança. Não ensina a ver onde está o perigo. O treino dessa habilidade é assunto de [aula:faixa].

Na clínica, a versão invertida fica assim. Em vez de "qual é o pior caso da migração?", Tomás diz: "imagine que passaram 26 dias e não acabou. Em cada 10 trocas como esta, em quantas isso aconteceria?". Se Lia responder "umas duas", o 26 não é o pior caso. É o valor que deixa 20% de fora, e a conta da PERT precisa de outro divisor.

# rodar
## A mesma clínica, quarenta mil vezes
O programa abaixo refaz a conta de Tomás sorteando durações, em vez de somar médias. Cada tarefa ganha uma curva; cada troca soma três sorteios; o resultado é ordenado, e a posição de 95% é lida direto da lista. Rode e compare as três linhas.

```python rodar
from random import Random

TAREFAS = [(6, 10, 26), (4, 6, 14), (3, 5, 13)]


def beta(s, a, m, b):
    f = (m - a) / (b - a)
    return a + (b - a) * s.betavariate(1 + 4 * f, 5 - 4 * f)


def triangular(s, a, m, b):
    return s.triangular(a, b, m)


def trocas(curva, unidades=1, n=40_000):
    s = Random(2026)
    return sorted(
        max(sum(curva(s, *t) for t in TAREFAS) for _ in range(unidades)) for _ in range(n)
    )


def resumo(nome, dias):
    media = sum(dias) / len(dias)
    ate25 = sum(d <= 25 for d in dias) / len(dias)
    p95 = dias[int(0.95 * len(dias))]
    print(f"{nome:<22}{media:5.1f}{ate25:7.0%}{p95:7.1f}")


print(f"{'':<22}média  até 25   95%")
resumo("beta da PERT", trocas(beta))
resumo("triangular", trocas(triangular))
resumo("duas unidades, beta", trocas(beta, unidades=2))
```

**A primeira linha confirma a fórmula.** Com a beta que a PERT supõe, a média é 25 dias e o prazo de 95% cai em 32,5. A conta do quadro deu 31,7. A diferença, de menos de um dia, tem duas causas. O desvio verdadeiro dessa beta é 4,2, e não 4,1. E a soma de três tarefas assimétricas ainda pende um pouco para a direita, coisa que a curva normal não representa. Tomás chamou a aproximação de grosseira. Neste caso ela é bastante boa.

**A segunda linha mostra o preço de uma escolha invisível.** Os nove números são os mesmos. Trocada a curva por um triângulo, a média vai a 29 dias, a chance de terminar até o dia 25 cai de 53% para 25%, e o prazo de 95% passa de 38. Nenhuma das duas curvas foi observada. Quem apresenta o 32 com firmeza deveria conseguir dizer por que não usou o triângulo.

**A terceira linha é o desafio das duas unidades.** Mesmas tarefas, feitas duas vezes ao mesmo tempo. A chance até o dia 25 cai para 28%, e a média sobe 2,4 dias. A fórmula continuaria escrevendo 25.

O que a simulação **não** faz é verificar os palpites. Se o 26 da migração estiver errado, as três linhas estarão erradas com muitas casas decimais. Sortear quarenta mil vezes reduz o erro do sorteio, e deixa intacto o erro da entrada.

## O que muda quando as tarefas têm algo em comum
A lista de suposições da primeira passada dizia que "uma não influencia a outra". Suponha que Lia participe das três tarefas. Se ela adoecer, tudo escorrega. A medida disso é a **correlação**, um número entre −1 e 1. Zero quer dizer que saber de um atraso não ajuda a prever o outro. Um quer dizer que os desvios andam colados.

Com a mesma correlação $\rho$ entre todos os pares, a variância do total é
$$ \sigma^2 = \sum_i \sigma_i^2 + 2\rho \sum_{i<j} \sigma_i \sigma_j $$

Na clínica, a primeira soma vale 16,7 e a segunda, 13,9. O resto é aritmética.

| Correlação | Desvio do total | Prazo de 95% pela curva normal |
|---|---|---|
| 0 | 4,1 | 31,7 |
| 0,2 | 4,7 | 32,8 |
| 0,5 | 5,5 | 34,1 |
| 0,8 | 6,2 | 35,3 |
| 1 | 6,7 | 36,0 |

A média não sai de 25 em nenhuma linha. **Correlação mexe na largura e não no centro.** Por isso ela passa despercebida em reuniões que só olham a média, e aparece como surpresa em quem precisa de um prazo seguro.

O guia de custos do órgão de auditoria do governo dos Estados Unidos dá um exemplo com o mesmo comportamento. Em um programa com valor central de 2,611 bilhões de dólares, incluir a correlação levou esse centro a 2,612. O valor que cobre 80% dos casos subiu 24 milhões [@gao2020, p. 157]. O guia recomenda pôr alguma correlação, mesmo aproximada, em vez de deixar zero por omissão [@gao2020, p. 158]. É um conselho sensato porque **zero também é uma estimativa**, e em geral a menos defensável: pessoas, ambientes e fornecedores costumam ser compartilhados.

```svg alt="Quatro barras horizontais com prazos de 31,7, 34,1, 36,0 e 42,8 dias, todas acima da média de 25" legenda="Quatro respostas à mesma pergunta: que dia dá 95% de confiança? As três tarefas e os nove números são os mesmos. O que muda é a suposição sobre eles."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="20" y="30" font-size="15" fill="#e6edf3" text-anchor="start">curva normal, tarefas independentes</text><rect x="20" y="38" width="159" height="20" rx="4" fill="#34d399"/><text x="187.1" y="54" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">31,7</text><text x="20" y="82" font-size="15" fill="#e6edf3" text-anchor="start">curva normal, correlação de 0,5</text><rect x="20" y="90" width="190" height="20" rx="4" fill="#6aaeff"/><text x="218.3" y="106" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">34,1</text><text x="20" y="134" font-size="15" fill="#e6edf3" text-anchor="start">curva normal, tudo atrasa junto</text><rect x="20" y="142" width="215" height="20" rx="4" fill="#facc15"/><text x="243.0" y="158" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">36,0</text><text x="20" y="186" font-size="15" fill="#e6edf3" text-anchor="start">sem supor curva, independentes</text><rect x="20" y="194" width="303" height="20" rx="4" fill="#fb8b8b"/><text x="331.4" y="210" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">42,8</text><path d="M92 38v20" stroke="#0f1419" stroke-width="3"/><path d="M92 90v20" stroke="#0f1419" stroke-width="3"/><path d="M92 142v20" stroke="#0f1419" stroke-width="3"/><path d="M92 194v20" stroke="#0f1419" stroke-width="3"/><path d="M92 218v14" stroke="#e6edf3" stroke-width="3"/><text x="92" y="250" font-size="15" fill="#e6edf3" text-anchor="middle">média: 25</text></svg>
```

A barra de baixo responde a quem não aceita supor curva nenhuma. A conta dela está na próxima parte.

## Como perguntar: meia hora por tarefa grande
A primeira passada cobra meia hora por tarefa. Este é um roteiro para ela. A ordem importa mais do que os minutos, que são sugestão da aula.

1. **Defina o fim (5 min).** "Migração pronta" quer dizer dados copiados ou dados conferidos? Metade das discordâncias sobre prazo é discordância sobre o que é terminar.
2. **Comece pelo ruim (10 min).** Pergunte pelo lado do atraso antes de falar do provável. Um número dito primeiro puxa os outros para perto dele, e a pessoa ajusta pouco a partir dali.
3. **Peça a história antes do número.** "Conte como isso poderia levar o dobro." O número vem depois, e já traz a causa.
4. **Traduza em chance (5 min).** "Em 10 trocas como esta, quantas passariam desse valor?" Anote a resposta ao lado. Ela define o divisor.
5. **Vá ao lado bom (3 min).** "O que teria de dar certo para sair em 6 dias?" Se a resposta tiver quatro condições, o 6 é um sonho.
6. **Só então, o provável (2 min).**
7. **Procure o que é comum (5 min).** "Que problema atrasaria esta tarefa e também as outras?" Cada resposta é uma correlação com nome.

O passo 7 é o que mais falta na prática. Ele também é o que mais rende: uma causa comum achada na conversa pode ser tratada, e uma correlação de 0,5 em uma planilha, não.

## A Nasa ensaia com o caminho de casa ao trabalho
Quem faz esse roteiro pela primeira vez deveria treinar com algo conhecido. A divisão de análise de custos da Nasa usou, em uma oficina de 2013, o mesmo exemplo desta aula: o tempo da viagem até o trabalho. Marc Greenberg conduz a pessoa em duas rodadas de até meia hora, com uma pausa no meio [@greenberg2013, slides 11-24].

Na primeira rodada, a pessoa diz 42 minutos no melhor caso, 55 no mais provável e 80 no pior. Vem então a pergunta que falta na PERT: *qual é a chance de ficar fora disso?* Ela responde 30% abaixo de 42 e 10% acima de 80. Se é assim, 80 não é o pior caso. Para que um triângulo deixe 10% acima de 80 e 30% abaixo de 42, o máximo precisa estar em 101 minutos, e o mínimo, em menos de 2. O mínimo é absurdo, e o absurdo é útil: mostra que as respostas não combinam entre si.

Entre as rodadas, os dois listam causas (chuva, acidente, obra, hora de sair) e dão um peso a cada uma. Na segunda, a pessoa muda para 40, 55 e 90, e reconhece 30% de chance de passar de 90. O máximo coerente vira 144 minutos. **O valor mais provável não se mexeu, e o pior caso quase dobrou em relação ao primeiro palpite.**

O material termina com um conselho que ilumina a escolha entre as duas fórmulas. Com os mesmos três pontos corrigidos, a média triangular dá 78 minutos, e a PERT, 67. Greenberg prefere a PERT quando o excesso de confiança já foi tratado na conversa. Prefere o triângulo quando não foi, porque ele exagera a média e compensa em parte o otimismo [@greenberg2013, slide 24]. É uma regra de experiência, sem teste estatístico ao lado. Ela tem o mérito de ligar a fórmula à qualidade da conversa que veio antes.

## Conferir depois: o passo que quase ninguém dá
A clínica anotou 25 e 32. Suponha que a troca termine no dia 34. A previsão estava errada? Com um caso só, não há como saber: o plano previa passar de 32 em 6 de cada 100 vezes. A resposta vem de muitas previsões juntas.

O registro é uma tabela com quatro colunas: o item, o prazo de 50%, o prazo de 90% e o dia real. Depois de 20 itens, conte.

- Dos 20, perto de 10 deveriam ter terminado até o prazo de 50%.
- Perto de 18 deveriam ter terminado até o de 90%.

Quanto é "perto"? Se os prazos de 90% são honestos, ver 15 ou menos cumpridos em 20 acontece só em cerca de 4% das vezes. Encontrar 13 é um sinal forte de prazos curtos. Encontrar 17 não quer dizer nada. O teste é tosco e gratuito, e responde à única pergunta que interessa à direção: quando esta equipe diz 90%, é 90%?

Enquanto o registro não existe, use a proporção da pesquisa como cautela. Nos projetos noruegueses, quem dizia 90% acertava 74% [@jorgensen2004b, p. 13].

## Um caso brasileiro, do contrato à entrega
Felipe Campos Vieira conta, em monografia de especialização da UFMG, o que aconteceu com uma ponte rolante encomendada por uma siderúrgica em 2008 [@vieira2011, p. 34-41]. O fornecedor assinou em 18 de fevereiro e prometeu a operação para 15 de agosto: seis meses, da engenharia ao início. Cada hora de atraso custaria cerca de mil dólares.

O escritório de projetos examinou o cronograma, com 434 atividades, e separou 122 críticas. Para cada uma, o grupo deu o melhor e o pior caso, com base na experiência e em prazos anteriores. Como valor mais provável, usou o do fornecedor. Trocou a beta pelo triângulo e rodou 10 mil simulações em 4 de março.

```svg alt="Linha do tempo de agosto de 2008 a fevereiro de 2009: contrato em 15 de agosto, faixa simulada de 15 de setembro a 2 de fevereiro com média em 8 de novembro, e operação em 5 de dezembro" legenda="A data do contrato fica à esquerda de tudo o que a simulação produziu. O que aconteceu caiu dentro da barra clara. Datas de Vieira (2011), dia e mês."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><path d="M24 130H376" stroke="#94a3b8" stroke-width="2.5"/><rect x="86" y="118" width="280" height="24" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="136" y="118" width="132" height="24" rx="5" fill="#6aaeff"/><path d="M24 84V146" stroke="#fb8b8b" stroke-width="4"/><text x="24" y="56" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">contrato</text><text x="24" y="75" font-size="15" fill="#fb8b8b" text-anchor="start">15/08</text><path d="M248 84V152" stroke="#facc15" stroke-width="4"/><text x="248.0" y="56" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">entrou em operação</text><text x="248.0" y="75" font-size="15" fill="#facc15" text-anchor="middle">05/12</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M24 130H248"/></circle><text x="86.0" y="168" font-size="15" fill="#a9b7c6" text-anchor="middle">15/09</text><text x="194.0" y="168" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">08/11</text><text x="372" y="168" font-size="15" fill="#a9b7c6" text-anchor="end">02/02</text><text x="194.0" y="188" font-size="15" fill="#6aaeff" text-anchor="middle">média simulada</text><text x="200" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">Barra clara: 90% das simulações.</text></svg>
```

A data mais cedo entre as 10 mil foi 15 de setembro, um mês depois da prometida. A média caiu em 8 de novembro. A reação, escreve o autor, foi de perplexidade, e as análises **caíram em descrédito** [@vieira2011, p. 40]. A ponte entrou em operação em 5 de dezembro, perto do ponto de 90% da simulação.

O caso merece quatro leituras.

- **A ordem dos fatos.** A simulação ficou pronta duas semanas depois do contrato. Ela não podia mudar a promessa, só anunciar que falharia. Três pontos servem antes de assinar.
- **De onde veio o "provável".** Do fornecedor, que venceu a concorrência e informou os seis meses. O grupo só acrescentou as pontas, e isso já deslocou a média em quase três meses. As pontas carregavam a informação que o número central escondia.
- **O descrédito.** Uma previsão correta e incômoda foi rejeitada por ser incômoda. A matemática não resolve isso. Quem encomenda uma análise deveria dizer, antes, o que faria se o resultado fosse ruim.
- **O tamanho da prova.** É um projeto, contado por quem conhecia a empresa por dentro, e publicado depois que a previsão deu certo. Previsões que falharam raramente viram monografia. O caso mostra que a técnica pode acertar. Não mede com que frequência acerta.

# linhas
## De onde sai o "mais quatro vezes o provável"
A receita da média parece arbitrária. Ela pode ser deduzida, e a dedução mostra o que foi suposto.

Ponha a tarefa na régua de 0 a 1: o melhor caso em 0, o pior em 1, e o provável em $f = (m-a)/(b-a)$. Uma beta tem dois botões, $\alpha$ e $\beta$. Chame a soma deles de $s$. Para $\alpha, \beta > 1$, a teoria dá
$$ \text{média} = \frac{\alpha}{s}, \qquad \text{pico} = \frac{\alpha - 1}{s - 2}, \qquad \text{variância} = \frac{\alpha\beta}{s^2(s+1)} $$

A soma $s$ mede a concentração: quanto maior, mais a curva se aperta em volta do pico. É a quarta informação que ninguém perguntou.

Fixe $s = 6$. O pico é $f$, então $\alpha = 1 + 4f$ e $\beta = 5 - 4f$. A média fica
$$ \frac{\alpha}{6} = \frac{1 + 4f}{6} $$

De volta aos dias, multiplicando por $b-a$ e somando $a$, sai exatamente $(a + 4m + b)/6$. **O peso 4 é o mesmo que decretar $s = 6$.** Com $s = 3$, a fórmula seria a do triângulo, $(a + m + b)/3$, e o peso do provável cairia para 1. Com $s = 10$, ele subiria para 8. Um time que tem muita segurança no valor central e um time que chutou usam o mesmo 4.

## Só três curvas obedecem às duas fórmulas
A média supõe $s = 6$. O desvio supõe um sexto da faixa. São duas exigências sobre a mesma curva. Quando elas são compatíveis?

::: teorema As formas em que a PERT é exata
Entre as betas com $\alpha, \beta > 1$, as duas fórmulas valem ao mesmo tempo em exatamente três casos: $(\alpha, \beta) = (4, 4)$, $(3-\sqrt2,\ 3+\sqrt2)$ e $(3+\sqrt2,\ 3-\sqrt2)$. O provável fica no meio da faixa, a 14,6% dela ou a 85,4% dela.
:::

::: demonstracao
**Passo 1, a média.** A fórmula exige $\dfrac{\alpha}{s} = \dfrac{1}{6}\left(1 + 4\,\dfrac{\alpha-1}{s-2}\right)$. Multiplique os dois lados por $6s(s-2)$:
$$ 6\alpha(s-2) = s(s-2) + 4s(\alpha - 1) $$
Junte os termos: $2\alpha s - 12\alpha = s^2 - 6s$, ou seja, $(s-6)(2\alpha - s) = 0$. A média vale quando $s = 6$ ou quando $\alpha = s/2$, a curva simétrica.

**Passo 2, a variância com $s = 6$.** É preciso $\dfrac{\alpha\beta}{36 \cdot 7} = \dfrac{1}{36}$, logo $\alpha\beta = 7$. Com $\alpha + \beta = 6$, as soluções são $3 \pm \sqrt2$.

**Passo 3, a variância com $\alpha = \beta$.** Fica $\dfrac{1}{4(2\alpha+1)} = \dfrac{1}{36}$, logo $\alpha = 4$.

**Passo 4, os picos.** Nos casos do passo 2, $\dfrac{\alpha-1}{4} = \dfrac{2 \pm \sqrt2}{4}$, que dá 0,146 e 0,854. No passo 3, o pico é 0,5.
:::

A demonstração é desta aula. A conclusão geral, de que as condições são restritivas, é de Grubbs [@grubbs1962]. Fora dos três pontos, uma das fórmulas contradiz a outra. Falta saber se a contradição importa.

Com $s = 6$, o desvio verdadeiro como fração da faixa é $\sqrt{(1+4f)(5-4f)/252}$. O desenho compara essa curva com a linha de um sexto.

```svg alt="Curva em arco do desvio em relação à faixa, cruzando a linha de um sexto em dois pontos, perto das pontas" legenda="A linha amarela é o desvio que a PERT manda usar. A azul é o desvio da curva que justifica a média. As duas só concordam nos dois círculos verdes. O ponto vermelho é a clínica: erro de 4%."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M52 40V210H376" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M52.0 183.9L60.0 171.0L68.0 159.2L76.0 148.3L84.0 138.3L92.0 129.2L100.0 120.9L108.0 113.2L116.0 106.3L124.0 100.0L132.0 94.4L140.0 89.3L148.0 84.9L156.0 81.0L164.0 77.6L172.0 74.8L180.0 72.5L188.0 70.7L196.0 69.5L204.0 68.7L212.0 68.4L220.0 68.7L228.0 69.5L236.0 70.7L244.0 72.5L252.0 74.8L260.0 77.6L268.0 81.0L276.0 84.9L284.0 89.3L292.0 94.4L300.0 100.0L308.0 106.3L316.0 113.2L324.0 120.9L332.0 129.2L340.0 138.3L348.0 148.3L356.0 159.2L364.0 171.0L372.0 183.9" fill="none" stroke="#6aaeff" stroke-width="3.5"/><path d="M52 122.0H372" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><circle cx="98.9" cy="122.0" r="7" fill="#0f1419" stroke="#34d399" stroke-width="3"/><circle cx="325.1" cy="122.0" r="7" fill="#0f1419" stroke="#34d399" stroke-width="3"/><circle cx="116.0" cy="106.3" r="5" fill="#fb8b8b"/><text x="212" y="56" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">desvio da curva</text><text x="212" y="146" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">um sexto da faixa</text><text x="121" y="87" font-size="15" fill="#fb8b8b" text-anchor="end">a clínica</text><text x="52" y="232" font-size="15" fill="#a9b7c6" text-anchor="start">provável no melhor</text><text x="372" y="232" font-size="15" fill="#a9b7c6" text-anchor="end">provável no pior</text><text x="212" y="254" font-size="15" fill="#e6edf3" text-anchor="middle">onde fica o valor provável</text></svg>
```

Para picos entre 0 e 1, o desvio verdadeiro vai de 85% a 113% do que a fórmula diz. A clínica, com $f = 0{,}2$ nas três tarefas, tem 104%. **Dentro da família $s = 6$, o erro interno da PERT é pequeno.** O perigo mora na escolha da família, e não na contradição entre as fórmulas. É uma conclusão que ajuda a gastar a energia no lugar certo.

## Por que são os quadrados que se somam
A primeira passada mostrou a regra. A razão cabe em três linhas. Seja $D_i = X_i - \mu_i$ o desvio da tarefa $i$. A variância do total é a média do quadrado da soma dos desvios:
$$ E\left[\Big(\sum_i D_i\Big)^2\right] = \sum_i E[D_i^2] + 2\sum_{i<j} E[D_i D_j] $$

O primeiro bloco são as variâncias. O segundo são os produtos cruzados. Se as tarefas são independentes, os produtos positivos e os negativos se cancelam em média, e o bloco vale zero. Se tudo atrasa junto, cada produto chega ao máximo possível.

::: teorema O colega de Tomás calculou um teto
Quaisquer que sejam as dependências, o desvio do total nunca passa de $\sigma_1 + \sigma_2 + \dots + \sigma_n$.
:::

::: demonstracao
Pela desigualdade de Cauchy e Schwarz, $E[D_i D_j] \le \sigma_i \sigma_j$. Logo a variância do total é no máximo $\sum \sigma_i^2 + 2\sum_{i<j}\sigma_i\sigma_j = \left(\sum \sigma_i\right)^2$. A raiz dá o resultado.
:::

Os 6,7 dias do colega estavam errados como resposta à pergunta dele e certos como resposta a outra: *qual é o maior desvio que estes nove números permitem?* Ele deveria ter guardado a conta e trocado a nota. Quem não sabe nada sobre dependências pode apresentar os dois extremos, 4,1 e 6,7, e dizer que a verdade está entre eles se os atrasos não se compensarem de propósito.

## Fatiar tarefas fabrica precisão
Aqui está uma consequência da independência que passa por boa prática. Pegue a migração, com faixa de 20 dias, e divida-a em $n$ pedaços iguais, cada um com um $n$-ésimo do melhor, do provável e do pior caso. Nada foi aprendido. A média continua 12. O desvio, não:
$$ \sigma_{\text{total}} = \sqrt{n}\cdot\frac{20/n}{6} = \frac{3{,}33}{\sqrt n} $$

| Pedaços | Desvio, se independentes | Desvio, com correlação 0,2 | Desvio, com correlação 0,5 |
|---|---|---|---|
| 1 | 3,3 | 3,3 | 3,3 |
| 4 | 1,7 | 2,1 | 2,6 |
| 16 | 0,8 | 1,7 | 2,4 |
| 64 | 0,4 | 1,5 | 2,4 |

Um cronograma com 64 linhas parece saber oito vezes mais do que o de uma linha só. O que mudou foi a quantidade de linhas. Os pedaços de uma migração compartilham o banco, a pessoa e os cadastros ruins, então a correlação entre eles é alta por construção. Com qualquer $\rho > 0$, o desvio deixa de cair e estaciona em $\sqrt{\rho}\cdot 3{,}33$.

A regra prática: **ao dividir uma tarefa, a incerteza do total só pode diminuir se a divisão trouxe informação nova.** Se o prazo de 95% melhorou e ninguém descobriu nada, foi a fórmula que se enganou. Desconfie de planos enormes com faixas minúsculas.

Do outro lado, a divisão tem um efeito bom que a conta não vê. Ela faz aparecer trabalho esquecido. O experimento de Connolly e Dean avisa que o aperto das faixas não melhora com a decomposição [@connolly1997]. Dividir serve para lembrar, e não para estreitar.

## Um prazo que não depende da curva
A última suposição, a curva normal, pode ser dispensada. O preço é um prazo maior.

::: teorema Desigualdade de Cantelli
Se $T$ tem média $\mu$ e desvio $\sigma$, então, para qualquer $k > 0$, $\Pr[T \ge \mu + k\sigma] \le \dfrac{1}{1+k^2}$.
:::

::: demonstracao
Seja $D = T - \mu$ e tome $u \ge 0$. Se $D \ge k\sigma$, então $(D + u)^2 \ge (k\sigma + u)^2$. Pela desigualdade de Markov aplicada ao quadrado,
$$ \Pr[D \ge k\sigma] \le \frac{E[(D+u)^2]}{(k\sigma+u)^2} = \frac{\sigma^2 + u^2}{(k\sigma + u)^2} $$
A escolha $u = \sigma/k$ minimiza o lado direito e dá $\dfrac{\sigma^2(1 + 1/k^2)}{\sigma^2(k + 1/k)^2} = \dfrac{1}{1+k^2}$.
:::

Para ter no máximo 5% de atraso, é preciso $k = \sqrt{19} \approx 4{,}36$. Na clínica: $25 + 4{,}36 \times 4{,}08 = 42{,}8$ dias. É a barra vermelha do desenho anterior.

Ninguém deveria prometer 43 dias por causa disso. O número serve como medida do que está sendo suposto. Dos 32 do quadro aos 43 há 11 dias, e eles são sustentados só pela crença de que a curva tem formato de sino. Quando o prazo envolve a saúde de alguém ou uma multa grande, vale saber quanto do plano se apoia em uma curva que ninguém verificou.

E por que a normal funcionou tão bem na simulação? Porque a soma de parcelas independentes, de tamanho parecido e sem pontas longas demais, tende a ela. Três parcelas já deixam pouca assimetria: 0,39, em uma escala em que a normal é 0. Se uma tarefa fosse muito maior do que as outras, a soma teria a cara dela, e a normal erraria mais.

## Dois caminhos: por que o plano perde antes de começar
Agora a rede deixa de ser uma linha. Cada caminho $j$ tem duração $Y_j$, e o projeto dura $\max_j Y_j$. A PERT calcula a média de cada caminho e fica com a maior. A quantidade que interessa é outra: a média do maior.

::: teorema A data da PERT é um piso
$\displaystyle \max_j E[Y_j] \le E\left[\max_j Y_j\right]$, com igualdade só quando um mesmo caminho é o mais longo com probabilidade 1.
:::

::: demonstracao
Seja $c$ o caminho de maior média. Em cada realização, $Y_c \le \max_j Y_j$. Tirando médias, $E[Y_c] \le E[\max_j Y_j]$, e o lado esquerdo é $\max_j E[Y_j]$. Se há igualdade, a diferença $\max_j Y_j - Y_c$ nunca é negativa e tem média zero, logo é zero com probabilidade 1: $c$ é sempre o mais longo.
:::

O argumento segue o de Rolf Möhring, que atribui a observação original a Fulkerson [@mohring2001, p. 80-81]. Não depende da beta, nem da normal, nem de independência. Mesmo com palpites perfeitos, **a data que a PERT escreve é a mais otimista compatível com eles.** Ernst Roos e Dick den Hertog chegaram ao mesmo ponto por outro lado: entre todas as curvas com aquelas médias, o valor da PERT é o melhor caso [@roos2021, p. 920].

Nicholson dá um exemplo que se confere em um guardanapo: dois caminhos idênticos, cada um com média 6. A média do maior é 6,89, quase 15% acima [@nicholson1971, p. 28-30]. O tamanho do erro cresce com o número de caminhos parecidos e com o desvio de cada um. Para $n$ caminhos independentes com a mesma curva normal, a média do maior fica acima da média comum por 0,56 desvio com dois, 0,85 com três, 1,16 com cinco e 1,54 com dez.

```svg alt="Barras que caem de 50% com um caminho para 25, 12,5, 6,3 e 3,1% com dois a cinco caminhos" legenda="Chance de tudo estar pronto no dia da média, quando cada caminho é simétrico e independente. A data que a PERT escreve não muda; a chance de cumpri-la, sim."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><rect x="52" y="50" width="44" height="150" rx="4" fill="#6aaeff"/><text x="74" y="42" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">50%</text><text x="74" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="120" y="125" width="44" height="75" rx="4" fill="#6aaeff"/><text x="142" y="117" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">25%</text><text x="142" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><rect x="188" y="162" width="44" height="38" rx="4" fill="#6aaeff"/><text x="210" y="154.5" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">12,5%</text><text x="210" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="256" y="181" width="44" height="19" rx="4" fill="#6aaeff"/><text x="278" y="173.1" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">6,3%</text><text x="278" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="324" y="191" width="44" height="9" rx="4" fill="#6aaeff"/><text x="346" y="182.7" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">3,1%</text><text x="346" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><path d="M36 200H384" stroke="#94a3b8" stroke-width="2.5"/><text x="210" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">caminhos paralelos iguais</text><text x="248" y="60" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">cada caminho tem 50%</text><text x="248" y="80" font-size="15" fill="#facc15" text-anchor="middle">de chance no dia da média</text></svg>
```

A correlação, vilã na seção anterior, aqui alivia. Se as duas unidades da clínica dividem a mesma pessoa e atrasam juntas, a chance de abrir até o dia 25 sobe de 28% para cerca de 33% quando a correlação entre os totais é 0,3, e para 38% quando é 0,6. No limite, com tudo colado, volta a 53%: dois caminhos que são sempre iguais formam um caminho só. **A mesma causa comum alarga a faixa de uma sequência e reduz a espera entre paralelos.** Quem ajusta a correlação "por segurança" precisa saber qual dos dois efeitos domina na sua rede.

## A conta exata é difícil em um sentido preciso
Se a média do maior é o que interessa, por que não calculá-la? Nicholson tentou em 1971, com um programa que guarda a curva inteira de cada evento e combina as curvas em série e em paralelo. Ele mostra que o resultado pode perder a forma das parcelas: duas curvas de um pico só, em paralelo, podem gerar uma de dois picos [@nicholson1971, p. 35-36].

O obstáculo tem nome. Jane Hagstrom provou em 1988 que calcular a chance de um projeto terminar até certa data, com durações independentes que assumem valores finitos, é um problema **#P-completo** [@mohring2001, p. 82]. A classe #P reúne problemas de contar soluções. Contar é pelo menos tão difícil quanto decidir se existe alguma, e não se conhece método que resolva esses problemas rapidamente em redes grandes.

A ideia da prova é bonita e cabe em um parágrafo. Imagine uma rede de estradas em que cada trecho pode estar interrompido, com certa chance. Calcular a probabilidade de ainda existir um caminho aberto da origem ao destino é um problema sabidamente difícil. Agora transforme cada trecho em uma tarefa: interrompido vira duração zero, aberto vira uma duração positiva escolhida para que todos os caminhos completos tenham o mesmo comprimento $L$. O projeto dura $L$ se, e só se, algum caminho estiver todo aberto. Quem soubesse calcular depressa a chance do prazo saberia calcular depressa a das estradas [@mohring2001, p. 83].

Möhring registra um canto em aberto: a dificuldade de calcular a **média**, quando as tarefas podem ter mais de dois valores, não estava resolvida [@mohring2001, p. 82]. E a pesquisa segue. Ei Ando mostrou em 2026 que o problema continua difícil mesmo quando todas as tarefas têm a mesma curva contínua e independente, e que ele fica tratável em redes de estrutura parecida com a de uma árvore [@ando2026].

Para a clínica, a notícia é tranquilizadora. "Difícil" se refere à resposta exata em redes grandes. Uma simulação com $n$ sorteios erra uma probabilidade por algo da ordem de $0{,}5/\sqrt n$. Com 40 mil, são 0,25 ponto percentual, qualquer que seja o tamanho da rede. A teoria explica por que ninguém vende uma fórmula exata, e por que sortear é uma escolha respeitável, e não preguiça.

## E se a curva estiver errada, quanto isso custa?
Roos e den Hertog transformaram a dúvida em conta. Em vez de testar outra curva, perguntaram: conhecidos o mínimo, a média e o máximo de cada tarefa, qual é a pior média possível para o projeto, entre **todas** as curvas? Aplicaram a 480 redes de teste com 30 tarefas. Quando cada duração podia passar da média em até 15%, o pior caso ficou em média menos de 1% acima da PERT, e sempre abaixo de 3% [@roos2021, p. 919 e 925]. Concluem que saber a média e os limites importa muito mais do que saber a forma da curva.

O resultado absolve a beta e deixa três ressalvas, que os próprios autores escrevem. As tarefas são supostas independentes. A média é suposta correta. E a faixa é estreita: de 95% a 115% da média. As tarefas da clínica vão de 50% a 217%. Quando os autores alargaram a faixa para 85% a 145%, a diferença cresceu mais ou menos na mesma proporção [@roos2021, p. 925].

Junte com o que vimos. **A forma da curva importa pouco quando a média está certa. A escolha da forma importa muito quando é ela que produz a média.** A PERT está no segundo caso: ninguém informa a média, a fórmula a inventa a partir do pico.

## Que dia prometer: a chance certa sai do custo de errar
A primeira passada deixou Helena diante de três datas e de uma pergunta: o que custa mais, pagar dias que sobraram ou ficar sem agenda? A pergunta tem resposta em forma de conta.

Seja $c_s$ o custo de cada dia que sobra e $c_f$ o de cada dia que falta. Se a data prometida é $d$ e o trabalho termina em $T$, o custo esperado é
$$ C(d) = c_s\,E[(d-T)^+] + c_f\,E[(T-d)^+] $$
em que $(\cdot)^+$ vale o que está dentro quando é positivo, e zero quando não é.

::: teorema A melhor data é um percentil
Para $T$ contínua, $C(d)$ é mínimo quando $\Pr[T \le d] = \dfrac{c_f}{c_s + c_f}$.
:::

::: demonstracao
Aumente $d$ em um dia muito pequeno, $\varepsilon$. Com chance $\Pr[T \le d]$, o trabalho já terminou e você paga $c_s\varepsilon$ a mais. Com chance $1 - \Pr[T \le d]$, ainda não terminou e você economiza $c_f\varepsilon$. A inclinação do custo é $c_s\Pr[T\le d] - c_f(1 - \Pr[T \le d])$. Ela começa negativa e só cresce com $d$. O mínimo está onde ela vale zero, o que dá a expressão.
:::

É a mesma conta de quem decide quantos jornais comprar de manhã sem saber quantos vai vender. Aplicada à Aroeira com números inventados: cada dia a mais do contrato antigo custa R\$ 400, e cada dia sem agenda, em remarcações e horas da recepção, R\$ 3.600. A chance certa é $3600/4000 = 90\%$. Pela simulação, isso cai perto do dia 31.

| Data prometida | Chance de cumprir | Custo esperado do erro |
|---|---|---|
| 21 | 18% | R\$ 15.600 |
| 25 | 53% | R\$ 6.800 |
| 31 | 91% | R\$ 3.200 |
| 32 | 94% | R\$ 3.300 |
| 36 | 99% | R\$ 4.500 |

Prometer o 21 custa quase cinco vezes o melhor. Entre 31 e 32 a diferença não paga a discussão. A curva é íngreme do lado curto e quase plana do lado longo, e isso é típico de quando faltar custa mais do que sobrar. **Na dúvida, erre para o lado barato.**

A média, 25, seria a escolha certa em um só tipo de caso: quando sobrar e faltar custam mais ou menos o mesmo. Usar a média por hábito é declarar essa igualdade sem perceber. A tabela também não inclui o que não tem preço. Se um dia sem agenda pode deixar alguém sem atendimento urgente, a decisão deixa de ser de custo, e a clínica precisa de um plano para o dia sem sistema, seja qual for a data.

## Onde gastar a próxima meia hora
As variâncias contam outra coisa útil: de onde vem a incerteza. Na clínica, a migração contribui com 11,1 dos 16,7, ou **dois terços** do total. As outras duas dividem o terço restante.

Suponha que uma tarde olhando os cadastros mostre poucas repetições, e o pior caso da migração caia de 26 para 16. A média dela passa de 12 para 10,3, e o desvio, de 3,3 para 1,7. O prazo de 95% do projeto vai de 31,7 para 28,1 dias. A mesma tarde gasta nas telas não chegaria perto disso.

Como as contribuições entram ao quadrado, uma tarefa com o dobro da faixa pesa quatro vezes mais. A lista das que merecem atenção é quase sempre curta. Em uma rede com paralelos, a conta muda: importa também com que frequência a tarefa cai no caminho mais longo, e a simulação informa isso. O valor de investigar antes de decidir é o tema de [aula:cone].

## O que se pode garantir quando as tarefas dependem umas das outras
Quase toda a teoria acima supõe independência. Dimitris Bertsimas, Karthik Natarajan e Chung Piaw Teo atacaram o caso geral: conhecidas as médias, as variâncias e as covariâncias das tarefas, e nada mais, qual é o maior atraso médio possível? Eles formulam a pergunta como um problema de otimização e observam que a versão exata esbarra em uma dificuldade computacional. Uma versão relaxada dá limites calculáveis, nos exemplos deles mais apertados do que os anteriores [@bertsimas2002, p. 1-3].

O número de condições do método cresce com o número de caminhos da rede [@bertsimas2002, p. 3], e caminhos se multiplicam depressa. É uma ferramenta de pesquisa. O que ela ensina a quem não vai usá-la é a pergunta: "o que eu consigo prometer com o que realmente sei?". A PERT responde à pergunta oposta, "o que eu prometeria se seis suposições fossem verdade?".

# quebre
## O teste mais duro da fórmula, refeito aqui
Em 1983, Donald Keefer e Samuel Bodily compararam receitas de três pontos. Tomaram 78 curvas beta de formas variadas, forneceram a cada receita os pontos exatos que ela pede e mediram o erro. A PERT original ficou entre as piores: erro médio de 41,7% na média e de 549% na variância. Uma receita nova, com os pontos de 5%, 50% e 95%, errou 0,02% e 0,46% [@keefer1983, p. 601-602]. O resumo diz que a PERT e o triângulo se saem mal, e é assim que o estudo costuma ser lembrado.

Um resultado dessa força pede para ser refeito. O programa abaixo usa a fórmula fechada das betas, sem sorteio.

```python rodar
FORMAS = [2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 30, 60]


def erros(p, q):
    n = p + q
    media, var = p / n, p * q / (n * n * (n + 1))
    provavel = (p - 1) / (n - 2)
    pert = (0 + 4 * provavel + 1) / 6
    return (
        abs(pert - media) / media,
        abs(1 / 36 - var) / var,
    )


def quadro(nome, formas):
    es = [erros(p, q) for p in formas for q in formas if p <= q]
    m = sum(e[0] for e in es) / len(es)
    v = sum(e[1] for e in es) / len(es)
    print(f"{nome:<22}{len(es):3}{m:9.1%}{v:9.0%}")


print(f"{'':<22}  n    média variância")
quadro("todas as formas", FORMAS)
quadro("formas até 6", [f for f in FORMAS if f <= 6])
```

A primeira linha reproduz o artigo. A segunda conta o resto da história. Quando se consideram só as 15 formas moderadas, com parâmetros até 6, o erro na média cai para 2,6%.

O que são as outras 63? Formas como a de parâmetros 2 e 60, em que a massa inteira se aperta perto do começo e o máximo teórico, em 1, praticamente nunca acontece. Nessas curvas, o pior caso exato não diz nada sobre o que é provável, e uma fórmula que o usa erra muito. **O estudo mede o estrago de pedir extremos absolutos.** Não mostra que o peso 4 erre 42% em uma tarefa comum.

As duas linhas ensinam coisas diferentes. Se a equipe entende "pior caso" como um máximo físico, a primeira linha é o risco. Se ela entende como "bem ruim, mas já vi acontecer", a tarefa cai perto da segunda, e o defeito passa a ser outro: o desvio sai pequeno. A variância erra 22% até nas formas moderadas.

Imran Khan, Eric Bickel e Robert Hammond voltaram ao assunto em 2023, comparando o triângulo e a PERT com outras curvas de mesmo intervalo e mesmo pico. Concluem que os erros são significativos, e que curvas definidas pela **mediana** se ajustam melhor do que as definidas pelo pico [@khan2023]. A mediana é também mais fácil de perguntar: "um valor em que metade das trocas terminaria antes e metade depois".

::: exemplo A receita que ganhou a comparação
Pergunte três valores: um que só 5% dos casos ficariam abaixo ($p_5$), o do meio ($p_{50}$) e um que só 5% passariam ($p_{95}$). A média aproximada é
$$ 0{,}185\,p_5 + 0{,}63\,p_{50} + 0{,}185\,p_{95} $$
Se Lia e Tomás dissessem 7, 11 e 20 para a migração, sairiam $1{,}30 + 6{,}93 + 3{,}70 = 11{,}9$ dias. A conta é tão curta quanto a da PERT, e a pergunta tem resposta que se pode conferir depois. Keefer e Bodily avisam que ela também se degrada em curvas muito assimétricas [@keefer1983, p. 603].
:::

## O que aparece quando alguém mede tarefas de verdade
A beta foi escolhida sem dados. Hoje há alguns.

**Atrasos em construção.** Alexei Vazquez e colegas juntaram 180 cronogramas, com cerca de 300 mil atividades concluídas e 100 mil atrasadas. O tamanho do atraso cresce em proporção à duração planejada. Descontados quatro fatores, o que sobra segue uma **lognormal**, a curva em que as causas se multiplicam em vez de se somar [@vazquez2024, p. 5-9]. Com menos fatores, o ajuste era rejeitado pelo teste estatístico; com os quatro, passou por pouco, e os autores dizem que não puderam excluir por completo o ajuste excessivo antes de um teste adicional. Eles trabalham em uma empresa que vende análise de cronogramas.

**Durações relatadas.** Mario Vanhoucke e Jordy Batselier usaram 83 projetos, quase todos de construção, com 5.068 atividades. A lognormal também se ajustou, e só depois de um cuidado revelador: retirar as atividades registradas como "no prazo". Conforme o critério, foram de 27% a 46% do total [@vanhoucke2019, p. 20-21]. Nenhuma curva contínua produz tanta coisa terminando exatamente no dia planejado.

Os autores explicam o acúmulo por dois hábitos. Um é o arredondamento. O outro é o **efeito Parkinson**: quem termina antes não avisa, ou usa o tempo que sobrou [@vanhoucke2019, p. 5]. Pense no que isso faz com a PERT. A soma supõe que o adiantamento de uma tarefa compensa o atraso de outra. Se os adiantamentos somem no registro e na agenda, só os atrasos viajam. A compensação que segurava o total desaparece.

**Durações de cirurgia.** Fora dos projetos, há uma área que mede duração há décadas, porque uma sala parada custa caro. David Strum, Jerrold May e Luis Vargas examinaram 40.076 cirurgias de um grande hospital universitário, separadas em 1.580 combinações de procedimento e anestesia. A lognormal descreveu os tempos melhor do que a normal. Eles também notam que arredondamento, mistura de casos diferentes e valores extremos podem fazer um teste rejeitar a curva certa [@strum2000].

A semelhança entre um canteiro e um centro cirúrgico sugere um mecanismo comum. Quando as causas de demora se multiplicam (um paciente mais grave *e* um equipamento que falha *e* uma equipe incompleta), o resultado tem ponta longa à direita. Quando elas se somam, a ponta é curta. A PERT trata cada tarefa como se houvesse um muro no pior caso.

::: limite O que essas medidas não alcançam
As duas primeiras são obras, com cronogramas detalhados e atividades repetidas. A troca de agenda de uma clínica pertence a outro mundo. E o que se mediu foi a razão entre realizado e planejado, em que o plano já traz os vícios de quem o fez. Não encontramos, nesta busca, um conjunto público em que três pontos tenham sido coletados antes e comparados com a duração real em centenas de tarefas de software.
:::

Lognormal ou beta, faz diferença? Nas pontas, sim. A beta tem um máximo, e depois dele a chance é zero. A lognormal não tem: atrasos enormes são raros e possíveis. Para o prazo de 50%, as duas quase concordam. Para o de 99%, a beta tranquiliza demais.

## Uma tese que comparou a PERT com outra coisa
Giuliani Garbi, em doutorado no Instituto Nacional de Pesquisas Espaciais, propôs uma técnica em que a variação da duração e a do custo se influenciam, e a testou na etapa de montagem, integração e testes do satélite CBERS-4. O planejado eram 151 dias; o realizado foram 189. A técnica nova apontou 219 como valor mais provável, e a PERT, 204. A tese conclui que a nova foi mais adequada nesse exemplo [@garbi2016, p. 165-175].

Leia a seção do método antes de aceitar. Para a PERT, os três pontos eram 151, 204 e 296 dias. O texto informa que as 500 amostras foram geradas com os valores **otimista e pessimista**, e obteve média de 223 e desvio de 41,6 [@garbi2016, p. 166-167].

Confira com o que você aprendeu. A fórmula da PERT dá média $(151 + 4 \times 204 + 296)/6 = 210{,}5$ e desvio $145/6 = 24{,}2$. Já uma curva que trata como iguais todos os valores entre 151 e 296 tem média 223,5 e desvio $145/\sqrt{12} = 41{,}9$. Os números da tese são os da segunda. O valor mais provável ficou de fora do sorteio. **O que perdeu a comparação foi uma curva achatada, e não a PERT.** A leitura é desta aula, feita sobre os números publicados.

O episódio não diminui a proposta, que tem outros testes. Ele mostra duas armadilhas para quem lê comparações. A primeira: verifique se o concorrente derrotado foi montado como o manual manda. A segunda: um único projeto não decide entre duas distribuições. Terminar em 189 é compatível com as duas, e com muitas outras. Para comparar previsões em forma de chance são precisos muitos casos.

## O trabalho que não está na rede
As seis escolhas falam das tarefas desenhadas. Boa parte do atraso vem das que não foram.

Tyson Browning, no MIT, organizou as fontes de incerteza de prazo em projetos aeroespaciais, a partir da literatura e de entrevistas. A duração de cada tarefa é uma delas. As outras são o número de voltas planejadas, o número de voltas **não** planejadas e o quanto a lista de tarefas está completa [@browning1998, p. 2-3]. A PERT cuida da primeira e supõe as demais resolvidas.

A suposição está no próprio desenho. A rede não tem ciclos: uma tarefa terminada nunca reabre. Soo-Haeng Cho tratou disso em dissertação no MIT, com um modelo que recebe três pontos por tarefa, como a PERT, e permite que o resultado de uma mande refazer outra. No exemplo de um avião não tripulado, com 14 tarefas, a duração média foi de 146,8 dias. Quando os mesmos três pontos passaram a ser lidos como 10% e 90%, em vez de mínimo e máximo, subiu para 152,2, e o desvio foi de 17,0 para 20,1 [@cho2001, p. 86-88].

Na clínica, a volta tem cara conhecida: a recepção, no treino, descobre que a tela não mostra o convênio, e a tela reabre. Nenhum valor entre 4 e 14 dias representava isso, porque a pergunta era sobre *fazer* a tela. Pergunte também: "que tarefa pronta poderia ser reaberta, e por quem?".

## O número que a pessoa não pode dizer
A técnica pressupõe que quem estima diga o que pensa. A primeira passada reconhece: "depende da franqueza de quem estima". Isso é uma relação de poder, e não um detalhe.

O pior caso é uma confissão. Dizer 26 dias quando a chefia espera 10 é admitir que os cadastros estão ruins, que alguém deixou assim, que talvez falte gente. Em um lugar onde más notícias custam caro, o pior caso virá baixo. Em um lugar onde todo prazo é cortado pela metade, virá inflado, como defesa. As duas distorções entram na fórmula com a mesma cara de dado.

O segundo movimento é o que se faz com a resposta. A média de 25 e o prazo de 32 costumam ter destinos diferentes. A direção ouve "25" e o escreve no contrato. Quando a data passa, a equipe é cobrada por ter estourado "a própria estimativa", embora ela tenha dito, na mesma folha, que passaria em quase metade das vezes. **Pedir três números e usar um transfere o risco para quem respondeu com honestidade.** Quem faz isso uma vez não recebe o pior caso na segunda.

Três cuidados reduzem o estrago. São proposta desta aula.

- O prazo que vai ao contrato é escolhido por quem paga a consequência, com a chance escrita ao lado.
- O pior caso de cada pessoa não sai da oficina com o nome dela.
- Um resultado acima da média e abaixo do prazo cauteloso não pede explicação de ninguém. Era metade do que se esperava.

## Um jeito de cobrar que não pune quem foi honesto
A estatística das previsões tem uma ferramenta para isso. Uma **regra de pontuação** é própria quando a pessoa obtém a melhor nota esperada dizendo exatamente o que acredita. Tilmann Gneiting e Adrian Raftery reuniram a teoria e mostram que existem regras próprias também para percentis e intervalos, e não só para probabilidades [@gneiting2007].

Para um percentil, a regra é a que Helena usou sem saber. Quem informa o valor que só 10% dos casos passariam recebe 1 ponto de perda por dia de sobra e 9 por dia de falta. Pelo teorema do percentil, da parte anterior, a perda média é a menor possível quando o valor dito é o verdadeiro ponto de 90%. Inflar custa. Encolher custa mais. Chutar baixo para agradar a chefia deixa de compensar.

A ideia tem limites sérios em uma equipe. Pontuar pessoas por previsão cria um jogo novo, e quem controla a execução pode atrasar o trabalho para acertar o número. O uso mais seguro é pontuar o **processo**, com os casos do ano inteiro somados e sem nome de ninguém, para saber se os prazos de 90% da organização são mesmo de 90%.

## Quem nem é chamado
Há ainda a distorção de quem não fala. Lia, da recepção, trouxe a informação que mudou o plano. Em muitas oficinas ela não estaria na sala, porque "é um assunto de tecnologia". A faixa da migração teria saído de 6 a 14, estreita e errada, com toda a aparência de consenso.

## "Da próxima vez, alguém faz o papel de pessimista"
A oficina de estimativa de um terminal de grãos, fictício, corre bem até a balança de caminhões. A sala fala em 12 dias se tudo ajudar, 15 no provável, 21 no pior caso. Noêmia, que cuida da manutenção, diz 45.

**Adauto, gerente:** Quarenta e cinco? Noêmia, você é sempre a pessimista.

**Noêmia:** Há dois anos a aferição oficial levou 28 dias para ser marcada. O terminal pesou caminhão na balança do vizinho.

**Adauto:** Foi azar.

**Renan, que conduz:** Com 21, a média é de 15,5 dias. Com 45, de 19,5. São quatro dias. Vale parar um minuto nesta linha.

No intervalo, Adauto procura Renan com uma proposta gentil. Ele percebeu que a frase saiu torta. "Da próxima vez, a gente sorteia quem faz o papel de pessimista. Assim ninguém fica marcado."

### O que cada um está protegendo
Adauto prometeu à cooperativa de caminhoneiros uma data antes da safra e carrega essa conversa sozinho. Quatro dias, para ele, são fila na rodovia. Noêmia já foi cobrada pelo atraso de dois anos atrás, que não dependia dela. Quem cala uma vez por cansaço não volta a contar a história. Renan quer a oficina seguinte cheia, e sabe que ninguém vai a um lugar em que levou um apelido.

A ideia do sorteio tem méritos. Tira o peso de uma pessoa, dá licença para discordar e faz os tímidos treinarem. Vale medi-la contra o que se sabe.

Charlan Nemeth e colegas compararam grupos com um dissidente de verdade e grupos com alguém escalado para discordar, o advogado do diabo. A discordância autêntica produziu mais e melhores soluções do que as três versões encenadas que testaram [@nemeth2001]. Em um estudo anterior, que o mesmo resumo descreve, a encenação parecia até reforçar a opinião inicial. Lemos o resumo, e eram grupos de laboratório, e não uma oficina de prazos. A direção faz sentido aqui: um papel sorteado traz um número grande. Noêmia traz um número grande **com um motivo que se pode conferir**.

### A escolha de Renan
| Caminho | Ganha | Perde |
|---|---|---|
| Sortear o pessimista | Ninguém é rotulado | A discordância vira teatro, e a de verdade ganha uma desculpa para calar |
| Recolher os números sem nome | Protege quem está embaixo na hierarquia | Um 45 sem história parece erro de digitação, e alguém o corta |
| Manter Noêmia e mudar a pergunta | O fato entra no plano | Todo mundo ali sabe de quem veio |

Ele fica com a terceira e tira o adjetivo da sala. A regra passa a ser: ninguém comenta a pessoa, e todo pior caso vem com "o que aconteceu da outra vez". Na folha que sai da oficina, a linha diz "45 dias: a aferição oficial já levou 28 para ser marcada". Sem nome, como pede a regra de cuidado que você leu acima.

Falta a parte que cabe a Adauto. Renan lhe diz em particular: "o seu prazo ficou melhor hoje, porque a gente sabe qual telefonema dar". Marcar a aferição nesta semana é barato. Adauto liga. Depois reabre a oficina com uma frase curta: "Noêmia, eu chamei de pessimismo o que era memória".

**O preço da escolha.** Adauto precisou dizer aos caminhoneiros "20 dias", e não "16". A cooperativa reservou outro terminal para a primeira semana. Se a aferição sair depressa, a cautela terá custado essa carga, e alguém vai lembrar disso.

::: exercicio O apelido e o número
Em uma reunião sua, alguém recebe o rótulo de "o otimista" ou "a do contra" logo depois de dizer um número. Você conduz. Escreva: a frase que diz na hora, a pergunta que faz sobre o número e a linha que vai para a folha.
:::
::: solucao
Na hora: "Vamos ficar no número". A pergunta: "o que você viu acontecer que dá esse valor?". Na folha: "melhor caso, 6 dias: em março, com o cadastro limpo, levou 6". Se não houver história, a linha diz "sem caso conhecido; conferir com quem fez da última vez".

**Correção, de 0 a 5.** Interrompe o rótulo sem dar bronca em público (1). Pede um acontecimento, e não uma justificativa (1). Trata do mesmo modo o número baixo e o alto (1). Registra o motivo, sem o nome (1). Transforma o motivo em uma providência ou em alguém a consultar (1).
:::

**Um degrau acima.** Quem é principal desconfia da oficina em que todos os piores casos são parecidos, e vai conversar com quem ficou quieto. Uma diretora procura a origem do rótulo. Se foi ela quem perguntou, três oficinas seguidas, "por que o seu número é sempre maior?", o apelido de Noêmia nasceu nela. E o dia em que Noêmia passar a dizer 21, como os outros, vai parecer progresso no painel.

## Quando a fórmula vira cerimônia
Há um uso da PERT em que nada disso importa, porque ninguém vai olhar. A planilha exige três colunas. A pessoa escreve o provável, tira 20% para o melhor, soma 20% para o pior. Com pontas simétricas, a média é o próprio valor provável: $(0{,}8m + 4m + 1{,}2m)/6 = m$. A organização gastou o tempo de todos para recalcular o número que já tinha.

O sinal aparece em uma olhada na planilha. **Se os três pontos têm sempre a mesma proporção, ninguém pensou no pior caso.** Na Aroeira, as pontas da migração são 4 e 16 dias, e o 16 tem uma história. Quando a história falta, a fórmula não acrescenta nada.

# agora
## Exercícios, da conta à decisão

::: exercicio 1. A conta e o que ela esconde
Uma biblioteca vai mudar o acervo de prédio. As três tarefas, em sequência e em dias: embalar (5, 8, 20), transportar (2, 3, 10), arrumar nas estantes (10, 12, 20). (a) Calcule a soma dos prováveis, a média PERT e o desvio do total. (b) Refaça a média com o triângulo. (c) Qual tarefa mais pesa na incerteza?
:::

::: solucao
(a) Prováveis: 8 + 3 + 12 = 23. Médias PERT: 57/6 = 9,5; 24/6 = 4; 78/6 = 13. Total 26,5. Desvios: 15/6 = 2,5; 8/6 = 1,33; 10/6 = 1,67. Variâncias: 6,25 + 1,78 + 2,78 = 10,81. Desvio do total: 3,29.
(b) Triângulo: 33/3 = 11; 15/3 = 5; 42/3 = 14. Total 30.
(c) Embalar, com 6,25 de 10,81, ou 58%.
A distância entre as duas fórmulas, 3,5 dias, é igual à distância entre a soma dos prováveis e a PERT. Quem apresenta 26,5 com uma casa decimal está sendo preciso sobre a parte menos segura.
:::

::: exercicio 2. Dois números para o mesmo projeto
Na mesma mudança, uma só equipe faz as três tarefas. Dê o prazo de 95% pela curva normal supondo independência e supondo que tudo atrasa junto. O que você escreveria no aviso ao público?
:::

::: solucao
Independentes: 26,5 + 1,645 × 3,29 = 31,9. Tudo junto: o desvio é 2,5 + 1,33 + 1,67 = 5,5, e o prazo, 26,5 + 9,0 = 35,5.
Com uma só equipe, a independência é difícil de defender: cansaço, chuva e uma pessoa doente afetam as três. Uma frase honesta: "a biblioteca reabre em até 36 dias; avisaremos no dia 20 se será antes". O segundo pedaço da frase vale tanto quanto o número, porque marca quando a previsão será revista.
:::

::: exercicio 3. O caminho que não era crítico
Um evento depende de dois caminhos independentes, com durações normais: o do local, com média 20 e desvio 1, e o da licença, com média 19 e desvio 4. A PERT diz que o caminho crítico é o do local e que a chance de terminar até o dia 20 é 50%. Calcule (a) a chance verdadeira; (b) com que frequência a licença é o caminho mais longo; (c) a chance até o dia 22.
:::

::: solucao
(a) É preciso que os dois terminem. Local até 20: 0,50. Licença até 20: a curva normal em $(20-19)/4 = 0{,}25$ dá 0,599. Produto: 0,30.
(b) A diferença entre licença e local tem média −1 e desvio $\sqrt{1+16} = 4{,}12$. A chance de ser positiva é a da normal acima de 0,243: 0,40.
(c) Local até 22: 0,977. Licença até 22: normal em 0,75, 0,773. Produto: 0,76. A PERT diria 98%.
O nome "crítico" fez a equipe vigiar o caminho mais longo na média. O que mais ameaça a data é o mais incerto. Em 4 de cada 10 vezes, quem manda é ele.
:::

::: exercicio 4. Prove a versão geral do peso
Mostre que, para uma beta de soma $s > 2$ com melhor caso $a$, provável $m$ e pior $b$, a média é $\dfrac{a + (s-2)m + b}{s}$. Use o resultado para dizer que peso a PERT deveria dar ao provável quando a equipe tem (i) muita e (ii) nenhuma confiança nele.
:::

::: solucao
Na régua de 0 a 1, o pico é $f = (\alpha-1)/(s-2)$, logo $\alpha = 1 + (s-2)f$. A média é $\alpha/s = (1 + (s-2)f)/s$. Em dias: $a + (b-a)\dfrac{1 + (s-2)f}{s}$. Como $f(b-a) = m - a$, isso é $\dfrac{sa + (b-a) + (s-2)(m-a)}{s} = \dfrac{a + (s-2)m + b}{s}$.
O peso do provável é $s-2$. Com $s=6$, é 4. (i) Quando $s$ cresce, a média vai para $m$: confiança total reduz a fórmula ao próprio palpite. (ii) Quando $s$ se aproxima de 2, o peso vai a zero e sobra $(a+b)/2$, o meio da faixa. Uma equipe sem confiança no provável deveria ignorá-lo. A PERT nunca faz a pergunta.
:::

::: exercicio 5. A melhor data
Um posto de saúde troca o sistema de vacinas. Cada dia de contrato antigo sobrando custa R\$ 200. Cada dia sem registro custa R\$ 1.800 em trabalho refeito. O total segue, aproximadamente, a curva normal com média 40 e desvio 6. (a) Que data minimiza o custo esperado? (b) E se o dia sem registro custasse R\$ 200? (c) O que a conta deixa de fora?
:::

::: solucao
(a) A chance certa é 1800/2000 = 90%. Na normal, 1,28 desvio acima da média: 40 + 1,28 × 6 = 47,7. Dia 48.
(b) 200/400 = 50%: o dia 40, a média.
(c) A segurança das pessoas. Uma criança vacinada duas vezes, ou deixada sem vacina por falha de registro, não cabe em R\$ 1.800. Antes de escolher a data, o posto precisa de um registro em papel testado para o dia sem sistema. A conta ordena opções aceitáveis. Ela não decide o que é aceitável.
:::

## Um caso de qualificação: a planilha que concorda com todo mundo
::: exercicio 6. O parecer
Uma cooperativa de crédito fictícia vai trocar o sistema de empréstimos. O escritório de projetos entregou à diretoria uma folha com este resumo:

- 212 tarefas, cada uma com três pontos, coletadas por formulário em dois dias.
- Média PERT do caminho crítico: 184 dias. Desvio: 5,1 dias.
- "Prazo com 95% de confiança: 192 dias. Contrato do sistema antigo: 200 dias. Risco baixo."

Você obteve quatro fatos a mais. Em 171 das 212 tarefas, o melhor caso é 80% do provável, e o pior, 120%. Há três caminhos com média acima de 178 dias. Uma mesma pessoa, a única que conhece o cálculo de juros, aparece em 61 tarefas espalhadas pelos três. Os dois últimos projetos da cooperativa, bem menores, terminaram 30% e 55% depois do previsto.

A diretoria pede um parecer de uma página até amanhã: renovar ou não o contrato antigo, que custa R\$ 9 mil por dia além dos 200? Ficar sem sistema custa cerca de R\$ 150 mil por dia. Números inventados.
:::

::: solucao Uma resposta defensável, comentada
**O que a folha mostra de verdade.** O desvio de 5,1 dias em 184 é 2,8%. Ele não veio de conhecimento. Veio de dividir o trabalho em muitas linhas e supor que são independentes. Se o caminho crítico tiver umas 70 tarefas parecidas, a mesma conta com correlação 0,3 entre elas multiplica o desvio por $\sqrt{1 + 69 \times 0{,}3} \approx 4{,}7$, e ele passa de 5 para cerca de 24 dias. O número 70 é suposição minha, e a primeira coisa a pedir.

**Os três pontos são um.** Em 171 tarefas, as pontas são ±20%. A média é o próprio provável, e ninguém pensou no pior caso. A coleta por formulário, em dois dias, explica o resultado.

**Os caminhos.** Três caminhos próximos, e só um entrou na conta. A data de 184 é um piso. A pessoa dos juros liga os três: uma ausência dela atrasa tudo, e isso é ao mesmo tempo o maior risco e o que tem tratamento mais curto.

**O passado.** Dois projetos não fazem estatística. Aplicados aqui, os atrasos de 30% e 55% apontariam para algo entre 239 e 285 dias. É a única evidência da folha inteira que não é palpite.

**A decisão.** O custo de faltar é cerca de 17 vezes o de sobrar. A chance certa é $150/159 \approx 94\%$. Nada na folha sustenta que 200 dias cubram 94% dos casos. Recomendo negociar já uma extensão com preço por dia e saída a qualquer momento, em vez de um pacote fechado. Se for preciso escolher um número hoje, 80 dias a mais custam no máximo R\$ 720 mil, o equivalente a menos de cinco dias sem sistema.

**O que faria mudar de ideia.** Em duas semanas: refazer os três pontos só das 15 tarefas de maior faixa, com conversa; ensinar a segunda pessoa a fazer o cálculo de juros; simular os três caminhos com uma causa comum. Se o ponto de 94% cair abaixo de 215, reduz-se a extensão.

**Outra resposta que se sustenta:** renovar por 60 dias e preparar uma operação manual de emergência para os empréstimos mais críticos. É preferível se essa operação for viável, porque ela baixa o custo de faltar, e com ele a chance necessária.

**O que não se sustenta:** escrever "192, risco baixo" com uma ressalva no rodapé.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Desvio | "Parece baixo" | Aponta a independência | Quantifica o efeito da correlação e diz o que supôs |
| Entradas | Aceita os três pontos | Nota o ±20% repetido | Liga o padrão ao modo de coleta |
| Rede | Só o caminho crítico | Cita os três caminhos | Mostra que a pessoa comum muda os dois efeitos |
| Decisão | "Fazer mais análise" | Recomenda renovar | Usa a razão de custos, dá preço e condição de revisão |
| Pessoas | Culpa quem preencheu | Neutro | Propõe tirar o peso de uma pessoa só, sem exposição |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em equipes de software, os três pontos coletados por conversa cobrem a duração real com mais frequência do que os coletados por formulário?

**Método.** Sorteie, em cada equipe participante, metade das tarefas de um ciclo para cada modo. Nos dois, peça o ponto de 10% e o de 90%, com a mesma redação. Registre o critério de "pronto" antes. Oito equipes com 25 tarefas cada dão 200 tarefas.

**Medidas.** A fração de tarefas dentro do intervalo, a largura relativa do intervalo e a perda por percentil, com peso 1 para sobra e 9 para falta. A terceira resume as outras duas: um intervalo enorme cobre tudo e perde na largura.

**Análise.** Diferença entre modos dentro de cada equipe, com intervalo de confiança que respeite o agrupamento. Com 100 tarefas por modo, uma cobertura de 60% tem margem de uns 10 pontos: só diferenças grandes aparecerão. Escreva isso no protocolo.

**Ameaças.** Quem estima também executa, e pode ajustar o trabalho ao número. A mesma equipe aprende com o primeiro modo e leva a lição ao segundo. Tarefas que mudam de escopo precisam de regra definida antes de olhar os dados.

**Ética.** Nenhum resultado individual vai à chefia. A participação é voluntária, e as equipes recebem os próprios dados.

# lembrar
## O que está em disputa hoje
**A beta importa?** Keefer e Bodily dizem que a fórmula está entre as piores [@keefer1983]. Roos e den Hertog dizem que a forma da curva quase não pesa [@roos2021]. Os dois estão certos sobre perguntas diferentes. O primeiro mede o erro de *deduzir* a média a partir do pico e dos extremos. O segundo supõe a média conhecida. A briga se resolve trocando a pergunta feita à equipe: peça a mediana e dois percentis, e a forma volta a pesar pouco. É também o que sugere o trabalho de Khan e colegas [@khan2023].

**Ponta curta ou ponta longa?** As medidas em obras e em cirurgias favorecem curvas sem máximo [@vazquez2024; @strum2000]. Uma beta com limite duro é otimista exatamente nos casos raros que quebram contratos. Contra a lognormal pesa que ninguém consegue explicar a uma recepcionista o que é o desvio do logaritmo. Um meio-termo usado na prática é manter três pontos na conversa e ajustar a curva depois, longe da mesa.

**Dá para medir a dependência?** O guia do governo dos Estados Unidos aconselha usar alguma correlação [@gao2020]. Quase nenhum time tem dado para estimá-la. A alternativa defendida nesta aula é nomear as causas comuns, em vez de adivinhar um coeficiente: "se Lia adoecer, as três tarefas ganham cinco dias". Uma causa com nome pode entrar na simulação e, melhor, pode ser evitada.

**A PERT ainda faz sentido quando existe simulação em qualquer computador?** Como cálculo, pouco. Como roteiro de conversa e como conta de guardanapo para uma sequência curta, sim. A clínica chegou a 32 dias em dez minutos; a simulação, a 32,5.

## Três perguntas abertas e como investigar cada uma
::: aberto Até onde vai a dificuldade da conta?
**Por que está aberta:** Möhring registrou que a complexidade de calcular a duração média, no caso geral, não estava resolvida [@mohring2001, p. 82]. Ando estendeu a dificuldade para curvas contínuas iguais e achou uma classe de redes em que a conta é viável [@ando2026].
**Método:** medir, em cronogramas reais, o parâmetro de estrutura que torna a conta tratável, chamado largura arbórea.
**Dado:** redes de precedência públicas, sem nomes de pessoas.
**Ameaça:** cronogramas exportados de ferramentas trazem ligações artificiais.
**O que mudaria a conclusão:** se a largura das redes reais for pequena, métodos exatos podem substituir o sorteio.
:::

::: aberto Os três pontos melhoram decisões, ou só números?
**Por que está aberta:** as comparações que lemos medem o erro da média, da variância ou a cobertura do intervalo. No caso da ponte rolante, a previsão foi boa e a decisão não mudou [@vieira2011, p. 40].
**Método:** experimento em que gestores decidem um prazo com a média, com a faixa ou com a tabela de custos por data.
**Dado:** o custo da decisão tomada, calculado depois com a duração sorteada.
**Ameaça:** decisões de laboratório não têm chefe nem multa.
**O que mudaria a conclusão:** se a tabela de custos melhorar a decisão mesmo com entradas ruins, o esforço deveria ir para ela, e não para a fórmula.
:::

::: aberto Quanto do adiantamento chega ao fim?
**Por que está aberta:** Vanhoucke e Batselier precisaram separar de um quarto a quase metade das atividades, registradas no prazo exato [@vanhoucke2019, p. 20-21]. Não se sabe quanto disso é registro arredondado e quanto é tempo realmente gasto.
**Método:** comparar a data declarada com rastros automáticos, como a última alteração em um documento da tarefa.
**Dado:** projetos de software abertos, onde os dois registros existem.
**Ameaça:** um rastro digital não prova que o trabalho acabou, e vigiar pessoas não é aceitável. Trabalhe com totais por projeto.
**O que mudaria a conclusão:** se o adiantamento se perde de verdade, somar variâncias subestima o prazo mesmo com tarefas independentes.
:::

## Leve isto para a segunda-feira
Na próxima vez que uma planilha de três colunas aparecer, leve seis perguntas:

1. "Pior caso" quer dizer o quê? Em cada 10 vezes, quantas passariam dele?
2. Qual é a história por trás do pior caso da tarefa mais larga?
3. O que atrasaria duas destas tarefas ao mesmo tempo?
4. Quantos caminhos têm quase o mesmo comprimento?
5. Quanto custa um dia a mais e quanto custa um dia a menos? A chance que queremos sai daí.
6. Onde vamos anotar estes números, para conferir daqui a seis meses?

**Quando não usar.** Quando existe histórico de trabalho parecido, comece por ele. Quando as pontas serão preenchidas por formulário, economize o tempo de todos. Quando a data já foi decidida e a conta servirá para justificá-la, diga isso em voz alta: a PERT empresta casas decimais a qualquer resposta. E quando houver vários caminhos ou uma pessoa em todas as tarefas, use os três pontos para conversar e uma simulação para calcular.
