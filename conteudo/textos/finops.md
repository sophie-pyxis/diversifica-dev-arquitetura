# ideia
## A definição pede valor, e deixa para você dizer o que é valor
A FinOps Foundation define FinOps como uma disciplina de gestão financeira da nuvem e uma prática cultural, ainda em evolução, que ajuda engenharia, finanças, tecnologia e negócio a decidir juntos, com dados, para tirar o maior valor possível do gasto. O texto é de novembro de 2021 [@fofdefinicao]. O nome junta *Finance* e *DevOps*, o movimento que aproximou quem escreve o programa de quem o mantém no ar.

::: definicao FinOps, para esta aula
Um arranjo permanente de **dado**, **direito de decidir** e **rotina** pelo qual quem usa tecnologia paga por consumo consegue ver o custo das próprias escolhas, mudá-las e manter a mudança. O arranjo é bom na medida em que melhora decisões, e não na medida em que baixa a conta.
:::

Esta formulação é da aula. Ela existe porque a oficial deixa três perguntas abertas, e é nelas que as equipes brigam.

**Valor para quem?** A mesma página diz que a prática trata de ganhar dinheiro, e não de economizar [@fofdefinicao]. É uma posição, e não uma consequência da definição. Um hospital público, uma cooperativa e uma empresa que precisa sobreviver a um ano ruim dão respostas diferentes.

**Prática cultural de quem?** Chamar algo de cultura sugere que falta boa vontade. Boa parte do que esta aula mostra é mais seca: as pessoas decidem conforme o que enxergam e conforme o que lhes custa.

**Só nuvem?** Não mais. A documentação da Microsoft, que segue o mesmo método, já admite no escopo centros de dados próprios, serviços de software por assinatura e até consultoria [@msfinops]. Quando o assunto cresce assim, FinOps passa a disputar terreno com vizinhos mais antigos. Eles aparecem no fim desta parte.

## A nuvem mudou quem assina o gasto
Antes, comprar computador era uma cerimônia. Alguém pedia, alguém aprovava, a máquina chegava meses depois e o gasto estava decidido por anos. Um relatório de Berkeley de 2009 explicou o que a nuvem trocava: a pessoa deixa de comprar capacidade e passa a pagar pelo que usa, por hora. Aparece até uma propriedade nova, que os autores chamam de associatividade do custo: mil máquinas por uma hora custam o mesmo que uma máquina por mil horas [@armbrust2009, p. 2].

O mesmo relatório escreveu a condição em que a troca compensa. Com $H_n$ e $H_c$ as horas de uso atendidas na nuvem e no centro de dados, $r$ a receita por hora, $c_n$ e $c_c$ os custos por hora e $u$ a utilização média do centro de dados, a nuvem ganha quando [@armbrust2009, p. 2]:

$$ H_n\,(r - c_n) \;\ge\; H_c\left(r - \frac{c_c}{u}\right) $$

O termo que importa é $c_c/u$. Uma máquina própria usada a 20% custa cinco vezes o preço nominal por hora útil. A nuvem promete $u$ perto de 1, porque você devolve o que não usa.

A promessa tem uma condição escondida: **alguém precisa devolver**. Quem liga uma máquina e a esquece recria o centro de dados mal usado, agora com preço de aluguel. FinOps nasce dessa condição. O gasto deixou de passar por uma porta com um guarda e passou a ser a soma de milhares de decisões pequenas, tomadas por quem publica programas.

Há sinal de que essas pessoas sabem disso. Um estudo examinou 152.735 repositórios abertos com arquivos que descrevem infraestrutura e achou 538 mudanças e 208 discussões motivadas por custo [@feitosa2024]. Leia o número pelos dois lados. Ele prova que a preocupação existe entre quem constrói. Prova também que ela raramente aparece escrita, e os autores avisam que projeto aberto pode não representar empresa.

## A ideia é mais velha do que a nuvem
Dividir um computador caro entre departamentos é um problema dos anos 1970. Havia centro de processamento, havia fatura interna e havia briga. Em 1985, Haim Mendelson já tratava como conhecida a pergunta de quanto cobrar de cada departamento, e registrava que a maioria dos centros estudados até ali precisava recuperar 100% do custo [@mendelson1985, p. 312]. O resultado dele, que vamos provar na parte "Linha por linha", contraria esse hábito: cobrar para cobrir a conta faz a empresa usar o computador de menos.

O que é novo, então?

| | Centro de processamento, 1980 | Nuvem, hoje |
|---|---|---|
| quem fornece | um departamento da casa | uma empresa de fora |
| o que acontece quando ninguém usa | a máquina já está paga | a fatura para, se alguém desligar |
| quem decide o gasto | um comitê, uma vez por ano | quem publica, várias vezes por dia |
| o que falta para decidir | capacidade | informação sobre o próprio uso |

A segunda linha é a mais importante. No centro de dados próprio, cortar uso não devolve dinheiro no curto prazo. Na nuvem, devolve. Isso torna o desperdício evitável, e é o que justifica uma prática permanente em vez de um comitê anual.

## Três fases, e um eixo que se confunde com elas
A fundação descreve uma jornada de três fases que se repetem. Partes diferentes da mesma empresa podem estar em fases diferentes ao mesmo tempo [@foffases].

| Fase | Pergunta | O que sai dela | Sem ela |
|---|---|---|---|
| ver (*inform*) | de quem é, quanto usa, quanto custa? | custo com dono e comparação | corta-se o que é visível |
| otimizar (*optimize*) | o que muda, e quem perde com isso? | menos uso, menor preço | o relatório não vira decisão |
| operar (*operate*) | como o ganho continua? | meta, regra, encontro, aviso | o ganho evapora |

Fase é *quando*. Existe outro eixo, o dos **domínios**, que diz *de que assunto* se trata: entender uso e custo, quantificar valor, otimizar, administrar a prática. Cada domínio reúne **capacidades**, como alocação e previsão [@msfinops]. A confusão é comum porque "otimizar" dá nome a uma fase e a um domínio. Uma pergunta separa os dois. "Em que fase estamos com os testes?" fala de um trabalho em andamento. "Em que domínio está a compra de desconto?" fala da natureza do trabalho. Como escolher a próxima capacidade é a aula seguinte, [aula:crawl].

## Os papéis existem porque quem sabe não é quem paga
Uma lista de papéis parece burocracia até se perguntar por que são vários. A resposta vem da economia das organizações. Jensen e Meckling chamaram de **conhecimento específico** aquele que custa caro transmitir. Se ele é caro de mover, o caminho é levar a decisão até onde ele está. E, quando a decisão é entregue a alguém, surge outro problema: como garantir que essa pessoa a use no interesse da empresa [@jensen1995].

Aplique à nuvem. Ana, que mantém a loja, sabe que a máquina parada às 15h fica cheia às 20h. Esse saber não cabe em uma planilha. Finanças sabe que o caixa aperta em março. Compras sabe que o contrato vence em 60 dias. Ninguém tem os três.

| Papel | O que só ele sabe | O que decide bem | O que não vê |
|---|---|---|---|
| engenharia | por que a máquina tem aquele tamanho | uso, desenho, desligamento | preço negociado, caixa |
| produto | quanto vale o que o cliente recebe | o que manter, o que encerrar | custo de cada pedido |
| finanças | orçamento, caixa, regra contábil | quanto cabe, quando | motivo técnico da folga |
| compras | contrato, prazo, alternativa | condição de preço | se o uso vai continuar |
| liderança | qual objetivo ganha quando dois brigam | prioridade, alçada | o detalhe que muda a resposta |
| equipe de FinOps | o dado inteiro, comparado | regra comum, desconto central | o motivo de cada exceção |

Os cinco primeiros papéis e a equipe central vêm da descrição da fundação [@fofpapeis]. As três colunas da direita são leitura desta aula.

Duas consequências saem da tabela. A primeira: a equipe de FinOps **não deveria ser quem corta**. Ela tem o dado comparado e lhe falta o motivo. A segunda: negociar desconto é o contrário. É conhecimento geral, que se transmite com um arquivo, e o volume junto vale mais do que separado. Por isso os princípios da fundação descentralizam o uso e centralizam a compra de descontos [@fofprincipios]. Parece contradição e é a mesma regra aplicada a dois tipos de conhecimento.

