# ideia
## Um evento é um par: o que se examina e o que pode mudar
O Guia do Scrum organiza tudo em torno de três pilares: transparência, inspeção e adaptação. Eles formam uma corrente. Examinar sem enxergar direito engana. Examinar sem poder mudar nada, diz o guia, não tem sentido [@guia2020]. A partir daí dá para definir evento com mais rigor do que "reunião com nome".

::: definicao Evento com propósito
Um evento é uma quádrupla: **o que se examina**, **quem examina**, **quanto tempo no máximo** e **o conjunto do que pode mudar** até o fim dele. Se esse conjunto está vazio, o que sobra é uma cerimônia: as pessoas se reúnem, e o mundo segue igual.
:::

A definição é da aula, montada com o texto do guia. Ela transforma a pergunta "fazemos a revisão?" em outra, que admite resposta ruim: "o que poderia ter mudado na última revisão?". Se ninguém sabe dizer, o conjunto estava vazio, por mais que a sala estivesse cheia.

| Evento | O que se examina | O que pode mudar | Teto para um mês |
|---|---|---|---|
| Planejamento | Lista do produto, capacidade, definição de pronto | Meta da sprint, itens escolhidos, plano | 8 horas |
| Reunião diária | Avanço até a meta | Plano dos próximos dias de trabalho | 15 minutos por dia |
| Revisão | Resultado e o que mudou em volta | Lista do produto e próximos passos | 4 horas |
| Retrospectiva | Como a sprint transcorreu | Jeito de trabalhar, definição de pronto | 3 horas |

A sprint é o quinto evento e contém os outros. Ela também tem o que pode mudar, com um limite: durante a sprint não se faz mudança que ponha a meta em risco, a qualidade não cai, e o **escopo pode ser renegociado** à medida que se aprende [@guia2020]. Esse terceiro ponto é o mais ignorado. O que fica firme é a meta. A lista de itens é a melhor aposta do dia do planejamento.

## A teoria veio da indústria química, e a transposição é parcial
Em 1995, Ken Schwaber apresentou o Scrum em uma conferência de programação. O artigo começa com uma tese: tratar o desenvolvimento de sistemas como um processo bem compreendido, que se planeja e se conclui com sucesso, tinha se mostrado incorreto na prática. A saída vinha do controle de processos industriais, que distingue dois tipos [@schwaber1995, p. 1]:

- **processo definido** (o artigo diz "teórico"): conhecemos o que entra, o que acontece dentro e o que sai; repetindo os passos, repete-se o resultado;
- **processo empírico**: o miolo é uma caixa-preta; controla-se medindo o que sai e ajustando.

Para Schwaber, a falha dos métodos anteriores era tratar o segundo tipo como se fosse o primeiro. O resultado era imprevisibilidade sem controle [@schwaber1995, p. 2]. O Scrum aceita a caixa-preta e aperta os controles em volta: ciclos curtos, revisão do que saiu, ajuste.

A ideia é boa, e a analogia tem limites que o artigo não discute. Em uma fábrica, a caixa-preta produz **a mesma coisa** muitas vezes, há um valor desejado para comparar, e o sensor mede com erro conhecido. Um time produz algo novo a cada sprint, o valor desejado também está em disputa, e o "sensor" é uma conversa com pessoas interessadas em agradar. Na leitura da aula, o Scrum empresta do controle empírico a **forma** (medir e ajustar em intervalos curtos), e não a garantia. Quem promete previsibilidade industrial em nome do empirismo pede à palavra mais do que ela dá.

O mesmo artigo cita Takeuchi e Nonaka, que em 1986 descreveram equipes de produto em empresas como Fuji-Xerox, Canon e Honda, e é deles que vem a imagem do rúgbi [@schwaber1995, p. 2].

## O Scrum de 1995 não é o de 2020
Muita discussão sobre "o verdadeiro Scrum" ignora que o texto mudou bastante.

| Tema | Artigo de 1995 | Guia de 2020 |
|---|---|---|
| Fases | Antes do jogo (planejamento e arquitetura), jogo (sprints), depois do jogo (encerramento) | Só sprints, uma atrás da outra |
| Duração da sprint | Em geral de 1 a 4 semanas | Um mês ou menos |
| Quando lançar | A gestão declara o fim e abre a fase de encerramento | O incremento pode sair a qualquer momento |
| Time | Um ou mais times por sprint | Um time, com três responsabilidades |
| Reunião diária | Não aparece no texto | Um dos cinco eventos |

A coluna de 1995 vem do artigo [@schwaber1995, p. 10-15], e a de 2020, do guia [@guia2020]. Entre uma ponta e outra houve várias edições. As mudanças de 2017 para 2020 estão no histórico oficial: menos prescrição, fim das três perguntas da reunião diária, fim do "time dentro do time", chegada da meta do produto e a troca de "auto-organizado" por "autogerenciado", que inclui decidir em que trabalhar [@revisoes].

```svg alt="Três versões do Scrum. Em 1995, três fases: arquitetura, sprints e encerramento. Em 2017, um time dentro do time e três perguntas. Em 2020, um time com três responsabilidades e a meta do produto" legenda="Leia de cima para baixo. O nome é o mesmo e o conteúdo muda: a fase de arquitetura e a de encerramento sumiram, e as três perguntas da reunião diária também. Fontes: artigo de 1995, guia de 2020 e histórico oficial de revisões."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="14" y="48" font-size="17" fill="#6aaeff" text-anchor="start" font-weight="700">1995</text><rect x="64" y="20" width="100" height="46" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="114.0" y="48" font-size="15" fill="#e6edf3" text-anchor="middle">arquitetura</text><rect x="172" y="20" width="90" height="46" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="217.0" y="48" font-size="15" fill="#e6edf3" text-anchor="middle">sprints</text><rect x="270" y="20" width="118" height="46" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="329.0" y="48" font-size="15" fill="#e6edf3" text-anchor="middle">encerramento</text><text x="64" y="90" font-size="15" fill="#a9b7c6" text-anchor="start">três fases; a gestão declara o fim</text><text x="14" y="148" font-size="17" fill="#c084fc" text-anchor="start" font-weight="700">2017</text><rect x="64" y="120" width="324" height="46" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="226.0" y="148" font-size="15" fill="#e6edf3" text-anchor="middle">time Scrum com um time dentro</text><text x="64" y="190" font-size="15" fill="#a9b7c6" text-anchor="start">três perguntas na reunião diária</text><text x="14" y="248" font-size="17" fill="#34d399" text-anchor="start" font-weight="700">2020</text><rect x="64" y="220" width="324" height="46" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="226.0" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">um time, três responsabilidades</text><text x="64" y="290" font-size="15" fill="#a9b7c6" text-anchor="start">chega a meta do produto</text><text x="64" y="314" font-size="15" fill="#facc15" text-anchor="start">saem as três perguntas</text></svg>
```

Duas conclusões. Primeira: a fase inicial de arquitetura existia no artigo fundador e sumiu depois. A pergunta sobre quando decidir a estrutura continua viva, só que fora do guia, em [aula:arqagil]. Segunda: quem defende as três perguntas da reunião diária como lei cita uma versão que os próprios autores abandonaram.

## Três responsabilidades separam três poderes
O guia fala em *responsabilidades*, e não em cargos. Uma pessoa pode ter qualquer cargo e assumir uma delas. O detalhe de quem decide o quê fica para a [aula:papeis]; aqui interessa por que são três.

- **Product Owner** responde pelo valor: decide a ordem da lista. É uma pessoa, e não um comitê.
- **Developers** respondem pelo plano da sprint e pela qualidade: decidem quanto cabe e como fazer.
- **Scrum Master** responde pela eficácia do time e pelo Scrum funcionar como descrito [@guia2020].

Leia como um arranjo de freios. Quem quer mais não decide quanto cabe. Quem faz não decide o que vale mais. E alguém sem interesse direto em nenhuma das duas respostas cuida para que a conversa aconteça. Noll e colegas descrevem esse equilíbrio entre o lado do negócio e o lado técnico como condição para metas realistas [@noll2017, p. 11]. A parte sobre falhas mostra o que ocorre quando dois desses poderes caem na mesma mão.

## O papel de Scrum Master encolhe quando dá certo
O guia descreve a responsabilidade como se fosse a mesma no primeiro mês e no terceiro ano. Spiegler, Heinecke e Wagner entrevistaram 53 pessoas de 29 times da Bosch, metade deles fora do software, e viram outra coisa. No início, a pessoa que assume o papel acumula nove funções de liderança: ensina o método, cuida da disciplina, orienta, convence, enxerga o todo, modera, faz contatos, traz conhecimento e protege o time. Com o tempo, passa a maior parte delas adiante [@spiegler2018, p. 1; @spiegler2018, p. 5-9].

O interessante é **como** a passagem acontece. Primeiro a pessoa mostra como se faz. Depois deixa de fazer, de propósito, e impede que a gerência ou o Product Owner ocupe o vazio. Por fim alguém do time assume, e os colegas aceitam. Os autores chamam esse vazio de **lacuna de liderança** [@spiegler2018, p. 10-11]. Uma das pessoas entrevistadas diz que o mais difícil é aguentar o silêncio até que alguém fale.

Duas funções resistem à transferência: moderar e proteger. Quem participa da discussão tem dificuldade para ser neutro. E o time, sozinho, não consegue dizer não à gerência: dois times contaram que, sem Scrum Master por perto, ficaram expostos a pedidos de fora [@spiegler2018, p. 7; @spiegler2018, p. 9].

A pesquisa foi feita em uma empresa só, com participantes escolhidos pela rede dos autores, dois deles funcionários dela. Ainda assim, ela dá um critério que o guia não dá. Pergunte a uma Scrum Master experiente: **o que você fazia há seis meses e parou de fazer?** Se a lista está vazia, ou o time não amadureceu, ou alguém não quis soltar.

## O guia é incompleto de propósito e se diz imutável
Duas frases do guia convivem com desconforto. Uma diz que o arcabouço é **propositalmente incompleto** e define só as partes necessárias para a teoria funcionar. A outra diz que ele é **imutável**: usar só pedaços é possível, mas o resultado não é Scrum [@guia2020].

