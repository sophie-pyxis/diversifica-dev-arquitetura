# ideia
## Uma palavra, quatro números
A primeira passada desceu de 90 para 71 e de 71 para 48. A lista de quem planeja costuma ter um número só, chamado capacidade, e cada pessoa da mesa lê nele uma coisa. Vale dar nome aos quatro.

::: definicao Quatro capacidades de um período
**Teto**: pessoas vezes dias úteis. Na viação, 90 dias-pessoa.
**Livre**: o teto menos as ausências que já têm data. Na viação, 71.
**Planejável**: a parte da livre que costuma sobrar depois do que chega sem aviso. Na viação, 48 na média do histórico.
**Prometida**: quanto do planejável alguém aceita dizer em voz alta, sabendo que 48 é uma média. Na viação, 41.
:::

Os nomes são desta aula. O que importa é que cada degrau tem uma natureza diferente. O teto é aritmética. A livre é um fato de calendário, e qualquer pessoa pode conferir. O planejável é uma **previsão**, porque o próximo período ainda não aconteceu. A prometida é uma **decisão**, porque depende de quanto custa errar para cada lado.

Quando Samuel e Nadir discutem "a capacidade", a briga muitas vezes é entre degraus. Ele fala do teto, ela fala do planejável, e os dois acham que o outro errou a conta.

Existe ainda um quinto uso da palavra, que não é assunto desta aula. A **capacidade de negócio** é o poder que uma organização tem de produzir um resultado, e não se mede em dias. Ela está em [aula:capacidade].

## O tempo que sobra e o trabalho que cabe são moedas diferentes
Há duas tradições para responder "quanto cabe no próximo período". As duas funcionam. Misturadas, dão um erro que ninguém percebe na hora.

A primeira conta **tempo**. Você parte das horas ou dias, desconta tudo o que não é trabalho planejado e compara com uma estimativa feita na mesma unidade. É a tradição do Team Software Process, um método de Carnegie Mellon em que cada pessoa registra em minutos o trabalho direto e as interrupções. É também a da folha da viação.

A segunda conta **resultado**. Você olha quanto trabalho a equipe terminou nos períodos passados e supõe que o próximo será parecido. É a velocidade do Extreme Programming. Martin Fowler a resume assim: medir quanto foi feito nos períodos anteriores e usar a média dos últimos três como guia, sem tratar o número como produtividade nem comparar equipes por ele [@fowler2013]. O assunto está em [aula:pontos], e a versão por simulação, em [aula:previsao].

A diferença que importa aqui é o que já vem embutido. A velocidade passada foi obtida **com** as reuniões, o suporte e o leitor de passagens quebrado. As interrupções já estão dentro dela.

::: teorema O desconto duplo
Suponha que a equipe produza $a$ unidades por dia de trabalho planejado e que uma fração $f$ dos dias livres $L$ fuja do plano. A produção por período é $v = a(1-f)L$. Quem mede $v$ no passado e depois multiplica por $(1-f)$ para "descontar as interrupções" prevê $a(1-f)^2L$, e erra para baixo por um fator $1-f$.
:::

::: demonstracao
A produção observada já é $v = a(1-f)L$, porque só os dias que ficaram no plano produziram os itens contados. Multiplicar por $(1-f)$ dá $a(1-f)^2L$. A razão entre o previsto e o que a equipe costuma fazer é $\dfrac{a(1-f)^2L}{a(1-f)L} = 1-f$.
:::

Com $f = 0{,}32$, a equipe que desconta duas vezes planeja 68% do que costuma terminar. O mesmo erro tem outra porta. Quem já soma "as interrupções de sempre" em cada tarefa deve comparar a lista com os 71 dias livres. Se comparar com os 48, descontou duas vezes.

A regra cabe em uma linha: **o desconto entra uma vez, e a folha diz em que lugar**. O que a velocidade não traz embutido são as mudanças de calendário. Se o próximo período tem férias que os anteriores não tinham, ajuste a velocidade pela razão entre os dias livres, e não pelo histórico de urgências.

$$ v_{\text{próximo}} = v_{\text{passado}} \times \frac{L_{\text{próximo}}}{L_{\text{passado}}} $$

A fórmula supõe que as ausências se espalham pelas pessoas mais ou menos como antes. Se quem sai de férias é a Iara, ela falha, e a seção sobre saberes raros mostra por quê.

## Metade do tempo é muito, e depende do que se mede
Samuel se espantou com 48 de 90. O espanto muda de tamanho conforme a régua.

William Nichols, que conduziu por anos a coleta de dados do Team Software Process, conta a experiência dele em um artigo escrito como conversa com Derek Jones. O material reúne 61.817 tarefas de 45 projetos, com hora de início e de fim. O tempo **direto**, aquele que dá para ligar a um produto específico, raramente passa de 50% da semana. Acima de 35%, cerca de 14 horas, já é bom. Vinte horas é o melhor que ele viu, e um registro acima de 50% era tratado como sinal de dado ruim [@jones2021, p. 14].

Compare com cuidado. A viação mede dias que ficaram no plano, com as conversas e as revisões daquele trabalho dentro. Nichols mede minutos de mão na massa. São coisas diferentes, e a primeira é sempre maior. Por isso uma porcentagem de capacidade só viaja com a definição ao lado. Quem lê "35%" em um lugar e "53%" em outro e conclui que a segunda equipe é melhor comparou duas réguas. A discussão sobre fazer duas pessoas contarem igual está em [aula:operacional].

::: limite O que esse dado sustenta
As faixas de Nichols são o juízo de quem acompanhou muitas equipes, e o artigo as apresenta assim, sem tabela que as demonstre. As equipes tinham escolhido um método que exige registrar o próprio tempo. Isso as torna mais disciplinadas que a média, e provavelmente diferentes da sua.
:::

## Uma profissão que escreveu o desconto na regra
Em tecnologia, o desconto costuma ser negociado em cada reunião. A enfermagem brasileira o transformou em parâmetro com nome: **índice de segurança técnica**. É um acréscimo sobre o quadro calculado, para que a escala continue de pé quando alguém falta ou descansa.

O mínimo foi fixado em 2004 pelo Conselho Federal de Enfermagem em 15%. Desses, 8,33% cobrem ausências previstas, como as férias, e 6,67% cobrem as faltas sem aviso [@guardalupe2025, p. 2]. A primeira parte é aritmética: um mês em doze é 8,33%. A segunda é a que interessa, porque alguém teve de escolher um número.

Jéssica Guardalupe e colegas, da Universidade Federal do Rio Grande do Sul, foram conferir. Reuniram 29 estudos feitos em hospitais brasileiros entre 2004 e 2024. Em 86,2% deles, as faltas passavam do que o índice cobre. As taxas iam de 0% a 44,7% entre enfermeiras e enfermeiros. O índice que cada hospital precisaria usar ia de 8,3% a 53% [@guardalupe2025, p. 1]. As autoras também notam que não encontraram explicação publicada para o valor mínimo escolhido [@guardalupe2025, p. 2].

Três lições atravessam para qualquer equipe:

1. **Separar as duas parcelas é o avanço.** Uma vem do calendário, a outra do histórico. A viação fez o mesmo.
2. **Um número único não serve a lugares diferentes.** A distância entre 8,3% e 53% é a própria resposta para quem pede "a porcentagem padrão do mercado".
3. **Um mínimo escrito protege e também acomoda.** Ele impede o zero. E pode virar teto, porque o hospital que cumpre 15% está em ordem no papel, mesmo faltando gente todo dia.

::: limite Regra e estudo
A revisão só achou estudos de serviços públicos, com métodos de cálculo variados, e as autoras dizem que isso impediu contas mais firmes [@guardalupe2025, p. 17]. Sobre a norma: a resolução de 2017 foi revogada em março de 2024, e o conselho passou a orientar por um parecer que cita o índice entre os pontos a considerar [@cofen2024]. Não achamos nesse parecer o mínimo de 15%. Quem dimensiona uma equipe de saúde deve consultar o texto vigente e o conselho regional.
:::

## O Judiciário fez a conta ao contrário
Outra regra brasileira parte do mesmo problema e escolhe o oposto. O Conselho Nacional de Justiça define a **lotação paradigma**, a quantidade mínima de servidoras e servidores de cada unidade. A conta junta unidades parecidas, mede quantos processos cada uma baixou por pessoa no ano anterior e escolhe um ponto dessa lista. O tribunal pode usar o terceiro quartil, isto é, um ritmo que só o quarto mais produtivo alcança, ou a mediana, ou uma média ponderada [@cnj219, art. 6º].

Veja o que muda. O índice da enfermagem começa no trabalho necessário e **soma** gente para cobrir quem falta. A lotação pelo terceiro quartil começa no ritmo de quem foi melhor e **supõe** que as outras unidades cheguem lá. Três em cada quatro unidades trabalham, por definição, abaixo desse ponto.

Não dá para dizer que uma regra é certa e a outra errada, porque elas respondem a perguntas diferentes. A primeira pergunta quantas pessoas seguram a escala. A segunda pergunta como dividir entre as varas um número de pessoas que já está dado. O perigo é usar a segunda para prometer. Quem planeja o próximo mês pelo ritmo do melhor quarto escolheu falhar em cerca de três de cada quatro meses parecidos com os que mediu. Na viação, seria prometer cerca de 51 dias, um número que três dos quatro períodos não alcançaram.

A norma tem um cuidado que vale copiar. Quando a diferença entre o quadro que deveria existir e o que existe passa de 20%, o tribunal precisa enviar ajuda imediata à unidade, mesmo à distância [@cnj219, art. 9º-A]. Ela não manda a unidade se esforçar mais. Escreva na sua folha algo parecido: a partir de que falta alguém de fora é obrigado a agir.

## Folga: desperdício para uns, seguro para outros
O que fica entre o planejável e o prometido tem nome antigo na administração: **folga organizacional**. São recursos além do mínimo necessário para o trabalho de hoje. Uma corrente a vê como gordura, porque dinheiro parado não rende. Outra a vê como amortecedor, porque é ela que recebe o susto.

Francis Daniel e colegas juntaram 66 estudos, com 80 amostras e 54.249 observações. Encontraram relação positiva entre folga e desempenho financeiro nos três tipos de folga que analisaram, e pediram mais pesquisa sobre o que interfere nessa relação [@daniel2004]. O resultado é de empresas inteiras, medidas por balanço. Ele não prova que 15% de folga em uma equipe de seis pessoas compensa. Serve para tirar da mesa a frase "folga é sempre desperdício", que a evidência não sustenta.

Para uma equipe pequena, o argumento a favor da folga é outro, e mais direto: ele vem da fila e da conta do erro. As duas estão na parte que mostra a descida acontecendo.

