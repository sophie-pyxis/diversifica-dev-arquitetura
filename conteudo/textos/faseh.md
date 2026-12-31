# ideia
## Um ajuste muda a peça; um novo ciclo muda o que se supôs
A primeira passada deu duas perguntas: o desenho acomoda? A promessa muda? Elas funcionam porque apontam para coisas diferentes. A primeira olha para dentro, para as peças e o que elas supõem. A segunda olha para fora, para quem recebeu a promessa.

Falta dizer o que é "acomodar". Todo desenho aprovado carrega suposições que ninguém repete em voz alta. O do Alameda supunha que um fornecedor mandaria uma prova de identidade, que uma pessoa analisa vinte casos por dia e que os pedidos chegam em horário comercial. Enquanto as suposições valem, mexe-se nas peças. Quando uma cai, mexer nas peças é consertar a resposta de uma pergunta que mudou.

::: definicao Ajuste e novo ciclo, nesta aula
Um **ajuste** é uma mudança que mantém de pé todas as suposições escritas no desenho aprovado e todas as promessas feitas com base nele. Um **novo ciclo** é o trabalho de rever uma suposição ou uma promessa, com o tamanho da parte que dependia dela. Entre os dois existe uma zona de dúvida, e ela se resolve com uma investigação curta, e não com uma votação.
:::

A definição é da aula. Repare no que ela não diz. Não fala em custo, nem em quantidade de código, nem em urgência. Trocar todos os servidores pode ser um ajuste. Mudar uma linha que decide quem é recusado pode pedir um ciclo.

O TOGAF fecha o seu método com uma fase dedicada a acompanhar a arquitetura depois da entrega e a decidir quando recomeçar. O texto dela pede cadastro no The Open Group. Tentamos abri-lo em 29 de dezembro de 2026 e caímos na tela de entrada. Não o lemos, e nada aqui o resume. Da página pública sabemos a estrutura do padrão e a data da sua correção mais recente [@c220]. A aula responde à pergunta da fase com pesquisas e casos abertos.

## O perigo mora na mudança que parece pequena
Em 1990, Rebecca Henderson e Kim Clark estudaram fabricantes de equipamentos que gravam circuitos em chips. Empresas líderes caíam diante de mudanças que pareciam modestas. A explicação foi separar duas coisas que se costuma chamar de "mudança": trocar uma **peça** e trocar a **ligação** entre as peças. Uma inovação que mantém as peças e muda como elas se encaixam destrói o conhecimento que a empresa tem sobre o conjunto. E é difícil de perceber, porque esse conhecimento está embutido na forma como a casa se organiza e troca informação [@henderson1990].

Traduza para o Alameda. Trocar o fornecedor de identidade por outro que entrega a mesma prova, no mesmo momento, é trocar a peça. Aceitar um fornecedor que entrega a prova **dois minutos depois** parece igual na reunião. Só que agora a abertura termina antes de a prova chegar. Mudou a ordem entre as partes. Quem olha a lista de peças não vê diferença.

Daí uma pergunta melhor que "o quanto mudou?": **quem conversa com quem, quando e com qual dado: algo disso mudou?**

## Todo sistema usado muda, e todo sistema mudado se complica
Meir Lehman observou nos anos 1970 programas grandes ao longo de muitas versões. Classificou-os pela relação com o mundo em que rodam, e concluiu que alguns nunca ficam prontos: o uso muda o ambiente, o ambiente cobra mudança, e a manutenção não termina [@lehman1980]. As generalizações dele ficaram conhecidas como leis da evolução do software.

"Lei" é palavra forte. Uma revisão sistemática de 2013 acompanhou quatro décadas de estudos e encontrou controvérsia frequente sobre a validade delas; a última revisão das próprias leis já tinha uns quinze anos [@herraiz2013]. O que se pode levar com segurança é mais modesto. Sistema em uso sofre pressão para mudar, e quem planeja como se a entrega fosse o fim planeja errado.

## Mudar aos poucos ou aos saltos: duas escolas
Uma escola diz que organizações mudam aos **saltos**. Connie Gersick comparou teorias de seis campos, do desenvolvimento de pessoas à evolução biológica, e achou o mesmo desenho: longos períodos em que uma estrutura profunda permite só adaptações pequenas, interrompidos por revoluções curtas [@gersick1991]. Na tecnologia, Rajiv Sabherwal e colegas acompanharam três organizações e viram algo parecido entre estratégia e sistemas. O detalhe útil é o motivo da calmaria: às vezes tudo vai bem, e às vezes **quem dirige não percebe que vai mal**. As revoluções pediam uma combinação de gatilhos fortes, e as organizações hesitavam [@sabherwal2001].

A outra escola responde que as melhores mudam **o tempo todo**. Shona Brown e Kathleen Eisenhardt compararam seis empresas de computadores. As bem-sucedidas combinavam poucas regras claras com muita conversa, faziam experiências baratas sobre o futuro e passavam de um projeto ao seguinte em **ritmo marcado** [@brown1997]. Karl Weick e Robert Quinn organizaram o debate: mudança episódica e mudança contínua partem de ideias diferentes sobre a inércia, e pedem ajudas diferentes [@weick1999].

As duas cabem na mesma casa, e esta leitura é da aula. O ajuste é a mudança contínua. O novo ciclo é o episódio. O erro caro é usar um no lugar do outro: tratar como episódio o que era rotina, ou tratar como rotina, ajuste após ajuste, o que já pedia um episódio.

## Um plano pode nascer sabendo quais reações vai ter
Quem projeta contra enchentes não pode esperar cem anos para saber se acertou. Marjolijn Haasnoot e colegas, nos Países Baixos, juntaram dois métodos em um só. O plano define uma visão, compromete-se com ações de curto prazo e escreve o que será vigiado. Para cada sinal há um valor crítico, e cada valor tem uma reação preparada [@haasnoot2013, p. 486-487].

A lista de reações é o que nos interessa, porque são quatro, e não duas.

| Reação prevista | O que ela faz com o plano | No Alameda |
|---|---|---|
| Defender | Nada muda no plano; protege-se o que ele prometeu | Reforço temporário na análise manual |
| Corrigir | O plano é ajustado | Novo texto na tela, que reduz fotos ilegíveis |
| Aproveitar | O plano é ajustado para ganhar algo que apareceu | O fornecedor passa a mandar a prova em segundos; tira-se uma espera |
| Reavaliar | As suposições caíram; volta-se à análise | A prova deixou de existir |

A primeira passada juntou as três primeiras sob o nome "ajuste". Vale separá-las, porque **defender** não resolve nada e às vezes é a coisa certa a fazer hoje. Davi precisa de reforço na semana 4, antes de alguém saber a causa. Confundir o reforço com a solução é o começo de muitos anos de reforço.

Os mesmos autores chamam de **ponto de virada** a condição em que uma ação deixa de cumprir o objetivo, e observam que a data exata importa menos do que ter a ordem de grandeza certa [@haasnoot2013, p. 487].

## Cada reação tem uma dona diferente
Boa parte das brigas da semana 4 não é sobre o diagnóstico. É sobre quem pode agir sem pedir. As quatro reações ajudam a repartir. O quadro é proposta da aula.

| Reação | Quem decide | Prazo típico | O que precisa registrar |
|---|---|---|---|
| Defender | Quem opera | No dia | O que foi reforçado, e até quando |
| Corrigir | A equipe do sistema | Dias | O que mudou, e a distância do aprovado |
| Aproveitar | A equipe, com quem cuida do produto | Semanas | O ganho esperado, para conferir depois |
| Reavaliar | Quem responde pela promessa, com a arquitetura | Um mês ou mais | A suposição que caiu e o tamanho do ciclo |

Duas consequências. Davi não precisa de permissão para se defender, e quem o faz esperar por um comitê confundiu a primeira linha com a quarta. E a equipe não pode, sozinha, tratar a queda de uma suposição como correção, mesmo que saiba programá-la em um dia. O tamanho do trabalho e o tamanho da decisão são coisas separadas.

O registro da primeira linha merece cuidado. Defesa sem data vira o jeito normal de trabalhar. Seis meses depois, ninguém lembra que o reforço era provisório, e o painel mostra tudo bem, porque três pessoas o seguram com as mãos.

## O que fica com as aulas vizinhas
O gatilho escrito dentro de uma decisão isolada, com sua anatomia, é assunto de [aula:adrvivo]. Como planejar voltas *durante* o desenho está em [aula:iteracao], e quando parar de dar voltas, em [aula:togaf]. A regra para avançar uma onda de migração, com a estatística de olhar várias vezes, é de [aula:gateonda]. A conferência da obra é da aula anterior, [aula:faseg]. Quem pode decidir está em [aula:alcada], e como conduzir as pessoas pela mudança, em [aula:mudar]. Aqui a pergunta é uma: **o que está no ar ainda responde ao que se supôs, e, se não, qual o tamanho da volta?**

# imagine
## A telha se vê; a viga, só quem sobe
**Onde o telhado acerta.** O sintoma é o mesmo nos dois casos: água no chão. Quem decide pelo tamanho da poça erra. A decisão vem de subir e olhar o que sustenta.

**Onde engana.** Uma viga apodrece sozinha, devagar, e o carpinteiro reconhece madeira podre. Uma suposição de sistema pode cair de um dia para o outro, por decisão de alguém que nunca ouviu falar do seu telhado, como um fornecedor que mudou de produto. E ninguém nasce sabendo reconhecer suposição podre. É preciso que ela tenha sido escrita.

**O que esconde.** No centro comunitário, quem se molha é quem decide consertar. No banco, quem espera três dias pela conta não participa da reunião. A demora tem um custo que não aparece para quem demora, e por isso o limite precisa ser combinado antes, com alguém que fale por quem está embaixo da goteira.

# preveja
## Reagimos ao sinal e esquecemos de onde ele vem
Caio viu 16% e quis parar tudo. Marta pediu calma. A psicologia tem um nome para o que separa os dois. Cade Massey e George Wu fizeram experimentos em que as pessoas viam uma sequência de sinais e diziam se achavam que o mundo por trás tinha mudado. O padrão foi estável: reagimos sobretudo ao **sinal** e só depois ao **sistema** que o produz [@massey2005].

