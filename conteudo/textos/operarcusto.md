# ideia
## Três relógios que quase ninguém separa
Quem pergunta "de quanto em quanto tempo olhamos o custo?" costuma ter em mente um relógio. Existem três, e eles andam em velocidades diferentes.

O primeiro é o **relógio da coisa**: com que rapidez o gasto sai do lugar. Uma máquina esquecida nasce em um minuto. Um contrato fora de preço demora um ano. O segundo é o **relógio do dado**: quanto tempo o gasto leva para aparecer em algum lugar onde alguém o veja. O terceiro é o **relógio da resposta**: quanto tempo passa entre ver e agir.

O prejuízo de um desvio soma os três. A equipe que passa a conferir de hora em hora mexe no intervalo de conferência. Se o dado chega uma vez por dia e a resposta demora cinco, ela mexeu na parte que menos pesava.

::: definicao Rotina de custo, nesta aula
Um arranjo com seis peças escritas: um **sinal** que se mede, um **ritmo** de leitura, um **limite** que separa normal de estranho, um **dono** que responde, uma **ação** combinada antes e uma **saída** para o caso que a regra não previu. Sem uma das peças, existe um painel, um alerta ou uma reunião, e não uma rotina.
:::

A definição é da aula. Ela serve para diagnosticar. Pegue qualquer controle de custo da sua empresa e procure as seis peças. A que falta explica quase sempre por que ele não funciona: painel sem dono, alerta sem ação, reunião sem limite, regra sem saída.

Esta aula trata do que acontece **depois** que o recurso existe. A regra que age antes de ele nascer está em [aula:custocodigo]. O papel da rotina dentro da prática inteira, e a conta de quanto do ganho se perde sem ela, estão em [aula:finops]. A escolha de qual prática montar primeiro está em [aula:crawl]. Aqui a pergunta é mais estreita: montada a rotina, em que ritmo ela roda, o que a máquina decide sozinha e o que fica para as pessoas?

## Duas tradições, dois modos de olhar o mesmo número
A primeira tradição vem da contabilidade gerencial. Nos anos 1990, Robert Simons separou dois modos de usar um sistema de medida. No **uso diagnóstico**, a gestão compara o número com um padrão e só presta atenção quando há desvio. No **uso interativo**, a gestão se envolve de modo frequente e pessoal, discute o número cara a cara e o usa para tratar do que ninguém sabe ainda. O resumo é de uma revisão de 59 artigos que retomam essas ideias [@bisbe2019, p. 13-14].

Repare no ponto que a revisão destaca. Diagnóstico e interativo não são tipos de painel. Qualquer sistema de medida pode ser usado de um jeito ou do outro, conforme a atenção que recebe [@bisbe2019, p. 14]. O mesmo gráfico de custo por serviço pode ficar calado até passar de um limite, ou pode ser a primeira tela de uma conversa semanal.

A parte curta desta aula aplicou essa divisão sem dizer o nome. O programa diário da Trigal é uso diagnóstico. Os vinte minutos de terça são uso interativo. A teoria acrescenta um aviso: **a atenção das pessoas é o recurso escasso**, e o uso diagnóstico existe para poupá-la.

A segunda tradição vem da engenharia de manutenção. Uma peça pode falhar em silêncio, e só uma inspeção revela a falha. Inspecionar custa. Demorar para descobrir também. Qual é o melhor intervalo? Barlow, Hunter e Proschan trataram dessa pergunta em 1963, em um artigo sobre procedimentos ótimos de verificação [@barlow1963]. Lemos a ficha dele, e não o texto, e por isso a conta desta aula é derivada aqui, do zero.

A pergunta continua viva e rende trabalho no Brasil. Uma dissertação da UTFPR estudou os geradores de uma companhia de energia do Paraná, que paravam a cada três ou quatro meses para medir o desgaste de uma peça, em um plano baseado na experiência da equipe. O trabalho propôs calcular o intervalo por simulação do desgaste e do risco [@salles2020].

As duas tradições discordam sobre o que é um bom ritmo:

| | Contabilidade gerencial | Engenharia de manutenção |
|---|---|---|
| o que se controla | pessoas que decidem | peças que falham |
| para que serve olhar | aprender e alinhar | descobrir a tempo |
| ritmo bom é o que | mantém a conversa certa | minimiza a soma dos custos |
| o que ela não vê | o preço de cada conferência | que a pessoa observada reage |

A última linha decide quando usar cada uma. Uma válvula não muda de comportamento por saber que será inspecionada na terça. Uma equipe muda. Para recurso esquecido, o modelo da válvula serve bem. Para orçamento, meta e contrato, ele engana, e a parte "Quebre de propósito" mostra com dados o quanto.

## Uma terceira leitura: toda rotina guarda uma trégua
A sociologia das organizações acrescenta algo que as duas tradições deixam de fora. Uma rotina também é um acordo entre pessoas que querem coisas diferentes. Finanças quer previsibilidade, engenharia quer espaço, produto quer velocidade. A rotina não resolve a divergência. Ela a suspende, enquanto todos seguirem o combinado. A palavra usada pela pesquisa é **trégua**: um acordo implícito e temporário [@broman2020, p. 19].

Uma tese de doutorado da PUC-Rio investigou como essas tréguas se refazem quando a rotina de orçamento muda. Foram 22 entrevistas com profissionais de empresas e setores variados, e os relatos eram, em sua maior parte, sobre conflito por corte de recursos [@broman2020, p. 5]. A autora encontrou três modos de refazer o acordo: submeter-se à autoridade, assimilar com prudência ou participar da construção [@broman2020, p. 7]. Ela propõe, como hipótese para testar, que o terceiro modo ensina cada lado a conhecer os limites do outro, e que isso torna as negociações seguintes mais rápidas [@broman2020, p. 165-166].

O ganho prático é um diagnóstico novo. Quando alguém resiste a uma mudança pequena, como trocar o dia da reunião ou baixar um limite, a reação parece desproporcional. Pergunte que trégua aquela peça guardava. Talvez o limite de 10.000 fosse o número com que dois diretores pararam de brigar. Mudar o número é reabrir a conversa, e ela precisa de tempo na agenda.

## Um país inteiro com uma rotina de custo escrita em lei
Se você procura um exemplo completo das seis peças, ele tem 25 anos e está na Lei de Responsabilidade Fiscal. A Lei Complementar 101, de 2000, vale para a União, os estados e os municípios. Lemos o texto atualizado no portal da Câmara em 28/12/2026 [@lrf2000].

**O ritmo.** O gasto com pessoal é verificado ao fim de cada quadrimestre, segundo o artigo 22. A receita é conferida ao fim de cada bimestre, segundo o artigo 9º. São dois ritmos, porque as duas coisas mudam em velocidades diferentes.

**Os limites, em degraus.** A 90% do teto de pessoal, o Tribunal de Contas emite um alerta (artigo 59). A 95%, a lei proíbe aumentar salário, criar cargo e contratar, com exceções escritas (artigo 22). Acima de 100%, o excesso precisa sair em dois quadrimestres, com pelo menos um terço no primeiro (artigo 23).

**A ação combinada antes.** Se a receita do bimestre indicar que a meta do ano pode falhar, os Poderes têm trinta dias para limitar novos empenhos, isto é, novos compromissos de gasto (artigo 9º).

**A saída.** Obrigações constitucionais e legais não entram nesse corte. Em calamidade pública reconhecida pelo Legislativo, prazos ficam suspensos (artigo 65).

```svg alt="Quatro faixas empilhadas, da mais curta embaixo à mais larga em cima: até 90% do teto segue normal, em 90% aviso, em 95% nada novo com exceções escritas, em 100% plano com prazo" legenda="Suba de baixo para cima. A reação cresce junto com o gasto, e a primeira faixa de reação só avisa. Resumo da aula sobre os artigos 22, 23 e 59 da lei."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="14" y="232" width="182" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="26" y="255" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">até 90%: segue</text><text x="26" y="275" font-size="15" text-anchor="start" fill="#e6edf3">sem ação</text><rect x="14" y="168" width="236" height="54" rx="9" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="26" y="191" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">90%: aviso</text><text x="26" y="211" font-size="15" text-anchor="start" fill="#e6edf3">ganha tempo</text><rect x="14" y="104" width="300" height="54" rx="9" fill="#17202c" stroke="#f59e6b" stroke-width="3"/><text x="26" y="127" font-size="16" text-anchor="start" fill="#f59e6b" font-weight="700">95%: nada novo</text><text x="26" y="147" font-size="15" text-anchor="start" fill="#e6edf3">exceções escritas</text><rect x="14" y="40" width="360" height="54" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="26" y="63" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">100%: plano com prazo</text><text x="26" y="83" font-size="15" text-anchor="start" fill="#e6edf3">volta parcelada</text><path d="M388 280V124" stroke="#a9b7c6" stroke-width="2.5"/><path d="M382 130L388 116L394 130z" fill="#a9b7c6"/></svg>
```

Três escolhas de desenho merecem cópia. A reação cresce por degraus, em vez de ir do silêncio ao bloqueio. O primeiro degrau não proíbe nada: ele compra tempo. E a exceção foi escrita antes da emergência, por quem não estava sob pressão.

Traduza para a nuvem. A 90% do orçamento do mês, o dono recebe um aviso. A 95%, ninguém cria recurso novo sem conversar, e a reposição do que já existe continua. Acima de 100%, há um plano com prazo, e a volta ao limite é parcelada. A folha de pagamento está fora do corte desde o primeiro dia.

O que aconteceu com essa rotina na vida real é menos bonito. O alarme foi recalibrado por quem ele deveria acordar. Volto a isso na parte "Quebre de propósito".

## Conferir mais do que o dado muda é teatro
Existe um piso para o ritmo que não depende de opinião. Entre duas atualizações do dado, uma nova leitura traz o mesmo número. Ela custa atenção e não traz informação nenhuma.

Os três maiores fornecedores publicam esse piso. As páginas foram lidas em 28/12/2026, e a regra pode mudar.

| Fornecedor | O que a documentação diz sobre o tempo | O que acontece no limite |
|---|---|---|
| AWS | o dado de faturamento que alimenta os orçamentos é atualizado ao menos uma vez por dia [@awsboas] | avisa; a ação automática existe e precisa ser configurada [@awsacoes] |
| Azure | o custo costuma aparecer entre 8 e 24 horas depois, e o orçamento é avaliado a cada 24 horas [@azureorc] | avisa; os recursos não são afetados e o consumo não para [@azureorc] |
| Google Cloud | há atraso entre gastar e receber o aviso do orçamento [@gcpfat] | avisa; desligar a cobrança do projeto é um roteiro à parte, e derruba tudo [@gcpfat] |

Duas consequências. Um painel de custo com atualização "em tempo real" mostra uma estimativa, e não a fatura. E o alerta de orçamento é lento para acidentes: um programa em laço pode gastar um dia inteiro antes de o número se mover. Para acidentes, o sinal precisa ser outro, mais rápido e menos exato, como a **quantidade** de máquinas ligadas ou de chamadas por minuto. Uso aparece em minutos. Dinheiro aparece no dia seguinte.

## Vizinhos com quem a rotina se confunde
**Previsão e anomalia.** Dizer o que é estranho, dado o passado e a estação do ano, é assunto de [aula:preverc]. Aqui, o limite já existe, e a pergunta é o que fazer com ele.

