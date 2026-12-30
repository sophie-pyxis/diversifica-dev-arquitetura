# ideia
## O contrato é a parte que fala do dia ruim
Descrever um produto de dados em um dia bom é rápido: estas colunas, neste formato, às seis da manhã. O que distingue um contrato de uma descrição é o resto. O que acontece se os números não baterem? Quem decide? Até quando vale o dado de ontem? E se alguém precisar mudar uma coluna?

::: definicao Contrato de dados
Um contrato de dados entre quem produz e quem consome é um acordo escrito com seis partes:

1. **forma:** campos, tipos e o que identifica cada linha;
2. **sentido:** o que cada campo quer dizer, com unidade, fuso e regra de cálculo;
3. **provas:** testes que cada versão precisa passar antes de ser vista;
4. **prazos:** quando sai, quão velho pode ficar e por quanto tempo é guardado;
5. **resposta:** o que quem consome recebe se uma prova falha, e quem é avisado;
6. **mudança:** quem pode alterar o quê, com que aviso e por quanto tempo o antigo convive com o novo.
:::

A definição é desta aula. As quatro primeiras partes aparecem em quase todo modelo de contrato. As duas últimas são as que costumam faltar, e são as que decidem o que acontece às 7h40 de um dia ruim. Se a banca só ouvir uma coisa sua, que seja a quinta.

## Quatro áreas emprestaram a palavra
"Contrato" chegou aos dados por caminhos diferentes, e cada um trouxe uma ideia que vale conhecer.

**Da programação veio a obrigação dos dois lados.** Bertrand Meyer propôs, em 1992, tratar a chamada de uma rotina como um contrato: quem chama garante uma condição de entrada, e quem é chamado garante uma de saída. Ele parte de uma observação sobre contratos entre pessoas: cada lado espera um ganho e, por causa dele, aceita um dever [@meyer1992, p. 41]. Guarde a primeira metade, porque quase todo contrato de dados a esquece. A consequência para dados é que o consumidor também tem deveres. Se cobrança usa o saldo para uma finalidade que ninguém declarou, a quebra pode ser dela.

**Dos mercados de dados veio a lista do que declarar.** Em 2012, Hong-Linh Truong e colegas argumentaram que quem oferece dados como serviço precisa escrever, em um contrato, as restrições que acompanham o dado, para que possam ser verificadas na hora de escolher e de usar [@truong2012].

**Da prática das empresas veio a interface.** Abel Goedegebuure e colegas leram 114 textos de profissionais sobre malha de dados. Ali o contrato aparece como a face do produto de dados: por onde se acessa, forma, sentido, qualidade e termos de uso [@goedegebuure2024, p. 7]. São textos de quem vende e de quem pratica, e não medições. Um padrão aberto, o ODCS, reúne hoje blocos parecidos: esquema, qualidade, preço, equipe, papéis, nível de serviço e suporte [@bitol2026].

**Da economia veio a má notícia.** Oliver Hart conta que, nos anos 1980, ele e Sanford Grossman partiram de algo que os advogados já sabiam: contratos reais são mal escritos, ambíguos e deixam de fora coisas importantes. A pergunta que mudou a teoria foi quem tem o direito de decidir sobre o que falta [@hart2017, p. 1732]. Se é assim entre empresas com advogados, é assim entre dois times com um arquivo de texto. A pergunta útil deixa de ser "o contrato prevê tudo?" e passa a ser "**quem decide quando acontece o que ele não previu?**".

## Um experimento que mostra onde o contrato acaba
Oleksii Akhmadov e Vladyslav Tkachenko, da Academia de Kyiv-Mohyla, montaram em 2026 uma linha de dados pequena, em um computador, e a submeteram a onze situações, com e sem contrato [@akhmadov2026, p. 167]. O experimento é modesto e muito claro.

| Situação | Sem contrato | Com contrato |
|---|---|---|
| defeito que alguém previu e escreveu | passa | é barrado, sempre |
| defeito que ninguém previu | passa | passa, sempre |
| dado certo que o contrato, desatualizado, não conhecia | passa | é barrado, por engano |

Os números são redondos porque o ambiente é controlado: 900 eventos com defeitos previstos, todos barrados; 300 com defeitos não previstos, nenhum barrado; 150 corretos, com um valor novo de situação, barrados à toa [@akhmadov2026, p. 168]. A equipe avisa que isso confirma o funcionamento das regras, e não uma capacidade geral de achar erros.

A terceira linha é a que menos se espera. O negócio criou uma situação nova, "pendente", ninguém atualizou o contrato, e ele passou a barrar dado bom. **Um contrato parado no tempo é uma fonte de defeito.** Por isso a sexta parte da definição não é burocracia.

## O mesmo saldo, três relógios
Cobrança, risco e finanças leem a mesma linha e precisam de coisas diferentes. Richard Wang e Diane Strong perguntaram a quem usa dados o que é qualidade, em 1996, e organizaram as respostas em quatro grupos. Um deles é o contexto: qualidade só se avalia diante da tarefa [@wang1996].

No crédito, a tarefa tem número escrito em norma. No Brasil, atraso acima de 30 dias é sinal de que o risco de um contrato do primeiro estágio aumentou de forma significativa, com a possibilidade de a instituição provar que esse prazo pode ir até 60. Acima de 90 dias, o ativo é tratado como problemático [@cmn4966, art. 3º e 38]. O que cada estágio faz com a provisão está em [aula:perdaesperada].

Releia agora o campo `atraso` da aula. O contrato C2 tinha 35 dias, e a tabela passou a dizer 5. A cobrança deixou de ligar. E, sem que ninguém ligasse para isso, o risco deixou de ver um contrato que tinha acabado de passar dos 30. **Um campo com a unidade trocada mexe em duas obrigações ao mesmo tempo, e só uma delas reclama.**

## O que fica com as aulas vizinhas
Esta aula defende o caso inteiro diante de quem pergunta. As peças têm lugar próprio.

- Escrever e testar um contrato, com um exemplo pequeno, está em [aula:contrato]. A reação a uma falha, em [aula:gate] e [aula:disjuntordados].
- Ler o registro do banco está em [aula:cdc]. Juntar carga inicial e mudanças sem perder nada, com prova, está em [aula:migrarbanco].
- Por que somas iguais escondem erros, e o que fazer, está em [aula:reconciliar]. Aqui usamos os resultados de lá.
- Dono, uso e fim de vida de um produto de dados estão em [aula:dataproduct]. Os princípios de Basileia, um por um, em [aula:bcbs].
- O roteiro de quarenta e cinco minutos está em [aula:metodosd], e a abertura, em [aula:abrircaso]. O caso vizinho, sobre permissão em um assistente, é [aula:sdrag].

# imagine
## O pão não muda depois de entregue, e o saldo muda
A padaria acerta em três coisas. O combinado existe antes do problema, contar não é pesar, e há um plano para o dia em que o pão vem errado. A plaquinha "de ontem" é a parte mais importante da cena: quem come sabe o que está comendo.

A imagem engana em um ponto. O pão de terça continua sendo o pão de terça. O saldo de terça pode mudar na quinta, quando alguém descobre que um pagamento de terça foi lançado errado. Um produto de dados precisa dizer se corrige o passado e como avisa quem já o usou. Padaria nenhuma tem esse problema.

E ela esconde quantos cafés existem. Com um café só, o padeiro telefona. Com trinta, ninguém sabe de cor quem usa o quê, e mudar a receita vira um projeto. O contrato existe por causa dos trinta.

# preveja
## "Na dúvida, bloquear é o lado seguro"
Parece prudência. Shreya Shankar e uma equipe da Meta descreveram, em 2023, por que não é. O caso deles é de modelos treinados de novo com dados de cada dia. Bloquear demais deixa em uso um modelo velho. Bloquear de menos põe em uso um modelo estragado. Os dois lados custam [@shankar2023, p. 1].

O mesmo vale para o saldo. Segurar a versão de hoje é uma decisão de *publicar a de ontem*. Quem segura precisa saber quanto custa um dia de atraso para cada área, e a seção "Veja acontecer" faz essa conta.

## "Quanto mais testes, melhor"
Suponha quarenta testes por manhã. Cada um é bom e só toca à toa em uma manhã a cada duzentas. A chance de pelo menos um tocar à toa hoje é $1 - \text{0,995}^{40} = 18\%$, se forem independentes. É quase uma manhã por semana de trabalho.

O que as pessoas fazem com um alarme que toca à toa toda semana? A Meta conta. A primeira versão avisava quando a proporção de valores preenchidos de um campo caía mais de 30%. Havia tantos avisos falsos que as pessoas silenciaram e, por fim, abandonaram o método [@shankar2023, p. 3]. Em um estudo anterior, com 18 profissionais de aprendizado de máquina, apareceu o mesmo cansaço, e uma pessoa disse que o time estava sendo bombardeado de alertas [@shankar2022, p. 10].

Cada teste novo tem um custo, e quem paga é a atenção de quem está de plantão. Um contrato com quarenta regras pode proteger menos do que um com seis.

## "O dado atrasado é um dado ruim"
Donald Ballou e Harold Pazer trataram disso em 1995 como uma troca. A informação sobre um momento melhora com o tempo, porque chegam correções. E vale menos com o tempo, porque o mundo anda. Em muitos casos, dizem eles, conhecer de forma geral o peso e o formato das duas curvas é suficiente para escolher bem [@ballou1995].

O dia fechado de Otília é uma escolha nessa curva. Ela espera a noite porque um saldo do meio da tarde estaria errado de um jeito que ninguém saberia medir. "Linha a linha" mostra como achar o ponto.

## "Se está no contrato, está garantido"
Escrever não é verificar. O caso mais caro desta aula é o de uma sonda espacial cujo contrato entre dois sistemas dizia, com todas as letras, qual era a unidade. Um dos lados entregou outra. Ninguém conferiu, e a sonda se perdeu. Ele está em "Quebre de propósito".

