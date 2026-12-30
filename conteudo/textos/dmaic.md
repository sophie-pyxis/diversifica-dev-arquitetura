# ideia
## O que era novo no método era a organização, e não a caixa de ferramentas
A primeira passada apresentou cinco perguntas em ordem. Quem procura o DMAIC em uma empresa encontra bem mais que isso: cursos, faixas coloridas, comitês, metas de economia e uma pessoa liberada para conduzir projetos. Separar as duas coisas é o primeiro passo para julgar o método, porque a evidência de uma não serve automaticamente para a outra.

Roger Schroeder e colegas fizeram essa separação em um dos artigos que tentaram dar uma teoria ao **Seis Sigma**, o programa de qualidade em que o DMAIC ficou conhecido. A conclusão deles tem duas metades. As ferramentas são muito parecidas com as de programas de qualidade anteriores. A estrutura em volta delas é que não tinha sido vista: um jeito de controlar com rigor o que cada projeto faz e, ao mesmo tempo, de juntar pessoas de áreas distantes para explorar um problema [@schroeder2007].

Jeroen de Mast e Søren Bisgaard, dois estatísticos que ensinaram o método, chegam perto disso por outro lado. Para eles, a meta famosa de 3,4 defeitos por milhão e a escala de sigmas estão entre as partes **menos** importantes do programa. O que vale é a organização dos projetos e a atitude de pesquisa que o roteiro pede [@demast2007, p. 25].

Então a mesma sigla nomeia três objetos. Boa parte das discussões sobre "se funciona" mistura os três.

| Quem fala | O que chama de DMAIC | Pergunta que faz | Evidência que serviria |
|---|---|---|---|
| Estatística | Um roteiro de investigação | A causa foi demonstrada? | O experimento do projeto |
| Gestão | Um programa com papéis e carteira de projetos | A empresa melhorou? | Comparação com empresas parecidas |
| Quem trabalha ali | Uma mudança de regras | O que vai acontecer comigo? | O que aconteceu da última vez |

::: definicao DMAIC, nesta aula
Um acordo sobre a **ordem das provas**. Cada etapa termina quando entrega algo que a seguinte não consegue produzir sozinha: um problema que se pode medir, uma medida em que se pode confiar, uma causa que resistiu a um teste, uma mudança comparada com o que haveria sem ela e uma pessoa com autoridade para reagir. Projeto, faixas e metas são a embalagem, e podem mudar.
:::

A definição é da aula. Ela foi escolhida para que se possa dizer, de um projeto concreto, "aqui faltou uma prova", sem discutir se a empresa seguiu o manual.

## A primeira letra chegou por último
A história do nome explica uma fraqueza que aparece até hoje. Na tese de doutorado que defendeu em Amsterdã em 2002, de Mast descreveu o Seis Sigma a partir do texto de Mikel Harry, de 1997, usado na General Electric. O roteiro tinha doze passos em **quatro** fases: medir, analisar, melhorar e controlar. Era MAIC. Escolher os problemas ficava fora, em um segundo circuito, cuidado pela direção [@demast2002, p. 51-52]. Cinco anos depois, a tabela que ele publicou com Bisgaard já trazia "definir" na frente [@demast2007, p. 26].

A diferença parece pequena. Ela muda quem pode dizer que o problema está errado. No desenho de quatro letras, o problema chegava pronto, e a equipe era responsável pela resposta. No de cinco, a equipe ganhou a pergunta, em geral sem ganhar o poder de recusá-la.

A pesquisa de campo encontra a costura. Preeprem Nonthaleerak e Linda Hendry entrevistaram gente em nove empresas da Tailândia, de manufatura, venda e serviços. Quem praticava o método apontou como fracas justamente as duas pontas, **definir** e **controlar**. Todas as empresas tinham posto a escolha do projeto dentro da primeira etapa. O critério que dominava era a economia em dinheiro, e isso empurrava para longe projetos de qualidade com valor difícil de calcular [@nonthaleerak2008, p. 292-293].

São as duas pontas em que a estatística ajuda menos. O miolo, medir e analisar, tem fórmulas. Dizer qual é o problema e garantir que alguém vai cuidar dele depois são acordos entre pessoas com poder desigual.

## A ordem alterna entre inventar e testar
Por que cinco etapas, e nessa ordem? A resposta mais bem construída vem da filosofia da ciência. De Mast parte de uma ideia de Karl Popper e outros: hipóteses não brotam dos dados. Alguém as inventa, e depois elas são confrontadas com o que se observa [@demast2002, p. 6]. Há então dois trabalhos de natureza diferente.

- **Descoberta**: produzir explicações possíveis. Pede imaginação, conversa, olhar para gráficos sem saber o que se procura.
- **Justificação**: tentar derrubar a explicação preferida. Pede plano, comparação e disposição para perder.

Com Bisgaard, ele desenha isso como os dentes de uma serra, adaptando uma figura de George Box: a investigação sobe das observações para uma ideia, desce da ideia para um teste e sobe de novo [@demast2007, p. 26]. As regras são opostas em cada subida e descida. Na descoberta, exigir prova de quem sugere mata a sugestão. Na justificação, aceitar sugestão como prova mata o projeto.

```svg alt="Linha em dentes de serra entre uma faixa de observações, embaixo, e uma faixa de ideias, em cima. As subidas são inventar; as descidas são testar" legenda="Leia da esquerda para a direita. Cada subida cheia inventa uma explicação; cada descida tracejada a confronta com o que se observa. Um projeto costuma precisar de mais de um dente. Adaptado de de Mast e Bisgaard (2007)."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="0" y="34" width="400" height="44" fill="#1a2440"/><rect x="0" y="196" width="400" height="44" fill="#12302a"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">ideias e explicações</text><text x="200" y="262" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">observações e resultados</text><path d="M20 218L110 56" stroke="#c084fc" stroke-width="4"/><path d="M190 218L280 56" stroke="#c084fc" stroke-width="4"/><path d="M110 56L190 218" stroke="#facc15" stroke-width="4" stroke-dasharray="9 5"/><path d="M280 56L370 218" stroke="#facc15" stroke-width="4" stroke-dasharray="9 5"/><circle cx="20" cy="218" r="7" fill="#e6edf3"/><circle cx="110" cy="56" r="7" fill="#e6edf3"/><circle cx="190" cy="218" r="7" fill="#e6edf3"/><circle cx="280" cy="56" r="7" fill="#e6edf3"/><circle cx="370" cy="218" r="7" fill="#e6edf3"/><text x="4" y="118" font-size="15" text-anchor="start" fill="#c084fc">inventar</text><text x="160" y="112" font-size="15" text-anchor="start" fill="#facc15">testar</text><text x="200" y="288" font-size="15" text-anchor="middle" fill="#e6edf3">Voltar para baixo faz parte do caminho.</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M20 218L110 56L190 218L280 56L370 218"/></circle></svg>
```

Aqui aparece uma crítica séria, feita por um defensor. Na tese, de Mast comparou o Seis Sigma com outros dois programas e concluiu que nenhum deles insistia no caráter repetido do aprendizado. A noção de aprender com o erro, e a de que até a definição do problema pode mudar no caminho, não apareciam. Ele chamou isso de falha importante [@demast2002, p. 56]. A sigla em linha reta ajuda a cobrar entregas. Ela também sugere que voltar é atraso.

A primeira passada tem um pouco dessa linha reta. Na marcenaria, a equipe definiu, mediu, achou a furação e acertou. Em um projeto comum, a medição mostra que o problema definido era outro, e o certo é voltar à primeira página e dizer isso por escrito.

## Quem tem licença para investigar
O programa trouxe também uma divisão de trabalho, com títulos tirados das artes marciais. Na amostra brasileira da USP, 86% das empresas que responderam tinham especialistas de faixa preta e 75% tinham faixa verde. Faixas amarelas e brancas, as de quem está na operação, apareciam em 6% e 11% [@carvalho2007, p. 496]. Investigar era tarefa de poucos.

De Mast e Bisgaard citam uma frase otimista de Box, segundo a qual a expansão do Seis Sigma seria uma democratização do método científico [@demast2007, p. 28]. As faixas contam uma história mais ambígua. Pessoas de escritórios e fábricas aprenderam a formular hipóteses e a testar. Ao mesmo tempo, a pergunta sobre o trabalho passou a precisar de certificado.

A defesa da especialização tem evidência. George Easton e Eve Rosenzweig analisaram seis anos de projetos, bem e malsucedidos, de um grande fabricante de bens de consumo. A experiência de quem **liderava** foi o fator mais ligado ao sucesso, seguida pela experiência da organização. O tempo que a equipe tinha de convivência não acrescentou nada [@easton2012]. Para eles, um processo estruturado diminui a dependência de um grupo entrosado. É uma empresa só, e o que conta como sucesso foi definido por ela.

A crítica também tem. Anita Tucker, Amy Edmondson e Steven Spear observaram enfermeiras por 197 horas. Elas resolviam problemas o dia inteiro: um equipamento que falta, um remédio que não chegou. Resolviam contornando, para cuidar da pessoa à sua frente, e a causa continuava lá [@tucker2002]. O conhecimento sobre os defeitos do processo estava com quem não tinha tempo nem canal para usá-lo. Uma faixa preta que chega de fora precisa desse conhecimento e raramente consegue vê-lo em uma planilha.

A marcenaria resolve isso sem título nenhum. Celeste sabe conduzir a pergunta. Damiana sabe da tábua estreita. O projeto anda quando as duas falam e uma escuta a outra.

## "Causa" quer dizer coisas diferentes em três momentos
O método promete achar a causa. Vale perguntar o que conta como uma. De Mast exige duas condições para que um fator $X$ seja chamado de influência sobre um resultado $Y$ [@demast2002, p. 21]:

1. $X$ é **estatisticamente relevante**: a distribuição de $Y$ muda quando $X$ muda.
2. A ligação é de **causa e efeito**: existe um processo que leva de um ao outro.

A primeira se vê nos números. A segunda não. Na marcenaria, peças furadas às sextas-feiras podem sair piores, e a sexta-feira não fura nada. Talvez seja o dia das tábuas estreitas, ou o dia em que Damiana faz o serviço de duas pessoas.

Para agir falta uma terceira condição, e ela é da gestão: que alguém consiga **mover** o fator. A umidade do ar pode ser causa verdadeira e inútil. Quem diz "causa raiz", no singular, quase sempre está fazendo uma escolha: entre as várias coisas sem as quais o defeito não teria acontecido, aponta a que pretende mudar. A broca escapou porque a tábua era estreita, porque não havia gabarito, porque o projeto de estantes passou a usar tábuas estreitas e porque quem desenhou a estante nunca conversou com quem fura. As quatro frases são verdadeiras. O gabarito trata a segunda.

John Paul MacDuffie acompanhou como três fábricas de automóveis procuravam a origem de vazamentos, falhas de pintura e defeitos elétricos. Ele observou que a investigação ganha com dados que preservem vários pontos de vista e com categorias de problema um tanto difusas, que não fecham a questão cedo demais. E que o padrão novo rende mais quando é tratado como começo da próxima melhoria [@macduffie1997]. O detalhe das categorias difusas contraria o hábito de abrir o projeto com uma lista fechada de causas para marcar.