Isso gera dois erros opostos, e cada um tem o seu lugar.

- Em ambiente **estável com sinal ruidoso**, reagimos **demais**. A taxa semanal de um canal pequeno oscila, e cada oscilação vira reunião.
- Em ambiente **instável com sinal preciso**, reagimos **de menos**. O fornecedor avisou por escrito que ia parar, e ninguém agiu.

O Alameda conseguiu os dois ao mesmo tempo. Assustou-se com 16%, que era fraco como sinal, e ignorou o e-mail, que era forte.

Seria de esperar que a experiência corrigisse. Ye Li, Massey e Wu testaram isso em um estudo de 2025, com cada participante fazendo 20 rodadas no mesmo ambiente. O padrão diminuiu pouco. Houve melhora em algumas condições de sinal claro, e nenhuma em outras [@li2025, resumo]. Eles lembram que, no laboratório, o retorno era imediato e nítido. Na vida costuma ser atrasado e ambíguo. E citam uma saída: regras combinadas antes, que limitam a liberdade de quem decide, para evitar a corrida atrás do ruído [@li2025, seção 6.1].

É um argumento a favor da folha do Alameda que não depende de disciplina nem de caráter. **A regra escrita antes compensa um erro que a prática não corrige.** São experimentos com urnas e probabilidades, e a passagem para reuniões de arquitetura é inferência da aula.

## Oito passos pequenos parecem oito passos pequenos
O segundo erro de previsão é somar mal. Cada mudança foi avaliada, cada uma mexeu 3% no tempo de resposta, e em todas alguém disse com razão que 3% não é nada.

```svg alt="Oito barras crescentes, de 3% a 27%. Em cada uma, só a ponta amarela, de uns 3%, é daquela mudança" legenda="Quem olha a ponta amarela vê sempre 3%. Quem olha a barra inteira vê 27%."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Oito mudanças de 3%</text><path d="M40 206H384" stroke="#a9b7c6" stroke-width="1.5"/><rect x="46" y="190.4" width="30" height="15.6" rx="4" fill="#6aaeff"/><rect x="46" y="190.4" width="30" height="15.6" rx="3" fill="#facc15"/><text x="61" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="61" y="183.4" font-size="15" text-anchor="middle" fill="#e6edf3">3%</text><rect x="88" y="174.3" width="30" height="31.7" rx="4" fill="#6aaeff"/><rect x="88" y="174.3" width="30" height="16.1" rx="3" fill="#facc15"/><text x="103" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><rect x="130" y="157.8" width="30" height="48.2" rx="4" fill="#6aaeff"/><rect x="130" y="157.8" width="30" height="16.6" rx="3" fill="#facc15"/><text x="145" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><rect x="172" y="140.7" width="30" height="65.3" rx="4" fill="#6aaeff"/><rect x="172" y="140.7" width="30" height="17.0" rx="3" fill="#facc15"/><text x="187" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="187" y="133.7" font-size="15" text-anchor="middle" fill="#e6edf3">13%</text><rect x="214" y="123.2" width="30" height="82.8" rx="4" fill="#6aaeff"/><rect x="214" y="123.2" width="30" height="17.6" rx="3" fill="#facc15"/><text x="229" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><rect x="256" y="105.1" width="30" height="100.9" rx="4" fill="#6aaeff"/><rect x="256" y="105.1" width="30" height="18.1" rx="3" fill="#facc15"/><text x="271" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><rect x="298" y="86.5" width="30" height="119.5" rx="4" fill="#6aaeff"/><rect x="298" y="86.5" width="30" height="18.6" rx="3" fill="#facc15"/><text x="313" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><rect x="340" y="67.3" width="30" height="138.7" rx="4" fill="#6aaeff"/><rect x="340" y="67.3" width="30" height="19.2" rx="3" fill="#facc15"/><text x="355" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><text x="355" y="60.3" font-size="15" text-anchor="middle" fill="#e6edf3">27%</text><text x="44" y="60" font-size="15" text-anchor="start" fill="#facc15">amarelo: esta mudança</text><text x="44" y="82" font-size="15" text-anchor="start" fill="#6aaeff">azul: desde o aprovado</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">número da mudança</text></svg>
```

Depois de oito, o tempo cresceu 27%, porque $1{,}03^8 \approx 1{,}267$. Ninguém aprovou 27%. A pergunta "mudou muito desde a última vez?" recebeu oito vezes a resposta "não", e as oito estavam certas.

A agência americana que regula equipamentos médicos conhece bem esse caminho. Quando um fabricante modifica um aparelho já liberado, precisa decidir se a mudança pede nova submissão. A orientação é comparar o aparelho modificado com **o que foi liberado por último**, e não com a versão anterior. Se o efeito acumulado passa do limite, a nova submissão é devida, mesmo que nenhum passo sozinho a pedisse [@fda2017a, p. 10].

Para a arquitetura, a tradução é uma linha a mais na folha: ao lado de "mudança desde a versão anterior", uma coluna "**distância do desenho aprovado**".

## Sob ameaça, a primeira ideia costuma ser mexer no termômetro
Caio admitiu na primeira passada que ia mudar o limite do alarme. Não é desonestidade. Quando o número incomoda, há três coisas a mexer, que são o sistema, a promessa e o limite, e a última é a mais barata e a mais próxima da mão. Mudar o limite pode ser certo. A parte "Linha a linha" dá a condição: o limite muda **quando se sabe a causa**, e com a mesma cerimônia com que foi criado.

# rodar
## O que "duas semanas seguidas" compra e quanto custa
A regra do Alameda é abrir revisão quando a taxa passa de 15% por duas semanas seguidas. Ela parece bom senso. Dá para dizer exatamente o que ela faz.

Seja $p$ a chance de uma semana qualquer passar do limite. Esperando $k$ semanas seguidas, o tempo médio até o alarme é

$$ T_1 = \frac{1}{p}, \qquad T_2 = \frac{1+p}{p^2}, \qquad T_3 = \frac{1+p+p^2}{p^3} $$

Se tudo vai bem e a taxa oscila por acaso, $p$ é pequeno, e queremos $T$ grande: é o tempo entre alarmes falsos. Se algo quebrou, $p$ é grande, e queremos $T$ pequeno: é a demora até perceber. Suponha, com números inventados, 5% em semana boa e 70% depois do defeito.

| Regra | Entre alarmes falsos | Demora depois do defeito |
|---|---|---|
| Uma semana | 20 semanas | 1,4 semana |
| Duas seguidas | 420 semanas | 3,5 semanas |
| Três seguidas | 8.420 semanas | 6,4 semanas |

```svg alt="Três linhas. Uma semana: alarme falso a cada 20 semanas, demora de 1,4. Duas: a cada 8 anos, 3,5. Três: a cada 160 anos, 6,4" legenda="De uma para duas, compra-se muito sossego por duas semanas de demora. De duas para três, compra-se sossego que ninguém vai usar."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Sossego comprado, demora paga</text><text x="130" y="56" font-size="15" text-anchor="middle" fill="#34d399">alarme falso a cada</text><text x="316" y="56" font-size="15" text-anchor="middle" fill="#fb8b8b">demora</text><text x="20" y="96" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">1</text><rect x="50" y="74" width="160" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="130" y="96" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">20 semanas</text><rect x="240" y="80" width="20" height="22" rx="5" fill="#fb8b8b"/><text x="268" y="96" font-size="15" text-anchor="start" fill="#e6edf3">1,4</text><text x="20" y="146" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">2</text><rect x="50" y="124" width="160" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="130" y="146" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">8 anos</text><rect x="240" y="130" width="49" height="22" rx="5" fill="#fb8b8b"/><text x="297" y="146" font-size="15" text-anchor="start" fill="#e6edf3">3,5</text><text x="20" y="196" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">3</text><rect x="50" y="174" width="160" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="130" y="196" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">160 anos</text><rect x="240" y="180" width="90" height="22" rx="5" fill="#fb8b8b"/><text x="338" y="196" font-size="15" text-anchor="start" fill="#e6edf3">6,4</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#facc15">semanas seguidas exigidas (amarelo)</text></svg>
```

Passar de uma para duas semanas multiplica por 21 o sossego e custa duas semanas de demora. É uma compra excelente. Passar de duas para três troca um alarme falso a cada oito anos por um a cada 160, e custa mais três semanas. Ninguém precisa desse sossego.

A conta supõe semanas independentes. Se uma campanha de um mês puxa quatro semanas para cima, "duas seguidas" protege muito menos do que a tabela diz.

::: demonstracao De onde sai a segunda fórmula
Chame de $T_2$ a espera média começando do zero, e de $S$ a espera média quando a semana anterior já passou do limite. Começando do zero, gasta-se uma semana; com chance $p$ vai-se para $S$, e com $1-p$ volta-se ao zero: $T_2 = 1 + pS + (1-p)T_2$. De $S$, gasta-se uma semana; com chance $p$ acabou, e com $1-p$ volta-se ao zero: $S = 1 + (1-p)T_2$.

Substituindo, $T_2 = 1 + p + p(1-p)T_2 + (1-p)T_2 = 1 + p + (1-p^2)\,T_2$. Logo $p^2\,T_2 = 1 + p$, e $T_2 = (1+p)/p^2$.
:::

## O mesmo limite é severo com um grupo pequeno e cego com um grande
O canal parceiro tem 40 pedidos por semana; o aplicativo, 400. Os dois estão saudáveis, com 10% de análise manual. Com que frequência cada um passa de 15% por puro acaso?

| Pedidos na semana | Passa de 15% sem defeito (taxa 10%) | Passa de 15% com defeito (taxa 19%) |
|---|---|---|
| 40 | 10% das semanas | 66% das semanas |
| 120 | 3% | 84% |
| 400 | menos de 0,1% | 98% |

O número 15% não significa a mesma coisa nas três linhas. No grupo de 40, uma semana ruim em cada dez é sorte. No de 400, uma semana acima do limite já é quase uma prova, e esperar a segunda é perder tempo.

Regra prática, da aula: **escolha o limite pelo tamanho do grupo, ou o número de semanas pelo tamanho do grupo**. Um limite único para todos os canais vai incomodar o pequeno à toa ou deixar o grande sofrer. Os valores saem da distribuição binomial, com pedidos independentes.

