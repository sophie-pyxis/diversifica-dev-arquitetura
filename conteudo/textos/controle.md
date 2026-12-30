# ideia
## O gráfico nasceu para impedir conserto demais
Por volta de 1920, a Western Electric fabricava equipamento telefônico e aprendeu uma lição incômoda: ajustar a máquina toda vez que o resultado se afastava da média podia aumentar a variação. Faltava uma regra que dissesse quando mexer e quando deixar em paz. O problema foi entregue ao físico Walter Shewhart, que respondeu em 1924 com o gráfico de controle [@eisenhart2008].

Repare na ordem da história. O gráfico costuma ser apresentado como um alarme, algo que manda agir. Ele nasceu também como um freio, algo que manda parar. A chefia do Banco Alameda, que pedia explicação para cada subida, fazia com relatórios o que a fábrica fazia com parafusos.

Churchill Eisenhart, que escreveu a biografia científica de Shewhart, aponta ainda uma ruptura com a estatística da época. O costume era juntar as medidas em um monte e calcular média e dispersão, sem olhar para a ordem em que apareceram. O gráfico põe os pontos no tempo [@eisenhart2008]. A ordem é informação, e a parte sobre o funcionamento por dentro mostra quanto se perde sem ela.

## Causa especial é a que vale a pena procurar
A primeira passada chamou de sinal o que sai dos limites. Falta dizer o que existe do outro lado do sinal. Shewhart deu à palavra uma definição que quase ninguém repete.

::: definicao Causa assinalável, segundo Shewhart [@shewhart1939, p. 30]
Uma causa de variação que pode ser encontrada por experimento sem custar mais do que vale encontrá-la. Hoje também se diz **causa especial**.
:::

A definição não fala de física nem de probabilidade. Fala de dinheiro e de esforço. O próprio autor tira a consequência: uma causa assinalável hoje pode deixar de ser amanhã, se mudar o custo de procurá-la ou o valor de achá-la [@shewhart1939, p. 30]. No Banco Alameda, um atraso de três minutos por lentidão da rede é variação comum enquanto ninguém consegue medir a rede. No dia em que a rede passa a ser medida de graça, o mesmo atraso ganha nome.

Daí sai uma leitura útil para quem lidera: **a fronteira entre comum e especial é escolhida por quem investiga, com o orçamento que tem**. O processo não vem com etiqueta.

Mohammed e colegas, da Universidade de Birmingham, chegam perto disso por outro caminho. Para eles, a classificação importa porque aponta a ação. Variação comum pede mudança no processo inteiro. Variação especial pede que se ache e trate aquela causa [@mohammed2001, p. 463-464]. O exemplo deles é a assinatura de uma pessoa: cinco assinaturas suas nunca saem iguais, e reclamar da terceira não melhora a caligrafia.

::: debate Comum e especial são coisas do mundo ou do observador?
**Do mundo.** Em boa parte dos manuais, o processo tem um sistema estável de causas pequenas, e a causa especial vem de fora dele. A tarefa é descobrir qual é qual.

**Do observador.** Stefan Steiner e Jock MacKay, da Universidade de Waterloo, perguntam como uma causa comum de hoje vira especial amanhã, e se processo estável, previsível e sob controle são a mesma coisa. Eles observam que os livros mais usados não concordam nem nas definições. E dão o contraexemplo: a gerente que olha a perda semanal vê um processo muito estável; quem mede cinco peças por hora vê o caos [@steiner2000, p. 371-372].

**O que fica.** As duas posições convivem na prática, desde que o gráfico diga de onde se olha: qual medida, com que frequência, agrupada como. "Estável" sem esse complemento é frase incompleta.
:::

## Dois erros, e nenhum gráfico escapa dos dois
Quem lê um número que varia pode errar de duas maneiras. Pode tratar acaso como causa, que é o caso da terça-feira de Mauro. Ou pode tratar causa como acaso, que seria dar de ombros para a quarta. Shewhart põe esses erros ao lado dos que Jerzy Neyman e Egon Pearson descreveram para os testes estatísticos e avisa que eles se parecem na forma e diferem no conteúdo [@shewhart1939, p. 39-40].

| O que aconteceu | A equipe investiga | A equipe deixa passar |
|---|---|---|
| Nada de diferente | **Erro 1**: horas gastas e uma causa inventada | Certo |
| Uma causa que valia achar | Certo | **Erro 2**: a causa continua agindo |

Os dois erros puxam para lados opostos. Limites estreitos aumentam o primeiro; limites largos aumentam o segundo. Alguém que promete eliminar os dois está vendendo algo. O que se escolhe é a proporção entre eles, e a escolha depende do que cada um custa. A parte com a conta mostra como fazer isso.

## A palavra controle tem três sentidos na mesma frase
Shewhart avisa que "controle estatístico" designa três coisas: um **estado** do processo, uma **operação** que se faz e um **juízo** que se emite [@shewhart1939, p. 8]. Misturá-las produz frases vazias, como "o processo está controlado porque temos um gráfico".

- O **estado** é o que se deseja: um processo previsível dentro de uma faixa.
- A **operação** é o trabalho: medir, agrupar, desenhar, procurar a causa quando o critério apita, retirá-la e recomeçar. Shewhart a descreve como contínua e capaz de corrigir a si mesma [@shewhart1939, p. 37-38].
- O **juízo** é a frase final, "podemos contar com isto". Ele exige muito mais dado que a operação.

Ter um gráfico na parede é ter o material da operação. Se ninguém procura causas quando ele apita, não há operação. E se há poucos pontos, não há juízo possível. Shewhart conta que nunca viu um caso em que se tivesse declarado controle com base em uma amostra pequena sem que a declaração se mostrasse falsa depois [@shewhart1939, p. 36].

O nome também assusta por outro motivo. Em português, "controle" lembra vigilância sobre pessoas. Aqui, quem está sob controle é o processo. Uma equipe que ouve "vamos pôr vocês em um gráfico de controle" tem razão de se preocupar, e a parte sobre o que dá errado volta a isso.

## O mesmo desenho mora na vigilância da dengue
A ferramenta saiu da fábrica há muito tempo. No Brasil, um parente dela decide quando uma cidade entra em alerta. O **diagrama de controle** da dengue compara os casos de cada semana com uma faixa construída a partir dos anos anteriores, chamada canal endêmico. Em dezembro de 2026, o Ministério da Saúde usou esse diagrama para informar que a incidência de dengue havia ultrapassado o limite superior do canal em todas as regiões do país [@ms2026].

A semelhança ajuda a entender, e a diferença também. A conferência do Banco Alameda deveria ser igual toda manhã. A dengue tem estação: janeiro e julho não podem ter o mesmo limite. Por isso o diagrama traz uma faixa para cada semana do ano. A regra geral que sai daí vale para vendas, chamados e volume de arquivos: **compare cada ponto com os seus semelhantes**. Segunda com segunda, dezembro com dezembro.

O diagrama também mostra que a escolha da base é uma decisão política e técnica ao mesmo tempo. Que anos contam como normais? Uma cidade paulista respondeu de um jeito, viu o instrumento perder a utilidade e mudou a resposta. O caso está na parte sobre o que dá errado.

## Por que três, e não dois ou quatro
O número três tem duas defesas, e elas não são a mesma.

A **defesa econômica** é a de Shewhart. Ele encontrou, em muitos processos industriais, que três desvios equilibravam mais ou menos o custo de procurar à toa e o custo de não perceber. E a regra não exige conhecer a forma dos dados [@eisenhart2008].

A **defesa probabilística** parte da chance de alarme falso. Em 1935, a norma britânica adotou o gráfico com outra régua: limites externos calculados para que o acaso ultrapasse cada um deles uma vez em mil, e limites internos de aviso [@eisenhart2008]. Quem segue essa linha primeiro escolhe o risco e depois calcula a distância.

Quando os dados têm a forma de sino e são médias de vários valores, as duas réguas quase coincidem. Quando os dados são tortos, elas se separam, e a de três desvios passa a gritar mais vezes [@eisenhart2008]. É o que aconteceu no desafio da primeira passada, em que os tempos tortos deram 18,1 alarmes falsos em mil dias.

Shewhart fez questão de separar o seu critério de um teste de significância. O teste é uma dedução: aceitas as premissas, a probabilidade sai com a precisão que se quiser. O limite de controle é uma aposta sobre o mundo, que só a experiência confirma: quando ele apita, encontra-se mesmo uma causa? [@shewhart1939, p. 30-31]. Décadas depois, William Woodall ainda listava a relação entre gráfico e teste de hipótese entre as disputas mais intensas da área [@woodall2000]. Steiner e MacKay responderam, no mesmo número da revista, que a briga não tem efeito na prática [@steiner2000, p. 372].

Esta aula fica com uma posição intermediária, e ela é nossa. A probabilidade serve para comparar regras e prever quantos alarmes falsos chegam por ano. A economia serve para escolher a regra. E a experiência, guardada em um registro de alarmes, serve para saber se a escolha prestou.

## Limite, meta e contrato são três linhas
A confusão mais cara é desenhar no mesmo gráfico linhas que vêm de lugares diferentes e tratá-las como uma só. O manual do NIST separa limite de controle e limite de especificação [@nistpmc32]; a vida em uma empresa acrescenta uma terceira linha.

| Linha | De onde vem | O que quer dizer cruzá-la | Quem responde |
|---|---|---|---|
| Limite de controle | Dos dados do próprio processo | Algo mudou | Quem conhece o dia a dia |
| Meta | Do que alguém deseja | Ainda não chegamos lá | Quem pode mudar o processo |
| Prazo de contrato ou de norma | De um acordo com outra parte | Há consequência, mesmo sem causa nova | Quem assinou |

As três podem discordar no mesmo dia. Uma conferência de 48 minutos está dentro dos limites (37,4 a 49,8), longe de uma meta de 30 e acima de um contrato de 45. A resposta para cada linha é outra: não procurar o culpado do dia, redesenhar o processo e avisar a parte afetada. Usar a meta como limite de controle produz a situação de Mauro: todo dia vira exceção.

A comparação entre o que o processo faz e o que alguém precisa tem nome próprio, **capacidade do processo**, e o NIST pede cerca de 50 valores independentes para que os índices dela signifiquem alguma coisa [@nistpmc16]. Primeiro se verifica se o processo é estável; só então se pergunta se ele é suficiente. Um índice calculado sobre um processo que muda de nível no meio descreve um processo que nunca existiu.

## Vizinhos com que o gráfico é confundido
- **Gráfico de linha.** Mostra a ordem e não traz limites. Com a mediana desenhada, já permite testar sequências, e é um bom começo.
- **Teste A/B.** Compara dois grupos em um experimento. O gráfico acompanha um processo só, sem grupo de comparação.
- **Orçamento de erro.** Diz quanto de falha foi combinado com quem usa. É meta com consequência, assunto de [aula:slo].
- **Detector de anomalia.** Família de programas que aprendem o normal com muitos dados. O gráfico é o membro mais velho e mais legível dela.
- **Definição da medida.** Se duas pessoas medem a mesma manhã e anotam tempos diferentes, o gráfico mostra a variação das pessoas. Isso se resolve antes, em [aula:operacional].

# imagine
## Até onde o ônibus leva
**Onde acerta.** Você aprendeu os limites com viagens comuns e não com o horário impresso no ponto. É assim que o gráfico trabalha: a faixa vem do que acontece, e não do que foi prometido.

**Onde engana.** Suas viagens não são independentes. Uma obra na avenida estica a segunda, a terça e a quarta de uma vez. Nesse caso, três dias lentos seguidos contam uma história só, e tratá-los como três provas separadas exagera a certeza. A parte sobre dias que se arrastam faz essa conta.