**Reunião.** Uma rotina pode não ter reunião nenhuma. Quando tem, vale o que está em [aula:reuniao]: pergunta, preparo e saída.

**Auditoria.** Auditoria verifica se a regra foi cumprida, por alguém de fora. Rotina é o que a equipe faz por conta própria. As duas se encontram na conferência por amostra, que aparece adiante.

**Alçada.** Quem pode aceitar passar do limite, e por quanto tempo, é tema de [aula:alcada]. A rotina precisa saber a resposta, e não inventá-la na hora.

# imagine
## O que a padaria acerta
A padaria acerta no essencial: três coisas, três ritmos, e o ritmo segue a velocidade e o preço de descobrir tarde. Ela acerta também em algo menos visível. O caixa é fechado por quem trabalhou nele, no fim do turno, com o dia ainda na memória. Uma diferença de 50 encontrada às oito da noite tem explicação. A mesma diferença, achada no fim do mês, vira mistério. **Descobrir cedo barateia também a investigação**, e isso não aparece na conta da parte curta, que supôs o mesmo custo de revisão em qualquer ritmo.

## O que ela esconde
**O caixa não reage.** O dinheiro na gaveta não fica mais comportado na véspera da contagem. Pessoas ficam. Se o estoque é conferido toda segunda, a prateleira está impecável na segunda. Quem compra na quinta vê outra loja.

**A dona está presente.** Ela vê a farinha acabando sem precisar de relatório. Na nuvem, ninguém tropeça em uma máquina esquecida. Toda percepção depende de alguém ter montado um sinal.

**Contar não estraga o pão.** Na padaria, o pior de uma conferência errada é uma nova contagem. Na nuvem, a conferência pode vir ligada a uma ação, e desligar o forno errado custa a fornada inteira.

**O aluguel tem data.** Ele vence, e alguém liga cobrando. Muitos custos de nuvem se renovam em silêncio. A ausência de cobrança parece ausência de decisão.

## Uma segunda imagem: a ronda do vigia
Um vigia que passa em cada porta às horas certas protege contra a porta aberta por descuido. Contra quem observa a ronda, protege pouco: a pessoa espera o vigia passar. Se ele sorteia parte do trajeto, o descuido continua sendo encontrado, e a espera deixa de funcionar.

Guarde as duas imagens. A padaria ensina o ritmo para coisas. A ronda ensina o ritmo para pessoas.

# preveja
## A resposta certa tinha uma vizinhança larga
Toda semana ganhou, com 381. Quanto a Trigal perderia se tivesse escolhido cinco dias, ou dez? Faça a conta com a mesma folha: o trabalho é $40 \times 30/T$ e a perda é $2 \times 30 \times T/2$, onde $T$ é o intervalo em dias.

| Intervalo em dias | Trabalho | Perda | Total por mês |
|---|---|---|---|
| 1 | 1.200 | 30 | 1.230 |
| 4 | 300 | 120 | 420 |
| 7 | 171 | 210 | 381 |
| 10 | 120 | 300 | 420 |
| 15 | 80 | 450 | 530 |
| 30 | 40 | 900 | 940 |

Entre quatro e dez dias, o total muda pouco: 420, 381, 420. O fundo da curva é plano. Fora dessa faixa, ele sobe depressa. A lição prática é boa notícia: **não discuta terça contra quinta, nem sete dias contra oito.** Discuta a ordem de grandeza, e depois escolha o dia em que as pessoas certas podem ir. A prova de por que o fundo é plano está em "Linha a linha".

```svg alt="Curva do custo total contra o intervalo entre conferências. Cai de 1.230 em um dia, fica perto de 400 entre quatro e dez dias e sobe até 940 em trinta" legenda="Siga a linha cheia. A faixa verde marca de quatro a dez dias, onde o total quase não muda. Tracejado longo é o trabalho; pontilhado é a perda."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><g stroke="#2b3a4a" stroke-width="1.5"><path d="M52 236H384M52 158.5H384M52 81H384"/></g><text x="46" y="241.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="46" y="163.5" font-size="15" text-anchor="end" fill="#a9b7c6">500</text><text x="46" y="86.0" font-size="15" text-anchor="end" fill="#a9b7c6">1.000</text><text x="62.6" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="126.2" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><text x="211.0" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="370.0" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><rect x="94" y="40" width="64" height="196" fill="#34d399" opacity="0.16"/><path d="M62.6 50.0L65.2 87.2L67.9 112.0L70.5 129.7L73.2 143.0L75.8 153.3L78.5 161.6L81.2 168.4L83.8 174.0L86.4 178.8L89.1 182.9L91.8 186.4L94.4 189.5L97.0 192.2L99.7 194.7L102.3 196.8L105.0 198.8L107.7 200.6L110.3 202.2L112.9 203.7L115.6 205.0L118.2 206.2L120.9 207.4L123.5 208.4L126.2 209.4L128.8 210.3L131.5 211.2L134.1 212.0L136.8 212.8L139.4 213.5L142.1 214.1L144.8 214.7L147.4 215.3L150.1 215.9L152.7 216.4L155.3 216.9L158.0 217.4L160.6 217.9L163.3 218.3L165.9 218.7L168.6 219.1L171.2 219.5L173.9 219.8L176.6 220.2L179.2 220.5L181.8 220.8L184.5 221.1L187.2 221.4L189.8 221.7L192.4 222.0L195.1 222.2L197.8 222.5L200.4 222.7L203.0 222.9L205.7 223.2L208.3 223.4L211.0 223.6L213.7 223.8L216.3 224.0L218.9 224.2L221.6 224.4L224.2 224.6L226.9 224.7L229.5 224.9L232.2 225.1L234.8 225.2L237.5 225.4L240.2 225.5L242.8 225.7L245.4 225.8L248.1 225.9L250.8 226.1L253.4 226.2L256.0 226.3L258.7 226.5L261.4 226.6L264.0 226.7L266.6 226.8L269.3 226.9L271.9 227.0L274.6 227.1L277.2 227.2L279.9 227.3L282.5 227.4L285.2 227.5L287.9 227.6L290.5 227.7L293.1 227.8L295.8 227.9L298.4 228.0L301.1 228.1L303.8 228.2L306.4 228.2L309.1 228.3L311.7 228.4L314.3 228.5L317.0 228.6L319.6 228.6L322.3 228.7L324.9 228.8L327.6 228.8L330.2 228.9L332.9 229.0L335.6 229.0L338.2 229.1L340.8 229.2L343.5 229.2L346.1 229.3L348.8 229.4L351.4 229.4L354.1 229.5L356.8 229.5L359.4 229.6L362.1 229.6L364.7 229.7L367.3 229.7L370.0 229.8" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M62.6 231.3L65.2 230.2L67.9 229.0L70.5 227.9L73.2 226.7L75.8 225.5L78.5 224.4L81.2 223.2L83.8 222.1L86.4 220.9L89.1 219.7L91.8 218.6L94.4 217.4L97.0 216.2L99.7 215.1L102.3 213.9L105.0 212.8L107.7 211.6L110.3 210.4L112.9 209.3L115.6 208.1L118.2 206.9L120.9 205.8L123.5 204.6L126.2 203.4L128.8 202.3L131.5 201.1L134.1 200.0L136.8 198.8L139.4 197.6L142.1 196.5L144.8 195.3L147.4 194.2L150.1 193.0L152.7 191.8L155.3 190.7L158.0 189.5L160.6 188.3L163.3 187.2L165.9 186.0L168.6 184.8L171.2 183.7L173.9 182.5L176.6 181.4L179.2 180.2L181.8 179.0L184.5 177.9L187.2 176.7L189.8 175.6L192.4 174.4L195.1 173.2L197.8 172.1L200.4 170.9L203.0 169.7L205.7 168.6L208.3 167.4L211.0 166.2L213.7 165.1L216.3 163.9L218.9 162.8L221.6 161.6L224.2 160.4L226.9 159.3L229.5 158.1L232.2 156.9L234.8 155.8L237.5 154.6L240.2 153.5L242.8 152.3L245.4 151.1L248.1 150.0L250.8 148.8L253.4 147.7L256.0 146.5L258.7 145.3L261.4 144.2L264.0 143.0L266.6 141.8L269.3 140.7L271.9 139.5L274.6 138.3L277.2 137.2L279.9 136.0L282.5 134.9L285.2 133.7L287.9 132.5L290.5 131.4L293.1 130.2L295.8 129.1L298.4 127.9L301.1 126.7L303.8 125.6L306.4 124.4L309.1 123.2L311.7 122.1L314.3 120.9L317.0 119.8L319.6 118.6L322.3 117.4L324.9 116.3L327.6 115.1L330.2 113.9L332.9 112.8L335.6 111.6L338.2 110.5L340.8 109.3L343.5 108.1L346.1 107.0L348.8 105.8L351.4 104.6L354.1 103.5L356.8 102.3L359.4 101.2L362.1 100.0L364.7 98.8L367.3 97.7L370.0 96.5" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="2 5"/><path d="M62.6 45.3L65.2 81.4L67.9 105.0L70.5 121.6L73.2 133.7L75.8 142.9L78.5 150.0L81.2 155.6L83.8 160.1L86.4 163.7L89.1 166.6L91.8 169.0L94.4 170.9L97.0 172.5L99.7 173.7L102.3 174.8L105.0 175.6L107.7 176.2L110.3 176.6L112.9 176.9L115.6 177.1L118.2 177.2L120.9 177.2L123.5 177.1L126.2 176.9L128.8 176.6L131.5 176.3L134.1 176.0L136.8 175.6L139.4 175.1L142.1 174.6L144.8 174.1L147.4 173.5L150.1 172.9L152.7 172.2L155.3 171.6L158.0 170.9L160.6 170.2L163.3 169.5L165.9 168.7L168.6 167.9L171.2 167.2L173.9 166.4L176.6 165.5L179.2 164.7L181.8 163.9L184.5 163.0L187.2 162.1L189.8 161.2L192.4 160.3L195.1 159.4L197.8 158.5L200.4 157.6L203.0 156.7L205.7 155.7L208.3 154.8L211.0 153.8L213.7 152.9L216.3 151.9L218.9 151.0L221.6 150.0L224.2 149.0L226.9 148.0L229.5 147.0L232.2 146.0L234.8 145.0L237.5 144.0L240.2 143.0L242.8 142.0L245.4 140.9L248.1 139.9L250.8 138.9L253.4 137.9L256.0 136.8L258.7 135.8L261.4 134.7L264.0 133.7L266.6 132.7L269.3 131.6L271.9 130.5L274.6 129.5L277.2 128.4L279.9 127.4L282.5 126.3L285.2 125.2L287.9 124.2L290.5 123.1L293.1 122.0L295.8 121.0L298.4 119.9L301.1 118.8L303.8 117.7L306.4 116.7L309.1 115.6L311.7 114.5L314.3 113.4L317.0 112.3L319.6 111.2L322.3 110.1L324.9 109.0L327.6 107.9L330.2 106.9L332.9 105.8L335.6 104.7L338.2 103.6L340.8 102.5L343.5 101.4L346.1 100.3L348.8 99.2L351.4 98.1L354.1 96.9L356.8 95.8L359.4 94.7L362.1 93.6L364.7 92.5L367.3 91.4L370.0 90.3" fill="none" stroke="#facc15" stroke-width="4"/><text x="126.2" y="32" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">quase igual</text><text x="264.0" y="119.69999999999999" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">total</text><text x="317.0" y="145.75" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">perda</text><text x="317.0" y="219.56" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">trabalho</text><text x="218" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">dias entre conferências</text></svg>
```