Não há contradição lógica. Há um núcleo fixo e um entorno livre. O problema aparece na prática, porque o texto não diz com clareza onde termina um e começa o outro. Masood, Hoda e Blincoe compararam o Scrum "do livro" com o de 45 profissionais de 30 empresas e cinco times observados. Propõem quatro tipos de variação [@masood2020, p. 10-11]:

1. **padrão**: o livro já permite (estimar em horas, em pontos ou em tamanhos);
2. **necessária**: criada porque o livro é vago (em que ordem quebrar, estimar e distribuir o trabalho);
3. **contextual**: contraria o livro, por um motivo declarado e por pouco tempo (a liderança distribui tarefas a quem acabou de chegar);
4. **desvio claro**: contraria o livro, sem motivo e sem prazo (a liderança distribui sempre, para todos).

A classificação tira a conversa do tudo ou nada. Em vez de "isso não é Scrum", pergunte: o livro permite? É vago? Temos motivo e data para voltar? Só a quarta resposta pede correção.

# imagine
## A subida da serra acerta nas perguntas e esconde quem segura o mapa
A analogia mostra que paradas diferentes respondem a perguntas diferentes, e que parar sem ajustar o rumo só gasta tempo. Vale ver onde ela engana.

**A serra não muda enquanto você sobe.** O mapa pode estar errado, mas o pico fica no lugar. Em um produto, o destino também se move: a lei muda, outra equipe lança algo parecido, quem usa descobre que precisava de outra coisa. Por isso a revisão pergunta o que mudou em volta, além do que ficou pronto.

**No grupo de amigos, todos enxergam o mesmo mapa.** Em uma organização, a gerência pode saber que a verba acaba em março e não contar. Se quem decide o destino guarda informação, a parada para olhar o mapa vira encenação, e o grupo só percebe no fim.

**Cansaço aparece no corpo; no trabalho, ele se esconde.** À noite, na barraca, a mochila pesada demais vira assunto sozinha. Na retrospectiva, dizer "eu não aguento este ritmo" tem risco. A conversa sobre a mochila depende de confiança, tema da [aula:segpsico].

E há um mérito que a analogia não anuncia: as paradas são **combinadas antes de sair**. Ninguém precisa pedir licença para dizer que o grupo se perdeu. Um encontro com hora marcada poupa a pessoa mais nova de ter de convocar um.

# preveja
## "É reunião demais" acerta o incômodo e erra a causa
A conta de 12,5% costuma surpreender para baixo. O teto do guia deixa sete oitavos do tempo livres. Então por que a queixa é tão comum? Três medidas ajudam.

**A duração passa do combinado com frequência.** Em uma pesquisa de 2022 com 42 pessoas que trabalham com software na Polônia, 23 disseram que a reunião diária passa de 15 minutos com frequência ou sempre [@wrobel2023, p. 817]. A amostra é pequena e veio de redes sociais. Mas observação direta aponta algo mais suave: em 102 reuniões acompanhadas por Stray, Moe e Sjøberg, em quatro empresas, a média foi de 11,7 minutos, com casos de 4 a 24 [@stray2018, p. 2]. Quem lembra das reuniões tende a lembrar das longas.

**O custo está na interrupção.** No mesmo estudo, participantes contaram que evitavam começar algo difícil antes da reunião e levavam tempo para retomar depois [@stray2018, p. 6-7]. Quinze minutos no meio da manhã podem custar uma hora de concentração. A conta em horas de sala não vê isso.

**O valor é desigual.** Pessoas em começo de carreira avaliavam melhor a reunião do que as mais experientes, que já sabiam o que se passava e tinham problemas grandes demais para resolver ali [@stray2018, p. 7]. A mesma reunião pode ser útil para Rute e perda de tempo para Davi.

A previsão melhor, portanto, separa três perguntas: quanto dura, o que interrompe e para quem rende.

## Quase todo mundo erra ao prever que a sprint vai terminar vazia
Pergunte a um time novo quantas sprints terminarão com tudo pronto. A resposta costuma ser otimista. Na pesquisa polonesa, nenhuma das 42 pessoas disse que isso acontece sempre, e 28 disseram que sobram tarefas com frequência ou em todas [@wrobel2023, p. 816].

Os autores leem o resultado como falha de planejamento. Há outra leitura, apoiada no guia: o compromisso é com a **meta**, e a lista é uma previsão que pode ser renegociada. Se a meta foi alcançada e sobrou um item, a sprint cumpriu o papel. Se sobraram itens e ninguém sabe dizer qual era a meta, existe um problema, e ele começou no planejamento. O mesmo levantamento dá uma pista de qual caso predomina: 20 das 42 pessoas disseram que, com frequência ou sempre, a meta é definida só no fim da reunião ou nem chega a ser definida [@wrobel2023, p. 818].

Uma dissertação de mestrado na Chalmers, na Suécia, chegou perto disso com outro método. Mohamad Mortada observou dois times, entrevistou pessoas e perguntou a 34 desenvolvedores sobre 15 desvios. Meta definida no fim: 44%. Sprint sem demonstração: 44%. Sem retrospectiva: 35% [@mortada2019, p. 69]. São amostras de conveniência, e os percentuais não valem para o mundo. A ordem de grandeza coincide.

## Prever que duas semanas é o tamanho certo também falha
"Duas semanas" virou padrão sem que alguém tenha mostrado que é o melhor. Um estudo brasileiro, feito na PUCRS por Nascimento, Santos, Sales e Chanin, testou sprints de uma, duas e três semanas com 50 estudantes em 30 projetos. A nota média dos projetos ficou em 4,5, 4,7 e 4,6, de 5. Os testes não acharam diferença significativa entre as durações, nem na nota nem nos impedimentos por semana [@nascimento2022, p. 102-103].

Antes de concluir que tanto faz, olhe o desenho. As três durações vieram em ordem, então quem chegou às sprints de três semanas já tinha meses de prática. As notas ficaram quase todas perto do máximo, o que deixa pouco espaço para uma diferença aparecer. E eram estudantes, em um curso. O estudo não mostra que o tamanho é indiferente. Mostra que o efeito, se existir, não é tão grande que salte aos olhos.

A próxima parte explica por que isso faz sentido: perto do ponto ótimo, a curva é achatada.

## O tamanho do time muda a reunião antes de mudar o trabalho
O artigo de 1995 falava em times de três a seis pessoas [@schwaber1995, p. 16]. O guia atual fala em dez ou menos, e afirma, por experiência dos autores, que times menores se comunicam melhor e produzem mais [@guia2020]. É opinião qualificada, e não medida. Dá para prever, porém, o efeito sobre os eventos.

Com $n$ pessoas há $n(n-1)/2$ pares que podem precisar se entender: 10 pares com cinco pessoas, 45 com dez, 105 com quinze. E o tempo de fala na reunião diária cai para $15/n$ minutos: três minutos com cinco pessoas, um minuto e meio com dez, um minuto com quinze.

Em um minuto dá para informar, e não dá para resolver. A previsão, então, é que times grandes tenham mais prestação de contas e menos conversa. Foi o que Stray e colegas observaram. A explicação deles acrescenta algo à conta: em times grandes, o trabalho de cada um raramente depende do de todos os outros, então a fala alheia interessa menos [@stray2018, p. 7].

Isso muda o conserto. Antes de treinar as pessoas para falar menos, pergunte se elas precisam estar na mesma reunião. Dois encontros de seis pessoas, com uma que participe dos dois, têm 15 pares cada um e o dobro do tempo por voz.

# rodar
## A espera depende do tamanho da sprint e, mais ainda, de alguém notar
A parte curta calculou a espera de uma suposição errada até a revisão, supondo que a revisão sempre a descobre. Tire essa suposição. Chame de $q$ a chance de uma revisão **notar o erro e provocar uma mudança**. Se não provoca, o erro segue para a próxima.

::: teorema Espera até a correção
Se um erro surge em um momento qualquer de uma sprint de $n$ dias, com igual chance ao longo dela, e cada revisão o corrige com probabilidade $q > 0$, independente das outras, a espera média é

$$ E[T] = n\left(\frac{1}{q} - \frac{1}{2}\right) $$

Se $q = 0$, a espera não tem fim, seja qual for $n$.
:::

::: demonstracao
Até a primeira revisão passam, em média, $n/2$ dias, porque o momento do erro é uniforme em $[0, n]$. Seja $G$ o número de revisões até a correção. Como cada uma acerta com chance $q$, $G$ é geométrica e $E[G] = 1/q$. Depois da primeira, cada revisão adicional soma $n$ dias: são $G - 1$ revisões. Então $E[T] = n/2 + n(1/q - 1) = n(1/q - 1/2)$. Se $q = 0$, nenhuma revisão corrige, e $T$ é infinito.
:::

O modelo trata o tempo como contínuo; por isso, com $q = 1$, dá 5 dias para a sprint de 10, e não os 4,5 da parte curta, que contou dias inteiros. A tabela compara a fórmula com a média de 40 mil erros sorteados em cada caso.

| Sprint | Chance de a revisão corrigir | Pela fórmula | Média dos sorteios |
|---|---|---|---|
| 10 dias | 100% | 5,0 dias | 5,0 dias |
| 10 dias | 50% | 15,0 dias | 14,9 dias |
| 10 dias | 25% | 35,0 dias | 35,3 dias |
| 20 dias | 100% | 10,0 dias | 10,0 dias |
| 20 dias | 50% | 30,0 dias | 29,8 dias |
| 20 dias | 25% | 70,0 dias | 70,5 dias |

Refaça a segunda linha: $1/q = 1/0{,}5 = 2$ revisões, em média. Tire meia sprint, porque a primeira revisão chega, em média, na metade do caminho: $2 - 0{,}5 = 1{,}5$ sprint. Vezes 10 dias, são 15.

Agora compare duas linhas da tabela. A sprint de 10 dias com revisão que pega metade dos erros espera 15 dias. A de 20 dias com revisão que pega todos espera 10. **O time com a sprint duas vezes maior aprende antes**, porque a revisão dele funciona.

