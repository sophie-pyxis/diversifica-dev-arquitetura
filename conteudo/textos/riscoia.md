# ideia
## Em crédito, a palavra risco costuma apontar para o lado errado
Quem trabalha em banco ouve "risco" e pensa em quem não paga. O risco é o cliente. Esta aula vira a mesa: aqui o risco é o **assistente**, e quem pode sair ferido é, muitas vezes, o cliente.

A virada não é detalhe de vocabulário. O instituto de padrões dos Estados Unidos, o NIST, publicou em 2023 um guia voluntário para gerir riscos de inteligência artificial, o AI RMF 1.0. Ele separa três grupos que podem sofrer dano: pessoas, organizações e sistemas maiores, como o financeiro [@nist1001, p. 5]. A mesma falha cai de modo diferente em cada um. Quando o assistente nega a dona Célia, que vende marmita e paga em dia, a cooperativa perde alguns juros. Ela perde a geladeira nova, ou recorre a quem cobra muito mais. Na planilha da cooperativa, os dois danos aparecem com o tamanho do primeiro.

| Dano possível | Quem sente primeiro | A cooperativa percebe sozinha? |
|---|---|---|
| Negar quem pagaria | A pessoa | Não. Quem foi embora não gera linha |
| Aprovar quem não consegue pagar | A pessoa, e depois a cooperativa | Sim, meses depois |
| Dar um motivo falso para a decisão | A pessoa, que tenta corrigir a coisa errada | Quase nunca |
| Tratar um grupo pior que outro | O grupo | Só se medir por grupo |
| Fazer alguém desistir de pedir | A pessoa e a vizinhança | Não |
| Expor renda, dívida ou endereço | A pessoa | Às vezes, pela imprensa |

Olhe a última coluna. Os danos que a organização percebe sozinha são os que doem nela. Os outros precisam de alguém procurando. **Mapear, medir e gerir é, antes de tudo, decidir procurar o que não vai aparecer.**

::: definicao Risco de um assistente de crédito, nesta aula
O conjunto de maneiras pelas quais o uso do assistente, com as pessoas e regras em volta, pode prejudicar alguém, junto com o que se sabe sobre a chance, o tamanho e **a distribuição** de cada dano. A distribuição entra na definição porque a mesma média pode esconder um grupo que carrega quase tudo.
:::

O risco de quem não paga continua existindo, e tem aula própria em [aula:bancocredito]. O contrato com quem fornece o assistente está em [aula:fornia]. Aqui o assunto é o dano, a medida e a resposta.

## "Assistente" pode ser três máquinas diferentes
A palavra é simpática e esconde o que está por trás. Antes de medir, pergunte qual destas foi comprada.

| Máquina | O que faz | Como costuma errar | O que pede de teste |
|---|---|---|---|
| Modelo de pontuação | Calcula uma chance a partir de campos fixos | Erra mais onde há menos dado | Conta por grupo, com muitos casos |
| Modelo de linguagem | Lê documentos e escreve um texto | Inventa com segurança, muda com a forma da pergunta | Os mesmos casos com uma palavra trocada, e o texto conferido contra os papéis |
| Agente | Usa os dois e executa passos sozinho | Soma os erros anteriores e age | Limite do que pode fazer, registro de cada passo, botão de parar |

A segunda linha tem nome técnico. O perfil do NIST para IA generativa, de 2024, chama de **confabulação** o conteúdo falso apresentado com confiança, e avisa que é resultado natural de como esses modelos são feitos: eles escrevem a continuação provável, e não a verdadeira [@nist6001, p. 6]. Em crédito, isso tem endereço certo. O assistente escreve "renda incompatível com o valor pedido", e o motivo soa tão bem que ninguém abre o extrato.

A diferença entre as máquinas já aparece nas regras. Em abril de 2026, os três supervisores bancários dos Estados Unidos trocaram a orientação sobre risco de modelos que valia desde 2011. O texto novo cobre modelos estatísticos e a IA que não gera conteúdo. Deixa a generativa e os agentes **fora do escopo**, por serem novos e mudarem rápido, e manda o banco usar os seus controles gerais nesses casos [@sr262, nota 3]. Quem compra um assistente que conversa não herda, portanto, quinze anos de receita pronta.

O caso desta aula usa um assistente que só sugere aprovar ou negar. Vale para as três máquinas, desde que o teste mude junto.

## A nota de crédito nasceu como remédio para o viés
Antes da pontuação, quem decidia era o gerente. Ele conhecia a família, o bairro, a igreja. Conhecia também os próprios preconceitos, embora raramente os chamasse assim. O relatório do regulador de Nova York sobre o cartão da Apple lembra que, até a lei americana dos anos 1970, o viés de raça e de sexo era parte esperada do ofício de avaliar crédito [@nydfs2021, p. 2]. A nota numérica chegou com uma promessa atraente: a mesma régua para todos.

A promessa se cumpriu em parte. Robert Bartlett e colegas estudaram hipotecas nos Estados Unidos e encontraram pessoas latinas e negras pagando juros maiores que os de outras com risco equivalente. Entre as empresas que decidem por tecnologia, a diferença foi parecida com a das demais em um tipo de contrato e menor em outro [@bartlett2021]. Lemos o resumo. A régua igual tirou parte do capricho e deixou o que já estava no preço.

O percurso importa para o assistente de hoje. Quem o vende costuma dizer que ele é mais justo que pessoas. Pode ser. É uma afirmação que se **mede**, contra as pessoas de verdade que ele substitui, e a seção "Veja acontecer" mostra como.

## As quatro funções, e o que cada uma deixa em cima da mesa
A primeira passada apresentou governar, mapear, medir e gerir. O guia detalha cada função em itens numerados. Estes seis fazem quase todo o serviço em um assistente de crédito.

| Item | O que pede, em palavras nossas | Na cooperativa |
|---|---|---|
| Governar 1.3 | Definir quanto cuidado cada uso merece, conforme a tolerância da casa | Nair decide que negar crédito merece o máximo |
| Mapear 1.1 | Entender finalidade, leis, usuários e efeitos bons e ruins, inclusive em comunidades | Joana traz a dona Célia para a conversa |
| Mapear 1.5 | Escrever a tolerância | 10% no geral, 5 pontos entre grupos |
| Medir 2.11 | Avaliar justiça e viés, e registrar o resultado | 5% e 18% |
| Gerir 2.4 | Ter como desligar, e dizer quem desliga | Duas semanas seguidas acima de 5 |
| Gerir 4.1 | Acompanhar depois da estreia, com recurso, revisão humana e resposta a incidente | Quem foi negado nas semanas ruins é analisado de novo |

As fontes são as tabelas do guia [@nist1001, p. 22, 26, 30, 32-33].

O que ele **não** faz também está escrito. O guia não prescreve a tolerância. Diz que ela depende do contexto, da lei e da organização, e admite que, onde não se consegue definir uma tolerância, pode haver usos em que o próprio guia ainda não se aplica bem [@nist1001, p. 7]. Os 5 pontos da cooperativa não saíram do NIST. Saíram de uma reunião, e é ali que devem ser defendidos. Como se escolhe um limite é assunto de [aula:apetite].

A leitura completa do guia, ao lado da norma ISO, está em [aula:iso42001], e o governo de muitos modelos ao mesmo tempo, em [aula:mlgov].

## O guia está mudando de nome e de foco
Em 9 de dezembro de 2026, o NIST pôs em consulta um rascunho da versão 2. Ele tem outro nome: *Super Intelligence Risk Management Framework*, ou SI RMF 2.0. A troca de "inteligência artificial" por "superinteligência" veio de uma ordem executiva americana de setembro de 2026, e o documento diz isso [@sirmf2, p. 3]. Não descreve um salto da máquina. Os comentários vão até 8 de fevereiro de 2027. Até a versão final sair, a referência é a 1.0.

Para crédito, a mudança que importa está em outro lugar. A versão 1.0 fala em justiça **com o viés danoso administrado**, trata de igualdade e equidade e lembra que a noção de justo varia entre culturas [@nist1001, p. 17]. O rascunho define o sistema justo como o que produz resultados consistentes, neutros e sem favoritismo ou discriminação **ilegal**, e manda avaliar justiça e exatidão para cumprir as políticas da casa e as normas aplicáveis [@sirmf2, p. 21 e 32]. As quatro funções continuam.

A diferença pesa em um caso como o da dona Célia. Ter renda que oscila não costuma ser uma característica protegida por lei. Por um critério estritamente legal, os 13 pontos podem não acusar nada. Pelo critério da 1.0, eles são exatamente o que se devia procurar. Esta leitura é da aula. A consequência prática cabe em uma frase: **não deixe o guia escolher por você quais grupos medir.**

# imagine
## O que a ponte acerta e o que ela esconde
A ponte acerta no principal: a média é um passageiro que não existe. Ninguém atravessa em 99%. Cada pessoa passa ou prende a roda. E o defeito não está na bicicleta. A grade foi desenhada por quem pensava em pneu largo, e ninguém ali queria mal a ciclistas.

Ela engana em três pontos.

**A roda presa se vê.** O ciclista cai, alguém ajuda, a prefeitura recebe uma foto. O crédito negado por engano não deixa marca. A pessoa vai embora, e a cooperativa nunca descobre que ela pagaria. É como se cada bicicleta que tentasse a ponte sumisse antes de alguém contar.

**A grade não aprende.** Um modelo treinado com os empréstimos do passado recebe, no ano seguinte, dados do que ele mesmo permitiu. Se quase não aprovou quem tem renda que oscila, quase não terá exemplos novos dessas pessoas. A grade ficaria mais larga a cada bicicleta que desistisse.

**O conserto não é só da grade.** Trocar o piso resolve a ponte. No crédito, o erro maior pode vir do **registro** de quem vende marmita, e não da conta que se faz com ele. A dona Célia recebe em dinheiro, paga fornecedor em dinheiro, e o papel conta metade da história. Nenhuma fórmula melhora um extrato que não existe.