## Vizinhos com que a capacidade se confunde
| Ideia | Pergunta que responde | Na viação |
|---|---|---|
| Capacidade planejável | Quanto tempo costuma sobrar para o plano? | 48 dias-pessoa |
| Estimativa | Quanto esforço este item pede? | Painel de atrasos: 10 dias |
| Compromisso | O que alguém prometeu, a quem? | "As garagens recebem o cadastro" |
| Vazão | Quantos itens saem por período? | 6 itens por quinzena |
| Utilização | Que parte do tempo está ocupada? | 100% dos dias livres |
| Margem do projeto | Quanto o prazo aguenta de atraso? | Dias guardados no fim |

A diferença entre estimativa e compromisso é de [aula:estimativa]. A margem do prazo é de [aula:buffer]. A **utilização** engana mais que as outras: a viação estava com 100% dos dias livres ocupados nos quatro períodos, e mesmo assim só parte virou plano. Ocupado e disponível são quase opostos.

# imagine
## O que a van mostra e o que ela esconde
**Onde acerta.** O documento da van diz 12, e o 12 é verdadeiro. O erro é usar um número verdadeiro para responder a outra pergunta. A cadeira de rodas da Olívia não é um imprevisto nem uma perda: é uma passageira, e a van foi feita para ela também. Férias, plantão e suporte ocupam o mesmo lugar na capacidade de uma equipe. Chamá-los de perda já é tomar partido.

**Onde engana.** Os lugares da van se contam antes da viagem e não mudam no caminho. A capacidade de uma equipe tem uma parte assim, a do calendário, e outra que só se conhece no fim. Para a van ficar parecida, um dos bancos teria de quebrar no meio do trajeto em algumas viagens, e em outras não.

**O que esconde.** Um lugar vazio serve a qualquer pessoa. Um dia livre, não. O dia do Beto não atende a bilheteria. A van também não mostra quem ficou de pé: quando o plano estoura, a diferença sai da noite de alguém, e a planilha registra que tudo coube.

# preveja
## A maior parte dos palpites para no primeiro degrau
A pergunta da primeira passada oferecia 80, 65 e 50. Quem responde 80 costuma lembrar do feriado e das férias. Quem responde 65 lembra também do plantão. Chegar a 50 exige usar uma linha da folha que ninguém anunciou como desconto.

O padrão tem explicação. Uma ausência com data tem rosto: a pessoa, a viagem, o dia no calendário. O que chega sem aviso não tem. A memória guarda o incidente da bilheteria e não guarda os vinte minutos de cada dúvida. Quem olha para trás com base na lembrança desconta o incidente e esquece o resto.

Maureen Tanner e Angela Mackinnon, da Universidade da Cidade do Cabo, ouviram 20 pessoas de três empresas sul-africanas que usavam Scrum. Uma delas disse que não sabia quanto tempo gastava em cada coisa, porque os defeitos apareciam e ela largava o que fazia. Algumas pessoas se protegiam somando margem escondida à própria estimativa, às vezes o dobro, e as autoras concluem que isso prejudicava a equipe toda [@tanner2015]. A margem existia. Só que ficava onde ninguém podia vê-la nem discuti-la.

Quatro previsões erradas aparecem com frequência. A lista e os nomes são desta aula.

- **"O próximo período vai ser normal."** Dos quatro períodos da viação, um deu 32% e três passaram longe. O normal é variar.
- **"A média é o que dá para prometer."** Ela é o que dá para prometer se atrasar em cerca de metade das vezes for aceitável.
- **"Se sobrou tempo, a conta estava errada."** A conta previa sobra em alguns períodos. Uma folga que nunca sobra não é folga.
- **"Somando tudo cabe, então cabe."** Foi o erro dos 40 dias contra 48, com a Iara no meio.

## Até quem faz isso por profissão pesa mais o que se vê
Um hospital que reserva a sala de cirurgia enfrenta o dilema de Nadir. Se reserva demais, a sala fica vazia. Se reserva de menos, a equipe passa da hora. Marcelo Olivares, Christian Terwiesch e Lydia Cassorla inverteram a pergunta: em vez de calcular a reserva ideal, olharam as reservas feitas em cirurgias cardíacas e calcularam que pesos as explicariam. O hospital estudado dava mais peso ao custo visível da sala ociosa do que ao custo do atraso e da jornada longa. Excesso de confiança e conflito de incentivos ajudavam a explicar os estouros frequentes [@olivares2008].

É um hospital, um tipo de cirurgia, e lemos só o resumo. O mecanismo é reconhecível em qualquer escritório: a cadeira vazia aparece na planilha de quem paga, e o cansaço aparece na casa de quem trabalhou.

::: experimento Antes de abrir o histórico
Peça a cada pessoa da equipe que escreva, em segredo, que parte do último período foi para o que não estava no plano. Depois conte o que foi registrado. Compare três coisas: a média dos palpites, a distância entre o maior e o menor, e o valor contado. Se a distância for grande, o problema principal não é o número. A equipe vive o mesmo período de formas diferentes, e alguém está recebendo muito mais interrupção que os outros.
:::

# rodar
## O calendário de um ano inteiro já tira um dia em cada dez
Antes do histórico, vale fazer a primeira descida para o ano. Tome 2027 e uma pessoa contratada pela CLT, de segunda a sexta.

O ano tem 261 dias de segunda a sexta. Seis feriados nacionais caem nesses dias: 1º de janeiro, 21 de abril, 7 de setembro, 12 de outubro, 2 e 15 de novembro. A lista nasceu na Lei 662, de 1949, e cresceu depois [@lei662]. Restam 255. As férias são de 30 dias corridos para quem faltou até cinco vezes no período [@clt], o que dá perto de 22 dias úteis. Sobram **233**, ou 89% dos 261. Falta descontar feriado da cidade e do estado, ponte, treinamento e doença.

No Reino Unido, quem trabalha cinco dias por semana tem direito a pelo menos 28 dias de férias pagas por ano, e a empresa pode contar os feriados dentro deles [@ukleave]. Lá, 261 menos 28 também dá 233. A coincidência é só de aritmética, e serve de lembrete: em dois países muito diferentes, quem planeja com 100% dos dias úteis já errou por mais de 10% antes da primeira urgência.

A doença também tem número. No Reino Unido, em 2025, perderam-se em média 4,4 dias de trabalho por pessoa. A taxa é maior entre mulheres, pessoas mais velhas, quem tem condição de saúde de longa duração e quem trabalha no setor público [@ons2026]. A média nacional não diz quem vai adoecer na sua equipe, e ninguém deve tentar adivinhar. Ela diz que zero é a única previsão certamente errada.

::: exemplo Um mês não é um doze avos do ano
Os 28 dias que faltam para 261 não se espalham por igual. Em dezembro e janeiro, metade da equipe pode estar fora. Em agosto, ninguém. Uma equipe que usa 89% o ano todo planeja demais no verão e de menos no inverno. O calendário se desconta com o nome do mês, e a porcentagem anual fica para o orçamento.
:::

## A média das porcentagens e a porcentagem do total
A viação calculou a média de 32, 25, 41 e 30. Isso trata os quatro períodos como iguais. Se um deles teve muito menos dias livres, a conta certa é outra: somar os dias que fugiram e dividir pela soma dos dias livres.

Suponha, com números inventados, que o período de 41% fosse o de janeiro, com 40 dias livres, e que os outros três tivessem 71. Fugiram $0{,}32 \times 71 + 0{,}25 \times 71 + 0{,}41 \times 40 + 0{,}30 \times 71 = 78{,}2$ dias, de $253$ livres. São 30,9%, e não 32%. A diferença é pequena aqui. Ela cresce quando os períodos ruins são também os curtos, o que acontece bastante: na semana de feriado há menos gente para atender o mesmo suporte.

Repare no que isso sugere. O suporte pode ser uma **quantidade** que não encolhe quando a equipe encolhe. Se os passageiros da viação ligam o mesmo tanto em janeiro, usar porcentagem subestima a perda justo no mês mais vazio. Guarde os dois números, os dias que fugiram e os dias livres, e veja qual dos dois fica mais estável. Se os **dias** variam menos que a **porcentagem**, desconte dias.

## Quatro períodos dizem pouco, e dá para saber quanto
A decisão da viação foi prometer 41 porque cabe até no pior dos quatro. Parece seguro. Quanto?

::: teorema O próximo pode ser o pior
Se os $n$ períodos passados e o próximo são **permutáveis**, e se não há empates, a probabilidade de o próximo ser pior que todos os $n$ é $\dfrac{1}{n+1}$.
:::

::: demonstracao
Permutável quer dizer que trocar a ordem dos períodos não muda a probabilidade do conjunto. Entre os $n+1$ valores, um é o pior. Como nenhuma posição é especial, cada uma das $n+1$ posições tem a mesma chance de abrigá-lo. A do próximo período é uma delas.
:::

Com quatro períodos, a chance de aparecer um pior é de 1 em 5. Com nove, 1 em 10. Com dezenove, 1 em 20. O resultado não supõe curva em forma de sino nem outro desenho. É a ideia que sustenta a **predição conforme**, um conjunto de técnicas hoje usado para dar garantia a previsões de aprendizado de máquina [@angelopoulos2021].

A viação, portanto, prometeu algo que deve caber em cerca de quatro de cada cinco períodos. É uma boa promessa. Ela não é "à prova do pior", como a frase "cabe até no pior dos quatro" faz soar. O pior que já aconteceu não é o pior que existe.

A palavra permutável carrega todo o peso. Ela falha se o sistema envelhece e as urgências crescem, se o próximo período tem uma virada de ano, ou se a equipe mudou. Nesses casos, quatro períodos antigos descrevem outra equipe. É a condição que a parte da decisão já avisava: o histórico mudou de cara, meça de novo.

## Quanto prometer depende de qual erro dói mais
Prometer 48 ou 41 parece questão de temperamento. É uma conta com nome, o **problema do jornaleiro**: quantos jornais comprar de manhã sem saber quantos vão vender?

Chame de $C$ os dias que vão de fato sobrar, que ninguém conhece. Você promete $q$. Cada dia prometido a menos custa $u$: trabalho útil que ficou fora da conversa. Cada dia prometido a mais custa $b$: alguém contava com aquilo, e a notícia chega tarde.

::: teorema A promessa que custa menos
Se $C$ tem distribuição contínua $F$, a promessa $q^{*}$ que minimiza o custo esperado satisfaz
$$ F(q^{*}) = \frac{u}{u+b} $$
:::

::: demonstracao
O custo esperado é $K(q) = u\,\mathbb{E}[(C-q)^{+}] + b\,\mathbb{E}[(q-C)^{+}]$, em que $x^{+}$ vale $x$ se for positivo e zero se não for.

Aumente $q$ em um pouquinho. Se $C$ for maior que $q$, o que acontece com probabilidade $1-F(q)$, você economiza $u$ por unidade. Se for menor, com probabilidade $F(q)$, você paga $b$. Logo $K'(q) = -u\,(1-F(q)) + b\,F(q) = (u+b)F(q) - u$.