```svg alt="Barras com a espera média: 5 e 10 dias quando a revisão corrige sempre; 15 e 30 quando corrige metade; 35 e 70 quando corrige um quarto, para sprints de 10 e 20 dias" legenda="Cada par compara sprint de 10 dias (verde) e de 20 (amarelo). O rótulo diz o tamanho da sprint e a chance de a revisão corrigir o erro. A sprint de 20 com revisão perfeita espera menos que a de 10 com revisão que acerta metade."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="14" y="26" font-size="15" fill="#a9b7c6" text-anchor="start">dias, em média, até corrigir o erro</text><text x="158" y="61" font-size="15" fill="#e6edf3" text-anchor="end">10 dias, 100%</text><rect x="166" y="42" width="13" height="26" rx="5" fill="#34d399"/><text x="187.0" y="61" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">5</text><text x="158" y="97" font-size="15" fill="#e6edf3" text-anchor="end">20 dias, 100%</text><rect x="166" y="78" width="26" height="26" rx="5" fill="#facc15"/><text x="200.0" y="97" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">10</text><text x="158" y="141" font-size="15" fill="#e6edf3" text-anchor="end">10 dias, 50%</text><rect x="166" y="122" width="39" height="26" rx="5" fill="#34d399"/><text x="213.0" y="141" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">15</text><text x="158" y="177" font-size="15" fill="#e6edf3" text-anchor="end">20 dias, 50%</text><rect x="166" y="158" width="78" height="26" rx="5" fill="#facc15"/><text x="252.0" y="177" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">30</text><text x="158" y="221" font-size="15" fill="#e6edf3" text-anchor="end">10 dias, 25%</text><rect x="166" y="202" width="91" height="26" rx="5" fill="#34d399"/><text x="265.0" y="221" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">35</text><text x="158" y="257" font-size="15" fill="#e6edf3" text-anchor="end">20 dias, 25%</text><rect x="166" y="238" width="182" height="26" rx="5" fill="#facc15"/><text x="356.0" y="257" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">70</text></svg>
```

Agora separe $q$ em dois fatores: $q = p \cdot a$, em que $p$ é a chance de alguém perceber e $a$ é a chance de a percepção virar mudança. Os pilares do guia estão aí: transparência e inspeção alimentam $p$; adaptação é $a$. Uma revisão com clientes atentos ($p = 0{,}9$) em um projeto de escopo fechado ($a = 0{,}1$) tem $q = 0{,}09$. Na sprint de 10 dias, a espera passa de 100 dias. Encurtar a sprint para uma semana deixaria em mais de 50. Abrir o escopo para $a = 0{,}9$ traria para cerca de 7.

É a versão em números da frase do guia sobre inspeção sem adaptação. Quando o fator que falta é zero ou perto disso, nenhuma frequência compensa.

## O melhor tamanho equilibra duas contas, e a curva é achatada
Cada sprint custa um tanto fixo em eventos, chame de $F$ horas de pessoas. Cada dia de erro não corrigido custa $k$ horas, e surgem $\lambda$ erros por dia. O custo por dia de trabalho é

$$ C(n) = \frac{F}{n} + \lambda k n \left(\frac{1}{q} - \frac{1}{2}\right) $$

A primeira parcela cai com $n$, a segunda sobe. Derivando e igualando a zero:

$$ n^{*} = \sqrt{\frac{F}{\lambda k \left(1/q - 1/2\right)}} $$

Com números inventados, $F = 40$ horas do time por sprint, $\lambda = 0{,}2$ e $k = 2$:

| Dias de sprint | 5 | 8 | 10 | 14 | 20 | 30 | Melhor |
|---|---|---|---|---|---|---|---|
| Custo por dia com $q = 1$ | 9,0 | 6,6 | 6,0 | 5,7 | 6,0 | 7,3 | 14 dias |
| Custo por dia com $q = 0{,}5$ | 11,0 | 9,8 | 10,0 | 11,3 | 14,0 | 19,3 | 8 dias |

Três lições saem da tabela.

- **Perto do ótimo, errar custa pouco.** Com $q = 1$, ir de 14 para 10 ou para 20 dias muda o custo em 6%. Brigar por duas ou três semanas é brigar pela parte achatada da curva. Isso ajuda a entender, na leitura da aula, por que o estudo com estudantes não viu diferença.
- **Revisão fraca pede sprint curta e ainda sai cara.** Com $q = 0{,}5$, o melhor ciclo cai para 8 dias, e o custo mínimo sobe de 5,7 para 9,8. Melhorar a revisão rende mais que afinar o calendário.
- **A sprint não é a única hora de olhar.** Uma verificação diária que pegue só 10% dos erros tem espera média de $1 \cdot (1/0{,}1 - 0{,}5) = 9{,}5$ dias, melhor que uma revisão quinzenal que pega metade. Entregar em uso no meio da sprint, que o guia permite, é o jeito mais direto de criar esse canal.

::: limite O que o modelo deixa de fora
Erros não são todos iguais, revisões seguidas pelas mesmas pessoas tendem a errar do mesmo jeito (o que quebra a independência), e $q$ provavelmente muda com $n$: revisões raras juntam mais coisa e examinam cada uma pior. O modelo serve para escolher **em que mexer primeiro**, e não para calcular o tamanho da sprint.
:::

## Quantas sprints até saber se a mudança ajudou?
Um time traz pessoas que usam o produto para a revisão. Na sprint seguinte, a lista muda. Funcionou? Uma vez só não responde. Dá para calcular de quantas precisa.

Suponha que, antes, uma revisão mudava a lista com chance de 13%. Combine uma regra **antes de começar**: acompanhar oito revisões e concluir que melhorou se pelo menos três mudarem a lista. Se nada tiver mudado, a chance de o acaso produzir três ou mais é de 7%. Se a chance tiver subido para 40%, a regra percebe em 69% das vezes. Se tiver subido para 60%, em 95%.

| Revisões acompanhadas | Regra: concluir com pelo menos | Alarme falso | Percebe subida para 40% | Percebe subida para 60% |
|---|---|---|---|---|
| 4 | 2 | 9% | 53% | 82% |
| 8 | 3 | 7% | 69% | 95% |
| 12 | 4 | 6% | 78% | 99% |

As contas somam probabilidades binomiais e supõem revisões independentes, com a mesma chance. Elas trazem duas mensagens.

**Efeito pequeno não aparece em um trimestre.** Com sprints de duas semanas, oito revisões são quatro meses. Se você só consegue acompanhar quatro, procure mudanças capazes de um efeito grande e aceite que as pequenas ficarão sem veredito. Isso ajuda a explicar por que tanto time troca de prática a cada mês e não aprende nada: a troca vem antes de o dado conseguir falar.

**A regra precisa vir antes.** Quem olha os dados e depois escolhe o critério sempre encontra um que agrada. Escreva no cartão do evento quantas vezes vai observar e o que contaria como melhora. É o mesmo cuidado de um ensaio clínico, no tamanho de um time.

## O limite de tempo ajudou em laboratório; a meta, sozinha, atrapalhou
Existe um experimento controlado sobre o coração do Scrum. Lieberum, Schiffels e Kolisch separaram dois ingredientes da sprint: a **progressão com tempo marcado** (acabou o tempo, passa-se à fase seguinte) e a **meta escolhida pela própria pessoa** para cada fase. Combinaram os dois em quatro grupos, com uma tarefa simples que exige esforço [@lieberum2022].

Pelo resumo do artigo, que é o que lemos:

1. com a mesma duração total, quem tinha tempo marcado se saiu melhor. Sem ele, as pessoas gastavam demais nas primeiras fases e deixavam pouco para as últimas. Os autores chamam isso de **falácia da progressão**;
2. acrescentar metas ao tempo marcado não melhorou de forma significativa;
3. metas **sem** tempo marcado, como no projeto tradicional por fases, pioraram o desempenho, porque alimentaram a falácia.

A mensagem é incômoda para os dois lados do debate. Para quem acha a sprint um capricho: o limite de tempo teve efeito causal. Para quem acha que tudo está na meta: ela não acrescentou, naquela tarefa. O alcance é estreito. Eram pessoas sozinhas, em uma tarefa repetitiva, sem cliente nem descoberta. A meta da sprint, no guia, serve para coordenar várias pessoas e para renegociar o escopo, duas coisas que não existiam no laboratório.

::: experimento Estime o q da sua revisão
Pegue as últimas seis revisões. Para cada uma, conte: quantas observações vieram de fora do time, e quantas mudaram a ordem da lista ou o produto. A razão entre a segunda e a primeira estima $a$. Para $p$, liste os problemas descobertos em uso no período e veja quantos poderiam ter sido notados em uma revisão e foram. Multiplique. Com $q$ na mão, compare a espera atual com a que teria se a sprint caísse à metade e com a que teria se $q$ dobrasse.
:::

# linhas
## Os cinco eventos, um a um: o que o guia pede e o que se observou
Para cada evento, a leitura segue a mesma ordem: a pergunta que ele responde, o que o texto diz, o que a pesquisa viu e o sinal de que perdeu o propósito.

### A sprint: até quando esta aposta vale?
O guia pede duração fixa de um mês ou menos e diz que uma sprint começa logo que a anterior acaba. Só o Product Owner pode cancelá-la, e só se a meta ficou obsoleta [@guia2020].

A duração fixa tem duas funções. A primeira é limitar a perda: no pior caso, joga-se fora uma sprint. A segunda é tirar da mesa a negociação diária do prazo. Quando a data é constante, a única coisa que ainda pode mudar é o escopo, e a conversa sobre ele acontece cedo. O experimento da parte anterior sugere um terceiro efeito: o fim marcado impede que a pessoa se demore nas primeiras fases.

**Sinal de alerta:** a sprint é esticada "só desta vez". Na pesquisa polonesa isso é raro: 28 das 42 pessoas disseram que a duração nunca varia, e 10, que raramente [@wrobel2023, p. 816]. A regra mais fácil de verificar é a mais cumprida. As que exigem julgamento, como ter uma meta, são as que falham.

### Planejamento: por que esta sprint vale a pena?
O guia organiza o encontro em três perguntas, nesta ordem: **por que** a sprint tem valor, **o que** dá para concluir e **como** o trabalho será feito. A primeira ganhou destaque em 2020 [@revisoes]. A ordem importa. Quem começa pelo *o que* monta uma pilha de itens e depois procura uma frase que os cubra. Era o que acontecia em parte dos times de Masood e colegas: puxavam itens primeiro e definiam a meta depois, ou tinham várias metas, ou nenhuma, com a justificativa de que é difícil ligar tudo a uma só [@masood2020, p. 7].