Uma imagem que completa a ponte é a da **balança de feira**. Ela pode estar certa para dois quilos de batata e errar feio com 30 gramas de açafrão. O fiscal não pergunta se a balança "é boa". Testa com pesos conhecidos, em várias faixas, e volta sem avisar.

# preveja
## Tirar a pergunta parece justiça
Diante dos 13 pontos, quase toda sala propõe apagar o tipo de renda. A ideia tem apelo moral: se a máquina não sabe, não discrimina. Ela falha por dois motivos, e só o primeiro é famoso.

O primeiro é que outros campos contam a mesma história. O caso da empresa Earnest, na seção "Quebre de propósito", gira em torno de um dado que parecia técnico: a taxa média de calote da faculdade onde a pessoa estudou.

O segundo é menos conhecido e mais importante. Laura Blattner e Scott Nelson juntaram dados de crédito e de hipotecas nos Estados Unidos para saber por que as pontuações erram mais com grupos historicamente mal atendidos. A suspeita comum era o modelo: feito para a maioria, ajusta mal a minoria. O que encontraram foi outra coisa. O ruído vem sobretudo dos **dados**: históricos curtos, poucos contratos, um atraso antigo que pesa demais. Dar ao modelo mais liberdade, ou a informação do grupo, quase não resolve. Pelas contas deles, igualar a precisão das notas cortaria pela metade as diferenças de aprovação e o crédito mal distribuído [@blattner2021, p. 1-2].

Traduza para a cooperativa. O assistente erra mais com a dona Célia porque **sabe menos** sobre ela. Apagar o tipo de renda tira uma informação de quem já tem pouca. A saída vai no sentido oposto: juntar registros que descrevam melhor a vida dela, como o caderno de encomendas, a conta de luz paga, o histórico com a própria cooperativa. O estudo é sobre hipotecas americanas, e a versão lida é de 2021, ainda sem revista. A direção do argumento viaja. Os números, não.

Nem todos põem o peso no mesmo lugar. Andreas Fuster e colegas também usaram hipotecas americanas e compararam métodos tradicionais com aprendizado de máquina para prever o calote. Pessoas negras e hispânicas ganhavam menos com a troca, e a diferença de juros aumentava. Eles atribuem o efeito sobretudo à **flexibilidade** do modelo, que descobre relações mais finas, e não à recuperação às escondidas da informação de raça [@fuster2021]. Lemos o resumo. As perguntas são diferentes: Blattner e Nelson perguntam por que a nota erra mais com alguns; Fuster e colegas, quem ganha quando a nota melhora. Para Téo sobram duas tarefas, e não uma: enriquecer o dado *e* medir por grupo a cada troca de modelo, inclusive quando o novo acerta mais na média.

## Quem revisa acredita que está revisando
Pergunte a alguém que confere 90 sugestões por hora se aceitaria uma errada. A resposta será não, e será sincera.

Raja Parasuraman e Dietrich Manzey reviram os estudos sobre pessoas que trabalham com automação. A complacência aparece quando há várias tarefas disputando a atenção. O viés de automação leva a dois erros, deixar passar e agir errado porque a máquina mandou. Os dois atingem novatos e especialistas, e, no caso do viés, **treino e instrução não o evitam** [@parasuraman2010]. Lemos o resumo.

Há um efeito vizinho, vindo de outro ofício. Jeremy Wolfe, Todd Horowitz e Naomi Kenner estudaram gente que procura objetos em imagens, como quem busca uma faca em malas no aeroporto. Quando o alvo é raro, a taxa de acerto cai de modo inquietante [@wolfe2005]. Também aqui o que se leu foi o resumo. Uma boa sugestão errada é, por natureza, um alvo raro: quanto melhor o assistente, mais raro o erro, e **maior a chance de ele passar**.

Isso cria uma armadilha para o teste dos vinte erros plantados. Se a equipe esconde 20 erros entre 60 sugestões, um terço da pilha está errado, e a pessoa entra em alerta. No dia a dia, talvez 7 em cada 100 estejam. O teste mede um revisor que não existe na segunda-feira. Plante poucos, sem avisar, ao longo de semanas.

## A suspeita também é uma previsão, e também erra
Em novembro de 2019, um empresário escreveu em uma rede social que o cartão da Apple lhe dera um limite vinte vezes maior que o da esposa, com quem declarava renda em conjunto. A história correu o mundo como prova de algoritmo machista. O banco reviu o caso e igualou os limites em poucos dias. O regulador de Nova York investigou. Analisou quase 400 mil pedidos do estado e não encontrou discriminação ilegal, nem intencional, nem por efeito. Encontrou outra coisa: atendimento ruim e falta de transparência. O banco conseguiu explicar ao regulador as decisões de todos os que reclamaram, e não tinha explicado aos clientes [@nydfs2021, p. 2, 4, 6-7].

As duas intuições falham do mesmo jeito. "A média está boa, então está justo" e "este caso é absurdo, então o sistema discrimina" pulam a mesma etapa, a conta por grupo. O relatório, por sua vez, testou o que a **lei** proíbe. Ele não diz que as decisões eram boas, nem que a regra de avaliar cada pessoa sem olhar a renda do casal seja a melhor.

# rodar
## Quinhentas pessoas bastam para esta decisão, e não para todas
Téo mostrou 5%, 18% e 7,6%. Esses números vieram de uma amostra. Outra amostra, com outras 500 pessoas, daria valores um pouco diferentes. Quanto? A tabela traz a faixa de 95% de confiança, pelo método de Wilson, que se comporta bem com contagens pequenas.

| Medida | Contagem | Valor | Faixa de 95% |
|---|---|---|---|
| Erro, salário fixo | 20 em 400 | 5,0% | 3,3% a 7,6% |
| Erro, renda que oscila | 18 em 100 | 18,0% | 11,7% a 26,7% |
| Diferença entre os grupos | | 13 pontos | 6,2 a 21,8 pontos |
| Erro geral | 38 em 500 | 7,6% | 5,6% a 10,3% |

Leia duas linhas com calma. Na diferença, até a ponta mais favorável, 6,2, passa do limite de 5. **A decisão de Nair resiste ao acaso da amostra.** Ela não precisa de um teste maior para dizer não.

No erro geral, a faixa vai até 10,3%. O número que abriu a reunião, "abaixo de 10%", não estava provado nem para a média. Ninguém percebeu, porque todos olharam para ele como se fosse exato.

```svg alt="Quatro faixas: salário fixo 3,3 a 7,6; renda que oscila 11,7 a 26,7; diferença 6,2 a 21,8, toda acima do limite de 5; erro geral 5,6 a 10,3, que cruza o limite de 10" legenda="O ponto é o valor medido, e a barra, o que o acaso da amostra permite. A diferença passa do limite inteira. O erro geral cruza o limite dele."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><path d="M24 20V262" stroke="#223040" stroke-width="1.5"/><text x="24.0" y="282" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><path d="M150 20V262" stroke="#223040" stroke-width="1.5"/><text x="150.0" y="282" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><path d="M276 20V262" stroke="#223040" stroke-width="1.5"/><text x="276.0" y="282" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><path d="M377 20V262" stroke="#223040" stroke-width="1.5"/><text x="376.8" y="282" font-size="15" text-anchor="middle" fill="#a9b7c6">28</text><text x="28.0" y="42" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">salário fixo</text><path d="M66 56H120" stroke="#34d399" stroke-width="7" stroke-linecap="round" opacity=".55"/><circle cx="87" cy="56" r="8" fill="#34d399"/><text x="28.0" y="102" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">renda que oscila</text><path d="M171 116H360" stroke="#fb8b8b" stroke-width="7" stroke-linecap="round" opacity=".55"/><circle cx="251" cy="116" r="8" fill="#fb8b8b"/><text x="28.0" y="162" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">diferença, em pontos</text><path d="M102 176H299" stroke="#c084fc" stroke-width="7" stroke-linecap="round" opacity=".55"/><circle cx="188" cy="176" r="8" fill="#c084fc"/><path d="M87 171V190" stroke="#facc15" stroke-width="4"/><text x="81.0" y="203" font-size="15" text-anchor="middle" fill="#facc15">limite 5</text><text x="28.0" y="222" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">erro geral</text><path d="M95 236H154" stroke="#6aaeff" stroke-width="7" stroke-linecap="round" opacity=".55"/><circle cx="120" cy="236" r="8" fill="#6aaeff"/><path d="M150 231V250" stroke="#facc15" stroke-width="4"/><text x="158.0" y="263" font-size="15" text-anchor="middle" fill="#facc15">limite 10</text><text x="200" y="306" font-size="15" text-anchor="middle" fill="#a9b7c6">% ou pontos; a barra é a faixa de 95%</text></svg>
```

Repare no tamanho dos grupos. O maior tem quatro vezes mais gente, e a faixa dele é bem mais curta. É uma lei cruel das medidas por grupo: **o grupo que mais precisa ser medido é o que se mede pior**, porque costuma ser o menor. A saída é buscar mais gente dele de propósito. Em vez de 500 clientes ao acaso, chame 250 de cada lado.

E se houver um grupo menor ainda, como mulheres com renda que oscila e menos de um ano de cadastro? Com 12 pessoas, nenhuma conta separa sorte de defeito. Aí a medida é outra: ler os 12 casos, um por um, com quem atende no balcão.

## O mesmo assistente passa em um estado e reprova em outro
No teste de Téo, uma em cada cinco pessoas tem renda que oscila. De onde saiu essa proporção? Da lista de clientes antigos, que é o retrato de quem a cooperativa aceitou. Chame de $w$ a parte desse grupo entre quem pede crédito. O erro geral é $5(1-w) + 18w = 5 + 13w$, em pontos percentuais. Ele chega ao limite de 10% quando $w \approx 38\%$.