```svg alt="Dois quadros. No da esquerda, uso, setas saem de um quadrado central e chegam a três pessoas, com a palavra descentralizar. No da direita, desconto, setas saem de três pessoas e chegam a um quadrado, com a palavra centralizar" legenda="Siga o ponto amarelo em cada quadro. À esquerda anda o direito de decidir, porque o motivo é caro de transmitir. À direita anda o dado, porque ele viaja barato e o volume junto vale mais."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="12" y="14" width="180" height="262" rx="12" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><rect x="208" y="14" width="180" height="262" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2.5" stroke-dasharray="8 5"/><text x="102" y="42" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">Uso</text><text x="102" y="64" font-size="15" text-anchor="middle" fill="#a9b7c6">caro de explicar</text><text x="298" y="42" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">Desconto</text><text x="298" y="64" font-size="15" text-anchor="middle" fill="#a9b7c6">cabe num arquivo</text><circle cx="150" cy="150" r="11" fill="#6aaeff"/><circle cx="256" cy="150" r="11" fill="#34d399"/><circle cx="150" cy="186" r="11" fill="#6aaeff"/><circle cx="256" cy="186" r="11" fill="#34d399"/><circle cx="150" cy="222" r="11" fill="#6aaeff"/><circle cx="256" cy="222" r="11" fill="#34d399"/><rect x="30" y="168" width="36" height="36" rx="6" fill="#facc15"/><rect x="334" y="168" width="36" height="36" rx="6" fill="#facc15"/><path d="M68 186L132 150" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M268 150L322 186" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M128 144l9 6-9 6z" fill="#a9b7c6"/><path d="M68 186L132 186" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M268 186L322 186" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M128 180l9 6-9 6z" fill="#a9b7c6"/><path d="M68 186L132 222" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M268 222L322 186" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M128 216l9 6-9 6z" fill="#a9b7c6"/><path d="M322 180l10 6-10 6z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M68 186L132 150"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M268 222L322 186"/></circle><text x="102" y="96" font-size="15" text-anchor="middle" fill="#e6edf3">A decisão vai até</text><text x="102" y="116" font-size="15" text-anchor="middle" fill="#e6edf3">quem sabe o motivo</text><text x="102" y="262" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">descentralizar</text><text x="298" y="96" font-size="15" text-anchor="middle" fill="#e6edf3">O dado vai até quem</text><text x="298" y="116" font-size="15" text-anchor="middle" fill="#e6edf3">negocia o volume</text><text x="298" y="262" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">centralizar</text></svg>
```

## Quem decide no organograma e quem decide de fato
Dar papéis não resolve quem manda. Aghion e Tirole separaram duas coisas que a conversa mistura. **Autoridade formal** é o direito de decidir. **Autoridade real** é o controle efetivo sobre a decisão, e ela segue a informação: quem tem o direito e não sabe do que se trata carimba a proposta de quem sabe [@aghion1997, p. 2-3].

A teoria descreve bem o comitê que aprova pedidos de nuvem. Ele recebe 80 pedidos por semana, aprova 80 e acredita que controla. Os autores mostram que a sobrecarga de quem chefia transfere autoridade real para baixo, e que a pressa faz o mesmo [@aghion1997, p. 3]. O comitê paga o preço da centralização, em espera, sem receber o controle.

Entregar o direito de verdade tem dois efeitos. A pessoa se informa mais, porque sabe que não será desautorizada. E a chefia perde controle sobre a escolha [@aghion1997, p. 3]. O bom desenho depende de quanto os objetivos divergem. Daí sai uma regra prática para a nuvem, que é leitura desta aula:

| Decisão | Objetivos divergem? | Informação está com | Quem decide |
|---|---|---|---|
| tamanho de uma máquina | pouco, se as duas contas chegam | engenharia | o time, sem pedir |
| ligar um serviço caro e novo | mais | dividida | o time, com aviso e teto |
| compromisso de três anos | muito: prende todas as áreas | equipe central e compras | centro, ouvindo os times |
| cortar uma folga de segurança | muito | engenharia e risco | liderança, com o risco escrito |

E a quem a equipe de FinOps deve responder, à tecnologia ou a finanças? Não encontramos estudo que compare as duas opções. A pesquisa mais próxima, sobre a governança de TI em geral, acompanhou oito empresas e concluiu que não há um arranjo certo: várias forças agem ao mesmo tempo, e se reforçam, brigam ou se anulam [@sambamurthy1999]. Desconfie de quem oferece o organograma ideal.

Dá para comparar os três desenhos mais comuns pelo que cada um perde:

| Desenho | Ganha | Perde | Combina com |
|---|---|---|---|
| uma equipe central faz tudo | regra única, começo rápido | motivo de cada folga; vira polícia | poucos times, gasto pequeno |
| centro mais uma pessoa de referência em cada área | os dois saberes conversam | tempo dessas pessoas, que precisa sair de algum lugar | a maioria das empresas médias |
| cada time por si, com dado comum | decisão perto do motivo | desconto por volume, comparação | times maduros, com plataforma boa |

O erro frequente no segundo desenho é nomear a pessoa de referência e não tirar nada da agenda dela. Vira título sem hora, e a autoridade real volta para o centro.

A necessidade de dar dono, essa sim, tem apoio amplo entre praticantes. Em uma dissertação da Uninove, 28 de 30 especialistas brasileiros consideraram relevante ou muito relevante definir as responsabilidades de custo ao montar a nuvem de uma empresa nova [@petrili2023, p. 59]. É opinião de quem trabalha com isso, e não medida de resultado.

## Vizinhos com quem FinOps se confunde
**Corte de custos** tem data para acabar e mira um total. FinOps pode terminar em gastar mais, se o gasto traz mais do que custa.

**Contabilidade de custos** responde quanto custou, com regras que valem para o balanço. FinOps responde o que mudar amanhã, com dado do dia e precisão menor. A diferença entre os dois números precisa ser explicada, e não escondida. O tratamento contábil está em [aula:capex].

**Gestão financeira de TI**, chamada ITFM ou TBM, cuida do orçamento inteiro da área, com pessoas, prédios e licenças. Os autores de um estudo na Indonésia a descrevem como pensada para sistemas estáveis, e veem FinOps como a resposta para o gasto que varia depressa [@manurung2026, p. 711]. É uma distinção de origem, e a ampliação de escopo a está apagando.

**Engenharia de confiabilidade** cuida de não cair. É a vizinha com quem FinOps mais precisa conversar, porque a mesma máquina parada é desperdício para uma e proteção para a outra. A parte "Linha por linha" põe as duas na mesma conta.

# imagine
## A horta já foi medida de verdade
A analogia do medidor tem uma versão real. Um estudo nacional nos Estados Unidos comparou prédios de apartamentos que pagavam a água de dois modos. Em uns, cada apartamento tinha medidor e pagava o que usou. Em outros, a conta do prédio era **rateada** por uma fórmula, com número de moradores ou área.

Com medidor próprio, o uso ficou 15,3% menor, com margem de 9,3 pontos para mais ou para menos, depois dos ajustes estatísticos [@mayer2004, p. xxiii]. Com rateio, o estudo não encontrou redução que se distinguisse do acaso [@mayer2004, p. xxiv]. Nos dois casos havia uma conta chegando. O que mudou o comportamento foi a conta **responder ao gesto** de quem a recebia.

Guarde isso para a nuvem. Uma área que recebe 12% do total, por rateio, aprende que pagar é uma fatalidade. Os prédios não foram sorteados para um modo ou outro, então parte da diferença pode vir de quem escolhe instalar medidor. A direção faz sentido; o tamanho exato não se transporta.

## O que a horta esconde
**Vazamento e folga são iguais no medidor.** A poça da história não serve a ninguém. Na nuvem, uma máquina parada pode ser um cano furado ou a caixa-d'água para o dia de seca.

**O medidor também custa.** Alguém instala, lê e discute. Em uma horta de dois canteiros, talvez valha olhar o chão.

**A água não tem outro vendedor.** Você paga a tarifa. Na nuvem há desconto, contrato e, com esforço, outro fornecedor.

**Ninguém é avaliado pelo canteiro.** Em uma empresa, o número de uma equipe pode virar argumento em uma conversa sobre pessoas. É aí que uma prática de aprendizado vira vigilância, e volto a isso em "Quebre de propósito".

# preveja
## Três números disputam a sua atenção
Quem olha a conta da cooperativa costuma apontar os relatórios. O gasto é o número que vem impresso. A sobra é um produto de dois números e exige medir o uso. Falta ainda um terceiro, que quase nunca aparece na planilha: a chance de a sobra poder ser retirada sem machucar ninguém.

Junte os três. Seja $s$ a sobra por mês, $p$ a probabilidade de que ela seja mesmo dispensável, $h$ o número de meses em que o ganho dura e $e$ o esforço de retirar, em dinheiro. O valor esperado de investigar um item é:

$$ V = h\,p\,s - e $$

Com números inventados para a cooperativa e um ano de horizonte:

| Item | Gasto | Sobra $s$ | Chance $p$ | Esforço $e$ | Valor em 12 meses |
|---|---|---|---|---|---|
| relatórios | 900 | 180 | 0,5 | 400 | 680 |
| loja | 700 | 175 | 0,2 | 300 | 120 |
| testes | 400 | 360 | 0,9 | 100 | 3.788 |

A ordem por gasto é relatórios, loja, testes. A ordem por valor começa pelos testes, e com folga. Quanta folga? Pergunte até onde $p$ pode cair antes de os testes perderem para os relatórios. Resolva $12 \times 360\,p - 100 = 680$ e chegue a $p \approx 0{,}18$. A escolha resiste a um erro enorme na estimativa. É isso que permite começar com dados ruins: **nem toda decisão precisa de precisão**, e a conta de sensibilidade diz qual precisa.