## Vizinhos com que o DMAIC se confunde
| Método | Quando a pergunta é | O que muda em relação ao DMAIC |
|---|---|---|
| [aula:pdca] | "Esta mudança pequena funciona?" | Já existe uma ideia para testar; a volta é curta |
| [aula:a3] | "Conseguimos explicar o caso em uma página?" | O foco é o raciocínio e a conversa com quem orienta |
| [aula:restricao] | "Que ponto limita o todo?" | Procura vazão, e não defeito |
| [aula:itil] | "Por que este incidente se repete?" | O gatilho é uma falha em serviço que está no ar |
| DMADV, ou projeto para Seis Sigma | "Como criar o que não existe?" | Troca melhorar e controlar por projetar e verificar [@carvalho2007, p. 488] |

As fronteiras são práticas, e não de princípio. O critério que separa bem é o tamanho da ignorância. Se a equipe já sabe a causa, o roteiro completo é caro. Se não sabe nem que coisa medir, ele ainda não tem onde pisar. Mais adiante há uma conta que transforma essa frase em número.

# imagine
## O coral ajuda a separar, e esconde como as vozes se puxam
**Onde acerta.** Ouvir um naipe por vez é uma investigação de verdade. Quem rege reduz o que varia, isola uma parte e escuta. É mais barato que ensaiar todos outra vez, e poupa quem estava certo.

**Onde engana.** Os naipes não são independentes. O tenor pode desafinar **porque** o baixo está atrasado e lhe dá uma referência ruim. Cantando sozinho, o tenor acerta. A investigação por partes conclui que ninguém erra, e o refrão continua feio. Processos de trabalho têm o mesmo defeito: a etapa em que o erro aparece pode ser a que recebeu o problema.

**O que esconde.** O naipe é formado por pessoas, e a cena termina com quem rege apontando para um grupo. Em um ensaio com confiança, isso é ajuda. Em um coral que vai demitir três cantores no mês seguinte, ninguém canta alto. A qualidade da medição depende do que as pessoas acreditam que será feito com ela, e nenhum gráfico mostra essa dependência.

# preveja
## Quem vê quatro notas altas espera um total alto
O dono da marcenaria olhou para 98, 95, 80 e 96 e sentiu que estava tudo sob controle. A média dá 92. O total é 71,5. A diferença entre os dois números cresce com a quantidade de etapas, e por isso processos longos enganam mais.

Uma forma de treinar a intuição é pensar no caso em que todas as etapas são iguais. Com 95% de acerto em cada uma, quatro etapas entregam 81%. Dez entregam 60%. Vinte entregam 36%. Ninguém piorou, o caminho é que ficou mais comprido.

## A primeira explicação plausível encerra a busca
Raymond Nickerson revisou décadas de experimentos sobre o **viés de confirmação**, a tendência de procurar e ler evidência a favor do que já se acredita. Um dos padrões descritos é restringir a atenção a uma única hipótese. A pessoa não precisa ser teimosa. Se só há uma explicação na mesa, cada dado compatível parece reforçá-la, e a pergunta decisiva fica sem ser feita: este dado também apareceria se a explicação fosse outra? [@nickerson1998, p. 177]

O experimento clássico mostra o mecanismo. Pessoas recebem a sequência 2, 4, 6 e tentam descobrir a regra que a gerou, propondo outras sequências. Quem pensa "pares seguidos" testa 8, 10, 12, ouve "sim" e se convence. A regra podia ser "números crescentes", e todos os testes escolhidos dariam "sim" do mesmo jeito [@nickerson1998, p. 179]. O erro está em só testar o que confirmaria.

Agora leve isso à oficina. Artur quer uma serra. Ele mostra três peças mal cortadas. As três existem. O teste que faltava era perguntar por peças que voltaram **apesar** de bem cortadas, e foi o que Celeste fez ao pedir a conta por etapa.

::: exemplo Três perguntas que quebram a primeira explicação
"Se a causa for o corte, o que **não** deveríamos ver?" "Que outra causa produziria estas mesmas peças?" "Que resultado me faria desistir da serra?" Se ninguém responde à terceira, o projeto não está investigando. Está juntando papel para uma compra decidida.
:::

## Quando não se acha a causa, a culpa vai para alguém
Nelson Repenning e John Sterman, do MIT, estudaram programas de melhoria em mais de doze empresas. Um dos mecanismos que descrevem começa na psicologia. As pessoas supõem que causa e efeito ficam perto no tempo e no espaço. Quem está mais perto do defeito é quem opera a máquina. A manutenção cortada há seis meses está longe. A conclusão natural é que falta esforço ou cuidado a quem trabalha ali [@repenning2001, p. 76].

O pior vem depois, porque o erro produz a própria prova. A gestão aumenta a pressão. As pessoas cortam o tempo de cuidar do processo, coisa que quase nunca contam. A produção sobe por algumas semanas. Quem pressionou conclui que tinha razão: era mesmo falta de esforço [@repenning2001, p. 77]. Os autores chamam isso de erro de atribuição que se autoconfirma.

Duas pesquisas brasileiras, lidas juntas, sugerem que o mecanismo está por perto. Marly Carvalho, Linda Ho e Silvia Pinto, da USP, ouviram 198 empresas grandes, das quais 46 usavam Seis Sigma. Entre as que usavam, a dificuldade mais citada foi a **disponibilidade dos funcionários**, por 46%. A receptividade das pessoas envolvidas foi considerada alta por 84% [@carvalho2007, p. 495-496]. Doze anos depois, um levantamento piloto com 42 especialistas da indústria brasileira perguntou por que os projetos fracassam. A causa em primeiro lugar foi a **resistência à mudança** das pessoas [@antony2019, p. 23].

As amostras e as perguntas são diferentes, e não dá para concluir que algo mudou no país. Repare em quem respondeu à segunda: líderes e especialistas do próprio programa. Falta de tempo e falta de vontade parecem iguais para quem olha de cima. Só uma delas se resolve com conversa motivacional. A ligação entre os dois estudos é leitura desta aula.

## Depois de um mês péssimo, o seguinte costuma ser melhor
Projetos nascem quando o número assusta. Isso cria uma ilusão com nome: **regressão à média**. Medidas muito ruins tendem a ser seguidas por outras mais próximas do normal, sem que ninguém faça nada. Robert Furrow mostrou o tamanho do estrago ao reexaminar um curso de ciências que parecia ajudar mais quem chegava com notas baixas. Ele simulou dez mil turmas em que o curso não tinha efeito nenhum. Só por acaso, o grupo das notas mais baixas subia bastante, e o das mais altas caía [@furrow2019]. O fenômeno é mais forte quando se acompanha quem foi escolhido por um valor extremo, e um projeto de melhoria quase sempre escolhe assim.

Faça a conta com a furação. Suponha que ela acerte 80 em 100 sempre, sem melhora nem piora. Contando 100 peças por semana, o número balança. Em cerca de 9 semanas de cada 100, dá 74 ou menos. Nessas semanas ruins, a média é 72,5. Se a oficina abre um projeto toda vez que isso acontece, a semana seguinte terá em média 80. São 7,5 pontos de "ganho" que nenhum projeto produziu.

A primeira passada escapou da armadilha porque a linha de base veio de um mês inteiro, e não da pior semana. Em um projeto real, procure quando a medição de partida foi feita e por que foi feita ali. A parte sobre o que dá errado mostra o que fazer quando não há como fugir disso.

# rodar
## A conta da passagem, com a suposição à vista
A marcenaria multiplicou quatro taxas e chegou a 71,5%. A conta tem nome no vocabulário do método, rendimento acumulado de primeira passagem, e tem uma suposição: que errar em uma etapa não muda a chance de errar na outra. Chame de $p_i$ a parte de peças certas na etapa $i$, e de $T$ a parte que passa por todas sem voltar.

$$ T = p_1 \times p_2 \times \cdots \times p_n \qquad \text{se as etapas forem independentes} $$

E se não forem? A equipe não precisa parar. O resultado fica preso entre dois limites que valem para **qualquer** forma de dependência.

::: teorema O total sem saber como os erros se combinam
$$ \max\Big(0,\ 1 - \sum_i (1 - p_i)\Big) \ \le\ T\ \le\ \min_i p_i $$
:::

::: demonstracao
**Limite de cima.** Quem passa por todas as etapas passa, em particular, pela pior. O grupo que passa por todas está contido no grupo que passa pela etapa $i$, seja qual for $i$. Logo $T \le p_i$ para todo $i$, e portanto $T \le \min p_i$.

**Limite de baixo.** A peça que não passa por todas falhou em ao menos uma. A parte que falhou em ao menos uma é no máximo a soma das partes que falharam em cada uma, porque a soma conta mais de uma vez quem falhou em duas. Logo $1 - T \le \sum (1 - p_i)$, e $T$ nunca é negativo.
:::

Na marcenaria, os limites são 69% e 80%. O caso de 69% acontece se cada peça errar no máximo uma vez, com os erros espalhados pelo maior número de peças. O de 80%, se todas as peças com erro de medida, corte ou montagem estiverem entre as que também erram na furação. A verdade está nesse intervalo, e 71,5% é um ponto dentro dele. Repare que os dois extremos levam a decisões distintas. Se os erros andam juntos, talvez uma causa única explique todos, e o gabarito trate um sintoma.

O jeito de descobrir é barato. Anote o erro **por peça**, e não por etapa. Com mil peças e quatro colunas, contar quantas tiveram dois erros leva alguns minutos.

## Por que a pior etapa rende mais, e quando essa regra falha
A primeira passada mostrou que cortar os erros pela metade rende 8,9 pontos na furação e no máximo 1,9 nas outras. Isso não é coincidência dos números.

::: teorema O mesmo corte proporcional rende mais na pior etapa
Com etapas independentes, reduzir os erros da etapa $i$ em uma fração $r$ aumenta o total em
$$ \Delta_i = T \cdot r \cdot \frac{1 - p_i}{p_i} $$
e $\Delta_i$ é maior onde $p_i$ é menor.
:::

::: demonstracao
Com o corte, $p_i$ passa a $p_i + r(1 - p_i)$, e o novo total é $T \cdot \dfrac{p_i + r(1 - p_i)}{p_i}$. Subtraindo $T$, sobra $T \cdot r \cdot (1 - p_i)/p_i$. A fração $(1-p)/p = 1/p - 1$ diminui quando $p$ cresce. Como $T$ e $r$ são os mesmos para todas as etapas, vence a de menor $p_i$.
:::

Com $r = 0{,}5$, $T = 0{,}715$ e $p = 0{,}80$, o ganho é $0{,}715 \times 0{,}5 \times 0{,}25 = 0{,}089$. Confere com os 8,9 pontos.

A prova mostra também onde a regra deixa de valer. Ela supõe que o **mesmo corte proporcional** custa o mesmo em todas as etapas. Se reduzir pela metade os erros de corte custar uma tarde, e os da furação exigirem uma máquina nova, a comparação certa é o ganho dividido pelo preço. E ela mede peças que não voltam, sem perguntar quanto custa cada volta. Uma peça que falha na montagem já consumiu medida, corte e furo. Quando a consequência pesa diferente em cada lugar, a ordenação é outra, e esse é o assunto de [aula:pareto].