Compare com o país. No terceiro trimestre de 2026, 37,5% das pessoas ocupadas no Brasil estavam na informalidade. Em Santa Catarina eram 25,7%, e no Pará, 58% [@pnad2026]. Informalidade e renda que oscila não são a mesma coisa, e quem trabalha não é igual a quem pede crédito. Use os números como ordem de grandeza.

| Parte do grupo com renda que oscila | Erro geral | Limite de 10% |
|---|---|---|
| 20%, no teste | 7,6% | cumpre |
| 25,7%, como a informalidade em Santa Catarina | 8,3% | cumpre |
| 37,5%, como a do Brasil | 9,9% | cumpre por um fio |
| 58%, como a do Pará | 12,5% | não cumpre |

O assistente não mudou uma vírgula. Mudou a cidade. **O erro geral mede o assistente e a composição de quem foi testado, juntos.** Por isso ele não viaja de uma agência para outra, e o erro por grupo viaja melhor. Antes de aceitar o número do fornecedor, pergunte com quem ele foi medido.

## Comparado com quem decide hoje
Falta uma coluna na apresentação de Téo. Os 18% são muito? Depende de quanto erra a análise atual. O NIST lista essa comparação entre as dificuldades do ofício: um sistema que substitui ou ajuda pessoas pede uma linha de base humana, e ela é difícil de montar, porque pessoas e máquinas fazem a tarefa de modos diferentes [@nist1001, p. 6].

Dá para montar uma simples. Pegue os mesmos 500 casos, apague a decisão antiga e entregue 100 deles a três analistas, sem dizer que todos pagaram. Conte quantos cada um nega, por tipo de renda. Três resultados são possíveis, e cada um muda a reunião.

- **As pessoas erram menos.** O assistente piora o que existe. Fim da conversa sobre negativas.
- **Todos erram parecido, com a mesma diferença entre grupos.** O defeito é da regra da casa ou dos dados, e o assistente o copiou. Barrar a máquina e deixar as pessoas como estão não protege a dona Célia.
- **As pessoas erram mais.** Barrar o assistente também tem vítimas. O limite de 5 pontos continua valendo, e agora vale para os dois.

O segundo resultado é o mais incômodo e merece ser procurado. Um teste de assistente que nunca acusa a própria casa foi feito para comprar ou para recusar, e não para saber.

Cuidado com a amostra: ela só tem gente que as regras antigas aceitaram. Os analistas de hoje herdaram o olhar daquelas regras, e isso os favorece.

## Quanto vale cada erro, e para quem
Até aqui, todo erro contou um. Falta o peso. O ponto de corte de um assistente de crédito, a chance de calote acima da qual ele sugere negar, sai de uma conta de duas linhas, e ela mostra onde a dona Célia some.

Suponha que a cooperativa ganhe $g$ se a pessoa pagar e perca $l$ se não pagar. Com chance de calote $p$, aprovar vale a pena para ela quando $(1-p)\,g > p\,l$, ou seja, quando $p < \dfrac{g}{g+l}$. Agora ponha a pessoa na conta. Ela ganha $G$ se receber o crédito e conseguir pagar, já descontados os juros, e perde $D$ se receber e não conseguir. O corte das duas partes juntas é $\dfrac{g+G}{g+G+l+D}$.

::: teorema Quando olhar a pessoa afrouxa o corte
Com $g$, $l$, $G$ e $D$ positivos, o corte conjunto fica acima do corte da cooperativa se, e somente se, $\dfrac{G}{D} > \dfrac{g}{l}$.
:::

::: demonstracao
Os denominadores são positivos, então $\frac{g+G}{g+G+l+D} > \frac{g}{g+l}$ equivale a $(g+G)(g+l) > g(g+G+l+D)$. Abra os dois lados e cancele $g^2$, $gl$ e $gG$. Sobra $Gl > gD$. Divida por $Dl$.
:::

Com números inventados, em um empréstimo de três mil reais: $g = 300$ e $l = 2.700$. O corte da cooperativa é 10%.

| Situação da pessoa | $G$ | $D$ | Corte conjunto |
|---|---|---|---|
| Geladeira para trabalhar, sem outras dívidas | 900 | 1.800 | 21% |
| Já deve em três lugares e pode perder a barraca | 900 | 9.000 | 9% |

O mesmo olhar para a pessoa manda aprovar **mais** no primeiro caso e **menos** no segundo. Por isso "pensar no cliente" não é sinônimo de dizer sim. O modelo supõe que se possa pôr reais em uma vida, o que é grosseiro, e que $p$ seja igualmente bem medido para todos, o que a seção "Preveja" desmentiu. Ele serve para uma pergunta ao fornecedor: *que valor de $D$ está dentro do seu ponto de corte?* Se a resposta for "nenhum", o corte foi calculado só com as perdas da casa. O modelo e os números são da aula.

## Dezessete em vinte não prova 80%
Na primeira passada, a revisão humana foi aprovada quando a pessoa achou 17 dos 20 erros plantados, com mínimo combinado de 80%. O raciocínio está certo na forma, e a amostra é pequena demais para o que promete.

Dezessete em 20 são 85%, com faixa de 64% a 95%. Uma pessoa que, na verdade, acha só 70% dos erros conseguiria 16 ou mais em 20 com chance de 24%. Uma em cada quatro revisões fracas passaria.

| Erros plantados | Achados (perto de 85%) | Ponta de baixo da faixa |
|---|---|---|
| 20 | 17 | 64% |
| 50 | 42 | 72% |
| 100 | 85 | 77% |
| 200 | 170 | 79% |
| 300 | 255 | 81% |

Para *afirmar* que a revisão acha pelo menos 80%, seriam de 250 a 300 erros plantados. Ninguém fará isso de uma vez. Junte: dez por semana, em seis meses, dão 260. O primeiro teste de 20 serve para **reprovar** quem está muito mal, e o 3 em 20 da versão com pressa reprova com folga: a faixa vai de 5% a 36%. Use-o assim, como peneira, e escreva no plano que a prova vem com o tempo.

## A regra de desligar também erra, e dá para saber quanto
A casa combinou: duas semanas seguidas com mais de 5 pontos, desliga. A regra parece prudente. O que ela faz com o acaso?

Suponha que, a cada semana, a cooperativa consiga conferir 200 bons pagadores, 160 com salário fixo e 40 com renda que oscila. O erro do primeiro grupo é de 5%. Varie a diferença verdadeira e pergunte: qual é a chance de a semana acusar, e qual a de o assistente ser desligado em 12 semanas? O programa faz a conta exata, sem sorteio.

```python rodar
from math import comb, floor


def chance(k, n, p):
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def acima(fixos, oscila, erro, dif, limite=0.05):
    total = 0.0
    for a in range(fixos + 1):
        pa = chance(a, fixos, erro)
        if pa < 1e-9:
            continue
        teto = floor((a / fixos + limite) * oscila + 1e-9)
        dentro = sum(chance(b, oscila, erro + dif) for b in range(min(teto, oscila) + 1))
        total += pa * (1 - dentro)
    return total


def desliga(q, semanas=12):
    zero, uma = 1.0, 0.0
    for _ in range(semanas):
        zero, uma = (zero + uma) * (1 - q), zero * q
    return 1 - zero - uma


print("pessoas/semana  dif. real  acusa  desliga em 12")
for fixos, oscila in ((160, 40), (400, 100)):
    for dif in (0.0, 0.03, 0.08, 0.13):
        q = acima(fixos, oscila, 0.05, dif)
        print(f"{fixos:6} e {oscila:3}  {dif:9.0%}  {q:5.0%}  {desliga(q):13.0%}")
```

Comece pela segunda linha. O assistente tem diferença real de 3 pontos, **dentro** do limite. Mesmo assim, a regra o desliga em 12 semanas com chance de 56%. Com 40 pessoas no grupo menor, uma ou duas a mais já mudam a semana.

Agora a terceira. Com 8 pontos reais, a regra desliga quase sempre. Ela protege bem e incomoda bastante. Conferir mais gente por semana melhora as duas pontas, e a sexta linha mostra o ganho: a parada falsa cai de 56% para 39%.

A cooperativa pode achar o preço justo. Parar um assistente bom por uns dias custa horas de análise. Deixar ligado um ruim custa a geladeira de alguém. O que ela não pode é **ser surpreendida**: se a primeira parada falsa chegar sem aviso, alguém vai propor afrouxar a regra na mesma tarde. Escreva no plano: "com 200 pessoas por semana e uma diferença real de 3 pontos, esperamos parar sem motivo a cada três ou quatro meses, e aceitamos".

::: limite O que esta conta supõe
Que as semanas são independentes, que se sabe quem é bom pagador e que o erro não muda no período. A segunda suposição é a mais frágil. De quem foi negado, a cooperativa não sabe se pagaria. A seção "Quebre de propósito" trata disso.
:::

## Doze meses na vida do assistente
O que acontece se o assistente for ligado do jeito que Téo queria? O roteiro abaixo é uma dedução da aula, com pessoas inventadas.

**Mês 1.** A dona Célia é negada. Recebe a frase "renda insuficiente", que não é o motivo.

**Mês 2.** Ela conta para três colegas da feira. Duas nem pedem.

**Mês 5.** O relatório mostra menos pedidos de quem tem renda que oscila e erro geral de 7%. Alguém comenta que "o público está mudando".

**Mês 8.** O assistente é treinado de novo com os empréstimos recentes. Os exemplos de renda que oscila caíram pela metade, e são só os aprovados, os mais parecidos com quem tem salário fixo.

**Mês 12.** A diferença medida entre os *aprovados* é pequena. O painel fica verde.

Nenhum número do painel mentiu. Cada um olhou só para quem ficou. Os três sinais que teriam avisado custam pouco: quantos pedem, por grupo; quantos desistem no meio; quantos negados voltam para reclamar.