## Cinco semanas vistas por quem acumula suspeita
Contar semanas seguidas joga informação fora: 12% depois de 16% zera tudo, como se a segunda semana não tivesse existido. Há duas maneiras de acumular.

A primeira é **somar os excessos**. A técnica chama-se soma acumulada, é usada em fábricas, e o manual do NIST a recomenda quando o desvio que se quer achar é pequeno [@nistcusum]. Escolha uma referência entre o normal e o ruim, aqui 12,5%, some o que passar dela e nunca deixe a soma ficar negativa. O alarme toca em 8.

| Semana | Taxa | Passou de 12,5 em | Soma | Alarme? |
|---|---|---|---|---|
| 1 | 10% | −2,5 | 0 | Não |
| 2 | 16% | +3,5 | 3,5 | Não |
| 3 | 12% | −0,5 | 3,0 | Não |
| 4 | 18% | +5,5 | 8,5 | **Sim** |
| 5 | 19% | +6,5 | 15,0 | Sim |

A soma lembra. Ela toca na semana 4, uma antes da regra combinada, sem ter tocado na 2.

A segunda é **atualizar uma chance**. Suponha que, a cada semana, haja 2% de chance de algo quebrar. Uma semana acima do limite acontece 10% das vezes quando tudo vai bem e 70% quando não vai. Pela regra de Bayes, a chance de já haver defeito percorre este caminho: 0,7% → 16% → 7% → 40% → **83%**.

Na semana 2, com 16%, havia cinco chances em seis de não ser nada. Caio estaria errado em parar tudo. Na semana 4, com 40%, já valia a pena olhar.

## Quando 40% já é motivo para abrir
"Vale a pena olhar" também tem conta. Abrir a revisão à toa custa horas de seis pessoas; digamos 60 mil reais. Deixar de abrir quando o defeito existe custa mais uma semana de análise lenta e de clientes esperando; digamos 90 mil. Abrir compensa quando a chance de defeito passa de

$$ \frac{60}{60 + 90} = 40\% $$

Se esperar custar 240 mil, o limiar cai para 20%, e a semana 4 passa com folga. Se custar 20 mil, sobe para 75%, e vale aguardar a 5. **O limite do alarme é um preço, e não uma propriedade do sistema.** Quando alguém pedir para mudá-lo, a boa pergunta é "qual dos dois custos mudou?".

Isso resolve a exceção que a primeira passada deixou no ar. Uma falha de segurança não espera a segunda semana porque o custo de esperar é muito maior que o de olhar à toa. É a mesma regra, com outros números.

## Dois dias de investigação valem mais do que parecem
Entre "ajuste" e "novo ciclo" há a zona de dúvida. A tentação é votar. Veja o que uma investigação curta compra.

O Alameda acha que há 40% de chance de uma suposição ter caído. Se tratar como ajuste o que pedia ciclo, perde 300 mil em semanas de contorno. Se abrir um ciclo quando um ajuste bastava, perde 200 mil. São números inventados.

- Ajustar sem olhar: $0{,}4 \times 300 = 120$ mil de perda esperada.
- Abrir o ciclo sem olhar: $0{,}6 \times 200 = 120$ mil.

Empate. É a situação em que a reunião dura três horas, porque os dois lados têm razão. É também aquela em que **a informação vale mais**.

Suponha que seguir dez pedidos do começo ao fim, por dois dias, custe 10 mil e dê a resposta certa em 85% das vezes, para os dois lados.

$$ 0{,}4 \times 0{,}15 \times 300 + 0{,}6 \times 0{,}15 \times 200 + 10 = 18 + 18 + 10 = 46 $$

De 120 para 46. A investigação economiza 74 mil, já descontados os 10 que custa. Se a dúvida fosse pequena, com 5% de chance de a suposição ter caído, ajustar sem olhar custaria 15 mil, e a investigação não se pagaria. **Investigue quando a sala está dividida, e decida quando ela não está.** O contrário é o costume: discute-se o empate e investiga-se o óbvio.

## Quando abrir um ciclo: cedo demais e tarde demais têm preço
Agora o tamanho maior. Um novo ciclo custa caro por si: parar pessoas, reabrir decisões, migrar. E adiá-lo também custa, porque o desenho velho cobra um pouco mais a cada semana em contornos e retrabalho.

Suponha que o ciclo custe 480 mil e que o custo de conviver com o desenho velho cresça 10 mil por semana, a cada semana. Repetindo ciclos a cada $t$ semanas, o custo médio semanal é

$$ C(t) = \frac{480}{t} + \frac{10\,t}{2} $$

O mínimo está em $t^* = \sqrt{2 \times 480 / 10} \approx 9{,}8$ semanas, com custo de 98 mil por semana.

```svg alt="Duas curvas com o mínimo no tempo ideal. A de custo em reta é simétrica; a de custo que acelera sobe muito mais depressa à direita" legenda="Em volta do ponto ideal, as duas são rasas. Tarde, com o custo acelerando, a curva sai do desenho."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Custo a mais, cedo ou tarde</text><path d="M40 206H390" stroke="#a9b7c6" stroke-width="1.5"/><path d="M210 60V206" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="4 5"/><polyline points="130.0,82.2 137.6,116.2 144.7,139.6 151.2,156.5 157.3,169.0 163.1,178.5 168.7,185.8 173.9,191.3 179.0,195.6 183.9,198.9 188.6,201.4 193.1,203.2 197.5,204.5 201.8,205.4 205.9,205.9 210.0,206.0 214.0,205.9 217.8,205.5 221.6,204.9 225.3,204.2 228.9,203.2 232.4,202.2 235.9,201.0 239.3,199.7 242.7,198.3 246.0,196.8 249.2,195.3 252.4,193.6 255.5,191.9 258.6,190.1 261.7,188.3 264.7,186.4 267.6,184.5 270.5,182.6 273.4,180.5 276.3,178.5 279.1,176.4 281.9,174.3 284.6,172.2 287.3,170.0 290.0,167.8 292.7,165.6 295.3,163.3 297.9,161.1 300.4,158.8 303.0,156.5 305.5,154.2 308.0,151.8 310.5,149.5 312.9,147.1 315.3,144.8 317.7,142.4 320.1,140.0 322.5,137.5 324.8,135.1 327.1,132.7 329.4,130.2 331.7,127.8 334.0,125.3 336.2,122.8 338.4,120.3 340.7,117.8 342.8,115.3 345.0,112.8 347.2,110.3 349.3,107.8 351.5,105.3 353.6,102.7 355.7,100.2 357.8,97.6 359.8,95.1 361.9,92.5 363.9,90.0 366.0,87.4 368.0,84.8 370.0,82.3" fill="none" stroke="#6aaeff" stroke-width="3.5"/><polyline points="144.7,102.0 151.2,126.8 157.3,145.6 163.1,160.2 168.7,171.6 173.9,180.6 179.0,187.7 183.9,193.3 188.6,197.6 193.1,200.9 197.5,203.2 201.8,204.8 205.9,205.7 210.0,206.0 214.0,205.7 217.8,205.0 221.6,203.7 225.3,202.1 228.9,200.0 232.4,197.6 235.9,194.9 239.3,191.8 242.7,188.3 246.0,184.6 249.2,180.6 252.4,176.3 255.5,171.7 258.6,166.9 261.7,161.8 264.7,156.5 267.6,150.9 270.5,145.0 273.4,139.0 276.3,132.7 279.1,126.1 281.9,119.4 284.6,112.4 287.3,105.2 290.0,97.8 292.7,90.1 295.3,82.3 297.9,74.2" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><text x="163.1" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">½×</text><text x="210.0" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">1×</text><text x="276.3" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">2×</text><text x="370.0" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">4×</text><text x="388" y="150" font-size="15" text-anchor="end" fill="#6aaeff">em reta</text><text x="290" y="54" font-size="15" text-anchor="end" fill="#fb8b8b">acelerando</text><text x="200" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">tempo de espera, contra o ideal</text></svg>
```

Errar por um fator de dois, para qualquer lado, custa os mesmos **25%** a mais. Isso é um alívio: não é preciso acertar a semana. Em volta do mínimo a curva é rasa, e discutir se são nove ou onze semanas é perder uma tarde.

Só que essa simetria depende de o custo crescer em linha reta. Se ele acelera, porque cada contorno exige outro contorno, a curva entorta. Com um custo que cresce com o quadrado do tempo, reabrir na metade do prazo ideal custa 42% a mais, e reabrir no dobro custa 67%. Com quatro vezes o prazo, custa **5,5 vezes** o ideal.

A regra que sai daí tem duas partes:

1. **Se você não sabe se o custo acelera, erre para o lado de cedo.** O preço do excesso de zelo é mais brando que o do atraso.
2. **Descubra se acelera.** Anote por mês as horas gastas em contornos. Três meses com o mesmo aumento formam uma reta. Três meses com *aumento* crescente formam uma curva.

::: limite O que esta conta esconde
Os números são inventados, e ninguém repete ciclos em intervalos iguais. O modelo trata o custo do ciclo como fixo, mas ele também sobe com a espera, porque há mais coisas penduradas no desenho velho. Isso reforça a conclusão. Ele também ignora que abrir um ciclo cedo pode ser aprender pouco: talvez a suposição volte a valer na semana seguinte.
:::

## Um ciclo em fatias compra o direito de parar
Aberto o ciclo, resta escolher entre fazê-lo inteiro e fazê-lo em pedaços. A conta abaixo usa números inventados.

O ciclo da identidade custa 300 mil. Se a nova forma de verificar funcionar com as clientes, evita 600 mil em perdas. A equipe acredita nisso com 60% de chance.

- **Inteiro.** Gasta-se 300 sempre, e ganha-se 600 em 60% das vezes: $0{,}6 \times 600 - 300 = 60$ mil.
- **Em fatias.** A primeira custa 80, vai a um grupo pequeno e mostra se a ideia funciona. O total sobe para 320, porque dividir tem custo. Se não funcionar, para-se ali: $0{,}6 \times (600 - 320) - 0{,}4 \times 80 = 168 - 32 = 136$ mil.