**O que esconde.** Você guarda na memória a viagem de 75 e esquece as de 41. A cabeça grava o que assustou, e por isso os limites que ela inventa tendem a ser piores que os da folha. A história também esconde de quem é o tempo: 45 minutos podem ser "o de sempre" para a empresa de ônibus e uma hora de sono a menos para quem pega dois. Dizer que um processo é estável não diz que ele é justo.

# preveja
## A intuição vê padrão onde há acaso
A pergunta da primeira passada tinha uma isca: a terça foi o dia mais lento até ali. Recorde chama atenção, e a cabeça pede uma história. Amos Tversky e Daniel Kahneman descreveram o mecanismo em 1974. Para julgar se algo veio de um processo, comparamos a aparência do resultado com a ideia que temos do processo, e esse atalho leva a erros previsíveis [@tversky1974].

O efeito nas reuniões tem uma forma conhecida: a pessoa espera que o acaso pareça embaralhado, sem sequências. Ele produz sequências. Em uma série de 24 pontos sem mudança nenhuma, é normal ver sete ou até oito seguidos do mesmo lado da mediana. Jacob Anhøj e Tore Wentzel-Larsen só consideram suspeita uma sequência acima de oito, nesse tamanho de série [@anhoj2018].

::: exemplo Quatro previsões que falham
**"Subiu três vezes seguidas, é tendência."** A regra da tendência é ensinada em muitos cursos. Anhøj e Anne Vingaard Olesen a testaram em simulação e concluíram que ela é praticamente inútil para detectar subidas lentas, a função para a qual foi criada [@anhoj2014].

**"Bateu o recorde, algo aconteceu."** Se os dias são independentes e nada muda, o dia 25 tem uma chance em 25 de ser o mais lento de todos. Em uma empresa com cem indicadores, quatro batem recorde hoje sem motivo nenhum.

**"Piorou depois da mudança, então foi a mudança."** Talvez. Pergunte onde o número estaria sem ela. A resposta honesta costuma ser uma faixa.

**"Quanto mais gráficos, mais cedo descobrimos."** Cada gráfico traz seus próprios alarmes falsos, e eles se somam.
:::

## Doze gráficos, oito alarmes sem causa por ano
Faça a conta da última previsão. Com dados em forma de sino e limites conhecidos, a chance de um ponto cair fora de três desvios é 0,0027. Uma equipe que olha 12 gráficos por dia, 250 dias por ano, olha 3.000 pontos. O esperado são $3000 \times 0{,}0027 \approx 8$ alarmes falsos por ano.

O número muda a conversa. Oito visitas inúteis são suportáveis. Se a mesma equipe usar dois desvios "para pegar cedo", a chance sobe para 0,0455 e o ano traz 137 alarmes sem causa, mais de um a cada dois dias úteis. Depois de um mês disso, ninguém levanta da cadeira. Rob Ewaschuk, em um capítulo sobre a prática do Google, recomenda que todo alerta que acorda alguém peça uma ação e exija raciocínio, porque a pessoa só consegue reagir com urgência poucas vezes por dia [@ewaschuk2016]. O assunto continua em [aula:custoalerta].

## Os pequenos ganham e perdem todos os prêmios
Peça a alguém que explique por que as escolas com as melhores notas são pequenas. A pessoa vai falar de atenção e de vínculo. Depois pergunte por que as escolas com as piores notas também são pequenas. As duas coisas podem ser verdade ao mesmo tempo sem que o tamanho ajude nem atrapalhe.

A razão é uma conta. A média de $n$ casos independentes tem desvio $\sigma/\sqrt{n}$. Quem tem poucos casos balança mais, para cima e para baixo. Em uma lista ordenada, os extremos ficam com os pequenos.

| Pedidos por mês | Taxa verdadeira | Faixa em que o acaso sozinho a coloca |
|---|---|---|
| 50 | 10% | de zero a 22,7% |
| 400 | 10% | de 5,5% a 14,5% |
| 5.000 | 10% | de 8,7% a 11,3% |

Uma unidade de 50 pedidos pode ficar em primeiro lugar em um mês e em último no outro sem mudar nada. Spiegelhalter propôs para isso um desenho em forma de funil: o tamanho da unidade no eixo de baixo, o resultado no outro, e limites que se estreitam conforme o tamanho cresce. Ele o apresenta como parente direto do gráfico de Shewhart e como remédio contra a tabela de campeonato, que ordena o que não tem ordem [@spiegelhalter2004].

A previsão errada aqui é silenciosa. Ninguém diz "os pequenos variam mais". Diz "aquela unidade é irregular", e a irregularidade vira traço de caráter de quem trabalha nela.

::: experimento Vinte moedas e uma reunião
Junte de quatro a seis pessoas. Cada uma joga uma moeda dez vezes e anota quantas caras saíram. Faça cinco rodadas, uma por "mês". Desenhe a linha de cada pessoa em um quadro, com o nome.

Agora conduza a reunião de resultados. Quem teve menos caras no mês explica o que houve. Quem teve mais conta o segredo. Peça um plano de ação. Em poucos minutos a sala ri, e em seguida alguém costuma lembrar uma reunião de verdade.

Feche com a conta. Com dez jogadas, o centro é 5 e o desvio é 1,6. A faixa de três desvios vai de 0,3 a 9,7: quase tudo cabe nela. Pergunte qual indicador da empresa se parece com a moeda.
:::

## O acaso quase nunca aparece nos relatórios
Talvez os conselhos e as diretorias já saibam disso tudo e desenhem a faixa. Kelly Ann Schmidtke e colegas foram verificar. Sortearam 30 organizações hospitalares do serviço público inglês e abriram as pastas levadas ao conselho. Havia 1.488 gráficos de qualidade e segurança. Só 88, ou 6%, mostravam de algum modo o papel do acaso. Dos 72 com linhas de controle, 6 diziam a que distância as linhas foram traçadas [@schmidtke2016].

A amostra é de um país, um setor e uma época. O exercício, porém, você repete em uma tarde: abra a última apresentação da sua diretoria e conte quantos gráficos permitem distinguir notícia de ruído.

# rodar
## O que o processo faz quando ninguém mexe
A semana de Aline e Mauro cabe em um modelo pequeno. O tempo da conferência no dia $t$ é um nível $\mu$ mais um ruído:

$$ X_t = \mu + \varepsilon_t, \qquad E[\varepsilon_t] = 0, \qquad \text{Var}(\varepsilon_t) = \sigma^2 $$

Se os ruídos de dias diferentes não têm relação entre si, o processo é estável no sentido mais forte. Uma causa especial é qualquer coisa que mude $\mu$ ou $\sigma$: um arquivo em dobro na quarta, um sistema novo a partir do dia 11.

O modelo já responde à pergunta de Regina, "por que ontem subiu?". Quando nada muda, a resposta é $\varepsilon_t$: um monte de coisas pequenas que ninguém vai achar pelo preço que está disposto a pagar.

## Consertar todo dia dobra a variação
Agora ponha no modelo alguém que reage. Imagine um processo com um botão de ajuste. Todo dia a pessoa olha quanto o resultado se afastou do alvo e gira o botão na mesma medida, para o outro lado. Parece diligência.

::: teorema O reajuste diário dobra a variância
Seja $X_t = a_t + \varepsilon_t$, com $\varepsilon_t$ independentes, média zero e variância $\sigma^2$, e $a_t$ o ajuste em vigor, com alvo zero. Se $a_{t+1} = a_t - X_t$, então, a partir do segundo dia, $\text{Var}(X_t) = 2\sigma^2$.
:::

::: demonstracao
Troque $X_t$ pela sua definição: $a_{t+1} = a_t - (a_t + \varepsilon_t) = -\varepsilon_t$. O ajuste novo é o ruído de ontem com o sinal trocado. Logo $X_{t+1} = -\varepsilon_t + \varepsilon_{t+1}$. As duas parcelas são independentes, e as variâncias se somam: $\text{Var}(X_{t+1}) = \sigma^2 + \sigma^2 = 2\sigma^2$.
:::

O desvio padrão cresce por um fator de $\sqrt{2}$, cerca de 41%. Quem tentou acertar todo dia piorou o resultado em quase metade, e cada ajuste isolado parecia sensato. William Edwards Deming popularizou essa demonstração com um funil e uma bolinha, e Mustafa Shraim a levou para a sala de aula com uma catapulta de brinquedo: equipes de estudantes que ajustavam a cada lançamento foram comparadas com o mesmo aparelho deixado em paz [@shraim2018].

O teorema tem um limite que convém dizer. Ele supõe que o processo parado está bem centrado e que os dias são independentes. Se o nível caminha sozinho, devagar, ajustar ajuda. Um termostato ajusta o tempo todo e faz bem. A diferença é saber se existe algo que persiste até amanhã. O ruído de ontem não persiste; um degrau persiste.

Nem toda reação tem botão. Mauro não girou nada: escreveu um relatório. O teorema não se aplica à letra. O que se aplica é a versão administrativa: cada relatório cria uma regra, uma conferência a mais, um aviso novo. Depois de trinta terças-feiras, o processo está cheio de remendos para problemas que nunca existiram, e eles também variam. Esta leitura é da aula.

## Depois do susto, o número melhora sozinho
O dia seguinte à quarta-feira de 57 minutos foi uma quinta de 44. Suponha que, na quarta à noite, Regina tivesse dado uma bronca. Na quinta ela teria a prova de que bronca funciona.

O fenômeno se chama **regressão à média**. Se os dias são independentes, o melhor palpite para amanhã é $\mu$, qualquer que tenha sido o resultado de hoje. Depois de um dia muito ruim, o próximo tende a ser melhor. Depois de um dia muito bom, tende a ser pior. Quem pune os ruins e elogia os bons aprende, com dados verdadeiros, uma lição falsa: punir melhora e elogiar estraga.

Nelson Repenning e John Sterman, do MIT, descrevem um parente dessa armadilha nas empresas. Quem gerencia atribui o resultado ruim à falta de empenho, aumenta a pressão, vê uma melhora de curto prazo e confirma a atribuição errada. Eles a chamam de erro de atribuição que se confirma sozinho [@repenning2001, p. 77]. No caso deles, a melhora é real e vem do corte de manutenção e de aprendizado. Na regressão à média, ela nem precisa existir. As duas armadilhas empurram para o mesmo lado, que é culpar gente.

```svg alt="Doze dias em volta de 44 minutos com um pico de 57; logo depois do pico há uma linha marcada como reunião, e os dias seguintes voltam ao centro" legenda="O pico, a reunião e a melhora, nessa ordem. Tape a linha rosa com o dedo: os pontos seguintes continuam onde estavam. Para mostrar efeito, a reunião teria de mudar o nível, e não o dia seguinte."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="14" y="106" width="372" height="94" fill="#13241f"/><path d="M14 106H386" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><path d="M14 155H386" stroke="#94a3b8" stroke-width="1.5"/><path d="M28 160L58 144L88 168L118 152L148 136L178 160L208 48L238 152L268 160L298 144L328 168L358 152" fill="none" stroke="#6aaeff" stroke-width="2.5"/><circle cx="28" cy="160" r="4" fill="#6aaeff"/><circle cx="58" cy="144" r="4" fill="#6aaeff"/><circle cx="88" cy="168" r="4" fill="#6aaeff"/><circle cx="118" cy="152" r="4" fill="#6aaeff"/><circle cx="148" cy="136" r="4" fill="#6aaeff"/><circle cx="178" cy="160" r="4" fill="#6aaeff"/><circle cx="208" cy="48" r="7" fill="#fb8b8b"/><circle cx="238" cy="152" r="4" fill="#6aaeff"/><circle cx="268" cy="160" r="4" fill="#6aaeff"/><circle cx="298" cy="144" r="4" fill="#6aaeff"/><circle cx="328" cy="168" r="4" fill="#6aaeff"/><circle cx="358" cy="152" r="4" fill="#6aaeff"/><path d="M223 30V206" stroke="#f472b6" stroke-width="2" stroke-dasharray="3 5"/><text x="230" y="40" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">reunião</text><text x="198" y="44" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">57</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M208 48L238 152L268 160"/></circle><text x="230" y="64" font-size="15" fill="#a9b7c6" text-anchor="start">a chefia cobra</text><text x="382" y="97.60000000000002" font-size="15" fill="#facc15" text-anchor="end">limite</text><text x="200" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">A volta para 44 já era esperada.</text><text x="200" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">Com ou sem reunião, amanhã tende ao centro.</text></svg>
```