Essa derivada cresce com $q$, porque $F$ cresce, então $K$ é convexa e o ponto em que a derivada zera é o mínimo. Zerar dá $F(q^{*}) = u/(u+b)$.
:::

$F(q)$ é a chance de a capacidade real ficar abaixo da promessa. A fórmula diz, portanto, com que frequência vale a pena falhar. Se os dois erros doem igual, $u = b$, prometa a mediana e falhe em metade das vezes. Se quebrar a promessa dói três vezes mais, falhe em um quarto. Se dói nove vezes mais, em um décimo.

Com o histórico da viação no lugar de $F$, dá para mexer nos pesos. Os números que saem são: os dias que teriam cabido em cada período, e depois, para cada peso, a promessa mais barata e o custo médio dela.

```python rodar
livres = 71
historico = [32, 25, 41, 30]
cabe = sorted(livres * (100 - p) / 100 for p in historico)


def custo(promessa, folga, quebra):
    total = 0
    for real in cabe:
        total += folga * max(0, real - promessa)
        total += quebra * max(0, promessa - real)
    return total / len(cabe)


def melhor(quebra):
    return min(range(36, 61), key=lambda d: custo(d, 1, quebra))


print([round(c, 1) for c in cabe])
for quebra in (1, 3, 9):
    d = melhor(quebra)
    print(quebra, "->", d, round(custo(d, 1, quebra), 1))
```

Com pesos iguais, a conta manda prometer 49. Com peso 3, manda 42. Com peso 9, continua em 42, e isso não é um acerto: o histórico tem só quatro valores, e a conta não consegue enxergar abaixo do menor deles. Para prometer com mais segurança que isso, falta dado, e a decisão honesta é dizer que falta.

A utilidade maior do modelo está na pergunta que ele obriga. Em vez de "você é otimista ou pessimista?", Nadir pode perguntar a Samuel: **"se um item não sair, o que acontece nas garagens?"** Se a resposta for "nada, avisamos na outra semana", prometa perto de 48. Se for "o ônibus sai sem lista de passageiros", prometa menos e proteja aquele item. Os pesos podem ser diferentes para itens diferentes da mesma lista.

## De onde veio o 85%, e por que ele não é uma lei
A viação planeja 85% da capacidade real. O número aparece em livros, em ferramentas e em hospitais, e vale saber o que há atrás dele.

Uma origem conhecida é um estudo de 1999. Adrian Bagust, Michael Place e John Posnett simularam um hospital inglês hipotético que recebe emergências. Até 85% de ocupação média, o risco de faltar leito era pequeno. Aos 85%, faltaria leito em cerca de quatro dias por ano. Acima de 90%, as crises viravam rotina [@bagust1999]. O texto fala daquele modelo, com aquele tamanho.

O número saiu do artigo e virou meta. Nathan Proudlove deu nome ao problema: a falácia dos 85%. Não existe ocupação ideal que sirva a todo lugar. A ocupação é **resultado** de quanto chega, de quanto demora e de quantos leitos há. O que se escolhe é o nível de acesso, e a ocupação sai da conta. Grupos com menos variação aguentam ocupação maior com o mesmo acesso [@proudlove2019].

O tamanho também manda, e dá para ver com a fórmula de Erlang, criada para telefonia. O modelo supõe chegadas ao acaso e que quem não encontra lugar vai embora. Fixei a ocupação em 85% e mudei só o tamanho.

```svg alt="Cinco barras com a mesma ocupação de 85%. Com 5 lugares, 51% dos pedidos encontram tudo ocupado; com 10, 33%; com 20, 17%; com 50, 5%; com 200, 0,3%" legenda="A ocupação média é igual nas cinco linhas. O que muda é o tamanho do grupo. Quanto menor o grupo, mais vezes quem chega encontra tudo ocupado. A meta de 85% que funciona com 200 leitos falha com 5. Contas da aula, pela fórmula de Erlang."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">lugares</text><text x="388" y="24" font-size="15" fill="#a9b7c6" text-anchor="end">quem chega e acha tudo ocupado</text><text x="56" y="58" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">5</text><rect x="70" y="38" width="221" height="27" rx="4" fill="#fb8b8b"/><text x="299.02" y="58" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">51%</text><text x="56" y="94" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">10</text><rect x="70" y="74" width="141" height="27" rx="4" fill="#fb8b8b"/><text x="218.61" y="94" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">33%</text><text x="56" y="130" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">20</text><rect x="70" y="110" width="74" height="27" rx="4" fill="#fb8b8b"/><text x="152.39" y="130" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">17%</text><text x="56" y="166" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">50</text><rect x="70" y="146" width="23" height="27" rx="4" fill="#34d399"/><text x="100.78999999999999" y="166" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">5%</text><text x="56" y="202" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">200</text><rect x="70" y="182" width="3" height="27" rx="4" fill="#34d399"/><text x="81" y="202" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">0,3%</text><text x="200" y="242" font-size="15" fill="#facc15" text-anchor="middle">ocupação média: 85% em todas as linhas</text></svg>
```

Uma equipe de seis pessoas está no alto desse desenho. Ela não é um hospital, e quem pede ajuda à viação espera em vez de ir embora. A direção do efeito é a mesma: grupos pequenos precisam de proporcionalmente mais folga. As contas de fila estão em [aula:little] e [aula:cauda].

A contabilidade de custos tem um número gêmeo, de origem independente. Robert Kaplan e Steven Anderson precisavam dividir o custo de um departamento pelo tempo que ele realmente oferece. Sugeriram, como regra prática, supor que a **capacidade prática** é de 80% a 85% da teórica: de 40 horas, 32 a 35. Para pessoas, indicam 80%, com os outros 20% para pausas, chegada e saída, conversa e treinamento [@kaplan2004]. No mesmo texto, oferecem um caminho mais cuidadoso: procurar no histórico o mês de maior volume atendido sem atraso, sem queda de qualidade, sem hora extra e sem gente esgotada.

A primeira metade do conselho viajou mais que a segunda. Uma dissertação da Universidade Federal de Minas Gerais, sobre o custo de internações em hospitais públicos de Belo Horizonte, aplica um ajuste fixo de 80% a todos os recursos e cita a literatura do método como fundamento [@colares2022, p. 61]. Para comparar custos, é uma escolha comum e declarada. Para prometer trabalho, seria frágil: pela conta do começo desta parte, feriados e férias sozinhos já levam 11% do ano, e sobrariam 9 pontos para doença, reunião, treinamento e toda a urgência.

Repare ainda no que a contabilidade faz com o resto. No exemplo dos autores, a capacidade que ninguém usou aparece em dinheiro, em uma linha própria, como oportunidade de economia ou de crescimento [@kaplan2004]. É uma linha útil. É também o jeito mais rápido de perder a folga: quem lê o relatório vê 106.400 minutos sem uso e não vê a emergência que eles esperavam.

Então por que a viação usa 85%? Porque ali o número tem outra origem: 41 é o que caberia no pior período conhecido, e 41 é perto de 85% de 48. A porcentagem é o jeito curto de contar a decisão. Se o histórico fosse 30, 31, 33 e 34, o mesmo cuidado daria mais de 95%. Se fosse 10, 20, 40 e 58, daria perto de 60%. **Copie o raciocínio e deixe a porcentagem.**

::: experimento Monte a sua descida em uma hora
1. Pegue os últimos seis períodos, ou quantos houver.
2. Para cada um, anote os dias livres, e não o teto.
3. Some o que foi planejado e terminado, na unidade em que a equipe estima.
4. A diferença entre o livre e o usado no plano é o que fugiu. Anote em dias e em porcentagem.
5. Veja qual dos dois varia menos entre períodos.
6. Escreva a frase: "em quatro de cada cinco períodos parecidos com estes, cabem X dias".

Se não houver registro nenhum, comece hoje com um risco no papel a cada pedido que chega fora do plano, e o nome de quem atendeu trocado por uma letra. Três períodos depois, a conversa com a direção muda de tom.
:::

# linhas
## O feriado e as férias: o que a lei decide por você
Quem monta a folha trata férias como um número. No Brasil, elas são um direito com prazo, e o prazo muda o plano. As regras abaixo são da CLT, lida em 28 de dezembro de 2026 [@clt].

- Depois de doze meses de contrato, a pessoa adquire o direito. A empresa tem os doze meses seguintes para conceder (artigos 130 e 134).
- Se passar do prazo, paga em dobro (artigo 137).
- Com a concordância de quem tira, as férias podem ser divididas em até três períodos. Um deles tem pelo menos 14 dias corridos, e os outros, pelo menos 5 cada um. Elas não podem começar nos dois dias que antecedem feriado ou descanso semanal (artigo 134).
- A época é a que melhor atende à empresa (artigo 136), avisada por escrito com 30 dias de antecedência (artigo 135).

Leia como quem planeja. O prazo quer dizer que **férias adiadas não somem, elas se acumulam**. Uma equipe que segura três pessoas em março por causa de uma entrega terá as três no mesmo semestre, ou pagará dobrado. A folha da viação mostra 5 dias neste período. Uma folha boa mostra também o saldo que ainda precisa ser concedido e até quando.

Outra mudança tem data. A partir de 1º de janeiro de 2027, a licença-paternidade no Brasil passa a 10 dias, depois a 15 em 2028 e a 20 em 2029, este último passo com condição fiscal prevista na própria lei [@lei15371]. A folha de uma equipe com pais recentes muda na semana que vem. A forma decente de tratar isso é a mesma da licença-maternidade: uma ausência que a pessoa comunica quando quer, e que o plano absorve sem perguntar "logo agora?".

Isto é leitura para planejar, e não aconselhamento jurídico. Acordo coletivo, serviço público e contrato próprio mudam as regras. Confirme com quem cuida de pessoal.

## O plantão: três coisas com o mesmo nome
A folha tira 8 dias de plantão. Debaixo da palavra há três situações, e cada uma pesa diferente.

**Esperar em casa.** A CLT chama de sobreaviso, criou a figura para ferroviários e manda contar essas horas a um terço do salário normal, em escalas de no máximo 24 horas (artigo 244) [@clt]. Em 2012, o Tribunal Superior do Trabalho ajustou a Súmula 428. Levar o celular da empresa, sozinho, não é sobreaviso. Ficar em escala, controlada à distância, pronta para ser chamada no descanso, é [@tst428]. Quem planeja precisa saber que esse tempo tem dono e tem preço.

**Atender.** Quando o chamado chega, é trabalho, com hora de início e de fim.

**Estar pronta no horário comum.** Quem está de plantão às três da tarde trabalha com um ouvido no telefone. A folha da viação tira essa pessoa do plano, e faz bem.