## "Se todo mundo assinou, todo mundo entendeu igual"
Uma assinatura prova que o documento passou por ali. Cada parte leu com a própria pergunta na cabeça. Cobrança leu *a que horas sai*. Finanças leu *bate com o balanço*. A equipe da origem leu *quanto trabalho isso me dá*. As três podem assinar a mesma página e descobrir, na primeira manhã ruim, que combinaram coisas diferentes.

Há um teste barato, que serve em uma entrevista e na vida. Conte um caso e peça a cada pessoa, separada, que diga o que acontece: "são 7h, a soma falhou, a última versão boa é de anteontem. O que você vê na tela, e o que faz?". Três respostas iguais valem mais que três assinaturas. Se forem diferentes, você achou uma linha que falta, em uma terça tranquila.

# rodar
## Outro caso inteiro, com o que cada pessoa disse
Otília defendeu uma peça. Aqui vai uma conversa completa, com contas, desenho e perguntas difíceis. O caso, as pessoas e os números são inventados. Ravena é a candidata, para uma vaga de nível principal. Olavo conduz e, no meio, faz o papel de Marli, que chefia a cobrança.

**Enunciado, lido por Olavo:** "A cooperativa de crédito Ipê-Roxo quer tirar os relatórios do sistema central e criar um produto de dados com a posição de crédito. Desenhe."

### Minutos 0 a 8: quem usa, para quê, até quando
**Ravena:** "Quem lê esse dado hoje, e o que faz com ele na primeira hora?"

**Olavo:** "Três áreas. Cobrança liga para as pessoas a partir das oito. Risco calcula provisão, às dez. Finanças fecha o dia ao meio-dia."

**Ravena:** "O que cada uma sofre com um número errado, e o que sofre com um número de ontem?"

**Olavo:** "Cobrança sofre com os dois. Se o número é de ontem, liga para quem já pagou. Se está errado, cobra o valor errado. Finanças aguenta atraso. Não aguenta errado."

**Ravena:** "Então a mesma falha pode pedir respostas diferentes. Guardo isso. Tamanho?"

**Olavo:** "Dois milhões e quatrocentos mil contratos. Seis milhões de mudanças por dia. No fim do mês, oito vezes mais."

**Ravena:** "E o sistema central: dá para ler o registro de transações dele? Quem é a dona?"

**Olavo:** "Dá. O registro guarda setenta e duas horas. A dona é a equipe do sistema central, que não pediu este projeto."

**Ravena:** "Obrigada por dizer. Vou precisar que ela assine uma coisa pequena: avisar antes de mudar um campo. Última pergunta: o que está fora? Suponho que decidir crédito novo na hora não usa este produto."

**Olavo:** "Não usa. Isso consulta o sistema central."

*O que ficou na mesa:* o preço dos dois erros por área, a equipe que não pediu o projeto e uma exclusão que tira a pressa do desenho.

### Minutos 8 a 13: três contas
**Ravena:** "Seis milhões por dia são sessenta e nove por segundo. No fim do mês, oito vezes: quinhentas e cinquenta e seis. Suponho que a nossa cópia processe oitocentas. Passa."

**Ravena:** "Agora o dia ruim. Se a cópia parar vinte e quatro horas em um dia comum, volta a ficar em dia em duas horas e pouco. Se parar vinte e quatro horas no fim do mês, a fila cresce a quinhentas e cinquenta e seis e esvazia à diferença, duzentas e quarenta e quatro. São **cinquenta e cinco horas**."

**Olavo:** "O registro guarda setenta e duas."

**Ravena:** "Nada se perde, então. Mas são mais de três dias, entre a parada e a volta, com a posição atrasada, justamente no fechamento do mês. Para voltar em oito horas, a cópia precisa aguentar quatro vezes o pico: duas mil e duzentas por segundo. Eu mediria antes de prometer. **A capacidade se escolhe pela recuperação, e não pelo dia comum.**"

**Ravena:** "Terceira conta: comparar os dois lados. Dois milhões e quatrocentas mil linhas, a cem mil por segundo, são vinte e quatro segundos. Conferir tudo é barato. Não preciso de amostra."

*O que ficou na mesa:* a conta comum não achou problema, e a conta da volta achou.

### Minutos 13 a 23: o desenho geral, contado como uma noite
**Ravena:** "Em vez de caixas, desenho a noite. Meia-noite: o sistema central grava uma linha especial, que chamo de marca. Ela passa pelo mesmo caminho das outras mudanças. Meia-noite e quatro: a marca chega à cópia. Tudo o que foi gravado antes dela já chegou. Meia-noite e cinco: congelo a versão candidata e comparo com a foto que o sistema central tirou no instante da marca. Quantidade, identidade, soma e linha a linha. Meia-noite e quinze: rodo as provas de sentido. Meia-noite e meia: a versão está aprovada ou reprovada."

**Olavo:** "E ninguém a viu ainda."

**Ravena:** "Ninguém. Ela existe ao lado da de ontem. Publicar é trocar um ponteiro. Se passou, às seis troco. Se não passou, tenho cinco horas e meia para consertar antes de alguém acordar."

| Hora | O que acontece | Quem olha se falhar |
|---|---|---|
| 0h00 | marca e foto na origem | equipe do sistema central |
| 0h04 | a marca chega à cópia | plantão de dados |
| 0h05 | comparação dos dois lados | plantão de dados |
| 0h15 | provas de sentido | plantão de dados |
| 6h00 | troca da versão | automático |
| 7h00 | aviso às três áreas, se ficou a de ontem | plantão de dados |
| 8h00 | primeira ligação da cobrança | Marli |

**Olavo:** "E se a marca não chegar?"

**Ravena:** "Então eu não sei se o dia está completo, e isso é uma falha como as outras. Sem marca, sem comparação. O silêncio não pode contar como aprovação."

*O que ficou na mesa:* a noite tem folga onde o conserto acontece, e a ausência de sinal foi tratada como falha.

### Minutos 23 a 37: dois pontos a fundo
**Olavo:** "Eu sou a Marli. São sete horas, reprovou, e o seu contrato me dá o dado de ontem. Ontem duas mil pessoas pagaram. Eu vou ligar para elas?"

**Ravena:** "Não quero que ligue. Proponho uma coisa que entra no contrato hoje, e não às sete da manhã de um dia ruim. Quando ficar a versão de ontem, você recebe junto a lista de quem teve *algum* pagamento registrado desde então. Ela vem da mesma cópia, não tem valor, só o número do contrato. Você tira essas pessoas da lista do dia."

**Olavo (Marli):** "E se a lista também estiver errada?"

**Ravena:** "Se faltar alguém, você liga para uma pessoa que pagou, como aconteceria sem a lista. Se sobrar, deixa de ligar para alguém por um dia. O erro possível ficou menor do que o de hoje. Ele não sumiu."

**Olavo (Marli):** "Por que não me dá logo o de hoje, só com os contratos que bateram?"

**Ravena:** "Pode ser. Mas aí você trabalha com uma versão, e finanças com outra. À tarde, na reunião, os totais não fecham, e alguém passa duas horas descobrindo por quê. Se você preferir assim, a versão ganha um nome diferente e aparece escrita na tela. O que eu não faço é entregar duas coisas com o mesmo nome."

**Olavo:** "Volto a ser eu. Segundo ponto. A equipe do sistema central mudou `atraso` de dias para semanas. Como você pega isso?"

**Ravena:** "De três jeitos, e só o terceiro é bom. Um teste de tipo não pega. Um teste de faixa não pega: cinco é um atraso possível. O que pega é uma relação que precisa ser verdade: atraso tem de ser igual a hoje menos o vencimento mais antigo em aberto. Se a unidade muda, a relação quebra em todas as linhas em atraso, no primeiro dia."

**Olavo:** "E se eles mudarem os dois campos?"

**Ravena:** "Aí a comparação com a semana passada acusa: a quantidade de gente acima de trinta dias caiu a zero. É um indício, e não uma prova. Eu não bloqueio por indício; eu acordo alguém. E o jeito de verdade é outro: a equipe deles não mudar sem avisar. Para isso, ofereço uma troca. Os nossos testes rodam na esteira deles, antes de publicarem. Eles descobrem na terça de tarde o que descobririam no sábado de madrugada, com o telefone tocando."

*O que ficou na mesa:* um acordo escrito antes, uma prova separada de um indício e um motivo para a outra equipe querer participar.

### Minutos 37 a 45: riscos e fecho
**Ravena:** "Três riscos. O maior é a equipe do sistema central tratar o contrato como problema nosso; por isso ela precisa ganhar algo com ele. O segundo é o alarme falso, que cansa o plantão; começo com seis provas, e cada nova precisa contar que erro teria pego. O terceiro é o dado corrigido depois: um pagamento de terça lançado errado e consertado na quinta. O produto guarda as duas versões, com data, e diz qual valia em cada relatório."

**Olavo:** "Você tem metade do prazo."

**Ravena:** "Entrego finanças primeiro. Ela aguenta atraso e é a mais exigente com o total; se o número serve para ela, serve para as outras. Cobrança continua no relatório antigo. Eu não corto a comparação nem a marca. Corto a lista de pagamentos, as versões passadas e o painel."

**Ravena:** "Em uma frase: *um dia só é publicado quando a origem diz que acabou, os dois lados batem e o sentido se sustenta; senão, vale o último dia bom, com a data na tela*."

## A equipe que não pediu o projeto
Olavo guardou uma informação desde o minuto cinco: a dona do sistema central não pediu nada disso. Uma banca de nível principal volta a ela. As pessoas continuam inventadas.

**Olavo:** "O seu desenho depende da Jurema, que chefia o sistema central. Ela respondeu à sua mensagem com uma linha: *não temos braço para isso*. O que você faz?"

**Ravena:** "Primeiro, acredito nela. Pode ser verdade. Peço meia hora e vou à sala dela, sem levar o meu desenho."

**Olavo:** "Sem o desenho?"

**Ravena:** "Com uma pergunta: *o que acontece com a sua equipe quando um relatório aparece errado?* Aposto que alguém liga para eles, e que a ligação chega na pior hora. Se for assim, temos o mesmo problema, visto de dois lados. Se não for, eu descobri que eles não ganham nada com o meu contrato, e preciso saber disso antes de pedir assinatura."