O gráfico não elimina a regressão. Ele a torna visível, porque mostra que a volta para 44 já era o esperado. E dá um teste melhor que "melhorou depois da reunião": o nível mudou e **ficou** mudado?

## Quantos dias até o alarme
Uma regra de alarme tem dois números que importam. Quanto tempo ela fica quieta quando nada muda, e quanto demora para apitar quando algo muda. Os dois saem da mesma conta.

::: teorema O tempo médio até o alarme é o inverso da chance diária
Se cada dia tem, de forma independente, a chance $p$ de cair fora dos limites, o número de dias até o primeiro alarme tem média $1/p$.
:::

::: demonstracao
Chame de $m$ a média procurada. O primeiro dia sempre é gasto. Com chance $p$, acabou. Com chance $1-p$, o processo recomeça do mesmo jeito e ainda faltam, em média, $m$ dias. Então $m = 1 + (1-p)m$, e daí $pm = 1$.
:::

Com limites de três desvios e dados em forma de sino, $p = 0{,}0027$ e a média é 370 dias. A média engana um pouco, porque a distribuição é muito esticada: metade dos primeiros alarmes falsos chega antes do dia 257.

E quando o nível sobe de verdade? A tabela dá o tempo médio até o aviso para um salto que persiste. A coluna da direita usa outra regra, a **soma acumulada**, que vai juntando os desvios pequenos em vez de olhar um dia por vez. Ajustamos as duas para terem quase o mesmo número de alarmes falsos. As contas são da aula; a do gráfico comum é exata, e a da soma vem de 20 mil simulações.

| Salto do nível | Gráfico de três desvios | Soma acumulada |
|---|---|---|
| Nenhum | 370 dias | 368 dias |
| Meio desvio | 155 dias | 35 dias |
| Um desvio | 44 dias | 10 dias |
| Dois desvios | 6 dias | 4 dias |
| Três desvios | 2 dias | 2,5 dias |

Traga para o banco. Um desvio, ali, são 2,1 minutos. Se a conferência passar a levar 46 minutos em vez de 44, e ficar assim, o gráfico da parede leva 44 dias úteis para avisar, dois meses de trabalho. A decisão da aula aceita esse preço por escrito. Agora você sabe quanto ele é.

```svg alt="Barras com os dias até o aviso: meio desvio, 155 contra 35; um desvio, 44 contra 10; dois desvios, 6 contra 4" legenda="Barra cheia, o gráfico comum; barra tracejada, a soma acumulada. A distância entre as duas é grande nas mudanças pequenas e quase some nas grandes. As duas regras têm o mesmo número de alarmes falsos."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="14" y="26" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">dias até o aviso, em média</text><text x="14" y="58" font-size="15" fill="#a9b7c6" text-anchor="start">subida de meio desvio</text><rect x="14" y="66" width="310" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="332" y="80" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">155</text><rect x="14" y="86" width="70" height="16" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><text x="92" y="100" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">35</text><text x="14" y="128" font-size="15" fill="#a9b7c6" text-anchor="start">subida de um desvio</text><rect x="14" y="136" width="88" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="110" y="150" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">44</text><rect x="14" y="156" width="20" height="16" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><text x="42" y="170" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">10</text><text x="14" y="198" font-size="15" fill="#a9b7c6" text-anchor="start">subida de dois desvios</text><rect x="14" y="206" width="12" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="34" y="220" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">6</text><rect x="14" y="226" width="8" height="16" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><text x="30" y="240" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">4</text><rect x="14" y="264" width="20" height="14" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="42" y="277" font-size="15" fill="#e6edf3" text-anchor="start">três desvios</text><rect x="206" y="264" width="20" height="14" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><text x="234" y="277" font-size="15" fill="#e6edf3" text-anchor="start">soma acumulada</text></svg>
```

A soma acumulada tem uma propriedade rara em métodos de gestão: um teorema de otimalidade. George Moustakides provou em 1986 que, em um sentido bem definido, nenhuma outra regra de parada detecta a mudança melhor que a de Ewan Page [@moustakides1986]. "Bem definido" carrega peso: a prova precisa saber qual é o processo antes e depois. O NIST a recomenda para saltos de dois desvios ou menos e reconhece que ela é menos intuitiva [@nistpmc323]. Para uma equipe que nunca usou gráfico nenhum, começar pela régua que todos entendem continua sendo uma boa troca.

## A soma acumulada feita à mão
O nome assusta mais que a conta. Escolha o centro, 44, e uma tolerância de meio desvio, que aqui é 1 minuto. Todo dia, some ao total o quanto o tempo passou de 45. Se o total ficar negativo, volte a zero. Quando passar de 10 minutos, perto de cinco desvios, apite.

Suponha que a conferência tenha ficado dois minutos mais lenta e ninguém saiba.

| Dia | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Minutos | 46 | 45 | 47 | 48 | 46 | 47 | 45 | 48 |
| Passou de 45 em | 1 | 0 | 2 | 3 | 1 | 2 | 0 | 3 |
| Total | 1 | 1 | 3 | 6 | 7 | 9 | 9 | 12 |

No oitavo dia o total passa de 10. Nenhum dos oito valores chegou perto de 49,8, e o gráfico comum continuaria calado. A soma lembra o que o gráfico esquece: ela guarda os desvios pequenos que apontam todos para o mesmo lado.

Repare no que se perde. O total não está em minutos de conferência, e quem olha o papel não vê "um dia de 57". Por isso muita gente usa os dois: o gráfico comum na parede, para o susto, e a soma na planilha, para a mudança lenta. Se usar os dois, some os alarmes falsos dos dois.

## Quanto vale um alarme: a conta que Shewhart pediu
A definição econômica de causa pode virar uma decisão. Um ponto caiu fora. Vale a pena investigar? São necessários três números: a chance de haver mesmo uma causa, o que se ganha ao achá-la e o que custa procurar.

O primeiro sai da regra de Bayes. Suponha que uma causa que desloca o tempo em dois desvios apareça em 1 de cada 100 dias. Em um dia com causa, a chance de o ponto sair dos limites é 0,159. Em um dia sem, 0,0027. A razão entre as duas é 59: o alarme multiplica por 59 a chance relativa de haver causa.

$$ \frac{0{,}01}{0{,}99} \times 59 \approx 0{,}59 \quad\Rightarrow\quad P(\text{causa} \mid \text{alarme}) = \frac{0{,}59}{1{,}59} \approx 37\% $$

Mesmo com uma boa regra, quase dois em cada três alarmes desse processo seriam falsos. Isso surpreende quem lê "99,7% de confiança" e pensa que o alarme acerta 99,7% das vezes. São perguntas diferentes: uma parte do processo parado, a outra parte do alarme.

| Tamanho do deslocamento | Causa em 1 de 100 dias | Causa em 5 de 100 dias |
|---|---|---|
| Um desvio | 8% | 31% |
| Dois desvios | 37% | 76% |
| Três desvios | 65% | 91% |

A regra de decisão fica curta: investigue quando a chance de haver causa, vezes o ganho de achá-la, passar do custo da procura. Se procurar custa 1 hora e achar poupa 8, um alarme com 37% vale $0{,}37 \times 8 \approx 3$ horas, e compensa. Se achar poupa só 2 horas, vale 0,74 e não compensa.

Anhøj e Wentzel-Larsen usam a mesma ideia para comparar regras. Em séries de 10 pontos com um salto de dois desvios que persiste, a regra dos três desvios multiplicou a chance relativa por 28 quando apitou e a dividiu por 5 quando ficou quieta. Somar mais regras fortalece o silêncio e enfraquece o alarme [@anhoj2018]. Com muitas regras, "não apitou" passa a valer mais, e "apitou" passa a valer menos.

## Mude os custos e veja o limite andar
O programa abaixo junta tudo. Ele procura a distância que minimiza o custo por dia, somando horas gastas com alarme falso e horas perdidas enquanto uma mudança de 1,5 desvio não é percebida. Supomos uma mudança a cada 100 dias. Os custos são inventados.

```python rodar
from statistics import NormalDist

F = NormalDist().cdf


def chance(k, salto=0.0):
    return F(-k - salto) + 1 - F(k - salto)


def custo(k, alarme, atraso):
    falsos = chance(k) * alarme
    demora = 0.01 * atraso / chance(k, 1.5)
    return falsos + demora


casos = [
    ("alarme caro, atraso barato", 8, 0.5),
    ("os dois parecidos", 4, 1),
    ("alarme barato, atraso caro", 1, 4),
]
limites = [x / 10 for x in range(10, 46)]

for nome, alarme, atraso in casos:
    k = min(limites, key=lambda x: custo(x, alarme, atraso))
    print(f"{nome}: {k} desvios")
    print(f"  com 3 desvios: {custo(3, alarme, atraso):.3f} h/dia")
    print(f"  no melhor:     {custo(k, alarme, atraso):.3f} h/dia")
```

Leia a última linha de cada caso. Quando o alarme custa caro e o atraso custa pouco, o melhor limite fica perto dos três desvios da tradição, e usar 3 quase não faz diferença. Quando o atraso custa muito, o melhor limite cai para perto de dois, e insistir em 3 custa mais que o triplo. O três é um bom chute para quem não sabe os custos. Quem sabe deveria fazer a conta.

Troque os números pelos seus. Se o resultado mudar pouco, pare de discutir a regra. Se mudar muito, a discussão que falta é sobre custo, e não sobre estatística.

## O que fazer na hora em que o ponto cai fora
O gráfico termina no alarme, e o trabalho começa nele. Este roteiro cabe na hora que a equipe do Banco Alameda reservou. É uma proposta da aula, montada a partir das falhas que os estudos descrevem.

1. **Confira a medida antes do processo (5 min).** O relógio estava certo? Alguém digitou 57 no lugar de 47? Mohammed e colegas também mandam começar pela coleta dos dados quando uma unidade cai fora [@mohammed2001, p. 466].
2. **Congele o que some (10 min).** Registro do sistema, lista de arquivos, quem estava. Amanhã a memória já terá inventado uma história coerente.
3. **Pergunte o que foi diferente, e não de quem foi a culpa (15 min).** "Diferente" se compara com os outros dias. "Culpa" se compara com nada.
4. **Procure a mesma diferença em um dia comum (15 min).** Este é o passo que quase todos pulam. Se o arquivo também chegou em dobro em três dias que levaram 43 minutos, ele não explica os 57.
5. **Escreva uma de três frases (5 min).** "Achamos, e a causa foi retirada." "Achamos, e não vale retirar." "Não achamos."
6. **Decida sobre a base (5 min).** Um dia com causa conhecida e retirada sai do cálculo dos limites. Um dia sem causa conhecida fica.