## Cinco erros de previsão que se repetem
**Tomar o susto pelo ritmo.** Nilo pediu revisão diária depois de uma fatura ruim. O medo do último evento define a frequência, e a frequência fica depois que o medo passa. Por isso o ritmo precisa de uma data de revisão.

**Contar a perda e esquecer o trabalho.** A fatura mostra a máquina. Ninguém fatura os vinte minutos de doze pessoas.

**Contar o ritmo e esquecer a resposta.** Suponha que cada aviso leve cinco dias para virar ação, como no teste com o grupo de doze. Isso acrescenta $2 \times 30 \times 5 = 300$ por mês, seja qual for o intervalo. Com o programa que custa 1 por conferência, a conta diária sai de 60 para 360. Cinco sextos do custo passam a ser espera por gente. Trocar a frequência não encosta nessa parte.

**Achar que o alerta bom é o que não deixa passar nada.** É o erro mais caro, e merece uma seção.

**Achar que a regra parada continua certa.** O limite foi escolhido para o uso daquele mês. Seis meses depois, a loja dobrou, e o mesmo limite apita todo dia ou nunca.

## Por que um detector de 95% erra quase sempre
Imagine que a Trigal tenha 400 recursos, e que 4 deles estejam mesmo esquecidos. Um programa acerta 95% dos esquecidos e acusa por engano 5% dos outros. Parece um bom programa. De cada dez avisos, quantos são verdadeiros?

A maioria das pessoas responde nove. Conte. Dos 4 esquecidos, ele acha 3,8. Dos 396 em uso, ele acusa 19,8. São 23,6 avisos, e 3,8 verdadeiros: **16%**. De cada seis avisos, cinco são engano.

```svg alt="Grade de 24 círculos. Quatro são cheios com sinal de certo e vinte são vazios com um xis" legenda="Cada círculo é um aviso. Conte os cheios: são os únicos que valem uma ação. Números arredondados da conta do texto."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><circle cx="44" cy="70" r="16" fill="#34d399"/><path d="M37 70l5 6 9-11" fill="none" stroke="#0f1419" stroke-width="3.5"/><circle cx="88" cy="70" r="16" fill="#34d399"/><path d="M81 70l5 6 9-11" fill="none" stroke="#0f1419" stroke-width="3.5"/><circle cx="132" cy="70" r="16" fill="#34d399"/><path d="M125 70l5 6 9-11" fill="none" stroke="#0f1419" stroke-width="3.5"/><circle cx="176" cy="70" r="16" fill="#34d399"/><path d="M169 70l5 6 9-11" fill="none" stroke="#0f1419" stroke-width="3.5"/><circle cx="220" cy="70" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M214 64l12 12M226 64l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="264" cy="70" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M258 64l12 12M270 64l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="308" cy="70" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M302 64l12 12M314 64l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="352" cy="70" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M346 64l12 12M358 64l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="44" cy="120" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M38 114l12 12M50 114l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="88" cy="120" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M82 114l12 12M94 114l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="132" cy="120" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M126 114l12 12M138 114l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="176" cy="120" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M170 114l12 12M182 114l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="220" cy="120" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M214 114l12 12M226 114l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="264" cy="120" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M258 114l12 12M270 114l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="308" cy="120" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M302 114l12 12M314 114l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="352" cy="120" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M346 114l12 12M358 114l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="44" cy="170" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M38 164l12 12M50 164l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="88" cy="170" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M82 164l12 12M94 164l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="132" cy="170" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M126 164l12 12M138 164l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="176" cy="170" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M170 164l12 12M182 164l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="220" cy="170" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M214 164l12 12M226 164l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="264" cy="170" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M258 164l12 12M270 164l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="308" cy="170" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M302 164l12 12M314 164l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="352" cy="170" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M346 164l12 12M358 164l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="32" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">24 avisos do detector de 95%</text><circle cx="60" cy="219" r="8" fill="#34d399"/><text x="78" y="224" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">4 esquecidos de verdade</text><circle cx="60" cy="245" r="7" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="78" y="250" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">20 em uso, acusados por engano</text></svg>
```

A causa se chama falácia da taxa-base: quem lê "acerta 95%" esquece quantos casos bons existem para serem confundidos. Stefan Axelsson levou o raciocínio à segurança de computadores em 2000. No exemplo dele, com duas invasões por dia escondidas em um milhão de registros, um detector perfeito em achar invasão precisa errar menos de um em cem mil registros normais para que dois terços dos alarmes sejam verdadeiros. Com cem alarmes falsos por dia, a chance de um alarme ser real cai para perto de 2% [@axelsson2000, p. 193-194].

O que limita um detector de coisa rara é o alarme falso, e não a capacidade de achar. Veja na Trigal o que acontece quando só ele melhora:

| Alarme falso | Avisos falsos | Avisos verdadeiros | De cada 100 avisos, verdadeiros |
|---|---|---|---|
| 5% | 19,8 | 3,8 | 16 |
| 1% | 4,0 | 3,8 | 49 |
| 0,2% | 0,8 | 3,8 | 83 |

Como baixar o alarme falso sem comprar nada? Exija que o sinal dure. Uso baixo em uma leitura é comum. Uso baixo em sete dias seguidos, incluindo um fim de mês, é raro em recurso vivo. O preço é esperar mais para avisar, e esse preço você já sabe calcular: 30 por dia, por recurso.

A outra saída é mudar a taxa-base. Procure onde o esquecimento é comum, como em ambientes de teste sem dono, e deixe produção para outra regra. O mesmo programa, no lugar certo, acerta mais.

## Quando a pessoa erra ao prever a si mesma
Há um último erro, sobre quem recebe o aviso. Perguntadas, as pessoas dizem que agiriam ao ver um recurso esquecido. O dado que existe sobre pedidos por mensagem conta outra história. Quatrocentos estudantes receberam o mesmo pedido de ajuda por e-mail, com a indicação de que mais 0, 1, 14 ou 49 pessoas também o tinham recebido. Responderam 36% dos que se viam sós ou em dupla, e 14% dos que viam uma lista grande [@blair2005, p. 175].

O detalhe curioso está no meio. Uma pessoa a mais quase não mudou nada, e cinquenta não foram piores do que quinze [@blair2005, p. 175]. Dono e substituta no mesmo aviso, então, é um desenho seguro. Equipe inteira no campo de destino é outra coisa. O estudo tem limites claros: estudantes, um pedido de desconhecido, uma universidade. A direção, porém, coincide com uma metanálise de 105 efeitos e mais de 7.700 participantes sobre ajuda na presença de outras pessoas, que encontrou menos ajuda quando há mais gente, com efeito médio de −0,35 desvio [@fischer2011].

# rodar
## A mesma reunião com quatro mudanças
Na reunião, Bento somou duas colunas. A conta dele supõe que a revisão sempre encontra o esquecido e que alguém desliga na hora. Nenhuma das duas coisas costuma ser verdade. O programa abaixo põe as duas na soma. Ele roda na sua máquina, e você pode trocar os números pelos da sua equipe.

```python rodar
from math import sqrt


def total(dias, revisar, casos, por_dia, acerto=1.0, espera=0):
    achar = dias * (1 / acerto - 0.5) + espera
    trabalho = revisar * 30 / dias
    return trabalho + casos * por_dia * achar


def melhor(revisar, casos, por_dia, acerto=1.0):
    vaza = casos * por_dia / 30
    return sqrt(revisar / (vaza * (1 / acerto - 0.5)))


print("caso              melhor   dia  semana   mês")
casos = [
    ("pessoa, 40", 40, 1.0, 0),
    ("programa, 1", 1, 1.0, 0),
    ("vê só metade", 40, 0.5, 0),
    ("resposta 5 dias", 1, 1.0, 5),
]
for nome, preco, acerto, espera in casos:
    m = melhor(preco, 2, 30, acerto)
    v = [total(d, preco, 2, 30, acerto, espera) for d in (1, 7, 30)]
    print(f"{nome:16} {m:5.1f} d {v[0]:5.0f} {v[1]:6.0f} {v[2]:6.0f}")
```

Leia linha por linha.

**A pessoa a 40.** O melhor intervalo é de 6,3 dias. A semana, com 381, fica dois acima do melhor possível, que seria 379.

**O programa a 1.** O melhor intervalo cai para um dia. O preço da conferência caiu quarenta vezes, e o ritmo ideal subiu pouco mais de seis. Guarde a proporção: **o ritmo anda com a raiz quadrada do preço.** Baratear muito a conferência pede conferir mais, e bem menos do que a intuição sugere.

**A revisão que vê metade.** Se cada revisão tem 50% de chance de notar o esquecido, a semana passa de 381 para 801, e o melhor intervalo desce para 3,7 dias. Uma lista de conferência que faça a pessoa ver melhor rende mais do que uma reunião a mais.

**A resposta em cinco dias.** O melhor intervalo continua sendo um dia, e o total diário salta de 60 para 360. A demora em agir não muda o ritmo ideal. Ela se soma por fora, inteira.

Essa última linha organiza as prioridades de quem monta uma rotina. Primeiro, reduza o tempo entre o aviso e a ação. Depois, faça a conferência enxergar melhor. Só então discuta a frequência.

## O que duas horas a menos na resposta valem
A ordem acima parece abstrata. Ponha preço. Com dois esquecimentos por mês a 30 por dia, cada dia de demora custa 60 por mês. Sair do grupo de doze pessoas para o dono, de cinco dias para um, vale 240 por mês. Passar de conferência diária a conferência de seis em seis horas economizaria, no máximo, metade de um dia de atraso, ou 30 por mês, se o dado chegasse nesse ritmo. E ele não chega.

O que encurta a resposta? Três coisas que cabem no próprio aviso: o nome de quem responde, a ação já pronta para ser confirmada e o que acontece se ninguém responder. "Uso baixo no recurso i-0a3" pede investigação. "Bento, o ambiente `teste-pascoa` está sem uso há sete dias e custa 30 por dia. Desligo na sexta às 18h. Responda *manter* para adiar uma semana" pede uma palavra.

Repare que a segunda mensagem inverte o silêncio. Na primeira, silêncio mantém o gasto. Na segunda, silêncio encerra o gasto, com aviso, prazo e volta possível. É a decisão de desenho mais forte desta aula, e a mais perigosa. Ela só é aceitável onde desligar é barato e reversível. A próxima seção mostra como saber.

## Quando a máquina pode decidir sozinha
Desligar errado tem um preço, $L$. Desligar certo poupa um valor, $G$. Se a chance de o recurso estar mesmo esquecido é $p$, agir sozinho compensa quando o ganho esperado cobre a perda esperada:

$$ p\,G \ge (1-p)\,L \quad\Longleftrightarrow\quad p \ge \frac{L}{L+G} $$