# linhas
## Três ideias de justiça, e uma conta que as separa
A cooperativa comparou o erro entre quem paga. É uma das medidas possíveis. A literatura agrupa dezenas delas em três famílias, e um grupo de pesquisadores da Unicamp e de outras instituições as organizou para o crédito [@valdrighi2024, p. 6-7]. Em palavras do balcão:

- **Mesma taxa de aprovação.** De cada cem pessoas de cada grupo, o mesmo tanto é aprovado, pague ou não.
- **Mesmo erro.** Entre quem pagaria, a mesma parte é negada em cada grupo. Entre quem não pagaria, a mesma parte é aprovada. Foi a que a cooperativa usou, pela metade.
- **Mesmo significado.** Uma sugestão de "negar" quer dizer a mesma coisa em qualquer grupo: a mesma parte dos negados daria calote.

As três parecem exigências mínimas. Em geral, não cabem juntas.

Chame de $p$ a parte do grupo que daria calote. Chame de $v$ o acerto do "negar": dos negados, quantos dariam calote. Chame de $m$ a parte dos futuros calotes que o assistente deixa passar. E de $e$ o erro que machuca a dona Célia: dos bons pagadores, quantos são negados.

::: teorema A relação que prende os quatro números
Em qualquer grupo com $0 < p < 1$ e $v > 0$, vale $e = \dfrac{p}{1-p} \cdot \dfrac{1-v}{v} \cdot (1-m)$. A identidade é de Chouldechova [@chouldechova2017, p. 3].
:::

::: demonstracao
Considere um grupo de tamanho 1. Há $p$ futuros calotes, e o assistente nega a parte $1-m$ deles: são $p(1-m)$ negados com razão. Entre todos os negados, os com razão são a fração $v$. Logo o total de negados é $p(1-m)/v$, e os negados por engano são $\frac{p(1-m)}{v} - p(1-m) = p(1-m)\frac{1-v}{v}$. Os bons pagadores são $1-p$. Divida os negados por engano pelos bons pagadores, e a fórmula aparece.
:::

Agora o golpe. Suponha que dois grupos tenham taxas de calote diferentes, e que o "negar" signifique a mesma coisa nos dois: $v$ igual. Se $m$ também for igual, $e$ **tem** de ser diferente, porque $p/(1-p)$ é. Não há ajuste que evite.

Com números inventados: calote de 5% no salário fixo e de 15% na renda que oscila, $v = 50\%$ e $m = 40\%$ nos dois. O erro contra bons pagadores fica em 3,2% no primeiro e 10,6% no segundo. O assistente é "igualmente certeiro" para os dois e, ao mesmo tempo, nega três vezes mais bons pagadores de um lado.

```svg alt="Dois painéis com o mesmo acerto do negar: no salário fixo, calote de 5% e 3,2% de bons pagadores negados; na renda que oscila, 15% e 10,6%" legenda="As barras cinza são diferentes, então as coloridas têm de ser. Nenhum fornecedor muda isso: é aritmética."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">O “negar” acerta 50% nos dois grupos</text><rect x="20" y="46" width="170" height="196" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="105" y="72" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">salário fixo</text><text x="34" y="104" font-size="15" text-anchor="start" fill="#e6edf3">calote: 5%</text><rect x="34" y="112" width="45" height="14" rx="3" fill="#94a3b8"/><text x="34" y="160" font-size="15" text-anchor="start" fill="#e6edf3">bom pagador negado</text><rect x="34" y="170" width="29" height="22" rx="3" fill="#34d399"/><text x="34" y="222" font-size="20" text-anchor="start" fill="#34d399" font-weight="700">3,2%</text><rect x="210" y="46" width="170" height="196" rx="12" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="295" y="72" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">renda que oscila</text><text x="224" y="104" font-size="15" text-anchor="start" fill="#e6edf3">calote: 15%</text><rect x="224" y="112" width="135" height="14" rx="3" fill="#94a3b8"/><text x="224" y="160" font-size="15" text-anchor="start" fill="#e6edf3">bom pagador negado</text><rect x="224" y="170" width="95" height="22" rx="3" fill="#fb8b8b"/><text x="224" y="222" font-size="20" text-anchor="start" fill="#fb8b8b" font-weight="700">10,6%</text><text x="200" y="272" font-size="15" text-anchor="middle" fill="#a9b7c6">mesmo significado, erros diferentes</text></svg>
```

Jon Kleinberg, Sendhil Mullainathan e Manish Raghavan provaram uma versão mais geral, para notas e não só para sim ou não. Três condições naturais de justiça só convivem em dois casos: previsão perfeita ou taxas iguais nos grupos. E isso vale **qualquer que seja o método** que calcula a nota [@kleinberg2016, p. 5]. Nem mais dados, nem modelo maior, nem fornecedor melhor.

Duas confusões aparecem aqui.

A primeira: "se é impossível, tanto faz". Não. O teorema proíbe ter tudo ao mesmo tempo. Ele não diz que 13 pontos são inevitáveis. No caso da cooperativa, parte da diferença vem de saber menos sobre um grupo, e essa parte se reduz. Há mais. Amanda Coston e colegas partem de um fato conhecido de quem treina modelos: vários deles acertam quase o mesmo no total e divergem bastante caso a caso, e grupo a grupo. Eles constroem um método para procurar, **dentro do conjunto de modelos igualmente bons**, o de menor diferença [@coston2021, p. 1-2]. O fornecedor que diz "este é o modelo" escolheu um entre muitos. Peça para ver os outros.

A segunda: "então a culpa é da taxa de calote do grupo". A taxa medida também tem história. Quem só consegue crédito caro atrasa mais. O próprio dano aparece, no ano seguinte, como prova de que o risco era alto.

## Como escolher a medida: pergunte quem carrega o erro
Se não dá para ter as três, alguém escolhe. A escolha é política da casa, e fica melhor quando é dita em voz alta.

| Se o pior dano é... | Olhe primeiro para... | Porque |
|---|---|---|
| Bom pagador ficar de fora | O erro entre quem pagaria | É a pessoa que fez tudo certo |
| Pessoa se afundar em dívida | O calote entre os aprovados, por grupo | Aprovar mais não é sempre um favor |
| Um bairro inteiro sumir da carteira | A taxa de aprovação e a de **pedido** | O dano está em quem nem tenta |
| A analista confiar errado na sugestão | O significado do "negar", por grupo | Ela lê a mesma palavra com pesos diferentes |

A cooperativa escolheu a primeira linha, e tem companhia na pesquisa. Nikita Kozodoi, Johannes Jacob e Stefan Lessmann compararam os critérios em sete bases de dados de crédito e defendem o do erro igual entre grupos, porque ele reconhece que negar um bom pagador e aprovar um mau custam coisas diferentes [@kozodoi2022, p. 6-7 e 17]. Eles também puseram preço: reduzir a diferença de erros para menos de 0,2, na escala deles, custou em média 4,9% do lucro. Zerá-la custou mais de 35% [@kozodoi2022, p. 16]. Lemos a versão aberta. O grupo protegido ali é a idade, abaixo de 25 anos, e "menos de 0,2" é uma régua bem mais larga que os 5 pontos de Nair. O formato da curva é o que se aproveita: **o começo do conserto costuma ser barato, e o final, caro**. Quem diz "custa muito ser justo" pode estar olhando só para o último pedaço.

A escolha da cooperativa ainda está pela metade. Um assistente que aprova todo mundo tem erro zero contra bons pagadores e enche a cidade de dívida. Por isso o limite de 5 pontos precisa de um companheiro: o calote dos aprovados, também por grupo.

Quem se contenta em comparar grupos esquece as pessoas dentro deles. Quem defende que só o indivíduo importa precisa dizer quem é "parecido" com quem, e ali o grupo volta pela janela. A pesquisa trata as duas visões como famílias distintas, e há um meio-termo que olha cruzamentos, como mulheres de um bairro com renda que oscila [@valdrighi2024, p. 6-7]. Na prática, comece pelos grupos que alguém do balcão consegue nomear.

## O que a lei brasileira dá à dona Célia
A primeira passada citou o artigo 20 da LGPD. Há mais, e parte é mais forte. A leitura é de 28 de dezembro de 2026.

| Fonte | O que garante | Limite |
|---|---|---|
| LGPD, art. 20, *caput* | Pedir revisão de decisão tomada **unicamente** por tratamento automatizado, inclusive de crédito | Não diz que a revisão será humana |
| LGPD, art. 20, § 1º | Informação clara sobre critérios e procedimentos, se pedir | Respeitados os segredos comercial e industrial |
| LGPD, art. 20, § 2º | Se a empresa alegar segredo, a autoridade pode auditar para verificar discriminação | "Pode" não é "deve" |
| Lei do Cadastro Positivo, art. 5º, IV e VI | Conhecer os principais elementos e critérios da análise, e pedir a quem consultou a revisão de decisão só automatizada | Vale para os bancos de dados que a lei regula, e resguarda o segredo empresarial |
| Lei do Cadastro Positivo, art. 7º-A | A nota não pode usar origem social e étnica, saúde, informação genética, **sexo** e convicções | Fala da nota desses bancos de dados |
| Súmula 550 do STJ | O escore é lícito sem consentimento, e a pessoa pode pedir esclarecimento sobre as informações e as fontes | É anterior à LGPD |

As fontes são os textos atualizados das leis e a súmula [@lgpd, art. 20; @lei12414, arts. 5º e 7º-A; @sumula550].

A ausência da palavra "humana" tem história. O texto aprovado em 2018 falava em revisão por pessoa natural. Uma medida provisória tirou a expressão. O Congresso tentou trazê-la de volta em 2019, e o trecho foi vetado. A justificativa citou os novos modelos de negócio, a **análise de risco de crédito** e o acesso ao crédito [@veto2019; @lemos2020, p. 45-46]. O caso da nossa aula foi, literalmente, o motivo.