O passo 6 tem uma tentação. Retirar da base todos os dias feios deixa os limites estreitos e bonitos, e o mês seguinte cheio de alarmes. A regra que protege é a que está escrita ali: só sai da base o dia que tem causa **e** conserto.

# linhas
## De onde vem o 1,128
A folga da primeira passada divide o salto médio por 1,128. A constante parece mágica e cabe em uma demonstração curta.

::: teorema O salto médio mede o desvio padrão
Se $X_1$ e $X_2$ são independentes, normais, com a mesma média e desvio padrão $\sigma$, então $E\lvert X_1 - X_2 \rvert = \dfrac{2}{\sqrt{\pi}}\,\sigma \approx 1{,}128\,\sigma$.
:::

::: demonstracao
A diferença $D = X_1 - X_2$ é normal, com média zero e variância $\sigma^2 + \sigma^2 = 2\sigma^2$. Para uma normal de média zero e desvio $s$, o valor absoluto tem média $s\sqrt{2/\pi}$, como mostra a integral

$$ E\lvert D \rvert = 2\int_0^\infty \frac{x}{s\sqrt{2\pi}}\, e^{-x^2/(2s^2)}\,dx = \frac{2s}{\sqrt{2\pi}} = s\sqrt{\frac{2}{\pi}} . $$

Com $s = \sigma\sqrt{2}$, o resultado é $2\sigma/\sqrt{\pi}$.
:::

A demonstração usa três hipóteses: dias independentes, forma de sino e nível constante **entre um dia e o seguinte**. A terceira é a mais interessante. O nível pode mudar no meio da série que o estrago é pequeno, porque só um dos saltos atravessa a mudança. É por isso que a conta usa saltos, e não a dispersão de todos os dias.

## A mesma série, medida com duas réguas
Volte aos 20 dias da parte em que os limites saíram largos demais. A primeira passada consertou o erro separando os dez primeiros. Existe um segundo conserto, e ele ensina mais: manter os 20 dias e trocar a régua.

Some os saltos dos 20 dias. Dentro da primeira metade, 13. Na passagem do dia 10 para o 11, 9. Dentro da segunda, 13. São 35 minutos em 19 saltos, média de 1,84. A folga é $3 \times 1{,}84 \div 1{,}128 = 4{,}9$, e a faixa em volta da média 48 vai de 43,1 a 52,9. Oito dos 20 dias caem fora dela.

```svg alt="Dois gráficos com os mesmos 20 dias. No de cima os limites vão de 34,5 a 61,5 e nenhum ponto sai. No de baixo vão de 43,1 a 52,9 e oito pontos saem" legenda="Em cima, o degrau alargou os limites até caber neles. Embaixo, os limites vêm dos saltos entre dias vizinhos, e os pontos grandes e amarelos ficaram de fora."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="14" y="32" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">régua: dispersão dos 20 dias</text><rect x="14" y="43.1" width="318" height="91.8" fill="#17202c"/><path d="M14 43.1H332M14 134.9H332" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><path d="M24 102.6L40 106.0L56 99.2L72 102.6L88 109.4L104 102.6L120 99.2L136 106.0L152 102.6L168 106.0L184 75.4L200 72.0L216 78.8L232 75.4L248 68.6L264 75.4L280 78.8L296 72.0L312 75.4L328 72.0" fill="none" stroke="#6aaeff" stroke-width="2"/><circle cx="24" cy="102.6" r="3.5" fill="#6aaeff"/><circle cx="40" cy="106.0" r="3.5" fill="#6aaeff"/><circle cx="56" cy="99.2" r="3.5" fill="#6aaeff"/><circle cx="72" cy="102.6" r="3.5" fill="#6aaeff"/><circle cx="88" cy="109.4" r="3.5" fill="#6aaeff"/><circle cx="104" cy="102.6" r="3.5" fill="#6aaeff"/><circle cx="120" cy="99.2" r="3.5" fill="#6aaeff"/><circle cx="136" cy="106.0" r="3.5" fill="#6aaeff"/><circle cx="152" cy="102.6" r="3.5" fill="#6aaeff"/><circle cx="168" cy="106.0" r="3.5" fill="#6aaeff"/><circle cx="184" cy="75.4" r="3.5" fill="#6aaeff"/><circle cx="200" cy="72.0" r="3.5" fill="#6aaeff"/><circle cx="216" cy="78.8" r="3.5" fill="#6aaeff"/><circle cx="232" cy="75.4" r="3.5" fill="#6aaeff"/><circle cx="248" cy="68.6" r="3.5" fill="#6aaeff"/><circle cx="264" cy="75.4" r="3.5" fill="#6aaeff"/><circle cx="280" cy="78.8" r="3.5" fill="#6aaeff"/><circle cx="296" cy="72.0" r="3.5" fill="#6aaeff"/><circle cx="312" cy="75.4" r="3.5" fill="#6aaeff"/><circle cx="328" cy="72.0" r="3.5" fill="#6aaeff"/><text x="338" y="48.10000000000001" font-size="15" fill="#fb8b8b" text-anchor="start">61,5</text><text x="338" y="139.9" font-size="15" fill="#fb8b8b" text-anchor="start">34,5</text><text x="14" y="182" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">régua: salto de um dia para o outro</text><rect x="14" y="222.3" width="318" height="33.3" fill="#17202c"/><path d="M14 222.3H332M14 255.7H332" stroke="#34d399" stroke-width="2" stroke-dasharray="7 5"/><path d="M24 252.6L40 256.0L56 249.2L72 252.6L88 259.4L104 252.6L120 249.2L136 256.0L152 252.6L168 256.0L184 225.4L200 222.0L216 228.8L232 225.4L248 218.6L264 225.4L280 228.8L296 222.0L312 225.4L328 222.0" fill="none" stroke="#6aaeff" stroke-width="2"/><circle cx="24" cy="252.6" r="3.5" fill="#6aaeff"/><circle cx="40" cy="256.0" r="5.5" fill="#facc15"/><circle cx="56" cy="249.2" r="3.5" fill="#6aaeff"/><circle cx="72" cy="252.6" r="3.5" fill="#6aaeff"/><circle cx="88" cy="259.4" r="5.5" fill="#facc15"/><circle cx="104" cy="252.6" r="3.5" fill="#6aaeff"/><circle cx="120" cy="249.2" r="3.5" fill="#6aaeff"/><circle cx="136" cy="256.0" r="5.5" fill="#facc15"/><circle cx="152" cy="252.6" r="3.5" fill="#6aaeff"/><circle cx="168" cy="256.0" r="5.5" fill="#facc15"/><circle cx="184" cy="225.4" r="3.5" fill="#6aaeff"/><circle cx="200" cy="222.0" r="5.5" fill="#facc15"/><circle cx="216" cy="228.8" r="3.5" fill="#6aaeff"/><circle cx="232" cy="225.4" r="3.5" fill="#6aaeff"/><circle cx="248" cy="218.6" r="5.5" fill="#facc15"/><circle cx="264" cy="225.4" r="3.5" fill="#6aaeff"/><circle cx="280" cy="228.8" r="3.5" fill="#6aaeff"/><circle cx="296" cy="222.0" r="5.5" fill="#facc15"/><circle cx="312" cy="225.4" r="3.5" fill="#6aaeff"/><circle cx="328" cy="222.0" r="5.5" fill="#facc15"/><text x="338" y="227.34" font-size="15" fill="#34d399" text-anchor="start">52,9</text><text x="338" y="260.65999999999997" font-size="15" fill="#34d399" text-anchor="start">43,1</text><text x="200" y="316" font-size="15" fill="#e6edf3" text-anchor="middle">Os mesmos 20 dias. Só a régua mudou.</text></svg>
```

A régua errada usou a dispersão geral, 4,5 minutos por desvio, que já contém o degrau. A régua certa usou a variação de um dia para o outro, 1,6. A diferença entre as duas é, ela mesma, um sinal: em um processo estável, as duas dariam quase o mesmo valor. Eis uma verificação que cabe em uma linha de planilha. Calcule os dois desvios. Se o geral for muito maior que o dos saltos, o nível andou.

## Uma régua que dispensa conta
Existe ainda uma terceira maneira de ler os mesmos 20 dias, e ela só pede papel. Trace a linha do meio, em 48. Conte a maior sequência de dias do mesmo lado: são dez abaixo e dez acima. Conte quantas vezes a linha cruza o meio: uma.

Anhøj e Wentzel-Larsen dão os limites para o acaso. A maior sequência não deveria passar de $\log_2(n) + 3$, arredondado, que para 20 pontos dá 7. Os cruzamentos seguem uma moeda jogada $n-1$ vezes [@anhoj2018], e em 20 pontos menos de 6 já sugere mudança [@anhoj2014]. Dez é mais que sete, um é menos que seis: as duas contas acusam o degrau.

Esse teste não usa média, desvio nem forma de sino. Em troca, ele fica cego para um dia estranho isolado. Uma boa ordem de trabalho, próxima da que a dupla sugere, é: primeiro as sequências, para saber se existe um nível só; depois os limites, para vigiar esse nível.

## A ordem é metade da informação
Shewhart fez essa demonstração com dados reais. Tinha 204 medidas da resistência de um material isolante, na ordem em que as peças foram feitas. Agrupadas de quatro em quatro, elas apontavam causas especiais, que a pesquisa seguinte encontrou e retirou. Depois ele escreveu os mesmos 204 números em fichas, misturou em uma tigela e os sorteou. O gráfico dos números embaralhados não mostrou nada [@shewhart1939, p. 31].

Mesma média, mesma dispersão, mesmos valores. O sinal inteiro estava na ordem. Guarde essa história para a próxima vez que alguém enviar "a média e o desvio do mês" sem a série. O que falta não é detalhe.

Ela também explica por que um histograma não substitui o gráfico, e por que o registro precisa de data e hora. Quem guarda só o total mensal misturou as fichas na tigela.

## Quem são os semelhantes: o agrupamento racional
A faixa responde à pergunta "diferente em relação a quê?". Quem escolhe o "a quê" é a equipe, quando decide o que comparar com o quê. Shewhart trata essa escolha como um juízo humano, feito a partir do conhecimento das condições e antes de olhar os valores. Ele acrescenta que o juízo é indispensável e insuficiente: não dá para trabalhar sem ele nem só com ele [@shewhart1939, p. 28-29].

No Banco Alameda, a conferência de segunda-feira traz o movimento do fim de semana. Três desenhos são possíveis:

1. **Tudo em uma série.** As segundas ficam altas, a faixa alarga, e um problema na quinta passa despercebido.
2. **Uma série só para as segundas.** A faixa fica justa. Em troca, 25 segundas levam meio ano para se juntar.
3. **Tempo por mil lançamentos.** Divide-se o tempo pelo volume, e as segundas ficam comparáveis. Funciona se o tempo cresce na proporção do volume, o que é preciso verificar.

Não há resposta certa sem a pergunta. Para achar problema de volume, o terceiro desenho o esconde. Para achar lentidão do sistema, ele a revela.

## Quando um dia puxa o outro
A hipótese de independência merece uma seção, porque é a que mais falha em serviços e sistemas. Fila de ontem sobra para hoje. Equipe cansada na terça continua cansada na quarta. O modelo mais usado para isso diz que o desvio de hoje carrega uma fração $\phi$ do desvio de ontem:

$$ X_t - \mu = \phi\,(X_{t-1} - \mu) + e_t, \qquad 0 \le \phi < 1 $$