O parâmetro $p$ é o que a engenharia sabe e a fatura não. Quando alguém corta sem perguntar, está supondo $p = 1$ em silêncio.

## O que se mediu sobre máquina parada
A intuição de que há muita sobra tem apoio. O tamanho dela depende muito do que se conta.

| Onde | O que se achou | O que isso não diz |
|---|---|---|
| mais de 5 mil servidores do Google, seis meses | a maior parte do tempo entre 10% e 50% do máximo [@barroso2007, p. 34] | que o resto era desperdício |
| todas as máquinas virtuais do Azure, três meses | 60% delas com uso médio de processador abaixo de 20% [@cortez2017] | se a memória estava cheia, ou se havia pico |
| máquinas virtuais em centros de dados próprios, amostra de 2015 | cerca de 30% sem nenhuma atividade em seis meses [@koomey2017] | se a amostra representa o mercado |

Compare a segunda linha com a terceira. Uso baixo e uso nenhum são coisas diferentes. No mesmo estudo do Azure, 40% das máquinas ficavam abaixo de 50% até no percentil 95 dos picos [@cortez2017]. Inverta: a maioria passava de 50% em algum momento. Uma média de 15% com pico de 70% descreve uma máquina de tamanho razoável para um serviço que tem hora.

Barroso e Hölzle, que escreveram sobre os servidores do Google, dizem que essa faixa não é acidente. Ela resulta de boas práticas: um serviço planejado para ficar perto de 100% na média teria dificuldade de cumprir o prazo de resposta [@barroso2007, p. 34]. Quem lê o gráfico sem a frase conclui que o Google desperdiçava metade das máquinas.

## Os erros de previsão que se repetem
**Tomar o tamanho pelo problema.** O maior gasto é o mais discutido, o mais olhado e, muitas vezes, o mais bem cuidado.

**Tomar a média pelo uso.** A média apaga a hora que justificou a compra.

**Tomar pesquisa de opinião por medição.** Circula que cerca de um terço do gasto em nuvem é desperdiçado. Uma revisão sistemática de 2026 abre com a faixa de 30% a 35% e a atribui ao que organizações *relatam* [@anjum2026]. Relato é a impressão de quem responde, sobre algo que muitas dessas pessoas não medem. Use o número como motivo para olhar, e nunca como meta.

**Tomar o primeiro mês pelo ano.** É o erro da parte "Quebre de propósito", e o mais caro.

# rodar
## Antes de achar a sobra, descubra por que a conta mudou
A reunião começou com um pedido de corte. Por trás de um pedido assim costuma haver outra frase: "a conta subiu". Subiu por quê? Toda conta de nuvem é um produto de três números: quanto se atende, quanto se usa por atendimento e quanto custa cada unidade usada.

$$ C = V \times U \times P $$

Uma empresa que cresceu 25% e ganhou desconto de 10% pode ver a conta subir 18% e estar melhor ou pior do que antes. Dá para repartir a mudança entre as três causas com lápis e calculadora. Os números são inventados.

| | Antes | Agora | Mudou |
|---|---|---|---|
| pedidos no mês | 1.000 | 1.250 | × 1,25 |
| uso por pedido | 2,0 | 2,1 | × 1,05 |
| preço da unidade | 1,00 | 0,90 | × 0,90 |
| **conta** | **2.000** | **2.362,50** | **× 1,18125** |

A conta subiu 362,50. Para repartir esse valor, use o logaritmo natural, a tecla **ln** da calculadora. Ele troca multiplicação por soma, e somas se repartem sem briga.

1. Tire o logaritmo de cada mudança. Pedidos: $\ln 1{,}25 = 0{,}2231$. Uso: $\ln 1{,}05 = 0{,}0488$. Preço: $\ln 0{,}90 = -0{,}1054$.
2. Some os três: 0,1666. É também o logaritmo de 1,18125, como deveria.
3. Divida a alta por essa soma: $362{,}50 \div 0{,}1666$ dá cerca de 2.176. É quanto vale, em dinheiro, cada unidade de logaritmo.
4. Multiplique cada logaritmo por 2.176.

| Causa | Conta | Efeito por mês |
|---|---|---|
| pedidos | 2.176 × 0,2231 | +486 |
| uso por pedido | 2.176 × 0,0488 | +106 |
| preço | 2.176 × (−0,1054) | −229 |
| **soma** | | **+363** |

A maior parte da alta é cliente novo. O preço ajudou. E existe uma terceira causa escondida: cada pedido passou a usar 5% a mais, o que custa 106 por mês. É a única linha que pede otimização. Quem corta 10% do total castiga o crescimento e não encosta nela.

O método se chama índice de Divisia de média logarítmica. Vem da economia da energia, onde responde à mesma pergunta sobre o consumo de um país [@ang2005]. A graça dele é não deixar resto, e isso se prova em duas linhas.

::: demonstracao A repartição fecha sempre
Seja $w = (C_1 - C_0)/\ln(C_1/C_0)$ e dê a cada causa o efeito $w\ln(x_1/x_0)$. A soma dos três efeitos é $w\left[\ln\frac{V_1}{V_0} + \ln\frac{U_1}{U_0} + \ln\frac{P_1}{P_0}\right] = w\ln\frac{V_1U_1P_1}{V_0U_0P_0} = w\ln\frac{C_1}{C_0} = C_1 - C_0$.
Se $C_1 = C_0$, use $w = C_0$, que é o limite da fração.
:::

A repartição é contábil. Ela diz *quanto* cada fator pesou e não diz *por que* mudou. O uso por pedido pode ter subido por um defeito, ou porque a loja passou a mostrar fotos melhores e vende mais. Escolher a unidade certa para $V$ é a aula [aula:unitario].

## Ver muda o comportamento, menos do que se promete
A reunião supõe que mostrar o uso leva alguém a agir. Quanto disso é verdade? Sobre nuvem, não encontramos nesta busca nenhum experimento com grupo de comparação. O campo que mais testou a pergunta é o da energia elétrica em casa. A semelhança é boa: consumo invisível, conta que chega depois, decisão espalhada entre muita gente.

Uma metanálise reuniu 156 ensaios de campo, de 1975 a 2012. Em média, quem recebeu informação reduziu o consumo em 7,4%. O efeito **diminuía conforme o estudo era mais rigoroso** [@delmas2013, p. 729]. A análise por tipo de informação traz três recados:

- consultoria feita para aquela casa esteve entre as estratégias que mais funcionaram [@delmas2013, p. 735];
- dicas genéricas de economia não reduziram o consumo [@delmas2013, p. 735];
- informar quanto dinheiro se poderia poupar, ou pagar por economia, veio acompanhado de *aumento* de consumo em parte dos modelos [@delmas2013, p. 736].

O terceiro recado incomoda, porque FinOps fala em dinheiro o tempo todo. Uma explicação dos autores é que a pessoa descobre que a economia é pequena e se sente autorizada a gastar [@delmas2013, p. 736]. A leitura desta aula: mostrar "você poderia economizar 11 por mês" a uma pessoa que ganha muito mais do que isso por hora ensina que não vale a pena. O custo precisa chegar somado, no nível em que ele pesa, e com um gesto possível ao lado.

Uma diferença joga a favor da nuvem. A casa economiza com esforço repetido, como apagar a luz. Um time pode mudar uma configuração uma vez e o ganho corre sozinho, até alguém mudar de novo.

## Quem escolhe o tamanho vê só metade da conta
Antes da reunião, alguém escolheu quanta máquina reservar. Vamos refazer essa escolha com números inventados. A necessidade da semana é incerta, com média 100 e desvio 20. Cada unidade reservada custa 1. Cada unidade que falta custa 20, em venda perdida e gente acordada de madrugada.

Quem decide sente uma parte $\alpha$ da fatura e uma parte $\beta$ da falta. A empresa sente as duas inteiras. A pergunta é que capacidade cada pessoa escolhe em seu próprio interesse, e o que essa escolha custa **à empresa**.

A conta tem três etapas. Faça a primeira linha comigo.

1. **O risco aceito.** Vale a pena reservar mais uma unidade enquanto a chance de ela ser necessária, vezes 20, passar do custo de 1. O ponto de parada é $1/20 = 5\%$.
2. **A capacidade.** Em uma curva em forma de sino, 5% dos casos ficam além de 1,645 desvio acima da média. A capacidade é $100 + 1{,}645 \times 20 = 132{,}9$.
3. **O custo para a empresa.** A fatura é de 132,9. Mesmo com essa folga, faltam em média 0,418 unidade por semana, valor que sai da tabela da curva normal. A falta custa $0{,}418 \times 20 = 8{,}4$. O total é 141,3.

Para as outras pessoas, muda o risco. Quem sente um décimo da fatura e a falta inteira aceita $0{,}1/20 = 0{,}5\%$. Quem sente a fatura inteira e um quarto da falta aceita $1/5 = 20\%$.