A quantidade de trabalho é uma escolha de quem desenvolve. O guia trata o resultado como previsão, melhor quanto mais o time conhece seu passado, sua capacidade e sua definição de pronto [@guia2020]. A diferença entre previsão e promessa é tema da [aula:estimativa].

**Sinal de alerta:** a meta é "concluir os itens da sprint". Ela não permite trocar um item por outro, então não orienta decisão nenhuma. Faça o teste: se o item mais trabalhoso cair, dá para ainda alcançar a meta de outro jeito? Se a resposta é sempre não, há lista, e não meta.

### Cinco metas reescritas
Uma boa meta diz o que alguém conseguirá fazer, deixa espaço para trocar o caminho e permite saber se foi alcançada. A tabela traz metas fracas comuns e uma versão que orienta decisões. Os exemplos são inventados.

| Meta fraca | O que falta | Versão que decide |
|---|---|---|
| Concluir os 14 itens | Um motivo | Quem perdeu a consulta remarca pelo celular, sem ligar |
| Melhorar o desempenho | Para quem e quanto | A lista de horários abre em até 2 segundos no celular mais simples do posto |
| Refatorar o cadastro | O que isso destrava | Incluir um posto novo leva uma hora, e não três dias |
| Apoiar a equipe de dados | Um fim | A equipe de dados recebe as faltas do dia sem pedir a ninguém |
| Aprender sobre lembretes | Uma pergunta | Saber se o lembrete na véspera reduz faltas em dois postos |

A última linha importa. Uma sprint pode ter **aprender** como meta, desde que a pergunta tenha resposta e alguém vá agir com ela. E a terceira mostra que trabalho técnico cabe em uma meta quando se diz o que ele destrava. Se ninguém consegue dizer, talvez não seja a hora dele.

### Reunião diária: ainda chegamos lá?
É o evento mais estudado. O guia diz que ele é de quem desenvolve, dura 15 minutos, olha o avanço até a meta e termina com um plano para o próximo dia. A forma é livre [@guia2020].

Entre 2010 e 2018, Stray, Moe e Sjøberg estudaram essas reuniões em quinze times de quatro empresas. Transcreveram e codificaram oito delas. As três perguntas clássicas ocupavam 34% das palavras; discutir problemas e soluções ocupava 31%, quase o mesmo, embora a regra da época mandasse evitar [@stray2018, p. 3-4]. E era justamente a conversa sobre problemas o ponto mais elogiado nas entrevistas.

As recomendações deles contrariam o costume [@stray2018, p. 8-10]:

- **deixar de perguntar "o que fiz ontem"**, que toma mais tempo e quase nunca gera ajuda;
- **revezar quem conduz**, para que as falas não se dirijam a uma pessoa só;
- **marcar para antes do almoço**, juntando duas interrupções em uma;
- **ajustar a frequência**: um time pequeno que conversa o dia todo pode precisar de três ou quatro encontros por semana.

A última é um caso de desvio do guia com bom motivo. Pela classificação de Masood, vira variação contextual se o time disser por que mudou e quando vai rever.

**Sinal de alerta:** desenhe quem fala com quem. Se todas as linhas saem de uma pessoa ou chegam nela, a reunião é de prestação de contas.

```svg alt="Duas rodas de seis pessoas. À esquerda, todas as linhas ligam cada pessoa a quem conduz. À direita, as linhas cruzam entre várias pessoas" legenda="Cada linha é uma troca de falas, e a mais grossa é a mais frequente. À esquerda, todas as linhas chegam a quem conduz, em amarelo. À direita, as pessoas falam entre si. Desenho ilustrativo, inspirado nos gráficos de conversa de Stray e colegas."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M200 20V200" stroke="#334155" stroke-width="2"/><path d="M100 42L157 75" stroke="#fb8b8b" stroke-width="5"/><path d="M100 42L157 141" stroke="#fb8b8b" stroke-width="5"/><path d="M100 42L100 174" stroke="#fb8b8b" stroke-width="5"/><path d="M100 42L43 141" stroke="#fb8b8b" stroke-width="5"/><path d="M100 42L43 75" stroke="#fb8b8b" stroke-width="5"/><circle cx="100" cy="42" r="15" fill="#facc15"/><circle cx="157" cy="75" r="11" fill="#e6edf3"/><circle cx="157" cy="141" r="11" fill="#e6edf3"/><circle cx="100" cy="174" r="11" fill="#e6edf3"/><circle cx="43" cy="141" r="11" fill="#e6edf3"/><circle cx="43" cy="75" r="11" fill="#e6edf3"/><path d="M300 42L357 75" stroke="#34d399" stroke-width="3"/><path d="M357 75L357 141" stroke="#34d399" stroke-width="5"/><path d="M357 141L243 141" stroke="#34d399" stroke-width="4"/><path d="M300 174L243 75" stroke="#34d399" stroke-width="5"/><path d="M243 141L243 75" stroke="#34d399" stroke-width="3"/><path d="M357 75L243 141" stroke="#34d399" stroke-width="3"/><path d="M300 42L300 174" stroke="#34d399" stroke-width="2"/><path d="M357 141L300 174" stroke="#34d399" stroke-width="3"/><circle cx="300" cy="42" r="15" fill="#facc15"/><circle cx="357" cy="75" r="11" fill="#e6edf3"/><circle cx="357" cy="141" r="11" fill="#e6edf3"/><circle cx="300" cy="174" r="11" fill="#e6edf3"/><circle cx="243" cy="141" r="11" fill="#e6edf3"/><circle cx="243" cy="75" r="11" fill="#e6edf3"/><text x="100" y="214" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">prestação de contas</text><text x="300" y="214" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">conversa</text><text x="100" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">tudo passa por um</text><text x="300" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">as falas se cruzam</text><circle cx="140" cy="256" r="6" fill="#facc15"/><text x="154" y="261" font-size="15" fill="#facc15" text-anchor="start">quem conduz</text></svg>
```

### Revisão: isso resolve o problema de alguém?
O guia chama a revisão de sessão de trabalho e pede que o time evite limitá-la a uma apresentação. Pessoas de fora examinam o resultado e o que mudou no ambiente, e o grupo decide o que fazer a seguir [@guia2020]. Ela também não é um portão: o incremento pode ser entregue antes.

Nos treze casos que originaram a teoria de Verwijs e Russo, alguns times nunca convidavam ninguém de fora. Entre os que convidavam, a forma variava: em uns, as pessoas mexiam no produto; em outros, assistiam sentadas [@verwijs2023, p. 11; @verwijs2023, p. 13]. A diferença entre assistir e mexer é a diferença entre $p$ baixo e $p$ alto do nosso modelo.

**Sinal de alerta:** a revisão termina com aplauso e a lista do produto fica idêntica.

### Retrospectiva: o que mudamos no nosso jeito?
Ela fecha a sprint e examina pessoas, interações, processo, ferramentas e a definição de pronto. As melhorias mais úteis são tratadas o quanto antes [@guia2020]. Há uma aula inteira sobre isso, [aula:retro]. Aqui cabe só o que a liga aos outros eventos.

Em sua tese sobre três times, Orla McHugh viu que a revisão com retrospectiva era a mais fraca das três práticas que estudou. O proveito era quase nulo em um time que trabalhava junto havia dois anos e pouco identificava a melhorar [@mchugh2011, p. 271; @mchugh2011, p. 276]. Em outro, a presença da gerência e do cliente fazia as pessoas falarem menos [@mchugh2011, p. 277]. São três casos, e ela observou a versão da época, em que revisão e retrospectiva vinham juntas. O achado explica por que hoje são dois eventos com públicos diferentes: examinar o produto pede gente de fora; examinar o próprio trabalho pede portas fechadas.

**Sinal de alerta:** o mesmo problema aparece pela terceira vez, com outras palavras.

## Com o time espalhado, o lugar passa a fazer parte do evento
O guia recomenda o mesmo horário e o mesmo lugar para reduzir a complexidade [@guia2020]. Foi escrito em 2020, e muitos times trabalham hoje parte em casa e parte no escritório. O que se faz com a recomendação?

Sporsem e Moe acompanharam por três meses dois times da empresa pública que cuida dos dados do transporte na Noruega. As pessoas escolhiam onde trabalhar, e os times inverteram o costume [@sporsem2022, p. 4-7]:

- tarefas mal definidas, que pedem conversa a toda hora, ficavam para os dias no escritório;
- tarefas que pedem concentração ficavam para casa;
- **reuniões grandes e retrospectivas passaram a ser só virtuais**, porque assim todos participavam, inclusive quem estava com filho doente, e o quadro já ficava registrado;
- a conversa de quinze segundos foi a maior perda. Um dos times a recuperou com salas virtuais abertas, em que dava para ver quem estava com quem.

São oito entrevistas, em uma organização com muita liberdade para os times. A lição que se pode tirar é de método. Eles não perguntaram "presencial ou remoto?". Perguntaram, para cada tipo de encontro, o que ele precisa: troca rápida, voz igual para todos ou registro.

Aplicada aos eventos, a pergunta dá respostas diferentes. A revisão ganha quando a pessoa mexe no produto onde o usa de verdade, seja na recepção do posto, seja no celular de casa. A retrospectiva ganha com voz igual, o que favorece todo mundo na mesma condição: todos na sala ou todos na tela. A mistura, com cinco na sala e dois na parede, costuma calar os dois. Esta última frase é experiência comum, e não resultado do estudo.

## A ordem dos eventos é parte do desenho
Os quatro eventos fecham dois ciclos. A revisão alimenta o planejamento com o que se aprendeu **sobre o produto**. A retrospectiva o alimenta com o que se aprendeu **sobre o time**. Trocar as duas de lugar faz o time discutir o próprio jeito sem saber se o resultado serviu. Pular uma delas deixa um dos ciclos aberto.

Chris Argyris distinguia corrigir a ação de questionar a regra que levou a ela. Verwijs e Russo usam essa distinção para ler as retrospectivas [@verwijs2023, p. 16]. Aplicada à nossa prefeitura: "vamos pedir a liberação mais cedo" corrige a ação. "Por que uma mensagem de texto precisa de liberação de outra secretaria?" questiona a regra. A segunda pergunta costuma sair do alcance do time, e aí entra o apoio da gestão.

