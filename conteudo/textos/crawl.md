# ideia
## O que o texto oficial diz, e o que quase todo mundo ouviu
A página da FinOps Foundation sobre maturidade descreve três níveis, engatinhar, andar e correr, e faz três afirmações que costumam se perder no caminho [@fofmaturidade]:

- o nível vale por **capacidade**, e cada uma pode estar em um ponto diferente;
- a meta de uma organização **nunca deveria ser** correr em tudo;
- subir um nível em uma capacidade que já cumpre o que se espera dela pode não trazer benefício nenhum.

O exemplo da página é claro. Uma empresa que detecta bem os poucos picos de custo que tem deveria investir em outra coisa. A Microsoft, que segue o mesmo método, diz algo parecido: importa menos o nível global e mais o progresso em cada objetivo [@msfinops].

O que se ouve em reuniões é outra história. "Estamos no nível dois, e a meta do ano é o três." A frase transforma um vocabulário em uma escada. Esta aula explica por que a escada é uma imagem ruim, quando ela ainda ajuda e o que pôr no lugar.

::: definicao Capacidade e nível
**Capacidade** é algo que a organização consegue fazer de novo, com resultado parecido, mesmo quando muda a pessoa. Alocar custo é uma capacidade. Um relatório feito por alguém que saiu de férias não é.
**Nível** é um rótulo em ordem, dado a uma capacidade por comparação com uma descrição. Ele diz *antes* e *depois*. Ele não diz *quanto*.
:::

## Três níveis que medem quatro coisas ao mesmo tempo
Leia a descrição oficial de cada nível e separe o que está misturado nela [@fofmaturidade]:

| O que varia | Engatinhar | Andar | Correr |
|---|---|---|---|
| quem segue | nem todos os times grandes | a organização | todos os times |
| ferramenta | pouca | automação cobre a maior parte | automação é o caminho preferido |
| casos difíceis | não aparecem | conhecidos, com esforço estimado | em tratamento |
| altura da meta | básica | média a alta | muito alta |

São quatro eixos comprimidos em um. Uma empresa pequena pode ter **todos** os times seguindo uma regra feita **à mão**, com meta básica. Em que nível ela está? O texto não responde, porque supõe que os quatro sobem juntos. Quando eles se separam, duas pessoas honestas dão notas diferentes, e a parte "Quebre de propósito" mostra que isso acontece até com avaliadores treinados.

Os números que acompanham os níveis são amostras da comunidade: alocar 50%, 80% ou mais de 90% do gasto; errar a previsão em 20%, 15% ou 12% [@fofmaturidade]. A página não apresenta estudo que ligue essas marcas a um resultado. Trate-as como o que são, uma conversa entre praticantes que ficou registrada. A parte "Linha por linha" mostra como tirar a sua própria marca de uma pergunta.

## O mesmo nome, em lugares diferentes
Falta um quinto eixo, que o texto trata à parte: o **escopo**. A prática pode cobrir nuvem pública, centro de dados próprio, software por assinatura e serviços, e cada empresa escolhe o recorte [@msfinops]. Uma capacidade tem nível *em um escopo*, e não em geral.

Uma empresa pode ligar cada máquina virtual a um dono, sozinha, toda noite, e não saber quem gastou o que em modelos de linguagem. Perguntar "qual é o nível da nossa alocação?" força uma resposta falsa. As duas respostas verdadeiras são "automático nas máquinas" e "manual nos modelos".

O escopo explica também por que empresas parecem regredir. Elas não desaprenderam. Compraram uma tecnologia nova, e a parte conhecida ficou menor dentro do total. Uma alocação de 85% cai para 70% no mês em que um serviço sem etiqueta passa a pesar. Antes de procurar culpados, separe a conta por escopo.

## Uma ideia de 1973 com roupa nova
Dar estágios ao crescimento é um hábito antigo da área. Richard Nolan propôs nos anos 1970 que a computação nas empresas crescia em estágios, e que as mudanças do orçamento indicavam a passagem de um para o outro. Em uma década, o modelo foi de uma teoria simples a uma descrição detalhada de seis estágios [@king1984].

Em maio de 1984, a mesma revista publicou dois artigos contra ele. King e Kraemer examinaram a lógica e concluíram que o modelo era *evolucionista*: supõe a direção do crescimento e um ponto de chegada, em vez de demonstrá-los [@king1984]. Benbasat, Dexter, Drury e Goldstein juntaram sete estudos empíricos feitos em seis anos e escreveram que a evidência acumulada punha em grande dúvida a hipótese dos estágios [@benbasat1984].

O modelo caiu e o formato sobreviveu. Passou pela qualidade industrial, chegou ao desenvolvimento de software com o CMM e de lá se espalhou. Uma tese de doutorado de Copenhague, de 2018, resume o estado do assunto: modelos de maturidade são muito aceitos e aplicados, e são criticados por falta de base teórica, de rigor, de validação empírica e por ignorar que há mais de um caminho [@lasrado2018, p. iv]. O FinOps herdou o formato, e herdou a crítica com ele.

## Três usos que pedem provas diferentes
Um modelo de maturidade pode servir para três coisas, e a literatura as separa [@smajli2024]:

**Descrever.** "Hoje fazemos alocação assim." Pede uma régua que duas pessoas leiam do mesmo jeito.

**Comparar.** "Estamos melhor do que no ano passado, ou do que a concorrente." Pede, além disso, que os números signifiquem a mesma coisa nos dois lugares.

**Prescrever.** "O próximo passo é este." Pede muito mais: saber o que causa o quê, quanto custa e quando parar.

Uma revisão de dez modelos de maturidade de processos encontrou bom atendimento do primeiro uso e quase nenhum do terceiro. Eles orientam pouco sobre que nível desejar e como melhorar [@roglinger2012]. Doze anos depois, uma revisão de 47 estudos ainda apontava a falta de método de melhoria e de evidência econômica [@smajli2024].

Esse é o buraco que esta aula tenta tapar no caso de FinOps. O modelo oficial descreve. A escolha do próximo passo precisa vir de outro lugar, e a proposta é que venha da **decisão parada**.

## Vizinhas que não são a mesma coisa
**Fase** diz em que momento de um trabalho se está: ver, otimizar, operar. Está em [aula:finops]. Uma capacidade no nível mais alto continua passando pelas três fases.

**Prioridade** ordena trabalhos que competem. Nível não é prioridade: a pior nota pode ser a menos urgente. As contas de valor e atraso estão em [aula:wsjf].

**Auditoria** verifica se uma regra foi cumprida. Uma avaliação de maturidade usada como auditoria deixa de receber respostas sinceras, tema de [aula:goodhart].

# imagine
## Onde a piscina ajuda
A piscina acerta em duas coisas. Cada estilo tem a sua profundidade, e ninguém tira a média dos estilos para dizer se uma pessoa nada bem. E existe o objetivo de fora, atravessar com segurança, que diz quando parar de treinar.

Ela acerta também em algo menos visível. Quem usa a prancha no peito e nada bem de costas não está atrasada. Tem um **perfil**. Perfis se comparam com cuidado, e às vezes não se comparam: uma pessoa que nada longe de costas e outra que nada rápido de peito não estão em ordem.

## Onde ela engana
**A piscina tem uma direção só.** O fundo fica sempre do mesmo lado. Em uma empresa, chegar à alocação boa pode vir de separar contas, de etiquetar recursos ou de encerrar metade dos sistemas. São caminhos, e a imagem de uma rampa os apaga.

**Quem aprende a nadar não desaprende.** Uma empresa desaprende. A pessoa que cuidava da regra muda de área, e seis meses depois as etiquetas estão vazias. A parte "Quebre de propósito" traz um experimento que mediu isso.

**A professora é a mesma.** Quem avalia o nado está na borda, olhando. Nas empresas, quem se avalia costuma ser quem nada.

**A palavra engatinhar julga.** Ela faz a primeira etapa parecer coisa de bebê. Para muitas organizações, o nível de entrada é o lugar certo para ficar, e chamá-lo de infância empurra para cima quem não precisa subir. Nas suas reuniões, experimente "manual, combinado, automático". O sentido fica, e a vergonha sai.

