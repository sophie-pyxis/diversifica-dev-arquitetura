# ideia
## Três etapas, três perguntas que não se substituem
A primeira passada deu uma pergunta a cada etapa: a sombra pergunta se funciona, o canário se é seguro, e o teste A/B se faz diferença. Falta dizer por que uma etapa não responde à pergunta da outra. A causa é uma só: **muda o que se consegue observar**.

Chame de $f(x)$ a decisão do modelo atual para o caso $x$, e de $g(x)$ a do novo. As duas valem 0 ou 1: visitar ou não, conferir ou não. Chame de $Y(1)$ o que aconteceria se alguém agisse no caso, e de $Y(0)$ o que aconteceria se ninguém agisse. Só um dos dois acontece de verdade.

::: definicao O que cada etapa mede
- **Sombra.** Para todo caso, vê $f(x)$ e $g(x)$. Só vê o resultado de $f$, porque é $f$ que age.
- **Canário.** Em uma parte pequena dos casos, $g$ age. Vê se algo quebra ou piora muito ali.
- **Teste A/B.** Um sorteio decide quem age, $f$ ou $g$. Vê a diferença média de resultado entre os dois lados.
:::

A definição já contém o aviso principal. Na sombra, o modelo novo **fala e não age**. Tudo o que depende de alguém ter agido fica de fora.

Dezoito pessoas que põem modelos em produção foram entrevistadas por Shreya Shankar e colegas. Cada empresa dava nomes próprios às etapas (canário, sombra, A/B) e costumava ter de uma a quatro. O artigo registra o mesmo limite: em produtos em que a pessoa reage à previsão, como os de recomendação, não dá para avaliar o modelo em sombra, porque ninguém interage com a resposta que não vê [@shankar2022, p. 6].

## Quando a sombra responde tudo, e quando não responde
Há problemas em que o resultado chega de qualquer jeito. Um modelo prevê a chuva de amanhã. Chova ou faça sol, a resposta aparece, não importa o que o modelo disse. Nesse caso a sombra é quase um exame completo.

Há problemas em que a ação **cria** o rótulo. Uma equipe só descobre se havia vazamento na rua se for até lá. Um banco só descobre se a pessoa pagaria se emprestar. A aula de tráfego-sombra, [aula:sombra], apresenta esse segundo grupo pelo nome que Himabindu Lakkaraju e colegas lhe deram, o de rótulos seletivos [@lakkaraju2017]. Aqui vamos medir o tamanho do buraco.

| pergunta sobre o seu problema | se sim | se não |
|---|---|---|
| o resultado aparece mesmo quando ninguém age? | a sombra mede acerto | a sombra mede divergência |
| a ação muda o resultado? | é preciso agir para saber | o rótulo serve para os dois modelos |
| a pessoa vê a previsão e reage a ela? | só canário e A/B mostram | a sombra cobre mais |
| o modelo disputa vaga, equipe ou estoque? | um caso interfere no outro | cada caso conta sozinho |

Responda às quatro antes de marcar a data da sombra. Elas dizem o que você poderá afirmar no fim.

## Um caso para a aula inteira
A Águas do Cerro é uma companhia de água **fictícia**, e todos os números dela são inventados. Suas equipes de campo fazem 200 visitas por semana em busca de vazamentos escondidos. A lista de endereços sai de uma regra antiga, que olha pressão e reclamações. Naíma treinou um modelo novo, que olha o consumo da madrugada, quando quase ninguém usa água.

O modelo rodou em sombra por quatro semanas. Ele escreveu a sua lista de 200 endereços por semana, e as equipes continuaram seguindo a antiga.

| endereços em 4 semanas | quantos | vazamentos achados |
|---|---|---|
| nas duas listas | 520 | 182 (35%) |
| só na lista antiga | 280 | 58 (20,7%) |
| só na lista nova | 280 | ninguém visitou |

A última célula é a aula. O modelo novo pode ser ótimo ou péssimo, e **nenhuma linha da tabela diz qual**.

```svg alt="Duas listas de 800 endereços. 520 são comuns, com 35 por cento de acerto. 280 são só da antiga, com 20,7 por cento. 280 são só da nova, e ninguém os visitou" legenda="A parte comum não ajuda a escolher. A decisão depende dos dois blocos de fora, e um deles está vazio."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><rect x="20" y="52" width="250" height="62" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><rect x="130" y="130" width="250" height="62" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><rect x="130" y="40" width="140" height="164" rx="8" fill="#34d399" opacity=".14"/><path d="M130 40V204M270 40V204" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="20" y="32" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">lista antiga</text><text x="380" y="222" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">lista nova</text><text x="75" y="80" font-size="20" text-anchor="middle" fill="#6aaeff" font-weight="700">280</text><text x="75" y="102" font-size="15" text-anchor="middle" fill="#e6edf3">20,7% certos</text><text x="200" y="80" font-size="20" text-anchor="middle" fill="#34d399" font-weight="700">520</text><text x="200" y="102" font-size="15" text-anchor="middle" fill="#e6edf3">35% certos</text><text x="200" y="158" font-size="20" text-anchor="middle" fill="#34d399" font-weight="700">520</text><text x="200" y="180" font-size="15" text-anchor="middle" fill="#e6edf3">35% certos</text><text x="325" y="158" font-size="20" text-anchor="middle" fill="#fb8b8b" font-weight="700">280</text><text x="325" y="180" font-size="15" text-anchor="middle" fill="#fb8b8b">ninguém foi</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">em verde, os endereços das duas listas</text></svg>
```

## O que fica nas aulas vizinhas
A cópia de pedidos entre sistemas, os vazamentos de efeito e a comparação com um programa antigo estão em [aula:sombra]. A regra que manda avançar ou voltar quando se olha o resultado toda hora está em [aula:gateonda]. Quem deve entrar primeiro está em [aula:coorte]. O preço de esperar tem conta própria em [aula:atrasocusto]. Por que a nota de laboratório some em produção é assunto de [aula:offon]. Aqui ficam três perguntas: o que a sombra consegue provar, quanto tempo ela pede e o que dizer a quem quer pular a etapa.

# imagine
## O que a coxia mostra e o que ela esconde
**Onde acerta.** Na coxia, a substituta diz as falas ao mesmo tempo que a titular. Se ela esquece uma cena, a companhia descobre sem estragar a noite de ninguém. Esse é o melhor uso da sombra: achar o defeito grosseiro, barato e cedo.

**Onde engana.** No teatro, o texto é o mesmo para as duas. Na coxia dá para saber qual fala estava certa. Em muitos sistemas, quando os dois modelos discordam, ninguém sabe quem acertou. É como se a substituta seguisse outra peça e o público só tivesse visto a primeira.

**O que esconde.** A titular **divide o palco** com outras pessoas. Elas ajustam o passo, a pausa e a voz ao jeito dela. A substituta pode saber tudo e, no primeiro dia, esbarrar em todo mundo. A sombra não mostra esse esbarrão. Em um serviço, ele aparece como a equipe que não entende a lista nova, o caminho mais longo entre duas visitas ou o telefone que toca mais.