O Google publica a regra que usa em suas equipes de confiabilidade. Pelo menos metade do tempo vai para engenharia. Do resto, no máximo 25% do tempo de cada pessoa é de plantão. Um incidente toma em média 6 horas, contando a investigação e o registro, e por isso o limite é de dois por turno de 12 horas [@googleoncall]. Os números são a escolha de uma empresa muito grande. A conta que ela faz serve a todos.

::: exemplo Quantas pessoas sustentam um plantão contínuo?
Duas pessoas de plantão ao mesmo tempo, em semanas inteiras, em um grupo de $N$. Cada uma fica de plantão $2/N$ das semanas. Exigir $2/N \le 0{,}25$ dá $N \ge 8$. Com seis pessoas, a fração é de um terço. Com quatro, metade.
:::

A viação tem seis pessoas. Se quisesse cobrir todas as noites com duas, cada uma passaria um terço do ano com o telefone na cabeceira. Nenhum ajuste de porcentagem na folha resolve isso. A capacidade para plantão contínuo não existe ali, e o honesto é dizer isso, reduzir a cobertura ou dividir a escala com outro grupo.

O custo do plantão também não cabe em horas. Carla Ziebertz e colegas analisaram 157 pessoas de várias profissões que faziam plantão a partir de casa, na Holanda. A quantidade de horas e de chamados não apareceu ligada ao cansaço. A **experiência** do plantão apareceu, sobretudo a tensão de não saber quando vai tocar [@ziebertz2015]. É um retrato de um momento só, com voluntárias e voluntários, e não prova causa. Ainda assim, ele muda a pergunta. Em vez de "quantas vezes tocou?", pergunte "você conseguiu descansar enquanto não tocava?".

## Reserva separada ou espalhada? Um hospital fechou uma sala para descobrir
A equipe sabe que cerca de 23 dias vão fugir. Onde guardá-los? Há dois desenhos.

- **Reserva dedicada.** Uma pessoa por período só atende urgência. As outras ficam protegidas.
- **Reserva espalhada.** Todas planejam menos, e quem estiver livre atende.

A cirurgia estudou exatamente isso, com muito mais dado do que a engenharia de software. No hospital Erasmus MC, em Roterdã, um grupo simulou os dois desenhos: uma sala só para emergências, ou um pouco de tempo reservado em cada sala comum. No simulador, espalhar ganhou com folga. A espera da emergência caiu de 74 para 8 minutos, e a hora extra caiu 20%. O hospital fechou a sala de emergência [@wullink2007].

A tese de Jeroen van Oostrum, da mesma universidade, mostra a peça que faz esse desenho funcionar. O hospital garante a cirurgia marcada, haja o que houver no dia, **desde que** a agenda daquela sala siga regras. Uma delas é trazer folga planejada. Quem monta a agenda sem folga perde a garantia [@vanoostrum2009, p. 108]. A folga deixa de ser um favor e vira a condição de um acordo.

Aí veio a conferência com a vida real. Elizabeth van Veen-Berkx e colegas, entre eles um dos autores da simulação, compararam 467.522 cirurgias em três hospitais universitários, antes e depois. No hospital que fechou a sala, o uso subiu um pouco e **a hora extra também subiu**, ao contrário do simulado. Os dois hospitais que mantiveram a sala dedicada melhoraram mais, com menos hora extra e menos cancelamento. A conclusão deles é a oposta da anterior: na prática, a sala dedicada saiu melhor [@vanveen2016].

Um hospital norueguês fez o caminho inverso. Passou de 17 salas mistas para 14 de cirurgia marcada e 3 de urgência, junto com uma nova forma de classificar e marcar. Fez 7,1% mais tempo de cirurgia, com 26% menos hora extra nas cirurgias marcadas. As próprias autorias avisam que várias mudanças vieram juntas e que não dá para separar o efeito de cada uma [@sandbaek2014].

Por que o simulador errou? O resumo não diz, e a hipótese a seguir é desta aula. No modelo, a folga espalhada fica guardada até a emergência chegar. Na vida, uma folga sem dono é ocupada antes: alguém vê um espaço livre na terça e encaixa mais uma. A reserva com dono resiste melhor porque alguém reclama quando a tiram.

| | Reserva dedicada | Reserva espalhada |
|---|---|---|
| Ganha quando | As urgências chegam o tempo todo e são parecidas | As urgências são raras ou pedem saberes diferentes |
| Perde quando | A pessoa de plantão não sabe resolver e chama as outras | Ninguém protege a folga, e ela é preenchida |
| Sinal de falha | Quem está na vez interrompe as mesmas duas pessoas | A folga some da folha já na segunda-feira |
| Na viação | Uma pessoa por semana na triagem | 30% de cada pessoa sem item marcado |

Uma pessoa por semana, em um grupo de seis, são 15 dias em três semanas, e a média das urgências é 23. O desenho dedicado sozinho não cobre a viação. A saída comum é misturar: uma pessoa na triagem, que resolve o que consegue, e uma folga menor nas outras. As entrevistas de Manuel Wiesche em quatro equipes ágeis mostram algo parecido surgindo sem ninguém mandar. Elas canalizavam o pedido do cliente para quem respondia pelo assunto, em vez de deixá-lo cair sobre quem estivesse por perto [@wiesche2021, p. 5].

## Quando os dias não se trocam: uma prova curta
A Iara tem 9 dias e três entregas pedem 15 dela. A primeira passada resolveu isso fazendo a conta por pessoa. Com mais pessoas e mais saberes, "por pessoa" deixa de ser suficiente, porque um mesmo dia pode servir a dois tipos de trabalho. Existe uma condição exata.

Cada tipo de trabalho $j$ pede $d_j$ dias e só pode ser feito por quem sabe fazê-lo. Cada pessoa $i$ tem $c_i$ dias livres. Para um conjunto $J$ de tipos, chame de $N(J)$ as pessoas que sabem fazer **pelo menos um** deles.

::: teorema Quando a lista cabe
É possível distribuir o trabalho, com frações de dia permitidas, se e somente se, para todo conjunto $J$ de tipos,
$$ \sum_{j \in J} d_j \;\le\; \sum_{i \in N(J)} c_i $$
:::

::: demonstracao
**Se cabe, a condição vale.** Todo o trabalho de $J$ é feito por pessoas de $N(J)$, e elas não gastam mais dias do que têm.

**Se a condição vale, cabe.** Desenhe uma rede. De uma origem saem setas para cada tipo $j$, com limite $d_j$. De cada tipo saem setas sem limite para quem sabe fazê-lo. De cada pessoa sai uma seta para o destino, com limite $c_i$. A lista cabe quando o maior fluxo possível é a soma de todos os $d_j$.

Pelo teorema do fluxo máximo e corte mínimo, esse fluxo é igual ao menor corte. Um corte de tamanho finito não pode passar pelas setas sem limite. Então, se os tipos de $J$ ficam do lado da origem, todas as pessoas de $N(J)$ ficam também. O corte vale $\sum_{j \notin J} d_j + \sum_{i \in N(J)} c_i$. Pela condição, o segundo termo é pelo menos $\sum_{j \in J} d_j$. Todo corte vale, portanto, pelo menos a soma de todos os $d_j$. O corte que separa só a origem vale exatamente isso. Logo o fluxo máximo é a soma, e a lista cabe.
:::

Na viação, tome $J$ = {bilheteria}. A soma dos pedidos é 15, e só a Iara está em $N(J)$, com 9. A condição falha, e nenhuma reorganização do resto conserta. O teorema também diz onde procurar: não é a pessoa que está sobrecarregada, é o **conjunto de saberes** que tem gente de menos.

## Ensinar uma segunda pessoa rende mais que ensinar todas
Se o problema é o conjunto de saberes, a tentação é treinar todo mundo em tudo. A indústria de carros mostrou que não precisa.

William Jordan, da General Motors, e Stephen Graves, do MIT, perguntaram quantos produtos cada fábrica deveria saber fazer quando a demanda é incerta. No exemplo deles, com dez fábricas e dez produtos, cada fábrica com o seu produto vende em média 853 unidades. Se todas souberem fazer tudo, 954. O achado é o meio do caminho: acrescentar dez ligações, no lugar certo, dá quase todo o ganho [@jordan1995, p. 10 e 14]. O lugar certo é formar uma **corrente**, em que cada fábrica faz dois produtos e divide um deles com a vizinha, até fechar a volta.