| Quem decide | Sente da fatura | Sente da falta | Risco aceito | Capacidade | Fatura | Falta | Total |
|---|---|---|---|---|---|---|---|
| a empresa inteira | tudo | tudo | 5,0% | 132,9 | 132,9 | 8,4 | 141,3 |
| quase não vê a fatura | 10% | tudo | 0,5% | 151,5 | 151,5 | 0,6 | 152,1 |
| só a fatura pesa | tudo | 25% | 20,0% | 116,8 | 116,8 | 44,7 | 161,5 |
| metade de cada uma | 50% | 50% | 5,0% | 132,9 | 132,9 | 8,4 | 141,3 |

Leia a coluna do total. Quem quase não vê a fatura reserva 151,5 e custa cerca de 11 a mais do que o melhor possível. É o desperdício de que FinOps fala. Agora a terceira linha: quem é cobrado pela fatura e sente pouco a falta reserva 116,8, e a empresa perde 20,2. **Neste caso, a cura pela metade custa quase o dobro da doença.**

A quarta linha é a mais útil. Quem sente metade da fatura *e* metade da falta escolhe exatamente o que a empresa escolheria. Ninguém precisa carregar o peso inteiro. As duas partes precisam ser iguais. A prova está na próxima parte.

Refaça a primeira linha no papel com a falta custando 3, e não 20. O risco aceito sobe para $1/3$, que fica 0,431 desvio acima da média, e a capacidade cai para $100 + 0{,}431 \times 20 = 108{,}6$. A folga certa encolhe de 32,9 para 8,6, porque faltar passou a custar pouco. É o ambiente de testes da cooperativa.

## O que a rotina segura
O fim da reunião deu um dono ao ganho. Quanto vale isso? Suponha que, a cada mês, 5% da economia que resta se desfaz. Uma revisão recupera, por mês, uma fração do que se perdeu. Os 5% são inventados.

Acompanhe os dois primeiros meses, partindo de 360.

- **Sem rotina.** No mês 1 restam $360 \times 0{,}95 = 342$. No mês 2, $342 \times 0{,}95 = 324{,}9$.
- **Com revisão de 10%.** No mês 1 também restam 342, porque ainda não havia nada a recuperar. No mês 2 vazam 17,1, e a revisão devolve um décimo dos 18 perdidos, ou 1,8. Restam 326,7.

Repetindo a mesma conta mês a mês, em uma folha ou em uma planilha:

| Mês | Sem rotina | Revisão de 10% | Revisão de 30% |
|---|---|---|---|
| 0 | 360 | 360 | 360 |
| 6 | 265 | 285 | 312 |
| 12 | 195 | 257 | 309 |
| 24 | 105 | 242 | 309 |
| 48 | 31 | 240 | 309 |

Onde a queda para? No ponto em que o que vaza é igual ao que volta. Com erosão $e$, revisão $r$ e uma fração $x$ do ganho ainda de pé, isso é $e\,x = r\,(1-x)$, e então $x = r/(e+r)$.

| Revisão por mês | Conta | Parte do ganho que fica |
|---|---|---|
| 10% | 10 ÷ 15 | 67% |
| 30% | 30 ÷ 35 | 86% |
| 45% | 45 ÷ 50 | 90% |

Sem rotina, metade do ganho some perto do primeiro aniversário. Com rotina, o ganho para de cair e se acomoda em um patamar. O patamar depende da corrida entre duas velocidades, e não do tamanho da campanha.

```svg alt="Três curvas que partem de 360. A verde, com revisão de 30%, estabiliza perto de 309. A amarela, com 10%, perto de 240. A vermelha, sem rotina, cai até cerca de 31 em 48 meses" legenda="Economia que resta a cada mês. As três começam iguais. O que as separa é a velocidade da revisão, e cada linha com revisão para em um patamar."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><g stroke="#2b3a4a" stroke-width="1.5"><path d="M56 40H372M56 130H372M56 220H372"/></g><text x="48" y="225.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="48" y="135.0" font-size="15" text-anchor="end" fill="#a9b7c6">180</text><text x="48" y="45.0" font-size="15" text-anchor="end" fill="#a9b7c6">360</text><text x="56.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="134.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="212.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="290.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">36</text><text x="368.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">48</text><text x="214" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">meses depois da campanha</text><path d="M56 40L62 49L69 58L76 66L82 73L88 81L95 88L102 94L108 101L114 107L121 112L128 118L134 123L140 128L147 132L154 137L160 141L166 145L173 149L180 152L186 155L192 159L199 162L206 165L212 167L218 170L225 173L232 175L238 177L244 179L251 181L258 183L264 185L270 187L277 189L284 190L290 192L296 193L303 194L310 196L316 197L322 198L329 199L336 200L342 201L348 202L355 203L362 204L368 205" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="7 5"/><path d="M56 40L62 49L69 57L76 63L82 69L88 73L95 77L102 81L108 84L114 86L121 88L128 90L134 91L140 93L147 94L154 95L160 96L166 96L173 97L180 97L186 98L192 98L199 98L206 99L212 99L218 99L225 99L232 99L238 99L244 99L251 100L258 100L264 100L270 100L277 100L284 100L290 100L296 100L303 100L310 100L316 100L322 100L329 100L336 100L342 100L348 100L355 100L362 100L368 100" fill="none" stroke="#facc15" stroke-width="3.5" stroke-dasharray="3 4"/><path d="M56 40L62 49L69 55L76 59L82 61L88 63L95 64L102 64L108 65L114 65L121 65L128 65L134 66L140 66L147 66L154 66L160 66L166 66L173 66L180 66L186 66L192 66L199 66L206 66L212 66L218 66L225 66L232 66L238 66L244 66L251 66L258 66L264 66L270 66L277 66L284 66L290 66L296 66L303 66L310 66L316 66L322 66L329 66L336 66L342 66L348 66L355 66L362 66L368 66" fill="none" stroke="#34d399" stroke-width="3.5"/><text x="370" y="56" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">revisão de 30%</text><text x="370" y="120" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">revisão de 10%</text><text x="370" y="186" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">sem rotina</text></svg>
```

## A erosão foi medida, em outro lugar
Prédios comerciais passam por um ajuste chamado recomissionamento: uma equipe revê controles e horários, sem grande obra. É o parente mais próximo de uma campanha de FinOps. Oito prédios foram acompanhados na Califórnia. A economia de eletricidade foi de cerca de 10,5% no segundo ano e de 8% no quarto [@bourassa2004, p. 1]. Isso equivale a perder perto de 13% do ganho por ano, conta desta aula.

Com 234 mil casas sorteadas entre receber e não receber relatórios de consumo, a queda também foi medida. Quando os relatórios pararam, depois de uns dois anos, o efeito caiu de 10% a 20% por ano. Onde continuaram, ele ficou de 50% a 60% mais forte do que onde pararam [@allcott2014, p. 3005].

Há uma descoberta mais fina no mesmo estudo. Depois do *primeiro* relatório, as casas reduziam o consumo em poucos dias e recaíam em seguida. Após quatro relatórios, esse vaivém ficou umas cinco vezes menor [@allcott2014, p. 3004]. Os autores leem isso como a formação de um estoque: hábito novo, lâmpada nova. Para FinOps, a sugestão é clara, ainda que por analogia. **O primeiro painel provoca um susto. É a repetição que constrói a capacidade.** E a frequência pode cair depois que o hábito se instala.

# linhas
## A quinta linha não diz qual seria o uso certo
"Testes custam 400, e 10% disso é usado." O número só vira acusação se soubermos quanto uso seria bom. Cem por cento? A teoria das filas responde que não, e Mendelson mostrou isso para a gestão de computadores em 1985.

A ideia: quando a máquina fica cheia, o trabalho espera. A espera custa a alguém, mesmo que não apareça na fatura. O melhor uso equilibra o preço da máquina e o preço da espera.

::: teorema Uso ótimo com custo de espera [@mendelson1985, p. 317]
Uma máquina de capacidade $\mu$ recebe $\lambda$ trabalhos por hora, e $\rho = \lambda/\mu$ é o uso. Manter a capacidade custa $b\mu$. Cada trabalho dentro do sistema custa $v$ por hora de espera. O valor do serviço é $k\ln\lambda$. Se o número médio de trabalhos presentes é $L = f(\rho)$, a escolha que maximiza o valor líquido satisfaz

$$ \rho\, f'(\rho) = \frac{k}{v} \qquad\text{e}\qquad \mu = \frac{k}{b} $$
:::

::: demonstracao Conferida passo a passo
O valor líquido por hora é $G(\lambda,\mu) = k\ln\lambda - v\,f(\lambda/\mu) - b\mu$.

Derive em $\lambda$ e iguale a zero: $k/\lambda = v f'(\rho)/\mu$. Multiplique por $\lambda$: $k = v\,\rho f'(\rho)$. É a primeira condição.

Derive em $\mu$. A derivada de $\lambda/\mu$ é $-\lambda/\mu^2$, e então $v f'(\rho)\,\lambda/\mu^2 = b$. O lado esquerdo é $v\,\rho f'(\rho)/\mu$, que pela primeira condição vale $k/\mu$. Logo $k/\mu = b$ e $\mu = k/b$.