Existe ainda um detalhe que a coxia ensina. Se a titular ouve a substituta e muda uma fala, o ensaio deixou de ser ensaio. Quem trabalha com o modelo atual não deve ver a resposta do novo enquanto a comparação durar.

# preveja
## "Concordam em 99%" pode esconder metade dos acertos perdidos
Pergunte a uma sala: os dois modelos concordam em 99,1% dos casos, dá para trocar? Quase todo mundo diz que sim. Faça a conta em um caso raro.

São 10.000 endereços, e só 300 têm vazamento. O modelo atual aponta 180 deles, todos certos. O novo aponta 90 desses 180 e mais nenhum. Os dois discordam em 90 endereços de 10.000, ou 0,9%. A concordância é de **99,1%**, e o modelo novo perdeu **metade** do que o antigo achava.

A concordância é alta porque os dois dizem "não" quase sempre. Quando o caso importante é raro, conte a divergência **dentro** dele: dos 180 que um apontou, quantos o outro também aponta? A resposta, 50%, encerra a conversa. O efeito da raridade sobre qualquer porcentagem está em [aula:taxabase], e a tabela dos quatro tipos de acerto e erro, em [aula:confusao].

## "Mais tempo resolve" só vale para algumas dúvidas
O segundo palpite é que toda dúvida diminui com a espera. Na Águas do Cerro, depois de quatro semanas, ninguém sabe quantos dos 280 endereços da lista nova tinham vazamento. Depois de doze semanas, ninguém saberá quantos dos 840. O número de casos triplica, e a ignorância continua inteira.

O motivo é que existem dois tipos de incerteza. Uma vem de ter visto poucos casos: essa encolhe com o tempo. A outra vem de **nunca olhar para certo lado**: essa não encolhe. A próxima parte demonstra isso, e a prova se confere no papel.

Antes de pedir mais semanas, diga em voz alta: "o que vamos saber na sexta semana que não sabemos hoje?". Se a resposta for "a mesma coisa, com mais linhas", a sombra acabou.

## "O modelo está errando" costuma ser o encanamento
O terceiro palpite é sobre a causa. Quando a nota cai em produção, a equipe culpa o modelo e pede para treinar de novo.

Na Universidade da Califórnia em São Francisco, um modelo para prever lesão nos rins depois de cirurgia tinha acertado 88,4% em casos guardados. Em janeiro de 2025 ele começou uma avaliação silenciosa, com 1.108 cirurgias. O acerto caiu para 82,9%. A equipe comparou os dados e viu que **17 das 30 variáveis** chegavam com muitos vazios. O programa que buscava os dados estava mal especificado. Com ele corrigido, em fevereiro, o acerto foi a 87,2% [@elia2026, p. 9].

Faltava uma parte. Um grupo pequeno concentrava os alarmes falsos. Lendo 31 prontuários, um a um, a equipe viu que 21 daqueles pacientes nem deveriam ter entrado na previsão [@elia2026, p. 10]. Ninguém treinou o modelo de novo: consertaram a busca e a regra de quem entra.

É um hospital só, contado por quem fez o método. Mesmo assim, mostra o que a sombra faz de melhor. **Ela examina o caminho inteiro do dado, com o dado de hoje.** Um teste com dados guardados não passa por ali.

# rodar
## Só a discordância decide
Volte à tabela da Águas do Cerro. As duas listas têm 800 endereços em quatro semanas, e 520 aparecem nas duas. Esses 520 rendem o mesmo com qualquer modelo. Eles são 65% do trabalho e não ajudam a escolher.

::: teorema A diferença mora nos casos disputados
Dois modelos escolhem $n$ casos cada um, e $d$ casos de cada lista não estão na outra. Se $p_g$ é a taxa de acerto nos casos que só o novo escolheu, e $p_f$ a dos que só o antigo escolheu, a diferença entre as taxas de acerto das duas listas é
$$ \frac{d}{n}\,(p_g - p_f). $$
:::

::: demonstracao
Sejam $c$ os acertos nos $n-d$ casos comuns. A lista nova acerta $c + d\,p_g$ em $n$ casos, e a antiga, $c + d\,p_f$. Subtraia e divida por $n$: os $c$ se cancelam, e sobra $d\,(p_g - p_f)/n$.
:::

Duas consequências práticas. Se as listas quase coincidem, a troca muda pouco, e nem vale uma discussão longa. Se divergem muito, toda a pergunta cabe em uma frase: **os endereços que só o novo escolheu têm mais vazamentos do que os que só o antigo escolheu?**

## O que quatro semanas de sombra autorizam a dizer
O programa calcula o pior e o melhor caso possíveis para o modelo novo, sem inventar nada sobre os endereços que ninguém visitou.

```python rodar
ambos = {"visitas": 520, "vazamentos": 182}
so_antigo = {"visitas": 280, "vazamentos": 58}
so_novo = 280
total = ambos["visitas"] + so_antigo["visitas"]

antigo = ambos["vazamentos"] + so_antigo["vazamentos"]
print(f"antigo: {antigo / total:.1%}")
for nome, achados in [("pior caso", 0), ("melhor caso", so_novo)]:
    novo = ambos["vazamentos"] + achados
    print(f"novo, {nome}: {novo / total:.1%}")
corte = so_antigo["vazamentos"] / so_antigo["visitas"]
print(f"o novo ganha se acertar mais de {corte:.1%}")
print("dos endereços que ninguém visitou")
```

O antigo acerta 30%. O novo acerta entre 22,8% e 57,8%. A sombra não consegue dizer se ele é melhor. O programa, porém, entrega algo valioso: o **corte**. A pergunta "o modelo é bom?" virou "ele passa de 20,7% nos endereços disputados?".

```svg alt="Régua de 0 a 60 por cento. O modelo antigo é uma linha em 30 por cento. O novo é uma faixa de 22,8 a 57,8 por cento, que contém a linha" legenda="Enquanto a faixa contiver a linha azul, a sombra não escolhe. Mais semanas não a estreitam."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><path d="M40 150H372" stroke="#94a3b8" stroke-width="2"/><path d="M40 146v8" stroke="#94a3b8" stroke-width="2"/><text x="40" y="174" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><path d="M144 146v8" stroke="#94a3b8" stroke-width="2"/><text x="144" y="174" font-size="15" text-anchor="middle" fill="#a9b7c6">20%</text><path d="M248 146v8" stroke="#94a3b8" stroke-width="2"/><text x="248" y="174" font-size="15" text-anchor="middle" fill="#a9b7c6">40%</text><path d="M352 146v8" stroke="#94a3b8" stroke-width="2"/><text x="352" y="174" font-size="15" text-anchor="middle" fill="#a9b7c6">60%</text><rect x="158.3" y="92" width="182" height="26" rx="6" fill="#facc15" opacity=".35"/><path d="M158.3 86v38M340.3 86v38" stroke="#facc15" stroke-width="4"/><text x="269.15" y="111" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">novo: não se sabe</text><text x="152.3" y="111" font-size="15" text-anchor="end" fill="#facc15">22,8%</text><text x="346.3" y="111" font-size="15" text-anchor="start" fill="#facc15">57,8%</text><path d="M196 44V146" stroke="#6aaeff" stroke-width="3" stroke-dasharray="6 5"/><text x="196" y="34" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">antigo: 30%</text><text x="200" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">vazamentos por visita</text></svg>
```