## O que noventa em cem provam
Damiana testou o gabarito em 100 peças, e 90 saíram certas. Antes eram 80 em 100. Funcionou?

Cem peças são uma amostra. Se a taxa verdadeira com o gabarito fosse 85%, ver 90 em um teste não seria estranho. Um **intervalo de confiança** diz que taxas são compatíveis com o que se viu. Pelo método de Wilson, 90 em 100 é compatível com valores entre 82,6% e 94,5%, com 95% de confiança. O total das quatro etapas, então, não é "80,4%". Fica entre 74% e 84%, se as outras taxas forem exatas.

A linha de base era melhor: dos 931 itens que chegaram à furação, 745 saíram certos. A diferença observada é de 10 pontos, e o intervalo dela vai de 3,6 a 16,4. Zero está fora. Há boa evidência de melhora, e pouca precisão sobre o tamanho.

| Resultado do teste | Intervalo de 95% | O que dá para dizer |
|---|---|---|
| 18 certas em 20 | 70% a 97% | Compatível com "não mudou nada" |
| 90 em 100 | 83% a 94% | Melhorou; o tamanho é incerto |
| 450 em 500 | 87% a 92% | Melhorou, e dá para planejar com o número |

As três linhas têm a mesma taxa, 90%. O que muda é quanto se sabe.

A conta de amostra não cobre o resto da dúvida. As 100 peças foram furadas por Damiana, que inventou o gabarito. Foram na mesma semana, talvez com o mesmo lote de madeira, com todo mundo olhando. Um teste honesto espalha as peças por pessoas, dias e larguras de tábua. Melhor ainda, sorteia quais peças usam o gabarito dentro do mesmo dia. Assim o dia bom beneficia os dois lados.

## Nove pontos a mais não são nove por cento de economia
O total subiu de 71,5% para 80,4%. É tentador anunciar que a oficina ficou 9% mais barata. A conta das horas é outra.

Suponha que medir leve 10 minutos por peça, cortar 15, furar 20 e montar 30, e que uma peça errada repita **só** a etapa em que errou, com a mesma chance de acerto. Os tempos são inventados. Uma etapa com acerto $p$ é feita em média $1/p$ vezes, porque cada tentativa tem chance $p$ de encerrar. O esforço por peça é a soma de tempo dividido por acerto:

$$ \frac{10}{0{,}98} + \frac{15}{0{,}95} + \frac{20}{0{,}80} + \frac{30}{0{,}96} \approx 82{,}2 \text{ minutos} $$

Com o gabarito, a parcela da furação cai de 25 para 22,2 minutos, e o total vai a 79,5. A economia é de 2,8 minutos em 82, ou 3,4%. Nove pontos na primeira passagem viraram pouco mais de três por cento no trabalho.

As duas medidas estão certas e servem a pessoas diferentes. A cliente ganha com a primeira, porque a peça que não volta não espera na fila de novo, e a espera costuma ser maior que o trabalho. Quem paga as horas ganha com a segunda. Se a consequência de um erro for perder a madeira, há uma terceira conta, e ela pode ser a maior de todas. Declare qual delas o projeto promete antes de começar.

## Quanto vale descobrir a causa antes de agir
Medir custa, e o dono pode perguntar por que não compra a serra logo. A resposta existe em números e serve também para o caso contrário, em que medir é desperdício. A ideia é comparar a melhor decisão com o que se sabe hoje e a melhor decisão se a causa fosse conhecida.

::: exemplo A serra, o gabarito e a dúvida
Valores inventados, em milhares de reais por ano. A causa principal pode ser a furação (chance 50%), o corte (30%) ou a tomada de medidas (20%).

- **Serra**: custa 20 e rende 60, se a causa for o corte. Senão, não rende nada.
- **Gabarito**: custa 2 e rende 40, se a causa for a furação.
- **Não fazer nada**: zero.

**Decidindo já.** A serra vale $0{,}3 \times 60 - 20 = -2$. O gabarito vale $0{,}5 \times 40 - 2 = 18$. A melhor escolha às cegas é o gabarito, com 18.

**Sabendo a causa.** Se for furação, gabarito: 38. Se for corte, serra: 40. Se forem as medidas, nada: 0. A média é $0{,}5 \times 38 + 0{,}3 \times 40 + 0{,}2 \times 0 = 31$.

**A diferença, 13, é o máximo que vale pagar para descobrir.** Um mês de folhas na bancada custa bem menos que 13 mil. Medir compensa.
:::

Agora mude a dúvida. Se todos já têm 90% de certeza de que é a furação, com 6% para o corte e 4% para as medidas, decidir já vale 34, e saber valeria 36,6. Descobrir vale no máximo 2,6. Um projeto de três meses, com reuniões e relatórios, custa mais que isso. O certo é pôr o gabarito na bancada amanhã e olhar o resultado.

É a versão com números da resposta de entrevista que a primeira passada deu: não use o método quando a causa é conhecida e o conserto é barato. O modelo é reduzido de propósito. Ele supõe que a investigação acerta sempre, e toda investigação real erra um pouco. Por isso 13 e 2,6 são tetos.

## Melhorar piora antes
Um projeto tira horas da produção. Repenning e Sterman mostram que isso cria duas curvas opostas. Quem aperta o ritmo e corta a manutenção melhora logo e piora depois. Quem investe em melhorar piora logo e melhora depois [@repenning2001, p. 73-74]. O programa abaixo é uma miniatura dessa ideia, com números escolhidos para a aula e sem relação com nenhuma empresa. A oficina perde 10% da sua capacidade por mês, porque tudo se gasta, e a recupera conforme o tempo que dedica a cuidar do processo.

```python rodar
from math import sqrt


def simular(parte_melhoria, meses=24):
    # C e o que a oficina consegue por hora de trabalho.
    # Perde 10% ao mes e ganha com o tempo de melhoria.
    c, linha = 1.0, []
    ganho = 0.1 / sqrt(0.10)  # 10% do tempo mantem C em 1
    for _ in range(meses + 1):
        linha.append(c * (1 - parte_melhoria))
        c += ganho * sqrt(parte_melhoria) - 0.1 * c
    return linha


casos = {"como hoje (10%)": 0.10, "apertar (4%)": 0.04, "melhorar (20%)": 0.20}
meses = [0, 1, 2, 3, 6, 12, 24]
print(f"{'producao no mes':<17}", *[f"{m:>5}" for m in meses])
for nome, parte in casos.items():
    p = simular(parte)
    print(f"{nome:<17}", *[f"{p[m]:5.2f}" for m in meses])
```

Leia por colunas. No mês 0, apertar ganha de longe: 0,96 contra 0,80. Entre o mês 1 e o mês 3, as duas curvas se cruzam. No mês 12, quem apertou produz 0,71, e quem melhorou, 1,04. Troque os 4% por zero, ou os 10% de desgaste por 2%, e veja o cruzamento mudar de lugar.

```svg alt="Duas curvas ao longo de 24 meses. A de apertar começa alta e cai; a de melhorar começa baixa e sobe; elas se cruzam entre os meses 1 e 3" legenda="Produção por mês na simulação da aula. A linha pontilhada é a oficina de hoje. Quem julgar no primeiro mês escolhe a curva tracejada, que termina embaixo."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M46 20V230H386" fill="none" stroke="#64748b" stroke-width="2"/><path d="M46 111H370" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 6"/><path d="M46 91L60 103L73 113L86 123L100 132L114 140L127 147L140 153L154 159L168 164L181 169L194 173L208 177L222 180L235 183L248 186L262 188L276 191L289 193L302 194L316 196L330 197L343 199L356 200L370 201" fill="none" stroke="#fb8b8b" stroke-width="4" stroke-dasharray="10 5"/><path d="M46 145L60 134L73 124L86 114L100 106L114 99L127 92L140 86L154 81L168 76L181 72L194 68L208 64L222 61L235 58L248 56L262 53L276 51L289 49L302 48L316 46L330 45L343 43L356 42L370 41" fill="none" stroke="#34d399" stroke-width="4"/><text x="374" y="32" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">melhorar: 20% do tempo</text><text x="374" y="180" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">apertar: 4%</text><text x="374" y="106" font-size="15" text-anchor="end" fill="#a9b7c6">como hoje: 10%</text><text x="46.0" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="127.0" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="208.0" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="289.0" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">18</text><text x="370.0" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="210" y="272" font-size="15" text-anchor="middle" fill="#a9b7c6">meses</text><text x="200" y="292" font-size="15" text-anchor="middle" fill="#e6edf3">A que vence no mês 1 perde no mês 12.</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M46 145L60 134L73 124L86 114L100 106L114 99L127 92L140 86L154 81L168 76L181 72L194 68L208 64L222 61L235 58L248 56L262 53L276 51L289 49L302 48L316 46L330 45L343 43L356 42L370 41"/></circle></svg>
```

Duas consequências práticas saem daí. A primeira: a pior hora para julgar um projeto é o primeiro mês, e é quando mais se julga. A segunda: quem compara duas equipes no mês 1 promove a que está se desgastando.

## Um caso de banco, etapa por etapa
Bart Lameijer abre a tese de doutorado com um projeto que o grupo dele estudou no atendimento telefônico de um banco. Vale acompanhar, porque os números estão publicados [@lameijer2017, p. 2-4].

1. **Definir.** Aumentar as ligações resolvidas pela primeira pessoa que atende, sem consultar o segundo nível.
2. **Medir.** Resolviam-se 89,9%, para uma meta de 95%. Entre os objetivos do projeto estava reduzir o número de pessoas nos dois níveis.
3. **Analisar.** Três fatores prováveis: treinamento, perguntar de forma dirigida e usar o aplicativo do banco na vida pessoal. Quem tinha mais treinamento levava em média 172 segundos por ligação, e quem tinha menos, 345.
4. **Melhorar.** Treinamento e acesso às instruções. O processo redesenhado não tem mais o segundo nível.
5. **Controlar.** Um plano com papéis e responsabilidades para reagir a problemas.

Tudo está na ordem, e há dois pontos que uma leitora atenta para.

O primeiro é estatístico. A comparação de treinamento usou 3 pessoas de um lado e 5 do outro. Foram três fatores, cada um testado contra dois resultados: seis testes. Dois deram valor-p abaixo de 0,05, com 0,025 e 0,046. Mesmo que nenhum fator tivesse efeito, seis testes independentes produziriam ao menos um "achado" desses em 26% das vezes. Com a correção mais rigorosa, o limite seria 0,0083, e nenhum passaria. Isso não prova que o treinamento não importa. Diz que a prova apresentada é uma pista. A tese usa o caso como ilustração, e a crítica aos testes é desta aula.

O segundo é humano, e está escrito na etapa 2. Um projeto anunciado como qualidade de atendimento tinha corte de vagas entre os objetivos. A parte sobre o que dá errado volta a isso.