As fatias custam mais quando tudo dá certo e valem mais do dobro na média, porque o fracasso sai por 80 em vez de 300. O ganho vem todo de uma decisão: **parar**. Se a organização nunca para, a primeira fatia é só o começo de um ciclo mais caro. Por isso a fatia precisa de um critério escrito antes, e [aula:gateonda] mostra como escrevê-lo.

A escolha da primeira fatia também conta. Ela deve testar a suposição mais duvidosa, e não a parte mais confortável. No Alameda, a dúvida é se as clientes conseguem tirar a foto do documento. Começar pela tela de administração seria gastar 80 mil sem aprender nada.

## O limite precisa tocar antes do ponto sem volta
Há um último erro de relógio. Um limite pode estar certo e tocar tarde, porque a reação demora.

Se a taxa piora 0,6 ponto por semana, a promessa quebra em 25% e a troca do fornecedor leva 12 semanas, o alarme em 25% toca quando já faltam 12 semanas de promessa quebrada. Ele deveria tocar em $25 - 0{,}6 \times 12 = 17{,}8\%$. Se a piora for de 0,9 por semana, em 14,2%.

Escreva os dois números separados: o **ponto sem volta**, em que a promessa quebra, e o **ponto de partida**, em que ainda dá tempo. A distância entre eles é a velocidade da piora vezes o tempo da reação. O que costuma faltar nas folhas é o tempo da reação. Pergunte a quem vai executar, e não a quem escreveu o plano.

# linhas
## Um limiar bem escrito tem oito campos
A primeira linha da folha do Alameda dizia: "duas semanas seguidas acima de 15% abrem uma revisão". É uma boa frase, e ainda deixa várias perguntas sem resposta. Eis a versão completa.

| Campo | No Alameda | O que acontece se faltar |
|---|---|---|
| Medida | Pedidos enviados à análise manual ÷ pedidos recebidos na semana | Cada painel divide por um número diferente |
| Grupo | Aplicativo e parceiro, separados | O canal pequeno some na média |
| Limite e janela | Aplicativo: 13% em uma semana. Parceiro: 20% em uma, ou 15% em duas | O pequeno dispara à toa |
| Suposição que ele vigia | "O fornecedor manda a prova em todo pedido" | O alarme toca e ninguém sabe onde olhar |
| Primeira ação | Seguir dez pedidos do começo ao fim, em dois dias | Marca-se uma reunião |
| Quem abre | Marta, sem pedir licença | Espera-se a volta de alguém |
| Ponto sem volta | 25%: a promessa de um dia deixa de caber | Descobre-se que era tarde |
| Validade do próprio limite | Rever em junho, ou se o volume dobrar | O limite envelhece calado |

O quarto campo transforma um número em ferramenta de arquitetura. Um painel de operações vigia **sintomas**. A folha da arquitetura vigia **suposições**. Muitas vezes há um jeito mais direto de olhar a suposição do que esperar pelo sintoma. Contar quantos pedidos chegaram sem a prova do fornecedor teria mostrado o problema na primeira hora, e não na quinta semana.

## A folha que São Paulo passou a usar depois de 2014
O exemplo mais claro de limiar escrito antes que encontramos no Brasil está em um conjunto de represas. O Sistema Cantareira abastece cerca de metade da população da região metropolitana de São Paulo. Depois da crise de 2014 e 2015, as agências de águas publicaram uma regra conjunta: o volume guardado define a **faixa**, e a faixa define quanto a companhia pode retirar no mês seguinte [@ana2025out].

O que dá para ver nos comunicados e boletins:

| Data de apuração | Volume útil | Faixa no mês seguinte | Retirada autorizada |
|---|---|---|---|
| 30 de setembro de 2025 | 28,31% | 4, Restrição | até 23 m³/s, em vez de 27 |
| 31 de dezembro de 2025 | 20,18% | 4, Restrição | até 23 m³/s |
| 30 de novembro de 2026 | 60,78% | 1, Normal | até 33 m³/s |

```svg alt="Linha que cai de 52,7% em maio para 23,3% em outubro e 20,18% em dezembro, acima de um limite tracejado em 20%" legenda="Abaixo de 30%, o sistema entrou em Restrição. Em dezembro faltou 0,18 ponto para a faixa seguinte, e a regra foi aplicada como estava escrita."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Cantareira, 2025: volume no fim do mês</text><path d="M40 148.0H392" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="44" y="142.0" font-size="15" text-anchor="start" fill="#facc15">30%</text><path d="M40 184.0H392" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="44" y="178.0" font-size="15" text-anchor="start" fill="#fb8b8b">20%</text><polyline points="56,66.3 102,85.6 148,107.6 194,131.5 240,154.1 286,172.0 332,180.4 378,183.4" fill="none" stroke="#6aaeff" stroke-width="3.5"/><circle cx="56" cy="66.3" r="5" fill="#6aaeff"/><text x="56" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">mai</text><circle cx="102" cy="85.6" r="5" fill="#6aaeff"/><text x="102" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">jun</text><circle cx="148" cy="107.6" r="5" fill="#6aaeff"/><text x="148" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">jul</text><circle cx="194" cy="131.5" r="5" fill="#6aaeff"/><text x="194" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">ago</text><circle cx="240" cy="154.1" r="5" fill="#6aaeff"/><text x="240" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">set</text><circle cx="286" cy="172.0" r="5" fill="#6aaeff"/><text x="286" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">out</text><circle cx="332" cy="180.4" r="5" fill="#6aaeff"/><text x="332" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">nov</text><circle cx="378" cy="183.4" r="5" fill="#6aaeff"/><text x="378" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">dez</text><text x="66" y="62" font-size="15" text-anchor="start" fill="#e6edf3">52,7%</text><text x="388" y="166" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">20,18%</text><text x="388" y="206" font-size="15" text-anchor="end" fill="#fb8b8b">faixa mais severa</text></svg>
```

As fontes são os documentos da agência [@ana2025out; @ana2025mensal; @ana2026jan; @ana2026dez]. Quatro qualidades dessa folha servem a qualquer sistema.

**Tem data para olhar.** Vale o volume do último dia do mês. Ninguém discute se hoje conta.

**O número traz a ação junto.** Faixa 4 quer dizer 23. Não quer dizer "acompanhar com atenção".

**Aguenta o caso de fronteira.** Em dezembro de 2025, 0,18 ponto separou a Restrição da faixa seguinte, mais severa. O comunicado escreveu o número e aplicou a regra. É o momento em que uma organização descobre se tem uma regra ou uma sugestão.

**Mostra a velocidade.** De maio a outubro de 2025, o volume útil caiu de 52,70% para 23,33%, quase 6 pontos por mês [@ana2025mensal]. Quem lê isso sabe quantos meses restam, e não só onde está.

Não julgamos se os valores das faixas são os melhores. As próprias agências afirmam que são adequados. O que se aprende aqui é a forma.

No Ceará, Luiz Martins de Araújo Júnior propôs em sua tese um desenho parecido para as secas urbanas, com estados que vão do normal à emergência. Ele chama de **gatilho** o limiar que dispara a ação, e amarra cada estado a um tipo de medida e a um nível de planejamento [@araujo2018, p. 88]. A diferença que interessa: ele junta medição e **previsão**. O estado de amanhã, e não só o de hoje, pode acionar a preparação.

## Cinco mudanças, uma tabela
A tabela abaixo leva a decisão da primeira passada a casos menos limpos. Os casos são inventados.

| Mudança | Alguma suposição caiu? | Alguma promessa muda? | Distância do aprovado | Caminho |
|---|---|---|---|---|
| Trocar a biblioteca que desenha a tela | Não | Não | Nenhuma | Ajuste |
| O fornecedor passa a responder em 2 minutos, e não em 2 segundos | Sim: "a prova chega antes do fim" | Talvez | A ordem das etapas mudou | Investigar dois dias; provável ciclo pequeno |
| Oitavo ajuste no motor de decisão em um ano | Nenhuma sozinha | Não | 27% mais lento que o aprovado | Parar e comparar com o aprovado |
| Lei nova obriga a explicar toda recusa | Sim: "a regra não precisa ser guardada" | Sim, há uma nova | Um dado que não existia | Ciclo, do tamanho da decisão de crédito |
| O número de pedidos dobrou | Depende: a capacidade foi escrita? | Não | Nenhuma no desenho | Ajuste, se havia folga escrita |

A última linha ensina uma coisa sobre a fase anterior. Se o desenho dissesse "até 800 pedidos por dia", a resposta sairia sem reunião. **Boa parte da dificuldade de decidir depois vem do que não foi escrito antes.**

A segunda linha mostra a zona de dúvida. A orientação da agência americana de equipamentos médicos para mudanças em software dá um critério que se pode tomar emprestado. Começa-se por avaliar se a mudança *poderia* afetar de modo relevante a segurança ou o efeito. Se a resposta inicial for não, testes de rotina a confirmam. E, **se os testes trouxerem algo inesperado, a decisão volta para a mesa** [@fda2017b, p. 6-7]. A surpresa é o sinal.

O mesmo guia lembra que melhorar também conta. Uma mudança feita para aumentar muito a segurança passa pelo caminho longo, porque o efeito relevante pode ser positivo ou negativo [@fda2017b, p. 5-6]. Equipes costumam pular a revisão justamente nas mudanças "que só melhoram". As duas orientações são anteriores à nova regra de qualidade daquela agência, em vigor desde fevereiro de 2026, e tratam de aparelhos médicos. Usamos a forma do raciocínio.

## O tamanho do ciclo sai do que dependia da suposição
Decidido que é um ciclo, de que tamanho? A resposta não é "do tamanho do susto". É seguir a suposição.

1. **Escreva a suposição que caiu.** "Todo pedido chega com a prova de identidade do fornecedor."
2. **Liste quem se apoiava nela.** A regra de aprovação automática; o prazo de um dia; o texto que a cliente lê; o cálculo de quantas pessoas Davi precisa.
3. **Para cada item, pergunte se ele tem outro apoio.** O texto da tela não depende da prova: fica fora. O prazo depende: entra.
4. **Escreva o que fica proibido de mudar.** A tela, o cadastro, a conta no sistema central. Essa lista protege o ciclo de virar reforma.
5. **Escreva quando acaba.** "Quando 95% dos pedidos tiverem uma prova aceita sem análise manual, ou em seis semanas, com uma decisão sobre continuar."