::: teorema Mais sombra não estreita a faixa
Se os casos que só o novo escolheu nunca recebem ação, a taxa de acerto do novo, dada qualquer quantidade de dados da sombra, fica em uma faixa de largura $d/n$. Existem dois mundos com os mesmos dados de sombra, um em que o novo é o melhor e outro em que é o pior, sempre que $0 < p_f < 1$.
:::

::: demonstracao
Os dados da sombra são as listas e os resultados dos casos que o antigo escolheu. Construa o mundo A, em que todo caso escolhido só pelo novo é um acerto, e o mundo B, em que nenhum é. Nos dois, as listas e os resultados observados são idênticos, porque ninguém agiu naqueles casos. No mundo A, $p_g = 1$; no B, $p_g = 0$. A taxa do novo é $(c + d)/n$ em A e $c/n$ em B, e a distância entre as duas é $d/n$. Pelo teorema anterior, a diferença entre os modelos é positiva em A, porque $1 > p_f$, e negativa em B, porque $0 < p_f$. Nenhum método que só use os dados da sombra distingue os mundos, porque os dados são os mesmos.
:::

A largura é $280/800 = 35$ pontos. Ela depende da **fração** de disputa, e não do número de semanas. Rode a sombra por um ano e a faixa terá 35 pontos, se as listas continuarem divergindo na mesma proporção. É a conta que a diretora vai adorar daqui a pouco, e com razão.

## Quando o rótulo vem sozinho, a sombra é o exame mais barato que existe
O outro lado da moeda merece a mesma atenção. Suponha um problema em que o resultado aparece de qualquer jeito, como prever se a entrega chega no prazo. Os dois modelos respondem aos **mesmos** casos. Isso vale muito.

::: teorema Por que comparar nos mesmos casos economiza
Sejam $\delta$ a diferença verdadeira entre as taxas de acerto e $d$ a fração de casos em que um modelo acerta e o outro erra. Com $n$ casos sorteados e respondidos pelos dois, a variância da diferença observada é $(d - \delta^2)/n$.
:::

::: demonstracao
Em cada caso, defina $D = 1$ se só o novo acerta, $-1$ se só o antigo acerta e $0$ nos demais. A média de $D$ é $\delta$. O quadrado $D^2$ vale 1 exatamente nos casos em que um acerta e o outro erra, e sua média é $d$. A variância de $D$ é $d - \delta^2$, e a da média de $n$ casos independentes é essa quantidade dividida por $n$.
:::

Quinn McNemar publicou em 1947 as fórmulas para julgar a diferença entre duas proporções medidas nos mesmos casos [@mcnemar1947]. Ponha números: o antigo acerta 85%, o novo 88%, e em 7% dos casos um acerta e o outro erra. Para ter 80% de chance de perceber a diferença, com 5% de risco de alarme falso, são necessários cerca de **600 casos** na sombra. Em um teste com dois grupos separados de pessoas, seriam cerca de **2.030 em cada grupo**.

Evan Miller recomenda o mesmo cuidado para modelos de linguagem: compare pergunta por pergunta, e não uma média contra a outra, porque o ganho de precisão vem de graça [@miller2024, p. 7-8].

## A semana verde parece sempre pior
Há uma armadilha de calendário. Parte dos vazamentos se confirma no dia, e parte pede escavação. Suponha que 40% se confirmem na própria semana, 30% na seguinte e 30% na outra. O programa mostra o que se vê na sexta semana, com uma taxa verdadeira de 30% em todas.

```python rodar
VISITAS, VERDADE = 100, 0.30
CONFIRMA = [0.4, 0.3, 0.3]


def visto(idade):
    parte = sum(CONFIRMA[: idade + 1])
    return VISITAS * VERDADE * parte


hoje = 6
for semana in range(1, hoje + 1):
    achados = visto(hoje - semana)
    print(f"semana {semana}: {achados:.0f} em {VISITAS}")
novas = visto(0) + visto(1)
print(f"duas últimas semanas: {novas / 200:.1%}")
velhas = sum(visto(hoje - s) for s in range(1, 5))
print(f"semanas maduras: {velhas / 400:.1%}")
```

A taxa **parece** cair para 16,5%, e nada mudou. Quem compara o modelo novo, recém-ligado, com o histórico completo do antigo vai reprovar um bom modelo. Em publicidade o problema é conhecido como retorno atrasado: um clique que ainda não virou compra entra como negativo, e a mistura de rótulos do treino deixa de ser a do uso [@yasui2020, p. 1].

A defesa é uma regra de higiene: **compare idades iguais**. Ou espere a semana amadurecer, ou olhe os dois modelos com a mesma idade de rótulo. E nunca encerre um teste na semana em que ele começou a ficar ruim ou bom, sem verificar a idade dos dados.

# linhas
## Quanto tempo esperar: quatro relógios, e vale o mais lento
"Uma semana em sombra" aparece na decisão da loja porque ela precisava de um número. De onde ele deveria sair? De quatro relógios que correm ao mesmo tempo.

| relógio | pergunta | na Águas do Cerro |
|---|---|---|
| **amostra** | quantos casos disputados preciso ver? | 150 por lado |
| **ciclo** | que semana diferente ainda não apareceu? | um fim de mês e uma chuva forte |
| **rótulo** | quanto tempo até o resultado amadurecer? | 2 semanas |
| **raro** | que caso grave pode não aparecer? | hospital e escola: 3 por mês |

A espera é a soma do rótulo com o maior entre amostra e ciclo:
$$ T = \max(T_{\text{amostra}},\ T_{\text{ciclo}}) + T_{\text{rótulo}}. $$

```svg alt="Quatro barras em semanas. Amostra, 4,3. Ciclo, 5. Rótulo, 2, começando depois do ciclo. Raro, tracejada, sem caber" legenda="A decisão sai na semana 7: a barra mais longa entre amostra e ciclo, mais o amadurecimento do rótulo. O caso raro se resolve por outro caminho."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><path d="M112 24V206" stroke="#263241" stroke-width="1.5"/><text x="112" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><path d="M150 24V206" stroke="#263241" stroke-width="1.5"/><text x="150" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><path d="M188 24V206" stroke="#263241" stroke-width="1.5"/><text x="188" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><path d="M226 24V206" stroke="#263241" stroke-width="1.5"/><text x="226" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><path d="M264 24V206" stroke="#263241" stroke-width="1.5"/><text x="264" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><path d="M302 24V206" stroke="#263241" stroke-width="1.5"/><text x="302" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><path d="M340 24V206" stroke="#263241" stroke-width="1.5"/><text x="340" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><path d="M378 24V206" stroke="#263241" stroke-width="1.5"/><text x="378" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><text x="100" y="54" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">amostra</text><rect x="112" y="34" width="163.4" height="28" rx="6" fill="#6aaeff" opacity=".75"/><text x="100" y="98" font-size="15" text-anchor="end" fill="#c084fc" font-weight="700">ciclo</text><rect x="112" y="78" width="190" height="28" rx="6" fill="#c084fc" opacity=".75"/><text x="100" y="142" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">rótulo</text><rect x="302" y="122" width="76" height="28" rx="6" fill="#facc15" opacity=".75"/><text x="100" y="186" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">raro</text><rect x="112" y="166" width="266" height="28" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="245" y="186" font-size="15" text-anchor="middle" fill="#fb8b8b">não cabe na espera</text><text x="245" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">semanas</text></svg>
```