# linhas
## Cada etapa fecha com uma prova, e cada prova tem uma falsificação comum
Um roteiro só ajuda se der para dizer que uma etapa **não** terminou. A tabela traz, para cada uma, a pergunta, o que encerra a etapa e o modo mais comum de fingir que encerrou. A última coluna vem da leitura dos estudos desta aula e da prática, e não de um manual.

| Etapa | Pergunta | O que encerra | Como se finge |
|---|---|---|---|
| Definir | Quem sofre com o quê? | Um problema escrito sem solução dentro | "Falta de uma serra nova" |
| Medir | Duas pessoas contam igual? | Uma linha de base com data e regra | Usar o número que o sistema já dá |
| Analisar | O que mudaria se eu mexesse nisto? | Uma causa que resistiu a uma tentativa de derrubá-la | Um diagrama votado em reunião |
| Melhorar | Comparado com o quê? | Diferença em relação a quem não mudou | Antes e depois, sem mais nada |
| Controlar | Quem reage, e com que poder? | Um nome, um limite e uma ação | Um painel que ninguém abre |

Quem coordena pode usar a tabela como porta entre as etapas. Porta também tem custo. Se cada passagem exigir uma apresentação de trinta páginas para a diretoria, a equipe aprende a produzir páginas.

## Definir: o erro de resolver muito bem o problema errado
A estatística conhece dois erros famosos: ver um efeito que não existe e deixar de ver um que existe. Ian Mitroff e Tom Featheringham deram nome a um terceiro em 1974: a probabilidade de ter resolvido o problema errado quando se deveria ter resolvido o certo [@mitroff1974]. Nenhum cuidado nas etapas seguintes o corrige. Uma amostra maior o deixa mais convincente.

Uma forma de se proteger é escrever o problema e tentar dois outros enunciados do mesmo incômodo antes de aceitar o primeiro.

::: exemplo O mesmo atraso, três problemas
**"As peças voltam para a bancada."** Leva à conta por etapa e ao gabarito.
**"Prometemos prazos que não cabem."** Leva à conversa de venda. Talvez 28% de retrabalho já fosse conhecido e ninguém o descontasse da promessa.
**"Mudamos o desenho para tábuas estreitas sem avisar a oficina."** Leva a quem projeta, e o defeito acaba antes de existir.
Os três explicam a queixa de Marlene, a cliente que recebeu três semanas depois. Cada um entrega o trabalho, e o custo, a uma pessoa diferente.
:::

Por isso a primeira página do projeto deve dizer quem perde se o problema for definido de outro jeito. Abaixo, a carta da marcenaria preenchida. O caso é fictício.

| Campo | Exemplo |
|---|---|
| Quem sofre | Clientes que recebem depois do prazo; quem refaz peças no fim do dia |
| O que se observa | Peças voltam para a bancada antes de ficarem prontas |
| Quanto, desde quando | Linha de base: um mês, 1.000 peças; regra de contagem anexa |
| O que **não** sabemos | Em que etapa nasce o erro; se os erros andam juntos |
| Fora do projeto | Comprar máquinas; avaliar pessoas |
| O que faremos com o ganho | Prazo mais curto; ninguém perde a vaga por causa deste projeto |
| Quem pode mudar o processo | Artur, para compras; Damiana, para a furação |
| O que nos faria parar | Se as etapas estiverem todas acima de 97%, o problema é o prazo |
| Volta marcada | Reler esta página ao fim da medição |

Duas linhas quase nunca aparecem em modelos prontos. **O que faremos com o ganho** responde à pergunta que todo mundo tem e ninguém faz. **O que nos faria parar** transforma o projeto em pergunta, porque admite uma resposta negativa.

Cristiano Roos, em tese na Universidade Federal de Santa Catarina, estudou como empresas brasileiras e alemãs escolhem projetos e propôs um modelo que combina séries de números com julgamentos [@roos2014]. A justificativa dele é que a escolha costuma depender de avaliação subjetiva. Uma nota calculada ajuda a comparar candidatos. Ela não detecta o erro do terceiro tipo, porque todos os candidatos já chegam com o problema definido por alguém.

## Medir: a unidade decide o resultado
A primeira passada mostrou uma medida que escondia o retrabalho. Existe um caso mais sutil, em que a medida está certa e a **unidade** faz o número brilhar.

O programa costuma usar defeitos por milhão de oportunidades. Oportunidade é cada chance de errar. Cada estante da marcenaria tem, em média, 0,31 erro. Se a equipe disser que há 4 oportunidades por peça, uma por etapa, são 77.500 defeitos por milhão. Se disser que há 40, contando cada furo e cada canto, são 7.750. Na escala de sigmas, com o ajuste habitual, a oficina passa de 2,9 para 3,9. Nenhuma peça melhorou.

::: limite A mesma oficina, um sigma a mais
Oportunidade é escolha de quem mede. Compare um número desses com ele mesmo ao longo do tempo, com a mesma regra. Não compare duas empresas, nem dois setores, sem ler as duas listas de oportunidades. Entre a taxa por peça e a taxa por oportunidade, a cliente vive a primeira.
:::

O ajuste habitual merece explicação, porque é a parte mais contestada da aritmética do programa. Seis desvios-padrão entre a média e o limite dariam cerca de dois defeitos por **bilhão**, contando os dois lados. Os famosos 3,4 por **milhão** aparecem quando se supõe que a média do processo se desloca 1,5 desvio com o tempo. As duas contas são de curva normal e podem ser refeitas em uma planilha.

De onde sai o 1,5? Suzanne de Treville e colegas foram aos textos de Harry para reconstruir a história. A equipe da Motorola sabia que a média de uma amostra é incerta e que o processo muda com o tempo. Propôs correções, e a direção as achou técnicas e complicadas demais. Por volta de 1984 e 1985, adotou-se o deslocamento fixo de 1,5 como atalho simples. Depois, os manuais passaram a tratá-lo como fato da natureza. A crítica é de fundo: um processo cuja média anda não está sob controle, e o certo é achar o que a moveu, em vez de reservar folga para o passeio. A área acadêmica, escrevem, aceitou e ensinou isso sem examinar [@detreville2023].

Davis Bothe defende o ajuste por outro caminho. Ele reconhece que por anos só se ofereceram estudos empíricos como justificativa, e argumenta que as cartas de controle demoram a perceber deslocamentos dessa ordem. Seria prudente descontar o que a vigilância não vê [@bothe2002]. O argumento vale para quem usa aquelas cartas, e não transforma 1,5 em constante.

O conselho prático é modesto. Use a taxa de peças certas de primeira. Ela é entendida por quem fura, por quem compra e por quem paga. Como combinar a regra de contagem entre duas pessoas é assunto de [aula:operacional].

Há mais uma pergunta sobre a unidade: a medida fala de quem? Lameijer reuniu 312 projetos de vários setores e notou, nas definições típicas que extraiu deles, que quase nada era medido fora da organização. Para saber da cliente, contavam reclamações. Ele pede que se considere quem usa o produto, para que o projeto melhore algo de verdade em vez de reduzir o sinal do problema [@lameijer2017, p. 14 e 122-123]. A diferença é concreta. Um formulário de queixa mais comprido reduz as reclamações, e nenhuma estante chega antes.

## Analisar: muitas suspeitas, poucas provas
A análise tem duas metades com regras opostas, como a figura dos dentes mostrou. Na primeira, a equipe quer **muitas** suspeitas. De Mast e Albert Trip estudaram como especialistas usam gráficos em projetos e recomendam olhar para o que chama atenção, perguntar que mecanismo produziria aquilo e guardar a ideia como hipótese. O raciocínio é informal e especulativo, e assim deve ser [@demast2007b, p. 302].

Na segunda, quer **derrubar** as suspeitas. É aí que o excesso cobra. Cada fator testado tem uma chance de parecer importante por acaso. Com o critério comum de 5% e nenhum fator verdadeiro, testar 20 suspeitas produz ao menos um falso achado em 64% das vezes. Um sistema digital registra centenas de colunas, e esse número chega perto de 100%.

A regra que resolve cabe em uma frase: **o dado que sugeriu a causa não serve para confirmá-la**. Achou uma pista na folha de novembro? Escreva o que espera ver em dezembro e confira em dezembro.

## Analisar: separe antes de comparar
Volte às peças de sexta-feira. A folha diz que, na furação, 68% saem certas às sextas e 86% nos outros dias. Alguém propõe conversar com quem trabalha na sexta. Antes disso, abra os dois grupos pela largura da tábua. Os números são inventados.

| Peças certas | Tábua larga | Tábua estreita | Parte estreita do dia | Total do dia |
|---|---|---|---|---|
| Sexta-feira | 92% | 62% | 80% | 68% |
| Outros dias | 92% | 62% | 20% | 86% |

Dentro de cada largura, a sexta é igual aos outros dias. A diferença inteira vem da mistura: a oficina deixa as tábuas estreitas para o fim da semana. O dia estava associado ao erro e não o causava. Quem parasse na primeira linha da folha conversaria com a pessoa errada.

Separar assim se chama **estratificar**. A dificuldade é que o papel não diz por qual coluna abrir. Diz quem trabalha ali. Pergunte "o que é diferente nas sextas?" antes de perguntar "quem erra nas sextas?".

## Analisar: mexer em uma coisa por vez pode esconder a resposta
Muita gente aprende que experimento bom muda um fator de cada vez. Para causas que se combinam, isso falha. Suponha que alguém tenha separado as peças da marcenaria por largura de tábua. Os números são inventados e fecham com os da aula.

| Peças certas na furação | Sem gabarito | Com gabarito | Diferença |
|---|---|---|---|
| Tábua larga (60% das peças) | 92% | 93% | 1 ponto |
| Tábua estreita (40%) | 62% | 87% | 25 pontos |
| Todas | 80% | 90,6% | 10,6 pontos |

A média de 80% descrevia uma peça que não existe. Havia um processo bom e um ruim somados. O gabarito quase não ajuda a tábua larga e muda a vida da estreita. Damiana tinha dito isso no primeiro dia: "a broca escapa quando a tábua é estreita".

```svg alt="Gráfico com duas linhas. Tábua larga vai de 92% a 93%. Tábua estreita sobe de 62% a 87%" legenda="Cada linha é uma largura de tábua. Linhas paralelas diriam que o gabarito ajuda as duas por igual. Aqui quase toda a ajuda vai para a estreita."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M70 30V220H380" fill="none" stroke="#64748b" stroke-width="2"/><path d="M64 198H380" stroke="#26323f" stroke-width="1.5"/><text x="58" y="203.0" font-size="15" text-anchor="end" fill="#a9b7c6">60%</text><path d="M64 110H380" stroke="#26323f" stroke-width="1.5"/><text x="58" y="114.99999999999999" font-size="15" text-anchor="end" fill="#a9b7c6">80%</text><path d="M64 22H380" stroke="#26323f" stroke-width="1.5"/><text x="58" y="26.99999999999997" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><path d="M120 57L310 53" stroke="#6aaeff" stroke-width="4"/><path d="M120 189L310 79" stroke="#facc15" stroke-width="4" stroke-dasharray="10 5"/><circle cx="120" cy="57" r="7" fill="#6aaeff"/><circle cx="310" cy="53" r="7" fill="#6aaeff"/><circle cx="120" cy="189" r="7" fill="#facc15"/><circle cx="310" cy="79" r="7" fill="#facc15"/><text x="200" y="45.19999999999999" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">tábua larga</text><text x="236" y="171.6" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">tábua estreita</text><text x="112" y="79.19999999999999" font-size="15" text-anchor="end" fill="#6aaeff">92%</text><text x="112" y="179.2" font-size="15" text-anchor="end" fill="#facc15">62%</text><text x="322" y="44.79999999999998" font-size="15" text-anchor="start" fill="#6aaeff">93%</text><text x="322" y="95.19999999999999" font-size="15" text-anchor="start" fill="#facc15">87%</text><text x="120" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">sem gabarito</text><text x="310" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">com gabarito</text><text x="200" y="276" font-size="15" text-anchor="middle" fill="#e6edf3">As linhas não são paralelas: há interação.</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M120 189L310 79"/></circle></svg>
```