Os números são inventados. Desligar certo poupa 90, que são três dias de um recurso de 30.

| Ambiente | Perda se errar | Certeza exigida | Quem decide |
|---|---|---|---|
| teste, religa em minutos | 60 | 40% | a máquina, com aviso |
| homologação, para um time por meio dia | 300 | 77% | a máquina, depois de confirmar |
| produção, para a folha de pagamento | 50.000 | 99,8% | uma pessoa |

O detector da parte anterior acertava 16% das vezes. Ele não serve nem para o ambiente de teste. Com o alarme falso em 1%, chega a 49% e passa a servir para teste. Nenhuma das três versões dele chega perto do que a produção exige.

A frase da parte curta, "a máquina age sozinha só onde o erro é barato e reversível", ganha agora uma régua. **Reversível** quer dizer $L$ pequeno. **Barato** também. Tornar uma ação reversível, por exemplo parando em vez de apagar, baixa $L$ e amplia o que pode ser automatizado. Esse investimento costuma render mais do que melhorar o detector, porque o detector melhora aos poucos e $L$ pode cair de uma vez.

A tabela tem uma armadilha. Ela supõe que $L$ é conhecido e que tem teto. Para a folha de pagamento, 50.000 é um chute, e o dano real inclui gente sem salário. Quando você não consegue escrever o pior caso, a resposta é "pessoa", e a conta não deve ser usada para contornar isso.

## Quanto esperar antes de desligar o que está parado
O programa viu um ambiente parado há duas horas. Desliga já? Se alguém voltar em dez minutos, a pessoa perde tempo religando. Se ninguém voltar até segunda, cada hora de espera é dinheiro jogado fora. Você não sabe qual dos dois futuros vai acontecer.

Existe uma regra que funciona sem prever nada: **espere até o gasto parado igualar o custo de religar, e então desligue.** Um ambiente que custa 12 por hora, cujo religamento custa 60 em tempo de gente, espera cinco horas. Com essa regra, você nunca paga mais do que o dobro do que pagaria quem conhecesse o futuro. A prova está na próxima parte.

Veja em três pausas de um dia: duas horas, três horas e quarenta horas.

| Política | Pausa de 2 h | Pausa de 3 h | Pausa de 40 h | Total |
|---|---|---|---|---|
| desligar na hora | 60 | 60 | 60 | 180 |
| nunca desligar | 24 | 36 | 480 | 540 |
| esperar cinco horas | 24 | 36 | 60 + 60 | 180 |
| quem conhece o futuro | 24 | 36 | 60 | 120 |

A regra pagou 1,5 vez o ideal. Desligar na hora empatou neste dia, e perderia feio em um dia de muitas pausas curtas.

O serviço de banco de dados sem servidor da Microsoft usa uma versão da ideia, a pausa lógica: o banco fica parado e ainda reservado por um tempo, antes de devolver os recursos. A equipe publicou medições. Metade dos períodos ociosos acabava em poucas horas [@poppe2022, p. 1279]. Conforme a espera ia de uma a onze horas, entre 26% e 70% das pausas eram evitadas [@poppe2022, p. 1285]. O artigo é da própria fornecedora, e a economia de uma pausa evitada, ali, é dela.

## O orçamento que apita tarde demais
Nilo ainda quer um limite que segure a fatura. Suponha um teto de 30.000 por mês, gasto normal de 1.000 por dia e um atraso de dois dias entre gastar e o sistema agir, somando a chegada do dado, a avaliação e a execução.

Se o gatilho estiver nos 30.000, a conta fecha em 32.000. Para segurar, o gatilho precisa vir antes, em $30.000 - 2 \times 1.000 = 28.000$. A documentação do Google faz a mesma recomendação em palavras: defina o orçamento abaixo do dinheiro disponível, por causa dos atrasos [@gcpfat].

Agora o acidente. Um programa em laço leva o gasto a 6.000 por dia. O gatilho em 28.000 dispara, e a conta fecha em 40.000. Para garantir 30.000 contra esse acidente, o gatilho teria de estar em 18.000, e apitaria todo mês sem motivo.

**Um limite de dinheiro não protege contra aceleração.** Contra aceleração, existem as cotas: um número máximo de máquinas ou de chamadas, que o serviço aplica na hora, sem esperar a fatura. O limite de dinheiro serve para o desvio lento, que é o caso mais comum. São duas rotinas, com dois sinais.

A ação automática também tem pontos cegos documentados. Na AWS, o alerta por gasto real é enviado uma vez por período, quando o valor passa do limite pela primeira vez. E parar uma máquina que pertence a um grupo de escala automática não resolve, porque o grupo sobe outra no lugar [@awsboas]. Quem configurou a ação e nunca a viu disparar tem uma esperança, e não um controle. Teste com um limite de brincadeira, em um ambiente de brincadeira.

## O que Google aprendeu ao tirar a tarefa das pessoas
O exemplo mais bem documentado de rotina de custo automatizada é interno ao Google. Cada programa que roda lá precisa declarar um limite de memória e de processador. Pessoas declaram a mais, por medo de faltar. A folga entre o declarado e o usado é dinheiro parado.

Um sistema passou a ajustar esses limites sozinho. Entre os serviços sob controle automático, a folga era de 23%. Entre os manuais, 46% [@rzadca2020, p. 1]. Os serviços gravemente afetados por falta de memória caíram dez vezes [@rzadca2020, p. 1]. Economia e segurança melhoraram juntas, o que contraria a ideia de que uma sempre paga a outra.

Por que as pessoas faziam pior? O artigo traz um número que responde. Em uma amostra de 10 mil serviços com limite manual, houve 334 mudanças em um mês [@rzadca2020, p. 11]. Quase ninguém mexe. Os autores calculam que, a trinta minutos por ajuste, até esse pouco somava cerca de um mês de trabalho de uma pessoa [@rzadca2020, p. 13]. A rotina manual existia no papel. Na prática, a primeira escolha ficava para sempre.

O estudo é observacional, e os autores dizem isso: os serviços não foram sorteados para um grupo ou outro. Um conjunto de 500 serviços que migraram, comparados com eles mesmos antes e depois, mostrou a mesma direção [@rzadca2020, p. 8-11].

A parte que mais serve a quem não é o Google está na seção sobre confiança. O caminho teve cinco passos [@rzadca2020, p. 12]:

1. simular com dados antigos, olhando os piores casos, e não só a média;
2. rodar em produção sem agir, registrando o que *teria* feito;
3. agir em uma fração pequena, onde uma falha total seria absorvida;
4. mostrar a recomendação no painel de quem ainda não aderiu;
5. ligar por padrão para os serviços pequenos, com aviso antecipado e direito de sair.

Troque "limite de memória" por "desligar à noite" e você tem um plano de implantação. O segundo passo é o que quase todo mundo pula. Duas semanas de "eu teria desligado estes onze" mostram a folha de pagamento na lista antes que alguém fique sem salário.

# linhas
## Linhas 1 a 4: a conta inteira, com prova
As quatro primeiras linhas da folha são um modelo. Vale escrevê-lo por extenso, porque cada hipótese vira uma pergunta para fazer à sua equipe.

::: teorema O melhor intervalo entre conferências
Desvios surgem ao acaso, em média $\lambda$ por dia, e cada um custa $r$ por dia até ser resolvido. Uma conferência custa $c$ e ocorre a cada $T$ dias. Ela percebe cada desvio com chance $q$, de modo independente. Depois de percebido, o desvio leva $a$ dias para ser resolvido. O custo médio por dia é
$$ C(T) = \frac{c}{T} + \lambda r\left[T\left(\frac{1}{q}-\frac{1}{2}\right) + a\right] $$
e o menor custo está em
$$ T^* = \sqrt{\frac{c}{\lambda r\left(\frac{1}{q}-\frac{1}{2}\right)}} $$
:::

::: demonstracao
**O tempo até perceber.** Se os desvios surgem ao acaso no tempo, cada um cai em um ponto uniforme do intervalo. A espera até a próxima conferência é, em média, $T/2$. Essa conferência percebe com chance $q$. O número médio de conferências que falham antes da primeira que acerta é $(1-q)/q$, e cada falha custa mais $T$ dias. A espera média é $T/2 + T(1-q)/q = T(1/q - 1/2)$.

**O custo.** São $1/T$ conferências por dia, a $c$ cada. São $\lambda$ desvios por dia, cada um com duração média $T(1/q-1/2)+a$ e custo $r$ por dia. Somando, sai $C(T)$.

**O mínimo.** Escreva $k = \lambda r(1/q-1/2)$. A parte que depende de $T$ é $c/T + kT$. Para quaisquer positivos, $\left(\sqrt{c/T} - \sqrt{kT}\right)^2 \ge 0$, e então $c/T + kT \ge 2\sqrt{ck}$. A igualdade vale quando $c/T = kT$, isto é, em $T^* = \sqrt{c/k}$.
:::

Confira com a Trigal: $\lambda = 2/30$, $r = 30$, $c = 40$ e $q = 1$. Então $\lambda r = 2$, $k = 1$ e $T^* = \sqrt{40} = 6{,}3$ dias.

A fórmula é parente de uma das mais antigas da administração, a do lote econômico, que escolhe quanto comprar de cada vez para equilibrar o preço do pedido e o preço do estoque. A forma é a mesma, um custo que cai com $T$ e outro que sobe. Um artigo de 1988 parte de um fato que já era conhecido ali: o custo é pouco sensível a uma escolha errada da quantidade [@dobson1988]. No nosso caso, isso se prova em uma linha.

::: teorema O fundo é plano
Se o intervalo usado é $x$ vezes o melhor, a parte do custo que depende do intervalo fica multiplicada por $\frac{1}{2}\left(x + \frac{1}{x}\right)$.
:::

::: demonstracao
Com $T = xT^*$, a parte variável é $\frac{c}{xT^*} + kxT^*$. No melhor ponto, os dois termos são iguais a $\sqrt{ck}$. A soma vira $\sqrt{ck}\left(\frac{1}{x} + x\right)$. Dividindo pelo mínimo, $2\sqrt{ck}$, sai o resultado.
:::

| Erro no intervalo | Custo a mais |
|---|---|
| 1,5 vez maior ou menor | 8% |
| 2 vezes | 25% |
| 3 vezes | 67% |
| 4 vezes | 112% |

A raiz ajuda uma segunda vez. Para errar o intervalo em duas vezes, é preciso errar um dos números da folha em quatro. **Você pode estimar mal e ainda escolher bem.** É por isso que faz sentido começar com uma semana de observação, em vez de um projeto de medição.

O que a prova ensina além do número:

- **A resposta $a$ não aparece em $T^*$.** Demora em agir é um custo à parte, e nenhuma frequência o reduz.
- **A chance $q$ aparece dentro da raiz e fora dela.** Enxergar mal encarece e pede mais conferências ao mesmo tempo.
- **Dez vezes mais desvios pedem 3,2 vezes mais conferências.** Se os esquecimentos passarem de dois para dez por mês, como Nilo perguntou, o intervalo cai de 6,3 para 2,8 dias.

## Onde a conta quebra
Três hipóteses merecem desconfiança.

**Ao acaso no tempo.** Se todo esquecimento nasce na sexta à tarde, a melhor conferência é na sexta à noite, uma vez por semana, e custa quase nada em perda. O intervalo importa menos do que o momento. Antes de escolher a frequência, olhe em que dia os desvios nascem.