O quarto relógio fica fora da fórmula de propósito. Se um caso grave aparece três vezes por mês, juntar 60 deles levaria vinte meses. **Caso raro não se resolve com espera.** Separe os casos raros do passado, monte outros à mão e rode o modelo neles antes de ligar qualquer coisa. O conjunto de casos críticos é assunto de [aula:golden], e a regra que os trata sem perdão está em [aula:promoverml].

O erro comum é usar só o primeiro relógio. Uma loja com muito tráfego junta 600 casos em uma hora. Uma hora de terça-feira não contém o sábado, o dia do pagamento nem a promoção.

## Os 150 por lado, passo a passo
De onde saiu o 150? A lista antiga acerta 20,7% nos endereços disputados. Naíma acha que a nova acerta uns 35% ali. Para ter 80% de chance de perceber essa diferença, com 5% de risco de engano:
$$ n = \frac{(1{,}96 + 0{,}84)^2\,\bigl[0{,}35 \times 0{,}65 + 0{,}207 \times 0{,}793\bigr]}{(0{,}35 - 0{,}207)^2} \approx 150. $$

O número que manda é o de baixo, e ele está ao quadrado. Se a diferença esperada cair pela metade, o tamanho da amostra quadruplica. Por isso a pergunta mais útil a quem decide é: **que diferença faria você trocar?** Quem responde "qualquer uma" está pedindo um teste sem fim.

## A saída: sortear as vagas disputadas
A sombra parou de ensinar, e trocar tudo na segunda assusta. Há um caminho no meio. Os 130 endereços por semana que estão nas duas listas seguem normais. Sobram 70 vagas disputadas. Um sorteio dá 35 à lista nova e 35 à antiga.

::: teorema O sorteio corrige o que a sombra não via
Sorteie cada caso disputado para receber ação com probabilidade $e > 0$, sem olhar mais nada. Some os acertos dos casos sorteados e divida por $e$. Em média, essa soma é o total de acertos que haveria se todos recebessem ação.
:::

::: demonstracao
Seja $y_i$ igual a 1 se o caso $i$ tem vazamento, e $S_i$ igual a 1 se ele foi sorteado. A soma é $\sum_i S_i\,y_i / e$. Como o sorteio não olha para $y_i$, a média de $S_i$ é $e$, e a média de cada parcela é $e\,y_i/e = y_i$. Somando, sai $\sum_i y_i$. Se $e = 0$, a divisão não existe: é o caso da sombra.
:::

A última frase da prova é a definição matemática da cegueira. Léon Bottou e colegas usam a mesma ideia, com pesos que variam de caso para caso, para responder o que teria acontecido em um sistema de anúncios sob outra política. A condição deles é a daqui: não dá para dizer nada sobre uma escolha que o sistema real nunca faria, e a precisão desaba quando ela é rara demais [@bottou2013, p. 19-20].

O programa simula cinco semanas do sorteio em três mundos. O sorteio tem semente fixa, então a sua saída será igual.

```python rodar
from random import Random


def sortear(acerto_novo, semanas=5, por_lado=35):
    r = Random(12)
    n = semanas * por_lado
    novo = sum(r.random() < acerto_novo for _ in range(n))
    antigo = sum(r.random() < 0.207 for _ in range(n))
    a, b = novo / n, antigo / n
    erro = ((a * (1 - a) + b * (1 - b)) / n) ** 0.5
    baixo, alto = a - b - 1.96 * erro, a - b + 1.96 * erro
    if baixo > 0:
        return a, b, baixo, alto, "trocar"
    if alto < 0:
        return a, b, baixo, alto, "ficar"
    return a, b, baixo, alto, "não dá para dizer"


for verdade in [0.35, 0.21, 0.08]:
    a, b, baixo, alto, saida = sortear(verdade)
    print(f"verdade {verdade:.0%}: {a:.0%} contra {b:.0%}")
    print(f"  de {baixo:+.0%} a {alto:+.0%}: {saida}")
```

Repare na segunda linha. Quando os dois modelos se equivalem, a resposta certa é "não dá para dizer", e a equipe precisa ter combinado antes o que faz nesse caso. Aqui, fica o antigo, porque trocar também custa.

Repare também que o antigo, com taxa verdadeira de 20,7%, saiu com 18% nesta amostra. É acaso, e serve de aviso contra levar a sério um ponto percentual.

## O que a sombra não mostra, item por item
| o que fica invisível | por quê | quem mostra |
|---|---|---|
| acerto nos casos que só o novo escolheria | ninguém agiu neles | sorteio nas vagas disputadas |
| caminho mais longo, equipe cansada, fila | a lista não foi executada | canário em uma região |
| reação de quem recebe | ninguém recebeu | canário, depois A/B |
| o que as pessoas fazem com uma explicação ruim | ninguém leu | observar quem usa |
| efeito nos dados do próximo treino | os dados ainda vêm do antigo | acompanhar depois da troca |

O segundo item derruba contas bonitas. Suponha que a lista nova acerte 35% e a antiga 30%. Com 200 visitas, seriam 70 vazamentos por semana contra 60. Agora suponha que os endereços novos fiquem espalhados, e que as equipes consigam fazer 170 visitas em vez de 200. Dá 59,5. **O modelo melhor achou menos vazamentos**, e a sombra não tinha como avisar, porque ela supôs que o caminho seria de graça.

## Quando um lado do teste atrapalha o outro
O teste A/B supõe que o tratamento de uma pessoa não muda o resultado de outra. Se os dois modelos disputam a mesma equipe, o mesmo estoque ou os mesmos compradores, a suposição cai.

David Holtz e colegas mediram o estrago no Airbnb. Sortearam taxas entre anúncios, um por um, e em outro braço sortearam grupos de anúncios parecidos. Estimaram que **32,6%** do efeito visto no sorteio um a um era interferência: o que um anúncio ganhava saía do vizinho [@holtz2020, p. 1]. É um mercado específico e um tipo de mudança, a de preço. A direção do erro vale lembrar: um teste desses **exagera** o ganho.

Há duas defesas. Sortear **grupos** inteiros, como uma cidade ou uma região. Ou sortear **períodos**: hoje um modelo, amanhã o outro, para todo mundo. O segundo arranjo se chama ligar e desligar em rodízio, e Iavor Bojinov e colegas mostram que o desenho dele depende de quanto tempo o efeito de um período invade o seguinte [@bojinov2020, p. 1]. Na Águas do Cerro, o sorteio é por vaga, dentro do mesmo dia e da mesma equipe. Por isso ele responde sobre **vazamentos por visita** e não responde sobre **visitas por dia**. Essa segunda conta pede uma região inteira com a lista nova.