O nome técnico é **interação**: o efeito de um fator depende do nível do outro. Ela tem três consequências. Quem testar o gabarito só em tábuas largas vai concluir que não funciona. O ganho de 10 pontos vale para esta mistura; se as encomendas de tábua estreita caírem para 10%, a oficina sem gabarito acerta 89%, com ele acerta 92,4%, e o ganho encolhe para 3,4 pontos. E a causa ganha um endereço mais preciso, que abre outra solução: desenhar a estante sem tábuas estreitas.

Para achar interações, varie os fatores juntos e observe todas as combinações. Com dois fatores de dois níveis são quatro grupos, e cada peça ajuda a responder às duas perguntas.

## Melhorar: a comparação faz a prova
Uma mudança funciona quando o resultado difere do que teria acontecido sem ela. Esse "sem ela" nunca é visto, e tem de ser construído. Em ordem de força:

1. **Sorteio.** Metade das peças do dia usa o gabarito, por moeda. O dia, a pessoa e a madeira ficam iguais nos dois lados.
2. **Entrada em etapas.** A bancada 1 começa em março, a 2 em abril, a 3 em maio. Quem ainda não entrou mostra o que aconteceria sem a mudança.
3. **Série longa.** Doze medidas antes e doze depois. Dá para ver se a melhora já vinha.
4. **Um antes e um depois.** Serve para contar a história. Não separa a mudança do acaso, do mês ou da atenção.

A segunda opção é a mais útil nas empresas, porque quase nada entra em toda parte no mesmo dia. A fila já existe. O que falta é medir quem está esperando.

## Controlar: um limite é uma troca entre dois arrependimentos
Damiana para a furação abaixo de 85 certas em 100. O número veio de uma conversa. O que ele faz pode ser calculado. O programa supõe 100 peças por semana, independentes entre si.

```python rodar
from math import comb


def abaixo_de_85(certas):
    # chance de contar menos de 85 em 100 pecas
    return sum(comb(100, k) * certas**k * (1 - certas) ** (100 - k) for k in range(85))


for certas in (0.92, 0.90, 0.88, 0.85, 0.80):
    p = abaixo_de_85(certas)
    print(
        f"a furacao acerta {certas:.0%}:",
        f"alarme em {p:.0%} das semanas,",
        f"espera media de {1 / p:.1f}",
    )
```

Se tudo continuar bem, com 90%, o alarme toca à toa em 4% das semanas, uma a cada 25 em média. Se a furação voltar aos 80% antigos, ele toca em 87% das semanas, e a oficina descobre quase na hora. Uma queda para 88% passa muito tempo sem ser vista. Subir o limite para 88 pegaria essa queda e traria alarmes falsos demais. Não há limite certo. Há quem pague por cada tipo de erro, e essas pessoas deveriam escolher juntas. Como tirar limites dos próprios dados é o assunto de [aula:controle].

A conta também responde ao caso dos 84, que a primeira passada deixou em aberto. Ver exatamente 84 é 3,3 vezes mais provável se a furação voltou a 80% do que se está em 90%. É um indício fraco, porque as semanas boas eram maioria. Na semana seguinte vieram 83, que é 7,4 vezes mais provável. Os dois juntos multiplicam: cerca de 25 vezes. A primeira semana pede olhar o gabarito. A segunda pede parar.

O limite resolve metade do controle. A outra metade é gente. Nas empresas da Tailândia, o difícil era sustentar o resultado quando o projeto acabava, sobretudo se ele atravessava áreas e ninguém recebia de fato a responsabilidade. Duas saídas apareceram em parte delas: fazer da pessoa dona do processo a patrocinadora do projeto desde o começo, e acompanhar o resultado por doze meses depois do encerramento. O estudo conclui que as ferramentas de controle, sozinhas, não sustentam a melhora [@nonthaleerak2008, p. 293-294].

::: definicao Controle de verdade
Uma pessoa **nomeada**, com **tempo** para olhar, um **limite** combinado antes, uma **ação** já descrita e **autoridade** para executá-la sem pedir licença. Se faltar a autoridade, o que existe é um aviso.
:::

## O roteiro em tamanho pequeno
Um projeto completo leva meses. Boa parte dos problemas de uma equipe cabe em cinco encontros de uma hora, com trabalho entre eles. A proposta é da aula, e mantém as cinco provas.

1. **Encontro 1, a carta.** Três enunciados do problema, um escolhido, e a frase sobre o que se fará com o ganho. Quem faz o trabalho fala primeiro.
2. **Duas semanas de folha.** Uma linha por peça, com todas as etapas. Duas pessoas contam as mesmas vinte peças e comparam.
3. **Encontro 2, a folha.** Onde se perde mais? Os erros andam juntos? A carta ainda está certa? Se não estiver, reescreva e diga por quê.
4. **Encontro 3, as suspeitas.** Dez minutos de ideias sem crítica. Depois, para cada uma: o que **não** veríamos se ela fosse verdade? Escolha uma ou duas para testar.
5. **Duas semanas de teste com comparação.** Por sorteio, se der. Por bancada, se não der.
6. **Encontro 4, o resultado.** O número com o intervalo, e o que surpreendeu. Um resultado negativo é registrado com o mesmo cuidado.
7. **Encontro 5, a passagem.** Nome, limite, ação e data de releitura. Marque no calendário, naquele momento, a visita de três meses depois.

Se no encontro 2 a causa já estiver evidente e o conserto for barato, pare o roteiro e conserte. Terminar antes é um bom resultado.

## Um caso digital: quando o robô entra no roteiro
Software parece dispensar tudo isso, porque o registro é automático. Lameijer e colegas publicaram um projeto em uma instituição financeira que tinha passado parte da revisão de clientes para robôs de software. A suposição inicial era que a automação faria quase tudo e falharia pouco [@lameijer2024, p. 238]. A medição mostrou outra coisa. Em média, 33% dos arquivos do robô saíam certos de primeira. O trabalho manual estava em 90% [@lameijer2024, p. 242].

O projeto voltou à primeira página. A equipe reconheceu que a estimativa era alta demais e fixou 60% como objetivo do robô [@lameijer2024, p. 246]. Também descobriu que o tipo de cliente influenciava muito o resultado e não podia ser mudado, e sim considerado no planejamento [@lameijer2024, p. 249].

Três lições servem a quem trabalha com dados e sistemas. Registro automático não é medida: foi preciso juntar arquivos, tirar dias sem execução e combinar o que contava. A meta de um sistema novo é um palpite até alguém medir. E mudar a meta depois de medir pode ser honestidade ou conveniência. O que separa as duas é escrever a meta antiga ao lado da nova, com o motivo.

# quebre
## A melhora que viria de qualquer jeito
A primeira passada mostrou uma medida cega. Este é o defeito seguinte: a medida enxerga, melhora de verdade, e o projeto leva o crédito por algo que não fez.

O melhor exemplo vem de hospitais. Um programa em Michigan, nos Estados Unidos, tinha reduzido infecções ligadas a cateteres em unidades de terapia intensiva. A Inglaterra quis repetir o resultado e fez um programa nacional, com treinamento, coleta de dados e apoio à cultura de segurança. Em vinte meses, a taxa nas unidades de adultos caiu de 3,7 para 1,48 por mil dias de cateter. É uma queda de 60% [@bion2013].

Com o relatório comum, a história terminaria em aplauso. Só que as unidades tinham entrado em grupos, em datas diferentes. Isso permitiu olhar para quem ainda esperava. Cada grupo novo começou no nível a que o anterior já tinha chegado. A queda não acelerou depois do treinamento. E as infecções adquiridas **fora** da terapia intensiva, que o programa nem tratava, caíram junto [@bion2013].

```svg alt="Linha de infecções que desce ao longo do tempo. Quatro grupos entram em datas diferentes, e cada um começa sobre a mesma linha" legenda="Esquema, sem escala. Cada ponto é a entrada de um grupo de unidades no programa. Se o programa fosse a causa da queda, os grupos que esperavam continuariam no alto."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M40 24V220H386" fill="none" stroke="#64748b" stroke-width="2"/><path d="M50 50L370 190" stroke="#94a3b8" stroke-width="3" stroke-dasharray="4 6"/><path d="M66 57V212" stroke="#6aaeff" stroke-width="2" stroke-dasharray="3 5"/><circle cx="66" cy="57" r="9" fill="#6aaeff"/><text x="78" y="47.0" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">grupo 1</text><path d="M142 90V212" stroke="#c084fc" stroke-width="2" stroke-dasharray="3 5"/><circle cx="142" cy="90" r="9" fill="#c084fc"/><text x="154" y="80.25" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">grupo 2</text><path d="M218 124V212" stroke="#34d399" stroke-width="2" stroke-dasharray="3 5"/><circle cx="218" cy="124" r="9" fill="#34d399"/><text x="230" y="113.5" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">grupo 3</text><path d="M294 157V212" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="3 5"/><circle cx="294" cy="157" r="9" fill="#fb8b8b"/><text x="306" y="146.75" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">grupo 4</text><text x="30" y="16" font-size="15" text-anchor="start" fill="#a9b7c6">infecções</text><text x="210" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">tempo: cada grupo entra depois do anterior</text><text x="200" y="268" font-size="15" text-anchor="middle" fill="#e6edf3">Quem entra depois já começa mais baixo.</text><text x="200" y="289" font-size="15" text-anchor="middle" fill="#e6edf3">A linha descia antes de o programa chegar.</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M50 50L370 190"/></circle></svg>
```

Quem conduziu o estudo escreveu que a redução provavelmente fazia parte de uma tendência mais ampla. Mary Dixon-Woods e colegas foram às unidades entender o que se passava. Observaram que muitos programas não conseguem superar a maré que já subia, e que a boa prática pode chegar por vários caminhos, dos quais o programa é um [@dixonwoods2013]. A maré também tinha causas: anos de campanhas, regras e cobranças anteriores.