**Independência entre conferências.** O modelo supõe que quem não viu hoje pode ver na próxima. Quando o recurso não aparece no relatório, porque está em uma conta que ninguém incluiu, a chance de ver é zero para sempre. Repetir não resolve. A defesa é outra: comparar, de vez em quando, a soma do que o programa enxerga com o total da fatura. A diferença é o tamanho do ponto cego.

**Custo proporcional ao tempo.** Um recurso esquecido custa por dia. Um dado apagado por engano ou uma chave vazada não. Se o dano vem de uma vez, a conferência periódica chega sempre tarde, e o controle certo é o de antes.

## Linha 5: a prova da regra de espera
A parte "Veja acontecer" afirmou que esperar até o gasto parado igualar o custo de religar nunca custa mais do que o dobro do ideal. O problema é conhecido como o do aluguel de esquis: alugar por dia ou comprar, sem saber quantos dias haverá de neve.

::: teorema Desligar sem conhecer o futuro
Ficar parado custa $h$ por hora. Religar custa $B$. A regra "desligue depois de $B/h$ horas parado" paga, em qualquer pausa, no máximo 2 vezes o que pagaria quem conhecesse a duração. Nenhuma regra de espera fixa garante menos do que 2.
:::

::: demonstracao
**No máximo 2.** Seja $D$ a duração da pausa. Quem conhece o futuro paga $\min(hD, B)$. Se $D \le B/h$, a regra paga $hD$, igual ao ideal. Se $D > B/h$, ela paga $B$ de espera e $B$ para religar, $2B$, e o ideal é $B$.

**Não dá para garantir menos.** Tome uma regra que espera $w$ horas. Imagine uma pausa que termina logo depois de $w$. A regra paga $hw + B$. O ideal é $\min(hw, B)$. Se $hw \le B$, a razão é $1 + B/(hw) \ge 2$. Se $hw > B$, é $1 + hw/B > 2$. Com $w = 0$, a razão cresce sem limite, porque uma pausa de um segundo custaria $B$.
:::

O número 2 é o melhor possível para regras fixas, e a demonstração mostra o culpado: a pausa azarada, que acaba logo depois de você desligar. Se a espera for sorteada de um jeito certo, o azar deixa de ter alvo, e a garantia melhora para cerca de 1,58. Karlin e colegas mostraram isso em 1990, para problemas de memória compartilhada entre processadores [@karlin1990, p. 301-302]. O mesmo artigo mostra que uma regra que aprende com as pausas já vistas chega à mesma marca, quando o padrão é estável.

Para uma equipe, a regra fixa vale mais do que a sorteada, porque dá para explicar em uma frase. E ela traz uma pergunta que quase ninguém faz: quanto custa, em tempo de gente, religar isto? Quem reduz o custo de religar encurta a espera na mesma proporção.

## O encontro de terça visto por dentro
A sexta fala da reunião combinou: terça-feira, vinte minutos, Bento apresenta, cancela-se quando não houver o que decidir. Cada pedaço responde a um problema conhecido.

**O dia fixo** tira da negociação a pergunta "quando nos vemos?". **Os vinte minutos** forçam a escolher. **Uma pessoa apresenta** evita que doze leiam o mesmo gráfico em silêncio. **O cancelamento** é a parte mais rara, e protege a rotina de virar rito.

O que levar para ela? O critério sai da divisão de Simons. O que tem limite claro e ação combinada fica com a máquina e não ocupa a mesa. Vai para a mesa o que nenhuma regra resolveu:

| Item na pauta | Pergunta | Saída |
|---|---|---|
| exceção que vence nesta semana | o motivo ainda existe? | renovar com data, ou encerrar |
| aviso sem resposta | quem é o dono de verdade? | novo dono, ou desligar com prazo |
| desvio que se repetiu três vezes | a regra está errada ou o desenho está? | mudar o limite ou abrir trabalho |
| gasto novo que não cabe em nenhuma regra | o que queremos dele? | meta própria, ou nada por enquanto |

A terceira linha é a mais valiosa. Um desvio que volta três vezes deixou de ser desvio. Tratar cada volta como novidade é o modo mais cansativo de não aprender.

Há evidência brasileira de que o modo de usar o controle pesa. Uma dissertação da FURG ouviu 110 pessoas de uma grande varejista. O uso interativo dos controles apareceu ligado a mais produtividade relatada, com coeficiente de 0,49. O uso diagnóstico, sozinho, não mostrou efeito. Juntos, os dois se reforçaram [@ehlert2024, p. 42, 47]. São respostas das próprias pessoas, em uma empresa só, e a autora registra o limite do questionário [@ehlert2024, p. 53]. A leitura modesta: um painel que só cobra não ajuda quem trabalha, e uma conversa sem número também fica manca.

## Cinco ritmos e o que cabe em cada um
A resposta da entrevista citou quatro cadências. Acrescente a do minuto, e cada uma ganha uma justificativa.

| Ritmo | O que muda nessa velocidade | Quem | O que sai |
|---|---|---|---|
| por minuto | número de máquinas, chamadas | máquina | cota aplicada na hora |
| diário | recurso parado, etiqueta vazia, salto de custo | máquina, com aviso ao dono | desligar, confirmar ou adiar |
| semanal | exceções e avisos sem resposta | donos, vinte minutos | decisão com nome e data |
| mensal | custo por unidade, previsão contra o realizado | donos, finanças e produto | mudança de rumo ou de meta |
| trimestral | contrato, regra de divisão, os próprios limites | liderança | regra revista |

O mês vem do calendário da contabilidade, e não da velocidade de nada. Custo por unidade está em [aula:unitario], e a divisão de custo comum em [aula:showback].

A última linha traz o item que mantém a rotina viva: os próprios limites. Um limite é uma hipótese sobre o que é normal. A empresa muda, e a hipótese envelhece em silêncio.

## Exceção sem data é um estoque que só cresce
Na parte curta, a folha de pagamento ganhou uma exceção com motivo, data e dona. A data parece detalhe burocrático. Uma conta mostra que não é.

Se surgem três exceções por mês e cada uma vale três meses, quantas estarão abertas em regime? Nove. É a lei de Little, provada em [aula:littleproc]: o que está dentro é o que entra por mês vezes o tempo que fica. Se nenhuma vence, o tempo que fica é infinito. Em um ano são 36, em três anos 108. A regra continua escrita e deixou de valer.

A mesma conta dá o limite da rotina. Se a terça-feira comporta rever três exceções por semana, são 13 por mês. Com validade de três meses, a equipe sustenta 39 abertas. Acima disso, a validade precisa ser maior ou a regra precisa mudar. A Trigal pôs dez exceções como sinal de que a regra está errada, e é um número conservador.

**Renovar deve custar um pouco mais do que deixar vencer.** Quem renova escreve uma frase nova. Se a frase é a mesma três vezes seguidas, a exceção é permanente, e o honesto é mudar a regra para que ela caiba.

## Pessoas reagem à ronda
Para recursos, o intervalo fixo é ótimo. Para pessoas, existe uma pergunta anterior: o que elas fazem entre uma conferência e outra?

Suponha que o cuidado de uma equipe em cada semana dependa da chance de ser conferida naquela semana, e que os primeiros pontos de chance pesem mais do que os últimos. De 0% para 10%, o cuidado sobe muito. De 90% para 100%, quase nada. Matemáticos chamam essa forma de côncava.

::: teorema Chance espalhada rende mais cuidado
Se o cuidado é uma função côncava $e(h)$ da chance $h$ de conferência na semana, então, com o mesmo número médio de conferências, o cuidado médio é maior quando a chance é igual em todas as semanas.
:::

::: demonstracao
Sejam $h_1, \dots, h_n$ as chances em $n$ semanas, com média $\bar h$. Pela desigualdade de Jensen, válida para toda função côncava, $\frac{1}{n}\sum e(h_i) \le e(\bar h)$. O lado direito é o cuidado médio quando toda semana tem chance $\bar h$.
:::

Isso foi medido em um lugar onde o cuidado decide vidas. Casas de repouso nos Estados Unidos recebem inspeção sem aviso, cerca de uma vez por ano. Sem aviso não quer dizer imprevisível: logo depois de uma visita, a chance de outra é quase zero, e ela sobe depressa a partir de umas 35 semanas [@gandhi2026, p. 1]. As casas relaxam no começo do ciclo e apertam o cuidado quando a próxima se aproxima. A sobrevivência dos pacientes acompanha esse vaivém [@gandhi2026, p. 3].

```svg alt="Dois gráficos. Em cima, com visitas em datas previsíveis, o cuidado cai depois de cada visita e sobe antes da próxima. Embaixo, com datas sorteadas, o cuidado fica quase constante" legenda="Compare as duas linhas cheias. O número de visitas é parecido; muda a possibilidade de adivinhá-las. Desenho da ideia, e não dos dados do estudo."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="16" y="28" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">Data previsível</text><text x="16" y="168" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">Data sorteada</text><g stroke="#2b3a4a" stroke-width="2"><path d="M20 126H384M20 266H384"/></g><path d="M20 60C34 112 80 116 110 112S180 90 200 60C214 112 260 116 290 112S360 90 380 60" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M20 50V126" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 4"/><path d="M200 50V126" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 4"/><path d="M380 50V126" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 4"/><path d="M20 206C80 198 120 212 180 204S300 210 380 203" fill="none" stroke="#34d399" stroke-width="4"/><path d="M66 190V266" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 4"/><path d="M236 190V266" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 4"/><path d="M300 190V266" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 4"/><text x="210" y="58" font-size="15" text-anchor="start" fill="#facc15">visita</text><text x="246" y="192" font-size="15" text-anchor="start" fill="#facc15">visita</text><text x="110" y="92" font-size="15" text-anchor="middle" fill="#e6edf3">cuidado</text><text x="150" y="238" font-size="15" text-anchor="middle" fill="#e6edf3">cuidado</text><text x="384" y="286" font-size="15" text-anchor="end" fill="#a9b7c6">tempo →</text></svg>
```

O modelo dos autores estima que tornar as datas imprevisíveis, com o mesmo número de visitas, salvaria tanto quanto aumentar as visitas em 10% [@gandhi2026, p. 3-4]. O preço é uma perda de 2,7% na informação do regulador, porque alguns lugares ficam mais tempo sem visita [@gandhi2026, p. 4]. O mesmo padrão de ritmo previsível aparece em restaurantes, minas e fábricas inspecionadas por outros órgãos [@gandhi2026, p. 2].

O texto é um documento de trabalho de maio de 2026, ainda sem revisão por pares registrada, e as vidas salvas saem de uma simulação. O que é medido, e não simulado, é o ciclo de esforço.

**Para o custo de nuvem, a tradução é direta.** Conferência automática diária continua fixa, porque máquina não relaxa. A conferência feita por gente sobre o trabalho de gente, como "as etiquetas estão certas?", rende mais com uma parte sorteada. Sorteie cinco recursos por semana, de qualquer time. Se 5% estiverem errados, cinco sorteados acham algum erro em 23% das semanas, e vinte acham em 64%. Diga a todos que o sorteio existe, e nunca use o resultado contra uma pessoa.