**Olavo (Jurema):** "Vocês de dados sempre chegam com mais um formulário. Eu mudo uma coluna por semana. Se eu tiver de avisar trinta pessoas, não entrego o que o presidente me cobra."

**Ravena:** "Trinta avisos não fazem sentido. Proponho um: os meus testes rodam na sua esteira. Eu escrevo, eu mantenho, e eles levam um minuto. Se um falhar, você decide se publica. O que eu peço é não descobrir no sábado."

**Olavo (Jurema):** "E se o teste de vocês estiver errado e travar a minha entrega?"

**Ravena:** "Nos primeiros dois meses, ele avisa e não trava. Se ele errar mais de duas vezes, você desliga e me liga. Escrevo isso no acordo."

**Olavo (Jurema):** "E na reunião de sexta, quem aparece? Você?"

**Ravena:** "Você. Eu digo na sexta que as cobranças erradas caíram porque a sua equipe avisa antes. Com o nome da equipe. É o que aconteceu."

*O que ficou na mesa:* o interesse de Jurema dito por ela; um custo que mudou de lado; um direito de desligar; e crédito para quem fez o trabalho invisível.

### A alternativa que parecia mais rápida
**Olavo:** "O diretor de riscos gosta de você. Por que não pedir que ele mande?"

**Ravena:** "Pode ser necessário um dia. Se eu começar por aí, consigo a assinatura e perco os avisos. Uma equipe obrigada cumpre a letra: manda o aviso cinco minutos antes. E eu gasto com isto um favor que vou precisar para outra coisa. Eu subiria em dois casos: se houver prazo do regulador, ou se eu tiver tentado duas vezes e o risco continuar. E contaria à Jurema antes de subir, com o texto que vou mandar."

**Olavo:** "E o que você perde esperando?"

**Ravena:** "Um mês, talvez dois. Nesse tempo a comparação da madrugada me protege do número errado, e não me protege da mudança de sentido. Eu escrevo esse risco, com data, e mostro ao diretor. Ele pode discordar da minha paciência. O que ele não pode é ser surpreendido."

### A mesma cena, na cadeira da direção
**Olavo:** "Troque de lugar. Você é a diretora das duas áreas. As duas estão certas. O que você faz que a Ravena não podia?"

**Ravena** demora. "Três coisas. Ponho *mudanças avisadas* na meta da Jurema e tiro alguma outra, porque meta nova sem tirar nada é mentira. Pago as horas do teste com verba comum, e não com a da equipe dela. E digo em voz alta quem decide o que o contrato não previu. Se eu não disser, as duas vão decidir, cada uma de um jeito, e a culpa vai parar em quem estiver de plantão."

**Olavo:** "E se não houver dinheiro?"

**Ravena:** "Então aceito o risco por escrito, com o meu nome. Não posso pedir que elas garantam uma coisa que eu decidi não pagar."

A primeira cadeira mede se a pessoa consegue um acordo sem mandar. A segunda mede se ela **muda as condições** que tornavam o acordo difícil, e se assina o que decidiu não fazer. O jogo de influência sem cargo está em [aula:influencia]; quando e como subir um conflito, em [aula:escalar2].

## A conta de publicar ou segurar
Às 7h40, alguém decide com um alarme na mão. Quanto vale esse alarme?

Separe primeiro **prova** de **indício**. Se a soma dos dois lados difere, há uma diferença. Isso é certo, e não provável. Se a quantidade de contratos em atraso caiu 40% em relação à semana passada, *talvez* haja um erro. Pode ser também uma campanha de renegociação que deu certo.

Para a prova, siga o contrato. Para o indício, há uma conta. Chame de $p$ a chance de o dado estar ruim, sabendo que o alarme tocou. Publicar custa, em média, $p$ vezes o preço de usar dado errado. Segurar custa o preço de um dia de atraso, com certeza. Vale segurar quando

$$ p > \frac{\text{custo de um dia de atraso}}{\text{custo de usar dado errado}} $$

O $p$ depende de quantas vezes o alarme toca à toa. O programa usa valores inventados: três manhãs ruins em cada cem e um alarme que pega 95% delas.

```python rodar
RUIM = 0.03  # manhãs em que o dado está mesmo errado
PEGA = 0.95  # chance de o alarme tocar quando está

# (custo de usar dado errado, custo de um dia de atraso), em mil
AREAS = {
    "cobrança": (80, 20),
    "risco": (30, 2),
    "finanças": (200, 5),
}


def chance_de_estar_ruim(alarme_falso):
    toca_certo = RUIM * PEGA
    toca_a_toa = (1 - RUIM) * alarme_falso
    return toca_certo / (toca_certo + toca_a_toa)


for falso in (0.18, 0.02):
    p = chance_de_estar_ruim(falso)
    print(f"alarme falso em {falso:.0%} das manhãs boas:")
    print(f"  quando toca, {p:.0%} de chance de estar ruim")
    for area, (erro, atraso) in AREAS.items():
        segura = p * erro > atraso
        print(
            f"  {area}: publicar custa {p * erro:.0f},"
            f" segurar custa {atraso}:"
            f" {'segura' if segura else 'publica'}"
        )
```

Duas lições saem dos números.

**O mesmo alarme pede respostas diferentes.** Com o conjunto barulhento, de 18%, a cobrança deveria trabalhar com o dado de hoje, e as outras duas, com o de ontem. Isso é desconfortável, porque cria duas versões. É um motivo a mais para não ter um conjunto barulhento.

**Melhorar o teste vale mais do que discutir a regra.** Baixar o alarme falso de 18% para 2% leva a chance de 14% para 59%, e as três áreas passam a querer a mesma coisa. A discussão das 7h40 desaparece porque alguém apagou testes ruins em uma quarta-feira.

A conta tem um ponto fraco evidente: os custos. Ninguém sabe que usar um dado errado custa 80. O que se consegue, em geral, é a *ordem*: "errado é umas quatro vezes pior do que atrasado". Para a desigualdade acima, essa razão é tudo o que se precisa.

## Oito perguntas que costumam vir depois, com respostas curtas
São perguntas prováveis sobre o caso da Ipê-Roxo. As respostas são desta aula, e várias têm mais de uma versão boa.

**"Por que não ler direto do sistema central?"** Porque três áreas lendo dois milhões de contratos às oito da manhã disputam a máquina com quem está no balcão. E porque a leitura direta não guarda como o dado estava ontem.

**"Por que não uma extração completa toda noite?"** Para este tamanho, seria uma opção honesta, e eu a usaria no primeiro mês. Ela não vê o que apareceu e sumiu no mesmo dia, e pesa na janela da noite. Eu a manteria uma vez por mês, como conferência independente.

**"E se dois erros se compensarem na soma?"** A comparação linha a linha pega. Ela leva vinte e quatro segundos; não há motivo para parar na soma. A prova do ponto cego está em [aula:reconciliar].

**"E se a origem estiver errada?"** Então a cópia bate com um erro. Reconciliar prova fidelidade, e não verdade. O teste de sentido pega uma parte. O resto aparece quando alguém reclama, e por isso o contrato tem um endereço para reclamar.

**"Quem é o dono do contrato?"** Uma pessoa, com nome, na área que entende de crédito. A equipe de dados cuida da máquina. Se o dono for "o time de dados", ninguém decide o que significa atraso.

**"Como você avisa que vai mudar um campo?"** O campo novo entra ao lado. O antigo ganha uma data de saída e um contador de leituras. Ele sai quando o contador zera ou quando a data chega, e a dona do contrato decide o que fazer com quem sobrou. Está em [aula:depreciar].

**"E quando podemos desligar o relatório antigo?"** Depois de trinta dias seguidos sem diferença, incluindo um fim de mês. Trinta dias sem fim de mês não testam o que quebra.

**"O que você mediria no primeiro trimestre?"** Quantas manhãs saiu a versão do dia, quantas vezes o alarme tocou e quantas ele tinha razão, e quanto tempo levou da falha ao conserto. A segunda medida é a que diz se o plantão ainda vai acreditar em mim em junho.

# linhas
## O que "dia fechado" quer dizer, com precisão
"Comparar só o dia fechado" parece uma regra de calendário. Ela esconde uma escolha: fechado pelo relógio ou fechado pela ordem do registro?

Veja o problema. Às 23h59, uma pessoa paga vinte reais. O sistema anota a hora na linha, confere o cartão e termina de gravar à meia-noite e um. A linha diz "23h59". O registro de transações a guarda depois da meia-noite. Se a origem se fotografa à meia-noite, esse pagamento não está na foto. Se a cópia escolhe as linhas pela hora escrita, ele está.

```python rodar
# (posição no registro, hora escrita na linha, contrato, valor)
REGISTRO = [
    (1, "23:50", "C1", -100),
    (2, "23:58", "C2", -50),
    (3, "00:00", "MARCA", 0),
    (4, "00:01", "C3", -30),
    (5, "23:59", "C1", -20),  # começou antes, terminou depois
]
INICIO = {"C1": 1_200, "C2": 800, "C3": 500}


def foto_da_origem():
    """A origem grava em ordem e se fotografa ao gravar a marca."""
    saldo = dict(INICIO)
    for _, _, contrato, valor in REGISTRO:
        if contrato == "MARCA":
            return saldo
        saldo[contrato] += valor


def copiar(aceita):
    """A cópia lê o registro inteiro e escolhe o que é de ontem."""
    saldo = dict(INICIO)
    for posicao, hora, contrato, valor in REGISTRO:
        if contrato != "MARCA" and aceita(posicao, hora):
            saldo[contrato] += valor
    return saldo


marca = next(p for p, _, c, _ in REGISTRO if c == "MARCA")
print("origem na marca:       ", foto_da_origem())
print("cópia, pela posição:   ", copiar(lambda p, h: p < marca))
print("cópia, pela hora:      ", copiar(lambda p, h: h > "12:00"))
```