Outro estudo britânico chegou perto disso com hospitais de comparação. Uma iniciativa investiu 775 mil libras em cada um de quatro hospitais. A avaliação independente acompanhou outros 18. A anotação da frequência respiratória dos pacientes subiu de 37% para 78% nos participantes, um salto que encheria um cartaz. Nos hospitais de fora, foi de 40% para 69%. Naquele item houve uma diferença a favor do programa. Na maior parte dos outros, não houve efeito adicional [@benning2011].

Nenhum dos dois programas era DMAIC. O que eles ensinam vale para qualquer projeto com um "antes" e um "depois": a pergunta decisiva é o que aconteceu com quem ficou de fora.

## O que as revisões da saúde encontraram
A saúde é o setor em que o método foi avaliado com mais exigência, porque ali existe a tradição de pedir comparação. A primeira passada citou uma das revisões. Junte as outras, e aparece um padrão.

| Revisão | O que reuniu | O que concluiu |
|---|---|---|
| Vest e Gamm (2009) | 9 estudos de Seis Sigma nos Estados Unidos, de 152 referências | Todos relatam sucesso; 1 dos 9 tinha grupo de comparação [@vest2009] |
| DelliFraine e outros (2010) | 177 artigos sobre Seis Sigma e Lean | 34 relatavam algum resultado; prova muito fraca de melhora na qualidade [@dellifraine2010] |
| Nicolay e outros (2012) | 34 estudos de vários métodos em cirurgia | Efeitos podem ser relevantes; 1 ensaio com sorteio; qualidade abaixo do ideal [@nicolay2012] |
| Hoefsmit e outros (2022) | 10 estudos em cirurgia cardíaca | Todos positivos; 5 dos 10 com qualidade ruim [@hoefsmit2022, p. 1 e 7] |

Uma quinta revisão, de Angels Niñerola e colegas, olhou para vinte anos de Seis Sigma na saúde. Reuniu 196 artigos, e o desenho mais comum era o estudo de caso [@ninerola2020].

O detalhe que mais ensina é a unanimidade. Vest e Gamm notam que todos os trabalhos concluíram que a implantação deu certo, e que a maioria tinha desenho fraco, análise inadequada ou explicações rivais em aberto [@vest2009]. Projetos de verdade falham, como mostram as pesquisas com quem os conduz. Se a literatura só tem acertos, os fracassos ficaram na gaveta. Quem lê vinte casos de sucesso aprende como se escreve um caso de sucesso.

"Prova fraca" não quer dizer "não funciona". Quer dizer que não se sabe, e que a sua medição local vale mais que o caso publicado de outra organização.

## No caixa da empresa, a resposta depende de como se pergunta
Morgan Swink e Brian Jacobs compararam 200 empresas que adotaram o Seis Sigma com empresas parecidas que não adotaram. Encontraram efeito positivo no retorno sobre os ativos. A melhora veio sobretudo de custos **indiretos**. Ganhos em custos diretos e em produtividade dos ativos não apareceram com clareza. E quem já tinha um sistema de qualidade maduro ganhou menos [@swink2012].

Thong Goh e colegas olharam para a bolsa. No dia do anúncio, em 20 casos, não houve retorno anormal significativo. No longo prazo, seis empresas do programa não superaram de forma significativa o índice do mercado [@goh2003]. Seis é pouco, e ausência de prova em amostra pequena decide quase nada. O estudo serve para esfriar promessas.

No Brasil, a pesquisa da USP cruzou investimento e ganho informado. Não achou correlação positiva entre os dois. Um achado ao lado explica parte da dificuldade: 73% das empresas não consolidavam os ganhos por meio de uma área financeira [@carvalho2007, p. 498]. A economia era calculada, então, por quem tinha interesse em que fosse grande.

::: debate Funciona?
**Sim, com ressalva.** A comparação com empresas parecidas é o desenho mais forte da lista, e o resultado é positivo. O parecido, porém, é só o que se conseguiu medir. Uma direção competente pode adotar o programa e também melhorar o caixa por outros motivos.

**Não se sabe.** As revisões da saúde são mais exigentes com cada projeto e saem de mãos quase vazias.

**As duas cabem juntas.** Um programa pode compensar na média sem que se saiba quais projetos funcionaram. E um projeto pode funcionar sem aparecer no resultado da empresa. Pergunte sempre de qual das duas coisas o número está falando.
:::

## Um sucesso de qualidade que quase afundou a empresa
A Analog Devices, fabricante de circuitos, começou em 1987 um programa de qualidade que funcionou. Em 1990, os defeitos tinham caído dez vezes, o rendimento quase dobrara e o tempo de fabricação caíra pela metade. No mesmo período, a ação foi de 18,75 para 6,25 dólares, e a empresa fez as primeiras demissões da sua história [@sterman1994, p. 1]. Fred Kofman, Repenning e Sterman construíram um modelo para entender por quê.

A explicação é desconfortável. Houve recessão, e ela não explica tudo. Melhorar libera capacidade depressa. Vender mais demora. No intervalo sobram máquinas e gente. A contabilidade mostra ociosidade, a direção sente pressão, e surgem as demissões. Quem tinha ajudado a melhorar entende o recado, e o compromisso acaba.

A conta da marcenaria tem o mesmo buraco. Passar de 71,5% para 80,4% devolve horas de bancada. Se não há mais encomendas, essas horas viram pergunta. Por isso a carta da parte anterior exige dizer **antes** o que se fará com o ganho.

## Um sucesso com comparação, e o que o enfraqueceu
Repenning e Sterman contam o caso da manutenção da DuPont. No início dos anos 1990, a empresa gastava com manutenção de 10% a 30% mais que as líderes do setor, e suas fábricas ficavam menos tempo funcionando. Uma equipe montou um modelo do problema e depois um jogo, em que mecânicos faziam papel de gerente e viam o custo de adiar o cuidado com as máquinas [@repenning2001, p. 82-84].

O texto traz o que falta em quase todos os casos: um grupo que ficou de fora. Nas fábricas que adotaram o programa até o fim de 1993, o tempo médio entre falhas das bombas subia 12% a cada vez que a experiência acumulada dobrava. Em 23 fábricas comparáveis que não adotaram, 5%. O custo direto de manutenção caiu 20% em média nas primeiras e subiu 7% nas outras [@repenning2001, p. 84-85]. A distância entre os dois grupos, e não os 12% sozinhos, é o que se pode creditar ao programa, com a ressalva de que as fábricas não foram sorteadas. Quem adotou cedo talvez já fosse mais disposto.

O final repete o tema desta parte. Cortes de custo decididos no nível da empresa trouxeram demissões, levaram embora parte das pessoas e limitaram a expansão [@repenning2001, p. 85]. Uma pessoa da equipe tinha previsto: quando os problemas diminuem, retiram-se as pessoas, e os problemas voltam. Os autores trabalharam com essas empresas e desenvolveram as ideias do modelo; leia o caso sabendo disso.

A lição está no título do artigo, uma frase de engenheiro que se pode resumir assim: ninguém recebe elogio pelo problema que não aconteceu. Na etapa de controle, o sucesso é invisível. Se quem coordena não contar o que **deixou** de dar errado, a última etapa parecerá custo sem retorno no próximo orçamento.

## O ganho que tem nome e endereço
Lameijer entrevistou pessoas em cinco organizações que usavam o método. Onde o contexto era ruim, o projeto foi lido como corte de custos, e vieram medo e resistência. Ele chama isso de problema do viés de custo: de tudo o que o projeto faz, a economia é o que recebe atenção mais longa e mais negativa. A recomendação é ser claro sobre o objetivo desde o início e separar a melhoria da meta de economia [@lameijer2017, p. 34-35 e 122].

A recomendação é boa e pede cuidado, porque separar no discurso é diferente de separar de fato. O projeto do banco tinha redução de pessoal entre os objetivos. O projeto do robô terminou com o número de gerentes de processo passando de cinco para três e a economia anunciada em euros [@lameijer2024, p. 252]. Os dois textos relatam isso como benefício, em uma linha. Nenhum conta o que houve com as pessoas.

Este é o ponto cego mais grave do método, e ele também é técnico. O roteiro inteiro depende de quem trabalha ali dizer onde erra. Damiana contou que a broca escapa. Se a informação dela virar a demissão dela, ninguém contará mais nada, e a próxima medição sairá limpa e falsa.

::: exemplo Três compromissos para escrever na carta
**A folha mede a etapa.** Nome de pessoa não entra, nem em planilha reservada.
**Ninguém perde a vaga por causa deste projeto.** Se a direção não pode prometer isso, que diga, e que a equipe decida sabendo.
**Quem deu a ideia aparece.** No relatório final, com o nome, se a pessoa quiser.
São propostas desta aula. A segunda é promessa trabalhista: quem assina precisa ter poder para cumprir, e o jurídico ou o sindicato devem participar.
:::

## A economia já estava no orçamento, com o cargo dela
Célula F14 da planilha: "Eficiência lentes, 2 postos, −124.800". Zenaide abriu o arquivo para conferir uma compra de moldes. O projeto que gerou aquela linha tinha nascido de uma ideia sua.

O laboratório é fictício e monta 900 lentes por dia. Antes do projeto, 12% voltavam para refazer: 108 por dia. Quatro pessoas cuidavam disso, 27 lentes cada uma. Zenaide, uma delas, notou que quase todas as voltas começavam na receita digitada. Propôs conferir o grau com a foto da receita na entrada. Em três meses, as voltas caíram para 5%, ou 45 por dia. Quarenta e cinco lentes pedem menos de duas pessoas. A conta que provava o valor da ideia era a mesma que apagava o posto de quem a teve.

### O que cada um sabia
Olímpio, do financeiro, não escondeu nada: lançou o que o relatório do projeto trazia na linha "ganho". Ninguém lhe disse que ali havia uma pergunta aberta. Gláucia, a diretora, aprovou a carta do projeto e viu que o campo "o que faremos com o ganho" estava em branco. Pensou em cobrar e deixou para depois, porque a resposta era desagradável. Zenaide não quer pena. Quer saber por que ninguém lhe contou.

E há os 23 papéis na caixa de sugestões do mês. A equipe inteira olha para ela.

### Refazer a conta antes de decidir
Cada lente refeita custa 38 reais em material e correio. São 63 a menos por dia. Em 250 dias, 598.500 reais por ano. Os dois postos valem 124.800, cerca de um quinto disso. **O grosso do ganho não depende de demitir ninguém.** Essa conta não estava na planilha porque ninguém separou as duas linhas.

Ela não encerra a discussão. Olímpio responde bem: "um quinto não é zero, e o ano está apertado". Gláucia tinha três saídas. Cortar os dois postos e ficar com tudo. Prometer que ninguém sai, sem dizer o que farão. Ou manter as quatro pessoas, com trabalho definido, e abrir mão dos 124.800 neste ano. Escolheu a terceira. Duas pessoas passam para a conferência de entrada, que até ali dependia de favor. As outras duas, entre elas Zenaide, continuam com as 45 lentes e com a caça à próxima causa. Vagas que abrirem por saída voluntária não serão repostas sem essa conversa.

**O preço.** Olímpio teve de refazer o orçamento, e o aumento geral de março encolheu para fechar a diferença. Quem não trabalha com lentes pagou um pedaço da promessa, e perguntou por quê. Gláucia garantiu um ano, por escrito, com o sindicato na mesa. Não garantiu dois, porque não sabe, e disse isso.