## A primeira semana mente sobre a décima
Quem recebe algo novo reage à novidade. Alguns exploram e depois param. Outros estranham e depois se acostumam. Soheil Sadeghi e colegas, da Microsoft, separam os dois casos e propõem comparar quem entrou cedo com quem entrou tarde, para estimar quanto do efeito é aprendizado [@sadeghi2021, p. 1].

Para quem trabalha com o modelo vale o mesmo. As equipes de campo levarão algumas semanas para confiar na lista nova, ou para parar de confiar demais. Escreva a data em que vai medir de novo, com todo mundo acostumado.

## A diretora quer pular a etapa
**A cena.** Reunião de sexta-feira. Marisa Teles, diretora de operação, tem o reservatório em 38% e a estação seca pela frente. Naíma apresenta quatro semanas de sombra e pede mais oito, "para ter segurança". Marisa responde: "Vocês têm um modelo melhor parado na garagem, e eu tenho água indo embora. Liga na segunda." Ubiratan, que coordena as equipes de campo, olha para a mesa. Ninguém perguntou nada a ele.

**O que cada pessoa defende.** Marisa responde pelo racionamento, se houver, e sabe que "mais oito semanas" costuma virar dezesseis. Naíma lembra que, na primeira semana, a sombra achou um setor cujos medidores mandavam litros em vez de metros cúbicos. Ela tem medo do que ainda não achou, e também de ser o nome lembrado se der errado. Ubiratan sabe que a lista nova manda gente para três morros no mesmo dia. Ele não disse, porque a reunião era "sobre o modelo".

**O que é verdade dos dois lados.** Marisa acertou no ponto principal: oito semanas de sombra não acrescentam nada sobre os endereços disputados. Naíma acertou em outro: trocar tudo de uma vez apaga a comparação. No dia seguinte à troca, ninguém visita mais os endereços que só o antigo escolheria, e a cegueira muda de lado.

**A conta que Naíma leva na segunda.** Ela imagina dois mundos. No bom, a lista nova acerta 35% nas vagas disputadas. No ruim, 10%. São 70 vagas por semana, e o período crítico tem 10 semanas.

| opção | no mundo bom | no mundo ruim |
|---|---|---|
| trocar tudo na segunda | +100 vazamentos | de −38 a −75 |
| mais oito semanas de sombra, e então decidir | 0 até lá, e a mesma dúvida | 0 até lá, e a mesma dúvida |
| sortear as 70 vagas; decidir na semana 7 | +65 | −26 |

No mundo bom, trocar tudo rende 10 vazamentos a mais por semana, e o sorteio rende 5 até a decisão. No ruim, a perda é de 7,5 por semana com a troca total e de 3,75 com o sorteio. O −38 supõe que alguém separe os resultados por origem, desconfie na terceira semana e espere duas para o rótulo amadurecer. O −75 é o que acontece se ninguém olhar.

**A escolha e o preço.** Elas ficam com o sorteio. Se o modelo for bom, a empresa terá deixado de achar uns **35 vazamentos**, e Marisa vai poder dizer que avisou. Em troca, na sétima semana haverá uma resposta que não depende de a chuva ter ajudado nem de alguém se lembrar de olhar. A escolha não é óbvia. Se Marisa tivesse dito "eu olho essa tabela toda sexta, por origem", trocar tudo seria defensável, e quem acha que o mundo bom é muito provável pode preferir assim. Diga isso em voz alta. Uma recomendação que esconde o bom argumento do outro lado perde a confiança na primeira vez em que ele aparece.

**O que muda na conversa.** Compare duas respostas ao "liga na segunda".

| resposta | o que Marisa ouve |
|---|---|
| "Ainda não temos significância estatística." | "Não entendi o seu problema." |
| "Na segunda, metade das vagas disputadas já é do modelo novo. Na sétima semana eu lhe digo se as outras também devem ser. Custa até 35 vazamentos. Posso começar?" | um começo, uma data e um preço |

A segunda resposta dá o que a diretora precisava, que era movimento, e guarda o que a técnica precisava, que era comparação. Ela foi possível porque Naíma parou de defender **a etapa** e passou a defender **a pergunta**.

## O que a pesquisa diz sobre avisar e sobre pedir
**Quem sabe do risco costuma calar.** Jeff Smith e Mark Keil propuseram um modelo para a relutância em levar má notícia para cima em projetos de software: a informação existe embaixo e não chega, ou chega distorcida [@smith2002]. Ubiratan é esse caso em miniatura: ele sabia do morro, e a pauta não tinha lugar para o morro. A ligação com a cena é da aula. Lemos o resumo, e o artigo propõe uma teoria; não mede quantas pessoas calam.

**Como o assunto chega à direção importa.** Jane Dutton e colegas reuniram 82 relatos de gente que tentou levar um tema à alta gestão. O pacote em que ele vem, quem é envolvido e o momento aparecem como movimentos decisivos na visão de quem contou [@dutton2001]. São relatos de quem tentou, e não uma medida do que funciona. Lemos o resumo.

**O outro lado também tem norma.** Seria cômodo dizer que pular a etapa é sempre errado. A orientação sobre risco de modelo que os reguladores bancários dos Estados Unidos publicaram em abril de 2026 diz que a validação costuma vir antes do primeiro uso, e admite que uma necessidade urgente leve a usar o modelo antes de ela terminar. Nesse caso, pede atenção maior aos limites, aviso a quem depende dele e controles, como restringir o uso ou vigiar mais de perto [@sr262026, p. 8]. O texto é de bancos, não cria obrigação e deixa a IA generativa fora do seu alcance [@sr262026, p. 2-3]. Mesmo assim, resume bem o que Marisa e Naíma combinaram: **urgência compra limite, e não silêncio**.

::: exercicio Responda ao "liga na segunda"
Um diretor de uma rede de bibliotecas quer ligar hoje o modelo que sugere quais livros comprar. A sombra rodou por duas semanas. O pedido de compra é mensal, e o empréstimo de um livro novo leva uns dois meses para mostrar se ele agradou. Escreva a sua resposta em até seis frases e diga o que perguntaria antes a quem atende no balcão.
:::
::: solucao
Uma versão: "Concordo que mais semanas de sombra não vão nos dizer se os livros agradam, porque ninguém compra o que só o modelo sugeriu. Proponho começar já, na compra deste mês, com metade das vagas em que os dois discordam. As outras seguem com a lista atual, por sorteio. Em dois meses comparamos empréstimos com a mesma idade. Se o modelo for bom, teremos demorado dois meses a mais para usá-lo inteiro, e esse é o preço. Quem assina a troca final é você, com o número que combinarmos hoje." No balcão: "que pedidos dos leitores nunca aparecem no sistema?".

**Correção, de 0 a 5.** Reconhece o que o diretor tem de razão (1). Propõe um começo com data, e não uma espera (1). Compara livros com a mesma idade de empréstimo (1). Diz o preço da própria proposta (1). Pergunta a quem está no balcão antes de fechar o desenho (1).
:::

**Um degrau acima.** Quem é principal ouve "vamos pular a sombra" e pergunta que decisão a sombra ainda pode mudar; se nenhuma, defende encerrá-la. Uma diretora repara em outra coisa: a sala tinha a pessoa do prazo e a pessoa do modelo, e a terceira, que conhecia o morro, só falou no corredor. Ela muda a pauta, para que quem executa fale antes de quem decide.