## O Scrum é também um sistema de controle, exercido pelo grupo
Quem apresenta o Scrum como liberdade e quem o apresenta como vigilância descrevem o mesmo mecanismo por lados opostos. A teoria do controle nas organizações dá nome a ele: **controle de clã**, em que os valores e a pressão do próprio grupo regulam a conduta, no lugar da ordem da chefia. McHugh concluiu que planejamento, reunião diária e revisão favoreciam esse tipo de controle nos três times: identidade, compromisso, lealdade, normas em comum [@mchugh2011, p. 268-279].

Ela viu influências quase sempre positivas, e registrou que as mesmas práticas poderiam ser usadas de forma negativa [@mchugh2011, p. 278]. Também observou pessoas que faziam hora extra por conta própria para cumprir as tarefas do dia [@mchugh2011, p. 272]. A autora lê isso como sinal de compromisso. A leitura desta aula acrescenta uma pergunta: quem protege a pessoa de seu próprio compromisso? Um quadro visível, uma promessa diária e colegas gentis podem apertar mais que um chefe. O ritmo sustentável, que o guia menciona, precisa de alguém que o defenda em voz alta.

# quebre
## O evento existe, a mudança não: três retratos do mesmo defeito
A diária do exemplo tinha hora, gente e quadro. Faltava o conjunto do que pode mudar. O defeito aparece nos outros eventos com outras roupas.

| Evento | Como ele fica quando perde o propósito | Pergunta que o revela |
|---|---|---|
| Planejamento | A gerência traz a lista pronta e o time confirma | O time já recusou algum item? |
| Revisão | Demonstração ensaiada, aplauso, foto | Que item mudou de lugar na lista depois da última? |
| Retrospectiva | Três colunas de papéis coloridos, sem dono | Qual combinado da anterior foi cumprido? |

Masood e colegas documentam o primeiro caso como desvio claro: em dois times observados, quem decidia o que e quanto entregar era o Product Owner, uma consultoria de negócio ou a gerência de projeto [@masood2020, p. 11].

Repare que nenhum deles se resolve com treinamento sobre "como fazer". As pessoas sabem conduzir a reunião. Falta a autoridade para que ela tenha consequência.

## Quando a Scrum Master também é a gerente do projeto
Uma situação comum merece análise própria. Noll e colegas revisaram 33 estudos e acompanharam por mais de um ano um time espalhado por quatro países, em cerca de 200 cerimônias. Encontraram dez atividades feitas por Scrum Masters. Só três são as tradicionais do papel: facilitar o processo, facilitar os eventos e remover impedimentos. Nove de quinze artigos que falavam de acúmulo relatavam alguma função de gestão somada a ele [@noll2017, p. 8-10].

No time estudado, a pessoa era Scrum Master e gerente do projeto, com contrato, orçamento e prazo definidos. Ela descreveu o acúmulo como algo muito difícil: de um lado, o time que se organiza; do outro, o cliente que quer saber a data de tudo [@noll2017, p. 10].

A teoria da agência ajuda a ver por quê. Quem responde por uma data tem interesse em ouvir que ela será cumprida. Quem facilita precisa ouvir que não será. A mesma pessoa não consegue premiar a má notícia de manhã e ser cobrada por ela à tarde. O time percebe, e passa a filtrar o que conta.

Os autores levantam uma hipótese: a antiga gerência de projeto se encaixaria melhor como Product Owner do que como Scrum Master. Dizem com clareza que se trata de proposta, tirada de um só time, a ser testada [@noll2017, p. 12]. Se na sua organização o acúmulo é inevitável, reduza o dano: outra pessoa conduz a reunião diária, e a retrospectiva acontece sem quem avalia desempenho.

## A má notícia tem preço, e a conta explica o silêncio
Dá para modelar por que as pessoas calam na reunião diária. Suponha que Davi saiba de um problema. Se contar, recebe ajuda com chance $h$, e a ajuda vale $G$ para ele. E sofre uma penalidade com chance $s$, de tamanho $L$: uma bronca, uma marca na avaliação. Se calar, o problema aparece mais tarde com chance $r$, e aí custa $L'$. Falar compensa quando

$$ hG - sL > -rL' $$

A fórmula é da aula e simplifica muito. Ela serve para ver onde mexer. Com números inventados: $G = 4$, $L = 10$, $L' = 12$, $h = 0{,}5$, $s = 0{,}3$ e $r = 0{,}2$. Falar vale $2 - 3 = -1$, e calar vale $-2{,}4$. Davi fala, por pouco.

- Se quem conduz a reunião também avalia desempenho, $s$ sobe. Com $s = 0{,}5$, falar vale $-3$: Davi se cala.
- Se a ajuda nunca vem, $h$ cai a zero. Falar vale $-3$ mesmo com a penalidade original, e ele se cala do mesmo jeito.
- Se os problemas escondidos são descobertos com frequência ($r = 0{,}5$), calar vale $-6$, e ele volta a falar, com medo. É o modelo da vigilância. Funciona na conta e cobra um preço que ela não mostra.

A segunda linha é a que mais se esquece. Um time gentil, sem punição nenhuma, também silencia quando relatar impedimento não leva a nada. "Ninguém é punido aqui" não garante conversa franca. "Quando alguém relata, algo acontece até amanhã" garante muito mais, e está ao alcance de quem conduz.

## A mesma reunião diária, com e sem a diretora
Uma editora fictícia de livros escolares tem um time de nove pessoas na edição digital. Desde janeiro, Valéria, diretora de operações, assiste à reunião diária. Fica no canto, com o celular, e quase não fala. Eis um trecho de uma terça-feira.

*Joel: "Ontem fechei o capítulo 4. Hoje sigo no 5. Sem impedimento."*
*Benedita: "Ontem, gabaritos. Hoje, gabaritos. Sem impedimento."*
*Valéria: "O 5 sai na quinta?"*
*Joel: "Sai."*

Na semana seguinte, Valéria viaja.

*Benedita: "O gabarito do 4 está errado em duas questões. Preciso de alguém de matemática."*
*Joel: "Então o 5 não sai na quinta, porque usa a mesma tabela. Largo o 5 e olho isso com você."*

Ícaro, que faz o papel de Scrum Master, contou os impedimentos ditos em voz alta. Em dez reuniões com Valéria, dois. Em dez sem ela, nove. Números inventados, e pequenos: as semanas também eram diferentes. Mesmo assim, ele tinha algo melhor que uma impressão.

A saída que parece evidente está no guia: a reunião é de quem desenvolve. Ícaro poderia pedir que Valéria não fosse mais. Antes, perguntou por que ela ia. "Em outubro, mandamos um livro a 300 escolas sem a última página do gabarito. Todos aqui sabiam, e eu soube por uma professora. Esta reunião é o único lugar em que eu ouço alguma coisa." Ela não ia para vigiar. Ia porque nenhuma outra porta estava aberta, e a presença dela estava fechando aquela.

O time também tinha a sua parte. Em outubro, Benedita contou a Joel sobre a página, e Joel achou que Ícaro tinha avisado. Ninguém mentiu. Cada pessoa supôs que o recado era de outra. Tirar Valéria da sala deixaria essa falha intacta, e agora sem testemunha.

Havia três arranjos possíveis, e todos perdiam alguma coisa.

**Ela sai, e pronto.** O time volta a falar entre si amanhã. Valéria volta a não saber, e na próxima surpresa entra de novo, com menos paciência.

**Ela fica e não pergunta nada.** Custa menos orgulho a todos. Mas Joel não dizia "sai" por causa da pergunta. Dizia porque ela decide a renovação do contrato dele.

**Ela troca a reunião por outra porta.** Duas vezes por semana, dez minutos com quem estiver com o maior risco na mão, e não sempre com Ícaro. Uma regra anda junto: risco que mexe com data ou com escola chega a ela no mesmo dia, por escrito, sem nome de culpado. E, na revisão da sprint, ela é convidada com lugar e voz.

Combinaram a terceira, por seis semanas. Na segunda delas, um atraso com o fornecedor de fontes chegou a Valéria um dia depois do que teria chegado se ela estivesse na sala. Ela reclamou, e estava certa. A regra do mesmo dia passou a valer também para Ícaro, que tinha guardado o recado "para confirmar melhor".

::: exercicio Convidar alguém a sair da sala
Você conduz a reunião diária, e quem avalia o time assiste a ela todos os dias. Escreva as três primeiras frases da conversa com essa pessoa, em particular. Depois descreva a porta que você abrirá em troca: o que passa por ela, em quanto tempo e o que acontece com quem traz a notícia.
:::
::: solucao
Uma abertura: "Queria entender o que você precisa ouvir e só ouve ali. Contei os impedimentos: aparecem mais quando nenhum de nós está sendo avaliado na hora, e isso vale para mim também. Posso propor outro jeito de você saber antes, para testarmos por seis semanas?" A porta: risco de data ou de cliente, no mesmo dia, em três linhas; a resposta dela começa por "o que você precisa?".

**Correção, de 0 a 5.** Pergunta o que a pessoa procura antes de pedir que saia (1). Traz um fato, e diz o limite dele (1). Não acusa ninguém de vigiar (1). A porta tem prazo e conteúdo definidos (1). Diz como será recebida a má notícia, que é o que decide se a porta será usada (1).
:::

**O estudo mais próximo desta cena.** Stray, Sjøberg e Dybå acompanharam 12 times de três empresas, na Malásia, na Noruega, na Polônia e no Reino Unido. Entrevistaram 60 pessoas e observaram 79 reuniões diárias. O que mais alimentava a má vontade era relatar a situação à gerência, junto com a frequência e a duração excessivas. O que mais alimentava a boa vontade era partilhar informação com o time e resolver problemas [@stray2016]. Lemos o resumo. O estudo fala de atitudes, e não de resultado: não prova que o time de Ícaro entregaria mais sem Valéria. E cabe um contraponto da aula. Uma gerente que aparece uma vez, pergunta "o que está parado?" e resolve na mesma manhã pode ser a melhor visita do mês. O que muda a reunião é quem fala para quem, e o que se espera ouvir.