O quarto passo é o mais esquecido. Um ciclo aberto atrai desejos antigos, e cada um chega com um bom motivo. Sem a lista, em três semanas o ciclo da identidade estará redesenhando o cadastro.

## A carta do ciclo da identidade, preenchida
Com os cinco passos respondidos, a carta cabe em meia página. Os dados são inventados.

- **Suposição que caiu.** Todo pedido chega com a prova de identidade do fornecedor. Desde a semana 2, parte chega sem ela.
- **Promessa mantida.** Conta em um dia útil.
- **O que entra.** Regra de aprovação automática; contrato com o fornecedor; texto da tela da foto; cálculo da equipe de análise.
- **O que não entra.** Cadastro, conta no sistema central, aplicativo do parceiro, desenho das telas.
- **Primeira fatia.** Duzentos pedidos com uma segunda forma de prova, em dez dias úteis. Segue se pelo menos 80% forem aceitos sem análise manual.
- **Defesa enquanto isso.** Três pessoas a mais na análise, até 6 de fevereiro.
- **Fim.** 95% dos pedidos com prova aceita sem análise manual, ou seis semanas, com uma decisão sobre continuar.
- **Quem desliga o caminho antigo.** Nádia, no dia em que o critério de fim for cumprido.
- **O que faria encerrar antes.** O fornecedor voltar a mandar a prova, por contrato e por escrito.
- **Quem fala com as clientes que já esperam.** Rosa, até o fim da semana.

As duas linhas que as pessoas costumam pular são "o que não entra" e "quem desliga". A primeira segura o ciclo do tamanho que ele foi aprovado. A segunda evita ficar com dois caminhos para sempre.

## O e-mail do fornecedor deveria ter tido um endereço
O sinal mais forte do caso não estava no painel. Estava em uma caixa de entrada. O fornecedor avisou que ia parar de mandar a prova, e o aviso não encontrou ninguém. Vale perguntar o que faltou, porque falta em muitos lugares.

**Faltou um destino.** O contrato pedia aviso por escrito e não dizia a quem. Uma linha resolve: um endereço que mais de uma pessoa lê, com resposta de recebimento em dois dias.

**Faltou a ligação.** Quem abriu o e-mail viu "mudança no serviço de validação" e não tinha como saber que uma promessa pública dependia daquilo. A lista de suposições, com o nome do fornecedor ao lado, permite procurar.

**Faltou o prazo.** Trocar um fornecedor leva 12 semanas na conta da parte anterior, "Veja acontecer". Um contrato que permite avisar com 30 dias garante oito semanas de promessa quebrada. O tempo da reação deveria ter entrado na negociação. [aula:clausulas] trata de como pedir isso.

Um painel nunca substitui as notícias que chegam por escrito, e o contrário também vale. A diferença é que quase toda organização tem quem cuide do painel, e quase nenhuma tem quem cuide das notícias.

## A regra que ensina a não chamar de ciclo
O quadro das quatro reações, na parte "Ideia", tem um defeito que só aparece quando gente de verdade o usa. Leia a coluna do meio de novo. Quem **corrige** é a equipe. Quem **reavalia** é outra pessoa. Dizer "a suposição caiu" é, para a equipe, o mesmo que dizer "tirem isto da minha mão".

Veja o registro de Nádia, no Banco Alameda, um ano depois do caso do fornecedor. A suposição agora é outra: uma pessoa analisa vinte casos por dia.

| Mês | Média por pessoa | O que Nádia escreveu |
|---|---|---|
| Março | 17 | Correção: tela reorganizada |
| Maio | 15 | Correção: filtro novo |
| Julho | 14 | Correção: treinamento |
| Setembro | 13 | Correção: atalhos no teclado |

Quatro correções em sete meses, e a média só desceu. Iara, a arquiteta, pergunta por que ninguém abriu um ciclo. Nádia responde sem levantar a voz: "Porque da última vez que eu disse que uma suposição tinha caído, vocês fizeram uma carta, um comitê e uma primeira fatia. Eu soube das reuniões pela agenda dos outros. A minha equipe descobriu o problema e virou visita."

### Um banco de verdade já tinha visto isso
Gerry McNamara, Henry Moon e Philip Bromiley examinaram decisões de crédito comercial. O banco tinha uma defesa contra quem insiste em um empréstimo ruim: mais acompanhamento e troca da pessoa responsável. A defesa funcionou, e a insistência caiu. Ela também produziu o que ninguém queria. Parte das pessoas **resistia a rebaixar a nota de risco** do cliente, porque era o rebaixamento que trazia a intervenção, e continuava comprometida com ele [@mcnamara2002]. Lemos o resumo, e a passagem de crédito para arquitetura é da aula.

Repare em como os dois casos se parecem. A regra é sensata. O sinal depende de alguém que perde alguma coisa ao acendê-lo. Então o sinal atrasa, e o painel mostra "em correção".

### O que está certo em cada cadeira
Nádia conhece o sistema melhor do que qualquer comitê, e quatro ajustes honestos não são má-fé. Davi, que cobre a fila com horas extras, quer que alguém decida algo este mês. Iara criou a divisão de donas para proteger a cliente: uma equipe não deveria rever sozinha a promessa que ela mesma quebrou. Marta acompanha o número, e o número pede uma investigação de dois dias desde maio.

Iara tinha duas saídas à mão. Poderia tirar de Nádia o poder de classificar, com uma regra automática: três correções seguidas na mesma suposição abrem um ciclo. Poderia deixar tudo com a equipe, e aceitar que ela julgue o próprio desenho. A primeira pega o caso e confirma o medo. A segunda acaba com o medo e com a proteção.

Ela usou a primeira e mudou o que vem depois. Três correções seguidas abrem uma **investigação**, sem culpa e sem pedido de licença. E a carta do ciclo ganhou uma linha: *quem avisou escolhe o lugar que ocupa.* Nádia pode conduzir a primeira fatia, participar ou sair. A decisão sobre a promessa continua com quem responde por ela.

**O preço.** Nádia escolheu conduzir, e agora há alguém apegado ao desenho antigo no centro da revisão. Por isso Marta passou a escrever os critérios de parada, o que Nádia achou desconfortável. A regra das três também vai disparar por coisas pequenas, e cada disparo custa dois dias de alguém.

::: exercicio Quem perde ao acender a luz
Pense em um aviso que chega tarde na sua organização. Escreva quem o dá, o que essa pessoa perde no dia em que avisa e uma mudança na regra que diminua a perda sem deixá-la julgar sozinha.
:::
::: solucao
Exemplo: líderes de projeto demoram a declarar "vermelho". Perdem no mesmo dia a autonomia, porque o vermelho traz uma reunião semanal com três diretorias. Mudança: a primeira semana de vermelho traz ajuda escolhida por quem avisou, e a reunião só começa na segunda, com a pessoa na condução. Quem julga se o projeto voltou ao verde é outra área.

**Correção, de 0 a 5.** Nomeia uma perda concreta, com data (1). Explica o atraso por essa perda, sem falar em covardia ou descuido (1). A mudança reduz a perda de quem avisa (1). Mantém o julgamento final com outra pessoa (1). Diz como a regra nova poderia ser abusada (1).
:::

**Um degrau acima.** Quem é principal testa toda regra de alarme com uma pergunta: o que acontece, no mesmo dia, com a pessoa que o toca? Um diretor precisa ouvir o que ele próprio comemora. O do Alameda abriu o ano elogiando "as áreas que resolvem sem barulho" e, no ciclo do fornecedor, agradeceu ao comitê e esqueceu a equipe que seguiu os dez pedidos. Ele ensinou as duas metades da lição. Para desfazê-la, pode começar pela próxima reunião aberta, com o nome de quem avisou primeiro.

## A revisão trimestral cabe em meia hora e numa página
Os limiares cuidam do que se imaginou. Uma revisão marcada cuida do resto. O modelo abaixo é da aula, preenchido com dados inventados.

**Banco Alameda, abertura de contas. Revisão de março.** Presentes: Iara, Marta, Davi, Rosa (atendimento), Nádia.

| Suposição do desenho | Como sabemos | Vale? | Desde quando não olhávamos |
|---|---|---|---|
| O fornecedor manda a prova em todo pedido | 2 pedidos sem prova em 1.900 | Sim | 1 mês |
| Uma pessoa analisa 20 casos por dia | Média de 17, com fila às segundas | Em dúvida | 6 meses |
| A cliente abre a conta sozinha | Rosa: "metade liga para perguntar da foto" | **Não** | Nunca tínhamos olhado |
| O parceiro usa a mesma regra que nós | Ninguém soube responder | Não se sabe | Nunca |

- **Distância do aprovado:** quatro ajustes desde outubro; tempo total 9% maior.
- **Exceções abertas:** duas, nenhuma vencida.
- **Decisões:** corrigir o texto da foto (ajuste, Nádia, 15 de abril). Seguir cinco pedidos do parceiro (investigação, Marta, dois dias). Fica como está: o resto.
- **O que não olhamos hoje:** custo por conta aberta.
- **Próxima:** junho, ou antes se um limiar tocar.

A linha mais importante veio de Rosa, que atende o telefone. Nenhum painel tinha a informação. A última suposição mostra o valor de escrever "ninguém soube responder" em vez de pular a linha.

Quantas suposições listar? As que, se caíssem, mudariam uma promessa. Em um sistema como o do Alameda, costumam ser de cinco a dez. A lista completa teria centenas, e ninguém a leria.

## Fechar com o direito de reabrir
O direito enfrenta há séculos a pergunta desta aula. Uma decisão judicial precisa ser definitiva, senão ninguém descansa. E há situações que continuam no tempo, como uma pensão, em que os fatos mudam depois. O Código de Processo Civil brasileiro proíbe decidir de novo a mesma questão e abre uma exceção: em relação que continua no tempo, se mudou o estado **de fato ou de direito**, a parte pode pedir a revisão [@cpc2015, art. 505, I].