A palavra "unicamente" é a outra porta. Se uma pessoa clica em "confirmar" 90 vezes por hora, a decisão ainda é só da máquina? A autoridade brasileira de proteção de dados ouviu a sociedade e publicou um resumo das respostas em 2025. Uma leitura registrada ali é que a participação humana precisa ser **significativa**, e não servir para referendar o resultado. Outras contribuições discordam sobre quase tudo, inclusive a revisão humana [@anpd2025, p. 38 e 41-44]. O documento relata opiniões e não cria regra. A agenda da autoridade prevê parâmetros para interpretar o artigo 20 e, na leitura de 28 de dezembro de 2026, a etapa ainda estava em andamento [@anpdagenda]. Não encontramos norma final publicada.

Na Europa, o Tribunal de Justiça já decidiu um caso vizinho. Em dezembro de 2023, tratou a **própria nota de crédito** como decisão automatizada, em princípio proibida, quando o banco lhe dá papel determinante [@tjue2023, p. 1]. A empresa que calcula a nota não escapa dizendo que quem decide é o banco. Vale como argumento de estudo. Não vincula um juiz brasileiro.

## Explicar a recusa sem inventar o motivo
O artigo 20 fala em informações claras e adequadas sobre critérios e procedimentos. Um modelo de linguagem escreve frases claras o dia inteiro. A pergunta é se são **verdadeiras**.

Há três coisas diferentes que costumam receber o nome de explicação.

1. **O que pesou de verdade** na conta. Em um modelo de pontuação simples, dá para listar. Em um modelo de linguagem, ninguém tem essa lista.
2. **O que o assistente diz que pesou.** É mais um texto gerado, com as mesmas chances de ser inventado que qualquer outro.
3. **O que a pessoa poderia mudar.** "Com três meses de comprovante de vendas, a resposta seria outra." É a mais útil para a dona Célia, e se confere: refaça o pedido com a mudança e veja se a sugestão muda.

A terceira forma transforma a explicação em teste. Se a carta diz que o motivo foi a renda, aumente a renda no pedido e rode de novo. Se a sugestão continuar "negar", o motivo da carta é falso. Trinta cartas por mês, conferidas desse jeito, valem mais que um relatório sobre transparência.

A pesquisa brasileira já encontrou o problema antes dos modelos de linguagem. Carolina Lemos estudou, em dissertação de 2020, o caminho de uma pessoa que quer entender a própria nota em um grande birô de crédito. O principal obstáculo foi a falta de transparência sobre os critérios, e ela propôs que a autoridade de dados fixasse práticas mínimas [@lemos2020]. É um estudo jurídico, com documentos públicos de uma empresa, feito no primeiro ano da LGPD. Um ano antes, Marcela Mattiuzzo, na Universidade de São Paulo, havia usado o escore de crédito como um dos dois casos para perguntar se a lei comum brasileira, e o direito constitucional à igualdade, já alcançam a discriminação por algoritmo entre particulares [@mattiuzzo2019]. Lemos o resumo. Quem defende a dona Célia não precisa esperar uma lei com "inteligência artificial" no nome para fazer a pergunta.

## Medir o grupo pede o dado que a lei protege
Existe um nó no meio disso. Para saber se o assistente trata pior as mulheres, é preciso saber quem é mulher. Só que a nota não pode usar sexo, e raça é dado sensível na LGPD. Muita casa resolve não coletando nada. Fica em paz com a lei e cega para o dano.

O nó afrouxa quando se separam dois usos. **Usar** um dado para decidir é uma coisa. **Guardar** o dado longe de quem decide, para conferir a decisão depois, é outra. A separação precisa ser de verdade: outra tabela, outro acesso, prazo de descarte, relatório só com totais. Se há base legal para isso no seu caso, quem responde é o encarregado de dados e o jurídico.

Há saídas mais leves. A cooperativa mediu por **tipo de renda**, que já tinha e que não é sensível. Pode medir também por canal, por tempo de cadastro, por tamanho do pedido. E pode perguntar em uma pesquisa separada, voluntária e anônima. O pior desenho é o do silêncio: um relatório que diz "não avaliamos por falta de dados" e que ninguém relê.

## A regra está em movimento em três lugares
| Lugar | Situação lida em 28 de dezembro de 2026 | O que muda para este caso |
|---|---|---|
| Brasil | O PL 2338/2023, já aprovado no Senado, aguarda votação no plenário da Câmara. A urgência foi aprovada em 16 de dezembro; em 21 de dezembro a matéria não foi apreciada [@pl2338]. O detalhe do crédito vem logo abaixo | Não há lei geral de IA em vigor. Valem LGPD, defesa do consumidor, Cadastro Positivo e regras do Banco Central |
| União Europeia | As regras para sistemas de alto risco do anexo III, que inclui avaliar o crédito de pessoas [@ueanexo3], foram adiadas para 2 de dezembro de 2027 pelo Regulamento 2026/1744, publicado em 24 de julho [@ue20261744] | Quem oferece crédito lá ganhou tempo, e não dispensa: as exigências continuam as mesmas |
| Estados Unidos | Desde 21 de julho de 2026, a regra federal de crédito diz que a lei não autoriza responsabilizar pelo **efeito** desigual [@regb2026] | Medir o efeito deixou de ser cobrança federal. Estados seguem com leis próprias |

A terceira linha merece um minuto. Até este ano, um credor americano podia ser questionado por uma regra neutra no papel que, na prática, excluísse mais um grupo. A agência responsável retirou essa leitura do regulamento. A medida da cooperativa, comparar erros entre grupos, não mudou de valor por causa disso. **Uma regra que deixa de exigir a conta não transforma o dano em outra coisa.**

## O projeto brasileiro, lido por dentro: o crédito não está na lista
Muita apresentação sobre o projeto diz que avaliar crédito será "alto risco" no Brasil. Fomos ao texto, em 28 de dezembro de 2026, e a lista não diz isso.

Na versão que o Senado enviou, o artigo 14 traz doze usos de alto risco: escola, emprego, serviços essenciais, justiça, saúde, polícia, fronteira e outros. **Crédito não aparece** [@pl2338senado, art. 14]. O parecer preliminar apresentado na Câmara em 16 de dezembro, em sua segunda versão, reescreve a lista no artigo 6º e chega a dezesseis usos. Crédito também não aparece. O item mais próximo fala de acesso a serviços essenciais, e o parecer amarra "essenciais" a uma lei de 1989, sem citar empréstimo [@pl2338parecer, art. 6º]. O próprio relatório registra que uma das pessoas ouvidas pediu a inclusão da avaliação de crédito [@pl2338parecer, p. 28].

A diferença com a Europa é frontal. Lá, avaliar a capacidade de crédito de uma pessoa está escrito na lista, com exceção da detecção de fraude [@ueanexo3].

O que muda para a cooperativa, se o parecer virasse lei como está? Dona Célia teria os direitos que valem para qualquer sistema, entre eles o de não sofrer discriminação ilícita ou abusiva [@pl2338parecer, art. 8º]. Já a explicação da decisão, a contestação e a revisão humana, conforme o caso, são direitos que o parecer reserva aos sistemas de alto risco [@pl2338parecer, p. 2]. Existe uma porta: os órgãos de cada setor poderiam criar novos casos de alto risco [@pl2338parecer, art. 6º, § 3º]. No crédito, a decisão cairia no colo do regulador financeiro. Essa última frase é inferência da aula.

É um texto preliminar, e pode mudar na véspera da votação. O método serve para qualquer lei nova: **antes de repetir que ela cobre o seu caso, procure o seu caso na lista**. E o contrário também vale. Se ficar fora, o dano à dona Célia continua do mesmo tamanho.

O quadro envelhece rápido. Antes de usar qualquer linha, abra a fonte e confira a data. Esta aula não é orientação jurídica.

# quebre
## Earnest: o dado parecia técnico, e a exceção não tinha regra
Em julho de 2025, a procuradoria-geral de Massachusetts anunciou um acordo de 2,5 milhões de dólares com a Earnest, empresa que empresta para estudantes. É um dos casos públicos mais próximos do nosso, e traz quatro falhas em um só pacote [@earnest2025].