Vinte reais de diferença, sem nenhum erro em lugar nenhum. Cada lado respondeu certo a uma pergunta diferente.

K. Mani Chandy e Leslie Lamport trataram, em 1985, do problema geral: registrar o estado de um sistema em que várias partes se movem, sem parar tudo [@chandy1985]. A ideia que nos serve é a de **corte**: um conjunto de acontecimentos que, se contém um, contém também tudo o que veio antes dele. Um corte é um "até aqui" em que não falta passado.

::: teorema Mesma posição, mesmo saldo
Suponha que a origem grava as mudanças em uma única sequência $m_1, m_2, \dots$, que o estado depois de $k$ mudanças é $S_k = m_k(S_{k-1})$, e que a cópia parte do mesmo $S_0$ e aplica as mesmas mudanças, na mesma ordem, uma vez cada. Então o estado da cópia depois de $k$ mudanças é $S_k$. Em particular, comparar os dois lados na posição $k$ não acusa diferença se nada se perdeu nem se alterou.
:::
::: demonstracao
Por indução. Para $k = 0$, vale por hipótese. Se o estado da cópia depois de $k-1$ mudanças é $S_{k-1}$, a seguinte que ela aplica é $m_k$, e o resultado é $m_k(S_{k-1}) = S_k$. $\blacksquare$
:::

É a mesma ideia que Martin Kleppmann usa para apresentar a captura de mudanças: aplicadas na mesma ordem, elas levam a cópia ao mesmo conteúdo do banco de origem [@kleppmann2017, p. 454-455].

A utilidade está no uso ao contrário. Se os dois lados *diferem* na mesma posição, uma das hipóteses caiu: faltou uma mudança, sobrou uma, a ordem mudou, o ponto de partida era outro ou o conteúdo foi alterado no caminho. São cinco suspeitos, e a investigação do C3 começa por eles. Cortando pela hora, haveria um sexto, "o relógio", presente todos os dias e culpado de quase tudo. É assim que uma equipe aprende a ignorar diferenças.

**E o negócio, quer qual dos dois?** Talvez a norma diga que um pagamento das 23h59 é de ontem. Tudo bem: a coluna com a hora continua lá, e o relatório a usa. O corte pela posição serve para *conferir*. A regra de competência serve para *contar*. Misturar as duas é o erro.

## A marca que anda pelo próprio cano
Como a cópia sabe que recebeu tudo até a meia-noite? Olhar o atraso médio não responde: ele diz como as coisas costumam ir. A resposta de Ravena é gravar uma linha na origem e esperar que ela apareça do outro lado.

O argumento é o do teorema. Se o registro é uma sequência e a cópia o lê em ordem, então, quando a marca de posição $k$ chega, as mudanças de $1$ a $k-1$ já chegaram. A marca não mede o atraso; ela **prova que não falta nada antes dela**.

```svg alt="Fila de cinco caixas do registro, numeradas de 1 a 5. A terceira é a marca. As caixas 1 e 2 ficam antes dela, as caixas 4 e 5, depois. A caixa 5 diz 23h59, embora venha depois da marca." legenda="O corte passa na marca. A caixa 5 traz hora de ontem e posição de hoje: pela hora, entraria; pela posição, fica de fora nos dois lados."
<svg viewBox="0 0 400 184" font-family="system-ui"><rect width="400" height="184" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">ordem no registro</text><rect x="14" y="54" width="70" height="62" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="49.0" y="78" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">1</text><text x="49.0" y="102" font-size="15" text-anchor="middle" fill="#e6edf3">23h50</text><rect x="90" y="54" width="70" height="62" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="124.5" y="78" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">2</text><text x="124.5" y="102" font-size="15" text-anchor="middle" fill="#e6edf3">23h58</text><rect x="165" y="54" width="70" height="62" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200.0" y="78" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">3</text><text x="200.0" y="102" font-size="15" text-anchor="middle" fill="#e6edf3">MARCA</text><rect x="240" y="54" width="70" height="62" rx="7" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="275.5" y="78" font-size="17" text-anchor="middle" fill="#94a3b8" font-weight="700">4</text><text x="275.5" y="102" font-size="15" text-anchor="middle" fill="#e6edf3">0h01</text><rect x="316" y="54" width="70" height="62" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="351.0" y="78" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">5</text><text x="351.0" y="102" font-size="15" text-anchor="middle" fill="#e6edf3">23h59</text><path d="M237 40V170" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><path d="M18 134H228" stroke="#34d399" stroke-width="4"/><path d="M246 134H384" stroke="#94a3b8" stroke-width="4"/><text x="122" y="160" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">entra no dia</text><text x="316" y="160" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">fica para amanhã</text></svg>
```

As condições importam. Se o registro é dividido em partes lidas em paralelo, cada parte precisa da sua marca, e o dia só fecha quando a última chega. Se a leitura pode pular um trecho com defeito e seguir, a marca chega e a prova não vale. Por isso ela vem *antes* da comparação dos dois lados, e não no lugar dela.

## Quanto tempo de parada o registro perdoa
O exercício da aula usa uma parada de 20 horas e um registro de 48. Falta mostrar por que a comparação é essa. Enquanto a cópia recupera, o tempo continua passando. Uma mudança poderia vencer *durante* a recuperação?

::: lema A mudança mais velha da fila rejuvenesce
A cópia fica parada por um tempo $D$. Chegam $\lambda$ mudanças por segundo, e ela processa $\mu > \lambda$. Contando $\tau$ a partir da volta, a idade da mudança mais antiga ainda não processada é $D - \tau\left(\frac{\mu}{\lambda} - 1\right)$, que diminui até zero.
:::
::: demonstracao
No instante $\tau$, a cópia processou $\mu\tau$ mudanças da fila. A próxima é a de número $\mu\tau$, contando da parada, que chegou no instante $-D + \mu\tau/\lambda$. A idade dela é $\tau - (-D + \mu\tau/\lambda) = D - \tau(\mu/\lambda - 1)$. Como $\mu > \lambda$, isso diminui. Chega a zero em $\tau = \lambda D/(\mu - \lambda)$, o tempo de recuperação da aula. $\blacksquare$
:::

Então o pior momento é o primeiro. Se $D$ é menor do que o tempo de guarda, nada se perde, com qualquer $\mu > \lambda$. Com os números da aula, $46 \times 20 / 154 \approx 6$ horas.

A outra metade do lema é o aviso. Se $\mu < \lambda$, o sinal se inverte, a idade cresce, e uma cópia *que está funcionando* acaba perdendo mudanças. Isso acontece no fim do mês, com a cópia no ar e o painel verde. O alarme certo não é "a cópia parou". É **a idade da mudança mais velha da fila**, comparada com a guarda.

## Quanto esperar antes de fechar
Mudanças atrasadas existem: uma agência sem rede manda os lançamentos à uma da manhã. Esperar mais reduz o que falta e atrasa todo mundo. Dá para achar o ponto, se as duas curvas tiverem forma conhecida.

Suponha que o que ainda falta chegar diminua como $e^{-h/\theta}$, em que $h$ é a espera e $\theta$ o atraso típico. Fechar com falta custa $A\,e^{-h/\theta}$. Cada hora de espera custa $k$. O total é $A\,e^{-h/\theta} + k\,h$. Derivando e igualando a zero,

$$ h^{*} = \theta \ln \frac{A}{k\,\theta} $$

Com $\theta = \text{0,5}$ hora, $A = 40$ e $k = 3$, a espera é $\text{0,5}\ln(\text{26,7}) \approx \text{1,6}$ hora. Fechar à uma e meia, e não à meia-noite e cinco.

O número exato importa pouco, porque $A$ e $k$ são chutes. O logaritmo é a boa notícia: se você errou o $A$ por um fator de dois, a espera muda $\text{0,5}\ln 2$, uns vinte minutos. O que manda é $\theta$, e $\theta$ se mede. É a mesma conclusão que Ballou e Pazer tiraram para uma família grande de casos: conhecer de forma geral as curvas costuma ser suficiente para escolher [@ballou1995]. Se $A \le k\theta$, a fórmula dá espera zero ou negativa: feche na hora.

## Que mudança quebra e que mudança não quebra
"Mudança compatível" costuma ser decidida no grito. Dá para decidir com uma regra.

Pense em cada valor como um **par**: o que está escrito e o que quer dizer. O 5 de ontem é o par (5, "cinco dias"). O 5 de hoje é o par (5, "cinco semanas"). O contrato define o conjunto $V$ de pares que podem aparecer. Um consumidor está *correto* se faz a coisa certa para todo par de $V$.

::: teorema Encolher pode, crescer não
Um produtor troca o conjunto $V$ por $V'$.

**(a)** Se $V' \subseteq V$, todo consumidor correto continua correto.
**(b)** Se existe um par em $V'$ que não está em $V$, existe um consumidor correto para $V$ que falha com $V'$.
:::
::: demonstracao
**(a)** O consumidor faz a coisa certa para todo par de $V$, logo para todo par de $V'$. **(b)** Seja $x$ o par novo. Considere o consumidor que faz a coisa certa em $V$ e, diante de qualquer outro par, a coisa errada. Ele cumpre o contrato, que nada promete fora de $V$, e falha em $x$. $\blacksquare$
:::

A parte (b) não diz que *todo* consumidor quebra. Diz que quem produz não tem como saber, olhando o próprio lado. É por isso que a pergunta "alguém usa isso?" precisa de um registro de leituras, e não de memória.

| Mudança | Os pares possíveis | Quebra? |
|---|---|---|
| acrescentar um campo que ninguém lê | iguais nos campos antigos | não |
| trocar dias por semanas | todos novos, menos o zero | **sim** |
| permitir vazio onde não havia | cresceram | **sim** |
| criar a situação "pendente" | cresceram | **sim** |
| deixar de mandar uma situação antiga | encolheram | não, para quem lê linha a linha |
| publicar às 7h em vez das 6h | o prazo cresceu | **sim** |
| guardar 12 meses em vez de 24 | o passado encolheu | **sim**: a promessa era tê-lo |