Falta garantir que é um máximo. Escreva $\rho\mu$ no lugar de $\lambda$. Fica $G = k\ln\rho - v f(\rho) + k\ln\mu - b\mu$. A função se separa em duas, uma em $\rho$ e outra em $\mu$. Com $f$ convexa, cada parte é estritamente côncava, e o ponto encontrado é o único máximo.
:::

A separação guarda uma surpresa. **O uso ótimo não depende do preço da máquina.** Ele depende de $k/v$: quanto vale o serviço em relação a quanto dói esperar. Preço mais alto manda comprar menos capacidade, com o mesmo uso. O resultado vale para esta forma de valor, a do logaritmo; com outra, o preço entra.

Para a fila mais comum dos livros, com chegadas ao acaso e um atendente, $f(\rho) = \rho/(1-\rho)$. Então $\rho/(1-\rho)^2 = k/v$, que é uma equação do segundo grau. Com $x = k/v$:

$$ \rho^* = \frac{2x + 1 - \sqrt{4x+1}}{2x} $$

| Valor do serviço sobre dor da espera, $x$ | 1 | 4 | 10 | 20 | 50 | 100 |
|---|---|---|---|---|---|---|
| uso ótimo $\rho^*$ | 38% | 61% | 73% | 80% | 87% | 91% |

```svg alt="Curva do uso ótimo contra o valor do serviço dividido pela dor da espera. Vale 38% em 1, 73% em 10 e 87% em 50, e se aproxima de 100% sem chegar" legenda="Ande da esquerda para a direita. Quando esperar dói pouco, a máquina pode ficar cheia. Quando dói muito, o certo é deixá-la longe do limite. Modelo de uma fila, não medição."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><g stroke="#2b3a4a" stroke-width="1.5"><path d="M56 40H376M56 130H376M56 220H376"/></g><text x="48" y="225" font-size="15" text-anchor="end" fill="#a9b7c6">0%</text><text x="48" y="135.0" font-size="15" text-anchor="end" fill="#a9b7c6">50%</text><text x="48" y="45" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><text x="59.1" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="133.5" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">25</text><text x="211.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">50</text><text x="288.5" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">75</text><text x="366.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><path d="M56.8 189.1L57.5 171.8L58.3 160.0L59.1 151.2L59.9 144.4L60.6 138.7L61.4 134.0L62.2 130.0L63.0 126.5L63.8 123.4L64.5 120.6L65.3 118.2L66.1 115.9L66.8 113.9L67.6 112.0L68.4 110.3L69.2 108.7L70.0 107.2L70.7 105.8L71.5 104.5L77.7 96.4L83.9 90.8L90.1 86.7L96.3 83.5L102.5 80.9L108.7 78.7L114.9 76.8L121.1 75.2L127.3 73.8L133.5 72.6L139.7 71.5L145.9 70.5L152.1 69.6L158.3 68.7L164.5 68.0L170.7 67.3L176.9 66.6L183.1 66.0L189.3 65.4L195.5 64.9L201.7 64.4L207.9 63.9L214.1 63.5L220.3 63.1L226.5 62.7L232.7 62.3L238.9 62.0L245.1 61.6L251.3 61.3L257.5 61.0L263.7 60.7L269.9 60.4L276.1 60.1L282.3 59.9L288.5 59.6L294.7 59.4L300.9 59.1L307.1 58.9L313.3 58.7L319.5 58.5L325.7 58.3L331.9 58.1L338.1 57.9L344.3 57.7L350.5 57.5L356.7 57.4L362.9 57.2" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="59" cy="151" r="6" fill="#facc15"/><circle cx="87" cy="89" r="6" fill="#facc15"/><circle cx="211" cy="64" r="6" fill="#facc15"/><text x="78" y="157" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">38%</text><text x="96" y="108" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">73%</text><text x="212" y="86" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">87%</text><text x="216" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">valor do serviço sobre</text><text x="216" y="282" font-size="15" text-anchor="middle" fill="#a9b7c6">a dor da espera (x)</text><text x="230" y="180" font-size="15" text-anchor="middle" fill="#e6edf3">o uso certo sobe</text><text x="230" y="200" font-size="15" text-anchor="middle" fill="#e6edf3">e nunca chega a 100%</text></svg>
```

Mendelson escreve a conclusão com todas as letras: levando em conta a espera de quem usa, taxas de uso que parecem baixas são muitas vezes ótimas [@mendelson1985, p. 313]. Ele acrescenta um segundo resultado, contra o hábito contábil. Cobrar de quem usa até recuperar 100% do custo leva a usar o computador de menos, e a cobrança que mais beneficia a empresa deixa o centro com déficit [@mendelson1985, p. 313]. Quem pretende repassar cada centavo da nuvem às áreas deve conhecer esse resultado. O repasse é assunto de [aula:showback].

E os testes da cooperativa? Eles estão a 10%. Para esse uso ser ótimo, $x$ teria de ser 0,12, ou seja, $v$ teria de ser umas oito vezes $k$: esperar teria de doer muito mais do que o serviço vale. Para um teste que roda de madrugada, sem ninguém olhando, isso não se sustenta. A quinta linha é mesmo uma acusação, e agora há um argumento.

## A sexta linha é uma escolha sobre risco
"A loja guarda folga de propósito." De propósito quanto? O modelo da parte "Veja acontecer" responde, e a prova é curta.

::: teorema Escolha alinhada
Seja $D$ a necessidade, com distribuição contínua e crescente. Cada unidade reservada custa $c$ e cada unidade em falta custa $\ell$, com $c < \ell$. Quem decide sente $\alpha c$ e $\beta\ell$, com $0 < \alpha c < \beta \ell$. A escolha dessa pessoa coincide com a da empresa se, e somente se, $\alpha = \beta$.
:::

::: demonstracao
A empresa minimiza $cq + \ell\,\mathbb{E}[(D-q)^+]$. A derivada em $q$ é $c - \ell\Pr(D>q)$, crescente em $q$. O mínimo está onde $\Pr(D>q) = c/\ell$.

Para quem decide, o mesmo cálculo dá $\Pr(D>q) = \alpha c/(\beta\ell)$.

Como a distribuição é contínua e crescente, cada risco corresponde a uma única capacidade. As escolhas coincidem exatamente quando $\alpha c/(\beta\ell) = c/\ell$, isto é, quando $\alpha = \beta$.
:::

A regra $\Pr(D>q) = c/\ell$ é antiga: é o problema de quem vende jornal e precisa decidir quantos comprar de madrugada. O uso dela para dividir responsabilidade é desta aula. Dele saem quatro avisos.

**Quem só vê a fatura corta demais.** Com $\beta$ pequeno, o risco aceito sobe. É o caso de uma meta de corte entregue a uma equipe que não responde por queda.

**Quem só vê a queda reserva demais.** Com $\alpha$ pequeno, o risco desce até quase zero. É o caso de quem é acordado de madrugada e nunca viu a conta. O nome disso é incentivo, e palestra de conscientização não muda $\alpha$.

**Uma parte igual já alinha, por menor que seja.** Uma pessoa não precisa pagar a nuvem do próprio bolso. Precisa que os dois números cheguem com o mesmo peso. Na prática: o painel que mostra custo mostra também tempo de resposta e falhas, na mesma página e na mesma reunião.

**O modelo tem limites.** Ele supõe que $\ell$ é conhecido, e em geral não é. Supõe uma escolha por semana, quando a nuvem permite mudar em minutos, o que reduz a folga necessária. E supõe que as pessoas reagem ao que sentem com cálculo. Serve para mostrar a direção do erro.

O padrão existe fora da computação. Na Califórnia, moradores que pagam o próprio aquecimento têm 16% mais chance de baixar a temperatura à noite do que aqueles cuja conta está embutida no aluguel [@gillingham2012]. O próprio artigo conclui que corrigir esse tipo de desencontro traria economia total pequena. Guarde as duas metades: o incentivo muda o gesto, e o gesto nem sempre muda muito a conta.

## A partir de que gasto uma equipe se paga
A segunda linha pede 200 por mês. Uma pessoa dedicada a achar esses 200 custaria muito mais do que isso. FinOps tem custo fixo, e a teoria da aula permite calcular quando ele compensa.

Seja $F$ o custo mensal da prática, em tempo de gente e ferramenta. Seja $s$ a fração da conta que uma boa rodada consegue tirar, e $r/(e+r)$ a parte que fica de pé, com a erosão $e$ e a revisão $r$ da parte "Veja acontecer". A prática se paga quando

$$ G \;\ge\; \frac{F}{s}\cdot\frac{e+r}{r} $$

Com números inventados: uma pessoa em meio período e uma ferramenta custam 20 mil por mês. Uma rodada tira 10%. Sobra 67% do ganho com revisão fraca, e 90% com revisão forte. O gasto mínimo é de 299 mil por mês no primeiro caso e de 222 mil no segundo. Com uma equipe de 60 mil, os mínimos vão a 896 e 667 mil.