A porta tem duas chaves e uma tranca. As chaves são "mudou o fato" e "mudou a regra". A tranca é que "não gostei da decisão" e "agora sou eu que mando" não abrem. Uma arquitetura ganha com a mesma frase no fim de cada decisão grande: *esta decisão só reabre se um destes fatos mudar*. [aula:adrvivo] conta a história jurídica dessa ideia e ensina a escrever a frase.

## O limite também vence
O último campo da ficha pede validade para o próprio limite. Não é excesso de zelo.

O Cantareira já tinha limites escritos antes da crise. Curvas de aversão ao risco diziam quanto podia ser retirado conforme o volume, montadas com uma seca histórica como referência. No fim de 2013, lidas por um critério, elas ainda permitiam retirar até 36 m³/s. Com a chuva do verão seguinte muito abaixo de tudo o que se conhecia, a regra deixou de servir, e em 5 de março de 2014 os órgãos gestores passaram a fixar as retiradas caso a caso [@ana2015, p. 46].

O limite não estava mal calculado para o mundo em que nasceu. O mundo saiu da faixa em que ele valia. Por isso, ao lado do limite, escreva **de que faixa de situações ele veio**: "calibrado com semanas de 100 a 600 pedidos". Se a semana trouxer 1.500, o limite não está mais falando com você.

# quebre
## Um recomeço que custou três bilhões e precisou de outro
A rede de rádio que polícia, bombeiros e ambulâncias usam na Grã-Bretanha chama-se Airwave. Em 2015, o governo contratou uma rede nova, a ESN, para substituí-la, com dados móveis e custo menor. O escritório nacional de auditoria publicou relatórios sucessivos, e eles permitem ver quase todos os erros desta aula em sequência.

**O sinal chegou e não abriu a pergunta.** Em 2016, a auditoria avisou que os riscos estavam subestimados [@nao2019, p. 6]. Em 2017 o ministério percebeu que o plano não era viável. Uma revisão independente achou cinco causas, e duas delas são de desenho: os fornecedores usavam versões diferentes do padrão técnico, e não havia acordo sobre quem respondia pela integração [@nao2019, p. 7].

**O novo ciclo foi aberto com duas opções.** Em setembro de 2018 veio o "recomeço": entrega em etapas, contratos renegociados, prazo novo. O ministério considerou recomeçar ou cancelar, e **não avaliou outras alternativas**, porque exigiriam estender ainda mais a rede antiga [@nao2019, p. 8].

**A demora tinha preço por dia.** O próprio ministério estimava que a rede antiga custava 1,7 milhão de libras por dia, e a nova, pronta, custaria 0,7 [@nao2019, p. 8]. A diferença é de 1 milhão por dia, ou 365 milhões por ano de atraso. O custo previsto subiu 3,1 bilhões, ou 49%.

```svg alt="Três barras: 1,4 bilhão para manter a rede antiga, 1,2 para o resto do programa e 0,5 de reserva a mais" legenda="Quase metade do aumento pagou a espera, e não a construção. Previsão de 2019, do relatório da auditoria britânica."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">De onde vieram os 3,1 bilhões</text><text x="24" y="62" font-size="15" text-anchor="start" fill="#e6edf3">manter a rede antiga</text><rect x="24" y="70" width="294" height="22" rx="5" fill="#fb8b8b"/><text x="328" y="87" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">1,4</text><text x="24" y="114" font-size="15" text-anchor="start" fill="#e6edf3">resto do programa</text><rect x="24" y="122" width="252" height="22" rx="5" fill="#6aaeff"/><text x="286" y="139" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">1,2</text><text x="24" y="166" font-size="15" text-anchor="start" fill="#e6edf3">mais reserva</text><rect x="24" y="174" width="105" height="22" rx="5" fill="#c084fc"/><text x="139" y="191" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">0,5</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">bilhões de libras, 2015 a 2037</text></svg>
```

**O recomeço não alcançou a causa.** Em 2023, a auditoria escreveu que o recomeço de 2018, feito para resolver problemas de tecnologia e de contrato, não funcionou. O governo já tinha gastado cerca de 2 bilhões na rede nova [@nao2023, p. 10]. O fornecedor central saiu, com o ministério sem usar o programa que ele entregara [@nao2023, p. 6]. Desde 2016 a auditoria apontava um risco nesse fornecedor: ele tinha comprado a rede antiga [@nao2023, p. 5], e podia ganhar com o atraso da nova [@nao2019, p. 12].

**A promessa original enfraqueceu enquanto isso.** Boa parte de quem usaria a rede já tinha comprado dados móveis por fora. A auditoria recomendou completar a revisão de objetivos e suposições, e perguntar se a rede ainda era a coisa certa a fazer [@nao2023, p. 10-11].

Em março de 2026, o ministério informou que há contratos novos desde o fim de 2024, que a rede antiga foi estendida até dezembro de 2029 e que a voz completa fica pronta até março de 2028. A avaliação externa mais recente deu nota âmbar [@esmcp2026]. É a palavra de quem conduz o programa.

Três lições, na leitura da aula. O ciclo de 2018 mudou o **ritmo** da entrega e deixou quase intactas as **suposições** sobre quem integra e quem ganha com o quê. Recomeçar com duas opções é escolher a que sobrou. E um ciclo longo precisa reconferir a promessa, porque o mundo resolve por conta própria uma parte do problema. A história da dependência entre as peças dessa rede está em [aula:portfolio].

## O painel vermelho que não movia ninguém
Em janeiro de 2023, uma falha em um sistema antigo parou o espaço aéreo dos Estados Unidos. A agência de aviação fez, então, o que se recomenda: avaliou os seus 138 sistemas de controle de tráfego. O resultado foi duro. **51 eram insustentáveis**, 37% do total, e outros 54, potencialmente insustentáveis [@gao2024, resumo].

A avaliação deveria orientar os investimentos. O órgão de controle do Congresso foi conferir. Entre os sistemas mais críticos e em pior estado, 17 preocupavam mais. Nenhum tinha modernização prevista para antes de seis anos, alguns levariam de 10 a 13, e quatro não tinham investimento algum [@gao2024, resumo].

E o ciclo novo demorava a começar mesmo depois de aberto. Os investimentos examinados levaram em média **4 anos e 7 meses** para fixar a linha de base, ou seja, para dizer quanto custariam, quando terminariam e o que entregariam [@gao2024, resumo].

Foi o oposto do Cantareira. Havia medida, nota de A a E, cores e um relatório. Faltava a segunda metade do limiar: **nota A quer dizer o quê, até quando, feito por quem?** Um painel sem ação ligada a ele produz uma sensação perigosa, a de que o problema está sendo cuidado porque está sendo medido.

O departamento de transportes concordou com seis das sete recomendações e, em parte, com a outra. Este relatório é de setembro de 2024, e não verificamos o que mudou depois.

## Cantareira, antes: o déficit que parecia temporário
A parte anterior mostrou a regra de hoje. Vale ver o que a antecedeu, porque é o caso mais limpo de **reagir de menos**.

Três pesquisadores da Unesp e da USP analisaram os dados diários. As chuvas estavam abaixo da média desde meados de 2013. A média móvel de 30 dias mostra saída de água maior que a entrada, sem interrupção, de maio de 2013 a fevereiro de 2015, inclusive nos meses em que o sistema sempre enchia. Em janeiro de 2014 entravam 15,7 m³/s e saíam 34,3. A redução das retiradas começou em março, em ritmo que não bastou [@coutinho2015, p. 15].

O modelo deles traz a parte mais incômoda. Com a represa baixa, o solo em volta seca e absorve uma fatia maior da chuva. O sistema pode ficar preso no nível baixo, e **voltar exige muito mais do que teria sido preciso para não cair** [@coutinho2015, p. 4, 13]. Voltar não é o mesmo caminho de ida.

É um preprint, com um modelo simples de propósito, e os próprios autores dizem que a capacidade de sinais desse tipo *preverem* a virada ainda não está estabelecida [@coutinho2015, p. 14]. A lição para sistemas é por analogia, feita aqui. Uma equipe que perde duas pessoas por sobrecarga trabalha mais, e perde a terceira. O contorno que gera contorno, a fila que gera reclamação que gera fila: quando o efeito alimenta a causa, a hora de agir é antes de parecer necessário.

## Abrir o ciclo e parar no meio
Antonio Martini, Jan Bosch e Michel Chaudron estudaram sete unidades de cinco grandes empresas de software, para entender como a dívida de arquitetura se acumula. As pessoas descreveram um padrão quase cíclico. A dívida cresce com pouca vigilância até o dia em que acrescentar algo fica tão lento que a única saída é uma grande reforma, ou refazer a plataforma. Eles chamam esse dia de **ponto de crise** [@martini2015, p. 246].

Um caso acompanhado de perto conta o resto. Um componente central, com três anos de uso, concentrava os defeitos. Decidiu-se refazê-lo, em uns seis meses, em uma cópia paralela. No meio do caminho chegaram pedidos novos. Uma parte dos programas passou para a cópia nova; a outra ficou com a antiga, porque a passagem perdia prioridade toda vez. No fim, a empresa mantinha **os dois** [@martini2015, p. 247-248].

O ciclo pela metade criou uma dívida que não existia. Foi o que as pessoas entrevistadas disseram em geral: a reforma incompleta não reduz a dívida pela metade, ela acrescenta outra [@martini2015, p. 245].

A recomendação do estudo é a reforma **parcial e frequente**: eliminar tudo é impossível, porque parte da dívida entra sem parar, e não tirar nada antecipa a crise [@martini2015, p. 247]. Os gráficos do artigo são qualitativos, desenhados com quem foi entrevistado, sem medida exata. Combina com a conta desta aula: a curva é rasa perto do ótimo, e traiçoeira longe dele.

Para o Alameda sai uma regra curta: **não abra um ciclo sem escrever quem desliga o caminho antigo, e quando.**

## A revisão que terminou em "continue"
O estuário do Tâmisa tem um plano contra enchentes que vai até o fim do século e se revê de cinco em cinco anos. [aula:adrvivo] conta como ele foi feito. Em agosto de 2026 saiu a revisão dos quinze anos, e ela mostra um resultado que quase nunca vira notícia [@te2100rev].