```svg alt="Três quadros com quatro pessoas e quatro saberes. No primeiro, cada pessoa liga a um saber. No segundo, cada pessoa liga ao seu e ao da vizinha, e a volta se fecha. No terceiro, todas ligam a todos" legenda="No quadro do meio, cada pessoa sabe duas coisas e divide uma com a vizinha. Um excesso de trabalho em qualquer saber pode ser empurrado pela corrente até quem tem tempo. Ela chega perto do terceiro quadro com metade das ligações."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><path d="M20 72L20 160" stroke="#6aaeff" stroke-width="2.4"/><path d="M51 72L51 160" stroke="#facc15" stroke-width="2.4"/><path d="M82 72L82 160" stroke="#34d399" stroke-width="2.4"/><path d="M113 72L113 160" stroke="#f472b6" stroke-width="2.4"/><circle cx="20" cy="50" r="6" fill="#6aaeff"/><path d="M11 72q9-18 18 0z" fill="#6aaeff"/><rect x="11" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><circle cx="51" cy="50" r="6" fill="#facc15"/><path d="M42 72q9-18 18 0z" fill="#facc15"/><rect x="42" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><circle cx="82" cy="50" r="6" fill="#34d399"/><path d="M73 72q9-18 18 0z" fill="#34d399"/><rect x="73" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><circle cx="113" cy="50" r="6" fill="#f472b6"/><path d="M104 72q9-18 18 0z" fill="#f472b6"/><rect x="104" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><text x="66.5" y="26" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">cada um no seu</text><text x="66.5" y="200" font-size="15" fill="#a9b7c6" text-anchor="middle">4 ligações</text><path d="M152 72L152 160" stroke="#6aaeff" stroke-width="2.4"/><path d="M183 72L183 160" stroke="#facc15" stroke-width="2.4"/><path d="M214 72L214 160" stroke="#34d399" stroke-width="2.4"/><path d="M245 72L245 160" stroke="#f472b6" stroke-width="2.4"/><path d="M152 72L183 160" stroke="#6aaeff" stroke-width="2.4"/><path d="M183 72L214 160" stroke="#facc15" stroke-width="2.4"/><path d="M214 72L245 160" stroke="#34d399" stroke-width="2.4"/><path d="M245 72L152 160" stroke="#f472b6" stroke-width="2.4"/><circle cx="152" cy="50" r="6" fill="#6aaeff"/><path d="M143 72q9-18 18 0z" fill="#6aaeff"/><rect x="143" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><circle cx="183" cy="50" r="6" fill="#facc15"/><path d="M174 72q9-18 18 0z" fill="#facc15"/><rect x="174" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><circle cx="214" cy="50" r="6" fill="#34d399"/><path d="M205 72q9-18 18 0z" fill="#34d399"/><rect x="205" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><circle cx="245" cy="50" r="6" fill="#f472b6"/><path d="M236 72q9-18 18 0z" fill="#f472b6"/><rect x="236" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><text x="198.5" y="26" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">a corrente</text><text x="198.5" y="200" font-size="15" fill="#a9b7c6" text-anchor="middle">8 ligações</text><path d="M284 72L284 160" stroke="#6aaeff" stroke-width="2.4"/><path d="M284 72L315 160" stroke="#6aaeff" stroke-width="2.4"/><path d="M284 72L346 160" stroke="#6aaeff" stroke-width="2.4"/><path d="M284 72L377 160" stroke="#6aaeff" stroke-width="2.4"/><path d="M315 72L284 160" stroke="#facc15" stroke-width="2.4"/><path d="M315 72L315 160" stroke="#facc15" stroke-width="2.4"/><path d="M315 72L346 160" stroke="#facc15" stroke-width="2.4"/><path d="M315 72L377 160" stroke="#facc15" stroke-width="2.4"/><path d="M346 72L284 160" stroke="#34d399" stroke-width="2.4"/><path d="M346 72L315 160" stroke="#34d399" stroke-width="2.4"/><path d="M346 72L346 160" stroke="#34d399" stroke-width="2.4"/><path d="M346 72L377 160" stroke="#34d399" stroke-width="2.4"/><path d="M377 72L284 160" stroke="#f472b6" stroke-width="2.4"/><path d="M377 72L315 160" stroke="#f472b6" stroke-width="2.4"/><path d="M377 72L346 160" stroke="#f472b6" stroke-width="2.4"/><path d="M377 72L377 160" stroke="#f472b6" stroke-width="2.4"/><circle cx="284" cy="50" r="6" fill="#6aaeff"/><path d="M275 72q9-18 18 0z" fill="#6aaeff"/><rect x="275" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><circle cx="315" cy="50" r="6" fill="#facc15"/><path d="M306 72q9-18 18 0z" fill="#facc15"/><rect x="306" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><circle cx="346" cy="50" r="6" fill="#34d399"/><path d="M337 72q9-18 18 0z" fill="#34d399"/><rect x="337" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><circle cx="377" cy="50" r="6" fill="#f472b6"/><path d="M368 72q9-18 18 0z" fill="#f472b6"/><rect x="368" y="158" width="18" height="18" rx="3" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><text x="330.5" y="26" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">todos em tudo</text><text x="330.5" y="200" font-size="15" fill="#a9b7c6" text-anchor="middle">16 ligações</text><text x="200" y="224" font-size="15" fill="#facc15" text-anchor="middle">pessoas em cima, saberes embaixo</text></svg>
```

Traduza para a viação. Beto aprende a bilheteria com a Iara. A Iara aprende o cadastro com outra pessoa. Cada uma ensina uma coisa e aprende outra. A tradução é desta aula: fábricas não esquecem o que aprenderam nem pedem demissão, e pessoas têm interesse próprio no que aprendem. Pergunte o que cada uma **quer** aprender antes de desenhar a corrente.

A conta do ensino também cabe na folha. Suponha que ensinar tome $t$ dias da Iara e $t$ dias de quem aprende, e que a pessoa nova leve $1/e$ dia para fazer o que a Iara faz em um. Sobram $9-t$ dias da Iara. Faltam $15-(9-t) = 6+t$ dias de trabalho dela, que custam $(6+t)/e$ dias a quem aprendeu. O outro lado tinha 14 dias de sobra. O plano fecha se

$$ t + \frac{6+t}{e} \le 14 $$

Com $t = 1$ e a pessoa nova trabalhando a dois terços da velocidade, dá $1 + 10{,}5 = 11{,}5$. Cabe. A meia velocidade, dá 15, e não cabe. O ensino paga a si mesmo já neste período só se for curto e a tarefa for acessível. Senão, é investimento, e uma das entregas espera.

Quanto o saber está concentrado por aí? Guilherme Avelino, Marco Tulio Valente e colegas, da Universidade Federal de Minas Gerais, calcularam o **fator caminhão** de 133 projetos populares do GitHub: o menor número de pessoas cuja saída deixaria mais da metade dos arquivos sem quem os conheça. Em 65% dos projetos, eram uma ou duas [@avelino2016, p. 1]. Quando perguntaram às equipes se a estimativa fazia sentido, 53% das respostas válidas concordaram ao menos em parte [@avelino2016, p. 9]. É uma medida aproximada, feita com o histórico de arquivos. E o nome, que imagina um atropelamento, tem uma versão melhor: chame de **fator férias**. A pergunta é a mesma, e a resposta interessa todo ano.

## Uma folha preenchida, e o que não entra nela
A folha da viação, com os dois degraus, a divisão por saber e o que ficou fora:

| Linha | Valor | De onde veio |
|---|---|---|
| Teto | 6 × 15 = 90 | Pessoas e dias úteis |
| Ausências com data | −19 | Calendário da equipe |
| Livre | 71 | |
| Fuga esperada | −23, de 18 a 29 | Quatro períodos: 25% a 41% |
| Planejável | 48, de 42 a 53 | |
| Prometido | 41 | Decisão tomada com a direção |
| Bilheteria, só Iara | 9 livres, 15 pedidos | Uma entrega espera |
| Férias a conceder | 40 dias até junho | Setor de pessoal |
| Se sobrar | Painel de atrasos, primeira metade | Prioridade da Nadir |
| Se faltar | Sai o ajuste do recibo | Combinado antes |
| Revisão | No fim de cada período | |

As duas últimas linhas antes da revisão são as mais úteis. "Se faltar" escrito antes poupa uma reunião tensa no último dia.

**O que não entra: o motivo da ausência.** "Consulta médica", "luto" e "tratamento" não ajudam a planejar. Dado sobre saúde é sensível na lei brasileira de proteção de dados, e a pergunta sobre finalidade está em [aula:lgpd]. Escreva "ausente, 3 dias". A folha também não tem a porcentagem de cada pessoa. Quem lê uma lista com o nome da Iara e "9 dias úteis de 15" conclui que ela rende pouco, e a verdade é que ela atendeu a bilheteria de todo mundo.

## Duas chefias pedem a mesma pessoa, e cada pedido cabe
A folha do período está boa. A semana de Beto, não. Ele tem 32 horas livres. Nadir contou com 20 delas para o cadastro novo. A área de atendimento, que divide Beto com a equipe, contou com 21 para o suporte. Cada uma olhou o próprio pedido e viu que cabia.

São 41 horas pedidas para 32 que existem. Beto percebe na segunda e não diz nada. Na quinta, ele entrega metade de cada coisa, e as duas áreas concluem que ele é lento.

Os interesses são legítimos. O atendimento tem passageiros na linha. Nadir tem uma data. Beto trabalha para duas pessoas e não quer escolher entre elas. **Nenhuma das duas mentiu sobre o tamanho do pedido. O que faltou foi alguém somar.**

A soma cabe em três linhas, por pessoa e por semana, e só para quem é dividido entre áreas:

| Beto, semana de 9 de março | Horas |
|---|---|
| Existem | 32 |
| Pedidas: cadastro 20, suporte 21 | 41 |
| Sobram pedidos | 9 |

Na prática da autora, quando a carga passa das horas, a semana vira uma **escolha**, com três saídas: outra pessoa, outra data ou menos escopo. Trabalhar além não entra na lista.

| Saída | A favor | Contra |
|---|---|---|
| Reservar dias fixos: segunda e terça para o suporte, o resto para o plano | Beto deixa de escolher a cada telefonema | O passageiro de quinta espera até segunda, ou fala com outra pessoa |
| O atendimento treina mais alguém | Resolve o mês que vem | Piora esta semana, porque ensinar custa horas |
| O cadastro perde um módulo | A data fica | Uma área fica sem o que pediu |

Quem decide? Beto não, porque não governa nenhuma das duas prioridades. Nadir também não, sozinha. Ela levou a tabela à chefia do atendimento e a Samuel, juntas as três pessoas, sem culpar o suporte: "cada pedido cabe; os dois, não". Eles fixaram os dois dias e tiraram o módulo de relatórios. Ninguém escolheu a melhor opção de todas, porque ela não existia.

O que se sabe sobre gente dividida? Uma pesquisa acompanhou 1.875 pessoas de uma grande organização de trabalho intelectual por cinco anos. Quando alguém passava a fazer parte de mais equipes, a avaliação de desempenho **caía** no período seguinte. No longo prazo, a relação se invertia, e participar de mais equipes andava junto com avaliações melhores. E havia o caminho contrário: quem ia bem recebia mais equipes [@vandebrake2018]. São associações, e a medida é a avaliação da própria empresa, que também erra. A última parte merece atenção de quem planeja: a sobrecarga procura quem é bom.

**O preço da escolha.** Passageiros esperaram mais em três dias da semana, e essa conta apareceu no atendimento, e não no plano de Nadir. Ela a pôs na folha, para que ninguém comemorasse uma eficiência que era só espera em outro lugar.

::: exercicio Some a semana de alguém
Escolha uma pessoa que atende duas áreas. Com a ajuda dela, escreva as três linhas da semana que vem. Se passar das horas, escreva a mensagem às duas chefias, em até cinco frases. Decida antes, com ela, o que pode ser mostrado.
:::
::: solucao
Uma versão: "A Rosa tem 30 horas na semana que vem, e os pedidos somam 38. Cada um cabe sozinho. Podemos fixar dois dias para uma área, passar o inventário a outra pessoa ou adiar o relatório uma semana. A escolha é de vocês duas, e precisamos dela até sexta. Até lá, a Rosa segue com o que vence primeiro."

**Correção, de 0 a 5.** A soma foi feita com a pessoa, e não sobre ela (1). Mostra que cada pedido, sozinho, era razoável (1). Traz saídas que não dependem de hora extra (1). Leva a escolha a quem governa as duas prioridades (1). Diz o que acontece até a resposta (1).
:::

**Um degrau acima.** Quem é principal procura as pessoas que aparecem em mais de uma folha, porque nenhuma folha, sozinha, mostra o excesso. Uma diretora decide quantas áreas podem dividir a mesma pessoa e quem desempata. Sem isso, quem desempata é a pessoa mais educada da equipe, às nove da noite.

# quebre
## Uma companhia aérea com pilotos de sobra cancelou dois mil voos
Em setembro de 2017, a Ryanair avisou que cancelaria voos por seis semanas. Ela se apresentava como a maior empresa aérea da Europa, e a causa foi a conta desta aula.