::: teorema O arrasto encolhe os limites
Nesse modelo, com ruídos $e_t$ normais e independentes, o salto médio dividido por 1,128 estima $\sigma\sqrt{1-\phi}$, e não $\sigma$. A chance de alarme falso com três desvios passa de $2\Phi(-3)$ para $2\Phi(-3\sqrt{1-\phi})$.
:::

::: demonstracao
A correlação entre dias vizinhos é $\phi$. Então $\text{Var}(X_t - X_{t-1}) = \sigma^2 + \sigma^2 - 2\phi\sigma^2 = 2\sigma^2(1-\phi)$. A diferença é normal com média zero, e a conta da seção anterior dá $E\lvert X_t - X_{t-1} \rvert = 1{,}128\,\sigma\sqrt{1-\phi}$. Os limites ficam a $3\sigma\sqrt{1-\phi}$ da média, enquanto os pontos continuam com desvio $\sigma$. A chance de um ponto cair além disso é $2\Phi(-3\sqrt{1-\phi})$, em que $\Phi$ é a probabilidade acumulada da normal padrão.
:::

O programa confere a fórmula com 100 mil dias simulados para cada valor de arrasto. Ele mostra alarmes falsos em mil dias.

```python rodar
import random
from math import sqrt
from statistics import NormalDist

F = NormalDist().cdf


def simular(arrasto, dias=100_000):
    random.seed(17)
    x, soma, antes = 0.0, 0.0, 0.0
    serie = []
    for _ in range(dias):
        x = arrasto * x + random.gauss(0, 1)
        serie.append(x)
        soma += abs(x - antes)
        antes = x
    folga = 3 * (soma / dias) / 1.128
    fora = sum(abs(v) > folga for v in serie)
    return 1000 * fora / dias


for a in (0.0, 0.2, 0.4, 0.6, 0.8):
    conta = 2000 * F(-3 * sqrt(1 - a))
    print(f"{a}: conta {conta:5.1f} | simulado {simular(a):5.1f}")
```

Um arrasto de 0,4, que quase ninguém notaria a olho, multiplica os alarmes falsos por sete. Com 0,8, um dia em cada seis apita sem que nada tenha mudado. Pesquisas brasileiras chegaram ao problema pela indústria. Fernando Claro, Antonio Costa e Marcela Machado, da Unesp de Guaratinguetá, mostram que a correlação positiva dentro dos grupos afeta o desempenho dos gráficos e que uma média móvel que dá mais peso ao recente percebe pequenos desajustes com muito mais agilidade que o gráfico comum [@claro2007, p. 536]. Adriano Pylro, na tese que defendeu na PUC-Rio, parte do mesmo excesso de alarmes falsos e propõe um modelo que se atualiza a cada observação [@pylro2008].

**Como desconfiar sem fazer conta.** Desenhe cada dia contra o dia anterior, um ponto por par. Uma nuvem redonda sugere independência. Uma nuvem esticada na diagonal sugere arrasto.

**O que fazer.** Há três saídas. Espaçar as medidas, e perder agilidade. Alargar os limites pela fórmula, e aceitar que pequenas mudanças demorem mais. Ou tratar o próprio arrasto como problema: se a fila de ontem sempre sobra, talvez a causa a eliminar seja a sobra.

## Quando os dados são tortos
O alarme falso de 2,7 por mil supõe forma de sino. Tempos de espera raramente têm. No caso mais usado para tempos sem memória, a distribuição exponencial, a conta é direta. A média e o desvio são iguais, digamos 1. O limite superior fica em 4, e a chance de passar dele é $e^{-4} = 0{,}0183$, ou 18,3 por mil. É o número da simulação da primeira passada. O limite inferior fica em $-2$, onde nenhum tempo chega.

Essa segunda metade é a mais perigosa. O gráfico tem uma linha de baixo que nunca vai apitar. O arquivo vazio, que se confere em um minuto, passa por dia excelente. A regra que Regina acrescentou à mão, "tempo curto demais também", cobre o buraco que a fórmula deixou.

O que se pode garantir sem saber a forma? Pouco e útil. Pela desigualdade de Chebyshev, em qualquer distribuição com desvio $\sigma$ no máximo um nono dos dias fica a três desvios ou mais da média.

::: demonstracao Um nono, em qualquer forma
Seja $A$ o conjunto de resultados em que $\lvert X-\mu \rvert \ge 3\sigma$. A variância é a média de $(X-\mu)^2$. Só a parte que vem de $A$ já contribui com pelo menos $9\sigma^2 \cdot P(A)$. Como as outras partes não são negativas, $\sigma^2 \ge 9\sigma^2 P(A)$, e $P(A) \le 1/9$.
:::

Entre a garantia de 11% e os 0,27% do sino há um espaço enorme. Anhøj e Wentzel-Larsen lembram que o gráfico não depende da forma de sino para funcionar, e citam o livro de Donald Wheeler e David Chambers, para quem três desvios cobrem quase tudo mesmo em dados bem tortos [@anhoj2018]. É verdade para a pergunta "o alarme costuma significar algo?". Para a pergunta "quantas horas por ano vou gastar?", a forma muda a resposta por sete, como a primeira passada mostrou.

## Muita contagem, limites falsamente finos
Quando a medida é uma proporção, como a de transações recusadas, há uma fórmula pronta: o desvio vem da própria quantidade, $\sqrt{p(1-p)/n}$. Ela serve bem com cem ou mil casos por dia. Com muitos, ela mente.

Imagine 100 mil pagamentos por dia e 2% de recusas. A fórmula dá limites de 1,87% a 2,13%. Só que a proporção verdadeira varia um pouco de um dia para outro, por feriado, por loja, por banco de origem. Suponha que essa variação natural seja de 0,2 ponto. Então metade dos dias fica fora dos limites, 517 em cada mil, sem que nada especial tenha ocorrido.

| Pagamentos por dia | Limites pela fórmula | Alarmes falsos em mil dias |
|---|---|---|
| 1.000 | 0,7% a 3,3% | 6 |
| 10.000 | 1,6% a 2,4% | 85 |
| 100.000 | 1,87% a 2,13% | 517 |

A fórmula só conhece o sorteio, como se cada pagamento fosse uma moeda igual às outras. O resto da variação ela ignora, e com volume alto o resto domina. O nome técnico é **sobredispersão**. David Spiegelhalter trata do mesmo problema ao comparar hospitais e o atribui a fatores de risco que ninguém mediu [@spiegelhalter2004]. A saída mais simples para um painel de operação é tratar a taxa de cada dia como um valor individual e usar os saltos entre dias, a mesma conta da conferência. Ela mede a variação que existe, e não a que a teoria esperava.

## Vinte e cinco dias são poucos
A primeira passada citou a regra de Shewhart: não menos de 25 amostras **de quatro**, ou seja, cem medidas. O texto original trata isso como mínimo para afirmar que há controle [@shewhart1939, p. 37]. Com um valor por dia, 25 dias são 25 medidas. Quanto isso atrapalha?

Simulamos 20 mil equipes, todas com o mesmo processo perfeito em forma de sino. Cada uma calcula seus limites com uma base própria. Depois calculamos quantos alarmes falsos cada uma terá, daí em diante, em mil dias. A teoria promete 2,7.

| Dias na base | Equipe com sorte (10% melhores) | Equipe do meio | Equipe sem sorte (10% piores) |
|---|---|---|---|
| 10 | menos de 0,1 | 5,0 | 68 |
| 25 | 0,3 | 3,6 | 23 |
| 50 | 0,5 | 3,1 | 13 |
| 100 | 0,9 | 2,9 | 8 |
| 300 | 1,4 | 2,7 | 5 |

A coluna do meio parece tranquila. As pontas contam outra história: com 25 dias, uma equipe em cada dez terá 23 alarmes falsos ou mais em mil dias e vai achar que o método não presta. E a equipe "com sorte" quase não tem alarme falso porque seus limites saíram largos, e ela demora mais para ver o que muda. Willis Jensen e colegas revisaram essa literatura e registram que muitos estudos supõem parâmetros conhecidos e deixam o efeito de fora [@jensen2006].

**Uso prático.** Comece com 25, escreva "provisório" ao lado e refaça com 50 e com 100. Não refaça todo dia: limites que andam junto com os dados engolem a mudança devagar.

## Uma ficha para o gráfico
O gráfico sem ficha dura até a primeira mudança de equipe. Esta é a do Banco Alameda, preenchida, com as decisões que o desenho não mostra.

| Campo | Exemplo preenchido |
|---|---|
| Medida | Minutos entre abrir o primeiro arquivo e fechar a conferência |
| Quem mede e como | O sistema registra os dois horários; feriado não conta |
| Para que serve | Decidir se vale investigar um dia |
| Um ponto é | Um dia útil |
| Base | 25 dias, de 3 de agosto a 4 de setembro; provisória até 50 dias |
| Centro e limites | 43,6; de 37,4 a 49,8, pelo salto médio |
| Regras em uso | Um ponto fora, para cima ou para baixo |
| O que ela não vê | Subida de um desvio (2 minutos) leva em média 44 dias |
| Verificações | Dia contra dia anterior: sem diagonal. Barras: leve cauda à direita |
| Quando apita | Uma pessoa, uma hora, no mesmo dia; anota causa ou "não achei" |
| Quando refazer | Troca de sistema, de volume ou de equipe; com data e motivo |
| Prazo de contrato | 60 minutos, em linha separada, com outra pessoa responsável |
| Registro | 2 alarmes no trimestre; 1 com causa achada |

O campo que mais ensina é o último. "Não achei" é resposta válida, e proibi-la recria a fábrica de desculpas. Depois de vinte alarmes, a fração com causa achada diz se os limites estão no lugar certo, que é exatamente a prova que Shewhart pedia.

# quebre
## Funciona? Dois estudos fortes e uma dúvida honesta
Quem defende uma prática deveria saber dizer com que prova. Para o gráfico de controle há uma resposta melhor que a média das ferramentas de gestão, e ela tem duas metades.

**A metade favorável.** Antoine Duclos e colegas fizeram na França o que quase ninguém faz com método de gestão: um ensaio com sorteio. Quarenta departamentos de cirurgia digestiva entraram. Vinte receberam gráficos de controle dos próprios resultados a cada trimestre, com reuniões de equipe, cartazes na sala de cirurgia, um caderno de mudanças e uma dupla responsável em cada hospital. Vinte seguiram como antes. Foram analisados 155.362 pacientes, comparando antes e depois nos dois grupos [@duclos2020].

O risco de um evento grave caiu 0,9 ponto percentual a mais nos hospitais com gráfico, com intervalo de 95% entre 0,4 e 1,4. Dito de outro modo, um evento evitado a cada 114 pacientes. A morte também caiu, com intervalo mais largo. A complicação severa, medida à parte, não mostrou diferença. Os hospitais que seguiram melhor o programa tiveram resultado melhor [@duclos2020].

**O que não se pode concluir.** Leia de novo o que os vinte hospitais receberam. O gráfico veio em um pacote, com gente treinada, tempo de reunião e plano de melhoria. As autorias admitem que a atenção dada à qualidade, e não o gráfico em si, pode explicar parte do efeito. Participaram os 40 primeiros a responder, entre 134 convidáveis, e as equipes sabiam em que grupo estavam [@duclos2020]. Há ainda um detalhe que passa despercebido: em oito trimestres, a mediana foi de três sinais por hospital. Com tão poucos alarmes, é difícil atribuir o ganho às investigações. Pode ser que o maior efeito venha da reunião que o gráfico justifica. Esta última leitura é da aula.