# quebre
## Um campo em branco, um ano, e a exclusão sem aviso
A regra dos 5% da Trigal quase desligou a folha de pagamento. Em maio de 2024, um caso real foi mais longe. O Google Cloud publicou o relato do incidente com um cliente da Austrália [@gcve2024].

No começo de 2023, operadores do fornecedor usaram uma ferramenta interna para criar o ambiente do cliente. Um parâmetro ficou em branco. O sistema preencheu o vazio com um valor que ninguém conhecia: prazo fixo de um ano, com exclusão automática no fim. Um ano depois, o ambiente foi apagado. O cliente não recebeu aviso, porque o aviso existia para exclusões pedidas pelo cliente, e aquela não era uma.

Leia o caso com as seis peças da rotina. Havia ação automática e havia ritmo. Faltavam o dono, que não sabia do prazo, e a saída, que seria o aviso. A recuperação levou dias de trabalho contínuo das duas equipes. As cópias de segurança guardadas em outro serviço sobreviveram e foram decisivas [@gcve2024].

Três lições para quem desliga recursos por regra:

- **Vencimento é um pedido de confirmação, e não uma ordem de exclusão.** Quando a data chega, pare o recurso. Apague depois de um período de espera, com outro aviso.
- **O aviso precisa valer para todo caminho.** Ali ele só cobria um deles, e o acidente veio pelo outro.
- **Campo vazio precisa ser erro.** Um valor padrão que ninguém conhece é uma decisão tomada por ninguém.

O relato foi escrito pela empresa que errou. Ele diz que o caso foi isolado, e não temos como conferir. O que ele admite contra o próprio interesse, o campo em branco e a falta de aviso, merece mais crédito do que os elogios que faz a si mesmo.

## Quando quem mede ajusta o próprio alarme
A rotina da Lei de Responsabilidade Fiscal tem um sensor, a despesa com pessoal, e um vigia, o Tribunal de Contas. Um artigo de 2020 examinou como os próprios tribunais mediam o gasto **deles**. Cada um interpretava o que entra na conta. Pela regra do manual do Tesouro Nacional, cinco tribunais estaduais teriam passado do máximo em 2018, e quatro teriam chegado ao limite prudencial. Pelas próprias contas, isso não aparecia [@teixeira2020, p. 1747, 1755]. O autor nota que há incentivo para manter a divergência, porque ela amplia a margem de quem mede [@teixeira2020, p. 1754].

Nenhum gatilho falhou. O número que chega ao gatilho é que foi negociado antes. Na nuvem, isso acontece sem má-fé: "esse custo é da plataforma", "esse mês teve um teste grande, tira da conta", "migração não vale". Cada exclusão tem um argumento. Juntas, elas desligam o alarme.

A defesa cabe em uma linha do relatório. Mostre sempre dois números: o que a regra usa e o total da fatura. A diferença entre eles é um indicador também, e quando ela cresce, a conversa é sobre ela.

Outro efeito da mesma lei apareceu do lado de baixo. A maioria dos municípios gastava com pessoal menos do que o teto. Estudos citados em um artigo de 2025 registram que, depois da lei, esse gasto tendeu a crescer justamente em quem estava abaixo, e o ajuste caiu sobre investimentos [@pacheco2025, p. 2]. **Um teto alto pode ser lido como permissão.** Se o orçamento de um time é 10.000 e ele gasta 6.000, um painel verde diz "sobram 4.000". Mostre a tendência ao lado do limite.

## O aviso que toca tanto que some
A parte "Preveja" mostrou a conta. A vida real tem retrato.

Pesquisadores estudaram mais de 4 milhões de alertas de dois anos na nuvem da Huawei, vindos de 2.010 regras, e ouviram 18 pessoas que faziam plantão. Em uma manhã de tempestade, das 7h às 11h59, houve 2.751 alertas. Um único aviso, do nível mais baixo de gravidade, respondia por cerca de 30% do total de cada hora [@yang2022, p. 4-5]. Entre as pessoas ouvidas, 72% viam impacto alto nas regras impróprias ou velhas. E 78% achavam limitada a ajuda dos roteiros escritos, inclusive todas as que tinham mais de três anos de casa [@yang2022, p. 5-6].

O estudo fala de falhas, e não de custo. O mecanismo é o mesmo. Uma regra é criada depois de um susto, ninguém a aposenta, e o conjunto vira ruído. Os autores observam também que as regras de prevenção existiam e não eram seguidas à risca [@yang2022, p. 7].

Na medicina, o fenômeno tem nome: fadiga de alarmes. Em uma unidade coronariana de um hospital público brasileiro, pesquisadoras e pesquisadores contaram 426 alarmes em 40 horas de observação, 10,6 por hora. O achado mais inquietante é outro. O alarme de arritmia, que importa muito para quem está ali, estava ligado em 20% dos pacientes do dia e em 46% dos da noite [@bridi2014]. A equipe convivia com muito som e pouco sinal. Silenciar foi a defesa possível, e ela levou junto o aviso importante. É uma unidade só, com observação em cinco leitos.

Por isso toda regra de aviso precisa de **certidão de nascimento e de óbito**: quem criou, por qual decisão, e em que condição ela sai. Uma medida serve para a faxina: de cada dez disparos, quantos viraram ação? Abaixo de três, a regra é candidata a sair, a mudar de limite ou a virar uma linha no relatório semanal. O corte de três é sugestão da aula.

## Reagir a cada oscilação dobra a oscilação
Há uma falha oposta à do aviso ignorado: levar cada aviso a sério demais. O gasto de um dia veio 8% acima do normal, e alguém corta 8% da capacidade. No dia seguinte vem 6% abaixo, e a pessoa devolve 6%. Parece zelo.

W. Edwards Deming demonstrava o erro com um funil e uma bolinha, que se solta sobre um alvo. Quem move o funil depois de cada queda, para compensar o último erro, espalha mais a bolinha do que quem deixa o funil parado. Ele chamava isso de adulterar o processo: agir sobre o acaso como se fosse causa [@reshef2005]. Dá para provar quanto se perde.

::: teorema Corrigir o acaso
Um gasto oscila ao acaso em torno do alvo, sem tendência: no dia $t$, o desvio é $\varepsilon_t$, independente, com variância $\sigma^2$. Se a cada dia alguém compensa por inteiro o desvio que acabou de ver, a variância do resultado passa a ser $2\sigma^2$.
:::

::: demonstracao
Seja $a_t$ o ajuste acumulado e $x_t = a_t + \varepsilon_t$ o resultado. A pessoa faz $a_{t+1} = a_t - x_t = -\varepsilon_t$. Então $x_{t+1} = \varepsilon_{t+1} - \varepsilon_t$, e a variância da diferença de dois termos independentes é $\sigma^2 + \sigma^2$.
:::

O dobro da variância é 41% a mais de oscilação típica, criada por quem queria reduzi-la. O resultado vale para acaso puro. Se houver tendência ou causa, corrigir é o certo. Por isso o primeiro trabalho é separar um do outro, com o método de [aula:controle].

Na rotina semanal, a regra prática é barata: **ninguém muda limite nem capacidade por causa de um ponto.** Dois ou três na mesma direção abrem conversa.

## A pessoa que sobra depois da automação
Automatizar a conferência libera gente. Libera para quê? Lisanne Bainbridge fez a pergunta em 1983, sobre usinas e cabines de avião, e encontrou uma ironia. Quem projeta a automação tira das pessoas o que sabe automatizar, e deixa com elas o que não soube: um punhado de tarefas sem relação entre si, quase sempre as mais difíceis [@bainbridge1983, p. 775].

Dois efeitos que ela descreve aparecem em custo. A habilidade se perde sem uso: quem nunca mais procurou uma máquina esquecida não saberá procurar no dia em que o programa parar. E vigiar algo que quase nunca falha é tarefa para a qual as pessoas são ruins, mesmo motivadas. Bainbridge cita estudos de vigilância em que a atenção não se sustentava por mais de meia hora [@bainbridge1983, p. 776].

Quem percebe que o programa de conferência parou? Ele falhou na terça, e a ausência de avisos parece boa notícia. **O programa precisa avisar que rodou, e não só o que achou.** "Conferi 400 recursos, nada a relatar" é uma linha por dia. O silêncio passa a ser o alarme. E uma vez por trimestre, alguém faz a conferência à mão. É a amostra que mantém a habilidade e mede o que o programa deixa passar.

## Dezembro existe em toda rotina anual
Uma rotina também cria comportamento na véspera do prazo. O orçamento que vence no fim do ano é o exemplo mais estudado.

Nos Estados Unidos, uma análise de 14,6 milhões de compras federais mostrou que a última semana do ano fiscal recebe quase cinco vezes o gasto de uma semana comum [@liebman2013, p. 2]. Em tecnologia, 12,3% do gasto do ano caía nela. Entre 686 grandes projetos de tecnologia, os que nasceram nessa semana tinham de 2,2 a 5,6 vezes mais chance de receber nota de qualidade mais baixa [@liebman2013, p. 3]. O único departamento que podia guardar a sobra de tecnologia para o ano seguinte não mostrava nem o pico nem a queda, embora os autores avisem que é um caso só, com poucos contratos [@liebman2013, p. 3].

O Brasil tem a sua versão. Um estudo publicado em 2026 acompanhou 321 unidades do governo federal, de 2014 a 2024. Encontrou associação entre empenhos feitos no fim do exercício e restos a pagar cancelados depois: dinheiro reservado às pressas que não virou nada [@limafilho2026]. Associação, e não prova de causa.

A lógica cabe em qualquer empresa. Se a sobra some, gastar vira a opção racional, e se o orçamento do ano que vem depende do gasto deste, economizar pune. Quem opera custo de nuvem encontra isso em novembro, no pedido de "aproveitar a verba". Duas saídas saem do estudo: deixar parte da sobra passar adiante, e não descontá-la do ano seguinte. O modelo dos autores estima que uma carência de três meses já renderia quase três quartos do ganho total [@liebman2013, p. 4]. É simulação, sobre outro tipo de gasto. A pergunta é boa em qualquer lugar: o que acontece aqui com quem gasta menos?

## Conferir funciona quando alguma coisa acontece depois
Mais conferência reduz desvio? Um experimento brasileiro respondeu com sorteio, o que é raro. Em 2009, a Controladoria-Geral da União sorteou 120 municípios e avisou os prefeitos por carta: 30 deles seriam auditados dali a um ano. A chance de auditoria subiu de cerca de 5% para 25% [@zamboni2018, p. 2-3].

Nas compras públicas, a parcela do dinheiro auditado envolvida em corrupção caiu cerca de 10 pontos percentuais, e a de processos com indícios, cerca de 15. Na qualidade do atendimento de saúde e nos critérios do programa de transferência de renda, os autores não encontraram efeito [@zamboni2018, p. 1]. A mesma carta, os mesmos municípios, a mesma chance de visita. A explicação que os autores propõem é a consequência: nas compras, a punição era maior e mais provável [@zamboni2018, p. 1-2].

Para custo, retire a palavra punição e fique com a estrutura. **Uma conferência sem consequência previsível não muda nada.** A consequência pode ser gentil e precisa ser certa: o recurso para na sexta, a exceção vence, a reunião decide. O relatório que todos recebem e ninguém responde é uma auditoria nos municípios, no assunto em que nada aconteceu.