**Um degrau acima.** Quem é principal lê a diária como um sintoma do sistema de avisos. Se a direção precisa entrar em uma reunião de quinze minutos para saber de um risco, o canal formal já morreu. Uma diretora no lugar de Valéria se pergunta há quanto tempo só recebe a palavra "sai". Ela ensinou essa resposta em outubro, quando perguntou "por que ninguém me disse?" diante de todos e não perguntou, em particular, o que teria acontecido a quem dissesse. A diferença entre mostrar o trabalho a quem o faz e a quem o avalia continua em [aula:kanban].

## A teoria mais citada sobre times Scrum, e quanto ela aguenta
Verwijs e Russo fizeram treze estudos de caso, tiraram deles um modelo e o testaram com questionários de 4.940 pessoas em 1.978 times. Cinco fatores explicariam a eficácia: capacidade de resposta, cuidado com quem tem interesse no produto, melhoria contínua, autonomia e apoio da gestão [@verwijs2023].

Os caminhos do modelo contam uma história com sentido. O apoio da gestão se liga à autonomia (coeficiente padronizado de 0,43), a autonomia à melhoria contínua (0,66), a melhoria ao cuidado com o interessado (0,55), e esse cuidado à eficácia (0,51). Já o apoio da gestão **não** se ligou de forma direta à capacidade de resposta [@verwijs2023, p. 30]. Em português corrente: a gestão ajuda quando devolve decisões ao time, e não quando pede mais entregas.

Agora, os limites. O artigo declara vários, e a leitura das tabelas mostra outros.

- **Uma foto, e não um filme.** Os dados são de um momento só. Os autores dizem que não permitem conclusão causal [@verwijs2023, p. 33].
- **A mesma pessoa responde sobre causa e efeito.** A satisfação de quem usa foi informada por integrantes do time. Os autores reconhecem o risco do efeito de halo [@verwijs2023, p. 35].
- **Quase sempre uma voz por time.** A tabela da amostra mostra que 69,1% dos times tinham **um** respondente [@verwijs2023, p. 28]. O modelo fala de times, e na maior parte dos casos mediu a visão de uma pessoa sobre o time. Uma em cada quatro respostas veio de Scrum Masters.
- **A escala sobre revisão é a mais frágil.** Ela tem duas perguntas e a menor confiabilidade entre as do modelo, 0,69 [@verwijs2023, p. 26]. Justamente o evento que esta aula mais valoriza é o que o estudo mede pior.
- **Quem responde se interessa pelo tema.** A divulgação foi em canais sobre Scrum, com relatório de presente.

Um mundo inventado mostra o tamanho do segundo problema. Nele, entregar rápido e satisfazer quem usa são **independentes**. O que varia é quem avalia: a mesma pessoa, cujo humor colore as duas notas, ou pessoas diferentes.

| Quem avalia | O que as duas notas têm em comum | Correlação |
|---|---|---|
| A mesma pessoa | O humor dela, com peso 0,7 nas duas | 0,33 |
| Pessoas diferentes | Nada | 0 |

A conta da primeira linha cabe no papel. Cada nota soma uma parte verdadeira, com variância 1, e o humor, com peso 0,7.

1. A variância de cada nota é $1 + 0{,}7^2 = 1{,}49$.
2. As duas só têm o humor em comum. A covariância é $0{,}7^2 = 0{,}49$.
3. A correlação é $0{,}49 / 1{,}49 = 0{,}33$.

Um sorteio de 20 mil times inventados, feito para esta aula, deu 0,33 e 0,01.

Um humor de peso 0,7 cria, do nada, uma correlação de 0,33. Os autores controlaram parte disso com uma escala de desejabilidade social, então o número não se aplica direto ao estudo deles. Ele mostra por que a pesquisa seguinte precisa ouvir quem usa. Os próprios autores recomendam isso, e em um trabalho posterior ouviram 1.841 interessados de 529 times [@verwijsescala].

**Como usar a teoria, então?** Como mapa de conversa. "Qual dos cinco fatores nos segura?" é uma boa pergunta. "Subimos nossa nota de autonomia, logo vamos entregar mais" é um passo que o estudo não autoriza.

## O que o time acha que quem usa acha
Os mesmos autores fizeram depois o teste que faltava. Em um estudo com 4.013 times, 529 deles tiveram também a avaliação direta de quem recebe o trabalho. A correlação entre a satisfação **imaginada** pelo time e a **relatada** por essas pessoas ficou entre 0,35 e 0,42 [@verwijsescala, p. 26].

Eleve ao quadrado para ter a parte da variação em comum: de 12% a 18%. O time tem alguma noção, e ela é fraca. As duas perguntas não eram idênticas, o que puxa a correlação para baixo, e foram os próprios times que convidaram quem os avaliaria, o que talvez a puxe para cima. Mesmo com essa folga, a consequência para a revisão é direta. Um time que revisa sozinho examina um retrato impreciso de quem usa, e o examina com confiança.

O estudo tem outro achado que serve a esta aula. Ele comparava jeitos de organizar muitos times, tema da [aula:escalaagil], e quase não viu diferença entre eles. Ao explicar o resultado, os autores contam o que observaram informalmente [@verwijsescala, p. 22]:

- times que chamavam de interessado um cargo interno, como a gerência do projeto, que também não falava com quem usa;
- lugares em que se chamava de entrega a publicação em um ambiente de teste, enquanto o uso de verdade acontecia uma vez por ano.

É desacoplamento de vocabulário. As palavras do guia estão todas lá, e cada uma foi trocada por algo mais cômodo. Por isso, antes de discutir se a revisão funciona, acorde o significado de três termos em voz alta: **quem** é o interessado, **onde** o incremento precisa estar para contar como entregue e **o que** conta como pronto, que é o tema da [aula:dod]. Se a resposta à primeira pergunta é alguém que nunca toca no produto, você achou o conserto mais barato desta aula.

## Falar sem medo se associa ao desempenho, e refletir não explicou o resto
Todo evento do Scrum supõe que alguém dirá a má notícia. Buvik e Tkalich testaram essa peça com 236 pessoas em 43 times noruegueses. Times com mais autonomia relatavam mais segurança psicológica (0,35), e a segurança se ligava ao desempenho (0,42). O caminho que parecia mais natural, em que a segurança faria o time refletir mais e a reflexão melhoraria o desempenho, **não** se confirmou [@buvik2022, p. 7].

É um resultado que pede humildade a quem vende retrospectiva como motor de tudo. O estudo tem 43 times, um país e autoavaliação, e pode não ter tido força para detectar um efeito pequeno. Mesmo assim, a hipótese mais repetida foi testada e não passou.

## Outra área mediu o ganho de parar para refletir, e o efeito é grande
Antes de descartar a reflexão, vale olhar onde ela foi medida com mais cuidado. As forças armadas, a aviação e a medicina usam conversas de revisão depois da ação há décadas. Tannenbaum e Cerasoli reuniram 46 amostras, com 2.136 participantes, em uma metanálise. Em média, a conversa estruturada melhorou o desempenho em cerca de 25% em relação ao grupo de comparação, com efeito padronizado de 0,67. O resultado foi parecido para times e indivíduos, em simulação e em trabalho real [@tannenbaum2013].

Como conciliar isso com o caminho que Buvik e Tkalich não confirmaram? Quatro diferenças ajudam:

- **O que se mede.** Na metanálise, muitas tarefas têm resultado observável logo depois. Em software, o desempenho foi a opinião do próprio time.
- **A distância entre refletir e agir.** Depois de um voo simulado vem outro voo parecido. Depois de uma sprint vem trabalho diferente, e a lição pode não ter onde ser usada.
- **O foco.** Os autores apontam que o ganho cresce quando a conversa, o objetivo e a medida estão alinhados. Uma retrospectiva sobre "como nos sentimos" não deveria melhorar o tempo de entrega, e isso não é defeito dela.
- **O que se comparou.** Ter ou não ter a conversa é uma pergunta. Refletir mais ou menos, entre times que já refletem, é outra.

A leitura da aula: a revisão estruturada tem apoio sólido como **ferramenta de aprendizado sobre uma tarefa que se repete**. O Scrum aposta que isso vale também para trabalho que não se repete. A aposta é razoável, e continua sendo aposta. O modo de aumentar a chance está nos achados acima: escolha algo que voltará a acontecer na próxima sprint, combine uma mudança observável e olhe a medida que corresponde a ela.

## Muitos prazos pequenos podem aliviar ou somar
A sprint troca um grande prazo final por vários pequenos. Isso protege ou cansa? A revisão de Kuutila e colegas, com 102 trabalhos sobre pressão de tempo em software, dá elementos para os dois lados.

A favor: com ciclos curtos existe uma pressão baixa e constante, sem a massa de trabalho do fim. Há estudos que relatam menos hora extra depois da chegada do Scrum, e experimentos da psicologia em que prazos intermediários melhoraram o resultado e o uso do tempo [@kuutila2020, p. 30; @kuutila2020, p. 51]. Combina com o achado de Lieberum sobre o tempo marcado.

Contra: a maior parte dos estudos de boa qualidade mostra que, sob pressão, a produtividade sobe e a qualidade cai [@kuutila2020, p. 1]. Se a cada duas semanas a meta é apertada, a queda se repete 26 vezes por ano, e o time paga os juros na forma de retrabalho.

O que decide entre os dois é uma regra que o guia enuncia e quase ninguém verifica: durante a sprint, a qualidade não diminui [@guia2020]. Ela transforma a pressão em corte de escopo, e não de cuidado. Um jeito simples de conferir é contar, nos últimos três ciclos, quantas vezes o time **tirou um item** e quantas vezes **pulou um teste ou uma revisão** para fechar a sprint. Se a segunda contagem for maior, os prazos pequenos estão se somando ao grande, em vez de substituí-lo.

## Os primeiros meses apertam, e isso é previsível
Uma dissertação de 2015 na PUCRS acompanhou times durante a adoção do Scrum e mediu dois aspectos do trabalho: quanto é exigido da pessoa e quanto controle ela tem sobre o que faz. Confirmou um período inicial em que a exigência **sobe** e o controle **cai**, enquanto se desaprende o jeito antigo [@audy2015].

Ser mais exigido e decidir menos é uma combinação ruim para quem trabalha, e a ironia é que ela aparece no começo de um método que promete autonomia. A consequência prática é de calendário: não julgue o Scrum pelas três primeiras sprints, não comece no mês de maior entrega e reduza a carga combinada no início.