# preveja
## A resposta "ainda não" depende de um número
O caso manda esperar pela alocação antes de comprar o desconto. É a resposta de quase todo material sobre o assunto, e o argumento é bom. Ele também pode estar errado. Vamos achar a fronteira.

Suponha um compromisso de um ano. Se o uso continuar, ele rende 120 por mês, 1.440 no ano. Se o uso cair, a rede paga por algo que não usa e perde 200 por mês, 2.400 no ano. Seja $p$ a chance de o uso continuar. A perda de 200 é inventada, como o resto.

**Comprar já** vale $1440\,p - 2400\,(1-p)$.

**Alocar primeiro** gasta três meses. Depois a rede sabe se o uso continua, compra só quando ele continua, e aproveita os nove meses que restam do ano: $1080\,p$.

Iguale as duas e resolva:

$$ 1440p - 2400(1-p) = 1080p \;\Rightarrow\; 2760\,p = 2400 \;\Rightarrow\; p \approx 0{,}87 $$

| Chance de o uso continuar | Comprar já | Alocar primeiro | Melhor |
|---|---|---|---|
| 70% | 288 | 756 | alocar |
| 87% | 941 | 940 | empate |
| 95% | 1.248 | 1.026 | comprar já |

Com 95% de certeza, esperar custa dinheiro. O sistema que emite o diploma desde 2011 e vai emitir no ano que vem não precisa de uma prática de alocação madura para receber um compromisso. A regra "aloque antes" resume bem o caso em que ninguém sabe, e atrapalha no caso em que alguém sabe.

A fronteira tem uma forma geral que cabe em um guardanapo. Seja $G$ o que se ganha comprando já quando o uso continua, $L$ o que se perde quando ele cai, e $G'$ o que se ganha esperando, quando continua. Comprar já vence quando