A primeira é um **substituto escondido**. Segundo o [comunicado da procuradoria](https://www.mass.gov/news/ag-campbell-announces-25-million-settlement-with-student-loan-lender-for-unlawful-practices-through-ai-use-other-consumer-protection-violations), o modelo usava a taxa média de calote da faculdade da pessoa. O número é verdadeiro e tem relação com pagar ou não. Ele também pode acompanhar a composição racial e a renda de cada faculdade, e essa ligação é leitura nossa. Na acusação, pessoas negras e hispânicas eram mais penalizadas em aprovação e em preço.

A segunda é a **falta de teste**. A empresa, diz o comunicado, não verificou se o modelo tinha efeito desigual, e o havia treinado com decisões humanas arbitrárias do passado. Um modelo que aprende com escolhas mal feitas não as corrige. Dá a elas velocidade.

A terceira é uma **regra seca antes do modelo**: pedidos eram negados de forma automática conforme a situação migratória da pessoa. Um teste que só olhasse para a pontuação nunca a veria, porque esses pedidos não chegavam a ser pontuados. Meça o caminho inteiro, do formulário à carta.

A quarta é a porta lateral. Quem analisava fazia avaliações sem padrão, e as cartas de recusa traziam motivos inexatos. Quem lê "renda insuficiente" e corrige a renda volta para ouvir outro não.

O acordo obriga a empresa a manter governança escrita, com inventário de modelos, avaliação de risco, testes e equipe de supervisão, e a abandonar aquele dado e a regra migratória [@earnest2025], conforme o mesmo comunicado. Um acordo encerra a disputa sem julgamento: são **alegações** resolvidas, e não fatos provados em juízo. Ainda assim, a lista do que a empresa passou a dever serve de roteiro para quem ainda não foi cobrado.

## Upstart: todos queriam medir, e pararam no "quanto pior é aceitável"
O caso da Earnest termina em acordo. Este termina em impasse, e ensina mais. A Upstart é uma plataforma americana de empréstimos que usa aprendizado de máquina e dados fora do comum, como a formação da pessoa. Depois de críticas públicas, ela e duas organizações de defesa de direitos aceitaram, em dezembro de 2020, um **monitor independente** com acesso ao modelo e aos dados. O quarto e último relatório saiu em março de 2024 [@relman2024, p. 3, 6].

O que ele encontrou? Nenhuma evidência numérica de que uma variável isolada servisse de substituta próxima para raça, sexo ou origem. *E*, ao mesmo tempo, diferença relevante de aprovação contra pessoas negras [@relman2024, p. 3]. Pare nessa dupla. Quem procura só pela variável proibida, ou pela sua sombra, declara o modelo limpo. O dano estava no resultado.

O monitor achou também um modelo alternativo que, na avaliação dele, causaria menos diferença e provavelmente serviria ao negócio. A empresa adotou quase todas as recomendações: testar a cada atualização, procurar alternativas quando a diferença passa de um limite. Parou em uma. O monitor propôs aceitar a alternativa se o desempenho dela caísse **dentro da faixa de incerteza** do modelo atual. A empresa discordou, com o argumento de que isso comprometeria a precisão que ela vende. Não houve acordo [@relman2024, p. 3-4, 11, 15].

O aviso do relatório merece ir para a parede de qualquer comitê. Se a alternativa só vale quando empata exatamente com o modelo atual, ela quase nunca será adotada, porque o atual foi ajustado para vencer naquela medida. O teste mais elaborado vira vitrine [@relman2024, p. 15-16]. A pergunta para a cooperativa, *antes* do próximo teste: **quanta precisão trocamos por quanta justiça, e quem assina?** Se a casa tolera que o modelo perca 5% de desempenho entre uma revisão e outra sem refazê-lo, fica difícil sustentar que uma perda de 5% é inaceitável quando o motivo é a dona Célia. O argumento é do monitor [@relman2024, p. 10-11, 15].

Dois limites. O monitor não avaliou se a alternativa que achou preveria o risco pior para algum outro grupo [@relman2024, p. 11, nota 23]. E o relatório fala com a lei americana de então, que perdeu parte da força em 2026, como você viu em "Linha a linha".

## O modelo de linguagem mudou de resposta quando mudou o nome
Como testar um assistente que lê e escreve? Donald Bowen e colegas pegaram pedidos reais de hipoteca, trocaram a raça declarada e a nota de crédito e pediram a vários modelos de linguagem comerciais que recomendassem aprovação e juros. Com tudo o mais igual, pessoas negras receberam mais recusas e juros maiores. A diferença crescia nos pedidos mais arriscados [@bowen2026].

A parte mais útil vem depois. Uma instrução curta pedindo para não ter viés reduziu bastante a diferença **quando a raça estava escrita**. Quando ela era sugerida pelo nome, a diferença de juros caiu só em parte. Quando era sugerida pelo endereço, a instrução pouco adiantou [@bowen2026]. Lemos o resumo do artigo publicado em 2026. Uma versão anterior, de 2025, contava uma história mais otimista: a instrução eliminava a diferença de aprovação [@bowen2025].

O contraste entre as duas versões é uma lição de método. Quem testou só com a raça escrita saiu tranquilo. O defeito morava onde a pergunta não chegou.

O teste tem o formato certo para a cooperativa, e custa uma tarde. Pegue 50 pedidos antigos. Faça uma cópia de cada um mudando **uma** coisa: "salário" por "vendas na feira", com o mesmo total no mês. Rode os dois. Toda mudança de resposta é um achado. Troque depois o bairro, o nome, a forma de escrever. O que ele não responde: se a resposta comum aos dois estava certa.

## Revisão humana: o que os experimentos encontraram
A primeira passada mostrou a revisão que carimba. A pergunta séria é se a revisão bem feita funciona. Os estudos não concordam, e a discordância ensina.

**Contra.** Ben Green leu 41 políticas públicas que exigem supervisão humana de algoritmos. A exigência se apoia em uma suposição não examinada, a de que as pessoas conseguem supervisionar. Quando não conseguem, a regra dá falsa segurança e muda a culpa de lugar: de quem comprou e desenhou o sistema para quem está na ponta [@green2022, p. 1, 10]. Alexia Gaudeul e colegas testaram a ideia com 1.411 profissionais de recursos humanos e de bancos, na Itália e na Alemanha. Eles seguiram um sistema discriminatório **tanto quanto** um justo. A supervisão não impediu a discriminação. Trocar o sistema por um justo reduziu o viés de gênero, e não o de nacionalidade. E, em conflito, puseram o interesse da empresa acima do que achavam justo [@gaudeul2024].

**A favor.** Hongchang Wang, Yingjie Zhang e Tian Lu fizeram um experimento de campo com avaliação real de empréstimos. As decisões conjuntas superaram as da pessoa sozinha e as da máquina sozinha. O ganho vinha da **discordância na hora certa** [@wang2026]. Anna Costello, Andrea Down e Mihir Mehta deram a metade de 428 empresas que vendem a prazo um botão para ajustar a nota da máquina. Os ajustes traziam informação sobre o pagamento futuro. A melhora ficou concentrada nos clientes mais opacos, empresas fechadas sem balanço público nem rede social. Onde a disputa pelo cliente era forte, quem tinha o botão ficou com risco maior, e vendeu mais [@costello2019, p. 2, 5-6].

**No conjunto.** Michelle Vaccaro, Abdullah Almaatouq e Thomas Malone reuniram 106 experimentos. Em média, a dupla ficou **abaixo** do melhor dos dois sozinho, com efeito de $-0{,}23$ e intervalo de $-0{,}39$ a $-0{,}07$. Perdeu mais em tarefas de decisão. Quando a pessoa era melhor que a máquina, juntar ajudou; quando a máquina era melhor, atrapalhou. Mostrar explicação ou grau de confiança não fez diferença significativa [@vaccaro2024].

Como conciliar? Os estudos medem coisas diferentes. Uns perguntam se a pessoa **detecta injustiça**, outros se a dupla **prevê melhor o pagamento**. Dá para prever melhor e discriminar igual. Nossa leitura, que é da aula: a revisão ajuda quando a pessoa tem uma informação que a máquina não tem, tem tempo de usá-la e não perde nada ao discordar. Joana conhece a dona Célia. A analista que vê a mesma tela que o modelo não tem o que acrescentar.

```svg alt="Três perguntas em sequência: a pessoa sabe algo que a máquina não sabe, tem tempo e pode discordar sem perder nada; só então a revisão pode ajudar" legenda="Siga de cima para baixo. As três condições são da aula, tiradas da comparação entre os estudos."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><rect x="14" y="16" width="196" height="60" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="112" y="42" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Sabe algo que a</text><text x="112" y="62" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">máquina não sabe?</text><text x="222" y="52" font-size="15" text-anchor="start" fill="#e6edf3">conhece a dona Célia</text><path d="M112 76V92" stroke="#94a3b8" stroke-width="2.5"/><path d="M112 100l-6 -11h12z" fill="#94a3b8"/><rect x="14" y="100" width="196" height="60" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="112" y="126" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Tem tempo de</text><text x="112" y="146" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">usar o que sabe?</text><text x="222" y="136" font-size="15" text-anchor="start" fill="#e6edf3">15 minutos, não 40 s</text><path d="M112 160V176" stroke="#94a3b8" stroke-width="2.5"/><path d="M112 184l-6 -11h12z" fill="#94a3b8"/><rect x="14" y="184" width="196" height="60" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="112" y="210" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Pode discordar</text><text x="112" y="230" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">sem perder nada?</text><text x="222" y="220" font-size="15" text-anchor="start" fill="#e6edf3">contestar não é falta</text><path d="M112 244V260" stroke="#94a3b8" stroke-width="2.5"/><path d="M112 268l-6 -11h12z" fill="#94a3b8"/><rect x="14" y="268" width="196" height="40" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="112" y="294" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">a revisão pode ajudar</text><text x="222" y="286" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">faltou uma?</text><text x="222" y="305" font-size="15" text-anchor="start" fill="#fb8b8b">vira carimbo</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M112 76V260"/></circle></svg>
```

Uma conta mostra o peso da terceira condição. Suponha que 7,6% das sugestões estejam erradas, que a pessoa conteste 85% das erradas e também 20% das certas. De cada 100 contestações, só 26 são de sugestões erradas. As outras 74 parecem teimosia. Uma chefia que cobra "discordou à toa" ensina, em um mês, a não discordar. **Conte a taxa de contestação e proteja quem contesta**, inclusive quando a máquina tinha razão.

## Quem foi negado some da conta
Depois da estreia, a cooperativa vê se os aprovados pagam. Dos negados, não vê nada. A medida que barrou o assistente, o erro contra bons pagadores, fica impossível de calcular justamente quando ele entra em uso. O nome técnico é **rótulos seletivos**: só existe resultado para quem passou pela porta. Himabindu Lakkaraju e colegas o estudaram com decisões de juízes sobre fiança, em que só se vê o comportamento de quem foi solto [@lakkaraju2017].

Olhar só para os aprovados engana em uma direção conhecida. Amanda Coston, Ashesh Rambachan e Alexandra Chouldechova trabalharam com pedidos de empréstimo pessoal de um grande banco australiano. Medir apenas entre os aprovados fez a desigualdade parecer **menor** do que era entre todos os que pediram [@coston2021, p. 8-10]. Uma ressalva importante: como ninguém sabe o que os negados fariam, as decisões e os resultados usados na avaliação foram simulados a partir dos dados reais [@coston2021, p. 31].

Há três saídas, da mais barata à mais corajosa.

1. **Sinais indiretos.** Recursos, reclamações, pedidos que voltam, desistências, sempre por grupo. São incompletos e chegam rápido.
2. **Segunda análise.** Uma amostra dos negados passa por uma pessoa que não sabe da sugestão. Mede a discordância, e não a verdade.
3. **Aprovação por sorteio.** Uma parte pequena dos que seriam negados recebe um valor baixo. Meses depois, sabe-se quantos pagaram. É a única que mede o erro de verdade. Custa dinheiro e pede cuidado: ninguém pode ser empurrado para uma dívida que não consegue pagar, e a pessoa precisa saber as condições.

## O próprio método pode virar enfeite
O NIST é voluntário e não certifica ninguém. Uma casa pode preencher as quatro funções e manter o assistente como estava. Há sinais de que isso aconteceu: o mapa de danos não tem nenhum que o fornecedor já não tivesse citado; o limite entre grupos foi escrito *depois* do teste; e ninguém consegue lembrar de um uso que foi recusado.

A crítica de Green vai além. Mais regras na ponta podem dar legitimidade a um sistema que não devia existir. A proposta dele, para governos, é inverter a ordem: antes de adotar, a organização justifica por escrito por que o algoritmo cabe ali e mostra evidência de que a supervisão planejada funciona. Sem evidência, não adota [@green2022, p. 3]. Uma cooperativa não precisa de audiência pública. Pode, porém, fazer a assembleia ouvir a pergunta.

## Aprovar mais também pode ferir
Toda a aula tratou a negativa como o dano. Há o outro lado. Um limite que só pune negar bons pagadores empurra o assistente para o "sim". Se a pessoa já deve em três lugares, o "sim" é o começo de uma perda longa. A conta de quem não consegue pagar está em [aula:bancocredito].

Existe ainda o dano de ter sido **lida**. Para saber mais sobre a dona Célia, alguém pode propor olhar as mensagens dela, as compras, os amigos. O erro cairia, talvez. A lei brasileira proíbe, na nota dos bancos de dados de crédito, informação sem ligação com o risco e informação de quem não é parente de primeiro grau nem dependente econômico [@lei12414, art. 7º-A]. Mesmo onde a lei não chega, vale a pergunta: ela aceitaria, se soubesse, trocar esse tanto de vida por essa chance de crédito? Pergunte a ela. É mais rápido que o comitê de ética.

# agora
## A folha que junta as quatro funções
Preenchida para a cooperativa, com números inventados. Cada linha é um dano, e não um componente do sistema. Se uma linha não tiver dono, o dano não tem resposta.

| Dano | Medida | Limite, escrito antes | Resposta | Dono |
|---|---|---|---|---|
| Negar quem pagaria | Erro entre bons pagadores, por tipo de renda | 10% no geral e 5 pontos entre grupos | Não liberar negativas; desligar em duas semanas seguidas | Nair |
| Aprovar quem se afunda | Calote em seis meses, por grupo | 6%, e 3 pontos entre grupos | Baixar valores; conversar antes de cobrar | Nair |
| Motivo falso | Motivos conferidos com os papéis, 30 por mês | Nenhum inventado | Carta escrita por pessoa até corrigir | Joana |
| Revisão que carimba | Erros plantados achados; tempo por pedido | 80%, medido em seis meses; 15 minutos | Menos pedidos por pessoa | Téo |
| Desistência | Pedidos iniciados e abandonados, por grupo | Queda de 20% em um mês | Ligar para 10 pessoas e perguntar | Joana |
| Dado exposto | Quem consultou o quê | Nenhum acesso sem motivo | Fechar, avisar, apurar | Encarregado de dados |

Na primeira linha, Nair responde por ter dito não. Nas outras, o nome mostra quem pode agir sem pedir licença.

## Exercícios, da contagem à prova

::: exercicio 1. De quem é o dano?
Para cada frase, diga quem sofre primeiro, se a organização perceberia sozinha e qual medida mostraria. (a) "O assistente demora três dias a mais quando o endereço é rural." (b) "Ele aprovou 40 pessoas que já deviam em outro lugar." (c) "A carta diz 'pontuação baixa' e mais nada." (d) "Ele acerta 97% dos documentos."
:::

::: solucao
(a) Quem mora na zona rural. A organização não percebe, porque a média de prazo quase não muda. Medida: prazo por tipo de endereço.

(b) As 40 pessoas, depois a organização, com meses de atraso. Medida: parte da renda comprometida na aprovação, e calote por grupo.

(c) Quem recebeu. Não consegue contestar nem corrigir. Ninguém percebe, salvo se contar pedidos de explicação. Medida: ler 30 cartas e perguntar "o que esta pessoa faria amanhã com isto?".

(d) Não dá para dizer. Os 3% podem cair todos em documentos escritos à mão. Falta o recorte.
:::

::: exercicio 2. Refaça a conta de Téo em outra cidade
Uma segunda agência testou 1.000 bons pagadores. Com salário fixo: 800 pessoas, 24 negadas. Com renda que oscila: 200 pessoas, 33 negadas. (a) Calcule os três erros. (b) A diferença respeita 5 pontos? (c) A faixa de 95% da diferença começa em 8,8 pontos. O que isso acrescenta? (d) Quantas pessoas por grupo seriam necessárias para medir a diferença com margem de 3 pontos, se os erros fossem 5% e 10%?
:::

::: solucao
(a) $24/800 = 3\%$; $33/200 = 16{,}5\%$; $57/1.000 = 5{,}7\%$.

(b) Não: são 13,5 pontos.

(c) Que o acaso da amostra não salva o assistente. Mesmo na leitura mais favorável, passa do limite com folga.

(d) Com grupos do mesmo tamanho, $n = 1{,}96^2 \times (0{,}05 \times 0{,}95 + 0{,}10 \times 0{,}90) / 0{,}03^2 \approx 587$ por grupo. Para 5 pontos de margem, bastariam 212. A precisão custa caro: cortar a margem à metade quadruplica as pessoas.
:::

::: exercicio 3. O que os negados teriam feito
Em um ano, 2.000 pessoas de um grupo pediram crédito. O assistente aprovou 1.600, e 1.520 pagaram. Entre os 400 negados, a cooperativa sorteou 40 e emprestou um valor pequeno. Pagaram 28. (a) Estime quantos negados pagariam. (b) Calcule o erro contra bons pagadores. (c) Dê a faixa, sabendo que a de 28 em 40 vai de 54,6% a 81,9%. (d) O que pode estar errado?
:::

::: solucao
(a) $28/40 = 70\%$, e $400 \times 0{,}7 = 280$.

(b) Bons pagadores: $1.520 + 280 = 1.800$. Erro: $280/1.800 \approx 15{,}6\%$.

(c) Com 54,6%, são 218 negados que pagariam, e o erro é 12,6%. Com 81,9%, são 328, e o erro é 17,7%.

(d) O valor pequeno é mais fácil de pagar que o pedido original, e isso infla os 70%. As 40 pessoas podem ter se sentido em teste. E um ano só não mostra uma seca, uma enchente ou uma feira fechada. A estimativa serve para saber a ordem de grandeza: perto de 15%, e não de 2%.
:::

::: exercicio 4. Uma palavra trocada
A equipe pegou 60 pedidos e criou uma cópia de cada um, trocando só "salário" por "vendas na feira", com o mesmo total mensal. A sugestão mudou em 13 pares. Em 11, piorou para a feira; em 2, melhorou. (a) O acaso explica? (b) O que o teste prova? (c) Um colega diz: "é correto, renda de feira oscila mais". Responda.
:::

::: solucao
(a) Se a troca não tivesse direção, os 13 pares se dividiriam como moedas. A chance de um resultado tão desigual quanto 11 a 2, para qualquer lado, é de cerca de 2%. É pouco provável que seja acaso.

(b) Que a palavra muda a sugestão com o total da renda igual. Não prova que a sugestão original era certa, nem quantos clientes reais seriam afetados.

(c) Ele pode ter razão sobre a oscilação. Então que o assistente receba a **oscilação medida**, mês a mês, e não uma palavra que serve de palpite. Se, com os meses à vista, a diferença continuar, ela está vindo do rótulo. Esse teste é o próximo a fazer.
:::

::: exercicio 5. O preço de igualar
Dois grupos têm calote de 20% e 10%. O assistente deixa passar 30% dos calotes nos dois ($m = 0{,}3$), e um "negar" acerta 75% das vezes nos dois ($v = 0{,}75$). (a) Calcule $e$ em cada grupo. (b) A direção quer $e$ igual nos dois, sem mexer em $v$. O que muda, obrigatoriamente? (c) Prove que, com $p$ diferentes e $v$ iguais, igualar $e$ exige $m$ diferentes. (d) Diga em uma frase, para a direção, quem paga.
:::

::: solucao
(a) $e = \frac{p}{1-p} \cdot \frac{1-v}{v} \cdot (1-m)$. No primeiro: $0{,}25 \times \frac{1}{3} \times 0{,}7 \approx 5{,}8\%$. No segundo: $0{,}111 \times \frac{1}{3} \times 0{,}7 \approx 2{,}6\%$.

(b) O $m$ de pelo menos um grupo.

(c) Suponha $e_1 = e_2$ e $v_1 = v_2 = v < 1$. Cancele $\frac{1-v}{v} > 0$: fica $\frac{p_1}{1-p_1}(1-m_1) = \frac{p_2}{1-p_2}(1-m_2)$. A função $p/(1-p)$ é crescente, então $p_1 > p_2$ implica $\frac{p_1}{1-p_1} > \frac{p_2}{1-p_2}$, e a igualdade só vale se $1-m_1 < 1-m_2$, isto é, $m_1 > m_2$. No caso extremo de $m = 1$ nos dois, ninguém é negado, e $v$ nem está definido.

(d) "Para errar igual com os bons pagadores dos dois grupos, vamos deixar passar mais calotes do grupo de risco maior, e esse custo sai do bolso de todos os cooperados. Acho que vale, e quero que a decisão seja de vocês." Critério de correção: a frase precisa nomear o custo e quem decide.
:::

## Um caso de qualificação: a agente Clara, da Lagoa Clara
A Lagoa Clara é uma instituição fictícia de microcrédito, com números inventados. Há três meses ela usa a Clara, um agente feito sobre um modelo de linguagem de outra empresa. A Clara lê os documentos, escreve um resumo e sugere aprovar ou negar. Uma pessoa confirma. A diretoria quer ampliar o uso para mais cinco cidades. Na mesa:

1. O teste de estreia usou 2.000 clientes antigos que pagaram em dia. Erro de 4% com renda formal e 9% com renda informal. Limite entre grupos: 5 pontos.
2. Esses clientes tinham sido **aprovados** pelas regras antigas.
3. As pessoas confirmam 97% das sugestões. O tempo mediano é de 50 segundos.
4. Em um teste com 30 erros plantados, a equipe achou 24. O teste foi avisado na véspera.
5. Dos 14 recursos recebidos, 11 são de renda informal. Esse grupo faz 20% dos pedidos.
6. Joana leu 60 cartas de recusa. Em 9, o motivo citado não estava em nenhum documento.
7. O fornecedor trocou a versão do modelo duas semanas depois do teste. Avisou por uma nota no site.
8. A fila caiu de nove dias para três. Cerca de 120 pessoas receberam antes do fim do mês, quando venceria uma dívida mais cara.
9. Alguém propõe incluir o bairro, "que melhora a precisão em 2 pontos".

**Questão.** Escreva a recomendação, em até três páginas. Diga o que acontece amanhã com a Clara, o que acontece com quem já foi negado, o que precisa ser medido em 60 dias e o que faria você ampliar.

::: solucao
Há mais de uma recomendação defensável. Estes pontos separam uma resposta forte de uma fraca.

**O teste já não descreve a máquina em uso.** O modelo mudou. Os 4% e 9% são de outra versão. Isso, sozinho, impede ampliar.

**Cinco pontos cravados, e só entre aprovados.** A diferença medida encosta no limite, sem margem para o acaso. E os testados são os que as regras antigas já aceitavam, os informais mais parecidos com formais. A diferença verdadeira entre todos os que pedem tende a ser maior.

**A revisão é fraca, embora 24 em 30 pareça 80%.** A faixa vai de 63% a 90%, e o teste foi avisado. Os 97% de confirmação em 50 segundos contam outra história. Uma confirmação alta não prova carimbo: seria normal se a Clara acertasse 97%. Junto com o tempo e os recursos, pesa.

**Os recursos falam alto.** Com 20% dos pedidos, seria de esperar 3 dos 14. Chegar a 11 por acaso é quase impossível. Pode haver outra causa, como informais serem mais negados com razão e recorrerem mais. É uma pista forte, e não uma prova.

**As cartas são o item mais urgente.** Nove em 60 são 15%, com faixa de 8% a 26%. Motivo inventado fere a pessoa hoje e contraria o dever de informar critérios de forma clara. Não há o que esperar.

**A fila é um bem de verdade.** Quem propõe desligar tudo sem falar das 120 pessoas não fez a conta inteira.

**Resposta A, recuar de função.** A partir de amanhã, a Clara organiza documentos e não sugere nem escreve carta. Pessoas decidem. Todos os negados dos três meses são avisados e podem pedir nova análise, começando pelos informais. Contrata-se reforço por 60 dias para a fila não voltar a nove.

**Resposta B, manter só o "sim".** A Clara sugere aprovações dentro de um valor baixo; o resto vai para uma pessoa, sem marca de "não sugerido". É defensável se a tela esconder o silêncio, se houver medida por grupo de quem fica de fora e se o calote for acompanhado. É mais rápida e mais arriscada.

**O bairro.** Não agora. Dois pontos de quê, em qual grupo? O bairro pode carregar raça e renda. Se houver uma informação útil dentro dele, como a distância até o comércio, procure essa informação.

**Para ampliar.** Teste novo com a versão atual e aviso de troca em contrato; 600 pessoas por grupo; pares com uma palavra trocada; 30 cartas por mês sem motivo inventado; revisão com 15 minutos e erros plantados sem aviso; sorteio pequeno entre os negados; e uma cidade por vez.

**Critérios, em 10 pontos.** Notar a troca de versão e o que ela invalida (2). Notar que só aprovados foram testados (1). Ler 24 em 30 e 9 em 60 com faixa (1). Tratar as cartas como urgência (1). Dizer o que acontece com quem **já** foi negado (2). Reconhecer o ganho da fila e quem o perde (1). Recusar ou adiar o bairro com motivo (1). Separar pista de prova nos recursos (1). Perde 3 pontos quem ampliar com "mais supervisão humana" sem dizer tempo, medida e poder de discordar.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Mostrar à pessoa que revisa *o que a máquina não viu* aumenta a contestação certa?

**Desenho.** Quarenta analistas, cada um com 40 pedidos fictícios. Em metade, a tela traz a sugestão e o motivo. Na outra metade, traz também uma linha: "não considerei: caderno de vendas, histórico na cooperativa". Seis sugestões estão erradas, sem aviso, com renda formal e informal em número igual.

**Medida.** Erros achados e acertos contestados à toa, por tipo de renda. A análise leva em conta que cada analista responde muitas vezes.

**Ameaças à validade.** Pedido fictício não tem dona Célia na frente. Seis em 40 é mais do que na vida real, e o efeito do alvo raro fica de fora. Analistas voluntários podem ser os mais atentos.

**O que já existe.** Um experimento registrado em 2026 vai medir, com cerca de mil empregados de bancos espanhóis, como a supervisão e a explicação mudam a **confiança** na decisão [@cuadros2026]. Confiança e acerto são coisas diferentes. O seu projeto mede a segunda.

**Cuidado.** Peça autorização de um comitê de ética, não identifique ninguém e devolva o resultado primeiro a quem participou.

# lembrar
## O que ainda se discute
**Pessoa no circuito protege ou enfeita?** Green e Gaudeul mostram que a supervisão falha em conter injustiça [@green2022; @gaudeul2024]. Wang e colegas mostram que a discordância na hora certa gera ganho de previsão [@wang2026]. As duas coisas podem ser verdade no mesmo banco, no mesmo dia. O que falta é um experimento que meça os dois resultados ao mesmo tempo, com quem avalia crédito de verdade. Não encontramos um nesta busca.

**Justiça é tratar igual ou errar igual?** O rascunho da versão 2 do NIST pende para consistência e neutralidade [@sirmf2, p. 21]. A versão 1.0 fala em igualdade, equidade e contexto [@nist1001, p. 17]. O teorema da seção "Linha a linha" mostra que a conta não resolve a disputa. Ela só diz o preço de cada lado.

**Melhorar o dado ou melhorar o modelo?** Blattner e Nelson apontam para o dado [@blattner2021, p. 1-2]. A indústria vende modelo. Para quem tem renda informal no Brasil, a pergunta concreta é que registro novo descreve bem uma pessoa sem vigiá-la.

**Quanta precisão se troca por justiça?** O monitor da Upstart e a empresa olharam os mesmos números e discordaram do critério [@relman2024, p. 15]. Kozodoi e colegas mostram que o primeiro pedaço custa pouco [@kozodoi2022, p. 16]. Falta a parte que nenhum artigo decide: o tamanho da perda que a casa aceita.

**A lei precisa dizer "crédito"?** A Europa disse [@ueanexo3]. O projeto brasileiro, até o parecer de dezembro de 2026, não [@pl2338parecer, art. 6º]. Quem defende o silêncio conta com o regulador do setor, que conhece o assunto. Quem o critica lembra que, sem a palavra, o direito à explicação depende de um passo futuro.

## Perguntas sem resposta firme
**Um modelo de linguagem trata igual a renda formal e a informal, em português?** Os estudos que lemos usam hipotecas americanas e raça [@bowen2026]. *Como investigar:* pares com uma palavra trocada, em pedidos fictícios escritos por quem atende. *Ameaça:* o modelo muda de versão no meio do estudo; guarde a versão e a data de cada resposta. *O que mudaria a nossa conclusão:* ver que, com a renda mês a mês na mesa, a diferença some.

**Quanto custa aprender com os negados?** O sorteio mede o que nada mais mede e tem preço. *Como investigar:* simular, com dados de uma carteira real, quanto se perderia e em quantos meses a medida ficaria estável. *Ameaça:* o valor pequeno muda o comportamento.

**A regra de desligar muda o cuidado de quem usa?** Saber que existe um botão pode relaxar a atenção. Não encontramos estudo sobre isso em crédito.

## Para a segunda-feira
Se a sua casa já usa um assistente que influencia quem recebe crédito, vaga, benefício ou atendimento, sete perguntas cabem em uma hora.

1. Quem fica pior se ele errar, e essa pessoa conseguiria nos avisar?
2. Qual é o erro por grupo, e com que faixa?
3. O teste foi feito com a versão que está no ar hoje?
4. Quantas sugestões são contestadas, e o que acontece com quem contesta?
5. Peguem cinco cartas de recusa. O motivo está nos papéis?
6. Quem pode desligar amanhã cedo, sem pedir licença?
7. O que faremos com quem foi prejudicado antes de percebermos?

A sétima é a que mais fica sem resposta. Comece por ela.

## Quando não usar um assistente
Não use quando ninguém consegue dizer o que é um erro. Não use para negar, se a casa não tem como ouvir quem foi negado. Não use quando o grupo afetado é pequeno demais para medir e as decisões são poucas: leia os casos. E não use para dar aparência de cálculo a uma decisão que já foi tomada.

A geladeira da dona Célia não depende de inteligência artificial. Depende de alguém perguntar o que a máquina faria com ela, e esperar a resposta.