A conta tem três usos. Ela dá à empresa pequena a permissão de **não ter equipe**: uma pessoa, uma hora por mês, um alerta. Ela mostra que melhorar a manutenção vale tanto quanto achar mais cortes. E ela impede a pergunta de nunca ser feita ao próprio time de FinOps: a sua prática cabe no que ela poupa? O que fica fora é o valor de decidir melhor sem gastar menos, que costuma ser o argumento real em empresas que crescem.

## Seis princípios, lidos como hipóteses
A fundação publicou seis princípios [@fofprincipios]. A versão que a Microsoft documenta tem redação mais nova [@msfinops]. Comparar as duas mostra para onde a prática andou.

| Assunto | Texto de 2022 | Texto mais novo | O que mudou |
|---|---|---|---|
| colaborar | os times precisam colaborar | igual | nada |
| dono | cada um é dono do seu uso de *nuvem* | do seu uso de *tecnologia* | o escopo cresceu |
| centro | um time central *conduz* FinOps | FinOps deve ser *habilitado* pelo centro | o centro perdeu o volante |
| dado | relatórios acessíveis e a tempo | dado acessível, a tempo e *exato* | entrou a exatidão |
| valor | o valor de negócio *da nuvem* guia decisões | o valor de negócio guia decisões de *tecnologia* | o escopo cresceu |
| custo que varia | aproveite que a nuvem cobra pelo uso | igual | nada |

A terceira linha é a mais interessante. Ela conta, em uma troca de verbo, o que a tabela dos papéis explicou por teoria: a equipe central não tem o conhecimento para conduzir. A quarta linha traz um conflito que o texto não resolve. **Rápido e exato brigam.** A fatura fecha depois do mês, com créditos e ajustes, e o dado do dia é uma estimativa. Quem exige exatidão antes de mostrar espera; quem mostra antes erra e perde confiança. A saída usual é declarar a diferença: "estimativa do dia, muda até 5% no fechamento", com o número medido na sua casa.

Dá para calcular de que lado errar. Um recurso ligado por engano custa 400 por dia. Pela fatura fechada, ele aparece até 35 dias depois, e já levou 14.000. Pela estimativa do dia, com 5% de erro, ele aparece em dois dias, e levou 800. Errar 5% sobre 400 é errar 20. **Para achar o que fugiu, rápido ganha de exato por larga margem.** Para cobrar de uma área ou fechar o balanço, a ordem se inverte, porque ali o erro vira disputa e não há pressa. São dois usos, com dois números, e cada um precisa do nome escrito ao lado.

Trate cada princípio como hipótese a testar, porque é isso que eles são. Foram propostos por praticantes e lapidados pela experiência, como a própria página diz [@fofprincipios]. Não são achados de pesquisa.

## A sétima linha pede uma regra: o caso do governo federal brasileiro
"Ninguém sabe dizer por que os testes ficam ligados." No setor público, essa frase tem consequência jurídica. A Portaria SGD/MGI nº 5.950, de 2023, dá o modelo de contratação de nuvem para os órgãos federais do SISP. O item 20 do Anexo I trata de gerenciar custos [@portaria5950]. Em palavras desta aula:

- o pagamento segue os limites de cada ordem de serviço;
- cada carga de trabalho precisa de planejamento, de **cota** que limite o consumo e de **alerta** quando o gasto chega a certos valores;
- o gerenciamento de custos é responsabilidade da empresa contratada, segundo diretrizes do órgão;
- o órgão pode contratar uma auditoria técnica especializada, para garantir que os recursos sejam bem usados.

Leia o terceiro ponto com o teorema na mão. Quem intermedeia a nuvem recebe, em alguns arranjos, conforme o consumo. Entregar a essa parte a tarefa de reduzir o consumo é dar a decisão a alguém com $\alpha$ próximo de zero, ou negativo. A norma parece perceber o risco: exige cota, alerta e diretriz do órgão, e abre a porta da auditoria. A matriz de responsabilidades que ela traz como exemplo também mantém o órgão com parte da responsabilidade sobre os custos. O desenho do pagamento em cada contrato é que decide se o conflito existe.

Lida no Diário Oficial em 26/12/2026, no texto de publicação. Se você trabalha em um órgão público, confira se houve alteração e procure a área de contratações: esta leitura não é orientação jurídica.

# quebre
## "Economizamos 360 por mês" costuma ser uma frase sem dado
O relatório da cooperativa repete a promessa do primeiro dia. Parece descuido de um time pequeno. O órgão de auditoria do Congresso dos Estados Unidos encontrou o mesmo em escala de governo. Dezesseis órgãos federais foram examinados. Treze relataram, juntos, 291 milhões de dólares poupados com nuvem desde 2014. Para 411 dos 488 investimentos analisados, 84%, ninguém conseguiu apresentar dado de economia [@gao2019, p. 29-30].

As razões registradas servem de lista de conferência para qualquer empresa: os sistemas de gestão não tinham onde anotar a economia, cada órgão calculava de um jeito, a regra não exigia separar a nuvem do resto, e em alguns casos a migração não economizou nada [@gao2019, p. 31]. Um órgão disse ainda que era difícil acompanhar porque o custo oscila com o uso [@gao2019, p. 27]. É o problema que FinOps promete resolver, dito por quem não resolveu.

O que falta ali é um **contrafactual**: quanto teria sido a conta sem a mudança. A medida honesta tem três campos: o que se esperava gastar, o que se gastou, e por que a diferença se deve à ação e não ao movimento. Como montar essa conta é assunto de [aula:antifinops].

## Otimizar sem ver: o retrato de seis empresas
Um estudo de 2025 entrevistou seis pessoas, de seis empresas de tecnologia da Indonésia, com gasto anual de nuvem entre 1 e 12,5 milhões de dólares [@manurung2026, p. 712]. Mapeou o que cada empresa fazia. O padrão é nítido [@manurung2026, p. 715]:

| Prática | Empresas, de 6 |
|---|---|
| desligam e ajustam o tamanho das máquinas | 5 |
| usam desconto por compromisso ou capacidade sobrando | 4 |
| têm custo centralizado, sem mostrar nem cobrar das áreas | 6 |
| não ligam custo a valor de negócio | 6 |
| não veem consciência de custo na engenharia | 5 |

As empresas otimizam e não alocam. A fase do meio existe sem a primeira e sem a terceira. O texto oficial põe ver, otimizar e operar em sequência; a prática começou pelo que dava resultado imediato e cabia em uma equipe.

Cuidado com o tamanho da prova. São seis entrevistas, uma por empresa, com pessoas da infraestrutura. Quem respondeu que "a engenharia não liga para custo" foi alguém de fora dela. A nota de maturidade que o estudo calcula tem um problema próprio, que a aula seguinte examina.

## Um corte de 80 milhões antes de assinar o contrato
Nem toda economia vem de desligar. Em 2023 e 2024, o Tribunal de Contas da União acompanhou uma compra conjunta de serviços de intermediação de nuvem, dele próprio, da Controladoria-Geral da União e do Conselho Nacional de Justiça. O valor passava de 286 milhões de reais em trinta meses. Entre os riscos apontados estava um orçamento que não refletia a necessidade real. A CGU revisou a conta e reduziu a sua parte de 164 para 84 milhões [@tcu2024].

O gesto que valeu 80 milhões foi perguntar "de quanto vocês precisam?" antes da assinatura. Está na fase de ver, aplicada ao futuro. Não se sabe quanto do valor cortado teria sido gasto, porque orçamento é teto, e a notícia do tribunal não diz. Vale a mesma cautela da frase dos 360.

## Automatizar o corte errado
Se o problema é falta de tempo, por que não entregar tudo a um programa que ajusta sozinho? Uma dissertação da UFPE de 2026 mostra uma falha dessa ideia. O mecanismo comum de ajuste automático olha processador e memória de cada serviço. Quando um serviço adoece, os que dependem dele ficam lentos e parecem sobrecarregados. O programa compra máquina para os que mostram o sintoma, e a causa continua lá [@silva2026, p. 8].

A autora propõe procurar primeiro a origem, seguindo o mapa de quem chama quem. No experimento, com uma loja de demonstração de onze serviços e cinco repetições por cenário, o custo por incidente caiu 67%. Ela registra também onde o método falha: com pouco tráfego, não há variação suficiente para achar a causa. É um laboratório pequeno. A lição de fundo viaja melhor do que o número: **automação executa a fase de otimizar com a compreensão que a fase de ver lhe deu**.

## A armadilha que come a terceira fase
Por que tanta gente deixa de operar? Falta de disciplina é a resposta que os chefes costumam dar. Repenning e Sterman estudaram o assunto em mais de uma dezena de casos, em telecomunicações, semicondutores, automóveis e outros setores, e chegaram a outra [@repenning2001, p. 65].