# quebre
## Flint: o papel dizia 40%, e a pá disse 96%
Entre 2014 e 2015, moradores da cidade de Flint, nos Estados Unidos, foram expostos a chumbo na água. Era preciso trocar os canos de chumbo que ligam a rua a cada casa, e ninguém sabia quais casas os tinham. Os registros da cidade eram fichas de papel antigas e mapas anotados à mão.

Jacob Abernethy e colegas, que ajudaram a prefeitura, contam o que houve quando as primeiras casas foram escavadas. Pelos registros, 40% delas teriam chumbo em alguma parte. A escavação achou chumbo na parte pública em **165 de 171**, ou 96% [@abernethy2018, p. 4].

Leia com cuidado, porque o caso ensina duas vezes. Primeiro: só a pá deu o rótulo. Nenhuma comparação entre listas, por mais longa, revelaria que as fichas estavam erradas. Segundo: aquelas casas não foram sorteadas. Foram escolhidas por sinais de risco, como chumbo alto na água, gestantes e crianças pequenas [@abernethy2018, p. 4]. O 96% vale para elas e não para a cidade.

A equipe então propôs reservar parte das inspeções para **aprender**, com um sorteio dirigido, em vez de cavar só onde o modelo já tinha certeza. Em simulação com os dados da cidade, as visitas de troca desnecessárias cairiam de 18,8% para 2,0% [@abernethy2018, p. 9]. É simulação dos próprios autores, sobre o passado. Não é o resultado de um teste com dois grupos.

## Um modelo em centenas de hospitais, e pouca gente conferindo
Um modelo comercial que prevê sepse, uma infecção grave, estava em uso em centenas de hospitais dos Estados Unidos. Andrew Wong e colegas o examinaram no hospital da Universidade de Michigan, em 38.455 internações. Em uma medida em que 0,5 é cara ou coroa e 1 é perfeito, ele fez **0,63**, bem abaixo do que o fabricante informava. Deixou de apontar 67% dos casos de sepse e ainda assim gerou alerta em 18% das internações [@wong2021].

O estudo olhou para trás, com a pontuação que o sistema já calculava. É, em essência, a avaliação silenciosa que cada hospital poderia ter feito com os próprios pacientes antes de ligar o alarme. A conclusão geral pede cuidado: um sistema de saúde só, uma versão do modelo.

O caso também mostra uma pergunta melhor do que "ele acerta?". Entre os pacientes com sepse, o modelo apontou só 7% que a equipe ainda **não** tinha tratado a tempo [@wong2021]. O valor de um modelo está no que ele acrescenta a quem já trabalha ali. É o teorema da discordância, visto na enfermaria.

## A clínica tem pouca luz
Um sistema do Google que procura doença nos olhos de pessoas com diabetes foi observado durante oito meses em 11 clínicas da Tailândia. A pesquisa ficou ao lado das enfermeiras. A iluminação mudava de clínica para clínica e mexia na qualidade das fotos. O sistema, por prudência, recusava parte delas. Pela regra, a pessoa com foto recusada era encaminhada a um especialista, o que significava viagem e dia de trabalho perdido. A equipe mudou o protocolo: um especialista passou a olhar essas fotos antes de encaminhar [@beedeblog2020].

O estudo publicado diz no resumo que fatores do ambiente e das pessoas afetam o desempenho, o trabalho da enfermagem e a experiência de quem é atendido [@beede2020]. O relato que lemos é o da própria empresa, e o artigo, só no resumo.

Uma sombra teria visto as fotos recusadas. Não veria a **viagem**. O custo da recusa só existe quando alguém obedece ao sistema.

## Quando a sombra deixa de ser silenciosa
Um painel aberto na sala errada já estraga tudo. Se Ubiratan recebe a lista nova "só para conhecer", ele passa por um daqueles endereços quando está perto. Os resultados dos disputados melhoram do lado do antigo, e a comparação se estraga sem que ninguém tenha mentido.

Há um motivo sério para esse cuidado. Uma revisão de 74 estudos sobre apoio à decisão descreve a tendência de confiar demais na máquina, e aponta carga de trabalho, complexidade e pressa entre o que a aumenta [@goddard2012]. Lemos o resumo. Quem está cansado segue a sugestão que estiver na tela, mesmo quando ela é "só um teste".

O remédio é combinar quem vê o quê, e até quando. Esconder para sempre também não serve: as equipes têm direito de saber que estão sendo comparadas com um modelo, e para quê. Conte o desenho antes, mostre os resultados depois.

## Quem paga pelo sorteio
O sorteio manda 35 visitas por semana a endereços que o modelo atual não escolheria. Se o novo for ruim, são horas de trabalho e água perdidas. Três cuidados tornam isso aceitável.

**O dano possível tem teto.** Trocar uma visita por outra é reversível. Negar um remédio ou um benefício não é. Se a decisão mexe com direito, saúde ou sustento, sortear pessoas pede avaliação ética e jurídica antes, e a resposta pode ser não.

**O sorteio não escolhe quem reclama menos.** A regra antiga depende de reclamações. Um bairro que desistiu de ligar quase não aparece nela. Nesse caso, o sorteio **corrige** uma injustiça: leva a equipe a lugares que ninguém pediu. Olhe o resultado por bairro, e não só no total.

**Quem executa ganha voz e tempo.** Ubiratan propôs juntar as vagas sorteadas por região, para não mandar ninguém a três morros. Isso mexe na conta, porque o sorteio passa a ser por região. A resposta certa é refazer a conta, e não recusar a ideia.

## Pouca gente vigia o que põe no ar
Eduardo Zimelewicz, Marcos Kalinowski e colegas reuniram respostas de 188 profissionais de 25 países. Um terço disse que **menos de 20%** dos projetos que chegam à produção têm o modelo monitorado de algum modo [@zimelewicz2024, p. 1 e 12]. É o que as pessoas dizem do próprio trabalho, e a amostra não foi sorteada.

O número explica por que a sombra não pode ser só uma etapa. Se nada medir o modelo depois da troca, o canário vira cerimônia: um dia com 5%, ninguém olha, 100%.

## Quando pular a sombra é a decisão certa
- **O novo devolve os mesmos números.** Trocou-se a máquina ou a biblioteca. Compare as saídas em um lote guardado e siga.
- **Não existe modelo atual.** Não há com quem comparar. Um grupo pequeno, com gente revendo tudo, ensina mais.
- **O dano de esperar é grande e conhecido, e o de errar é pequeno e reversível.** Vá direto ao canário, com volta pronta.
- **A sombra não pode mudar a decisão.** Se os dois resultados levam à mesma ação, ela é custo puro.

Fora desses casos, uma sombra curta ainda costuma se pagar pelo encanamento. Não encontramos estudo que compare projetos com e sem ela. O que existe são relatos de quem a usou.

# agora
## A folha da etapa, preenchida
**Modelo:** lista de visitas, versão 3. **Quem decide:** Marisa Teles. **Quem mede:** Naíma. **Quem pode mandar parar no mesmo dia:** Ubiratan.