**A metade cética.** Steiner e MacKay fizeram a pergunta sem rodeios vinte anos antes: gráfico de controle funciona? A resposta deles, pela experiência na indústria, foi "nem muito bem, nem com muita frequência", quando o objetivo é reduzir a variação aos poucos [@steiner2000, p. 370]. O motivo principal está fora do gráfico. Quando ele apita, quem faz o quê? A causa pode estar longe, no tempo e no espaço, do lugar onde o ponto foi medido, e a equipe enxuta não tem quem a procure [@steiner2000, p. 371].

As duas metades combinam. O ensaio francês comprou exatamente o que faltava na experiência canadense: pessoas com nome, hora marcada e poder para mudar. A revisão de Johan Thor e colegas, com 57 estudos em saúde, vai na mesma direção e lista 23 fatores que ajudam a aplicação [@thor2007].

## O gráfico que era uma fotocópia
Steiner e MacKay contam um caso da indústria de automóveis. Um fornecedor de polias mandava, com cada remessa, o gráfico de controle do diâmetro. O gráfico mostrava um processo estável, e cliente e fornecedor estavam satisfeitos. O gráfico era idêntico em todas as remessas, porque era a fotocópia de um estudo antigo [@steiner2000, p. 371].

Ninguém mentiu sobre um número. Todos cumpriram o procedimento. O que sumiu foi alguém que olhasse. Daí sai um teste para qualquer painel: **se ele fosse trocado pelo do mês passado, quanto tempo levaria até alguém notar?** Faça a troca, avisando depois. A resposta vale mais que uma pesquisa de satisfação.

## Alertas que melhoram tudo, ou talvez nada
Entre 2011 e 2013, um sistema do Imperial College de Londres vigiou a mortalidade dos hospitais públicos ingleses com gráficos de soma acumulada e enviou cartas aos que passavam do limite. Elizabeth Cecil e colegas analisaram 172 alertas. Nos doze meses antes do alerta, o risco subia 5% ao mês. Nos nove meses seguintes, caiu 61% [@cecil2018].

Parece um triunfo. As próprias pesquisadoras desmontam a comemoração, e o modo como o fazem é uma aula:

1. **A queda veio cedo demais.** O alerta é gerado no mês em que o limite é cruzado, e a carta chega uns três meses depois. Mesmo sem contar defasagem nenhuma, a queda já aparece.
2. **Regressão à média.** Um hospital entra na lista porque teve meses muito ruins. Escolher pelos piores meses garante que os seguintes pareçam melhores.
3. **Alarme falso em escala.** Eram 135 organizações, 122 grupos de diagnóstico e procedimento, e uma chance anual de alarme falso de 1 em mil para cada par. Isso dá uns 16 ou 17 alertas por ano sem causa. No período, 49 de 255 podem ter vindo do acaso, 19% [@cecil2018].
4. **Sem grupo de comparação.** Ninguém sabe o que teria acontecido sem a carta.

O estudo termina dizendo que é difícil afirmar causa. Compare com o relatório comum de uma empresa: "após o alerta, o indicador caiu 61%". A frase é verdadeira e não prova nada. Para saber se um alarme melhora o processo, é preciso comparar com quem **quase** disparou, ou sortear quem recebe o aviso.

## A base que só tinha anos bons
Ribeirão Preto, no interior de São Paulo, usava um diagrama de controle para a dengue. A base era feita dos dez anos mais recentes considerados não epidêmicos. O limite superior era a média móvel de cinco semanas mais 1,96 desvio. A escolha parece a da aula: tire os dias estranhos e calcule com os comuns.

Depois de 2022 vieram epidemias em anos seguidos. Os casos ficaram acima do limite durante a temporada inteira, e o gráfico deixou de separar uma fase da outra. Uma equipe da Universidade de São Paulo e da secretaria municipal descreveu o problema em um texto de dezembro de 2026: a base retratava uma normalidade que não existia mais. A nova versão usa quase todos os dez últimos anos, epidêmicos ou não. Troca a média pela mediana, usa o primeiro e o terceiro quartis como faixa e acrescenta uma linha separada para o limiar de epidemia [@carmo2026].

É uma pré-publicação, ainda sem revisão por pares, feita por quem criou a ferramenta. O problema que ela mostra, porém, não depende da solução. **"Período comum" é uma escolha, e ela envelhece.** Tirar da base tudo que foi ruim produz um limite que reprova o presente todo dia. Deixar tudo produz um limite que aceita o ruim como normal. A saída deles foi separar as perguntas: uma faixa para "diferente do costume", outra linha para "grave". São as linhas da tabela do começo da aula, desta vez salvando gente.

## Nem todo número serve para um gráfico
Monalessa Barcellos, em sua tese na UFRJ, foi às bases de medidas de duas organizações brasileiras de software que se preparavam para usar controle estatístico. Uma delas tinha dados de mais de 40 projetos, coletados desde 2003, e 61 medidas foram examinadas. A maioria precisava de ajustes antes de servir. Havia definições diferentes para o mesmo processo ao longo dos anos, coleta mensal demais para mostrar variação e nenhuma informação de contexto para investigar uma causa [@barcellos2009, p. 128-130].

Uma frase dela resume a armadilha: alguns dados podiam ser desenhados em um gráfico e, mesmo assim, não eram úteis, porque não diziam nada sobre o desempenho do processo nem permitiam procurar a causa [@barcellos2009, p. 128]. Todo número cabe em um gráfico. Poucos merecem um.

Patrícia Fonseca encontrou o obstáculo seguinte em sua dissertação na UFMG. Em uma fábrica de software, ela testou três características em quatro etapas do trabalho, doze combinações. Metade tinha autocorrelação fraca, e das seis restantes só uma parecia normal. Pelas condições que ela adotou, o gráfico de valores individuais, o desta aula, serviu a **um** caso em doze [@fonseca2010, p. 114]. Ela escolheu outra carta, de média móvel, para os demais. Alguém menos rígido com a forma de sino, como Anhøj, aceitaria mais casos. O dado incomoda os dois lados: as condições do livro falham na maior parte do tempo, e quase ninguém verifica.

## Quem apoia não é quem aplica: 43 fábricas brasileiras
Fabiano Soriano, Pedro Oprime e Fabiane Lizarelli, da Universidade Federal de São Carlos, perguntaram a fabricantes de autopeças do Brasil o que faz o controle estatístico trazer benefício. Montaram um modelo com quatro peças: apoio da direção, treinamento, aplicação correta e benefício percebido.

O apoio da direção se ligou ao treinamento, com peso de 0,57. O treinamento se ligou à aplicação, 0,52. A aplicação se ligou ao benefício, 0,47. A seta que todos esperavam, da direção **direto** para a aplicação, ficou em 0,19, e a hipótese não se sustentou [@soriano2017]. Lido em voz alta: discurso de diretoria não põe gráfico para funcionar. Hora de treino põe.

Os limites são grandes, e as autorias os declaram. De 170 empresas contatadas, 43 responderam. As respostas são opinião de quem trabalha com a ferramenta, colhida uma vez só, e não medida de defeito. As palavras "causa" e "efeito" do artigo devem ser lidas como associação. Ainda assim, o desenho do resultado combina com o ensaio francês, em que os hospitais que cumpriram mais o programa ganharam mais, e com a queixa de Steiner e MacKay sobre a falta de quem investigue. Três métodos fracos em pontos diferentes apontam para o mesmo lugar.

## O hospital que era bom demais
Uma linha de baixo existe por um motivo. Mohammed e colegas aplicaram gráficos à mortalidade de crianças com menos de um ano após cirurgia cardíaca aberta em centros do Reino Unido, em três períodos. No primeiro, um hospital ficou acima do limite. No segundo e no terceiro, o mesmo hospital apareceu **abaixo**, com mortalidade bem menor que a dos outros. No terceiro período, quem ficou acima foi o hospital de Bristol, cujos resultados viraram depois um inquérito público [@mohammed2001, p. 464-465].

O texto sustenta que a vigilância com gráficos poderia ter dado base para agir em Bristol anos antes. E reconhece que seria otimista prometer que um gráfico impede tragédias como aquela [@mohammed2001, p. 466]. A análise olha para trás, por quem defende a ferramenta, e olhar para trás sempre acerta. O ponto mais transferível é o outro: o hospital que melhorou também é um sinal e também pede investigação. O que eles fizeram? Os outros podem fazer? Ou mudou o tipo de paciente que chega?

Quase nenhum painel de empresa pergunta por que algo foi bem. É dinheiro deixado na mesa, e é também um modo de lembrar que "sinal" não é sinônimo de culpa.

## Quando o gráfico passa a vigiar pessoas
Existe um uso que esta aula recusa: um gráfico por pessoa, com o nome no título. O argumento a favor é tentador, "é só para separar acaso de sinal". Há três razões contra.

**A medida não é da pessoa.** O tempo de Mauro depende do arquivo que chega, do sistema e do volume. Pôr o nome dele no gráfico atribui a ele a variação de tudo o que o cerca. É o erro de atribuição que Repenning e Sterman descrevem: ver defeito de caráter onde há defeito de processo [@repenning2001, p. 76].

**Quem é medido aprende a medida.** Se sair da faixa dá problema, o relógio começa mais tarde, o caso difícil vai para outra fila, e o gráfico fica lindo. A parte da empresa que mais precisava do sinal é a que o apaga.

**O consolo estatístico não consola.** Dizer a alguém que ela está "dentro da variação comum" supõe que aceitou ser comparada. Dados sobre o trabalho de uma pessoa são dados pessoais, com regras próprias, em [aula:lgpd]. Para acompanhar a carga de uma equipe sem vigiar gente, veja [aula:metricaspessoas].

O uso defensável tem o processo no título, a equipe que o executa como primeira leitora e a permissão expressa de escrever "não achei a causa".

::: debate A variação comum é culpa de quem?
**A resposta clássica.** O que é comum pertence ao sistema, e só a gestão muda o sistema. Cobrar a equipe por variação comum é injusto e inútil. Mohammed e colegas aplicam isso a serviços de saúde: dentro dos limites, não há base para agir sobre uma unidade em particular [@mohammed2001, p. 465].

**A objeção.** "Está dentro do esperado" pode virar anestesia. Um processo que falha com 10% das pessoas toda semana é estável. Se a diretoria aprender que estável dispensa explicação, a ferramenta que protegia a equipe passa a proteger a diretoria.

**Onde cada um tem razão.** A resposta clássica decide **quem não deve ser cobrado**. Ela não diz que ninguém deve. Dentro dos limites, a pergunta sobe de nível: quem pode mudar o processo, e quando vai decidir? Um gráfico estável e ruim, sem dona da mudança, é um pedido arquivado.
:::

## A reunião das sete e meia dava mais do que explicações
Vinte e dois dias úteis, 14 pessoas, 40 minutos: 205 horas de gente no mês. Todo dia, às sete e meia, a direção de uma empresa fictícia de trens urbanos repassa a pontualidade da véspera, e cada linha explica o seu número. Rute, a analista, pôs os 22 dias em um gráfico. Vinte cabiam na faixa. Dois eram sinais.

A conclusão parece pronta: acabar com a reunião. Rute levou o gráfico a Amadeu, que chefia a operação, esperando um aliado. Ele fechou a porta. "Se você tirar as sete e meia, eu não falo mais com a presidenta."

### O que cada pessoa vai buscar ali
**Leonor**, a presidenta, criou o encontro há dois anos, depois de uma porta aberta com o trem em movimento. Ela soube pela televisão, com um microfone na frente. Desde então, a pergunta de todo dia, "o que houve ontem?", quer dizer outra coisa: "há algo que eu vou descobrir pelos outros?".