O calendário de folgas da empresa ia de abril a março. A autoridade irlandesa de aviação queria que passasse a ir de janeiro a dezembro, e os dois combinaram uma transição de nove meses, de abril a dezembro de 2017. O direito a férias precisava caber nesse período mais curto. A empresa marcou um volume excepcional de meses de folga em setembro e outubro. As escalas saíam com até quatro semanas de antecedência e com cerca de 4% dos serviços sem piloto. Uns 2% dos voos diários ficaram descobertos [@ryanair2018, p. 5].

A saída foi cancelar cerca de 2.000 dos 130.000 voos marcados para os dois meses, segundo o relatório anual [@ryanair2018, p. 5]. O comunicado da época fala em 2.100 e em 315 mil clientes atingidos, com custo previsto de até 25 milhões de euros nos cancelamentos e de outros 25 milhões em vales. A empresa também voou com 25 aviões a menos no inverno, para poder conceder as folgas [@ryanair2017].

Agora o detalhe que torna o caso tão útil. O mesmo comunicado responde à pergunta "faltam pilotos?". Diz que não: são mais de 4.200, mais de dez por avião, e cada avião precisa de quatro por dia [@ryanair2017]. No total do ano, sobrava gente. **O teto estava certo, o total estava certo, e o mês estava errado.** É o erro dos 40 contra 48, com o tempo no lugar da Iara: um piloto livre em fevereiro não voa em outubro.

Leia também o que a fonte não conta. As duas são da própria empresa. O comunicado nega falta de pilotos, atribui as críticas a concorrentes e diz que não atenderá a cartas anônimas nem à participação de sindicatos nas reuniões internas. A versão dos pilotos não está nesses documentos, e ela faz falta. O relatório admite uma falha sistêmica e aponta o que deveria ter sido feito: contratar um pouco mais no primeiro semestre [@ryanair2018, p. 5]. Um ponto não está em disputa. A ausência era conhecida desde o começo do ano. Ninguém foi surpreendido pelas férias. Elas não estavam na conta de quem vendia passagens.

::: exemplo A pergunta que teria achado o problema em abril
"Some os dias de folga que ainda precisamos conceder. Divida pelos meses que faltam. Em que mês esse número passa do que conseguimos cobrir?" Leva uma tarde. Faça a mesma pergunta à sua equipe em julho, para dezembro.
:::

## Prometer a média pode destruir a média
A opção de prometer 48 parecia honesta: é o que o histórico sustenta. Ela esconde uma armadilha que só aparece depois de alguns períodos.

Nelson Repenning e John Sterman, do MIT, passaram anos em fábricas e centros de projeto para entender por que melhorias boas morrem. A explicação deles tem duas engrenagens. Trabalhar mais produz agora. Melhorar o modo de trabalhar produz depois, e por muito tempo. Quando a pressão sobe, as pessoas cortam a segunda para fazer a primeira. O resultado melhora por algumas semanas, porque o processo não piora no mesmo dia. Aí ele piora, a pressão sobe de novo, e o ciclo se fecha. Eles o chamam de **armadilha da capacidade** [@repenning2001a, p. 70-73].

Em outro artigo, Repenning mostrou com um modelo que o apagar de incêndios pode se sustentar sozinho. Existe um ponto de virada. Um choque de 20% a mais de trabalho em um único ano, e o sistema volta ao normal. Um de 25%, e ele nunca volta, mesmo que a carga retorne ao que era [@repenning2001b, p. 13-14]. Quanto mais ocupado o sistema, menor o choque que o derruba [@repenning2001b, p. 23].

Dá para ver a ideia com os números da viação. O programa abaixo é um brinquedo desta aula, com regras inventadas. A equipe tem 71 dias livres por período e começa com 23 de urgência. O que sobra depois do prometido vai para prevenção, até 5 dias. A cada período a urgência cresce 3 dias, porque o sistema envelhece, e cada dia de prevenção tira 0,8. A lista mostra a urgência em oito períodos, e o último número é o total entregue. O `8` na segunda coluna é um susto de 8 dias no terceiro período.

```python rodar
def simular(promessa, choque=0):
    urgencia, linha, feito = 23, [], 0
    for periodo in range(1, 9):
        hoje = urgencia + (choque if periodo == 3 else 0)
        entregue = min(promessa, 71 - hoje)
        sobra = 71 - hoje - entregue
        prevencao = min(5, sobra)
        feito += entregue
        linha.append(round(hoje))
        urgencia = max(8, hoje + 3 - 0.8 * prevencao)
    return linha, round(feito)


for promessa in (48, 41, 36):
    for choque in (0, 8):
        linha, feito = simular(promessa, choque)
        print(promessa, choque, linha, feito)
```

Leia a primeira linha. Prometendo 48, nada sobra para prevenir, e a urgência sobe de 23 para 44. A promessa que era a média do histórico **deixou de caber por causa dela mesma**. Prometendo 41 sem susto, a urgência cai até 16, e em oito períodos sai mais trabalho do que prometendo 48. Com o susto, 41 também entra na espiral. Só a promessa de 36 se recupera sozinha.

```svg alt="Três linhas de urgência em oito períodos, com um susto no terceiro. Prometendo 48, sobe até 52 dias. Prometendo 41, sobe até 43. Prometendo 36, desce de 29 para 24" legenda="As três linhas levam o mesmo susto no período 3. Só a verde volta a descer, porque ali sobra tempo para tratar a origem das urgências. Números de brinquedo, do programa acima."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M46 22V206H380" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="38" y="172.0" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><path d="M46 167H372" stroke="#334155" stroke-width="1"/><text x="38" y="133.0" font-size="15" fill="#a9b7c6" text-anchor="end">30</text><path d="M46 128H372" stroke="#334155" stroke-width="1"/><text x="38" y="94.0" font-size="15" fill="#a9b7c6" text-anchor="end">40</text><path d="M46 89H372" stroke="#334155" stroke-width="1"/><text x="38" y="55.0" font-size="15" fill="#a9b7c6" text-anchor="end">50</text><path d="M46 50H372" stroke="#334155" stroke-width="1"/><text x="46" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="87" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="128" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="169" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="210" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="251" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="292" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">7</text><text x="333" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><path d="M128 22V206" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 5"/><text x="122" y="36" font-size="15" fill="#a9b7c6" text-anchor="end">susto</text><path d="M46 155L87 144L128 101L169 89L210 77L251 66L292 54L333 42" fill="none" stroke="#fb8b8b" stroke-width="4"/><path d="M46 155L87 159L128 132L169 124L210 112L251 101L292 89L333 77" fill="none" stroke="#facc15" stroke-width="4" stroke-dasharray="10 4"/><path d="M46 155L87 159L128 132L169 136L210 140L251 144L292 148L333 151" fill="none" stroke="#34d399" stroke-width="4" stroke-dasharray="3 4"/><text x="238.70000000000002" y="49.849999999999994" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">promete 48</text><text x="296.1" y="120.3" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">promete 41</text><text x="251" y="184.55" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">promete 36</text><text x="200" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">período (na vertical, dias de urgência)</text></svg>
```

O ponto de virada sai da conta. A urgência fica parada quando a prevenção vale $3/0{,}8 = 3{,}75$ dias. Para sobrar isso, a urgência $U$ precisa obedecer a $71 - P - U \ge 3{,}75$. Prometendo $P = 48$, o limite é 19,25, e a viação já começa acima dele. Com 41, é 26,25. Com 36, é 31,25.

Os números são de brinquedo, e a estrutura vem de pesquisa. O que muda na prática: a folga entre 41 e 48 só protege se tiver **destino**. Se a sobra vira mais um item da lista, a conta é a da primeira linha.

::: limite Nem todo aperto vira espiral
Melvin Chiang, em dissertação no MIT, modelou uma empresa iniciante de engenharia onde esperava achar incêndio permanente. Achou pouco. Ele atribui isso em boa parte à flexibilidade: as pessoas trocavam de tarefa com facilidade [@chiang2008, p. 2]. É uma empresa e um modelo. A espiral pede três ingredientes juntos: prevenção que se pode adiar, demora entre o corte e a consequência, e pouca sobra. Falte um deles, e ela não se forma.
:::

## Hora extra: a conta que parece somar e deixa de somar
A arquitetura da primeira passada recusou cobrir a diferença com horas extras. O motivo dado foi custo e cansaço. Existe um motivo mais frio.

John Pencavel, de Stanford, voltou a dados da Primeira Guerra. Fábricas britânicas de munição registraram horas e produção, em boa parte de mulheres que faziam peças contadas uma a uma. Até 49 horas por semana, produzir era proporcional ao tempo. Dali em diante, cada hora rendia menos. O máximo ficava por volta de 63 horas, e a produção com 70 pouco diferia da produção com 56 [@pencavel2014, p. 15]. Semanas sem dia de descanso produziam cerca de 10% menos que outras com o mesmo número de horas [@pencavel2014, p. 25].

```svg alt="Curva de produção por horas semanais. Sobe em linha reta até 49 horas, dobra, chega ao topo perto de 63 e desce um pouco. Os pontos de 56 e de 70 horas estão na mesma altura" legenda="A linha azul é a produção estimada por semana; a tracejada, o que se esperaria se cada hora rendesse igual. Os dois pontos amarelos estão a 14 horas de distância e quase na mesma altura. Desenho da aula, com os coeficientes publicados na tabela do estudo."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M52 24V204H384" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M172 98L267 31" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M60.6 177.9L69.2 171.7L77.8 165.6L86.4 159.5L95.0 153.4L103.6 147.3L112.2 141.2L120.8 135.1L129.4 128.9L138.0 122.8L146.6 116.7L155.2 110.6L163.8 104.5L172.4 98.4L181.0 92.5L189.6 87.0L198.2 82.0L206.8 77.4L215.4 73.3L224.0 69.6L232.6 66.4L241.2 63.5L249.8 61.2L258.4 59.2L267.0 57.7L275.6 56.7L284.2 56.1L292.8 55.9L301.4 56.1L310.0 56.8L318.6 58.0L327.2 59.6L335.8 61.6L344.4 64.0L353.0 66.9L361.6 70.3L370.2 74.0" fill="none" stroke="#6aaeff" stroke-width="4"/><text x="95.0" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">40</text><text x="172.39999999999998" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">49</text><text x="232.6" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">56</text><text x="292.79999999999995" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">63</text><text x="353.0" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">70</text><circle cx="232.6" cy="66.4" r="6" fill="#facc15"/><path d="M232.6 74V204" stroke="#facc15" stroke-width="1.5" stroke-dasharray="3 4"/><circle cx="353.0" cy="66.9" r="6" fill="#facc15"/><path d="M353.0 75V204" stroke="#facc15" stroke-width="1.5" stroke-dasharray="3 4"/><rect x="189" y="105" width="208" height="24" fill="#0f1419"/><text x="292.79999999999995" y="121.57575757575758" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">quase a mesma produção</text><text x="241.2" y="36" font-size="15" fill="#a9b7c6" text-anchor="end">se rendesse igual</text><text x="60" y="190" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">produção</text><text x="200" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">horas de trabalho na semana</text></svg>
```