O raciocínio cabe em quatro passos. A capacidade de fazer bem é um **estoque**: enche com tempo dedicado a melhorar e vaza sozinha [@repenning2001, p. 67]. Quando aperta, as pessoas trocam melhoria por entrega. O resultado sobe *na hora*, porque o estoque demora a vazar. Meses depois ele cai, o aperto aumenta, e troca-se mais melhoria por entrega. Os autores chamam isso de armadilha da capacidade [@repenning2001, p. 73].

O período de graça é o veneno. Quem cancela a revisão mensal de custos vê, naquele mês, mais tempo e a mesma conta. A lição aprendida é que a revisão não servia. O título do artigo resume a injustiça: ninguém recebe crédito por resolver o problema que não aconteceu.

Dois remédios saem do modelo. **Reserve o tempo da melhoria antes de medir a entrega**, e não com o que sobrar. **Mostre o ganho mantido**, e não só o ganho novo. Um relatório que só celebra corte premia quem deixa sujar para limpar.

A pesquisa dos prédios dá apoio modesto à ideia de que manter depende de aprender. Os quatro locais que citaram treinamento como principal benefício tiveram boa economia e boa duração. O que não viu valor nenhum no treinamento teve a menor duração [@bourassa2004, p. 10]. São oito prédios, sem sorteio, então isso é uma pista.

## Quando a folga cortada era a capacidade de mudar
O teorema do uso ótimo trata a folga como proteção contra fila. Existe outra: a folga em que se experimenta. Nohria e Gulati estudaram 264 departamentos de duas multinacionais e propuseram uma curva em forma de U invertido. Folga de menos sufoca o experimento, e folga demais afrouxa a disciplina sobre ele [@nohria1996].

Traduza com cautela, porque o estudo fala de departamentos, e não de servidores. O ambiente que uma pessoa liga para testar uma ideia aparece no painel como ocioso. Se cada recurso precisa de justificativa prévia, a empresa economiza na conta e paga em ideias que ninguém tentou. Esse segundo valor não aparece em relatório. A saída razoável é dar um **orçamento de experimento** com data de fim, em vez de caçar cada máquina.

## O preço não é um dado da natureza
FinOps ensina a usar menos e a negociar melhor. As duas ações aceitam o mercado como ele é. A autoridade britânica de concorrência concluiu em julho de 2025 que a concorrência em nuvem não funciona bem. AWS e Microsoft tinham, cada uma, de 30% a 40% do mercado de infraestrutura no Reino Unido e no Espaço Econômico Europeu, com retornos por anos bem acima do custo de capital. Menos de 1% dos clientes trocava de fornecedor por ano [@cma2025].

Isso delimita a prática. Uma equipe excelente de FinOps, em um mercado assim, otimiza dentro de um preço que não controla. A alavanca maior pode estar em uma decisão de arquitetura que mantenha a porta de saída aberta, tema de [aula:lockin], ou fora da empresa, com o regulador.

Há quem conclua o oposto e recomende sair da nuvem. Uma firma de investimento estimou, em 2021, que 50 empresas de software abertas em bolsa perdiam juntas cerca de 100 bilhões de dólares de valor de mercado por causa do custo da nuvem [@wang2021]. A conta merece leitura crítica. Ela supõe economia de metade do gasto e multiplica o lucro extra por um índice de mercado daquele ano. Não desconta o risco da mudança nem o tempo das pessoas. Vale como provocação sobre escala, e não como estimativa para a sua empresa. A comparação de anos inteiros, com pessoas e saída, está em [aula:tco].

## Quem perde
**Quem recebe a tarefa sem receber o tempo.** "Todo mundo é dono do próprio uso" pode significar mais autonomia. Pode significar também que uma tarefa de compras e finanças foi parar no fim do dia de quem programa. O sinal é a conta: a meta de custo entrou no trimestre, e o que saiu para ela caber?

**Quem trabalha onde a conta aparece.** Áreas de dados, segurança e plataforma concentram gasto que serve a todas as outras. Um ranking de "maiores gastadores" põe essas pessoas na berlinda por prestar um serviço comum.

**Quem paga o custo que saiu da fatura.** Apagar cópias de segurança, reduzir registros e adiar atualização baixam a conta. O risco vai para clientes, para o plantão e para quem auditará depois.

**Quem é medido por nome.** O dado de custo por pessoa existe em quase toda nuvem. Usá-lo para comparar pessoas transforma aprendizado em medo, e medo ensina a esconder. Mantenha a menor unidade em *time e serviço*. Os limites legais do uso de dados de quem trabalha estão em [aula:dadospessoastime].

## O que a evidência sustenta hoje
| Afirmação | O que existe | Confiança |
|---|---|---|
| há muita máquina ociosa | medições grandes, em nuvem e fora dela | alta para a existência, baixa para o tamanho |
| mostrar uso reduz uso | experimentos em energia; em nuvem, relatos | média, por analogia |
| medir de perto funciona melhor que ratear | água em prédios, sem sorteio | média, por analogia |
| ganhos se desfazem sem rotina | experimento em energia, oito prédios | média, por analogia |
| empresas maduras em FinOps lucram mais | não encontramos estudo com comparação nesta busca | nenhuma |

A última linha é a que os folhetos mais usam. A revisão sistemática de 2026 ajuda a entender o vazio: de 75 estudos acadêmicos sobre aprendizado de máquina aplicado a custo de nuvem, 19% relatavam o resultado em dinheiro [@anjum2026]. Mede-se o acerto do modelo, e esquece-se o efeito na conta.

# agora
## Uma folha para a segunda-feira
Uma pessoa que cuida de um serviço preenche isto em uma hora, com quem usa ao lado. O exemplo é da cooperativa.

| Campo | Preenchido | Que evidência sustenta o campo |
|---|---|---|
| serviço e dono | testes, Rui | medir de perto muda mais do que ratear |
| gasto e uso | 400 por mês, 10% | uso medido na hora de pico, além da média |
| nome da sobra | desperdício | uso baixo pode ser proteção ou experimento |
| o que acontece se desligar | nada, das 20h às 7h | quem sabe é quem usa |
| o que a pessoa responsável sente | a conta e as falhas, na mesma página | a escolha alinha quando as duas partes são iguais |
| ação, com data | desligar à noite, a partir do dia 12 | ação de uma vez dura mais do que esforço diário |
| conta esperada sem a ação | 400 | sem isso ninguém saberá se economizou |
| próxima revisão | primeira terça do mês | o ganho vaza |

**Quando não usar.** Se a conta inteira custa menos do que as horas da reunião, olhe uma vez por trimestre e siga em frente. Se há risco de o serviço cair hoje, conserte primeiro. Se ninguém pode mudar nada até o contrato vencer, trabalhe no contrato.

## A mesma pergunta em cinco bocas
Uma reunião de 30 minutos na cooperativa, com cada papel dizendo o que só ele sabe. O diálogo é inventado.

**Finanças, Marta:** "O caixa aperta de março a maio. Preciso de 200 por mês nesses três meses. Depois disso, a conversa é outra."
**Engenharia, Ana:** "Na loja eu não mexo até a promoção. Reduzi em fevereiro do ano passado e caímos no sábado."
**Testes, Rui:** "Os meus podem dormir das 20h às 7h. Duas tarefas rodam de madrugada, e eu mudo o horário delas."
**Produto, Joana:** "O relatório das 6h é lido por três pessoas. Pergunto a elas antes de sexta."
**Compras, Davi:** "O contrato vence em junho. Não assinem nada longo antes de o uso baixar."

Repare no que aconteceu. A meta ganhou um prazo e um motivo. A loja ganhou uma proteção com data. Rui trouxe um detalhe que nenhum painel mostra, as duas tarefas. Joana achou um corte que ninguém tinha listado. Davi impôs a ordem entre usar menos e pagar menos, tema de [aula:otimizar].

O papel de quem conduz é fazer três perguntas: o que só você sabe, o que você perde se cortarmos, e o que você precisa para decidir sozinha na próxima vez. A terceira é a que faz a reunião ficar menor com o tempo.

## Exercícios, do básico à qualificação
::: exercicio 1. Que nome tem esta sobra?
Classifique em desperdício, proteção ou experimento, e diga que pergunta falta. (a) Um banco de dados reserva igual ao principal, sem nenhum acesso há um ano. (b) Doze máquinas de 5% de uso, criadas por uma pessoa que saiu da empresa. (c) Um ambiente com nome "teste-busca-nova", ligado há 20 dias.
:::
::: solucao
(a) Proteção, até prova em contrário: a reserva existe para não ser usada. Falta perguntar se alguém já testou assumir com ela. Reserva que nunca foi testada pode ser desperdício vestido de proteção.
(b) Desperdício provável. Falta descobrir se algum outro sistema chama essas máquinas. Desligue por uma semana antes de apagar.
(c) Experimento. Falta a data de fim. Sem ela, vira o caso (b).
:::