**Amadeu** consegue ali, em trinta segundos, o que por escrito leva três semanas. A verba dos freios saiu de uma dessas manhãs. **As chefias de linha** levantam às cinco para montar a desculpa do dia. Uma delas contou a Rute que tem um arquivo com frases prontas. **Leonor acredita no encontro**, e tem um motivo que os olhos confirmam: depois de quase toda bronca, o dia seguinte melhora. Quem leu a parte sobre o susto, mais acima, sabe que melhoraria de qualquer jeito.

Um gráfico que diz "vinte dessas reuniões não tinham assunto" é verdadeiro e soa como "a senhora perdeu dois anos".

### O que Rute propôs
Ela não propôs o fim. Propôs separar as quatro coisas que estavam misturadas em 40 minutos.

- **Não ser surpreendida.** Toda manhã, uma mensagem de três linhas: dentro ou fora da faixa, houve risco a passageiro ou não, o que a imprensa pode perguntar. Risco a passageiro vai na hora, por telefone, com gráfico ou sem ele.
- **Entender um sinal.** Reunião só no dia de sinal, com as cinco pessoas que podem saber, por uma hora.
- **Mudar o de sempre.** Uma vez por mês, 90 minutos com as 14, sobre um único tema: por que a faixa é tão larga, e o que custa estreitá-la.
- **Falar com a presidenta.** Quinze minutos por semana com cada chefia, na agenda, para o assunto que a pessoa trouxer.

Em um mês como aquele, os dois itens do meio somam 31 horas de gente, no lugar de 205. Leonor respondeu: "e se no dia em que eu não perguntar acontecer alguma coisa?". Rute não prometeu que não aconteceria. Aceitaram testar por dois meses, com a volta das sete e meia já marcada caso uma notícia chegasse à presidenta por fora.

**O preço.** Amadeu perdeu a sua janela diária e ganhou quinze minutos semanais; no primeiro mês, uma compra atrasou por isso. Leonor passou a saber menos detalhes e a depender de quem escreve as três linhas. E Rute respondeu pela mensagem do dia em que um atraso dentro da faixa irritou um deputado. "Estava dentro da faixa" não é resposta que se dê a ele.

### Explicar tudo é um modo de parecer no comando
Gerald Salancik e James Meindl leram 18 anos de explicações de presidentes de empresas aos acionistas. Compararam empresas de resultado estável com outras de resultado instável. As direções das instáveis reivindicavam mais a responsabilidade por tudo, o bom e o ruim, e relutavam em atribuir o ruim a algo fora do seu controle. Os autores leem isso como estratégia para mostrar comando onde ele faltava [@salancik1984]. Lemos o resumo.

O mesmo resumo traz o que complica a história. As empresas que faziam isso foram melhor depois. Há mais de uma leitura: a imagem de comando pode ajudar de verdade, com crédito e com a equipe, ou a melhora viria de qualquer modo. Leve as duas a sério. A reunião das sete e meia não explicava trens. Talvez acalmasse uma empresa que tinha se assustado, e a proposta de Rute precisava pôr algo nesse lugar.

::: exercicio Tire a reunião e guarde o que ela dava
Sua diretora reúne 10 pessoas por 30 minutos, todo dia, para comentar as vendas da véspera. Em 20 dias, 19 estiveram na faixa. Calcule as horas. Depois escreva três perguntas que faria a ela antes de propor qualquer mudança, e a proposta, em até seis frases.
:::
::: solucao
São $10 \times 0{,}5 \times 20 = 100$ horas de gente.

Perguntas: "quando este encontro começou, e o que tinha acontecido?"; "o que você ficaria sem saber se ele não existisse?"; "quem consegue falar com você só ali?".

Proposta: "Quero testar por um mês. Toda manhã, você recebe duas linhas: dentro ou fora da faixa, e o que pode virar problema hoje. No dia fora da faixa, chamamos quem sabe, por uma hora. Uma vez por mês, discutimos por que a faixa é o que é. Quem usava a manhã para falar com você ganha um horário próprio. Se algo a pegar de surpresa, voltamos ao formato antigo no dia seguinte."

**Correção, de 0 a 5.** Conta certa (1). Procura a origem do encontro e o que ele protege (1). Separa sinal, processo e acesso à diretora (1). Cuida de quem perde a janela (1). Dá um modo de voltar atrás (1).
:::

**Um degrau acima.** Quem é principal pergunta a que susto cada rito responde, antes de medir quanto ele custa. Uma diretora faz a pergunta mais difícil: por que o único caminho até ela é uma reunião em que todos se defendem? O arquivo de frases prontas foi escrito para agradá-la. E a notícia da porta não chegou, há dois anos, porque alguém calculou o que custaria levá-la.

## Quando estável é inaceitável
Há processos em que a pergunta "é acaso ou sinal?" está errada desde o começo. Um centro cirúrgico com uma gaze esquecida por trimestre é estável. Um sistema que expõe os dados de duas pessoas por mês é estável. Nenhum gráfico deveria dispensar a investigação desses casos.

A diferença está no custo do erro 2, deixar passar. Quando ele é enorme, a conta da parte anterior empurra o limite para baixo até que todo caso seja investigado. O gráfico perde a função de porteiro e ganha outra: mostrar se o **número** de casos está mudando, enquanto cada caso segue seu próprio caminho de apuração. Tratar um dano grave como "variação comum" usa o vocabulário da estatística para encerrar uma conversa que é de responsabilidade.

## Oito falhas e o que cada uma deixa ver
| Falha | Como aparece | Conserto |
|---|---|---|
| Meta usada como limite | Alarme quase todo dia | Linhas separadas, com donos diferentes |
| Limite calculado com a mudança dentro | Nunca há alarme | Usar os saltos; separar os períodos |
| Base escolhida para ficar bonita | Alarme permanente | Registrar o critério antes de olhar |
| Dias que se arrastam | Alarmes em cachos | Dia contra dia anterior; espaçar ou alargar |
| Volume enorme em proporção | Metade dos dias fora | Tratar a taxa diária como valor individual |
| Regras demais | A equipe ignora o alarme | Uma regra; outra só com motivo escrito |
| Ninguém com hora para investigar | Alarmes sem anotação | Pessoa e tempo combinados, ou desligar |
| Limites refeitos todo dia | Mudança lenta passa | Congelar e refazer com data e motivo |

# agora
## Exercícios, da conta à demonstração

::: exercicio 1. A horta da escola
Uma escola pesa a colheita semanal da horta, em quilos: 12, 14, 11, 13, 15, 12, 14, 13, 11, 15. Na semana seguinte, colheu 20. Calcule a faixa e decida se vale perguntar.
:::

::: solucao
A soma é 130 e a média, 13. Os saltos são 2, 3, 2, 2, 3, 2, 1, 2, 4: somam 21, em 9 saltos, média de 2,33. A folga é $3 \times 2{,}33 \div 1{,}128 = 6{,}2$. A faixa vai de 6,8 a 19,2, e 20 fica fora.

Vale perguntar, e a pergunta é boa: o que deu certo? Escreva "provisório" ao lado, porque dez semanas são uma base curta. E lembre que horta tem estação. Se a semana 11 caiu na primavera, a comparação justa seria com outras primaveras.
:::

::: exercicio 2. A pior equipe do mês
Quarenta agências têm exatamente o mesmo processo de atendimento. O tempo médio mensal de cada uma varia por acaso, com desvio de 3 minutos em volta de 30. A diretoria chama a pior agência do mês para uma conversa. Em média, que tempo tem a pior de 40? O que acontece com ela no mês seguinte?
:::

::: solucao
O maior de 40 valores normais independentes fica, em média, 2,16 desvios acima do centro (obtido por simulação). Então a pior agência marca cerca de $30 + 2{,}16 \times 3 = 36{,}5$ minutos. No mês seguinte, o melhor palpite para ela é 30, como para qualquer outra. A diretoria verá uma melhora de 6,5 minutos e vai acreditar na conversa.

Repare que 36,5 está dentro dos limites de três desvios, que vão de 21 a 39. O gráfico teria evitado a reunião. Se a diretoria quiser saber se a conversa funciona, pode sortear, entre as cinco piores, quais serão chamadas.
:::

::: exercicio 3. Oito seguidos
Em dias independentes e simétricos, qual a chance de que os próximos oito dias caiam todos do mesmo lado do centro? Por que não se pode somar essa chance à da regra dos três desvios para obter a chance de alarme por dia?
:::

::: solucao
Todos acima: $(1/2)^8 = 1/256$. Todos abaixo: o mesmo. No total, $2/256 = 0{,}0078$.

Não se pode somar por dois motivos. Os dois eventos podem acontecer juntos, e a soma contaria isso duas vezes. E sequências de dias vizinhos se sobrepõem: os dias 1 a 8 e os dias 2 a 9 têm sete dias em comum. As chances de cada janela não são independentes, e o tempo médio até o alarme deixa de ser o inverso da chance. É por isso que os valores do NIST para as regras combinadas vêm de um cálculo próprio, e não de uma soma.
:::

::: exercicio 4. O ajuste pela metade
No modelo do reajuste diário, a pessoa agora corrige só uma fração $c$ do desvio: $a_{t+1} = a_t - cX_t$, com $0 < c < 2$. Calcule a variância de $X_t$ depois de muitos dias e verifique o caso $c = 1$.
:::

::: solucao
Substituindo $X_t = a_t + \varepsilon_t$, vem $a_{t+1} = (1-c)a_t - c\varepsilon_t$. As duas parcelas são independentes, porque $a_t$ só depende dos ruídos anteriores. Na situação estável, a variância $V$ do ajuste satisfaz $V = (1-c)^2 V + c^2\sigma^2$. Como $1-(1-c)^2 = c(2-c)$, temos $V = \dfrac{c}{2-c}\sigma^2$. Então

$$ \text{Var}(X_t) = V + \sigma^2 = \frac{2}{2-c}\,\sigma^2 . $$

Com $c = 1$, dá $2\sigma^2$, como no teorema. Com $c = 0{,}2$, dá $1{,}11\sigma^2$: ajustes pequenos estragam pouco. Com $c$ perto de zero, nada se perde. A lição prática é graduada: se não dá para saber se o nível caminha, um ajuste suave protege contra a caminhada e custa pouco quando ela não existe.
:::

::: exercicio 5. Investigar ou não
Um pipeline de dados tem uma falha silenciosa em 1 de cada 200 cargas. Nessas cargas, o número de linhas cai três desvios. A regra é a dos três desvios, e investigar custa meia hora. Deixar passar custa 6 horas de retrabalho. Vale investigar cada alarme? Quantos alarmes por ano, com uma carga por dia, serão falsos?
:::

::: solucao
Na carga com falha, a chance de sair dos limites é 0,5. Na carga normal, 0,0027. A chance relativa antes do alarme é $0{,}005/0{,}995 = 0{,}005025$. Depois, $0{,}005025 \times 0{,}5/0{,}0027 = 0{,}93$. A probabilidade de falha é $0{,}93/1{,}93 = 48\%$.

O valor esperado de investigar é $0{,}48 \times 6 = 2{,}9$ horas, contra 0,5 de custo. Vale. Em 365 cargas, os alarmes falsos somam $363 \times 0{,}0027 \approx 1$ por ano. O problema está em outro lugar: metade das falhas não passa do limite. São $365 \times 0{,}005 \times 0{,}5 \approx 0{,}9$ falha por ano que ninguém vê. Aqui vale gastar em uma segunda verificação, mais perto da origem, e é o assunto de [aula:poka].
:::