A segunda linha explica um detalhe do caso. O contrato C1, com atraso zero, continuou certo: zero dias e zero semanas são o mesmo. Em uma carteira em que 80% está em dia, 80% das linhas não mostram nada de estranho. **Os erros de unidade se escondem no zero.**

A quarta linha é a situação "pendente" do experimento de Akhmadov e Tkachenko. Lá, o contrato barrou o valor novo, e a equipe contou isso como engano [@akhmadov2026, p. 168]. A regra acima dá outra leitura: o contrato fez o que prometeu. Quem criou a situação sem avisar é que cresceu o conjunto. As duas leituras são úteis. O alarme foi correto como aviso de mudança e errado como aviso de defeito.

As duas últimas linhas lembram que forma não é tudo. Prazo e guarda também são promessas, e encolher uma promessa é quebrá-la.

## A prova que pega a mudança de sentido
Testar a forma é testar o que está escrito. Para testar o par, é preciso ligar o campo a outra coisa que diga o que ele quer dizer. O nome técnico é redundância, e aqui ela é uma virtude: guarde o vencimento mais antigo em aberto *e* o atraso, embora um se calcule do outro.

```python rodar
from datetime import date, timedelta
from random import Random

HOJE = date(2026, 12, 30)


def carteira(em_semanas):
    sorteio = Random(8)
    linhas = []
    for _ in range(1_000):
        em_dia = sorteio.random() < 0.8
        dias = 0 if em_dia else sorteio.randint(1, 120)
        vencimento = HOJE - timedelta(days=dias)
        atraso = dias // 7 if em_semanas else dias
        linhas.append((vencimento, atraso))
    return linhas


def testar(linhas):
    relacao = sum((HOJE - v).days == a for v, a in linhas)
    return {
        "é inteiro": all(isinstance(a, int) for _, a in linhas),
        "está entre 0 e 999": all(0 <= a <= 999 for _, a in linhas),
        "mesma quantidade": len(linhas) == 1_000,
        "bate com o vencimento": relacao == len(linhas),
    }


for nome, semanas in (("ontem", False), ("hoje", True)):
    linhas = carteira(semanas)
    acima = sum(a > 30 for _, a in linhas)
    print(f"{nome}: {acima} contratos acima de 30")
    for teste, passou in testar(linhas).items():
        print(f"  {teste}: {'passou' if passou else 'FALHOU'}")
```

Três provas passaram, e nenhuma está mal escrita. A quarta falhou no primeiro dia. E o número de contratos acima de 30 dias caiu de 154 para zero, que é o indício que a cobrança veria como boa notícia.

Boas relações para um produto de crédito, para começar com seis provas:

1. atraso é igual a hoje menos o vencimento mais antigo em aberto;
2. saldo de hoje é igual ao de ontem, mais juros e liberações, menos pagamentos e baixas;
3. contrato liquidado tem saldo zero;
4. soma das parcelas em aberto é igual ao saldo, dentro de uma regra de arredondamento escrita;
5. todo contrato tem uma pessoa ou empresa que existe no cadastro;
6. a quantidade acima de 30 dias fica entre metade e o dobro da mediana das últimas quatro semanas.

As cinco primeiras são provas: se falham, algo está errado. A sexta é indício: acorda alguém e não bloqueia. Escreva ao lado de cada uma em qual grupo ela está. A segunda relação é a mais valiosa e a mais trabalhosa, porque obriga a entender de crédito.

## Por que a resposta precisa ter dono
A pergunta de Hart fecha o raciocínio. Se nenhum contrato prevê tudo, alguém decide nos casos que sobraram. Se ninguém foi nomeado, decide quem estiver com a mão no teclado.

No C3 às 7h40, a regra escrita dizia: fica a versão de ontem. Boa regra, para a falha que ela imaginou. E se ontem *também* tivesse falhado, e a última boa fosse de três dias atrás? E se o erro estivesse em um contrato só, de um milhão? O contrato não diz, e não vai dizer. Ele precisa ter uma linha a mais: "**no que não está escrito, decide fulana; na ausência dela, beltrano; e a decisão é registrada**".

Quem ocupa essa linha deve ser quem conhece o custo dos dois erros. É por isso que Ravena põe ali uma pessoa da área de crédito, e não a de plantão. A de plantão executa às três da manhã; ela não deveria ter de escolher quem fica sem número.

## Três fronteiras, três conversas
O teorema das mudanças diz o que quebra. Ele não diz por que duas pessoas competentes leem o mesmo contrato e saem com ideias diferentes.

Paul Carlile estudou isso no começo do desenvolvimento de um veículo. Ele descreve três fronteiras entre especialidades, cada uma mais difícil: a **sintática**, a **semântica** e a **pragmática**. E três processos, um para cada: transferir, traduzir, transformar. Na última aparecem desencontros práticos *e políticos* [@carlile2004]. Lemos o resumo do artigo, e a tradução para dados, abaixo, é da aula.

| Fronteira | No caso do crédito | O que resolve | O que não resolve |
|---|---|---|---|
| sintática | `atraso` é um inteiro? | esquema e teste de tipo | saber se são dias |
| semântica | cinco o quê, contados desde quando? | glossário, relação testável, exemplo | convencer alguém a avisar |
| pragmática | avisar custa à Jurema e ajuda a Marli | troca, meta, verba, decisão de quem está acima | nenhum arquivo resolve |

A tabela explica um fracasso comum. Um time vive um problema da terceira linha, *ninguém nos avisa*, e responde com uma ferramenta da primeira, um validador de esquema. O validador funciona. As mudanças continuam chegando sem aviso, agora com o tipo certo.

Em uma entrevista, use as três palavras como diagnóstico. "Isto é forma, sentido ou interesse?" A resposta muda quem precisa estar na sala.

## Por que recusar pode ser sensato
"Falta de cultura de dados" é a explicação preferida quando a equipe da origem não coopera. Antes dela, faça a conta do lado de lá.

Uma equipe faz mudanças, e uma parcela $q$ delas quebra alguém. Rodar os testes do consumidor custa $c$ horas por mudança. Se a quebra aparece antes, consertar custa $e$. Se aparece depois, custa $P$ a quem produz e $C$ a quem consome, com $P > e$.

::: teorema A zona da recusa sensata
Testar vale a pena para a empresa quando $q\,(P + C - e) > c$. Vale a pena para quem produz quando $q\,(P - e) > c$. Logo, se
$$ \frac{c}{P + C - e} \;<\; q \;<\; \frac{c}{P - e} $$
a empresa ganha com o teste, e a equipe que o rodaria perde.
:::
::: demonstracao
Sem teste, cada mudança custa em média $qP$ a quem produz e $qC$ a quem consome. Com teste, quem produz paga $c + qe$, e quem consome, nada. O ganho da empresa é $q(P + C) - c - qe$, positivo se, e somente se, a primeira desigualdade vale. O ganho de quem produz é $qP - c - qe$, positivo se, e somente se, vale a segunda. Como $C > 0$, o primeiro limite é menor que o segundo, e o intervalo entre eles não é vazio. $\blacksquare$
:::

Com números inventados: testar custa uma hora; consertar cedo, duas; consertar tarde, seis para a equipe da Jurema e quarenta para as três áreas. A empresa quer o teste se mais de 2,3% das mudanças quebram. Para Jurema, ele só compensa acima de 25%. Se uma em cada oito quebra, **ela tem razão em recusar, e a empresa perde quatro horas e meia por mudança com essa razão**.

```svg alt="Régua da parcela de mudanças que quebram alguém. Até 2,3%, ninguém ganha com o teste. De 2,3% a 25%, a empresa ganha e a equipe da origem perde. Acima de 25%, as duas ganham. Um ponto marca 12,5%, no meio da faixa do conflito." legenda="A faixa do meio é a da recusa sensata. Baixar o custo do teste empurra o limite da direita para a esquerda, até o ponto sair do conflito."
<svg viewBox="0 0 400 172" font-family="system-ui"><rect width="400" height="172" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">mudanças que quebram alguém</text><rect x="14" y="74" width="71" height="60" fill="#22303f"/><rect x="85" y="74" width="180" height="60" fill="#4a2a2e"/><rect x="265" y="74" width="121" height="60" fill="#173a30"/><text x="49.35" y="100" font-size="15" text-anchor="middle" fill="#e6edf3">ninguém</text><text x="49.35" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">ganha</text><text x="174.85" y="100" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">empresa ganha,</text><text x="174.85" y="120" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">origem perde</text><text x="325.5" y="100" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">as duas</text><text x="325.5" y="120" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">ganham</text><text x="84.7" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">2,3%</text><text x="265" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">25%</text><circle class="move" cx="164" cy="66" r="7" fill="#facc15"/><text x="164.5" y="52" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">uma em oito</text></svg>
```

A fórmula mostra as saídas, e cada uma é uma conversa diferente.

- **Baixar $c$.** Quem consome escreve e mantém os testes. Foi a proposta de Ravena. Com quinze minutos por mudança, o limite de Jurema cai para 6,3%, e um em cada oito passa.
- **Mover parte de $C$ para quem decide.** A equipe da origem participa do plantão de quem consome, ou a meta dela inclui mudanças avisadas. Funciona, e pode virar castigo se vier sem o item anterior.
- **Pagar $c$ de cima.** É a saída de quem dirige as duas áreas.

O modelo esquece reputação, amizade e cansaço, que decidem muita coisa. Serve para uma finalidade: trocar a pergunta "por que eles não querem?" por "o que faria sentido para eles?".

# quebre
## A sonda cujo contrato dizia newton
Em 23 de setembro de 1999, uma sonda da NASA chegou a Marte cerca de 170 quilômetros mais baixo do que o planejado e se perdeu [@nasa1999, p. 7]. A comissão de investigação achou a causa em um arquivo passado de um sistema para outro. Um lado escreveu o impulso dos propulsores em libras-força por segundo. O outro leu newtons por segundo. Um fator de 4,45.

Três detalhes do relatório fazem dele o melhor caso possível para uma aula sobre contratos.