| campo | o que foi escrito antes de começar |
|---|---|
| pergunta | nos endereços disputados, a lista nova acha mais vazamentos por visita? |
| sombra, semana 1 | todas as variáveis chegam; unidades conferidas em cada setor |
| fim da sombra | quando a semana 1 passar; ela não será esticada |
| sorteio | 70 vagas disputadas por semana, metade para cada lista, por 5 semanas |
| rótulo | contar só visitas com 2 semanas de idade |
| avança se | o intervalo da diferença ficar todo acima de zero |
| volta se | o intervalo ficar todo abaixo de zero, ou se as visitas por dia caírem mais de 10% |
| se não der para dizer | fica a lista antiga, e o modelo volta para a bancada |
| casos críticos | 40 endereços de hospital e escola, montados do passado; nenhum pode sumir das duas listas |
| data da decisão | semana 7, sexta-feira, às 10h |

Repare em três coisas. A sombra tem uma pergunta de encanamento e acaba rápido. A linha "se não der para dizer" existe. E quem conhece a rua pode parar sem pedir licença.

## Seis perguntas para segunda-feira
1. O que saberemos no fim desta etapa que não sabemos hoje?
2. Em que fração dos casos os dois modelos discordam? Quantos desses têm rótulo?
3. Quanto tempo um rótulo leva para amadurecer? Estamos comparando idades iguais?
4. Que diferença faria você trocar? E que diferença faria você voltar?
5. Quem executa a decisão do modelo já viu a lista nova e disse o que atrapalha?
6. Quanto custa cada semana de espera, na unidade de quem está pedindo pressa?

## Exercícios
::: exercicio 1. A sombra responde?
Diga, para cada caso, se a sombra mede acerto ou só divergência: (a) prever a demanda de pão de amanhã; (b) escolher quais currículos chamar para entrevista; (c) estimar o tempo de viagem de um ônibus; (d) decidir quais alunos recebem reforço.
:::
::: solucao
(a) Quase acerto. A demanda aparece de qualquer jeito, com um cuidado: se o pão acabar, só se vê a venda, e não a procura. A quantidade feita pelo modelo atual corta o rótulo. (b) Divergência. Só se conhece o desempenho de quem foi chamado. (c) Acerto, enquanto o modelo não mudar o trajeto. Se as pessoas trocarem de ônibus por causa da previsão, a ação passa a mexer no resultado. (d) Divergência, e com dano: o aluno que não recebeu reforço mostra o que acontece sem ação, e ninguém vê o que aconteceria com ela.
:::

::: exercicio 2. Calcule a faixa
Em um mês de sombra, cada modelo escolheu 1.000 chamados para conferência. Eles coincidem em 900. Nos 900, 270 tinham problema. Nos 100 que só o atual escolheu, 12 tinham. Qual é a faixa do modelo novo? Que taxa nos disputados o faz empatar? Vale a pena um teste longo?
:::
::: solucao
O atual acerta $282/1.000 = 28{,}2\%$. O novo fica entre $270/1.000 = 27\%$ e $370/1.000 = 37\%$. A largura é a fração disputada, 10 pontos. O empate exige 12% nos disputados. No pior caso, a troca custa 12 acertos por mês; no melhor, rende 88. A perda máxima é pequena, e o caminho direto é o sorteio nas 100 vagas, sem mais sombra.
:::

::: exercicio 3. Metade e metade, ou 50 e 20?
Marisa pergunta: "em vez de 35 e 35, por que não 50 vagas para o modelo novo e 20 para o antigo?". Use as taxas esperadas, 35% e 20,7%. Quantas semanas cada divisão pede? O que você responde?
:::
::: solucao
A variância da diferença, em $w$ semanas, é $\frac{0{,}35 \times 0{,}65}{a\,w} + \frac{0{,}207 \times 0{,}793}{b\,w}$, com $a$ e $b$ vagas por semana. A precisão que 150 por lado dariam é $\frac{0{,}2275 + 0{,}1642}{150} = 0{,}00261$.

Com 35 e 35: $\frac{0{,}2275}{35} + \frac{0{,}1642}{35} = 0{,}01119$; dividido por 0,00261, dá **4,3 semanas**. Com 50 e 20: $0{,}00455 + 0{,}00821 = 0{,}01276$, ou **4,9 semanas**. As duas cabem em cinco semanas cheias.

A resposta honesta é: "pode, e quase não custa tempo". No mundo bom, rende cerca de 7 vazamentos a mais por semana em vez de 5. No ruim, perde mais. A pergunta da diretora melhorou o desenho.
:::

::: exercicio 4. A troca que saiu pela culatra
O modelo novo acerta 35% por visita, e o antigo, 30%, com 200 visitas por semana. Quantas visitas por semana a equipe pode perder até o novo deixar de compensar? Como você descobriria isso sem trocar tudo?
:::
::: solucao
O antigo acha $0{,}30 \times 200 = 60$ por semana. O novo empata com $60 / 0{,}35 = 171{,}4$ visitas. Se a equipe fizer 171 ou menos, ele perde. O sorteio por vaga não mostra isso, porque o dia da equipe mistura as duas listas. Uma saída é dar a lista nova inteira a uma região por duas semanas, depois voltar, e repetir em outra, contando visitas por dia. Pergunte também à equipe: ela talvez saiba a resposta em cinco minutos.
:::

::: exercicio 5. Prove que concordância alta não garante nada sobre os raros
Os casos positivos são uma fração $r$ do total. O modelo atual aponta todos eles e nenhum outro. Mostre que o novo pode concordar com o atual em $1 - r$ dos casos e não achar nenhum positivo.
:::
::: solucao
Tome o modelo que sempre diz "não". Nos negativos, uma fração $1 - r$, o atual também diz "não": concordam. Nos positivos, uma fração $r$, o atual diz "sim": discordam. A concordância é $1 - r$, e o novo achou zero positivos. Com $r = 1\%$, são 99% de concordância com um modelo inútil. Por isso se mede a concordância **dentro** dos positivos.
:::

## Um caso com mais de uma resposta defensável
::: exercicio 6. Questão de qualificação: a busca ativa de vacinas
**O caso, fictício.** A cidade de Lagoa Mansa tem 12 agentes que visitam famílias com vacina atrasada: 300 visitas por semana. Um modelo novo foi posto em sombra ao lado da lista atual. Você recebeu:

1. As listas coincidem em 60%.
2. Nas famílias visitadas que estavam nas duas listas, 40% vacinaram em 30 dias. Nas que só a lista atual escolheu, 38%.
3. Famílias não visitadas também vacinam por conta própria: 25% no último ano, em média.
4. O modelo novo prefere famílias **mais fáceis** de convencer, segundo quem o treinou: "ele prevê quem vai vacinar".
5. O secretário quer ligar tudo antes da campanha, daqui a duas semanas. Um surto na cidade vizinha preocupa a todos.
6. Uma agente escreveu: "a lista nova tira a Vila Barreiro inteira. Lá ninguém atende telefone".