## No setor público brasileiro, a primeira pergunta é quem ocupa cada papel
Em contratos de software do governo federal, a norma vigente admite pagar um valor fixo por sprint executada, vinculado a níveis mínimos de serviço, e prefere metodologia ágil (o texto e as ressalvas estão em [aula:agil]) [@portaria750]. Isso põe as responsabilidades do Scrum dos dois lados de um contrato.

O Product Owner precisa ser do órgão, porque decide valor público. Os Developers são da empresa. E o levantamento do Tribunal de Contas da União já apontava, entre os riscos, a falta de dedicação ou de conhecimento da pessoa indicada pela área de negócio, a dependência excessiva da visão dela e o início de um ciclo sem que o anterior tenha sido validado [@tcu2013]. São falhas de papel e de revisão, descritas por auditores.

Silva e Souza Neto pesquisaram os riscos dessa contratação com questionário e grupo de discussão, e concluíram que contratar desenvolvimento com Scrum é possível, apesar de poucos instrumentos legais específicos à época [@silva2015]. O estudo é anterior à norma atual. Quem for contratar deve partir do texto em vigor e da orientação jurídica do órgão.

## Dois casos brasileiros mostram o que acontece quando falta uma peça
**Falta a dona do produto.** Ana Paula dos Reis Lima estudou, em dissertação na USP de São Carlos, projetos de uma mesma organização em que o Product Owner não existia ou participava pouco. As tarefas dele não sumiram: migraram. Quem mais as recebeu foi a pessoa com o papel de Scrum Master, com 35% a 47% delas, além das próprias [@lima2022, p. 61]. Cada time resolveu a falta de um jeito, sem registrar a solução para o seguinte.

Três achados dela contrariam a intuição. O Product Owner **pouco presente** pareceu pior do que nenhum: com o ausente, o time redistribui; com o meio presente, espera [@lima2022, p. 61]. Algumas tarefas ficaram sem ninguém, e entre elas estava cuidar do envolvimento de quem usa [@lima2022, p. 62]. E cancelar uma sprint ficou mais difícil, porque só essa pessoa tem autoridade para isso [@lima2022, p. 63]. Mesmo assim, os projetos tiveram sucesso aos olhos dos clientes [@lima2022, p. 13]. A autora conta poucos projetos, de uma organização, e trata suas explicações como hipóteses. O caso avisa contra os dois exageros: nem a falta condena o projeto, nem ela sai de graça.

**Falta o projeto.** Laura Carneiro estudou, em dissertação na UFPE, uma gerência administrativa de uma empresa pública federal que aplicou o Scrum à rotina do setor. Ali o gerente é o Product Owner, participa das reuniões diárias e ajuda a distribuir tarefas; há atividades fora do plano entrando no meio da sprint; e não se registram as melhorias da retrospectiva [@carneiro2018, p. 66]. A entrega no prazo ficou em 78,57%, e a aderência ao planejado, em 53,33% [@carneiro2018, p. 67-68].

Um purista diria que aquilo não é Scrum. A dissertação relata ganhos em planejamento, transparência e participação da equipe [@carneiro2018, p. 6]. Pela conta de Masood, algumas dessas mudanças têm motivo declarado, o que as torna contextuais. Pela lente desta aula, a pergunta seria outra. Se quase metade do trabalho planejado cede lugar ao imprevisto, o planejamento de sprint examina a coisa errada, e um fluxo contínuo talvez servisse melhor àquele setor. E sem registro da retrospectiva, o ciclo sobre o jeito de trabalhar fica aberto. O estudo não testou essa alternativa.

## Quando não usar Scrum
- **O trabalho chega sem previsão e sai no mesmo dia.** Plantão e suporte pedem fluxo contínuo ([aula:kanban]).
- **Não há quem decida valor.** Sem uma pessoa com autoridade sobre a lista, a revisão não tem consequência, e $a$ é zero.
- **O caminho é conhecido e repetido.** Se a caixa-preta é transparente, um processo definido é mais barato.
- **O escopo está travado por contrato e ninguém vai mexer.** Resolva o contrato antes. O Scrum só vai mostrar, a cada quinzena, o que já se sabe.
- **O time tem duas ou três pessoas que conversam o dia inteiro.** Parte dos eventos vira formalidade. Mantenha a revisão com gente de fora.

# agora
## Para segunda-feira: um cartão por evento
Cole o cartão no convite de cada evento. Ele obriga a dizer, antes de começar, o que pode mudar. O exemplo está preenchido com a revisão do time da prefeitura.

| Campo | Revisão da sprint 7, time de marcação |
|---|---|
| Pergunta | Quem perdeu a consulta consegue remarcar sozinho? |
| O que vamos examinar | O aplicativo em uso, na mão de duas recepcionistas e um paciente |
| O que pode mudar hoje | A ordem da lista, a meta do próximo ciclo, a decisão de abrir para mais três postos |
| O que **não** pode mudar hoje, e quem pode | A regra de prazo mínimo para remarcar: Secretaria de Saúde |
| Teto | 2 horas |
| O que mudou (preencher no fim) | Horário antigo volta para a lista: foi para o topo |

A quarta linha é a mais valiosa. Ela diz a quem está na sala o limite da própria autoridade, e diz a quem está fora o que o time espera dela. Se a última linha ficar vazia três vezes seguidas, pergunte em ordem: o time não percebe ($p$ baixo) ou não pode mudar ($a$ baixo)? O remédio do primeiro caso é trazer gente que usa. O do segundo é uma conversa com quem decide.

Para a reunião diária, peça a uma pessoa de outro time que desenhe, durante uma reunião, quem fala com quem. É a técnica que Stray e colegas recomendam a quem quer se enxergar [@stray2018, p. 10]. Mostre o desenho sem comentário e pergunte o que o time vê.

**Quando não usar.** Se o cartão for cobrado por alguém de fora, vira mais um formulário. Ele é do time.

## As quatro primeiras sprints, uma mudança de cada vez
Quem adota tudo no mesmo dia não descobre o que ajudou. Este roteiro muda uma coisa por sprint e diz o que olhar. Ele é uma sugestão da aula, apoiada nos estudos citados.

1. **Sprint 1: a meta.** Escreva uma frase sobre o que alguém de fora conseguirá fazer. Reduza a carga combinada em um terço: a exigência sobe no começo, como mostrou a dissertação da PUCRS. Olhe: a meta ajudou a recusar algum pedido?
2. **Sprint 2: a revisão com gente de fora.** Convide duas pessoas que usam o produto e deixe que elas mexam, sem apresentação. Olhe: algum item mudou de lugar na lista?
3. **Sprint 3: a reunião diária sem "ontem".** Comece pelo que ameaça a meta e reveze quem conduz. Olhe: quem falou com quem, e que impedimento saiu do caminho até o dia seguinte?
4. **Sprint 4: a retrospectiva com um dono e uma data.** Um experimento só, sobre algo que vai se repetir. Olhe: o que foi combinado na anterior aconteceu?

No fim da quarta, junte as respostas em uma página e decida em grupo o que fica. Se nenhuma das quatro mudou nada, não acrescente práticas. Leve a página a quem tem autoridade sobre escopo, prazo e prioridades, porque o que falta provavelmente está lá.

## Exercícios
::: exercicio 1. Básico: que evento é este?
Diga a que evento cada fala pertence e o que pode mudar por causa dela: (a) "a paciente procurou o botão no lugar errado"; (b) "se eu ajudar você hoje, a meta ainda dá"; (c) "pedimos liberação tarde pela segunda vez"; (d) "por que esta sprint valeria o esforço?".
:::
::: solucao
(a) Revisão: muda a lista do produto. (b) Reunião diária: muda o plano do dia. (c) Retrospectiva: muda o jeito de pedir liberação, ou a regra que a exige. (d) Planejamento: muda a meta. Se (a) aparecer na reunião diária, anote e marque a conversa; a informação chegou mais cedo, e isso é bom.
:::
::: exercicio 2. Intermediário: o teto para três semanas
Calcule, na proporção, o teto de cada evento para uma sprint de três semanas, com 15 dias de 8 horas, e a fração do tempo.
:::
::: solucao
Planejamento, $8 \cdot 3/4 = 6$ horas. Revisão, 3 horas. Retrospectiva, 2,25 horas. Reuniões diárias, $15 \cdot 0{,}25 = 3{,}75$ horas. Total de 15 horas em 120: de novo 12,5%. A fração não muda porque dividimos tudo na proporção. A proporção é costume, e o guia só diz que os eventos de sprints menores costumam ser mais curtos.
:::
::: exercicio 3. Intermediário: encurtar ou melhorar?
Um time faz sprints de 20 dias, e a revisão corrige um erro com chance de 25%. Ele pode (A) passar a sprints de 10 dias, mantendo a revisão, ou (B) manter os 20 dias e trazer pessoas que usam o produto, subindo a chance para 75%. Compare as esperas médias. O que mais pesa na escolha?
:::
::: solucao
Hoje, $20 \cdot (4 - 0{,}5) = 70$ dias. Com A, 35 dias. Com B, $20 \cdot (1{,}333 - 0{,}5) \approx 16{,}7$ dias. B vence por mais que o dobro. Pesam também o custo: A dobra os eventos; B pede tempo de pessoas de fora, que talvez tenha de ser pago. E o risco: trazer gente que usa só eleva $q$ se a lista puder mudar. Dá para fazer B primeiro e A depois.
:::
::: exercicio 4. Avançado: dois canais de descoberta
Além da revisão, com $q = 0{,}5$ em sprints de 10 dias, o time cria uma verificação com usuários a cada dia, com chance de 10% de corrigir um erro presente. Supondo independência, estime a espera média com os dois canais. Dica: a cada 10 dias, qual é a chance de o erro escapar de tudo?
:::
::: solucao
Só com a verificação diária, a espera seria de 9,5 dias. Em um ciclo de 10 dias, o erro escapa das dez verificações com chance $0{,}9^{10} \approx 0{,}349$ e da revisão com chance 0,5; escapa de tudo com 0,174.