**O contrato existia.** Um documento de interface definia o formato e a unidade do arquivo. A comissão registra que ele não foi seguido, e que quem lia supôs que fora [@nasa1999, p. 6, 16].

**O defeito de forma escondeu o de sentido.** Nos primeiros quatro meses, o arquivo veio com erros de formato e nem foi usado. A equipe levou esses meses consertando o formato. Quando o arquivo passou a ser lido, em abril de 1999, em uma semana já se notava que algo não fechava [@nasa1999, p. 18]. O arquivo tinha passado a *parecer* certo.

**Havia indício, e ele não tinha para onde ir.** As diferenças foram percebidas e tratadas por mensagem, fora do sistema formal de registro de problemas [@nasa1999, p. 18, 22]. O contrato dizia a unidade. Não dizia o que fazer com uma suspeita.

A comissão listou oito causas contribuintes, entre elas falhas de comunicação, de treino e de equipe [@nasa1999, p. 7]. Reduzir a história a "erraram a unidade" repete o engano de quem só olha a forma.

```svg alt="Linha do tempo em três faixas. De dezembro de 1998 a abril de 1999, erros de formato, e o arquivo não é usado. De abril a setembro, formato certo e unidade errada: suspeitas por mensagem. Em 23 de setembro de 1999, a perda" legenda="Leia da esquerda para a direita. A faixa do meio é a perigosa: o arquivo passa no teste de forma e continua errado por cinco meses."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><path d="M20 150H372" stroke="#a9bdd3" stroke-width="3"/><rect x="20" y="62" width="146" height="66" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="172" y="62" width="180" height="66" rx="8" fill="#3a2226" stroke="#fb8b8b" stroke-width="2"/><text x="93" y="90" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">forma errada</text><text x="93" y="112" font-size="15" text-anchor="middle" fill="#a9b7c6">arquivo não usado</text><text x="262" y="90" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">forma certa</text><text x="262" y="112" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">unidade errada</text><text x="20" y="176" font-size="15" text-anchor="start" fill="#a9b7c6">dez 1998</text><text x="169" y="176" font-size="15" text-anchor="middle" fill="#a9b7c6">abr 1999</text><text x="384" y="176" font-size="15" text-anchor="end" fill="#a9b7c6">23 set</text><circle cx="20" cy="150" r="6" fill="#94a3b8"/><circle cx="169" cy="150" r="6" fill="#facc15"/><circle cx="356" cy="150" r="9" fill="#fb8b8b"/><text x="384" y="44" font-size="17" text-anchor="end" fill="#fb8b8b" font-weight="700">perda</text><path d="M360 52V138" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="200" y="212" font-size="15" text-anchor="middle" fill="#facc15">suspeitas por mensagem, sem registro formal</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M20 150H352"/></circle></svg>
```

A ponte para o crédito é direta. O campo `atraso` com semanas no lugar de dias é o mesmo defeito, com um fator de sete. A diferença é que, em Marte, uma relação física não fechava, e alguém viu. Na cobrança, ninguém olhou a relação.

## A suspeita que não subiu
Volte ao terceiro detalhe da sonda. Alguém viu. O que faltou foi um lugar para a suspeita virar decisão. O relatório diz que os conflitos nos dados foram tratados por mensagem, em vez do registro formal, e que isso ajudou o problema a escapar [@nasa1999, p. 22].

Por que uma pessoa vê e não sobe? Frances Milliken, Elizabeth Morrison e Patricia Hewlin entrevistaram 40 profissionais. A maioria já tinha guardado uma preocupação em vez de levá-la à chefia. O motivo mais citado foi o medo de ser vista de forma negativa e estragar relações [@milliken2003]. São quarenta entrevistas, com relatos do passado. Ninguém ali calou por não se importar.

Ponha isso às 7h40. A pessoa de plantão acha que o C3 está estranho e não tem certeza. Se subir e estiver errada, acordou uma chefe à toa. Se calar e estiver certa, ninguém saberá que ela viu. **O silêncio é a escolha segura para ela e a cara para todos.**

Um contrato pode mudar essa conta com duas linhas. A primeira cria um degrau entre calar e parar tudo: "quem suspeita abre uma nota, sem precisar provar, e alguém responde em duas horas". A segunda protege: "aviso que não se confirma conta como trabalho feito". Quem chefia mostra que falava sério na primeira vez em que alguém errar para o lado do cuidado. O que torna possível falar está em [aula:segpsico]; como a má notícia sobe, em [aula:mamensageiro].

## O alarme que todo mundo silenciou
Voltemos à equipe da Meta. Depois do método abandonado, ela construiu outro, que agrupa campos parecidos para não tocar vinte vezes pelo mesmo motivo. Em um estudo com dados do Instagram, a precisão melhorou em média 2,1 vezes sobre o método de comparação [@shankar2023, p. 1]. É a empresa avaliando o próprio sistema. O que se generaliza é o diagnóstico: **a precisão do alarme é o que decide se ele será ouvido.**

O Google publicou, em 2019, um retrato parecido. Em mais de 700 linhas de dados em produção, durante trinta dias, contou quais avisos tocaram e quais foram resolvidos [@breck2019, p. 8-9].

| O aviso | Tocou em | Resolvido, dos que tocaram |
|---|---|---|
| campo novo, fora do esquema | 10% das linhas de dados | 65% |
| campo que sumiu | 6% | 53% |
| campo preenchido em poucos exemplos | 3% | 82% |

A última coluna é a mais instrutiva. Entre um terço e metade dos avisos de forma ficou sem conserto no período. A equipe lembra que há uma pessoa do outro lado, que pode não ver ou deixar passar. O campo que passou a vir vazio demais foi o mais consertado, 82%. É também o que mais se parece com um defeito, e não com uma mudança de alguém.

O mesmo artigo mostra que a maioria das linhas de dados precisou mudar o esquema algumas vezes, até cinco na maior parte dos casos [@breck2019, p. 8]. Um contrato que nunca muda está abandonado, ou o negócio está.

## Dois bancos em trinta e um
Em 2013, o Comitê de Basileia escreveu princípios para os dados de risco dos grandes bancos. Um deles pede que esses dados sejam conferidos com as fontes, inclusive a contabilidade. Uma nota diz o que é conferir: comparar **e explicar as diferenças** [@bcbs239, parágrafo 36 e nota 17]. A aula responde à pergunta das 37 diferenças exatamente assim.

Dez anos depois, só dois de 31 bancos avaliados cumpriam todos os princípios. A nota média do princípio do prazo *piorou* entre 2019 e 2022 [@bcbs2023, p. 1-4]. O comitê admite que parte da piora pode vir de uma supervisão mais intensa em alguns países. Mesmo assim, o dado desmonta uma ilusão comum em entrevistas: a de que um banco grande tem isso resolvido.

O relatório também diz por quê, e a primeira razão não é técnica. O atraso vem, em grande parte, de falta de prioridade e de o conselho e a direção não tomarem o assunto para si, além da dificuldade com a arquitetura [@bcbs2023, p. 6]. Se uma banca perguntar por que bancos com tanto dinheiro não resolvem isso, essa é a resposta, com fonte. Quem disputa a vaga de direção deveria notar que a frase fala dela.

O outro lado do atraso é a multa. Em julho de 2024, o regulador dos bancos nacionais dos Estados Unidos multou um deles em 75 milhões de dólares por avanço insuficiente em uma ordem de 2020, que tratava, entre outras coisas, de governança de dados. O texto aponta que faltavam processos para acompanhar o efeito dos problemas de dados nos relatórios enviados ao regulador. O banco não admitiu nem negou os achados [@occ2024, p. 2-3]. No mesmo dia, o regulador acrescentou exigências à ordem antiga; em dezembro de 2025, encerrou esse acréscimo, por não o considerar mais necessário [@occ2025]. A multa e o encerramento contam a mesma história em duas datas: a cobrança existe, e ela pode terminar.

Repare no que se cobrou. Não foi "ter erro". Foi **não saber o que o erro fez**. Um contrato com lista de consumidores e um registro de versões responde a essa pergunta em minutos.

## A pessoa que recebe a ligação
Até aqui, quem sofria com o erro eram áreas da empresa. O C2 é uma pessoa.

O Código de Defesa do Consumidor trata dos dois lados do erro. Quem é cobrado em quantia indevida e paga tem direito a receber de volta em dobro, com correção e juros, salvo engano justificável. E quem encontra um dado errado sobre si pode exigir a correção imediata; quem guarda o dado tem cinco dias úteis para avisar os destinatários da informação errada [@cdc1990, art. 42 e 43]. A LGPD soma o direito à exatidão e à atualização dos dados [@lgpd2018, art. 6º]. Aplicar isso a um caso é trabalho para a área jurídica.

Para o desenho, a segunda regra é um requisito escondido. Avisar os destinatários em cinco dias supõe saber **quem recebeu a versão errada**. Se a plataforma não registra quem leu o quê, o prazo corre enquanto alguém pergunta de mesa em mesa. A lista de consumidores do contrato é também a lista de quem avisar.

E há um erro que nenhuma das duas regras alcança bem: o silêncio. C2 não foi cobrado a mais. Ele deixou de ser avisado, e a dívida cresceu. Ninguém reclama de uma ligação que não recebeu. **Erros a favor da tranquilidade são os últimos a aparecer**, e por isso uma lista vazia merece um alerta.

## Um contrato de dados que o país inteiro usa
Se a banca pedir um exemplo real e brasileiro, há um público. As instituições financeiras mandam ao Banco Central as suas operações de crédito, para o Sistema de Informações de Créditos, o SCR. Com a autorização da pessoa, outra instituição consulta ali o quanto ela deve [@cmn5037, art. 2º e 12]. É um produto de dados com muitos produtores, e a resolução que o rege responde a perguntas que os contratos internos deixam em branco.

**Quem responde pelo dado?** Quem mandou, e só quem mandou. O Banco Central guarda e distribui; a responsabilidade pelas informações é da instituição remetente [@cmn5037, art. 15].