O nível do mar no estuário vinha subindo 3,65 mm por ano, no período de 1990 a 2018, abaixo do que o plano supunha. Na nova medida, de 1993 a 2024, são **4,10 mm por ano**, e isso agora coincide com a projeção usada. As defesas fixas em condição adequada caíram de 97,5% para 96,4%. A conclusão foi manter as intervenções planejadas, com verificação mais frequente em alguns pontos.

O leitor apressado diria que nada aconteceu. Aconteceram três coisas. Uma suposição foi conferida e **confirmada**, o que vale tanto quanto derrubá-la. Um sinal secundário ganhou destaque: a previsão das marés erra entre 30 e 40 centímetros, e a meta para 2030 é 20; sem isso, os prazos de reforço das defesas não se sustentam. E a revisão disse o que **não** olhou: concentrou-se nos indicadores mais críticos e deixou os outros para a revisão completa seguinte.

Uma revisão que termina em "continue" precisa deixar o mesmo rastro que uma que termina em "mude". Senão, no próximo susto, ninguém saberá que aquilo já foi olhado.

## Mudar também machuca, e o relógio recomeça
Se errar para o lado de cedo é melhor, por que não recomeçar sempre? Porque cada recomeço tem um custo que não entra na planilha.

Terry Amburgey, Dawn Kelly e William Barnett acompanharam 1.011 jornais finlandeses ao longo de 193 anos. Uma mudança organizacional fazia subir de imediato o risco de a organização fechar, e esse efeito diminuía com o tempo. Fazia subir também a chance de **outra mudança do mesmo tipo**, logo em seguida [@amburgey1993]. Jornais não são bancos, e fechar não é o único dano possível. O achado explica uma sensação conhecida: quem acabou de reorganizar está mais frágil, e com mais vontade de reorganizar de novo.

Daí uma cautela da aula. Depois de um ciclo, combine um período em que só dispara o que passa do ponto sem volta. E desconfie do segundo ciclo aberto em seguida pelo mesmo motivo. Ele costuma dizer que o primeiro não alcançou a causa.

## Os sinais que o desenho dá antes do painel
O número da operação é o último a mudar. Antes dele há sinais que se podem ler.

**A conversa de quem revisa.** Ruiyin Li, Peng Liang e Paris Avgeriou leram comentários de revisão de código em quatro projetos abertos. De 21.583 comentários com as palavras procuradas, 606 falavam de violação da arquitetura. As expressões mais comuns eram "inconsistente" e "viola", e em 90% dos casos a resposta foi refazer ou remover o código [@li2023, p. 1]. Quando a palavra aparece muito sobre a **mesma regra**, o recado pode ser sobre a regra.

**Os arquivos que mudam sempre juntos.** Uma tese de 2024 da Universidade Federal do Ceará, de Armando Sousa, combina o histórico de mudanças com outras medidas para achar dívida de arquitetura e separar os arquivos que geram esforço repetido e crescente [@sousa2024, resumo].

**As exceções que se renovam.** A aula anterior mostrou a conta. Cinco pedidos iguais apontam para uma suposição que caiu.

**A planilha paralela.** Quando uma área cria a sua, o desenho deixou de responder a alguma pergunta. Vá ler as colunas dela antes de proibi-la.

## Quem perde quando se decide mal
**Quem espera.** Nos dois lados do erro, a conta chega primeiro a quem está fora da sala: a cliente sem conta, a bombeira com o rádio velho, a família que depende da torneira.

**Quem segura.** Davi absorveu cinco semanas. O ajuste mais comum de todos é o invisível, feito com hora extra, e ele esconde o sinal. Pergunte sempre quantas horas a mais o número custou.

**Quem avisou.** O fornecedor mandou o e-mail. Alguém no banco talvez tenha lido e não soube a quem levar. Um limiar sem caminho para a notícia informal só escuta o que foi previsto.

**Quem chega depois.** Um ciclo aberto por vaidade, para deixar marca, consome a verba da pessoa que terá um motivo de verdade no ano seguinte.

## Quando não chamar isto de fase nenhuma
Não abra uma revisão de arquitetura para o que se desfaz no mesmo dia, para a manutenção que já tem processo ou para o que é só operação, como escala de plantão. Não crie limiar para uma suposição da qual ninguém depende. E não escreva um limite sem ação só para preencher a folha. É melhor três limiares que alguém obedece do que trinta que enfeitam.

# agora
## Para segunda-feira: três suposições e um telefone
1. **Escolha um sistema seu que está no ar.** Um.
2. **Escreva três suposições que, se caíssem, quebrariam a promessa.** Comece as frases com "Isto só funciona enquanto...".
3. **Ao lado de cada uma, escreva como você ficaria sabendo da queda.** Se a resposta for "pela reclamação", você achou o primeiro limiar a criar.
4. **Para a mais frágil, preencha os oito campos da ficha.** Gaste a maior parte do tempo na primeira ação e em quem abre.
5. **Separe o ponto sem volta do ponto de partida.** Pergunte a quem executaria quanto tempo leva.
6. **Ligue para quem atende.** Uma pergunta: "o que as pessoas pedem que o sistema não faz?". Escreva a resposta sem corrigir.

Deixe a folha onde a equipe a veja e marque a data da primeira revisão. Leva menos de uma hora.

## A conversa em que se decide o tamanho
O diálogo é fictício e se passa na quinta semana.

- **Caio:** Vinte por cento quase. Vamos refazer a abertura inteira. Ela já está velha.
- **Iara:** Qual suposição caiu?
- **Caio:** Todas. Olha o número.
- **Nádia:** Segui dez pedidos. Nos dez, falta a prova do fornecedor. O resto andou.
- **Iara:** Então caiu uma. Quem se apoiava nela?
- **Nádia:** A aprovação automática e o prazo. A tela, não. O cadastro, não.
- **Caio:** Mas já que vamos mexer...
- **Iara:** Escreve a sua lista. Ela é boa, e não é deste ciclo.
- **Davi:** E a minha equipe, até lá?
- **Iara:** Reforço de seis semanas. Isso é defesa, e não conserto. Na sexta semana, com ou sem solução, a gente se senta.
- **Marta:** Quem desliga o caminho antigo?
- **Nádia:** Eu. No dia em que 95% passarem pelo novo.

A frase "já que vamos mexer" é a mais cara da engenharia. Iara não brigou com ela. Deu à ideia de Caio um lugar que não era aquele.

## Exercícios
::: exercicio 1. Ajuste, investigação ou ciclo
Classifique e justifique em uma frase. (a) O certificado de segurança do site vence e é renovado. (b) O banco parceiro avisa que vai mandar os arquivos à meia-noite, e não às 18h; o fechamento do dia roda às 20h. (c) A equipe de análise pede uma coluna nova na tela dela.
:::

::: solucao
(a) Ajuste, e de rotina: nenhuma suposição nem promessa muda. (b) Ciclo pequeno, ou investigação de um dia para confirmar: a suposição "o arquivo chega antes do fechamento" caiu. Mudou a ordem, e as peças são as mesmas. (c) Depende da pergunta que a coluna responde. Se é conforto, ajuste. Se ela precisa da coluna porque a regra automática deixou de acertar, a coluna é um sintoma. Pergunte "o que você faz hoje sem ela?".
:::

::: exercicio 2. Três regras de alarme
Um serviço passa do limite em 10% das semanas boas e em 80% das ruins. (a) Calcule o tempo médio entre alarmes falsos e a demora para as regras de uma, duas e três semanas. (b) Cada alarme falso custa 20 mil, e cada semana de demora, 50 mil. Um defeito real aparece, em média, uma vez a cada 100 semanas. Qual regra custa menos por período de 100 semanas?
:::

::: solucao
(a) Falsos: $1/0{,}1 = 10$; $1{,}1/0{,}01 = 110$; $1{,}11/0{,}001 = 1.110$ semanas. Demora: $1/0{,}8 = 1{,}25$; $1{,}8/0{,}64 \approx 2{,}81$; $2{,}44/0{,}512 \approx 4{,}77$ semanas.

(b) Em 100 semanas, contando os alarmes falsos em todas elas, como aproximação:

- Uma semana: $10 \times 20 + 1{,}25 \times 50 = 200 + 62{,}5 = 262{,}5$ mil.
- Duas: $0{,}91 \times 20 + 2{,}81 \times 50 \approx 18{,}2 + 140{,}6 = 158{,}8$ mil.
- Três: $0{,}09 \times 20 + 4{,}77 \times 50 \approx 1{,}8 + 238{,}3 = 240{,}1$ mil.

Duas semanas vencem. Se cada semana de demora custasse 200 mil, a de uma semana venceria: $200 + 250 = 450$ contra $18 + 563 = 581$. A regra boa muda com o preço da espera.
:::

::: exercicio 3. O acumulado
Uma tela aprovada com 2 segundos passou por mudanças de +4%, +2%, −3%, +5%, +4% e +3%. (a) Qual o tempo agora? (b) O limite combinado é 15% acima do aprovado. Passou? (c) Alguém propõe tratar o valor atual como o novo "aprovado". Em que condição você aceita?
:::

::: solucao
(a) $1{,}04 \times 1{,}02 \times 0{,}97 \times 1{,}05 \times 1{,}04 \times 1{,}03 \approx 1{,}157$, ou 2,31 segundos. (b) Passou, por pouco: 15,7%. (c) Se quem aprovou o primeiro valor aprovar o novo, sabendo que são 15,7%, com a promessa à cliente reconferida e o motivo escrito. Mudar a referência é legítimo. Mudá-la em silêncio apaga a única coluna que mostrava a deriva.
:::

::: exercicio 4. Onde a curva entorta
O custo de conviver com um desenho cresce como $b\,t^2$ por semana, e um ciclo custa $K$. (a) Mostre que o custo médio semanal é $C(t) = K/t + b\,t^2/3$. (b) Ache o ótimo. (c) Mostre que reabrir em $m$ vezes o ótimo multiplica o custo por $\frac{2}{3m} + \frac{m^2}{3}$, e calcule para $m = 1/2$ e $m = 2$.
:::