::: exercicio 2. Quanta folga?
A necessidade tem média 200 e desvio 40, em forma de sino. Reservar uma unidade custa 2, e faltar uma custa 50. Que capacidade a empresa escolhe? E uma equipe que sente a fatura inteira e um quinto da falta?
:::
::: solucao
Empresa: risco aceito de $2/50 = 4\%$. O ponto da curva que deixa 4% acima é 1,751 desvio. A capacidade é $200 + 1{,}751 \times 40 = 270$.
Equipe: $2/(50 \times 0{,}2) = 20\%$ de risco. O ponto é 0,842 desvio, e a capacidade é 233,7.
A equipe reserva 36 unidades a menos, e a semana de falta passa de uma em 25 para uma em 5. Ela agiu com lógica: o desenho da responsabilidade é que está torto.
:::

::: exercicio 3. A que velocidade o ganho vaza?
Uma economia de 500 por mês, medida de novo dois anos depois, está em 380. Ninguém revisou nada. Qual é a perda por ano? Que fração do que se perdeu a revisão precisa recuperar por mês para manter 85% do ganho?
:::
::: solucao
Restaram $380/500 = 76\%$ em dois anos. A perda anual é $1 - \sqrt{0{,}76} = 12{,}8\%$, e a mensal é $1 - 0{,}76^{1/24} = 1{,}14\%$.
O patamar é $r/(e+r)$. Iguale a 0,85: $r = e \times 0{,}85/0{,}15 = 5{,}67\,e$, ou 6,4% por mês. É uma revisão leve: achar, por mês, um em cada 16 itens que voltaram a sujar. A mesma conta com 5% de erosão mensal pediria 28%.
:::

::: exercicio 4. Leia a frase com cuidado
"Um terço do gasto em nuvem é desperdício. Logo, uma empresa que gasta 9 milhões pode poupar 3 milhões com FinOps." Ache quatro problemas.
:::
::: solucao
1. O terço vem de relato, e não de medição.
2. É uma média de quem respondeu, e esta empresa pode estar longe dela.
3. Sobra inclui proteção e experimento. Só parte pode sair.
4. A conta esquece o custo de achar, mudar e manter, e supõe que o ganho não vaza.
Um quinto, para quem quiser: se parte do desconto depende de volume contratado, usar menos pode não baixar a fatura neste ano.
:::

::: exercicio 5. Prova de qualificação: a rede de clínicas Ipê
Os dados são fictícios e se contradizem de propósito. A conta de nuvem subiu de 500 para 590 mil por mês em um ano, 18%. Os atendimentos subiram 25%. A diretora financeira pede corte de 10% em 90 dias. A engenharia afirma que 22% da capacidade está ociosa, medida pela média de processador. O painel de alocação cobre 61% do gasto. Houve duas quedas no agendamento, as duas em segunda-feira de manhã. O time de FinOps relata que economiza 40 mil por mês desde o ano passado; ninguém mostra a conta. O contrato vence em 60 dias, e o fornecedor oferece desconto maior em troca de três anos de compromisso. Escreva a recomendação para a diretoria em uma página.
:::
::: solucao
**O que os números dizem.** O custo por atendimento caiu: $590/500/1{,}25 = 0{,}944$, ou 5,6% a menos. O corte pedido é de 59 mil. O gasto sem dono é de 230 mil, quase quatro vezes o corte. A ociosidade declarada vale 130 mil. Se metade for proteção, restam 65 mil, pouco mais do que a meta, e sem margem para erro.

**Resposta defensável A: aceitar a meta, com sequência.** Trinta dias para dar dono ao que falta e separar a sobra por motivo. Corte em duas ondas, começando por ambientes sem paciente do outro lado, e nada no agendamento antes de entender as segundas-feiras. Renovar o contrato por prazo curto, porque três anos de compromisso sobre um uso que vai ser reduzido prende o desperdício.

**Resposta defensável B: contestar a meta.** O gasto cresce menos do que o serviço, e o total é o alvo errado. Propor uma meta por atendimento, com teto de caixa para o ano, e usar os 90 dias em alocação e contrato. A diretora financeira pode ter um aperto de caixa real. Se tiver, a resposta A vence.

**O que decide entre as duas.** Uma pergunta: o pedido nasceu do caixa ou do incômodo com o gráfico?

| Critério | Pontos |
|---|---|
| separa crescimento de desperdício com a conta por atendimento | 2 |
| nota que 39% sem dono limita qualquer conclusão | 2 |
| trata os 22% como teto, e não como economia | 2 |
| liga as quedas de segunda-feira ao corte de capacidade | 1 |
| trata os 40 mil como alegação sem prova | 1 |
| resolve a ordem entre reduzir uso e assinar contrato | 1 |
| diz o que faria mudar de ideia | 1 |

Perde pontos quem corta 10% de cada área por igual, mesmo com a conta certa. Uma resposta com outra conclusão pode tirar a nota inteira.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Mostrar o custo de cada serviço ao time dono reduz o custo por pedido atendido?

**Método.** Sorteie a data em que cada time recebe o painel. Meça o custo por pedido antes e depois, e compare com quem ainda espera.

**A conta que vem antes.** Quantos times são necessários? Suponha que o custo por pedido, em logaritmo, varie entre times com desvio de 0,3, e que o valor de antes explique bem o de depois, com correlação 0,8. Os dois números são inventados. Medir o antes reduz o desvio útil para $0{,}3\sqrt{1-0{,}8^2} = 0{,}18$. Para enxergar uma diferença $d$ com 80% de chance e 5% de erro, em dois grupos de $n$ times:

$$ n = 2\left(\frac{2{,}8 \times 0{,}18}{d}\right)^2 $$

Se o efeito for como o da energia, 7,4%, então $d \approx 0{,}077$ e $n = 86$ times **em cada grupo**. Com 12 por grupo, o menor efeito visível fica perto de 20%.

**O que se aprende disso.** Quase nenhuma empresa tem 172 times. Um caso isolado que diz "o painel reduziu 7%" não tem como saber. Junte empresas, meça por semanas em vez de uma vez, ou estude um resultado mais próximo, como o número de recursos desligados.

**Ameaças à validade.** Times conversam entre si. O sorteio pode coincidir com mudança de preço. O painel muda também o que se anota, e a medida melhora junto com o comportamento.

**Ética.** Combine antes que o dado não serve para avaliar pessoas, e escreva quem o verá.

# lembrar
## O debate: disciplina nova ou gestão de custos com outro nome?
::: debate A favor de "é nova"
A decisão mudou de mãos e de velocidade. Um comitê anual não alcança milhares de escolhas por semana. O dado é outro, o ritmo é outro, e quem decide escreve código.
:::

::: debate A favor de "é velha"
Dono, uso, tarifa interna e incentivo estavam na literatura de centros de processamento em 1985. Chamar de novo o que é velho faz esquecer resultados que custaram caro, como o de que cobrar o custo inteiro leva a usar de menos.
:::

A posição desta aula: o *problema* é velho e a *solução organizacional* é nova. Quem estuda só a prática reaprende a teoria com prejuízo. Quem estuda só a teoria imagina um gestor central que não existe mais.

## O que ainda não se sabe
::: aberto Quanto dura uma economia de nuvem?
**Por que está aberto.** A erosão foi medida em casas e prédios. Em nuvem, o relatório da auditoria americana mostra que nem a economia inicial costuma ser registrada [@gao2019].
**Como investigar.** Acompanhar cada ação de economia por 24 meses, com a conta esperada e a real por serviço, e estimar a taxa de perda com análise de sobrevivência.
**Ameaça.** Serviços são encerrados ou reescritos, e isso não é erosão. Registre o motivo do fim.
**O que mudaria a conclusão.** Se a perda for perto de zero, campanhas valem mais do que rotina, e metade desta aula precisa mudar.
:::

::: aberto Mostrar custo a quem programa muda o quê?
**Por que está aberto.** O estudo dos repositórios encontrou preocupação com custo em mudanças de código, e pede entrevistas e outras fontes para saber como cada equipe lida com ela [@feitosa2024].
**Como investigar.** Entrada escalonada: todos os times recebem o painel, em datas sorteadas.
**Ameaça.** Times conversam. O efeito vaza para quem ainda não recebeu, e a diferença encolhe.
**O que mudaria a conclusão.** Um efeito só no primeiro mês diria que o painel é um susto, e não uma ferramenta.
:::

::: aberto Tecnologia e cultura são a mesma nota?
**Por que está aberto.** O estudo indonésio encontrou empresas fortes em ajuste técnico e fracas em dono e regra, e sugere medir as duas coisas separadas em trabalhos futuros [@manurung2026, p. 709].
**Como investigar.** Aplicar a mesma avaliação em dezenas de empresas e testar se os itens formam um fator ou dois.
**Ameaça.** Quem responde é quem cuida de FinOps, e tende a ver o que lhe falta.
:::

## Três ideias para levar
**A sobra tem três nomes.** Desperdício, proteção e experimento. O medidor mostra os três iguais, e a pergunta "o que acontece se eu desligar?" separa um do outro.

**A mesma parte dos dois lados.** Quem sente a fatura precisa sentir a falta, na mesma medida. Quando uma reunião discute só um dos números, a decisão já está torta.

**O ganho é um estoque que vaza.** Pergunte pela velocidade da revisão antes de comemorar o tamanho do corte.