$$ p \;\ge\; \frac{L}{L + (G - G')} $$

Só entram dois números: a perda de errar, $L$, e o **preço da espera**, $G - G'$. No caso, 2.400 e 360. A perda é quase sete vezes o preço da espera, e por isso a fronteira é alta. Com um compromisso que se possa cancelar com multa de 360, os dois se igualam, e a fronteira desce para 50%. Negociar uma cláusula de saída muda a resposta mais do que melhorar a alocação.

A ideia geral é do **valor da informação**: uma capacidade que informa vale o quanto melhora a decisão, descontada a espera. Se nenhuma resposta possível mudaria o que você vai fazer, ela não vale nada. O raciocínio com adiar e escalonar continua em [aula:opcoes].

## O que as empresas fazem de fato
O caso diz que o desconto "depende" da alocação. Isso é uma recomendação, e não uma lei. O estudo com seis empresas da Indonésia permite conferir. Ele deu nota de 1 a 3 a sete práticas em cada uma [@manurung2026, p. 715]. Conte quantas chegaram ao nível 2:

| Prática | Empresas no nível 2, de 6 |
|---|---|
| desconto por compromisso | 6 |
| ajuste de tamanho | 6 |
| governança | 3 |
| alocação | 2 |
| orçamento | 2 |
| ferramentas | 2 |
| consciência de custo | 1 |

Quatro empresas compram desconto de modo organizado **sem** alocar custos. A ordem que se vê é quase o contrário da ordem que se ensina. Há duas leituras, e o estudo não escolhe entre elas.

A primeira: elas erram, e pagam por compromissos que não entendem. A segunda: elas começaram pelo que uma equipe consegue sozinha. Ajustar máquina e assinar compromisso não exige acordo com ninguém. Alocar exige conversar com todas as áreas. O caminho observado segue a **facilidade política**, e não a dependência lógica.

Guarde a distinção. *Depender para existir* é raro. *Depender para ser confiável* é comum. Confundir as duas faz a equipe esperar por permissão que não precisa pedir, ou correr com um número em que ninguém acredita.

## Erros de previsão que se repetem
**Escolher pelo maior valor.** Ignora a fila.

**Escolher pela pior nota.** Ignora se a nota trava alguma coisa.

**Contar tempo de projeto e esquecer tempo de acordo.** Etiquetar leva dias. Combinar o que é uma área leva semanas.

**Achar que o ganho do próximo nível é parecido com o do anterior.** Os dados que existem apontam para o contrário, como mostra a próxima parte.

# rodar
## A fila no papel: o valor de quem destrava
A reunião marcou a alocação como a única pronta. Acrescente ao caso uma quarta capacidade, sem dependência nenhuma: detectar anomalias, um mês de trabalho, 45 por mês de valor. Agora duas podem começar. Qual?

Uma regra comum divide o valor pelo tempo. Alocação dá $90/3 = 30$ por mês de trabalho. Anomalias dão 45. A regra manda começar pelas anomalias. Para conferir, teste todas as ordens possíveis e some o que a rede perde enquanto espera cada resposta. Os tempos são estimativas inventadas: alocação, 3 meses; desconto, 1; previsão, 2; anomalias, 1.

Tome a melhor ordem e faça a conta de uma vez. A alocação fica pronta no mês 3, e a rede perde $90 \times 3 = 270$ até lá. O desconto fica pronto no mês 4: $120 \times 4 = 480$. As anomalias, no mês 5: $45 \times 5 = 225$. A previsão, no mês 7: $40 \times 7 = 280$. Somando, $270 + 480 + 225 + 280 = 1.255$.

Quatro trabalhos dão 24 ordens. Só oito respeitam as dependências, com a alocação antes do desconto e da previsão. São estas:

| Ordem | Perda até tudo ficar pronto |
|---|---|
| **alocação, desconto, anomalias, previsão** | **1.255** |
| anomalias, alocação, desconto, previsão | 1.285 |
| alocação, desconto, previsão, anomalias | 1.305 |
| alocação, anomalias, desconto, previsão | 1.330 |
| anomalias, alocação, previsão, desconto | 1.485 |
| alocação, previsão, desconto, anomalias | 1.505 |
| alocação, anomalias, previsão, desconto | 1.530 |
| alocação, previsão, anomalias, desconto | 1.580 |

A melhor ordem começa pela alocação, que tinha a pior razão. O motivo é que ela não chega sozinha. Junto com o desconto, que vem logo atrás, ela forma um bloco: $(90+120)/(3+1) = 52{,}5$. Isso ganha de 45. A previsão, com $40/2 = 20$, fica por último.

A lição é geral: **o valor de uma capacidade inclui o que ela destrava**, dividido pelo tempo do bloco inteiro. A regra certa e a prova estão na próxima parte. Repare também no tamanho da diferença. A ordem ingênua perde 1.285, contra 1.255: 2%. A pior ordem perde 1.580, 26% a mais. Evitar a ordem ruim importa muito. Polir entre as duas melhores, quase nada.

Refaça as duas primeiras linhas com as anomalias valendo 60 por mês. A ordem que começa por elas perde $60 + 360 + 600 + 280 = 1.300$. A que começa pela alocação perde $270 + 480 + 300 + 280 = 1.330$. Agora as anomalias passam à frente. O limite é o 52,5 do bloco.

## O retorno do nível seguinte costuma ser menor
O fim da reunião combina onde parar. Há dados sobre isso, em um parente próximo: a gestão de serviços de TI, com a escala de maturidade do ITIL. A tese de Copenhague analisou de novo, por outro método, uma pesquisa com 229 respostas [@lasrado2018, p. 208].

As organizações disseram quais benefícios tinham obtido, de uma lista. Na média:

| Passagem de nível | Benefícios relatados | Aumento |
|---|---|---|
| inicial para definido | 2,6 para 5,25 | 102% |
| definido para otimizado | 5,25 para 5,81 | 11% |

Os números estão na página 207 da tese [@lasrado2018, p. 207].

```svg alt="Três barras com a média de benefícios relatados: inicial 2,6, definido 5,25 e otimizado 5,81. A primeira passagem soma 102%, a segunda 11%" legenda="Compare as duas setas. A primeira subida dobra os benefícios, e a segunda acrescenta pouco. Pesquisa de 2009 com 229 respostas, reanalisada por Lasrado; são benefícios declarados."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><g stroke="#2b3a4a" stroke-width="1.5"><path d="M30 220H380"/></g><rect x="50" y="150" width="74" height="70" rx="6" fill="#6aaeff"/><text x="87" y="245" font-size="15" text-anchor="middle" fill="#e6edf3">inicial</text><text x="87" y="171.8" font-size="17" text-anchor="middle" fill="#14181d" font-weight="700">2,6</text><rect x="165" y="78" width="74" height="142" rx="6" fill="#34d399"/><text x="202" y="245" font-size="15" text-anchor="middle" fill="#e6edf3">definido</text><text x="202" y="100.25" font-size="17" text-anchor="middle" fill="#14181d" font-weight="700">5,25</text><rect x="280" y="63" width="74" height="157" rx="6" fill="#facc15"/><text x="317" y="245" font-size="15" text-anchor="middle" fill="#e6edf3">otimizado</text><text x="317" y="85.13000000000002" font-size="17" text-anchor="middle" fill="#14181d" font-weight="700">5,81</text><path d="M128 142Q146 88 164 84" fill="none" stroke="#e6edf3" stroke-width="2.5"/><path d="M243 72Q260 58 278 62" fill="none" stroke="#e6edf3" stroke-width="2.5"/><path d="M160 78l10 5-9 7z" fill="#e6edf3"/><path d="M274 56l9 7-10 5z" fill="#e6edf3"/><text x="110" y="78" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">+102%</text><text x="256" y="42" font-size="18" text-anchor="middle" fill="#facc15" font-weight="700">+11%</text><text x="200" y="270" font-size="15" text-anchor="middle" fill="#a9b7c6">benefícios relatados, em média</text></svg>
```

A primeira subida dobra o que se colhe. A segunda, que costuma ser a mais cara, acrescenta um décimo. Outro resultado do mesmo estudo: quem colheu nove ou dez benefícios da lista estava no nível 3 ou acima, e nenhuma quantidade de benefícios *exigiu* passar do 3 [@lasrado2018, p. 207].

Três freios antes de usar isso. São benefícios *declarados* por quem fez o trabalho. A pesquisa é de 2009. E ela compara empresas diferentes, em vez de seguir a mesma ao longo dos anos. Mesmo com os freios, é o tipo de curva que dá sentido à frase oficial de que correr em tudo não é a meta.

## A subida piora antes de melhorar
O plano da rede mostra um trimestre de trabalho e, depois, o ganho. Falta um pedaço do gráfico. Repenning e Sterman estudaram programas de melhoria em mais de uma dezena de casos e descrevem duas formas de responder a uma cobrança [@repenning2001, p. 73]:

- **trabalhar mais** melhora o resultado na hora e o piora depois, porque o tempo saiu da manutenção;
- **trabalhar melhor** piora o resultado na hora e o melhora depois, porque o tempo foi para a capacidade.

Quem sobe um nível passa pela segunda curva. Nas semanas em que Téo e Yara etiquetam, ninguém procura máquina esquecida, e a conta pode subir. Se a diretoria medir economia naquele mês, verá um projeto que falhou, e cortará o projeto na véspera do retorno.

Avise antes, com data: "em janeiro e fevereiro a economia mensal cai, e em março ela volta com a resposta que vocês pediram". Uma queda anunciada é um plano. A mesma queda, sem aviso, é um fracasso. E escolha uma medida de meio de caminho que se mova cedo, como o gasto ainda sem dono, para ninguém ficar três meses no escuro.

## Onde subir muito compensou
Existe evidência na outra direção, e ela é melhor desenhada. Em uma grande empresa de software, um estudo acompanhou 30 produtos. Nível mais alto de maturidade de processo veio com mais qualidade e mais esforço de desenvolvimento. O que se economizou em retrabalho superou esse esforço, e no saldo o prazo e o trabalho caíram [@harter2000].

Outro estudo, com 7.545 defeitos registrados ao longo de vinte anos em um sistema grande, achou que níveis mais altos reduziam a chance de defeito grave. O efeito era **maior em sistemas grandes e complexos** e **menor quando o pedido era ambíguo** [@harter2012, p. 1]. Os autores avisam que os dados são de uma organização só [@harter2012, p. 10].

Junte as duas pontas. Maturidade alta paga onde o erro custa caro, o volume é grande e a tarefa é clara. É uma boa descrição do faturamento interno de um banco com milhares de contas. É uma má descrição de uma rede de escolas com três sistemas.

# linhas
## Linha 2: quanto de alocação responde à pergunta?
"Qual área gasta mais?" A rede pôs como meta 80% do gasto com dono, que é a amostra oficial para o nível de andar. De onde sai 80? De lugar nenhum que se possa conferir. A pergunta, porém, tem um número próprio, e ele se prova em uma linha.

::: teorema Quando a primeira colocada já está decidida
Sejam $x_1 \ge x_2$ os gastos já ligados às duas maiores áreas, e $U$ o gasto ainda sem dono. A área 1 é com certeza a maior, qualquer que seja o destino do que falta, se e somente se $x_1 - x_2 \ge U$.
:::

::: demonstracao
O pior caso para a área 1 é todo o $U$ pertencer à segunda, que chega a $x_2 + U$. A área 1 continua na frente, ou empata, exatamente quando $x_1 \ge x_2 + U$. Qualquer outro destino dá à segunda no máximo isso, e às demais também, porque elas partem de no máximo $x_2$.
:::

Aplique à rede. O gasto é de 20.000 por mês. Com 80% alocado, os valores são 7.600 na secretaria, 5.200 no ensino e 3.200 na administração. Faltam 4.000. A diferença entre as duas primeiras é de 2.400, menor do que o que falta. **A meta foi cumprida e a pergunta continua aberta.** Se a diferença se mantiver, só com 88% ela fecha.

O contrário também acontece. Com 9.000, 2.000 e 1.000, a alocação está em 60%, abaixo da meta, falta 8.000 e a diferença é 7.000: quase. Se os próximos 1.000 forem da primeira ou da terceira área, acabou, com 65%. A meta por percentual mandaria a equipe trabalhar mais um mês depois de a resposta estar pronta.

Daí sai uma tática. O que falta para fechar a questão é $U - (x_1 - x_2)$. Achar um gasto da segunda área não muda esse número: sobe $x_2$ e desce $U$ na mesma medida. Achar um gasto da primeira muda em dobro, e um das outras áreas muda uma vez. Então comece pelas linhas que você suspeita **não** serem da segunda. Confirmar a suspeita encurta o caminho, e derrubá-la avisa que a ordem pode virar.

## Linhas 3 e 4: valor sem tempo não ordena
"Vale 120" e "vale 40" são valores por mês. A fila precisa também do tempo de cada trabalho e das dependências. Com os três, existe uma regra exata. Jeffrey Sidney a publicou em 1975 para o sequenciamento de tarefas em uma máquina [@sidney1975]; uma equipe que faz uma coisa por vez é essa máquina.

::: definicao Bloco de saída
Um conjunto de capacidades é um **bloco de saída** se pode ser feito já, isto é, se tudo de que os seus membros dependem está dentro dele ou já existe. A **razão** do bloco é o valor somado dividido pelo tempo somado.
:::

::: teorema Comece pelo bloco de maior razão [@sidney1975]
Cada capacidade $i$ leva um tempo $t_i > 0$ e passa a render $v_i > 0$ por mês quando fica pronta. Seja $B$ um bloco de saída com a maior razão possível, $\theta$. Então existe uma ordem de menor perda total que começa pelos membros de $B$, sem nada no meio.
:::

::: demonstracao A prova desta aula, em quatro passos
**Preparação.** A perda de uma ordem é a soma de $v_i$ vezes o mês em que $i$ termina. Trocar um grupo $N$ que vem logo antes de um grupo $S$ muda a perda em $v(N)\,t(S) - v(S)\,t(N)$: $N$ termina mais tarde, e $S$, mais cedo.

**Passo 1.** Tome uma ordem ótima. Ela corta $B$ em pedaços, com outros trabalhos no meio: $B_1, N_1, B_2, N_2, \dots$, onde $B_1$ pode ser vazio. Leve todos os pedaços de $B$ para a frente, sem mexer na ordem interna de ninguém. A nova ordem é permitida, porque $B$ não depende de nada de fora. A mudança total é $\Delta = \sum_j \left[v(N_j)\,t(S_j) - v(S_j)\,t(N_j)\right]$, onde $S_j$ é a parte de $B$ que vinha depois de $N_j$.

**Passo 2.** A parte de $B$ que vem *antes* de $N_j$ é um bloco de saída, e a razão dela é no máximo $\theta$. Como o bloco inteiro tem razão $\theta$, o que sobra tem razão pelo menos $\theta$: $v(S_j) \ge \theta\,t(S_j)$. Logo $\Delta \le \sum_j t(S_j)\,a_j$, com $a_j = v(N_j) - \theta\,t(N_j)$.

**Passo 3.** O conjunto $B \cup N_1 \cup \dots \cup N_j$ também é um bloco de saída, com razão no máximo $\theta$. Tirando $B$, sobra $a_1 + \dots + a_j \le 0$ para todo $j$.

**Passo 4.** Os números $t(S_j)$ não crescem com $j$ e não são negativos. Uma soma de $a_j$ com pesos assim é uma combinação, com coeficientes não negativos, das somas parciais do passo 3. Todas são no máximo zero, e então $\Delta \le 0$. A nova ordem não é pior do que a ótima, e portanto é ótima.
:::

Use assim: ache o melhor bloco, faça-o, risque-o e repita. Na tabela da parte anterior, os blocos de saída são alocação (30), anomalias (45), alocação com desconto (52,5), e outros maiores com razão menor. Ganha o de 52,5.

Com dependências quaisquer, problemas dessa família podem ficar intratáveis para computador quando a lista cresce [@lenstra1978]. A sua lista tem oito linhas. São 40.320 ordens no máximo, e um computador testa todas em instantes. O difícil nunca foi a conta. São as entradas: valores e prazos saem de palpite, e por isso convém olhar as três melhores ordens, e não só a primeira.

## Quanta precisão a decisão pede
A parte "Tente prever" supôs que, depois de alocar, a rede *sabe* se o uso continua. Ninguém sabe com certeza. Seja $q$ a chance de a resposta estar certa. A rede espera três meses, compra só se a resposta for "continua", e tem nove meses pela frente. O valor, com $p = 0{,}7$, é:

$$ W(q) = 1080\,p\,q - 1800\,(1-p)(1-q) = 1296\,q - 540 $$

| Acerto da resposta, $q$ | 60% | 64% | 80% | 90% | 100% |
|---|---|---|---|---|---|
| valor de esperar | 238 | 289 | 497 | 626 | 756 |
| valor de comprar já | 288 | 288 | 288 | 288 | 288 |

Duas leituras. Com menos de 64% de acerto, a espera foi em vão: uma alocação ruim informa pior do que o palpite. Uma capacidade pela metade pode valer **zero**, e isso contraria a ideia de que todo degrau rende algo.

A segunda leitura: ir de 80% para 90% rende 130 por ano nesta decisão, e de 90% para 100%, outros 130. Agora o degrau tem preço. Se a melhora custar mais do que isso por ano, pare em 80%. Se houver três decisões do mesmo tamanho esperando a mesma informação, multiplique por três. **A meta de precisão sai da soma das decisões que ela serve.**

## Linha 6: três sentidos da palavra "depende"
"O desconto e a previsão dependem da alocação." A frase esconde três coisas, e a diferença muda o plano.

| Sentido | Teste | Exemplo | O que fazer |
|---|---|---|---|
| lógico | sem A, B não pode existir | sem ler a fatura, não se aloca | A vem antes, sempre |
| de confiança | sem A, B existe e ninguém acredita | previsão por área com 40% sem dono | A vem antes, se alguém vai usar B para decidir |
| de costume | os livros põem A antes de B | desconto depois de alocação | pergunte por quê |

Boa parte das setas de um plano de maturidade é do terceiro tipo. Risque cada seta que não passar no teste e veja se a ordem muda. O estudo da Indonésia mostrou que quatro de seis empresas ignoraram a terceira [@manurung2026, p. 715].

A página oficial de previsão dá um exemplo do segundo tipo: coloca uma política para evitar custo sem dono entre os sinais do nível mais alto de *previsão* [@fofprevisao]. Uma capacidade aparece dentro da régua de outra. Quem dá nota às duas conta a alocação duas vezes.

## Como derrubar uma dependência com seis casos
A palavra "depende" pode ser testada. A tese de Copenhague usa para isso duas noções que valem a pena aprender [@lasrado2018, p. 143].

::: definicao Necessária e suficiente
A é **necessária** para B se não existe caso com B e sem A.
A é **suficiente** para B se não existe caso com A e sem B.
:::

As duas se testam procurando a casa proibida. Pegue "alocação organizada é necessária para desconto organizado" e as seis empresas:

| | Desconto em 2 ou mais | Desconto em 1 |
|---|---|---|
| alocação em 2 ou mais | 2 empresas | 0 |
| alocação em 1 | **4 empresas** | 0 |

A casa proibida tem quatro empresas. A necessidade caiu. Não foi preciso amostra grande: para derrubar um "sempre", um caso bem verificado já serve.

O contrário não vale. Se a casa estivesse vazia, o que saberíamos? Suponha que uma fração $f$ de todas as empresas viole a regra. A chance de seis sorteadas não mostrarem nenhuma é $(1-f)^6$. Ela só fica abaixo de 5% quando $f$ passa de 39%. Ou seja: zero exceções em seis casos convivem bem com um terço de exceções no mundo. **Poucos casos derrubam uma regra, e muitos são necessários para sustentá-la.** Quando alguém disser que "toda empresa madura faz assim", pergunte quantas foram olhadas e se alguém procurou a exceção.

## Linha 7: duas pessoas, e o tempo que ninguém pôs na conta
"A equipe tem duas pessoas e faz uma coisa por vez." Subir de nível custa trabalho uma vez. **Ficar** no nível custa trabalho todo mês. Etiquetas envelhecem, áreas mudam de nome, gente sai.

Seja $H$ o total de horas da equipe por mês e $m$ as horas para manter cada capacidade no nível em que está. Com $n$ capacidades mantidas, sobram $H - nm$ horas para melhorar. Com 160 horas e 25 por capacidade, seis capacidades deixam 10 horas livres. A sétima é impossível.

É por isso que "subir tudo um nível" falha em equipe pequena mesmo com boa vontade. O plano soma as subidas e esquece o aluguel. A pergunta que falta em quase todo plano de maturidade é: **o que vamos deixar cair de propósito?**

## Quando parar
Junte as contas em um critério. Pare de melhorar uma capacidade no primeiro destes sinais:

1. a decisão que ela segurava foi tomada;
2. a próxima melhora não mudaria a resposta de ninguém;
3. o custo de manter o nível novo é maior do que o ganho dele por mês;
4. outro bloco de saída passou a ter razão maior.

O segundo sinal é o mais barato de verificar e o menos usado. Pergunte a quem decide: "se este número viesse com metade do erro, o que você faria diferente?" Silêncio é resposta.

# quebre
## O que a média supõe sem avisar
A média 2,5 da aula soma nomes. Os níveis estão em ordem, e a distância entre eles nunca foi medida. Stanley Stevens pôs essa diferença no centro da teoria da medida em 1946 [@stevens1946], e a discussão sobre o que se pode calcular com escalas ordinais nunca se fechou. Aqui dá para resolver com precisão, porque os níveis são três.

Uma **régua** é qualquer escolha de números $f_1 < f_2 < f_3$ para os três nomes. Usar 1, 2, 3 é uma escolha. Usar 1, 2, 5, por achar que correr é muito mais do que andar, é outra, tão legítima quanto. Para cada empresa, conte $a$, quantas capacidades estão em andar *ou acima*, e $b$, quantas estão em correr.

::: teorema Quando a média ordena sem depender da régua
Com o mesmo número de capacidades, a média da empresa X é maior ou igual à da empresa Y em **todas** as réguas se, e somente se, $a_X \ge a_Y$ e $b_X \ge b_Y$.
:::

::: demonstracao
Toda capacidade recebe $f_1$; as de andar ou acima ganham $f_2 - f_1$; as de correr ganham mais $f_3 - f_2$. Com $n$ capacidades, a média é $f_1 + \left[a\,(f_2 - f_1) + b\,(f_3 - f_2)\right]/n$.
A diferença entre X e Y é $\left[(a_X - a_Y)(f_2-f_1) + (b_X - b_Y)(f_3-f_2)\right]/n$. Se os dois parênteses de contagem são maiores ou iguais a zero, a diferença também é, porque os degraus são positivos.
Se um deles for negativo, escolha uma régua com o degrau correspondente enorme e o outro minúsculo. A diferença fica negativa, e a ordem se inverte.
:::

Compare a rede Girassol, com notas 1, 3, 3 e 3, a uma empresa com 2, 2, 2 e 2. A primeira tem $a = 3$ e $b = 3$. A segunda tem $a = 4$ e $b = 0$. Pela régua 1, 2, 3, a rede ganha por 2,5 a 2. Pela régua 1, 5, 6, perde por 4,75 a 5. Nenhum fato mudou. **Quem escolheu os números escolheu a vencedora.**

```svg alt="Duas colunas, uma por régua. Na régua 1, 2, 3, a rede tem média 2,5 e a outra empresa 2. Na régua 1, 5, 6, a rede tem 4,75 e a outra 5. As linhas se cruzam no caminho" legenda="Siga cada linha da esquerda para a direita. A altura é a posição da média entre o menor e o maior valor da régua. As linhas se cruzam sem que nenhum fato mude."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><g stroke="#2b3a4a" stroke-width="2"><path d="M110 40V230M290 40V230"/></g><path d="M110 78L290 78" stroke="#6aaeff" stroke-width="4" fill="none"/><circle cx="110" cy="78" r="7" fill="#6aaeff"/><circle cx="290" cy="78" r="7" fill="#6aaeff"/><text x="98" y="82.5" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">rede 2,5</text><text x="304" y="93.5" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">4,75 rede</text><path d="M110 125L290 68" stroke="#f472b6" stroke-width="4" fill="none" stroke-dasharray="8 5"/><circle cx="110" cy="125" r="7" fill="#f472b6"/><circle cx="290" cy="68" r="7" fill="#f472b6"/><text x="98" y="130.0" font-size="15" text-anchor="end" fill="#f472b6" font-weight="700">outra 2</text><text x="304" y="64.0" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">5 outra</text><text x="110" y="254" font-size="15" text-anchor="middle" fill="#e6edf3">régua</text><text x="110" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">1, 2, 3</text><text x="290" y="254" font-size="15" text-anchor="middle" fill="#e6edf3">régua</text><text x="290" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">1, 5, 6</text><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">mesmos fatos, duas réguas</text></svg>
```

## A nota publicada, recalculada
O estudo das empresas da Indonésia tirou exatamente essa média e publicou 1,53 de 3 [@manurung2026, p. 715]. A tabela dele é aberta. Refizemos a conta com três réguas.

| Empresa | Notas nas sete práticas | Régua 1, 2, 3 | Régua 1, 2, 5 | Régua 1, 4, 5 | Pior nota |
|---|---|---|---|---|---|
| P1 | seis notas 2 e uma nota 1 | 1,86 | 1,86 | 3,57 | 1 |
| P2 | sete notas 2 | 2,00 | 2,00 | 4,00 | 2 |
| P3 | duas notas 2 e cinco notas 1 | 1,29 | 1,29 | 1,86 | 1 |
| P4 | duas notas 2 e cinco notas 1 | 1,29 | 1,29 | 1,86 | 1 |
| P5 | três notas 2 e quatro notas 1 | 1,43 | 1,43 | 2,29 | 1 |
| P6 | duas notas 2 e cinco notas 1 | 1,29 | 1,29 | 1,86 | 1 |

Confira uma casa. P1 na régua 1, 2, 3 é $(6 \times 2 + 1)/7 = 13/7 = 1{,}86$. Na régua 1, 4, 5, a nota 2 passa a valer 4: $(6 \times 4 + 1)/7 = 25/7 = 3{,}57$.

Três achados. Primeiro, a *ordem* das empresas não muda com a régua. O teorema explica: ninguém chegou ao nível 3, então $b = 0$ para todas, e só $a$ conta. O estudo teve sorte, e a conclusão sobre quem está à frente se sustenta. Segundo, o *valor* muda muito: P1 vai de 1,86 para 3,57. Uma frase como "estão na metade do caminho" não quer dizer nada. Terceiro, a pior nota, última coluna, dá 1 para cinco das seis e apaga a diferença entre elas.

Um detalhe de conferência: a média do grupo com todas as casas dá 1,524, e o 1,53 publicado vem de arredondar antes de somar. Não muda nada, e mostra que a segunda casa decimal é enfeite.

O resumo honesto da tabela é a lista de práticas da parte "Tente prever": todas fazem desconto e ajuste, uma tem consciência de custo na engenharia. Ela diz onde agir. A média não diz.

## Trocar pela pior nota também não resolve
Se a média esconde a fraqueza, parece natural usar o mínimo: a corrente quebra no elo mais fraco. A tese de Copenhague testou a ideia. Pegou os mesmos dados de 85 organizações dinamarquesas, sobre uso de redes sociais, calculou a maturidade por métodos diferentes e viu qual deles acompanhava o valor de negócio relatado [@lasrado2018, p. 178].

O método em que a capacidade mais fraca puxa a nota explicou 8,5% da variação, e foi o único que não passou no teste mínimo dos autores. A soma simples explicou 14,2% [@lasrado2018, p. 183]. Nenhum dos dois explica muito.

É um conjunto de dados só, sobre outro assunto, com valor declarado. Mesmo assim ele derruba uma intuição que consultorias repetem. O elo mais fraco importa quando existe *uma corrente*, ou seja, quando a capacidade fraca está no caminho da decisão. Em uma empresa com vários caminhos, as outras capacidades seguem rendendo.

A mesma tese encontrou cinco combinações diferentes de condições que levavam ao nível intermediário do ITIL, e uma só que levava ao topo [@lasrado2018, p. 204]. Para chegar longe o bastante, há vários caminhos. Copiar a rota de uma empresa admirada resolve um problema que você talvez não tenha.

### Quando o elo mais fraco manda
Dá para dizer em que caso cada resumo acerta. Chame de $q_i$ a chance de a capacidade $i$ fazer bem a sua parte.

Se a decisão precisa de todas, em **corrente**, a chance de dar certo é o produto $q_1 q_2 \cdots q_n$. Melhorar a capacidade $i$ em um pouquinho rende o produto dividido por $q_i$. O maior ganho está na menor $q_i$: o elo mais fraco manda.

Se cada capacidade serve a uma decisão separada, em **leque**, o valor é a soma $w_1 q_1 + \dots + w_n q_n$. Melhorar a capacidade $i$ rende $w_i$. A fraqueza não entra na conta.

Com números: uma corrente de 0,5, 0,9 e 0,9 funciona 40,5% das vezes. Dez pontos a mais na fraca levam a 48,6%. Dez pontos em uma forte levam a 45%. No leque, dez pontos valem o peso da decisão, em qualquer uma.

```svg alt="Em cima, três caixas em fila com 0,5, 0,9 e 0,9 levam a uma decisão. Embaixo, as mesmas três caixas levam cada uma à sua decisão, D1, D2 e D3" legenda="Em cima, o ponto amarelo passa por todas, e a mais fraca limita o resultado. Embaixo, cada capacidade tem o seu caminho, e a mais fraca não atrapalha as outras."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="16" y="28" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">Corrente: uma decisão usa todas</text><text x="16" y="166" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">Leque: cada uma serve a uma decisão</text><rect x="16" y="44" width="74" height="46" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="53" y="73" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">0,5</text><path d="M90 67H110" stroke="#a9b7c6" stroke-width="2.5"/><path d="M106 61l9 6-9 6z" fill="#a9b7c6"/><rect x="114" y="44" width="74" height="46" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="151" y="73" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">0,9</text><path d="M188 67H208" stroke="#a9b7c6" stroke-width="2.5"/><path d="M204 61l9 6-9 6z" fill="#a9b7c6"/><rect x="212" y="44" width="74" height="46" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="249" y="73" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">0,9</text><path d="M286 67H306" stroke="#a9b7c6" stroke-width="2.5"/><path d="M302 61l9 6-9 6z" fill="#a9b7c6"/><rect x="312" y="44" width="76" height="46" rx="9" fill="#3b3413" stroke="#facc15" stroke-width="2.5"/><text x="350" y="73" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">decisão</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M90 67H312"/></circle><text x="16" y="116" font-size="15" text-anchor="start" fill="#fb8b8b">melhore a mais fraca: 40,5% vira 48,6%</text><text x="16" y="136" font-size="15" text-anchor="start" fill="#a9b7c6">melhorar uma forte: só 45%</text><rect x="16" y="180" width="50" height="42" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="41" y="207" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">0,5</text><path d="M66 201H82" stroke="#a9b7c6" stroke-width="2.5"/><path d="M78 195l9 6-9 6z" fill="#a9b7c6"/><circle cx="106" cy="201" r="18" fill="#3b3413" stroke="#facc15" stroke-width="2.5"/><text x="106" y="207" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">D1</text><rect x="146" y="180" width="50" height="42" rx="9" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="171" y="207" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">0,9</text><path d="M196 201H212" stroke="#a9b7c6" stroke-width="2.5"/><path d="M208 195l9 6-9 6z" fill="#a9b7c6"/><circle cx="236" cy="201" r="18" fill="#3b3413" stroke="#facc15" stroke-width="2.5"/><text x="236" y="207" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">D2</text><rect x="276" y="180" width="50" height="42" rx="9" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="301" y="207" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">0,9</text><path d="M326 201H342" stroke="#a9b7c6" stroke-width="2.5"/><path d="M338 195l9 6-9 6z" fill="#a9b7c6"/><circle cx="366" cy="201" r="18" fill="#3b3413" stroke="#facc15" stroke-width="2.5"/><text x="366" y="207" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">D3</text><text x="16" y="254" font-size="15" text-anchor="start" fill="#34d399">melhore a de decisão mais valiosa</text><text x="16" y="276" font-size="15" text-anchor="start" fill="#a9b7c6">a fraqueza, sozinha, não diz nada</text></svg>
```

Antes de escolher o resumo, desenhe quem depende de quem. A nota única supõe um desenho sem mostrar qual.

## Duas pessoas treinadas, duas notas
A régua supõe que avaliadores concordam. Nos anos 1990, durante os testes do que viria a ser a norma internacional de avaliação de processos de software, pesquisadores puseram dois avaliadores independentes diante da mesma evidência. Foram 21 avaliações, cobrindo 15 processos. Em 6 dos 15, a concordância ficou abaixo do mínimo que os autores adotaram. Em três desses, uma das pessoas dava notas sempre mais altas ou mais baixas [@elemam1996, p. 1].

Eram pessoas treinadas, com norma detalhada e evidência na mesa. Uma oficina de duas horas, com uma folha de três níveis, não fará melhor. Isso não condena a oficina. Condena usar a nota dela para comparar áreas ou para mostrar que o ano rendeu 0,2 ponto.

Quanto vale esse 0,2, então? Uma conta dá a ordem de grandeza. São sete capacidades. Suponha que em cada uma haja 20% de chance de a nota sair um ponto para cima ou para baixo, por conta de quem avalia. É um número inventado, e otimista diante do estudo. O desvio da média é $\sqrt{7 \times 0{,}2}/7 = 0{,}17$. Comparar dois anos junta dois erros, e o desvio da diferença sobe para 0,24. Uma alta de 0,2 é menor do que o balanço natural da medida. Para enxergar uma mudança com alguma segurança, ela precisaria passar de 0,47: três ou quatro capacidades subindo juntas.

## Quando a nota vem de quem é avaliado
O Tribunal de Contas da União conhece bem o problema, porque mede governança em escala. Desde 2007 aplica questionários de autoavaliação, e faz auditorias nos intervalos para aprofundar em amostras [@tcu1913, p. 2]. A edição de 2024 alcançou 387 organizações. Uma dissertação sobre o tema registra a ressalva a respeito do índice de TI: ele não é uma medição precisa, e se apoia em declarações não validadas pelo tribunal [@santos2019, p. 13].

O desenho do TCU ensina três cuidados que cabem em qualquer empresa: pedir a evidência junto com a resposta, conferir uma amostra, e olhar o comportamento estatístico das perguntas. Em 2024, quatro das 101 questões foram retiradas dos índices porque não se correlacionavam bem com as demais [@tcu1913, p. 6]. Uma pergunta que ninguém entende igual não mede nada.

### Nota alta e resultado bom andam juntos? O caso das universidades
O índice do TCU permitiu testar a pergunta que os modelos evitam. Um estudo comparou a nota de governança de 63 universidades federais, do ciclo de 2018, com indicadores de ensino e pesquisa. As melhores em governança não eram as melhores nos serviços, e a correlação com os indicadores de impacto foi fraca [@martins2020, p. 1]. Os autores levantam uma explicação: o esforço de mostrar práticas ao órgão de controle pode levar a adotá-las sem estrutura para mantê-las [@martins2020, p. 13].

Outro estudo, de 2025, com 103 instituições federais de ensino, foi conferir o que o índice mede. Ao rever a literatura, encontrou um trabalho com relação positiva entre nota e eficiência, e três sem correlação estatística [@amancio2025, p. 4].

Leia com calma. Universidades diferem em idade, tamanho e região, e uma correlação fraca não prova que governança não serve. Ela prova menos e já incomoda: quem usa a nota como sinal de bom serviço não tem apoio nesses dados.

## Quando todo mundo tira A
O Congresso dos Estados Unidos dá notas de A a F, desde 2015, à gestão de tecnologia de 24 órgãos. O caso é um raro experimento público com notas de maturidade, e tem três atos.

**Primeiro ato: funciona.** Em 2020 e 2021, os 24 órgãos chegaram a A em licenças de software e em otimização de centros de dados. As duas notas foram retiradas do boletim [@gao2023, p. 2]. O órgão de auditoria descreve isso como melhora constante e defende que o boletim continue evoluindo. Segundo a diretora responsável, o trabalho em centros de dados e em sistemas repetidos ajudou a poupar mais de 30 bilhões de dólares [@alms2024].

**Segundo ato: a régua muda.** Em fevereiro de 2024, entrou uma nota para nuvem. O resultado geral caiu: um A, dez B, dez C e três D, quando no boletim anterior ninguém tinha ficado abaixo de C. A própria diretora avisou que não dava para comparar com o passado, porque o método era outro [@alms2024]. Os órgãos não pioraram em seis meses.

**Terceiro ato: o que se deixa de olhar.** A mesma diretora citou as licenças de software, aquelas em que todos tinham A, como exemplo de assunto em que os órgãos recuam quando a cobrança diminui [@alms2024].

A história dá razão aos dois lados do debate. Nota com consequência move organizações. E ela vale enquanto alguém olha, mede o que o método manda medir e não atravessa uma troca de método. Se a sua empresa quer uma nota, copie as partes boas: poucos itens, critério público, dado conferido por gente de fora.

## A média do setor é de quem respondeu
"Estamos abaixo do setor" move orçamento como poucas frases. Pergunte de onde sai o setor. Em geral, sai de quem quis responder a uma pesquisa sobre o assunto, e quem não tem prática nenhuma não responde.

Faça a conta com números inventados. De mil empresas, 800 têm nota 1 e 200 têm nota 2,5. A média verdadeira é 1,3. Responde uma em cada vinte das primeiras e uma em cada duas das outras: 40 e 100 respostas. A média publicada é 2,07. Quem tem 1,5 está acima da empresa típica e recebe a notícia de que está atrasada.

A mesma peneira age quando se copia uma empresa admirada. Você vê as práticas de quem deu certo. Não vê quantas fizeram igual e pararam, porque elas não escrevem artigos. Uma comparação útil usa poucas empresas parecidas, com a mesma pergunta, e troca o que cada uma *faz*, em vez da nota que se deu.

## Maturidade também cai
Os modelos desenham uma escada que se sobe. Um experimento de grande qualidade mediu o que vem depois. Pesquisadores sortearam fábricas de tecido na Índia para receber consultoria e passaram a acompanhar 38 práticas de gestão. Era um conjunto de 28 fábricas de 17 empresas [@bloom2020, p. 4].

Voltaram em 2017, nove anos depois do começo. Cerca de metade das práticas adotadas por causa da consultoria tinha sido abandonada. A vantagem sobre as fábricas sem consultoria continuava grande, em práticas e em desempenho. Os motivos mais citados para o abandono foram a troca de gerentes e a falta de tempo da direção [@bloom2020]. Entre o que caiu primeiro estavam os painéis visuais e as rotinas escritas [@bloom2020, p. 14].

Leia de novo a última frase pensando em FinOps. O que mais se compra no começo é painel. É também o que mais morre. Dois recados saem daí. **Uma nota de maturidade tem data de validade**: escreva quando foi medida. E a pergunta sobre pessoas vale mais do que a pergunta sobre ferramenta: se quem cuida disto sair amanhã, o que continua acontecendo?

## Quem ganha com a escada
**Quem vende o degrau seguinte.** Modelos de maturidade são usados por consultorias e fornecedores para mostrar uma distância. O serviço que cobre a distância é o deles. Peça sempre a decisão que o degrau destrava.

**Quem precisa mostrar progresso.** "Subimos de 1,8 para 2,3" é um resultado que ninguém consegue contestar e que não prova nada. Quando a nota vira meta de alguém, ela sobe, e a capacidade não acompanha. É a lei tratada em [aula:goodhart].

**Quem perde** são as equipes que já faziam bem de outro jeito. Uma área pequena que resolve custo em uma conversa semanal é classificada como imatura, recebe uma ferramenta, um formulário e uma reunião, e passa a fazer pior com nota maior.

**Quem também perde** é quem está no nível de entrada por falta de gente. Chamar de imaturidade o que é falta de orçamento transfere para a equipe a culpa de uma decisão da direção.

# agora
## Um cartão por capacidade, em vez de uma nota
Faça um cartão para cada capacidade que segura uma decisão. As outras não precisam de cartão. O exemplo é da rede Girassol.

| Campo | Preenchido |
|---|---|
| decisão parada, e quem decide | "qual área gasta mais?", diretora Lúcia |
| capacidade que falta | alocação |
| como é hoje, em uma frase | uma pessoa lê a fatura e adivinha a área |
| evidência | fatura de novembro, 40% das linhas sem área |
| pronto quando | a diferença entre as duas primeiras for maior do que o gasto sem dono |
| custo para chegar | três meses, duas pessoas |
| custo para manter | 25 horas por mês |
| o que destrava | desconto e previsão |
| quem mantém, e quem substitui | Téo; na falta, Yara |
| data da última verificação | 26 de novembro |
| o que fica parado de propósito | previsão, no erro de 15% |

A linha "pronto quando" usa o primeiro teorema. As linhas de manter e de substituir respondem ao que derrubou as práticas nas fábricas da Índia. A última é a mais difícil de escrever, porque alguém vai reclamar dela.

**Um roteiro de 90 minutos.** Quinze minutos: a direção escreve as decisões paradas. Vinte: cada decisão recebe uma capacidade. Vinte: cada seta de dependência passa pelo teste dos três sentidos. Vinte: valor, tempo e manutenção, com faixa, e não com um número. Quinze: escolher o bloco, a data de verificação e o que fica parado.

**Quando não usar.** Se só existe uma decisão parada e todos sabem o que falta, faça. Se ninguém consegue dizer uma decisão parada, o problema não é de maturidade: pergunte por que FinOps está na pauta. Se um regulador ou um contrato exige um nível formal, cumpra a exigência e mantenha os cartões ao lado, separados.

## Perguntas que não aceitam elogio
Se você precisa avaliar por questionário, troque perguntas de opinião por verificações que qualquer pessoa repete em dez minutos.

| Pergunta que convida ao elogio | Verificação |
|---|---|
| temos uma política de etiquetas? | das dez maiores linhas da fatura de ontem, quantas têm dono certo? |
| os times conhecem o próprio custo? | ligue para três times agora: quanto custou o serviço no mês passado? |
| a previsão é confiável? | mostre a previsão de seis meses atrás ao lado do que aconteceu |
| temos um processo para anomalias? | qual foi a última, quem viu, e quantas horas depois? |
| a prática não depende de uma pessoa? | o que parou nas últimas férias dela? |

As respostas da direita vêm com data e com evidência, e servem de linha de base. Repetidas em seis meses, mostram avanço ou recuo sem nota nenhuma.

## Traduzir o degrau oficial em pergunta
Se a sua empresa já usa os três níveis, não é preciso brigar com o vocabulário. Troque a marca numérica por uma pergunta que alguém faz de verdade.

| Marca oficial | Pergunta que ela esconde | Pronto quando |
|---|---|---|
| alocar 80% do gasto | qual área gasta mais? | a diferença entre as duas primeiras cobre o que falta |
| prever com erro de 15% | quanto dinheiro deixar reservado? | reduzir o erro custa mais do que a reserva |
| cobrir 70% com desconto | quanto do uso é certo por um ano? | o próximo contrato teria chance de sobrar maior do que o desconto paga |
| todos os times seguem | quem fica de fora faz diferença no total? | os que faltam somam menos do que o erro da conta |

A terceira linha é assunto de [aula:compromisso], e a segunda, de [aula:preverc].

## Dois trimestres na rede Girassol
O caso segue, com os números inventados da aula.

**Mês 1.** Téo e Yara separam as contas por escola. Sem etiqueta nenhuma, 55% do gasto ganha dono. A diferença entre secretaria e ensino é de 1.900, e faltam 9.000.
**Mês 2.** As etiquetas pegam os sistemas grandes. A alocação passa a 80%. A diferença é de 2.400, e faltam 4.000. A diretora pergunta se já pode decidir. Resposta: ainda não, e mostram a conta.
**Mês 3.** Em vez de etiquetar tudo, eles olham as três maiores linhas sem dono. Duas são da secretaria. A alocação vai a 87%, a diferença sobe para 3.800, e faltam 2.600. **A pergunta fecha.** O trabalho de alocação para ali, com 13% sem dono de propósito.
**Mês 4.** Análise de desconto, só sobre os sistemas que vão ficar. Compram um ano de compromisso para metade do uso.
**Meses 5 e 6.** Nada novo. Yara sai de férias, Téo mantém sozinho, e eles descobrem que a regra das etiquetas não estava escrita. Escrevem.

Repare no mês 6. Nenhum degrau foi subido, e ele talvez seja o mais importante dos seis.

## Como dizer isso a quem quer uma nota
A diretoria pede um número porque precisa comparar e cobrar. O pedido é justo. Ofereça três frases no lugar da nota:

"Das cinco decisões de custo que vocês pediram, três foram tomadas neste trimestre."
"Uma está parada por falta de alocação, e fica pronta em março."
"Uma vai continuar sem resposta de propósito, porque respondê-la custa mais do que ela vale."

É um número também, três em cinco. A diferença é que ele conta decisões, e quem ouve sabe conferir.

## Exercícios, do básico à qualificação
::: exercicio 1. Que tipo de dependência?
Diga se é lógica, de confiança ou de costume. (a) Cobrar das áreas depende de alocar. (b) Desligar máquinas à noite depende de ter política escrita. (c) Prever por produto depende de saber o custo por produto.
:::
::: solucao
(a) Lógica, na forma mais fraca: sem nenhuma alocação não há de quem cobrar. Quanta alocação é preciso já é questão de confiança.
(b) De costume. Uma pessoa pode desligar hoje, com o acordo de quem usa. A política ajuda a manter.
(c) De confiança. Dá para prever por produto com uma divisão estimada. Ninguém deveria assinar um contrato com base nela.
:::

::: exercicio 2. A pergunta já tem resposta?
O gasto é 50.000. Áreas já alocadas: 18.000, 11.000, 6.000 e 5.000. (a) A maior está decidida? (b) A equipe acha dono para mais 4.000, tudo da área de 11.000. E agora? (c) Em que nível de alocação oficial a rede está em cada caso?
:::
::: solucao
(a) Falta $50 - 40 = 10$ mil. A diferença é 7 mil. Não está.
(b) A segunda vai a 15 mil, a diferença cai para 3 mil, e faltam 6 mil. Continua aberta, e mais perto de virar do que antes.
(c) 80% e depois 88%. Os dois valores cumprem a amostra de andar. O percentual subiu dentro da faixa, e a incerteza sobre a pergunta também continuou. Percentual e resposta são coisas diferentes.
:::

::: exercicio 3. Qual bloco vem primeiro?
Tempo em meses e valor por mês: A (2, 20), B (1, 90) depende de A, C (1, 35), D (3, 60) depende de C. Ache a melhor ordem pela regra do bloco.
:::
::: solucao
Blocos de saída e razões: {A} 10; {C} 35; {A, B} $110/3 = 36{,}7$; {C, D} $95/4 = 23{,}75$; {A, B, C} $145/4 = 36{,}25$; {A, B, C, D} $205/7 = 29{,}3$; {A, C} $55/3 = 18{,}3$; {A, C, D} $115/6 = 19{,}2$.
O maior é {A, B}. Dentro dele, A vem antes de B. Restam C, com 35, e {C, D}, com 23,75: C e depois D. Ordem: A, B, C, D. Perda: $20\cdot2 + 90\cdot3 + 35\cdot4 + 60\cdot7 = 870$.
Começar por C daria $35\cdot1 + 20\cdot3 + 90\cdot4 + 60\cdot7 = 875$. Empate técnico: com entradas estimadas, escolha pelo que a equipe consegue começar.
:::

::: exercicio 4. A régua decide?
A empresa X tem notas 3, 3, 1, 1, 1. A empresa Y tem 2, 2, 2, 2, 1. Qual é mais madura?
:::
::: solucao
X tem $a = 2$, $b = 2$. Y tem $a = 4$, $b = 0$. As contagens se cruzam, e então a resposta depende da régua. Com 1, 2, 3, as médias empatam em 1,8. Com 1, 2, 5, X ganha por 2,6 a 1,8. Com 1, 4, 5, Y ganha por 3,4 a 2,6.
A pergunta está errada. A certa: que decisão cada uma tem parada?
:::

::: exercicio 5. Prova de qualificação: a seguradora Araucária
Caso fictício, com dados que brigam. Uma consultoria deu à seguradora nota 1,7 em FinOps e propõe chegar a 2,5 em um ano, por 900 mil. A nota média do setor, segundo ela, é 2,2. A autoavaliação interna deu 2,4. A alocação está em 72%. O gasto é de 800 mil por mês. Um compromisso de três anos, com 18% de desconto sobre 500 mil por mês, precisa de resposta em 45 dias. O gerente que cuidava de custos pediu demissão. O conselho quer "estar na média do setor". Escreva a recomendação.
:::
::: solucao
**O que as notas valem.** Três números, de três réguas, com avaliadores que têm interesse no resultado. A diferença entre 1,7 e 2,4 na mesma empresa é maior do que a distância até "a média do setor". Nenhuma decisão deve se apoiar neles.

**A decisão que tem data.** O compromisso vale $0{,}18 \times 500 = 90$ mil por mês, ou 3,24 milhões em três anos, se o uso continuar. É mais de três vezes o preço do programa. A pergunta útil em 45 dias: que parte dos 500 mil é de sistemas que ficarão em pé por três anos? Isso se responde com uma lista e conversas, sem subir nível nenhum.

**A perda silenciosa.** A pessoa que mantinha a prática está saindo. No experimento da Índia, troca de gerentes foi um dos motivos mais citados para o abandono. Reter o que ela sabe é mais urgente do que qualquer degrau.

**Resposta defensável A.** Recusar o programa, comprometer só a parte com alta certeza, nomear substituta antes da saída e rever em seis meses, com cartões.
**Resposta defensável B.** Contratar a consultoria com outro objeto: 60 dias, para a decisão do compromisso e a passagem de conhecimento, com pagamento ligado a essas entregas. Vence se não houver ninguém dentro da casa capaz de fazer isso.

| Critério | Pontos |
|---|---|
| mostra que as três notas não se comparam, e por quê | 2 |
| ancora o plano na decisão com prazo | 2 |
| separa o uso certo do incerto, em vez de tudo ou nada | 2 |
| trata a saída do gerente como risco principal | 2 |
| responde ao conselho com respeito, e oferece outra medida | 1 |
| diz o que faria mudar de ideia | 1 |

Perde pontos quem discute se a nota certa é 1,7 ou 2,4.
:::

## Um projeto de pesquisa viável
**Pergunta.** Em empresas brasileiras, em que ordem as práticas de FinOps são adotadas, e essa ordem é a que os modelos supõem?

**Método.** Um questionário curto a cem empresas, com *presença ou ausência* de doze práticas concretas e o ano em que cada uma começou. Nada de nível. Teste se as respostas formam uma escala acumulada, em que quem tem a prática mais rara tem também as mais comuns. Compare a ordem achada com a de quem já publicou.

**Dado.** Peça uma evidência para três práticas sorteadas por empresa. A taxa de confirmação vira um resultado do estudo.

**Ameaças.** Responde quem se interessa por FinOps, e as empresas sem prática nenhuma somem da amostra. A memória do ano falha. Um corte no tempo mostra associação, e não causa.

**O que se aprende em qualquer caso.** Se houver ordem comum, o modelo ganha uma base que hoje não tem. Se não houver, perde o direito de prescrever o próximo degrau.

# lembrar
## O debate: jogar fora ou consertar?
::: debate Jogar fora
Quarenta anos de crítica não mudaram o essencial. Os estágios são supostos, a régua é frágil, e a evidência de que subir degraus melhora o resultado é rala fora do software. Uma lista de decisões paradas faz o trabalho sem o teatro.
:::

::: debate Consertar
O vocabulário comum tem valor. "Isto aqui ainda é manual" abre uma conversa que uma planilha de riscos não abre. A tese de Copenhague mostra um conserto possível: trocar a escada única por **condições necessárias** e por **combinações** que levam ao mesmo lugar [@lasrado2018, p. iv].
:::

A posição desta aula fica no meio. Use os três nomes para *descrever* uma capacidade, em uma frase, com evidência e data. Não use para comparar empresas. Não use para escolher o próximo passo. Essa escolha é da decisão parada, do que ela destrava e do custo de manter.

## O que ainda não se sabe
::: aberto Maturidade em FinOps melhora o resultado?
**Por que está aberto.** A revisão de 47 estudos sobre processos de negócio aponta a falta de prova econômica como um dos temas centrais [@smajli2024]. Sobre FinOps, o que achamos foi um estudo de seis empresas, que mede nível e não mede resultado [@manurung2026].
**Como investigar.** Acompanhar por três anos empresas que adotam uma prática em datas diferentes, com custo por unidade de valor como resultado.
**Ameaça.** Empresas que vão bem têm folga para adotar práticas. A causa pode andar ao contrário.
**O que mudaria a conclusão.** Um ganho claro ao passar de automatizado para muito automatizado, e não só na primeira subida.
:::

::: aberto Quais dependências são reais?
**Por que está aberto.** As setas entre capacidades vêm de quem pratica. A ordem observada em seis empresas não bate com a ensinada [@manurung2026, p. 715].
**Como investigar.** Análise de condições necessárias: procurar empresas com B e sem A. Uma dúzia de casos bem documentados derruba uma necessidade.
**Ameaça.** "Ter alocação" significa coisas diferentes em cada lugar.
:::

::: aberto Quanto tempo dura uma capacidade?
**Por que está aberto.** O melhor dado vem de fábricas de tecido, com metade das práticas perdida em nove anos [@bloom2020]. Em nuvem, onde ferramentas e times mudam mais depressa, não encontramos medida nesta busca.
**Como investigar.** Reavaliar as mesmas práticas, com evidência, a cada seis meses, e registrar toda troca de pessoa.
:::

## Se você é a equipe inteira
Muita gente lê sobre maturidade sozinha, em uma empresa onde FinOps é uma tarefa de sexta-feira à tarde. O modelo de três níveis pouco ajuda ali, e três regras ajudam mais.

Escolha **uma** decisão por trimestre. Faça à mão o que só vai acontecer uma vez: automatizar uma pergunta que ninguém repetirá é desperdício bem-feito. E escreva em uma página como você faz, porque o risco maior de uma prática de uma pessoa é a pessoa.

Ficar no nível de entrada, com a decisão certa tomada e a página escrita, é um trabalho completo.

## Quatro ideias para levar
**A decisão vem antes da capacidade.** Sem uma decisão parada, não há próximo passo.

**Some o que destrava.** Uma capacidade modesta que abre o caminho de outras pode valer mais do que a mais rentável da lista.

**Tire a meta da pergunta.** Oitenta por cento é amostra dos outros. A sua marca é aquela em que a resposta para de mudar.

**Todo nível paga aluguel.** Antes de subir, diga quem mantém, quem substitui e o que vai ficar parado.