**O que essa responsabilidade inclui?** Incluir, corrigir, excluir, marcar as operações em disputa na Justiça e **registrar a discordância da pessoa** [@cmn5037, art. 15, parágrafo único].

**Quem é descrito sabe como reclamar?** A instituição precisa publicar, em linguagem fácil, como pedir correção e como registrar que discorda [@cmn5037, art. 16].

Compare com o contrato da Sabiá. O nosso previa a falha de uma soma. O do SCR prevê uma coisa mais incômoda: que o dado e a pessoa discordem, e que as duas versões precisem aparecer juntas. Um campo "contestado" no produto de crédito custa uma coluna. Quase ninguém o tem.

O exemplo também mostra o limite de um contrato. Ele se apoia em um regulador com poder de punir. Entre Jurema e Marli não há Banco Central, e por isso o acordo delas precisa valer a pena para as duas.

## O trabalho que ninguém aplaude
Nithya Sambasivan e colegas entrevistaram 53 profissionais de inteligência artificial em países da África, na Índia e nos Estados Unidos. Noventa e dois por cento tinham vivido o que o estudo chama de cascata: um problema de dados que cresce em silêncio e aparece tarde. A explicação passa pelo prestígio. O modelo é a parte admirada; o dado é a parte que alguém tem de fazer [@sambasivan2021].

Isso explica por que contratos nascem fortes e morrem calados. A equipe do sistema central é avaliada pelo sistema central. Avisar sobre um campo é trabalho dela em benefício de outros. Um contrato que só traz deveres para um lado vira um arquivo que ninguém atualiza. O experimento da "pendente" mostra o que um contrato desatualizado faz.

O que muda o jogo é troca. Os testes do consumidor rodam na esteira do produtor, que descobre o próprio erro antes. A equipe da Amazon que criou uma biblioteca de verificação de dados relata essa vantagem: quem produz e quem consome usam as mesmas regras, e o produtor pode adotar mais cedo as do consumidor [@schelter2018, p. 11 do PDF]. O segundo elemento é reconhecimento: a meta da equipe do sistema central inclui "mudanças avisadas", ou não inclui, e aí já se sabe o resultado.

## Quando o contrato vira muro
Um contrato também dá poder. Quem produz pode usá-lo para recusar qualquer pedido: "não está no contrato". Quem consome pode usá-lo para congelar o produtor: "você não pode mudar nada". Nos dois casos, o papel que servia para conversar passou a servir para não conversar.

Um sinal aparece no número de cópias. Quando pedir uma mudança é penoso, cada área faz a própria tabela. Em Pernambuco, Cayo de Oliveira dedicou o mestrado a detectar tabelas quase iguais criadas em domínios diferentes, um risco que cresce quando cada domínio governa os próprios produtos [@oliveira2025]. A ferramenta acha as duplicadas. A pergunta que ela deixa para quem governa é por que alguém preferiu copiar a pedir.

Meça o tempo entre o pedido de mudança e a resposta. Se passa de duas semanas, há cópias que você ainda não viu.

## Quando não desenhar assim
- **Há um consumidor só, na sala ao lado.** Conversem. Escrevam meia página. O contrato inteiro custa mais do que o problema.
- **O dado não sustenta decisão nenhuma.** Descubra quem usaria antes de criar três peças para operar.
- **A decisão é na hora.** Aprovar um crédito agora exige o saldo de agora. Produto de dia fechado não serve, por melhor que seja o contrato.
- **O dado velho é perigoso.** Lista de cartões bloqueados de ontem não protege ninguém. Aí a resposta à falha é parar, e não servir a versão anterior.
- **A origem vai morrer em três meses.** Uma extração noturna, conferida, resolve. Guarde a captura de mudanças para o sistema que fica.

# agora
## O contrato em uma página
Os valores são os da Ipê-Roxo, inventados. Troque a coluna do meio. A última coluna diz de onde veio cada linha, para que ninguém a apague sem saber o que perde.

| Parte | Combinado | Por quê |
|---|---|---|
| Uma linha é | um contrato, em um dia fechado | evita contar duas vezes |
| `saldo` | principal e juros até a marca, em reais, centavos inteiros | o C3 perdeu um zero em uma conversão |
| `atraso_dias` | hoje menos o vencimento mais antigo em aberto, em dias corridos | a unidade está no nome |
| Provas que seguram a versão | quantidade, identidade, linha a linha e as cinco relações | falhou, está errado |
| Indícios que acordam alguém | variação da quantidade acima de 30 dias | pode ser verdade |
| Sai às | 6h; aviso às 7h se for a de ontem | a primeira ligação é às 8h |
| Pode envelhecer até | dois dias para finanças; um para cobrança | depois disso, a tela mostra "indisponível" |
| Se falhar | vale a última versão boa, com a data na tela, e a lista de quem pagou desde então | combinado com a cobrança |
| Não está escrito? | decide a chefe de crédito; na ausência, o de risco; a decisão é registrada | nenhum contrato prevê tudo |
| Mudar um campo | o novo ao lado; 60 dias juntos; contador de leituras | quem produz não vê quem usa |
| Correção do passado | nova versão do dia, com motivo; as três áreas são avisadas | o relatório antigo continua explicável |
| Reclamações | um endereço, resposta em um dia útil | bater com a origem não é estar certo |

Um arquivo em formato padrão, como o ODCS, guarda boa parte dessas linhas de um jeito que a máquina lê [@bitol2026]. A coluna "por quê" costuma ficar de fora dele. Guarde-a em algum lugar.

## Seis perguntas para a segunda-feira
1. Se a cópia parar agora, em quantas horas começo a perder mudanças? E no fim do mês?
2. Quando a comparação difere, a origem e a cópia foram cortadas no mesmo ponto?
3. Dos alarmes do último mês, quantos tinham razão?
4. Que campo meu tem uma unidade que só existe na cabeça de alguém?
5. Quem leu a versão errada da última vez? Em quanto tempo eu respondo?
6. Quem decide o que o contrato não previu? A pessoa sabe disso?

## Exercícios, do reconhecimento à qualificação
::: exercicio Quebra ou não quebra
Classifique e justifique com o conjunto de pares: (a) o campo `cidade` passa a vir sempre em maiúsculas; (b) o `saldo`, que podia ser negativo, passa a ser sempre positivo ou zero, porque os créditos foram para outro campo; (c) o arquivo sai às 5h em vez das 6h; (d) o identificador do contrato ganha um dígito.
:::
::: solucao
**(a)** Quebra. "Recife" sai do conjunto e "RECIFE" entra. Quem compara textos falha. **(b)** Parece encolher, e quebra. O par mudou de sentido: antes, 0 podia querer dizer "deve zero"; agora pode ser "tem crédito, veja o outro campo". É a armadilha do exercício. **(c)** Não quebra, se a promessa era "até as 6h". Quebra para quem supôs "às 6h em ponto" e lê a versão anterior às 5h30. O contrato deveria dizer *até*. **(d)** Quebra: valores novos, e quem guardou o campo com tamanho fixo corta o último dígito. É a mais perigosa, porque pode cortar em silêncio.
:::

::: exercicio Quanto alarme falso cabe
O plantão aceita no máximo um alarme à toa por mês de 22 manhãs. Cada prova toca à toa em uma manhã a cada 500, de forma independente. Quantas provas cabem? E se forem 60 provas, qual precisa ser a taxa de cada uma?
:::
::: solucao
A chance de uma manhã com alarme falso é $1 - \text{0,998}^{n}$. Queremos $22\,(1 - \text{0,998}^n) \le 1$, ou $\text{0,998}^n \ge \text{0,9545}$, e $n \le \ln \text{0,9545}/\ln \text{0,998} = \text{23,2}$. Cabem 23.

Com 60 provas, cada uma precisa de taxa $1 - \text{0,9545}^{1/60} = \text{0,00078}$, uma manhã a cada 1.290. Mais de cinco anos de dias úteis sem tocar à toa. Quem pede sessenta provas está pedindo que cada uma seja quase perfeita.

As relações exatas, como "saldo de contrato liquidado é zero", chegam lá, porque não têm limiar. São os indícios, com limiar escolhido no olho, que gastam o orçamento. Fique com muitas provas e poucos indícios.
:::

::: exercicio A capacidade para o pior dia
A média é de 46 mudanças por segundo. No fim do mês, sobe para 300. A cópia processa 350. O registro guarda 48 horas. A cópia para por 10 horas no fim do mês. (a) Perde-se algo? (b) Em quanto tempo volta? (c) Que capacidade traria de volta em 6 horas?
:::
::: solucao
**(a)** Não. Pelo lema, a idade máxima na fila é de 10 horas, menor do que 48. **(b)** $300 \times 10/(350 - 300) = 60$ horas. Nada se perdeu, e a posição fica atrasada por dois dias e meio, no fechamento. **(c)** $300 \times 10/(\mu - 300) = 6$ dá $\mu = 800$.

Vale notar o que o painel mostraria em (b): cópia no ar, processando 350 por segundo, tudo verde. Só a idade da fila conta a verdade.
:::

::: exercicio Mostre que a marca não é suficiente
Dê um exemplo em que a marca da meia-noite chega e a cópia está errada, para cada hipótese do teorema "Mesma posição, mesmo saldo" que pode cair.
:::
::: solucao
**Mesmo ponto de partida.** A carga inicial perdeu um contrato. Todas as mudanças chegam, e o contrato perdido continua ausente. **Mesmas mudanças.** Um conversor transforma 500,00 em 50,00, como no C3. A mudança chegou, alterada. **Mesma ordem.** Duas mudanças do mesmo contrato são lidas por dois processos, e a mais velha é aplicada por último. **Uma vez cada.** Após uma queda, a cópia repete o último lote, e a operação é "some 100" em vez de "o saldo é 600". O remédio está em [aula:cdc].

A marca prova que tudo *chegou*. A comparação prova que tudo foi *aplicado direito*. As duas falham de jeitos diferentes, e por isso o desenho tem as duas.
:::