De 56 para 70 são 14 horas a mais na semana em troca de quase nada. E a planilha registraria capacidade 25% maior.

A distância entre esse trabalho e o de uma equipe de sistemas é enorme. Peça contada não é código, e guerra não é entrega de fim de trimestre. O próprio autor diz que o limite pode ser outro para outros trabalhos. Não sabemos o ponto em que a curva dobra para quem programa. A lição que atravessa é a forma: **horas e capacidade se separam a partir de algum ponto**, e quem planeja com horas depois dele planeja com um número que não existe.

No Brasil, a hora extra também tem limite de duas por dia, com acordo, e acréscimo de pelo menos 50% [@clt]. Uma folha de capacidade que só fecha com hora extra todo mês não descreve um esforço. Descreve uma vaga aberta que ninguém anunciou.

## Alguém absorve a diferença, e não é por sorteio
Quando a lista não cabe e ninguém diz isso, a diferença não evapora. Ela vai para a noite de alguém, ou para as tarefas que ninguém quer. Há pesquisa sobre quem fica com elas.

Linda Babcock, Maria Recalde, Lise Vesterlund e Laurie Weingart estudaram tarefas que todo grupo precisa que alguém faça e que não ajudam a carreira de quem faz. Em um laboratório com grupos anônimos, mulheres se ofereceram cerca de 50% mais que homens [@babcock2017, p. 717]. Quando o grupo só tinha mulheres, ou só homens, a diferença sumiu [@babcock2017, p. 726]. Isso derruba a explicação de que "elas gostam mais disso". O que muda o comportamento é a **expectativa** sobre quem vai ceder. Em uma universidade, mulheres eram 24,7% do corpo docente e 37,5% de um comitê desse tipo [@babcock2017, p. 718].

São estudantes de graduação em um jogo e uma universidade, nos Estados Unidos. O suporte de uma equipe de sistemas tem o mesmo desenho: alguém precisa atender, todos preferem que seja outra pessoa, e atender não aparece na avaliação. O remédio que decorre do estudo é não pedir voluntários. Uma **escala** com rodízio não depende de quem cede primeiro.

A folha de capacidade pode mostrar isso ou esconder. "Fugiram 32%" esconde. "Fugiram 23 dias, e 14 deles foram de duas pessoas" mostra. Faça essa conta em uma conversa da equipe, e não em um relatório para cima.

## Quando medir capacidade vira vigiar gente
A folha desta aula pede dados sobre o tempo das pessoas. O mesmo dado pode servir para prometer menos ou para cobrar mais. Três sinais de que mudou de lado:

- **A unidade desceu.** Era por equipe e por período, e virou por pessoa e por hora.
- **A fuga virou meta.** Alguém mandou "baixar os 32% para 20%". A resposta mais barata é parar de registrar suporte. O número cai, e o suporte continua.
- **O número saiu da sala.** Outra área usa a porcentagem para comparar equipes.

Nichols chega ao mesmo lugar pelo lado de quem coleta: um registro com mais de metade da semana em trabalho direto o fazia desconfiar do dado, e não aplaudir a pessoa [@jones2021, p. 14]. Um registro bom demais costuma ser um registro feito para agradar.

::: debate A capacidade deve ser contada em tempo ou em trabalho terminado?
**A favor do tempo.** Mostra férias, plantão e saberes raros. Permite perguntar para onde foi o dia. Funciona na primeira semana, sem histórico de entregas.

**A favor do trabalho terminado.** Não exige que ninguém registre horas. Já traz embutidas as interrupções. É mais difícil de usar contra uma pessoa.

**Onde cada lado tem razão.** Para prometer uma data, o trabalho terminado erra menos, desde que os itens e a equipe se pareçam com os de antes. Para decidir contratar, reduzir plantão ou ensinar alguém, só o tempo mostra a causa. A viação usa o tempo na folha e confere, no fim, quantos itens saíram. Se as duas contas discordarem por três períodos, uma delas está medindo outra coisa.
:::

# agora
## Exercícios, da folha à prova

::: exercicio 1. A biblioteca do bairro
Uma biblioteca tem 5 pessoas e planeja 20 dias úteis. Há um feriado, 10 dias de férias marcadas e um treinamento de 4 dias para uma pessoa. Nos três últimos meses, fugiram do plano 14 dias de 50 livres, 18 de 44 e 12 de 58. Calcule o teto, a livre e o planejável de duas maneiras: por porcentagem do total e por quantidade de dias. Qual você usaria?
:::

::: solucao
O teto é $5 \times 20 = 100$. O feriado tira 5, as férias 10 e o treinamento 4. A livre é 81.

**Por porcentagem.** Fugiram $14+18+12 = 44$ dias de $50+44+58 = 152$. São 28,9%. O planejável é $81 \times 0{,}711 \approx 57{,}6$.

**Por quantidade.** Fugiram em média $44/3 \approx 14{,}7$ dias. O planejável é $81 - 14{,}7 \approx 66{,}3$.

As porcentagens foram 28%, 41% e 21%. Note a ordem: o mês com menos gente foi o que mais fugiu, em porcentagem **e** em dias. Isso sugere que a fuga não acompanha o tamanho da equipe. Com 81 dias livres, bem mais que nos meses anteriores, a porcentagem exagera a perda, e a quantidade é o melhor palpite. Três meses não decidem isso. A resposta prudente é prometer perto de 58, dizer que pode chegar a 66 e deixar o próximo item da lista pronto.
:::

::: exercicio 2. Descontou duas vezes?
Uma equipe terminou em média 24 itens por quinzena no último semestre. A coordenadora escreve: "como 30% do tempo vai para suporte, vamos planejar 17". No próximo período, uma das 6 pessoas estará fora a quinzena toda. O que você escreveria no lugar?
:::

::: solucao
Os 24 itens foram feitos com o suporte acontecendo. Descontar 30% outra vez cobra o suporte duas vezes. O ajuste que falta é o do calendário: 5 pessoas no lugar de 6, ou $24 \times 5/6 = 20$ itens.

Faltam duas perguntas antes de escrever 20. Quem sai é a única que sabe fazer algum dos itens? O suporte encolhe com a equipe ou fica do mesmo tamanho para cinco? Se ficar do mesmo tamanho, 20 é otimista.
:::

::: exercicio 3. O peso do erro
Com o histórico da viação (41,9; 48,3; 49,7; 53,2 dias que teriam cabido), a direção diz: "prometer um dia a mais custa quatro vezes o que custa prometer um dia a menos". Que fração a fórmula manda usar? O que ela consegue dizer com quatro dados?
:::

::: solucao
$F(q^{*}) = 1/(1+4) = 0{,}20$. A promessa deveria falhar em um quinto dos períodos.

Com quatro dados, a função $F$ do histórico salta de 0 para 0,25 em 41,9. O valor 0,20 cai antes do primeiro salto, e a conta escolhe 41,9, o menor dado. O teorema do próximo pior conta a mesma história por outro caminho: quem promete o pior dos quatro falha em cerca de 1 vez em 5. Os dois concordam em 0,20. A viação, sem saber, já agia como quem acha que quebrar a promessa dói quatro vezes mais.
:::

::: exercicio 4. A lista cabe?
Três tipos de trabalho: mapas (12 dias), cadastro (10) e site (8). Rui sabe mapas e cadastro, e tem 9 dias. Lena sabe cadastro e site, 11 dias. Caio sabe mapas, 10 dias. O total pedido é 30, e o total livre é 30. Cabe? E se o Caio tiver 6 dias e a Lena 15?
:::

::: solucao
Verifique os conjuntos. Mapas: 12 contra Rui e Caio, 19. Cadastro: 10 contra Rui e Lena, 20. Site: 8 contra Lena, 11. Mapas e cadastro: 22 contra 30. Mapas e site: 20 contra 30. Cadastro e site: 18 contra 20. Os três: 30 contra 30. Todas valem, e cabe, sem nenhuma folga. Um arranjo: Caio faz 10 de mapas; Rui faz 2 de mapas e 7 de cadastro; Lena faz 3 de cadastro e 8 de site.

No segundo caso, o total continua 30. Mapas: 12 contra $9+6 = 15$, vale. Mapas e cadastro: 22 contra 30. Site: 8 contra 15. Cadastro e site: 18 contra 24. Também cabe: Caio faz 6 de mapas, Rui faz 6 de mapas e 3 de cadastro, Lena faz 7 de cadastro e 8 de site.

Nos dois casos, cabe no papel com 100% de ocupação. Pela parte sobre a descida, uma equipe de três pessoas sem sobra vai falhar assim que alguém espirrar. A condição do teorema é **necessária** para prometer, e está longe de ser prudente.
:::

::: exercicio 5. Sair da espiral
No brinquedo da viação, com promessa de 41 e o susto no terceiro período, a urgência sobe até 43 e saem 292 dias em oito períodos. Alguém propõe reduzir a promessa depois do susto: 34 nos períodos 4 e 5, 36 no 6, 38 no 7 e 41 no 8. A urgência fica em 23, 22, 29, 31, 30, 29, 28 e 27. Quantos dias são entregues? O que isso ensina sobre renegociar?
:::

::: solucao
Nos três primeiros, 41, 41 e 41, porque $71-29 = 42$ ainda dá. Depois, 34, 34, 36, 38 e 41. A soma é 306. São 14 a mais do que insistir em 41, e a urgência termina em 27, e não em 43.

Prometer menos durante um tempo entregou mais. O ganho não aparece no período 4, em que se vê uma promessa cair de 41 para 34. Aparece depois, quando ninguém mais liga uma coisa à outra. Por isso a redução precisa ser combinada com data de volta e com a urgência medida, para que a direção veja a causa. A conversa em si é assunto de [aula:renegociar].
:::

::: exercicio 6. Juntar folgas (demonstração)
Duas equipes têm urgências aleatórias $X_1$ e $X_2$ e folgas $r_1$ e $r_2$. O trabalho que transborda é $(X_i - r_i)^{+}$. Mostre que juntar as equipes nunca aumenta o transbordo. Depois explique por que o hospital que juntou as folgas teve mais hora extra.
:::

::: solucao
Para quaisquer números $a$ e $b$, vale $(a+b)^{+} \le a^{+} + b^{+}$. Se $a+b \le 0$, o lado esquerdo é zero. Se $a+b > 0$, ele é $a+b$, e cada parcela é no máximo a sua parte positiva. Tome $a = X_1 - r_1$ e $b = X_2 - r_2$:

$$ (X_1 + X_2 - r_1 - r_2)^{+} \le (X_1 - r_1)^{+} + (X_2 - r_2)^{+} $$

A desigualdade vale em cada resultado possível, e portanto também na média. Ela não pede independência.