### O corte também leva quem ficou
Charlie Trevor e Anthony Nyberg juntaram dados de empresas de vários setores e perguntaram o que acontece **depois** de uma redução de quadro com quem não foi demitido. Reduções maiores vinham com mais pedidos de demissão, e a queda no compromisso com a empresa explicava parte disso. A ligação era mais fraca onde havia práticas vistas como justas ou que prendiam a pessoa ao lugar. Era mais forte onde a empresa investia em desenvolver a carreira [@trevor2008]. Lemos o resumo.

O último achado incomoda, porque contraria um consolo comum. Formar bem as pessoas não compensa o corte; pode facilitar a saída delas. São associações entre empresas, e o estudo não mede ideias que deixaram de ser dadas. Se a caixa do laboratório passaria de 23 para 4, ninguém sabe. Gláucia decidiu sem essa prova, e registrou que era uma aposta.

**Um degrau acima.** Uma principal não deixa um projeto sair da primeira etapa com o destino do ganho em branco. O campo vazio não é neutro: alguém o preencherá em outra planilha. Uma diretora encontra a própria omissão na célula F14. Quem adiou a pergunta foi ela, e a resposta chegou à pessoa errada, do pior jeito, em um arquivo de moldes.

::: exercicio A linha que ninguém explicou
Seu projeto cortou de 80 para 30 os relatórios refeitos por semana. Cada um custava 90 reais em horas externas, e o ano tem 48 semanas úteis. O orçamento novo prevê "menos 1 posto, 70 mil". A pessoa do posto deu a ideia. Escreva a nota à diretoria, com as duas contas separadas, e a primeira frase que diria a ela.
:::
::: solucao
As horas externas: $50 \times 90 \times 48 = 216.000$ por ano. O posto: 70 mil. Somados, 286 mil, e o posto é um quarto.

Nota: "O projeto economiza 216 mil em horas externas, sem mexer na equipe. O orçamento soma a isso um posto de 70 mil que o projeto não propôs. Peço uma decisão explícita, com dono e data: manter, com que trabalho; ou cortar, dito por quem decide. Recomendo manter por um ano. O custo é de 70 mil, e as próximas ideias dependem do que a equipe vir agora".

A ela: "há uma linha no orçamento sobre o seu posto. Não está decidido, eu pedi que decidam até sexta, e você precisava saber por mim".

**Correção, de 0 a 5.** Separa as duas economias, com as contas certas (1). Pede decisão com dono e data (1). Recomenda e diz o preço (1). Conta à pessoa cedo, sem prometer o que não pode cumprir (1). Trata o financeiro como quem recebeu um dado incompleto, e não como inimigo (1).
:::

## Quando o método vira religião
A 3M cresceu com fama de inventiva. Pessoas da pesquisa podiam usar parte do tempo em ideias próprias, e o bloco de recados adesivo nasceu de uma cola que tinha dado errado. No começo dos anos 2000, uma direção nova, vinda da General Electric, implantou o Seis Sigma em toda a empresa. Anna Canato e Davide Ravasi acompanharam o processo por anos.

Até o fim de 2004, cerca de 80 mil pessoas tinham sido treinadas. Mais de 11 mil projetos estavam concluídos no início daquele ano. As economias anunciadas nos três primeiros anos eram de uns 400 milhões de dólares por ano [@canato2015, p. 10-12]. Depois, cada projeto novo passou a render menos. As pessoas começaram a dizer que aquilo tinha virado religião, seguida com ou sem benefício. As medidas do programa pareciam importar mais que os resultados. A parte da receita vinda de produtos novos caiu, e a frase que circulava era que, com aquelas regras, o bloco adesivo não teria existido [@canato2015, p. 12-13]. O uso foi ficando cerimonial: preenchia-se o formulário e decidia-se por fora.

Quando a direção saiu, em 2005, a estrutura foi desmontada. Quem parasse aqui escreveria "fracasso". O estudo continuou até 2008 e encontrou algo melhor. Gente que tinha criticado o programa usava, por vontade própria, várias das ferramentas. As pessoas verificavam mais se o resultado batia com o esperado. O que não ficou foi a obrigação [@canato2015, p. 15-16].

Mary Benner e Michael Tushman ajudam a entender o mecanismo. Em vinte anos de patentes das indústrias de fotografia e tintas, mais certificação de processos veio acompanhada de mais inovação que aproveita o que já se sabe, e a fatia dela no total cresceu [@benner2002]. O programa deles era o ISO 9000, e o estudo mostra associação. A lógica é conhecida: um método que reduz variação trata a surpresa como defeito. Em uma furação, ela é. Em um laboratório, às vezes é o produto.

::: limite Onde não levar o roteiro
**Para inventar.** Não há processo para medir, e o erro ainda é fonte.
**Para emergência.** Primeiro se apaga o fogo; o estudo vem depois.
**Para conserto conhecido e barato.** Conserte e meça.
**Para conflito.** Se duas áreas discordam sobre o que é um bom resultado, mais dados sobre a taxa não resolvem. É conversa sobre valor, assunto de [aula:valor].
**Para volume mínimo.** Com seis casos por ano, trabalhe caso a caso, com as pessoas que os viveram.
:::

## O programa comprado pronto
Se o DMAIC é um roteiro, copiar deveria ser suficiente. Lameijer reconstruiu sete anos de uma empresa de engenharia que implantava o programa. Achou 220 momentos em que a equipe responsável aprendeu alguma coisa e classificou cada um. Em 86 deles, ou 39%, tratava-se de aplicar uma prática pronta. Em 123, ou 56%, foi preciso construir uma prática própria, por adaptação ou por conflito [@lameijer2017, p. 106]. Os percentuais são conta desta aula. A mudança também não foi gradual. Houve anos quietos e uma fase em que muita coisa se quebrou e se refez de uma vez.

No mesmo trabalho, ele examinou os modelos que ensinam a implantar o programa. Achou-os genéricos, com um destino fixo copiado de empresas famosas, e com conselhos que dizem o que atingir sem dizer como [@lameijer2017, p. 122]. A conclusão serve de aviso a quem contrata: dá para comprar o curso. As perguntas incômodas que fazem o curso funcionar são da casa. Quem decide quando a medida contraria a chefia? O que acontece com a hora que sobra?

É um caso só, escrito por gente ligada ao instituto que ensina e assessora o método. Isso dá acesso raro e um interesse a considerar.

## Medir muda quem é medido
Na primeira passada, ninguém gostou de contar os próprios erros. Suponha que, no mês da contagem, todos tenham furado com mais calma. A linha de base sairia boa demais, e o gabarito pareceria pior do que é. O contrário também acontece: no teste, com todos olhando, o cuidado sobe, e o gabarito leva o crédito.

Isso se chama efeito Hawthorne, por causa de uma fábrica de telefones onde se fizeram estudos famosos entre 1924 e 1933. Jim McCambridge e colegas reuniram 19 estudos feitos para medir o efeito, quase todos em saúde. A maioria encontra **algum** efeito de participar de uma pesquisa. O tamanho, as condições e o mecanismo continuam incertos, e eles preferem abandonar a ideia de um efeito único [@mccambridge2014]. Portanto, nem ignore nem use como explicação coringa. Meça por tempo suficiente para que a folha vire rotina, e compare grupos que sejam observados do mesmo jeito.

## Fracasso, segundo quem conduz
O levantamento piloto brasileiro perguntou a 42 especialistas em que fase os projetos morrem. Em quase todas as fases, cerca de metade respondeu que a perda era pequena. No controle, apareceu um grupo diferente: 17% disseram que **mais da metade** dos projetos fracassa ali, porque o resultado não se mantém [@antony2019, p. 22].

São opiniões, de poucas pessoas, do mesmo tipo de cargo, e o próprio estudo se apresenta como piloto. Ainda assim o desenho das respostas é instrutivo. Se a última etapa falha em silêncio, os outros quatro relatórios já foram apresentados e aplaudidos. Ninguém tem motivo para reabrir a pasta. Volte à marcenaria um ano depois e pergunte pelo gabarito. É o teste mais barato que existe, e quase nenhum projeto o faz.

# agora
## Exercícios, da carta ao limite
::: exercicio 1. Tire a solução de dentro do problema
Reescreva cada frase como problema mensurável e diga quem sofre: (a) "Precisamos de um aplicativo para a fila do posto"; (b) "Falta treinamento na equipe da cozinha"; (c) "O sistema antigo é o culpado pelos erros do relatório".
:::

::: solucao
**(a)** "Quem chega às 7h espera em média quantos minutos até ser chamado?" Sofre quem está doente e quem perde a manhã de trabalho. O aplicativo talvez atenda, e talvez exclua quem não tem telefone.
**(b)** "De cada 100 pratos, quantos voltam, e por quê?" Sofrem quem pediu e quem refaz. Treinar é uma resposta possível; um fogão desregulado produz o mesmo sintoma.
**(c)** "Quantas linhas do relatório são corrigidas à mão por mês, e em que campo?" Sofre quem corrige. "Culpado" é uma conclusão, e ela apareceu antes da medida.
Critério: se a frase sobrevive à pergunta "e se a solução fosse outra?", virou problema.
:::

::: exercicio 2. Os erros andam juntos?
Um processo tem três etapas com 90% de acerto cada. (a) Que valores o total pode ter? (b) Quanto seria com etapas independentes? (c) A contagem por peça mostrou que 80% passam por todas. O que isso sugere?
:::

::: solucao
**(a)** Pelo teorema, entre $1 - 0{,}3 = 70\%$ e 90%. **(b)** $0{,}9^3 = 72{,}9\%$. **(c)** O total observado é maior que o independente. As falhas se concentram em menos peças: quem falha em uma etapa tende a falhar em outras. Procure algo que essas peças tenham em comum e que venha **antes** das três etapas, como um fornecedor, um tipo de pedido ou um cadastro incompleto. Cuidado: com amostra pequena, 80 e 73 podem ser o mesmo número.
:::

::: exercicio 3. Rende mais ou custa menos?
Três etapas independentes acertam 97%, 90% e 85%. Cortar os erros pela metade custa, em milhares de reais, 1 na primeira, 3 na segunda e 12 na terceira. Onde você começa?
:::

::: solucao
$T = 0{,}97 \times 0{,}90 \times 0{,}85 = 0{,}742$. Pela fórmula, os ganhos são 1,1, 4,1 e 6,5 pontos. Por mil reais: 1,15, 1,37 e 0,55. A pior etapa dá o maior ganho e o pior retorno. Com verba curta, comece pela segunda e depois faça a primeira: 4 mil reais por uns 5,3 pontos. A terceira espera outra ideia, mais barata. Se a promessa ao cliente exigir 80%, a conta muda: a segunda e a terceira juntas chegam a cerca de 85%, e passa a valer o que atinge a meta.
:::

::: exercicio 4. Vale a pena investigar?
Trocar a tela de cadastro custa 8 e rende 30, se a causa for a tela. Treinar custa 5 e rende 25, se a causa for falta de instrução. As chances são 40% e 40%; nos outros 20%, nada disso resolve. Quanto se pode pagar por uma investigação perfeita? E por uma imperfeita?
:::