::: solucao
(a) Em um ciclo de duração $t$, gasta-se $K$ mais $\int_0^t b\,u^2\,du = b\,t^3/3$. Dividindo por $t$, sai a fórmula.

(b) $C'(t) = -K/t^2 + 2bt/3 = 0$ dá $t^{*3} = 3K/(2b)$. Como $C'' > 0$ para $t > 0$, é mínimo.

(c) No ótimo, $K = 2b\,t^{*3}/3$. Então $C(t^*) = \frac{2b t^{*2}}{3} + \frac{b t^{*2}}{3} = b\,t^{*2}$. Em $m\,t^*$: $C = \frac{2b t^{*2}}{3m} + \frac{b m^2 t^{*2}}{3}$. A razão é $\frac{2}{3m} + \frac{m^2}{3}$. Para $m = 1/2$: $1{,}333 + 0{,}083 \approx 1{,}42$. Para $m = 2$: $0{,}333 + 1{,}333 \approx 1{,}67$. O erro para o lado de tarde custa mais, e a diferença cresce com $m$, porque o segundo termo é quadrático.
:::

::: exercicio 5. O painel com três cores
A sua organização tem 30 indicadores verdes, amarelos e vermelhos. Escreva o procedimento, em até seis linhas, para descobrir em uma semana quais deles são limiares de verdade.
:::

::: solucao
Para cada indicador, três perguntas a quem o mantém. (1) Qual foi a última vez que ele ficou vermelho? (2) O que foi feito, por quem, em quantos dias? (3) Que suposição ele vigia? Os que respondem às três são limiares. Os que nunca ficaram vermelhos têm limite frouxo ou medem o que não falha. Os que ficaram vermelhos sem que nada fosse feito são o caso do controle de tráfego aéreo: ligue uma ação a eles, ou apague-os. Conte quantos sobraram. Um número entre três e oito não deveria assustar ninguém.
:::

## Uma questão de qualificação: o ciclo que ninguém pediu
::: exercicio 6. A Cooperativa Serra Alta
A cooperativa de crédito Serra Alta, fictícia, tem 60 mil associados. Há dois anos aprovou um desenho para empréstimos: resposta em quatro horas, decisão por regra automática e revisão humana de até 15% dos casos. Você recebe cinco dados.

1. A revisão humana está em 14%, 15%, 14%, 16%, 15% e 16% nas últimas seis semanas.
2. O limiar combinado é "três semanas seguidas acima de 17%". Foi mudado há oito meses; antes era 15%. O motivo registrado é "ajuste operacional".
3. O tempo de resposta médio é de 3 horas e 10 minutos. Para associados rurais, 12% do total, é de 9 horas.
4. Nove ajustes na regra desde a aprovação. Ninguém comparou o conjunto com o desenho original.
5. A diretora quer abrir um ciclo completo, com um sistema novo que ela viu em um evento. A verba existe só neste ano.

O que você recomenda, com que tamanho, e o que diz à diretora? Há mais de uma resposta defensável.
:::

::: solucao
**Uma resposta defensável.** Nenhum alarme tocou, e há motivo para agir. O limiar foi afrouxado sem causa registrada: pelo antigo, haveria cruzamentos isolados de 16%, colados no limite. A média de 3 horas esconde um grupo com 9, que é promessa quebrada para cerca de 7 mil pessoas. Nove ajustes sem comparação são deriva possível.

Recomendo uma investigação de duas semanas com três tarefas: seguir dez pedidos rurais do começo ao fim; comparar a regra atual com a aprovada; perguntar a quem mudou o limiar o que estava acontecendo. Enquanto isso, defesa: uma fila separada para os pedidos rurais, com pessoa dedicada.

O provável é um ciclo pequeno, na parte da decisão que supunha algo que a área rural não tem, como comprovante digital. À diretora: "A verba deste ano compra a investigação e o ciclo da área rural, e ainda sobra. O sistema novo pode ser a resposta. Hoje ninguém sabe dizer qual pergunta ele responderia. Em duas semanas eu trago a pergunta."

**Outra resposta defensável** abre já o ciclo da área rural, sem investigar, porque 9 horas contra 4 é evidência bastante e cada semana custa a quem espera. Fica forte se disser qual suposição acredita ter caído e como descobrirá, em poucos dias, se errou.

**Critérios de correção.** Peso alto: ver o grupo escondido na média; notar o limiar mudado sem causa; não confundir "nenhum alarme" com "nada a fazer"; dimensionar pela suposição. Peso médio: propor defesa imediata; tratar a verba com data como pressão, e não como argumento; dar à diretora um caminho em vez de um "não". Perde pontos quem recomenda o sistema novo por causa da verba, quem recomenda esperar o alarme e quem trata os associados rurais como nota de rodapé.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Equipes com limiares escritos antes reagem mais cedo, sem reagir mais vezes à toa?

**Desenho.** Um exercício de simulação com 20 equipes de três pessoas. Todas recebem 30 semanas de números de um serviço fictício, uma por vez, e decidem se abrem revisão. Metade escreve antes a ficha de oito campos; a outra metade recebe a mesma informação sem a ficha. Em metade das séries há um defeito em semana sorteada; na outra, nenhum.

**Medida.** Semanas entre o defeito e a revisão; revisões abertas sem defeito; e quantas equipes com ficha a mudaram no meio do caminho.

**Ameaças à validade.** Ninguém sofre com o erro em uma simulação: pague pelo acerto, ou use casos com pessoas descritas. Quem escreve a ficha pensa mais tempo no problema: dê ao outro grupo uma tarefa de mesma duração. Estudantes não são equipes com história: repita com cinco equipes reais e relate em separado.

**O que já seria uma contribuição.** Mostrar o tamanho dos dois erros na mesma medida. Quase todo relato de caso conta só o atraso.

# lembrar
## O que está firme, o que foi medido e o que é escolha
**É conta.** O sossego e a demora de cada regra de alarme; o crescimento de mudanças pequenas em sequência; a curva rasa em volta do ponto ótimo e íngreme longe dele, quando o custo acelera. Os números que entram podem estar errados; as formas, não.

**Foi medido, com limites.** Em laboratório, pessoas reagem demais a sinal ruidoso em ambiente estável e de menos a sinal claro em ambiente instável, e a prática corrige pouco. Em sete unidades de cinco empresas, a reforma de arquitetura vinha depois da crise. Em quase dois séculos de jornais finlandeses, mudar elevou o risco de fechar por algum tempo.

**Está documentado por auditoria.** Um recomeço que não alcançou a causa, na Grã-Bretanha. Uma avaliação sem ação ligada a ela, nos Estados Unidos. Uma regra de faixas aplicada na fronteira, em São Paulo.

**É juízo desta aula.** Usar a suposição como régua entre ajuste e ciclo, os oito campos da ficha e os cinco passos do tamanho.

## Reagir ao sinal ou marcar no calendário?
Há bons argumentos dos dois lados.

**O sinal** gasta esforço só quando algo muda. É a posição da primeira passada: rever quando o limiar toca. O defeito é conhecido. Um limiar só vê o que alguém imaginou. A suposição de que a cliente abre a conta sozinha não tinha limiar nenhum.

**O calendário** olha mesmo sem motivo, e por isso acha o que ninguém imaginou. Brown e Eisenhardt viram as empresas bem-sucedidas mudarem em ritmo marcado, e não só por reação [@brown1997]. O defeito também é conhecido: a revisão sem assunto vira reunião de costume.

O plano do Tâmisa usa os dois. Tem indicadores e tem data. A sugestão da aula é a mesma, com pesos diferentes: limiares para as poucas suposições que quebram promessas, e meia hora por trimestre para o que ficou fora deles. Se em quatro trimestres a meia hora não achar nada, espace-a.

## A arquitetura deveria dispensar os ciclos?
Uma corrente forte da engenharia de software responde que sim: com entregas pequenas e verificação contínua, a arquitetura evolui sem episódios. Em boa parte dos casos ela tem razão, e a conta da curva rasa a favorece, porque muitas correções pequenas mantêm o sistema perto do ótimo.

O limite está nas suposições que cruzam fronteiras. Um contrato, uma lei, um fornecedor, uma promessa pública: nenhum deles muda aos poucos por decisão da equipe. Ali o episódio continua existindo, queira-se ou não. O que se pode escolher é o tamanho dele.

## Perguntas em aberto, e como atacar cada uma
**Quanto tempo as organizações levam entre o sinal e a reação?** Método: em relatórios de auditoria pública, datar o primeiro aviso escrito e a primeira decisão. Dado: abundante e gratuito, em vários países. Ameaça: só vira relatório o que deu errado, e o intervalo típico será menor que o encontrado.

**O custo de adiar acelera mesmo?** Os estudos de dívida descrevem a aceleração com base em entrevistas. Método: horas de contorno por mês em uma dezena de sistemas, por dois anos. Ameaça: quem registra horas de contorno já está atento, e isso muda o resultado.

**Previsão melhora o limiar, ou o enfeita?** No caso das secas urbanas, a proposta junta medição e previsão [@araujo2018]. Em sistemas, não encontramos comparação publicada entre limiares sobre o valor de hoje e sobre o valor previsto. Método: aplicar os dois a séries antigas com defeitos conhecidos. Ameaça: escolher as séries depois de ver o resultado.

## O que faria esta aula mudar de conselho
Se um experimento mostrasse que equipes sem limiar escrito reagem tão cedo quanto as outras, a ficha seria papel a mais. Se os dados mostrassem que o custo de adiar cresce em linha reta na maioria dos sistemas, a recomendação de errar para o lado de cedo perderia a base. E se casos bem documentados mostrassem recomeços completos vencendo ciclos pequenos com frequência, a regra do tamanho mínimo teria de ser revista.

## Para levar
- Ajuste mantém as suposições de pé. Novo ciclo revê uma que caiu, com o tamanho do que dependia dela.
- Compare com o que foi aprovado, e não com ontem.
- Um limiar sem ação, dono e data é um enfeite colorido.
- O limite é um preço. Pergunte o que custa olhar à toa e o que custa esperar.
- Separe o ponto sem volta do ponto de partida; a distância é o tempo da reação.
- Reforço é defesa. Dê a ele uma data para acabar.
- Antes de abrir o novo, escreva quem desliga o velho.