## Um caso de qualificação: três agências e um prêmio
::: exercicio 6. O prêmio de pontualidade
A cooperativa de crédito Ipê, fictícia, mede a porcentagem mensal de pedidos respondidos **com atraso** em três agências. Centro e Vale recebem 400 pedidos por mês. Serra recebe 50. Os números são inventados.

| Mês | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Centro | 9 | 11 | 10 | 12 | 8 | 10 | 11 | 9 | 10 | 12 | 9 | 10 |
| Vale | 9 | 10 | 11 | 9 | 10 | 10 | 15 | 16 | 15 | 14 | 16 | 15 |
| Serra | 6 | 14 | 10 | 18 | 4 | 12 | 8 | 16 | 10 | 6 | 20 | 12 |

Fatos adicionais:

- No mês 5, Serra recebeu o prêmio de pontualidade. No mês 11, a gerente de Serra foi chamada à diretoria. No mês 12, o número melhorou, e a diretoria quer repetir o método nas outras.
- Vale trocou de sistema no começo do mês 7. O relatório anual mostra só a média: Vale 12,5%, Serra 11,3%, Centro 10,1%.
- Desde o mês 8, Centro não conta os pedidos com documento faltando. São cerca de 60 por mês. A agência avisou por e-mail, e ninguém respondeu.
- A diretoria quer publicar um ranking mensal e pagar um bônus à primeira colocada.

Em até duas páginas, diga à diretoria: (1) o que cada série mostra; (2) o que se pode concluir da melhora de Serra; (3) se Centro é mesmo a melhor; (4) o que fazer com o bônus, com preço e condição de revisão.
:::

::: solucao Uma resposta defensável, comentada
**(1) As séries.** Use 10% como referência. Com 400 pedidos, o desvio da proporção é $\sqrt{0{,}1 \times 0{,}9/400} = 1{,}5$ ponto, e os limites vão de 5,5% a 14,5%. Com 50, o desvio é 4,2 pontos, e os limites vão de zero a 22,7%.

Centro fica dentro o tempo todo. Vale muda de nível no mês 7, com cinco dos seis meses seguintes acima de 14,5%. A mudança coincide com o sistema novo e permanece. Serra, com seus sobe e desce, fica inteira dentro dos limites: a agência é pequena, e porcentagem de poucos casos balança muito. O pior mês dela, 20%, são 10 pedidos em 50.

A diretoria olhou para a série mais barulhenta e não viu a que mudou. A média anual ajudou a esconder Vale, porque misturou seis meses bons com seis ruins.

**(2) A melhora de Serra.** De 20 para 12, depois de uma conversa. Doze está perto da média da própria agência, 11,3. É o que se esperaria sem conversa nenhuma. Pela mesma lógica, o prêmio do mês 5 premiou o acaso, e o mês 6 "piorou" para 12. Nenhum dos dois episódios permite dizer que a conversa ou o prêmio funcionam. Também não provam que não funcionam.

**(3) Centro.** Desde o mês 8, o número dela responde a outra pergunta. Dos 400 pedidos, 340 entram na conta. Dez por cento de 340 são 34 atrasos. Se nenhum dos 60 excluídos atrasou, a taxa na regra antiga seria $34/400 = 8{,}5\%$. Se todos atrasaram, $94/400 = 23{,}5\%$. O intervalo é largo demais para um ranking. Não chame de fraude: a agência avisou, e a falha foi não haver quem respondesse. A regra pode até ser justa, porque documento faltando não depende da agência. Precisa valer para as três, com a série antiga quebrada na data.

**(4) Decisão.** Suspender o ranking e o bônus mensal. Abrir uma investigação só, em Vale, com uma pessoa e duas semanas, começando pelo sistema novo. Definir a medida com as três agências na sala. Acompanhar Serra por trimestre, com 150 pedidos, ou pelo número absoluto de atrasos. **Preço:** as equipes que contavam com o bônus ficam frustradas, e a diretoria passa seis meses sem um campeão para anunciar. **Revisão:** em seis meses, ou antes, se a causa em Vale for achada.

**Outra resposta também se sustenta:** manter um bônus, igual para as três agências, ligado ao resultado conjunto. Evita premiar o acaso de uma só e mantém o incentivo. Custa mais e enfraquece a ligação entre esforço e prêmio.

**O que a resposta precisa admitir.** Os limites pela fórmula da proporção supõem pedidos independentes. Se um mês ruim vem de um feriado que atinge todos, a variação real é maior. E a data do sistema novo coincide com a mudança em Vale, o que é uma boa pista e não uma prova. Pergunte o que mais mudou em Vale naquele mês.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Vale | Não nota | Vê o degrau no mês 7 | Liga à média anual que o escondeu e pede outra explicação possível |
| Serra | "Precisa melhorar" | Diz que poucos casos balançam muito | Aplica a regressão à média também ao prêmio |
| Centro | "É a melhor" ou "fraudou" | Nota a mudança de regra | Calcula o intervalo e trata a falha como do processo de decisão |
| Bônus | Mantém ou corta sem motivo | Suspende com argumento | Dá preço, data de revisão e alternativa |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Mostrar os limites muda a decisão de quem lê um indicador, ou só o gráfico?

**Método.** Experimento com sorteio. Pessoas que participam de reuniões de resultado recebem dez séries curtas, metade delas com mudança de verdade e metade só com acaso. Um grupo vê a linha simples. Outro vê a linha com limites. Um terceiro vê os limites e uma frase que explica o uso. Cada pessoa responde se investigaria e escreve uma causa provável.

**Dado.** Acertos dos dois tipos, separados. Número de causas inventadas para séries sem causa. Tempo de resposta. As séries são geradas por computador, então a resposta certa é conhecida.

**Análise.** Compare as taxas dos dois erros entre os grupos, com intervalo. Registre o plano antes de coletar. Com 60 pessoas por grupo e dez séries cada uma, as respostas da mesma pessoa se parecem: use um modelo que leve isso em conta.

**Ameaças à validade.** Decidir em um questionário não custa nada, e na empresa custa. Quem aceita participar pode gostar de números. A frase explicativa pode ensinar a resposta esperada.

**Ética.** Participação voluntária, sem a chefia saber quem acertou.

# lembrar
## O que está em disputa hoje
**O mérito é do gráfico ou da conversa?** O ensaio francês mostrou efeito para um pacote, e as próprias autorias não conseguem separar as partes [@duclos2020]. Se o efeito for da reunião trimestral com responsáveis, muitos desenhos serviriam. Se for dos limites, o desenho importa. A diferença decide onde gastar: em software de monitoramento ou em horas de gente.

**Poucas regras ou muitas.** A tradição da Western Electric soma testes para ganhar sensibilidade. O NIST dá o preço, um alarme falso a cada 92 pontos, em vez de 371 [@nistpmc32]. Anhøj e Wentzel-Larsen propõem começar sem limite nenhum, com a mediana e duas regras de sequência, e só depois acrescentar os três desvios [@anhoj2018]. A proposta tem uma vantagem para iniciantes: cabe em papel e lápis. E tem um limite que eles mesmos declaram: sequências não enxergam o susto de um dia só, que foi o caso da quarta-feira.

**Um gráfico ou um modelo que aprende.** Sistemas atuais vigiam milhares de séries com programas que se ajustam sozinhos. O ganho em estação do ano e tendência é real. A perda é que o limite deixa de ser uma linha que Mauro consegue discutir. Uma regra que ninguém entende não tem como ser contestada por quem conhece o processo. Janelas e limiares para modelos são assunto de [aula:janeladrift].

**A desculpa automática.** Já existem painéis que escrevem, com um modelo de linguagem, um parágrafo de explicação para cada subida e cada descida. É Mauro em escala: alguém exige uma causa, e uma causa é entregue, com boa gramática. Nenhuma obra desta aula mediu esse uso, e o que segue é inferência nossa. O texto gerado para um ponto dentro da faixa é ruído com aparência de análise. A mesma ferramenta pode ser útil se a ordem mudar: primeiro a regra decide se há sinal, depois o modelo ajuda a juntar registros daquele dia, e uma pessoa verifica. Peça ao fornecedor uma demonstração em que a resposta certa seja "nada aconteceu".

## Três perguntas abertas e como investigar cada uma
::: aberto O que, no pacote, produz o efeito?
**Por que está aberta:** Duclos e colegas dizem que a atenção à qualidade, em vez dos gráficos, pode ter melhorado os resultados, e que o efeito em outro contexto é desconhecido [@duclos2020].
**Método:** sorteio com três grupos: reunião trimestral com gráfico, reunião com tabela simples, rotina habitual.
**Dado:** eventos por unidade, número de mudanças feitas no processo e horas gastas.
**Ameaça:** equipes conversam entre si, e quem recebeu a tabela pode desenhar o gráfico sozinho.
**O que mudaria a conclusão:** se tabela e gráfico empatarem, o que funciona é a hora marcada.
:::

::: aberto Quando recomeçar a base?
**Por que está aberta:** Anhøj e Wentzel-Larsen pedem estudos sobre o que acontece quando centro e limites são recalculados enquanto os dados crescem [@anhoj2018]. O caso de Ribeirão Preto mostra o custo de esperar demais [@carmo2026].
**Método:** simular séries com mudanças lentas e bruscas e comparar quatro políticas: base fixa, janela que anda, recomeço após sinal confirmado, recomeço por decisão de pessoas.
**Dado:** alarmes falsos, atraso na detecção e tempo em que a faixa descreve um passado que acabou.
**Ameaça:** séries simuladas são mais limpas que as reais.
**O que mudaria a conclusão:** se a janela que anda perder poucas mudanças lentas, a base fixa perde seu principal argumento.
:::

::: aberto O alerta melhora o processo ou só escolhe o pior momento?
**Por que está aberta:** Cecil e colegas acharam uma queda grande depois do alerta e não conseguiram separá-la da regressão à média [@cecil2018].
**Método:** comparar casos logo acima do limite com casos logo abaixo, que são quase iguais e só diferem no aviso. É a mesma lógica de estudos que exploram um corte arbitrário.
**Dado:** nível do indicador nos doze meses seguintes, nos dois lados do corte.
**Ameaça:** poucos casos perto do limite; e quem ficou por um triz pode ter sido avisado por outro canal.
**O que mudaria a conclusão:** se os dois lados caírem igual, o alerta mede o momento e não muda nada.
:::

## Leve isto para a segunda-feira
Escolha um indicador que hoje gera reunião. Um só. Depois:

1. Junte os últimos 25 a 50 valores, na ordem, com data.
2. Calcule a média, o salto médio e a faixa. Dez minutos de planilha.
3. Conte quantas reuniões do último trimestre trataram de pontos dentro da faixa.
4. Compare o desvio geral com o desvio dos saltos. Muito diferentes? O nível andou, e a pergunta é quando.
5. Combine, por escrito, quem investiga, por quanto tempo e que "não achei" é resposta aceita.
6. Se o que incomoda está dentro da faixa, tire o assunto da reunião de resultado e leve para quem pode mudar o processo. O caminho está em [aula:pdca] e em [aula:dmaic].

**Quando não usar.** Quando um único caso já é inaceitável, como um vazamento de dados ou um acidente: ali se investiga sempre, dentro ou fora de qualquer limite. Quando há menos de uma dúzia de pontos: desenhe a linha e converse. Quando ninguém terá tempo de investigar: o gráfico vira enfeite, e a fotocópia do fornecedor de polias faz o mesmo papel. E quando o número é de uma pessoa só: troque o gráfico por uma conversa.