::: solucao
Hoje: tela, $0{,}4 \times 30 - 8 = 4$; treinar, $0{,}4 \times 25 - 5 = 5$. Escolhe-se treinar, com 5. Sabendo a causa: $0{,}4 \times 22 + 0{,}4 \times 20 + 0{,}2 \times 0 = 16{,}8$. O teto é $16{,}8 - 5 = 11{,}8$. Uma investigação que às vezes erra vale menos que isso, e nunca mais. Observe que não se considerou fazer as duas coisas. Fazer ambas rende $0{,}4 \times 30 + 0{,}4 \times 25 - 13 = 9$, melhor que qualquer uma sozinha, e o teto cai para 7,8. Uma opção esquecida infla o valor da pesquisa.
:::

::: exercicio 5. Outra regra para Damiana
Em vez de parar com uma semana abaixo de 85, ela propõe parar com **duas seguidas abaixo de 88**. Com 90% de acerto, uma semana dá menos de 88 com chance 0,198. Com 80%, 0,975. Com 88%, 0,424. Compare as duas regras.
:::

::: solucao
Supondo semanas independentes, a chance de duas seguidas é o quadrado: 3,9% com a furação boa, 95% com a furação de volta a 80% e 18% com a queda leve para 88%. A regra antiga dá 4,0%, 87% e 14%. A nova tem quase o mesmo alarme falso e enxerga melhor os dois problemas. O preço é o tempo: nunca avisa antes da segunda semana. Se peça mal furada for risco de queda da estante sobre alguém, uma semana de atraso é cara demais. Se for retrabalho, a regra nova é melhor. As duas podem conviver, e a chance de alarme falso então sobe.
:::

## Um caso de qualificação: o fechamento que melhorou em toda parte
::: exercicio 6. Banco Alameda
O Banco Alameda é fictício, e os números também. O fechamento mensal de dados exige que cada lote seja conciliado. Em março, na área A, 62% dos lotes passaram de primeira. Um projeto DMAIC concluiu que a causa era digitação e pôs uma validação na tela, em junho. Em setembro, 81% passaram. O relatório diz: "ganho de 19 pontos; replicar no banco inteiro". Custo da réplica: 900 mil reais.

Outros fatos aparecem quando você pergunta:

- A área B não recebeu a tela. Foi de 64% para 78% no mesmo período.
- Cada percentual vem de 400 lotes.
- Em julho, os lotes com menos de dez registros deixaram de contar, nas duas áreas.
- A equipe de A passou de nove para seis pessoas em agosto. O relatório cita a economia.
- Uma analista de A conta que, desde agosto, lotes duvidosos são divididos em dois antes de entrar, "porque aí passam".
- O patrocinador do projeto será promovido em novembro.

A diretoria decide em dez dias. Escreva um parecer de até duas páginas: o que se pode afirmar, o que não se pode, o que fazer com os 900 mil e como tratar a fala da analista.
:::

::: solucao Um parecer defensável, comentado
**O que se pode afirmar.** Os lotes de A passam mais do que passavam. O aumento simples é de 19 pontos, com intervalo de 13 a 25. Como B subiu 14 sem a tela, o efeito que sobra para ela é de cerca de 5 pontos. O intervalo desse valor vai de -4 a 14. Com estes dados, a tela pode ter ajudado bastante, pouco ou nada.

**O que não se pode.** Dizer "19 pontos". A regra de contagem mudou em julho; ela afeta as duas áreas, e por isso B ajuda a descontá-la, desde que as duas tivessem parte parecida de lotes pequenos. Isso não foi verificado. Também não se pode dizer que a causa era digitação: o relatório não mostra que outra explicação foi testada.

**A fala da analista.** Se lotes duvidosos são divididos, a unidade mudou. Um lote ruim vira dois, e um passa. O ganho de A pode ser em parte aritmético. A informação é valiosa e perigosa para quem a deu. Peça a contagem de lotes por mês e o tamanho médio, em A e em B, sem dizer de onde veio a pergunta. Não a cite no parecer sem que ela concorde. Repare no contexto: seis pessoas fazendo o trabalho de nove sob uma meta. Dividir lotes é a resposta previsível, e não falta de caráter.

**Os 900 mil.** Não replicar agora. Proposta: levar a tela a duas outras áreas em meses sorteados, com a regra de março, a contagem por registro e não por lote, e três meses de medida. Se o efeito for de ao menos 5 pontos na regra antiga, replicar o resto. **Preço:** um trimestre de atraso e uma conversa difícil com o patrocinador. **O que mudaria a recomendação:** se a falha de conciliação trouxer risco regulatório imediato, a validação pode entrar já, por prudência, e o parecer deve dizer que a decisão é por precaução, e não por prova.

**Outra resposta se sustenta.** Replicar já, se a tela custar pouco para manter e se o contrato permitir sair em seis meses. É uma aposta declarada, com a mesma medição. O que não se sustenta é replicar por causa dos 19 pontos.
:::

| Critério | Fraco | Bom | Excelente |
|---|---|---|---|
| Efeito | Aceita ou rejeita os 19 pontos | Desconta a área B | Dá o intervalo e diz o que ele permite |
| Medida | Não nota a regra | Aponta a mudança de julho | Liga a divisão de lotes à unidade de contagem |
| Pessoas | Denuncia a analista ou a ignora | Protege a fonte | Explica o comportamento pela meta e pelo corte |
| Decisão | "Precisa de mais estudo" | Entrada em etapas | Preço, critério de sucesso e condição de mudança |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Doze meses depois do encerramento, quanto do ganho de projetos de melhoria ainda existe, e o que distingue os que duram?

**Método.** Acompanhamento de projetos já encerrados, em 4 a 6 organizações de setores diferentes. Inclua todos os projetos fechados em um semestre, e não os que a empresa escolher mostrar. Registre antes a definição de "manter": ao menos metade do ganho, na mesma regra de contagem.

**Dado.** Três medidas da mesma variável: antes, no encerramento e doze meses depois. Uma entrevista curta com quem faz o trabalho, e outra com quem conduziu.

**Análise.** Proporção mantida, com intervalo. Compare projetos com e sem pessoa responsável nomeada, descrevendo sem prometer causa. Com 30 a 40 projetos, só diferenças grandes aparecem.

**Ameaças à validade.** Quem aceita participar costuma ter orgulho do que fez. A regra de contagem pode ter mudado. O ganho pode ter sumido porque o processo deixou de existir, e isso não é fracasso.

**Ética.** Consentimento, sem repasse de nomes à chefia. Um projeto que se desfez não pode virar avaliação de desempenho de ninguém.

# lembrar
## O que está em disputa hoje
**A ordem ajuda ou engessa?** A primeira passada resume: a causa vem antes da solução. De Mast, que defende o método, cobra dele o caráter repetido do aprendizado [@demast2002, p. 56]. MacDuffie recomenda categorias que não se fechem cedo [@macduffie1997]. As duas críticas deixam a regra principal de pé e atacam a leitura em linha reta. Uma saída é manter as cinco provas e permitir a volta, desde que ela fique escrita.

**A aritmética do sigma deve continuar?** Bothe defende o deslocamento de 1,5 [@bothe2002]. De Treville e colegas pedem que a área volte aos fundamentos e pare de ensinar o atalho [@detreville2023]. Em uma consulta a 86 especialistas de manufatura e universidade, o item sobre esse problema técnico ficou na metade de baixo da lista [@antony2019b, p. 14]. Quem usa se incomoda pouco. Isso pode significar que o tema é irrelevante no dia a dia ou que a imprecisão já foi absorvida como hábito.

**O roteiro serve quando os dados já existem?** O método nasceu quando medir era caro. No projeto do robô, os dados vinham do sistema, e o trabalho foi entender o que significavam. O estudo conclui que faltam mecanismos melhores para validar grandes bases geradas por sistemas e que a formação precisa mudar [@lameijer2024, p. 232]. Com muitas colunas à mão, a etapa difícil passa de coletar para resistir à tentação de testar tudo.

## Três perguntas abertas e como investigar cada uma
::: aberto O ganho dura?
**Por que está aberta:** Vest e Gamm registram a falta de evidência de efeito duradouro; em um dos estudos de Lean que examinaram, o efeito diminuiu até desaparecer [@vest2009].
**Método:** o projeto da seção anterior, com medida um ano depois.
**Dado:** a mesma variável, na mesma regra, em três momentos.
**Ameaça:** processos mudam por outros motivos ao longo de um ano.
**O que mudaria a conclusão:** se os ganhos sumirem por igual com e sem responsável nomeado, a última etapa do método precisa de outra ideia.
:::

::: aberto O roteiro acrescenta algo à atenção?
**Por que está aberta:** programas com comparação mostram melhora também onde ninguém interveio [@bion2013; @benning2011], e participar de um estudo tem efeito incerto [@mccambridge2014].
**Método:** entrada em etapas, com três braços: roteiro completo, só medição com devolução dos resultados, e nada ainda.
**Dado:** peças ou casos certos de primeira, semanas de trabalho gastas, opinião de quem executa.
**Ameaça:** os grupos conversam, e a ideia boa se espalha.
**O que mudaria a conclusão:** se medir e devolver o resultado bastar na maioria dos casos, o roteiro completo fica para as causas difíceis.
:::

::: aberto Quem fica com o ganho?
**Por que está aberta:** os casos lidos aqui relatam redução de pessoal como benefício e não dizem o que aconteceu com as pessoas [@lameijer2017, p. 2-3; @lameijer2024, p. 252]. Não encontramos, nesta busca, um estudo que siga esse destino projeto a projeto.
**Método:** estudo de casos com registros de pessoal e entrevistas, incluindo quem saiu.
**Dado:** horas liberadas, para onde foram, salários, vagas e carga de quem ficou.
**Ameaça:** empresas que cortaram têm motivo para não abrir os dados.
**O que mudaria a conclusão:** se as horas virarem prazo menor e trabalho mais leve na maior parte dos casos, a desconfiança descrita na tese seria mais um problema de comunicação.
:::

## Leve isto para a segunda-feira
Antes de aprovar um projeto, ou de aceitar o resultado de um, faça oito perguntas:

1. O problema está escrito sem a solução dentro?
2. Quem perde se ele for definido de outro jeito?
3. Se já soubéssemos a causa, o que faríamos? Então já sabemos?
4. A linha de base veio de um período comum ou do pior mês?
5. O que aconteceu, no mesmo período, onde ninguém mexeu?
6. O que teria derrubado a causa escolhida?
7. Quem responde pelo número daqui a um ano, e pode parar o trabalho?
8. O que será feito com o tempo que sobrar, e quem ouviu essa resposta?

**Quando não usar.** Se a causa é conhecida e o conserto é barato, conserte e meça. Se o objetivo é criar algo que não existe, projete e teste. Se a decisão de cortar já foi tomada, não encomende um projeto de qualidade para justificá-la. As pessoas vão perceber, e a próxima vez que você pedir a verdade em uma folha, ela não virá.