O caso também adverte contra a extrapolação. Corrupção é ato escolhido, com ganho para quem faz. Uma máquina esquecida quase nunca é. Tratar esquecimento como infração leva as pessoas a esconder recursos, e o programa passa a enxergar menos.

## Bloquear tudo quando o dinheiro acaba
A fonte científica da parte curta descreve um serviço que põe em prática o limite automático. Ele acompanha o gasto de cada conta, avisa a 50%, 75%, 90% e 100% do orçamento e, no estouro, pode parar serviços da conta [@deochake2025]. O texto, ainda sem revisão por pares, apresenta o desenho e as fórmulas, e não traz medição de economia nem de paradas indevidas.

O próprio autor aponta a fraqueza entre os trabalhos futuros: a reação é fixa, e seria melhor distinguir um serviço crítico, para o qual caberia avisar ou reduzir o que não é essencial [@deochake2025]. É a tabela de certeza exigida da parte "Veja acontecer". Um estouro de orçamento é um fato sobre dinheiro. Ele não informa nada sobre qual recurso pode parar.

## O painel de custo também tem uma fatura
A conta de Bento incluiu o trabalho de revisar. Falta uma linha: quanto custa a própria ferramenta que vigia. Na prática da autora, essa linha fica **no painel**, ao lado do que ele ajudou a economizar.

Bento soma, com números inventados. O painel relê o gasto inteiro todo dia: 120 por mês. Um resumo vai por mensagem toda manhã a doze pessoas: 60. Ele gasta quatro horas por mês arrumando gráficos: 160. São 340. No trimestre, o que a equipe desligou por causa do painel valia 420 por mês. Sobram 80.

A ideia de limitar o controle pelo que ele protege é antiga. No Brasil, um decreto-lei de 1967 manda suprimir, na administração federal, os controles que forem puramente formais ou cujo custo seja evidentemente superior ao risco [@dl200, art. 14]. Repare em "evidentemente". A norma não pede uma conta fina, e deixa em aberto quem estima o risco.

Nilo não gosta do que vê. O painel nasceu do susto dele com a fatura, e cortar parece baixar a guarda. Bento também hesita, porque montou os gráficos e tem orgulho deles. Carmem faz uma pergunta para cada peça: **que decisão mudou por causa disto nos últimos três meses?**

| Peça | Decisão que mudou | Destino |
|---|---|---|
| Conferência automática diária, 30 por mês, fora desta conta | Sete recursos parados | Fica como está |
| Atualização diária dos gráficos | Nenhuma; a conversa é na terça | Passa a semanal: de 120 para 20 |
| Mensagem de toda manhã | Nenhuma; três pessoas a abrem | Passa a semanal: de 60 para 8 |
| Doze gráficos | Quatro foram usados | Ficam quatro; de 160 para 120 |

O painel passa a custar 148. A regra não é "menos controle": o que age depressa ficou diário, e o que só informa ganhou o ritmo da conversa. O que se perdeu existe. Se algo estranho aparecer na quarta, os gráficos só o mostram na terça seguinte, e Nilo pediu que isso ficasse escrito.

::: limite Quando a economia não aparece
Um controle que evita um desastre raro parece inútil todos os meses em que nada acontece. A pergunta de Carmem serve para telas e relatórios. Para cota de emergência, cópia de segurança ou exigência de lei, pergunte outra coisa: quanto custaria o dia em que ele faltasse?
:::

### A lista do que pode ficar ligado
Duas regras curtas acham boa parte do desperdício: o que ficou ligado quase a semana toda e o que **ninguém reconhece**. Elas têm um defeito. Acusam todo dia, com a mesma força, o que está ligado por um bom motivo.

O medidor da câmara fria da Trigal roda 168 horas por semana, e deve rodar: se a massa descongela, a padaria perde o dia. Aline cuida dele. Ela recebeu o aviso por onze semanas e, a partir da sexta semana, parou de abrir a mensagem. Na décima primeira semana, a mesma mensagem trazia um segundo item no nome dela, um ambiente de teste de verdade esquecido.

"Vocês me avisam de uma coisa que eu já respondi", diz Aline. "Eu preciso que a lista seja completa", responde Nilo. A saída é uma segunda lista, curta: **os aceitos**. Cada linha tem motivo, quem responde, um teto de gasto e uma data. O medidor entra com teto de 45 por dia. Enquanto respeitar o teto, some dos avisos e continua no total. Se passar de 45, volta, porque um motivo antigo não explica um gasto novo.

O recurso que ninguém reconhece segue outro caminho. Bento pergunta no canal comum, espera uma semana, para sem apagar e espera mais duas. Ele escreve "sem dono conhecido", e não "abandonado": às vezes a dona está de licença. Uma lista de aceitos também tem preço. Se crescer sem que ninguém a releia, vira o esconderijo do desperdício. O teto e a data são a defesa.

::: exercicio Corte um controle sem desligar a vigilância
Uma biblioteca confere, item por item, a mochila de todo mundo na saída. São duas pessoas por turno. No ano passado, os livros perdidos somaram o equivalente a três dias desse trabalho. Diga o que você cortaria, o que manteria e o que diria a quem criou a regra depois de um furto.
:::
::: solucao
O controle custa muito mais do que os livros perdidos, e ainda trata todos como suspeitos. Mantenha uma proteção para o acervo raro, que não se compra de novo, e conte as perdas a cada mês. Troque a revista por um contador na porta ou pelo registro no balcão. A quem criou a regra: "ela respondeu a um furto real. Vou deixar escrito o número que nos faria voltar a ela. Que número você poria?".

**Correção, de 0 a 5.** Compara os dois custos (1). Separa a perda pequena da que não tem volta (2). Define o sinal que traria o controle de volta (1). Reconhece o motivo de quem criou (1).
:::

**Um degrau acima.** Quem é principal põe um custo e uma data de saída em todo controle que propõe, a começar pelos seus. Uma diretora sabe que controles nascem de sustos e que ninguém ganha crédito por retirá-los. Ela assume a retirada em nome próprio, para que Bento não responda sozinho se o susto voltar.

## Quem perde com a rotina
**Quem trabalha fora do horário padrão.** "Desligar às 20h" supõe que ninguém estude, cuide de filhos à tarde ou more em outro fuso. A pessoa que rende melhor à noite encontra o ambiente apagado e a obrigação de pedir. Deixe cada dono escolher a janela, e desligue por falta de uso, e não por relógio.

**Quem herdou.** O aviso vai para a última pessoa que mexeu. Ela não criou, não sabe o que é e agora responde por aquilo. Um dono é quem aceitou ser dono.

**Quem recebe a decisão difícil às 18h de sexta.** Automatizar o aviso é barato, e a ansiedade vai junto. Avisos de custo não acordam ninguém: quase nenhum deles piora em uma noite. Reserve o plantão para o acidente de aceleração.

**Quem aparece em toda lista.** Times de dados e de teste geram mais avisos porque criam e destroem mais. Uma contagem por time, sem dividir pelo que cada um cria, pinta de descuidado quem mais experimenta.

**Quem é observado.** Um registro de quem ligou o quê, a que horas, é também um registro de jornada. Ele nasceu para achar recurso e pode virar controle de pessoas. Escreva a finalidade, guarde pouco tempo e leia [aula:dadospessoastime] antes de cruzar com qualquer avaliação.

## O que a evidência sustenta
| Afirmação | O que existe | Confiança |
|---|---|---|
| o fundo da curva de custo é plano | prova, dentro das hipóteses | alta no modelo |
| automatizar limites reduz folga | observação em escala, em uma empresa | média, contada por quem fez |
| aviso a muita gente recebe menos resposta | um experimento com 400 pessoas e metanálise do efeito geral | média |
| excesso de aviso faz ignorar aviso | estudos em nuvem e hospitais, descritivos | média |
| conferência imprevisível rende mais esforço | ciclo medido; ganho simulado | média, em outro setor |
| conferir muda o que tem consequência | experimento com sorteio, no Brasil | alta ali, por analogia aqui |
| rotina semanal de FinOps reduz custo | não encontramos estudo com comparação nesta busca | nenhuma |

A última linha deve ficar na parede. A rotina que esta aula recomenda se apoia em conta e em analogia. Meça a sua.

# agora
## Uma ficha por rotina, preenchida
Copie a ficha e faça uma para cada controle que já existe. O exemplo é da Trigal.

| Campo | Preenchido | De onde vem o campo |
|---|---|---|
| decisão que ela serve | desligar recurso de teste esquecido | sem decisão, corte a rotina |
| sinal | sem uso por sete dias seguidos | sinal que dura reduz alarme falso |
| ritmo | todo dia, às 9h | o dado muda uma vez por dia |
| limite | qualquer gasto acima de 5 por dia | abaixo disso, a conferência custa mais |
| dono | quem está na etiqueta; Aline na falta | um nome recebe mais resposta do que doze |
| ação | parar na sexta às 18h, se não houver resposta | parar é reversível, apagar não |
| saída | responder *manter*, com motivo; vale 90 dias | exceção sem data é estoque |
| prova de vida | "conferi 400 recursos" todo dia | silêncio não pode parecer sucesso |
| medida da rotina | disparos que viraram ação, dias até a ação | abaixo de 3 em 10, rever |
| fim | dois meses sem nenhum esquecimento | rotina também se aposenta |

Se um campo ficar vazio, você achou o conserto. O mais comum de faltar é o último.

## Um plano de quatro semanas
**Semana 1: observar.** Liste o que foi esquecido no último mês, há quantos dias e quanto custava. Anote em que dia da semana nasceu. Nenhuma ação.

**Semana 2: simular.** O programa roda e escreve "eu teria parado estes". Leia a lista com os donos. Cada engano vira ajuste no sinal ou no ambiente.

**Semana 3: avisar.** O aviso vai a um dono e uma substituta, com ação pronta e prazo. Meça os dias até a resposta.

**Semana 4: agir no que é barato.** Só em teste, só parando, com volta em um clique. Produção continua recebendo aviso.

Depois disso, marque a primeira terça de vinte minutos. A pauta sai da tabela de "O encontro de terça visto por dentro".

**Quando não montar rotina.** Se a conta inteira custa menos do que o tempo de montar, uma olhada por mês com um lembrete no calendário resolve. Se os esquecimentos vêm todos de um mesmo molde sem etiqueta, conserte o molde. Se ninguém tem autoridade para desligar nada, resolva primeiro a autoridade.

## Quatro mensagens, e o que muda entre elas
| Mensagem | O que acontece |
|---|---|
| "A conta de nuvem está alta. Atenção, equipe." | nada, e a próxima será lida com menos cuidado |
| "Há 11 recursos ociosos. Lista no painel." | alguém abre, talvez |
| "Bento, `teste-pascoa` está parado há 7 dias, 30 por dia. É seu?" | Bento responde, e o recurso continua ligado |
| "Bento, `teste-pascoa` está parado há 7 dias, 30 por dia. Paro na sexta, 18h. Responda *manter* para mais 90 dias." | o recurso para, ou ganha uma razão com data |

A quarta tem sete informações em três frases: quem, qual, há quanto tempo, quanto custa, o que vai acontecer, quando e como impedir.