Para a média, some a chance de o erro ainda estar vivo ao longo do tempo. Conte um ciclo a partir de uma revisão: durante o dia $j$, a chance de estar vivo é $0{,}9^{j-1}$, e a soma dos dez dias é $(1 - 0{,}349)/0{,}1 \approx 6{,}51$ dias. Um erro que nasce logo depois de uma revisão espera, então, $6{,}51/(1 - 0{,}174) \approx 7{,}9$ dias. Para um erro que nasce em um momento qualquer, o número é menor: 6,0 dias, em média, por simulação. O segundo canal corta a espera de 15 dias para perto de 6, sem mexer no calendário da sprint.
:::
::: exercicio 5. Avançado: leia a tabela como quem revisa um artigo
Um relatório afirma: "times cuja Scrum Master tem certificação são 0,3 desvio mais eficazes ($n = 900$ times, 70% com um respondente, em geral a própria Scrum Master)". Aponte ao menos três problemas e proponha uma medida melhor.
:::
::: solucao
(1) Quem tem o certificado avalia a própria eficácia: interesse e halo. (2) Com um respondente, não há como saber se o time concorda; seria preciso medir o acordo interno. (3) Organizações que pagam certificação podem ter mais recurso, e isso confunde. (4) Um efeito de 0,3 em uma escala de opinião não diz quanto muda para quem usa.

Medida melhor: tempo entre decisão e uso, tirado do registro de publicação, e satisfação relatada por pessoas de fora, com ao menos três respondentes por time, antes e depois da formação, com sorteio de quem a recebe primeiro.
:::

::: exercicio 6. Avançado: cancelar a sprint
No quinto dia de uma sprint de dez, sai uma norma que torna a meta quase inútil: a chance de o resultado ainda servir caiu de 90% para 20%. Se servir, vale 100 horas de economia para a prefeitura. Continuar custa mais 150 horas de trabalho do time, que poderiam ir para outra meta, com valor esperado de 0,5 hora de economia por hora trabalhada. Cancelar custa 20 horas de replanejamento. O que fazer? E o que os cinco dias já gastos mudam na conta?
:::
::: solucao
Continuar rende $0{,}2 \cdot 100 = 20$ horas. Cancelar libera $150 - 20 = 130$ horas, que rendem $130 \cdot 0{,}5 = 65$. Cancele. Os cinco dias já gastos não entram: eles se foram nos dois caminhos. Vale separar o que ainda serve, porque parte do incremento pode ser aproveitada.

Agora o ponto difícil. A 90% de chance, continuar renderia 90, e valeria a pena ficar. A virada acontece em 65%. O time que não acompanha o ambiente só saberia da norma na revisão. E, pelo guia, só o Product Owner pode cancelar: se essa pessoa não está disponível, a conta certa não serve para nada, como sugere o caso da USP. Combine antes quem a substitui.
:::

::: exercicio 7. De qualificação: o Scrum impecável que não entrega
**O caso, fictício.** Uma empresa de energia tem um time de nove pessoas que cuida do portal de clientes. Há 14 meses ele usa Scrum. Uma auditoria interna deu nota máxima: todos os eventos no horário, com duração dentro do teto, quadro atualizado. Os números:

- sprints de 10 dias; 30 concluídas; em 27, a meta registrada é "entregar os itens da sprint";
- 88% dos itens planejados concluídos, em média;
- revisões com cerca de 12 pessoas, todas da área de tecnologia;
- em 30 revisões, 4 mudaram a ordem da lista;
- a Scrum Master é também a gerente que avalia o desempenho do time;
- nas retrospectivas, "dependência do time de cadastro" apareceu 19 vezes;
- reclamações de clientes sobre a segunda via da conta cresceram 15% no ano;
- a pesquisa interna de clima do time deu 8,4 de 10.

A diretora diz: "o time é o melhor da casa em agilidade. Quero copiar o modelo para outros seis". Escreva um parecer de até duas páginas.
:::
::: solucao
**O diagnóstico que os dados permitem.** Transparência existe; adaptação, quase não. Só 4 de 30 revisões mexeram na lista, então $a$, por esse critério, está perto de 0,13. A meta genérica impede renegociar o escopo: com ela, 88% de conclusão mede disciplina, e não valor. A plateia da revisão é de tecnologia, e o problema que cresce é de quem recebe a conta. A retrospectiva achou a causa 19 vezes e não a tirou do lugar, o que aponta para algo fora do alcance do time.

**O que os dados não permitem.** Culpar o time pelas reclamações: elas podem vir de mudança de tarifa ou de sistema alheio. Confiar no 8,4: a pessoa que avalia desempenho conduz os eventos, e a nota pode refletir cautela. Também não dá para dizer que o Scrum falhou, porque a comparação com antes não existe.

**Recomendação.** Não copiar ainda. Em quatro sprints: (1) trocar a meta por um resultado, como "quem pede a segunda via a recebe em um minuto"; (2) levar à revisão três clientes ou atendentes; (3) separar a função de Scrum Master da avaliação de desempenho; (4) a diretora assume a dependência do time de cadastro, com data. Medir as reclamações sobre a segunda via e quantas revisões mudaram a lista.

**Uma alternativa defensável.** Levar para os outros times só o que já se mostrou útil aqui, como quadro e ritmo, e tratar o resto como hipótese. É mais lento e evita espalhar um defeito.

**O que mudaria a opinião.** Se as reclamações caírem com as quatro mudanças, a cópia faz sentido, com elas incluídas. Se a dependência do cadastro sumir e nada melhorar, o problema é outro.

**Como corrigir.** Dois pontos por ligar a meta genérica à falta de adaptação; dois por notar quem está e quem falta na revisão; dois por tratar o acúmulo de papéis como conflito de interesse sem acusar a pessoa; dois por levar a dependência a quem pode resolvê-la; um por dizer o que não se pode concluir; um por definir o que mudaria a recomendação. Quem propõe só "treinar o time em Scrum" fica com no máximo três.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Trazer pessoas que usam o produto para a revisão aumenta a fração de revisões que mudam a lista?

**Método.** Experimento cruzado em 8 times. Cada um faz três sprints com pessoas de fora e três sem, em ordem sorteada.

**Dado.** Mudanças de ordem na lista nas 48 horas depois da revisão, tiradas da ferramenta; origem de cada mudança; duração do evento.

**Ameaças à validade.** O efeito de trazer gente de fora pode durar além das três sprints e contaminar a fase seguinte. O time pode mudar a lista para agradar à pesquisa, então registre também quantas mudanças foram desfeitas em um mês. Mudar a lista é um passo intermediário: não prova que o produto melhorou.

**Ética.** Quem participa de fora deve ser pago ou ter horas liberadas, e pode dizer que não gostou.

# lembrar
## O que está em disputa hoje
::: debate Seguir o guia à risca ou adaptar?
O guia se declara imutável: pedaços dele não são Scrum [@guia2020]. Masood e colegas, olhando times de verdade, dizem que variar é inevitável e que parte da popularidade do método vem justamente da folga que ele deixa [@masood2020, p. 11]. Stray e colegas vão além e recomendam **quebrar** regras da reunião diária [@stray2018].

As posições respondem a perguntas distintas. Se a questão é o nome, os autores do guia decidem. Se a questão é o que ajuda este time, a regra deve ser tratada como hipótese com motivo conhecido. A posição desta aula: quem não sabe explicar o motivo de uma regra ainda não está em condição de mudá-la, e quem sabe pode.
:::

::: debate A sprint funciona pelo aprendizado ou pela pressão do relógio?
O guia justifica a sprint pelo ciclo de inspeção e adaptação. O experimento de Lieberum e colegas encontrou ganho em uma tarefa sem nada a aprender e sem cliente: o tempo marcado foi suficiente para que as pessoas não se demorassem no começo [@lieberum2022].

Se parte do ganho vem do relógio, duas coisas mudam. O Scrum pode render até onde a adaptação falha, o que explicaria o time de boa aparência que entrega itens e não valor. E o ganho pode ter um custo em desgaste, que o laboratório não mede. Separar os dois mecanismos em times reais é um problema em aberto.
:::

## Três problemas em aberto, e como investigá-los
::: aberto O que faz uma revisão mudar alguma coisa?
A escala mais usada mede a revisão com duas perguntas e tem ali sua menor confiabilidade [@verwijs2023, p. 26]. Nesta busca não encontramos estudo que ligue a composição da sala ao que muda na lista do produto.

*Como investigar:* o experimento cruzado da parte anterior. *Ameaça:* mudar a lista não é o mesmo que acertar.
:::
::: aberto Qual é o efeito do tamanho da sprint em times profissionais?
O estudo brasileiro com estudantes não achou diferença, e seus autores planejam repeti-lo na indústria [@nascimento2022, p. 104].

*Como investigar:* alternar a duração em blocos de seis semanas, com ordem sorteada, medindo a espera entre erro e correção. *Ameaça:* pela conta desta aula, perto do ótimo a curva é achatada; é preciso comparar extremos, como 5 e 20 dias, para ter chance de ver algo.
:::
::: aberto O que acontece com os eventos quando parte do time é software?
Se agentes de inteligência artificial escrevem código entre uma reunião e outra, o avanço pode ser lido no próprio sistema, e a parte da reunião diária que informa a situação perde a razão de ser. A que resolve problema, não. Isto é um raciocínio da aula, a partir da divisão medida por Stray, e não um achado.

*Como investigar:* repetir a codificação das falas em times que usam esses agentes e comparar as proporções. *Ameaça:* os times que adotam primeiro são diferentes dos outros.
:::

## O que faria esta aula mudar de conclusão
A aula sustenta que o propósito do evento, medido pelo que pode mudar, importa mais do que a frequência e a forma. Três achados a contrariariam:

1. times com revisões que nada mudam e resultado, medido por quem usa, igual ao de times com revisões que mudam a lista;
2. evidência em campo de que o tempo marcado, sozinho, explica quase todo o ganho atribuído ao Scrum;
3. sinais de que perguntar "o que mudou?" a cada evento produz mudança por obrigação, com vaivém na lista e gente cansada.

Fica um resumo para levar. Um evento vale pelo que pode mudar no fim dele. A chance de mudar pesa mais que o intervalo entre as chances. E, quando nada muda por muito tempo, a pergunta certa quase nunca é "estamos fazendo direito?", e sim "quem precisa estar aqui, e quem precisa nos deixar decidir?".