A prova usa três suposições silenciosas. Qualquer pessoa atende qualquer urgência. Trocar de trabalho não custa nada. A folga continua guardada até a urgência chegar. No hospital, juntar foi espalhar a reserva por muitas salas, cada uma com quem defende a própria agenda. A terceira suposição é a mais frágil. O teorema está certo, e a sala de cirurgia não é o lugar que ele descreve.
:::

## Um caso de qualificação: a central de exames
::: exercicio 7. Quanto a central pode prometer?
Uma central pública de exames fictícia tem 8 pessoas de análise e vai planejar um mês de 20 dias. A secretaria quer que ela assuma um mutirão de 95 dias-pessoa. Os dados, inventados:

- **Calendário.** 24 dias de ausência com data. Livre: 136.
- **Histórico, cinco meses** (livres, fuga): (130, 39), (142, 50), (120, 51), (138, 41), (128, 55).
- **Fuga.** Pedidos urgentes de hospitais e máquina parada. A máquina responde por mais da metade nos meses 3 e 5.
- **Saberes.** 40 dos 95 dias do mutirão exigem validação, que só duas pessoas podem assinar. Elas têm 30 dias livres ao todo.
- **Conflito.** A gerente diz que a equipe "enrola" e mostra que, em um mês do ano passado, saíram 98 dias. A equipe responde que naquele mês todas fizeram plantão no fim de semana, sem registro.
- **Pressão.** Se a central recusar, o mutirão vai para uma empresa contratada, e a secretaria já falou em "rever o tamanho da equipe".

Escreva a resposta à secretaria em até uma página. Diga quanto promete, com que risco, o que pede em troca e o que faz com o dado do ano passado.
:::

::: solucao Uma resposta defensável, comentada
**A conta geral.** Fugiram 236 dias de 658, 35,9%. O planejável é de cerca de 87 dias. Mês a mês, com 136 livres, teriam cabido de 77,6 a 95,6 pela porcentagem, e de 81 a 97 pela quantidade. Os 95 pedidos só caberiam no melhor mês. Prometer 95 é prometer algo que falha na maioria das vezes.

**A conta que manda.** A validação pede 40 e tem 30. Mesmo que o total coubesse, faltariam 10 dias de assinatura. Nenhuma hora extra das outras seis pessoas resolve. Quem começa pela média gasta a página inteira na conta errada.

**O dado do ano passado.** Ele prova que 98 saíram uma vez, com trabalho no fim de semana que ninguém registrou. Não é capacidade da jornada. É também um passivo: trabalho sem registro precisa ir ao setor de pessoal, e a resposta à secretaria não deve usá-lo como meta. Responda sem acusar: "esse mês incluiu fins de semana; para comparar, precisamos das horas".

**A proposta.** Prometer 75 dias neste mês, o que cabe até no pior dos cinco, com 30 de validação. Usar parte da sobra esperada para tratar a máquina, que explica os dois piores meses. Pedir três coisas: autorização para habilitar uma terceira pessoa a validar, uma decisão sobre qual exame fica para o mês seguinte e uma data de revisão. Os 20 dias restantes, dos quais 10 de validação, vão para o segundo mês.

**O risco, dito.** Com cinco meses de histórico, e se o próximo for parecido, há cerca de 1 chance em 6 de vir um mês pior que todos.

**Outra resposta também se sustenta.** Aceitar os 95 com reforço contratado só para as etapas que não exigem assinatura, e a validação em dois meses. Protege o vínculo com a secretaria. Custa supervisão, que sai das mesmas duas pessoas, e por isso a promessa de validação teria de cair abaixo de 30. É preferível se a ameaça de corte for concreta e o contrato puder ser curto.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Número | 136, 95 ou 87 sem faixa | 87 com faixa e um valor prometido menor | Mostra as duas contas e diz qual restrição manda |
| Saber raro | Não aparece | Vê que faltam 10 dias de validação | Trata a habilitação como parte da proposta, com custo |
| Dado do ano passado | Aceita como meta ou ignora | Explica por que não compara | Vê o trabalho sem registro como problema a corrigir |
| Causa da fuga | "Reduzir urgências" | Nota a máquina nos meses 3 e 5 | Reserva dias para ela e diz como saberá se funcionou |
| Pressão | Cede ou acusa | Oferece alternativa | Dá à secretaria uma escolha com preço dos dois lados |

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Em equipes de software, o trabalho que chega sem aviso acompanha o tamanho da equipe no período (porcentagem) ou o tamanho do sistema que ela mantém (quantidade)?

**Por que importa.** A resposta decide se a folha deve descontar 32% ou 23 dias, e o erro é maior justamente nos meses de férias.

**Método.** Estudo observacional com repetição no tempo. De 8 a 12 equipes, 12 períodos cada. A cada período, registre dias livres, dias planejados terminados e pedidos não planejados. Ajuste dois modelos por equipe, um com a fuga proporcional aos dias livres e outro com a fuga constante, e compare o erro ao prever o período seguinte, que nenhum dos dois viu.

**Dado.** Sistema de tarefas mais um registro curto ao fim de cada dia. O artigo de Morakot Choetkiertikul e colegas mostra que dá para reconstruir, do histórico público de cinco projetos abertos, o que foi comprometido e o que foi entregue em 3.834 iterações [@choetkiertikul2018, p. 1 e 4]. Serve de treino para o método antes de pedir acesso a empresas.

**Ameaças à validade.** Quem aceita registrar costuma ser quem já cuida do assunto. O registro muda o comportamento. Nos meses de férias, o tipo de pedido também muda, e não só a quantidade: compare os mesmos meses em anos diferentes, se houver.

**Ética.** Nenhum dado por pessoa sai da equipe. O motivo de ausência não é coletado. A equipe vê o resultado antes de qualquer chefia.

# lembrar
## O que está firme e o que é aposta
**Provado, dentro das suposições.** O desconto duplo erra por um fator conhecido. O próximo período tem 1 chance em $n+1$ de ser o pior de todos. A melhor promessa depende da razão entre os custos dos dois erros. A lista cabe exatamente quando cada conjunto de saberes tem gente suficiente.

**Medido, em outros lugares.** A hora depois de certo ponto rende menos, em fábricas de 1915. Ocupação alta com variação produz falta, em hospitais simulados. A tarefa sem prestígio cai sobre quem se espera que aceite, em laboratório e em uma universidade. Faltas passam do índice previsto na maioria dos estudos da enfermagem brasileira.

**Aposta razoável.** Que esses resultados valem para uma equipe de sistemas. Que 41 é melhor promessa que 48 na viação. Que dar destino à folga evita a espiral. Cada uma pode ser testada na sua equipe em poucos meses.

## O que ainda se discute
**Reserva com dono ou espalhada.** É a disputa mais instrutiva da aula, porque o mesmo grupo de pesquisa ajudou a produzir as duas respostas. A simulação disse uma coisa, e a medição disse outra [@wullink2007; @vanveen2016]. Para software, não encontramos nesta busca um estudo que compare os dois desenhos com dados de antes e depois.

**Quanto da fuga é problema.** Wiesche encontrou interrupções que atrapalham e outras que ajudam: uma pergunta na hora certa evita dias de trabalho errado [@wiesche2021, p. 1]. Uma equipe com fuga de 5% pode estar protegida, ou pode ter parado de ouvir quem usa o sistema. A meta de fuga zero é ruim mesmo quando é possível.

**Automatizar a folha.** Já existem modelos que preveem a entrega de uma iteração com o histórico [@choetkiertikul2018]. Eles usam dados de projetos abertos, e a capacidade ali não tem férias registradas nem plantão. Uma previsão que acerta na média pode errar toda vez que a Iara sai. Antes de confiar em uma, pergunte se ela sabe quem está de férias.

## Três perguntas abertas e como investigar cada uma
::: aberto Quanta folga uma equipe pequena precisa?
**Por que está aberta:** Proudlove mostra que não há ocupação ideal única e que a resposta depende de tamanho e variação [@proudlove2019]. Falta a curva para trabalho de conhecimento.
**Método:** acompanhar equipes de tamanhos diferentes e medir, por período, a ocupação prometida e a fração de promessas quebradas.
**Dado:** promessa escrita no começo e resultado no fim, por pelo menos 12 períodos.
**Ameaça:** equipes folgadas podem ser as que têm trabalho mais previsível.
**O que mudaria a conclusão:** se o tamanho não importar, a analogia com leitos falha, e a explicação está na dependência entre pessoas.
:::

::: aberto O índice de ausências deve ser igual para todos?
**Por que está aberta:** a revisão da enfermagem encontrou taxas de 0% a 44,7% e métodos de cálculo que não se comparam [@guardalupe2025, p. 1 e 17].
**Método:** recalcular as taxas de vários hospitais com uma só fórmula e testar um índice por tipo de unidade.
**Dado:** escalas previstas e cumpridas, sem motivo individual.
**Ameaça:** hospitais com falta crônica registram pior.
**O que mudaria a conclusão:** se a variação for quase toda entre métodos, e não entre lugares, um índice único volta a ser defensável.
:::

::: aberto A escala reduz a desigualdade no trabalho invisível?
**Por que está aberta:** o experimento de Babcock e colegas explica por que o pedido de voluntários distribui mal [@babcock2017]. Ele não testou o rodízio em uma equipe real de tecnologia.
**Método:** equipes que passam de voluntariado para escala em datas sorteadas, para comparar antes e depois em momentos diferentes.
**Dado:** quem atendeu cada pedido, por semana, e quem foi promovido um ano depois.
**Ameaça:** o rodízio no papel pode esconder que as mesmas pessoas continuam sendo chamadas por mensagem.
**O que mudaria a conclusão:** se a distribuição não mudar, o problema está em quem é procurado, e não em quem se oferece.
:::

## Leve isto para a segunda-feira
Uma folha, sete perguntas:

1. Quantos dias livres temos, com nome e data das ausências, e sem o motivo?
2. Quanto fugiu do plano nos últimos períodos, em dias e em porcentagem?
3. O desconto já está embutido em outro número que vamos usar?
4. Que item depende de uma pessoa só, e quantos dias ela tem?
5. Se um item não sair, o que acontece com quem espera?
6. Que férias ainda precisam ser concedidas, e até quando?
7. A folga tem dono e destino, ou será preenchida na terça?

**Uma frase para a direção.** "Temos 71 dias livres. Em quatro períodos, entre 42 e 53 ficaram para o plano. Prometemos 41, e o próximo item da lista está pronto se sobrar. Se faltar, o primeiro a sair é o ajuste do recibo."

**Quando não usar.** Uma pessoa sozinha com três tarefas não precisa de folha, precisa de uma lista. Uma equipe que trabalha puxando um item de cada vez, sem data prometida, ganha mais com o limite de [aula:wip]. E, se a decisão de cortar gente já foi tomada, não entregue uma folha com porcentagens: ela vai virar justificativa.