## Exercícios, do básico à qualificação
::: exercicio 1. Falta qual peça?
Diga a peça que falta em cada controle. (a) Um painel de custo por time, atualizado todo dia, que todos podem abrir. (b) Um alerta a 100% do orçamento, enviado à lista `todos@`. (c) Uma regra que apaga ambientes de teste com mais de 30 dias.
:::
::: solucao
(a) Limite, dono e ação. Existe sinal e existe ritmo do dado, e ninguém tem o que fazer com eles.
(b) Dono e ação. E o limite chega tarde: com o atraso do dado, a 100% o dinheiro já foi.
(c) Saída e dono. Falta aviso antes e falta um jeito de manter. Trocar "apaga" por "para, e apaga depois de duas semanas" reduz o preço do engano.
:::

::: exercicio 2. Qual ritmo?
Outra rede tem três esquecimentos por mês, a 20 por dia cada um. Uma revisão custa 90. (a) Qual é o melhor intervalo? (b) Quanto se perde ao escolher semana ou quinzena? (c) A revisora enxerga metade do que existe. O que muda?
:::
::: solucao
(a) Vazam $3/30 \times 20 = 2$ por dia, a cada dia. Com $q=1$, $T^* = \sqrt{90/(2 \times 0{,}5)} = 9{,}5$ dias, ao custo de 569 por mês.
(b) Semana: $30 \times (90/7 + 7) = 596$. Quinzena: $30 \times (90/15 + 15) = 630$. São 5% e 11% a mais. As duas são defensáveis, e a agenda decide.
(c) $T^* = \sqrt{90/(2 \times 1{,}5)} = 5{,}5$ dias. Antes de dobrar as revisões, pergunte por que ela não vê. Se for falta de lista, a lista é mais barata.
:::

::: exercicio 3. Vale trocar o detector?
São 1.000 recursos, 5 esquecidos. O detector A acha 90% deles e acusa 2% dos bons. O detector B exige três dias seguidos de sinal: acha 80% e acusa 0,1%. Qual você escolhe, e o que precisa saber para decidir?
:::
::: solucao
A: 4,5 verdadeiros e 19,9 falsos, 18% de acerto. B: 4 verdadeiros e 1 falso, 80%.
B perde meio esquecimento por rodada e espera três dias a mais. Com 30 por dia, os três dias custam 90 por recurso, ou 360 no lote de quatro. A gasta a atenção de quem investiga 20 enganos. Se cada engano custa mais do que cerca de 20 em tempo, B ganha já na primeira rodada. E, com A, as pessoas aprendem a ignorar, o que não está na conta.
O que falta saber: quanto custa investigar um aviso, e se os cinco esquecidos são sempre os mesmos.
:::

::: exercicio 4. A regra de espera sob ataque
Religar custa $B$, ficar parado custa $h$ por hora. Uma colega propõe esperar o dobro, $2B/h$, "por segurança". Qual é a garantia dessa regra? Em que padrão de uso ela é melhor do que a regra de $B/h$?
:::
::: solucao
No pior caso, a pausa acaba logo depois de $2B/h$. A regra paga $2B + B = 3B$, e o ideal é $B$. A garantia piora de 2 para 3.
Ela ganha quando muitas pausas duram entre $B/h$ e $2B/h$. Nelas, a regra curta paga $2B$, e a longa paga entre $B$ e $2B$. Se as medições mostram esse padrão, use-o. A garantia de pior caso serve para quem ainda não mediu.
:::

::: exercicio 5. Prova de qualificação: a rede de cinemas Lume
Caso fictício, com dados que brigam. A Lume gasta 900 mil por mês em nuvem. Um programa diário aponta recursos ociosos: 130 avisos por semana, enviados a um canal com 60 pessoas. Em média, 12 por semana levam alguém a desligar algo, seis dias depois do aviso, e cada recurso custa 45 por dia. A diretora financeira quer conferência de hora em hora e desligamento automático de tudo o que tiver uso abaixo de 5%. A operação lembra que, em março, uma regra parecida parou o fechamento do mês em duas salas de máquinas, e pede o fim da automação. Há 48 exceções abertas, 31 sem data. O orçamento do ano tem sobra de 1,1 milhão, e em novembro o time de dados pede para usá-la antes que suma. O fornecedor informa que o dado de custo se atualiza uma vez por dia. Escreva, em uma página, a rotina que você proporia.
:::
::: solucao
**O que os números dizem.** Só 9% dos avisos viram ação. A espera custa $12 \times 6 \times 45 = 3.240$ por semana. Conferir de hora em hora economizaria, no máximo, meio dia por recurso, $12 \times 0{,}5 \times 45 = 270$, e nem isso, porque o dado muda uma vez por dia. Levar a resposta de seis dias para um vale 2.700 por semana. A diretora quer mexer no relógio errado.

**Os dois extremos falham.** Desligar tudo abaixo de 5% age com 9% de acerto, e o caso de março mostra o preço. Acabar com a automação devolve a tarefa a quem não tem tempo.

**Resposta defensável A: consertar o aviso primeiro.** Um dono e uma substituta por aviso, com ação pronta. Sinal de sete dias, incluindo o fechamento do mês. Desligamento automático só em teste, só parando, depois de duas semanas de simulação. As 31 exceções sem data recebem 90 dias e vencem em lotes de oito por semana, para caber na reunião.

**Resposta defensável B: consertar a origem.** Se a maior parte dos 118 avisos sem ação vier de recursos sem dono, o aviso pessoal não tem destinatário. Então o primeiro mês vai para dar dono, e a regra de criação passa a exigi-lo. Vence se a lista de avisos, aberta e contada, mostrar a etiqueta vazia na maioria.

**A sobra.** Recusar a compra apressada e pedir à diretora duas garantias: parte da sobra passa para o ano seguinte, e o orçamento de quem economizou não encolhe por isso. Sem a segunda, a primeira não muda o comportamento.

| Critério | Pontos |
|---|---|
| mostra com conta que a espera pesa mais do que a frequência | 2 |
| usa o dado diário para recusar a conferência por hora | 1 |
| trata os 9% como taxa de acerto, e tira a consequência para a automação | 2 |
| separa ambiente e reversibilidade antes de automatizar | 2 |
| dá data às exceções em um ritmo que a equipe aguenta | 1 |
| responde à sobra com incentivo, e não com sermão | 1 |
| diz que dado faria mudar de A para B | 1 |

Perde pontos quem escolhe um lado entre finanças e operação sem usar os números. Uma terceira resposta pode tirar nota inteira, se trouxer a conta.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Um aviso com nome, prazo e ação por omissão encurta o tempo até o desligamento, em comparação com o aviso ao grupo?

**Método.** A cada recurso ocioso de teste, sorteie um de três formatos: grupo; dono, sem ação; dono, com parada na sexta. Meça os dias até a decisão. Compare com análise de sobrevivência, porque alguns casos não terminam no período.

**A conta antes.** Suponha 40% de resposta em três dias no formato de grupo e que você queira enxergar uma subida para 60%. Com 80% de chance de detectar e 5% de erro, são cerca de 97 avisos por formato. Uma empresa com 25 avisos por semana junta isso em três meses.

**Dado secundário, e o mais importante.** Quantas paradas foram enganos, e quanto custou cada volta.

**Ameaças à validade.** A mesma pessoa recebe formatos diferentes e aprende. Sorteie por pessoa, e não por aviso, se houver gente suficiente. O período de festas muda o uso. O programa de aviso pode mudar no meio.

**Ética.** Quem recebe os avisos sabe do estudo, e nenhum tempo individual de resposta sai do grupo de pesquisa.

# lembrar
## O debate: máquina que age ou máquina que avisa?
::: debate A favor de agir
O caso do Google mostra o que acontece quando depende de gente: 334 ajustes por mês em 10 mil serviços. A intenção existia, e o tempo não. Com simulação, exceção e volta, a máquina erra menos do que a ausência.
:::

::: debate A favor de avisar
O caso do ambiente apagado mostra o que acontece quando ninguém sabe que a regra existe. O aviso custa atenção e preserva o entendimento. Uma equipe que nunca decide deixa de saber decidir.
:::

A posição desta aula: a pergunta está mal dividida. A máquina age onde você consegue escrever o pior caso e ele é pequeno. Avisa onde o pior caso é grande. E, em todo lugar, conta que rodou. O trabalho da equipe é aumentar a primeira área, tornando mais ações reversíveis, em vez de exigir certeza do detector.

## O que ainda não se sabe
::: aberto Qual conferência de custo pode ser imprevisível?
**Por que está aberto.** O estudo das casas de repouso é, segundo quem o escreveu, o primeiro a medir a previsibilidade das inspeções [@gandhi2026, p. 4]. Em custo de tecnologia, não encontramos nada parecido nesta busca.
**Como investigar.** Sortear semanas de conferência de etiquetas em alguns times e manter data fixa em outros. Medir a qualidade das etiquetas todo dia, por programa.
**Ameaça.** Os times conversam. A novidade do sorteio pode mudar o comportamento por algumas semanas, e só.
**O que mudaria a conclusão.** Se a qualidade não oscila nem com data fixa, não há relaxamento a corrigir, e o sorteio é complicação sem ganho.
:::

::: aberto Como medir a qualidade de um aviso sem perguntar a quem o recebe?
**Por que está aberto.** O estudo da Huawei propõe como trabalho futuro avaliar alertas de modo automático, por três qualidades: o quanto indicam, a precisão e se dá para agir [@yang2022, p. 1, 7].
**Como investigar.** Ligar cada aviso de custo ao que aconteceu com o recurso nos 14 dias seguintes, sem depender de alguém marcar "resolvido".
**Ameaça.** Um recurso pode ser desligado por outro motivo. Compare com recursos parecidos que não geraram aviso.
:::

::: aberto Quanto da economia é da rotina e quanto é da novidade?
**Por que está aberto.** Os dados de permanência que temos vêm de energia e de fábricas, tratados em [aula:finops] e [aula:crawl]. O caso do Google acompanha poucos meses antes e depois da mudança.
**Como investigar.** Retirar a rotina de alguns times por um trimestre, com acordo deles, e ver em quanto tempo os esquecimentos voltam.
**Ameaça.** A automação deixa restos, como moldes corrigidos, que continuam trabalhando depois que a rotina sai. Isso é resultado, e não erro.
:::

## Perguntas para a segunda-feira
1. De todos os avisos de custo do mês passado, quantos viraram ação?
2. Quantos dias passam entre o aviso e a decisão?
3. Quem perceberia, e quando, se o programa de conferência parasse hoje?
4. Quantas exceções estão abertas sem data?
5. Qual foi a última regra que aposentamos?

Se você só puder fazer uma, faça a segunda. É a que mais costuma valer dinheiro.

## Quatro ideias para levar
**O atraso tem três partes.** Do dado, da conferência e da resposta. Meça as três antes de mexer na do meio.

**O fundo é plano.** Acerte a ordem de grandeza do ritmo e use o resto da discussão para escolher quem estará na sala.

**Reversível antes de preciso.** Tornar o erro barato libera mais automação do que tornar o detector melhor.

**Rotina também envelhece.** Regra, aviso, exceção e reunião precisam de uma data em que alguém pergunta se ainda servem.