::: exercicio Escreva a cláusula
A financeira Sabiá teve um dia em que a última versão boa era de quatro dias atrás. Escreva, em até cinco linhas, a cláusula que faltava.
:::
::: solucao
Uma versão: "A última versão boa vale por até 24 horas para cobrança e 48 horas para risco e finanças. Passado o prazo, a consulta devolve *indisponível*, e não o dado antigo. A cobrança suspende as ligações da carteira e atende só quem ligar. Quem comunica é a pessoa de plantão, às 7h. Quem pode estender o prazo, por mais 24 horas e por escrito, é a chefe de crédito."

O que olhar na sua: há um número, um comportamento do *sistema* depois dele, um comportamento das *pessoas* e um nome. A maioria das cláusulas para no número.
:::

::: exercicio A resposta à recusa
Uma equipe de cadastro faz 40 mudanças por mês, e duas quebram alguém. Testar custa meia hora por mudança. Consertar cedo custa uma hora; tarde, quatro para eles e vinte para os outros. (a) Eles têm razão em recusar? (b) Proponha um número que mude a resposta. (c) Escreva a primeira frase da conversa.
:::
::: solucao
**(a)** $q = 5\%$. Para eles, o ganho é $\text{0,05} \times (4 - 1) = \text{0,15}$ hora por mudança, contra meia hora de custo. Têm razão. Para a empresa, $\text{0,05} \times (4 + 20 - 1) = \text{1,15}$ hora: vale a pena. É a zona da recusa sensata.

**(b)** O custo precisa cair abaixo de 0,15 hora, nove minutos. Testes escritos e mantidos por quem consome, rodando sozinhos, chegam lá. Outra saída é testar só as mudanças em campos que alguém lê: se forem dez das quarenta e contiverem as duas quebras, $q$ sobe para 20%, o ganho deles passa a 0,6 hora, e o teste compensa até por meia hora.

**(c)** Uma versão: "Fiz a conta do lado de vocês, e com o que pedi vocês saem perdendo. Posso mostrar outra proposta?". Uma ruim: "Precisamos aumentar a maturidade de dados da área". A primeira admite um erro seu. A segunda dá nome feio a uma decisão razoável.
:::

::: exercicio Nível de qualificação: o primeiro mês
A Ipê-Roxo pôs o produto no ar há 30 dias. O presidente da cooperativa quer desligar o relatório antigo na sexta, para economizar 90 mil por mês. Você recebe estes fatos e recomenda.

1. Em 30 dias, a versão do dia saiu em 26. Nas outras quatro, valeu a anterior.
2. Das quatro, duas foram alarmes falsos do indício "quantidade acima de 30 dias".
3. A comparação linha a linha não achou diferença nos 26 dias publicados.
4. O período foi de 2 a 31 de outubro. O fim de setembro ficou de fora, e o do próprio outubro teve carga alta, mas a cópia ficou 11 horas atrasada e só alcançou no dia 1º.
5. Finanças achou, na mão, um contrato renegociado com atraso zero, que deveria estar em 45 dias. A origem também diz zero.
6. A equipe do sistema central mudou um campo sem avisar. As provas pegaram.
7. Cobrança criou uma planilha própria "para garantir".
:::
::: solucao
Mais de uma recomendação se defende. Esta é uma.

**O que os fatos dizem.** O fato 3 é forte, e responde a uma pergunta só: a cópia é fiel. O fato 5 mostra que fiel não é certo: a origem trata renegociação como atraso zero. Isso existia no relatório antigo também, e ninguém tinha visto. É um ganho do projeto, e um problema de crédito, com efeito possível na classificação de risco. Vai para a dona do contrato hoje, e não para a fila de defeitos.

O fato 4 é o que segura a decisão. O único fim de mês observado terminou com 11 horas de atraso. A cópia não perdeu nada e não provou que aguenta. O fato 2 diz que metade das falhas foi culpa do teste: o indício estava bloqueando, e deveria só avisar. Corrigido, seriam 28 em 30.

O fato 6 tem duas faces. As provas funcionaram. O acordo com a equipe do sistema central, não. O fato 7 é o mais barato de ignorar e o mais grave: quem mais usa o dado não confia nele.

**Recomendação.** Não desligar na sexta. Desligar em duas etapas. *Finanças* passa a usar só o produto agora, porque aguenta atraso e já o confere. *Cobrança* e *risco* esperam mais um fim de mês, com a capacidade da cópia aumentada e medida, o indício rebaixado a aviso e uma conversa com a cobrança sobre o que a planilha tem que o produto não tem. A espera custa perto de 90 mil. Uma cobrança indevida em massa custa mais, e o número deve ser estimado com o jurídico, e não inventado na reunião.

**O que faria mudar.** Desligar tudo se, no fim de novembro, a posição sair até as 6h com carga de pico, sem diferença, e a planilha tiver sido abandonada por vontade própria. Voltar atrás se aparecer uma diferença sem explicação.

**Como corrigir esta questão.** De zero a dois pontos por item: separou fidelidade de verdade no fato 5; viu que o fato 4 não testou o que parece; reclassificou o indício; tratou a mudança sem aviso como falha do acordo, e não só como sucesso das provas; leu a planilha como informação; pôs preço na espera; deu gatilho com data. Quem recomenda desligar na sexta pode ter nota alta se mostrar como voltaria atrás em um dia e quem aceita o risco por escrito. Quem escreve "26 de 30 é 87%, abaixo da meta" e para aí perde os três primeiros itens.
:::

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** De cada dez problemas reais de dados em uma empresa, quantos um contrato teria pego, e que tipo de cláusula o pegaria?

**Por que vale.** O experimento de Akhmadov e Tkachenko usa defeitos criados por quem escreveu o contrato. Falta saber como se distribuem os defeitos que ninguém escreveu. Não encontramos, nesta busca, um estudo com incidentes reais classificados assim.

**Método.** Reunir de 60 a 100 registros de incidentes de dados de um ano. Duas pessoas, sem conversar, classificam cada um: forma, sentido, prazo, conteúdo sem relação violada, erro na origem. Para cada um, escrevem a cláusula mais curta que o teria pego e julgam se alguém a teria escrito *antes*. Medir a concordância e discutir as divergências.

**Dado.** Registros internos, sem nome de pessoa nem de cliente, com autorização.

**Ameaças à validade.** Só se registram os incidentes que alguém percebeu, e os silenciosos faltam. Saber a resposta torna a cláusula óbvia; por isso o julgamento do "antes" deve ser feito por quem não viveu o incidente. Uma empresa é um caso.

# lembrar
## O que está firme e o que é escolha
**Provado, sob hipóteses:** cortados na mesma posição do registro, origem e cópia fiel coincidem. A marca prova que nada falta antes dela. Se a parada é menor do que a guarda e a cópia é mais rápida do que a chegada, nada se perde. Quem produz não consegue saber sozinho se uma mudança que acrescenta valores quebra alguém.

**Medido, em outros lugares:** contratos pegam o que alguém escreveu e nada além. Alarmes com pouca precisão são silenciados. Quase nenhum grande banco avaliado cumpre todos os princípios de dados de risco.

**Escolha, com dono:** quanto esperar antes de fechar, quanto um dado pode envelhecer para cada uso, o que segura a versão e o que só avisa, e quem decide o que não está escrito.

## Perguntas em aberto
**Como achar o par que ninguém ligou?** A prova de sentido depende de alguém conhecer uma relação. Akhmadov e Tkachenko tiveram detecção zero no que não foi modelado [@akhmadov2026, p. 168]. *Como investigar:* gerar relações candidatas a partir de um ano de dados, pedir a especialistas que marquem as verdadeiras e medir quantas pegariam incidentes passados. *Ameaça:* relações que valeram por acaso no período viram alarmes falsos.

**Que limiar usar quando não há exemplos de falha?** Shankar e colegas registram que não se sabe bem quanta corrupção um uso tolera antes de piorar, e que isso muda de linha para linha [@shankar2023, p. 1]. *Como investigar:* introduzir defeitos de tamanho conhecido em uma cópia e medir o efeito na decisão final, e não no dado. *Ameaça:* defeitos fabricados são mais regulares do que os reais.

**O que faz um contrato continuar vivo?** A revisão de Goedegebuure e colegas põe entre os temas de pesquisa a mudança organizacional que a malha de dados exige, com responsabilidades novas para os times [@goedegebuure2024, p. 26]. *Como investigar:* acompanhar trinta contratos por um ano e ver quais foram atualizados depois de uma mudança real. *Ameaça:* só empresas orgulhosas dos próprios contratos aceitam participar.

## O que faria esta aula mudar de conselho
- Se as três áreas pudessem trabalhar com uma faixa ("entre 1.180 e 1.210") em vez de um número, segurar a versão deixaria de ser tudo ou nada.
- Se o sistema central publicasse ele mesmo o dia fechado, com a foto e a marca, metade do desenho sairia.
- Se um estudo com incidentes reais mostrasse que a maior parte é de forma, e não de sentido, o esforço das provas de relação teria de ser revisto.

## Para dizer em dois minutos
Treine com os números do seu caso: "Três áreas usam a posição de crédito, e cada uma sofre diferente com erro e com atraso. Eu copio pelo registro de transações. À meia-noite, a origem grava uma marca; quando ela chega, sei que nada falta. Comparo os dois lados no mesmo ponto, linha a linha, em menos de meio minuto. Depois testo o sentido, com relações que precisam ser verdade. Passou, publico às seis. Não passou, vale o último dia bom, com a data na tela, e o contrato diz até quando. O que aperta é a volta depois de uma parada no fim do mês, e é ela que define a capacidade. E o maior risco é humano: a equipe da origem precisa ganhar algo por avisar."

Para treinar com outra pessoa e receber nota, use [aula:treino]. Os erros que mais tiram pontos estão em [aula:erros].

## Quatro frases para levar
1. O contrato é a parte que fala do dia ruim.
2. Compare no mesmo ponto do registro, e não na mesma hora do relógio.
3. Forma é o que o teste vê; sentido precisa de uma relação.
4. Lista vazia também é notícia.