Em até uma página, diga o que recomenda para as próximas seis semanas, que número usaria para comparar e o que ainda não dá para saber.
:::
::: solucao
**O alvo está errado.** O item 4 é o centro. Quem vai vacinar de qualquer jeito não precisa da visita. O que interessa é quanto a visita **muda**: $Y(1) - Y(0)$. Nas famílias da lista atual, 38% a 40% vacinaram depois da visita, contra 25% de média entre as não visitadas. A diferença parece ser de uns 13 a 15 pontos, e nem isso é seguro, porque os dois grupos são diferentes. Um modelo que escolhe famílias com 70% de chance própria pareceria excelente e não mudaria nada.

**A sombra não resolve.** Faltam os 40% de famílias que só o novo escolheu, 120 por semana, e falta algo que nenhuma sombra dá: famílias parecidas **sem** visita.

**Uma recomendação.** Não ligar a lista nova inteira. Manter os 180 endereços comuns. Nas vagas disputadas, sortear entre as listas. Guardar um grupo pequeno sem visita **só se** a equipe de saúde e a ética aceitarem. Com surto por perto, talvez não aceitem, e a resposta passa a ser comparar com famílias que ficaram sem visita por falta de agente. Garantir uma cota para a Vila Barreiro fora do sorteio, porque ali o risco é maior e o modelo não a vê.

**Outra recomendação defensável.** Suspender o modelo novo até trocar o alvo do treino, e gastar as duas semanas em visitas com a lista atual, reforçando a vila. É melhor se o surto estiver perto. É pior se a lista atual também for fraca, o que ninguém mediu.

**O que dizer ao secretário.** "O modelo acerta quem vai vacinar. A campanha precisa de quem só vacina se formos lá. Hoje eu não sei dizer se ele ajuda nisso, e a agente tem um motivo concreto para achar que atrapalha."

**Correção, de 0 a 10.** Perceber que o alvo do modelo é a chance de vacinar, e não o efeito da visita (3). Não ler 38% contra 40% como resultado (1). Usar os 25% com a ressalva de que os grupos diferem (1). Tratar a vila como risco, e não como reclamação (2). Dar um plano que respeite o surto, com a questão ética do grupo sem visita (2). Dizer o que continua sem resposta (1).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quantas etapas de sombra terminam com uma resposta diferente da que a equipe já tinha no começo?

**Método.** Convide equipes de três ou quatro organizações. Antes da sombra, cada pessoa escreve a decisão que tomaria hoje e a chance que dá a cada resultado. No fim, registre a decisão, a duração prevista, a real, os defeitos achados por semana e o motivo do encerramento.

**Medida.** Fração de decisões que mudaram; semana em que apareceu o último defeito novo; fração dos casos em discordância sem rótulo.

**Ameaças.** Escrever a previsão já muda o comportamento da equipe. Organizações que aceitam participar são mais cuidadosas que a média. Trinta sombras permitem descrever, e não provar causa.

**O que mudaria a prática.** Se quase todo defeito aparecer na primeira semana, sombras longas são custo puro, e o esforço deveria ir para o sorteio.

# lembrar
## O que está firme e o que é aposta
| afirmação | de onde vem |
|---|---|
| a diferença entre dois modelos mora nos casos disputados | demonstrado aqui |
| sem ação nos disputados, mais sombra não estreita a faixa | demonstrado aqui |
| comparar nos mesmos casos pede muito menos casos | demonstrado aqui; o teste clássico é de McNemar [@mcnemar1947] |
| defeito de dados aparece em avaliação silenciosa | casos documentados [@elia2026; @kwong2022] |
| disputar o mesmo recurso distorce o teste | medido em um mercado [@holtz2020] |
| uma sombra curta se paga | juízo da aula |
| o sorteio convence a diretoria | juízo da aula, a partir de uma cena inventada |

## Sombra sempre, ou direto para o uso?
::: debate A etapa que protege e a etapa que adia
**A favor de sempre fazer sombra.** O hospital de Toronto descrito em [aula:sombra] e o de São Francisco acharam defeitos que o teste com dados guardados não mostrou, sem que ninguém fosse tratado com base nas previsões [@kwong2022; @elia2026]. O custo é máquina e algumas semanas.

**A favor de ir para uma exposição pequena.** A sombra não vê o efeito de agir, e é aí que mora boa parte dos problemas: a luz da clínica, a viagem, a equipe. Uma parte pequena, com volta pronta, ensina mais por semana. E a demora também fere alguém, que não aparece na sala.

**Em que condição cada lado tem razão.** Se o resultado aparece sem ação, ou se o dano de errar é grave e sem volta, comece pela sombra e deixe-a rodar. Se a ação cria o rótulo e o erro é reversível, faça uma sombra curta, só para o encanamento, e passe ao sorteio. O que não se sustenta é a sombra longa por conforto. Este último juízo é da aula.
:::

## Problemas em aberto
::: aberto O que um relato de avaliação silenciosa precisa trazer?
**Pergunta.** Uma revisão de 2026 encontrou 75 estudos desse tipo na medicina, com termos e relatos desiguais e sem diretriz formal [@tikhomirov2026]. Quanto tempo rodaram, por quê, e que fração dos casos ficou sem rótulo? **Como investigar.** Extrair essas três informações dos 75 e ver quantos as dão. **Ameaça.** O que não foi escrito pode ter sido feito. **Mudaria a conclusão** descobrir que a duração quase nunca é justificada.
:::

::: aberto Dá para aprender com casos que ninguém escolheria?
**Pergunta.** Maria De-Arteaga e colegas aproveitam a situação em que especialistas humanos são muito consistentes e supõem que, ali, eles acertam [@dearteaga2018, p. 2]. Quando a consistência é costume, e não acerto? **Como investigar.** Em um domínio de erro barato, sortear ação em uma pequena parte dos casos que todos recusam e comparar. **Ameaça.** Nos domínios em que mais importa, o sorteio não é aceitável.
:::

::: aberto Testar quando um lado atrapalha o outro
**Pergunta.** Os desenhos por grupo e por período reduzem a interferência e custam precisão [@holtz2020; @bojinov2020]. Como escolher entre os dois antes de conhecer o tamanho do problema? **Como investigar.** Rodar os dois desenhos sobre a mesma mudança, em uma operação com equipes de campo. **Ameaça.** O efeito de um período invade o seguinte, e o tamanho dessa invasão é parte do que se quer medir.
:::

## O que faria esta aula mudar de conselho
Um conjunto de projetos, sorteados entre sombra longa e sombra curta, em que a longa tivesse evitado mais dano por semana gasta. Não encontramos nada parecido nesta busca. Mudaria também se alguém mostrasse que as equipes, na prática, não conseguem manter um sorteio limpo por cinco semanas.

## Se você guardar cinco frases
**A sombra examina o encanamento e a divergência.** O acerto, ela só mede quando o resultado aparece sem ação.

**A escolha entre dois modelos mora nos casos em que eles discordam.** Conte quantos têm rótulo.

**Espere pelo relógio mais lento, e só enquanto houver o que aprender.** Caso raro se monta, não se espera.

**Compare idades iguais.** A semana nova parece sempre pior.

**Quando pedirem para pular a etapa, defenda a pergunta, e não a etapa.** E ouça antes quem vai executar.
