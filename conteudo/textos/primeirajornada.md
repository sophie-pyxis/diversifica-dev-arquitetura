# ideia
## "Primeira" é um emprego, e não um lugar na fila
A primeira passada escolheu entre três jornadas com notas e pesos. O método funciona, e deixa uma pergunta sem resposta: por que a **primeira** merece um método próprio? Nenhuma equipe faz a mesma reunião para escolher a sétima.

A resposta é que a primeira faz um trabalho que as outras não fazem. Ela é a única escolhida sem saber como a migração se comporta. Tudo o que vem depois é decidido com o que ela mostrou. Por isso ela tem três empregos ao mesmo tempo:

1. **Entregar.** Alguém de fora da equipe precisa ficar melhor do que estava.
2. **Ensaiar.** A equipe precisa desviar, medir, voltar e desligar uma vez, de verdade.
3. **Informar.** O resultado precisa mudar alguma decisão que ainda não foi tomada: seguir, parar, trocar o jeito, contratar, renegociar o prazo.

O terceiro emprego é o que mais falta. Muitas primeiras jornadas entregam e ensaiam, e o plano das outras onze já estava assinado. Nesse caso a primeira foi só a mais adiantada.

::: definicao Primeira jornada, nesta aula
Dado um conjunto de jornadas a migrar, a **primeira** é a que se escolhe para produzir, ao mesmo tempo, um ganho para alguém, um erro que se pode pagar e uma informação capaz de mudar o plano das demais. Uma jornada que vai na frente e cujo resultado não pode mudar nada é a **jornada número 1**, e não a primeira neste sentido.
:::

A definição é da aula. Ela serve para uma conferência rápida. Pergunte a quem patrocina: "se esta der errado, o que fazemos diferente na segunda?" Se a resposta for "nada, o cronograma está fechado", escolha pela fila comum, com a conta de [aula:wsjf], e não gaste uma tarde com esta aula.

## Quatro conselhos conhecidos, e eles não concordam
Quem procura orientação encontra quatro conselhos firmes. Cada um tem defensores sérios, e eles mandam começar por lugares diferentes.

**Comece pelo que pode matar o projeto.** Barry Boehm descreveu em 1988 um processo de desenvolvimento guiado pelo risco, em que a análise dos riscos orienta o que fazer em seguida [@boehm1988]. Levada à migração, a ideia manda atacar cedo a dúvida mais perigosa. Se o sistema antigo não deixa ler os dados de matrícula, é melhor saber em março do que em outubro.

**Comece pelo que rende mais por semana.** É a lógica da fila econômica: cada semana de espera custa o ganho que não veio. A aula [aula:wsjf] mostra quando essa regra é ótima. Uma das condições é que os trabalhos não ensinem nada uns aos outros. A primeira jornada quebra justamente essa condição.

**Comece pelo pequeno e seguro.** É o conselho mais ouvido em corredor. A equipe pega ritmo, ninguém se machuca. A parte "Quebre de propósito" mostra o que ele custou em um programa de benefícios sociais.

**Comece pela segunda mais arriscada.** Ian Cartwright, Rob Horn e James Lewis, que trabalham com substituição de sistemas antigos em uma consultoria, dizem gostar de levar primeiro a *segunda* linha de produto mais arriscada. O motivo tem duas metades. Ela é grande o bastante para manter a atenção e o dinheiro da empresa. E não é tão arriscada que um problema derrube o negócio. No caso que contam, uma seguradora tinha quatro linhas: carro, casa, vida e animais. Carro dava a maior receita. Casa foi a primeira [@cartwright2021, seções sobre quem vai primeiro e sobre a seguradora].

O quarto conselho é o mais fino dos quatro, porque admite que risco também compra alguma coisa: atenção. Tem um limite que os autores não escondem. É a experiência deles, sem comparação com projetos que fizeram diferente.

| Conselho | O que ele protege | O que ele supõe | Quando falha |
|---|---|---|---|
| O que pode matar o projeto | O dinheiro das próximas etapas | A dúvida pode ser testada cedo sem ferir ninguém | O teste é o próprio desastre |
| O que rende mais | O ganho de quem espera | Uma jornada não ensina nada à outra | A equipe ainda erra o básico |
| O pequeno e seguro | A equipe | O que se aprende no pequeno vale no grande | O pequeno não tem as dificuldades do grande |
| A segunda mais arriscada | A atenção de quem paga | A lista está em ordem de risco conhecida | O risco foi estimado por quem quer ganhar |

A terceira coluna resolve a briga. Os quatro estão certos dentro do que supõem. A pergunta útil, então, deixa de ser "qual regra seguir" e passa a ser "qual destas suposições é verdadeira aqui". As partes "Veja acontecer" e "Linha a linha" transformam essa pergunta em conta.

## Um piloto pode ter quatro intenções, e elas brigam
Stefanie Ettelt, Nicholas Mays e Pauline Allen estudaram três programas-piloto do governo inglês em saúde e assistência social. Encontraram quatro intenções convivendo sob a mesma palavra [@ettelt2014, p. 8 e 9 do manuscrito]:

- **Experimentar:** descobrir se a ideia funciona, com dúvida honesta sobre a resposta.
- **Implantar cedo:** começar em alguns lugares o que já se decidiu fazer em todos.
- **Demonstrar:** mostrar aos outros como se faz, usando os lugares mais capazes.
- **Aprender a operar:** descobrir como fazer na prática, sem pôr em dúvida se deve ser feito.

As intenções se empilharam. Em um dos programas, o ministro decidiu levar a política ao país inteiro antes do resultado da avaliação que deveria orientar a decisão [@ettelt2014, p. 6 do manuscrito]. O resumo do estudo vai mais longe: os pilotos pareciam servir principalmente para promover a política, com a avaliação dando legitimidade ao que já estava resolvido [@ettelt2014].

Passe a lista para a universidade. Heitor quer **demonstrar**: precisa de algo para mostrar antes da matrícula. Amara quer **aprender a operar** sem plateia. Lia quer **experimentar**: saber se o desvio aguenta. Os três dizem "piloto". Cada intenção escolhe uma jornada diferente:

| Intenção | A jornada ideal é | Como se estraga |
|---|---|---|
| Experimentar | Parecida com as que vêm depois | Escolhida por ser a que mais promete dar certo |
| Implantar cedo | Grande e já decidida | Vendida como teste |
| Demonstrar | Visível e com gente capaz | Tomada como prova de que serve para todos |
| Aprender a operar | Repetida muitas vezes por semana | Isolada das dificuldades reais |

Uma jornada pode servir a duas intenções. As quatro juntas não cabem. Antes das notas e dos pesos, o grupo precisa dizer em voz alta qual vem primeiro.

## Vizinhos que se confundem
**Prova de conceito** responde "isto é possível?" em um lugar sem usuários. **Protótipo** responde "é isto que vocês querem?". Morten Hertzum e colegas separam os dois de uma terceira coisa, a **implantação-piloto**: um teste de campo de um sistema construído com rigor, ainda não terminado, no ambiente a que se destina, com dados reais [@hertzum2012, p. 2 do manuscrito]. O objetivo dela é aprender. Se ajudar no trabalho de alguém durante o teste, isso é secundário [@hertzum2012, p. 5 do manuscrito].

A primeira jornada fica um passo além. Tem dados reais e gente real, como o piloto, e **fica**: ninguém a desliga quando o teste acaba. Isso muda a exigência. O piloto pode falhar e virar relatório. A primeira jornada que falha deixa pessoas sem serviço.

**Coorte** é o grupo de pessoas que entra primeiro *dentro* de uma jornada. Escolher a jornada e escolher quem passa por ela são decisões diferentes; a segunda é de [aula:coorte]. O desvio em si, peça por peça, é de [aula:strangler], e o plano com todas as jornadas em sequência é de [aula:ondas].

## O que equipes de verdade levaram primeiro
Jonas Fritzsch, Justus Bogner, Stefan Wagner e Alfred Zimmermann entrevistaram 16 profissionais de 10 empresas na Alemanha sobre 14 sistemas em migração para serviços menores. O estudo não pergunta pela primeira peça de propósito, mas quatro dos relatos dizem qual foi, e nenhum repete o outro:

| Sistema | O que saiu primeiro | O que isso comprou |
|---|---|---|
| Gestão de derivativos | O que não precisava ficar no núcleo | Prática com pouca dependência [@fritzsch2019, p. 3] |
| Problemas em automóveis | Uma tela que as pessoas usam | Um ponto de desvio, que depois dividiu o tráfego [@fritzsch2019, p. 3] |
| Configuração de automóveis | Tudo o que só lê | Menos carga no antigo e a confiança de quem trabalha com ele [@fritzsch2019, p. 5] |
| Monitoramento de serviços | A peça que mais gastava memória | Alívio imediato de um limite físico [@fritzsch2019, p. 5] |

O terceiro caso é o parente mais próximo da nossa decisão. O sistema era grande demais e crítico demais para ser partido. A equipe moveu primeiro as leituras, para ganhar a confiança de quem trabalhava com o sistema e aliviar a carga antes do passo crítico, que era a escrita [@fritzsch2019, p. 5]. Ver notas é uma leitura.

Leia a tabela com cuidado. São relatos de quem participou, só na Alemanha, e quase todas as migrações ainda estavam em andamento. Ninguém sabe se outra primeira peça teria ido melhor. O que o estudo sustenta é mais modesto e útil: **a primeira peça comprou coisas diferentes em cada lugar**, e em nenhum dos quatro relatos o critério descrito foi "a mais importante".

## A pesquisa estudou onde cortar, e quase não estudou por onde começar
A fonte principal da primeira passada é um questionário com 15 especialistas sobre critérios para extrair serviços. O estudo faz parte da dissertação de Luiz Carvalho, na PUC-Rio, que traz os detalhes. Foram convidadas 70 pessoas e responderam 15. Coesão, acoplamento, reúso e efeito sobre os requisitos ficaram com mediana 4, em uma escala de 1 a 5; esquema do banco, modelos visuais e custo de comunicação, com mediana 3 [@carvalho2020, p. 28 e 32].

Repare no que a lista mede. Todos os sete critérios dizem **qual pedaço faz sentido como peça**. Nenhum diz **qual peça vai primeiro**. Quem usa esses critérios para escolher a primeira jornada responde bem a outra pergunta. Uma peça pode ser coesa, pouco acoplada e uma péssima estreia, porque só é usada em julho.

Há um segundo ensinamento na tabela. No reúso, oito pessoas deram 4 ou 5, seis deram 1 ou 2 e uma ficou no meio [@carvalho2020, p. 34]. A mediana 4 esconde um racha. Se isso acontece entre especialistas, vai acontecer na sua reunião. Mostre as notas de cada pessoa antes de mostrar a média.

# imagine
## O que o mirante ensina e o que ele não consegue ensinar
**Onde acerta.** O grupo escolheu uma subida curta com as mesmas exigências da longa: andar junto, ler o mapa, levar água. O quarteirão não teria mostrado quem esqueceu o cantil.

**Onde engana.** Na montanha, a trilha curta e o pico são feitos da mesma coisa, pedra e subida. Nos sistemas, não. Ver notas não grava nada. O grupo pode voltar do mirante certo de que sabe escalar e descobrir, a três mil metros, que o ar é outro. Pergunte sempre: **o que o pico tem que o mirante não tem?** Essa lista vale mais do que a vista.

**O que esconde.** O grupo foi por vontade própria. Na primeira jornada, quem sobe são estudantes que não escolheram ser os primeiros. E há alguém que ficou embaixo: enquanto o grupo ensaia, a fila da matrícula continua na porta.

# preveja
## "Se a primeira der certo, as outras também dão"
Esta é a previsão mais cara. Hunt Allcott mostrou por quê com um caso raro: o mesmo programa de economia de energia testado por sorteio em 111 lugares dos Estados Unidos, com 8,6 milhões de casas. Ele usou os dez primeiros lugares para prever o efeito nos 101 seguintes. A previsão errou para cima, por 0,41 a 0,66 ponto percentual [@allcott2015, p. 3]. Para comparar: a imprensa e o mercado falavam em economia de cerca de 2% [@allcott2015, p. 3].

O erro não veio de amostra pequena. Os dez primeiros somavam 508 mil casas [@allcott2015, p. 3]. Veio de **quem vai primeiro**. As empresas que aderiram cedo atendiam gente mais interessada no assunto. E cada uma começou pelas casas que gastavam mais, onde havia mais a economizar. Quando o programa se espalhou, o efeito caiu.

A primeira jornada tem o mesmo desvio, por construção. Ela recebe a melhor equipe, o patrocinador presente, o fornecedor atento e a tela mais bem comportada. Todos esses motivos são razoáveis, e cada um deles empurra o resultado para cima. A previsão honesta para a segunda jornada é: **mais demorada do que a primeira sugere**, até prova em contrário.

Dá para corrigir uma parte. Anote, no dia da escolha, o que a primeira tem de especial: quantas pessoas experientes, quantas horas do fornecedor, quantas dependências. Na hora de planejar a segunda, a lista mostra o que não vai se repetir.

## "É errando que se aprende"
A pesquisa sobre isso discorda de si mesma, e a discordância ensina.

Peter Madsen e Vinit Desai estudaram lançamentos de foguetes ao espaço. Concluíram que as **organizações** aprendem mais com as falhas do que com os sucessos, e que o conhecimento vindo da falha se perde mais devagar [@madsen2010]. Diwas KC, Bradley Staats e Francesca Gino olharam **pessoas**: 71 cirurgiões e 6.516 operações com uma técnica nova de cirurgia cardíaca. Ali, cada pessoa aprendeu mais com os próprios sucessos do que com as próprias falhas. Depois de uma falha, o desempenho dela piorou. E aprendeu mais com as falhas dos **outros** do que com os sucessos dos outros [@kc2013, p. 1, 10 e 15 do manuscrito].

Os dois resultados podem conviver, e os autores do segundo estudo apontam o caminho: em um hospital, a falha de uma pessoa ensina os colegas enquanto atrapalha quem falhou [@kc2013, p. 16 do manuscrito]. A explicação que sugerem é que atribuímos o próprio erro ao azar. O estudo não consegue provar essa parte, e eles dizem isso.

O que levar para a primeira jornada, como inferência da aula:

- Um tropeço na estreia **não ensina sozinho**. Precisa ser contado por quem não o cometeu, em um lugar onde isso não custe caro à pessoa. A conversa está em [aula:aposincidente].
- Se a mesma dupla faz a primeira e a segunda jornada, o ganho de ter errado pode não aparecer. Traga para a primeira alguém que vai liderar a segunda, como observador.
- Uma estreia que falha feio pode piorar o que a mesma equipe faz em seguida. Mais um motivo para o erro ser pequeno.

São contextos distantes de software: foguetes e cirurgia. Use como hipótese, e não como lei.

## "Vamos começar pelo que é rápido, para pegar ritmo"
Diwas KC e colegas acompanharam seis anos de um pronto-socorro. Com mais trabalho na fila, os médicos passaram a escolher os casos mais leves. O número de atendimentos parecia subir; ajustado pela dificuldade, era menor. E lidar com casos leves, em comparação com os difíceis, veio junto de **menos aprendizado** em velocidade [@kc2020].

O estudo trata de pessoas escolhendo a próxima tarefa, e não de empresas escolhendo jornadas. A tentação é reconhecível mesmo assim. "Entregamos quatro jornadas em seis meses" soa bem. Se as quatro eram telas sem gravação, a quinta começa quase do zero.

## "Quem duvida vai se convencer com qualquer resultado bom"
Heitor promete apoio se vir algo antes da matrícula. A previsão natural é que qualquer sucesso serve. A parte seguinte mostra que não: quando a pessoa está inclinada a recusar, uma prova fraca não muda nada, por mais bonita que seja a apresentação. Existe um mínimo, e dá para calculá-lo.

James March, Lee Sproull e Michal Tamuz estudaram como organizações aprendem quando a história é avara em exemplos. Um dos problemas que apontam é a tensão entre duas necessidades: chegar a um acordo sobre o que aconteceu e interpretar corretamente o que aconteceu [@march1991]. A primeira jornada é uma amostra de tamanho um. O grupo vai *concordar* sobre ela muito antes de *saber* o que ela significa. Escreva as previsões de cada pessoa antes do resultado. É o único momento em que ainda dá para descobrir quem estava enganado.

# rodar
## Quanto vale o que a primeira jornada conta?
A nota de aprendizado da folha foi um palpite: 4 para ver notas, 5 para matrícula. Dá para fazer melhor. A economia da decisão mede uma informação pelo que ela **muda**. Ronald Howard formalizou a ideia em 1966: para dar preço a uma dúvida, não chega saber o tamanho dela; é preciso saber o que ela custa a quem decide [@howard1966].

Monte o problema da universidade. A equipe tem um jeito de desviar os pedidos e pretende usá-lo em todas as jornadas. Há uma chance $p$ de o jeito ter um defeito escondido. Se estiver bom, usá-lo no resto do programa rende $G$. Se tiver o defeito e ninguém souber, repeti-lo no resto custa $L$. A primeira jornada mostra o defeito, quando ele existe, com chance $d$. Se o mostrar, a equipe para, conserta e evita a perda $L$.

Falta dizer de onde vem $d$. De duas coisas. A jornada precisa **exercitar** a parte defeituosa, e precisa de **pedidos suficientes** para o defeito aparecer. Se ele atinge uma fração $r$ dos pedidos, a chance de surgir em $n$ pedidos é $1-(1-r)^n$. Se a jornada exercita uma parte $c$ do que pode dar errado,

$$ d = c\,\bigl(1-(1-r)^n\bigr). $$

::: teorema O valor de começar pela jornada $j$
Suponha que, sem informação nova, o programa seguiria em frente, isto é, $(1-p)G > pL$. Suponha também que a primeira jornada nunca acusa um defeito que não existe. Se a jornada $j$ rende $v_j$ por si mesma, causa um dano $h_j$ quando o defeito existe e o mostra com chance $d_j$, então o valor de começar por ela é
$$ V_j = v_j - p\,h_j + p\,d_j\,L + \text{(uma parcela igual para todas)}. $$
:::

::: demonstracao
Com chance $1-p$ não há defeito. A equipe não vê nada, segue e ganha $G$ no resto.

Com chance $p\,d_j$ há defeito e ele aparece. A equipe para e o resto rende zero.

Com chance $p(1-d_j)$ há defeito e ele não aparece. Falta conferir que a equipe segue. Sem sinal, seguir vale $(1-p)G - p(1-d_j)L$, que é maior ou igual a $(1-p)G - pL > 0$. Ela segue, e perde $L$.

Somando, o resto do programa vale $(1-p)G - p(1-d_j)L = \bigl[(1-p)G - pL\bigr] + p\,d_j\,L$. O colchete não depende de $j$. Junte o ganho próprio $v_j$ e o dano esperado $p\,h_j$.
:::

A fórmula dá nome às três colunas da folha. O **ganho próprio** é o valor. O **dano esperado** é o risco, já multiplicado pela chance. A **informação** é o aprendizado, e agora tem unidade: a mesma das outras duas. Ninguém mais precisa discutir quanto "vale um 4 em aprendizado".

Ponha números, todos inventados, em milhares de reais.

```python rodar
RUIM = 0.4  # chance de o jeito de desviar ter um defeito
PERDA = 80  # prejuízo de repetir o defeito no resto
TAXA = 0.002  # o defeito aparece em 1 de cada 500 pedidos

# jornada: (ganho próprio, dano, pedidos, parte que exercita)
jornadas = {
    "segunda via": (2, 1, 60, 0.5),
    "ver notas": (10, 4, 40_000, 0.7),
    "matrícula": (25, 90, 12_000, 1.0),
}

print("jornada      ganho  dano  informação  total")
for nome, (ganho, dano, pedidos, parte) in jornadas.items():
    percebe = parte * (1 - (1 - TAXA) ** pedidos)
    informacao = RUIM * percebe * PERDA
    total = ganho - RUIM * dano + informacao
    print(f"{nome:12}{ganho:6}{-RUIM * dano:6.1f}{informacao:12.1f}{total:7.1f}")
```

```svg alt="Três jornadas com barras de dano esperado, ganho próprio e informação. Segunda via soma 3,4; ver notas, 30,8; matrícula, 21" legenda="À esquerda da linha branca, o que se espera perder; à direita, o que se espera ganhar. O número é o total. A matrícula informa mais e cobra caro por isso. Ver notas ganha pela parte amarela."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><text x="14" y="32" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Segunda via</text><text x="386" y="32" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">3,4</text><rect x="170.6" y="40" width="1.4" height="24" fill="#fb8b8b" opacity=".85"/><rect x="172" y="40" width="7.2" height="24" fill="#6aaeff" opacity=".9"/><rect x="179.2" y="40" width="6.5" height="24" fill="#facc15" opacity=".9"/><text x="14" y="98" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Ver notas</text><text x="386" y="98" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">30,8</text><rect x="166.2" y="106" width="5.8" height="24" fill="#fb8b8b" opacity=".85"/><rect x="172" y="106" width="36.0" height="24" fill="#6aaeff" opacity=".9"/><rect x="208.0" y="106" width="80.6" height="24" fill="#facc15" opacity=".9"/><text x="14" y="164" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Matrícula</text><text x="386" y="164" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">21,0</text><rect x="42.4" y="172" width="129.6" height="24" fill="#fb8b8b" opacity=".85"/><rect x="172" y="172" width="90.0" height="24" fill="#6aaeff" opacity=".9"/><rect x="262.0" y="172" width="115.2" height="24" fill="#facc15" opacity=".9"/><path d="M172 28V210" stroke="#e6edf3" stroke-width="2"/><rect x="14" y="220" width="13" height="13" fill="#fb8b8b"/><text x="32" y="232" font-size="15" text-anchor="start" fill="#a9b7c6">dano esperado</text><rect x="152" y="220" width="13" height="13" fill="#6aaeff"/><text x="170" y="232" font-size="15" text-anchor="start" fill="#a9b7c6">ganho próprio</text><rect x="280" y="220" width="13" height="13" fill="#facc15"/><text x="298" y="232" font-size="15" text-anchor="start" fill="#a9b7c6">informação</text></svg>
```

Três leituras.

**A segunda via quase não informa.** Sessenta pedidos em cinco meses mostram um defeito de 1 em 500 em 11% das vezes, e a jornada só exercita metade do caminho. A informação vale 1,8, menos do que o ganho próprio de 2, que já era pequeno. Amara tinha razão sobre o risco. O problema é o silêncio: a equipe terminaria sem saber se o jeito é bom ou se teve sorte.

**A matrícula informa tudo, e cobra 36 por isso.** Ela é a melhor professora da folha e a mais cara. O dano esperado passa o valor da informação.

**Ver notas ganha pela coluna do meio-termo.** Informa 70% do que a matrícula informa e custa 1,6.

A conta também diz o que faria Lia mudar de ideia. A matrícula passa à frente quando o dano dela cai de 90 para menos de 65,5. Isso transforma uma briga em tarefa: existe um jeito de a falha na matrícula custar menos? Uma lista de espera em papel na secretaria, talvez, ou a garantia por escrito de que ninguém perde a vaga por erro do sistema. **Quem quer começar pela mais valiosa deve trabalhar no dano, e não no discurso.**

::: limite O que esta conta esconde
Há um defeito só, e na vida há muitos. A equipe conhece $p$, e ninguém conhece. Os pedidos são tratados como independentes, e cem acessos da mesma pessoa contam menos do que cem pessoas. O dano aparece em dinheiro, e perder uma vaga na universidade não se paga em dinheiro. Use a conta para achar **qual número muda a resposta**. O número certo, ela não dá.
:::

## Quem duvida precisa de uma prova mais forte
A conta anterior supôs que o programa seguiria de qualquer jeito. Heitor não pensa assim. Ele promete apoio *se* vir algo antes da matrícula. Para ele, sem novidade, a resposta é não.

Mude a chance de defeito de 40% para 60%. Agora $(1-p)G - pL = 40 - 48 = -8$: sem informação, o melhor é não fazer o programa. O que vale uma primeira jornada para quem está nessa posição?

::: teorema O mínimo para mudar um não
Se $(1-p)G < pL$, o valor da informação de uma jornada que mostra o defeito com chance $d$ é $\max\{0,\ (1-p)G - p(1-d)L\}$. Ele é zero enquanto
$$ d \le 1 - \frac{(1-p)\,G}{p\,L}. $$
:::

::: demonstracao
Sem a jornada, a decisão é não seguir, e o resto vale zero. Com a jornada, há dois casos. Se o defeito aparece, a decisão continua sendo não seguir, e o resto vale zero. Se não aparece, seguir vale $(1-p)G - p(1-d)L$, já ponderado pelas chances. Quem decide só segue se isso for positivo. O valor é, então, o maior entre zero e essa quantia. Ela é negativa ou nula exatamente quando $p(1-d)L \ge (1-p)G$, que é a condição do enunciado.
:::

Com os números de Heitor, o mínimo é $1 - 40/48 \approx 0{,}17$. A segunda via mostra o defeito com chance 0,06. **Para Heitor, uma segunda via perfeita vale zero.** Ele pode aplaudir, e continuará decidindo não.

```svg alt="Duas linhas de valor da informação: a de quem acredita sobe desde zero até 32; a de quem duvida fica em zero até 17% e sobe até 40" legenda="Na vertical, quanto a informação vale. Para quem já aprovou o programa, qualquer prova ajuda um pouco. Para quem ia recusar, uma prova fraca não vale nada: o ponto vermelho marca onde ela começa a mudar a decisão."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M56 24V204H384" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M56 204.0L376 69.6" stroke="#34d399" stroke-width="4" fill="none"/><path d="M56 204.0H109.3L376 36.0" stroke="#facc15" stroke-width="4" stroke-dasharray="9 6" fill="none"/><circle cx="109.3" cy="204.0" r="7" fill="#fb8b8b"/><text x="250" y="64" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">quem duvida</text><text x="378" y="156" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">quem acredita</text><text x="114" y="224" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">17%</text><text x="56" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="216.0" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text><text x="376" y="224" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><text x="48" y="125.0" font-size="15" text-anchor="end" fill="#a9b7c6">20</text><text x="48" y="41.0" font-size="15" text-anchor="end" fill="#a9b7c6">40</text><text x="220" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">chance de a primeira mostrar o defeito</text></svg>
```

Repare no lado direito do gráfico. Quando a prova é forte, ela vale **mais** para quem duvida (40) do que para quem acredita (32). Faz sentido: para quem já ia seguir, a informação evita uma perda; para quem ia recusar, ela abre um ganho que não existiria. A consequência para a escolha é prática. Pergunte antes qual é a posição de quem decide. Se for "sim, a menos que", quase qualquer primeira jornada ajuda. Se for "não, a menos que", economize: uma primeira jornada fraca gasta os cinco meses e o apoio, e devolve o mesmo não.

Quanto pode valer uma informação, no máximo, e por que uma informação que não muda a decisão vale zero, são assuntos de [aula:opcoes], onde o piloto é visto como o direito de desistir.

## A ordem não muda quantas lições existem; muda quem paga por elas
Agora olhe a fila inteira, e não só a frente dela. Migrar pede habilidades que a equipe ainda não tem: desviar, voltar, aguentar volume, comparar resultados, gravar nos dois lados, atravessar um pico. Cada uma dessas lições será usada pela primeira vez em *alguma* jornada. Na primeira vez há uma chance $q$ de errar. Nas seguintes, suponha que não.

Se a lição "gravar" for usada pela primeira vez na matrícula, o erro cai na matrícula. Se for usada antes no trancamento, cai no trancamento. **O número de lições é o mesmo em qualquer ordem. O que a ordem escolhe é onde cada primeira vez acontece.**

::: teorema Para machucar menos, siga a ordem crescente de dano
Cada jornada $j$ usa um conjunto de lições $K_j$ e causa um dano $h_j$ para cada lição que falha nela. Se só a primeira vez de cada lição pode falhar, com chance $q$, o dano esperado total é o menor possível quando as jornadas seguem a ordem crescente de $h_j$.
:::

::: demonstracao
O dano esperado de uma ordem é $q \sum_s h_{f(s)}$, em que $f(s)$ é a primeira jornada da ordem que usa a lição $s$. Essa jornada é uma das que usam $s$, portanto $h_{f(s)} \ge \min_{j:\, s \in K_j} h_j$. Somando sobre as lições, nenhuma ordem fica abaixo de $q \sum_s \min_{j:\, s \in K_j} h_j$.

Na ordem crescente de $h$, a primeira jornada que usa $s$ é, por definição, a de menor dano entre as que usam $s$. Ela atinge o mínimo para **todas** as lições ao mesmo tempo. Logo, atinge o piso.
:::

O teorema dá razão a Amara: olhando só o dano, a segunda via vai primeiro. Falta o outro lado, que é o tempo de quem espera. O programa soma os dois. Cada semana de espera custa o valor que a jornada entregaria, e cada primeira vez de uma lição custa o dano da jornada em que acontece. Ele experimenta as 120 ordens de cinco jornadas e mostra as três primeiras posições da melhor, para várias chances de errar.

```python rodar
from itertools import permutations

TODAS = set("desviar voltar volume comparar gravar pico".split())

# jornada: (semanas, valor por semana, dano, lições que usa)
jornadas = {
    "segunda via": (3, 1, 1, {"desviar"}),
    "ver notas": (5, 4, 3, {"desviar", "voltar", "volume"}),
    "histórico": (6, 3, 6, {"desviar", "comparar"}),
    "trancamento": (8, 8, 40, {"desviar", "voltar", "gravar"}),
    "matrícula": (12, 15, 90, TODAS),
}


def custo(ordem, falha):
    fim, espera, dano, sabe = 0, 0, 0.0, set()
    for nome in ordem:
        semanas, valor, estrago, licoes = jornadas[nome]
        fim += semanas
        espera += valor * fim
        dano += falha * estrago * len(licoes - sabe)
        sabe |= licoes
    return espera + dano


def melhor(falha):
    return min(permutations(jornadas), key=lambda o: custo(o, falha))


for falha in (0.0, 0.1, 0.2, 0.5, 1.0):
    print(f"{falha:4.0%}", " > ".join(melhor(falha)[:3]))
```

A resposta depende de um número só, e ele fala da **equipe**, não das jornadas.

- Uma equipe que não erra na primeira vez deve começar pela matrícula. É a que rende mais por semana.
- A virada acontece perto de 13%. Acima disso, ver notas vai na frente.
- Com 50%, o trancamento entra antes da matrícula, para aprender a gravar em um lugar mais barato.
- Com 100%, a matrícula vai para o quarto lugar.

E a segunda via? Nunca aparece entre as três primeiras. Seguir a ordem crescente de dano, com ela na frente, baixa o dano esperado de 56 para 29 quando $q$ é 20%, e aumenta o custo da espera de 602 para 763. O teorema continua verdadeiro. Ele responde a uma pergunta que ninguém deveria fazer sozinha.

Esta conta explica uma discordância que parece de opinião. A pessoa experiente e a prudente podem ter as mesmas notas e os mesmos pesos, e recomendar ordens opostas, porque imaginam equipes diferentes. Antes de discutir a jornada, discuta $q$: **das últimas cinco coisas que fizemos pela primeira vez, quantas deram problema?** Se a equipe trouxer alguém que já migrou, $q$ cai, e a matrícula sobe na fila. É a terceira condição de validade da decisão, que a primeira passada já anunciava.

::: limite Onde o modelo é mais bonito do que a vida
As lições não são ligadas e desligadas; a segunda vez também erra, com menos frequência. Uma lição aprendida em um lugar pode não servir no outro, e a aula volta a isso no caso dos benefícios. As jornadas têm dependências que proíbem certas ordens. E o dano de várias lições na mesma jornada talvez não some: uma semana de matrícula parada já é o pior caso, quer falhe uma coisa, quer falhem três.
:::

# linhas
## Pesos primeiro: o que eles conseguem e o que não conseguem decidir
A linha 1 da folha combina pesos antes de ver notas. A razão de Lia foi política: depois das notas, qualquer pessoa ajusta o peso até ganhar. Há também uma razão matemática para não se preocupar demais com eles.

Uma jornada **domina** outra quando tem nota maior ou igual em todos os critérios, e maior em pelo menos um. Ver notas (3, 5, 5, 4) domina a segunda via (1, 5, 4, 1).

::: lema Quem é dominada não vence com peso nenhum
Se todos os pesos são positivos ou nulos e a jornada $a$ domina $b$, a soma de $b$ nunca passa a de $a$.
:::

::: demonstracao
A diferença das somas é $\sum_i w_i (a_i - b_i)$. Cada termo é o produto de um peso não negativo por uma diferença não negativa. A soma é maior ou igual a zero.
:::

A consequência economiza reunião. **Retire as dominadas antes de falar em pesos.** A segunda via sai da folha sem que ninguém precise discutir se segurança vale 3 ou 4. Sobram ver notas e matrícula, e entre as duas há uma troca de verdade.

Quanto da decisão depende dos pesos? O programa distribui 100 pontos entre os quatro critérios, de dez em dez, de todas as formas possíveis, e conta quem vence.

```python rodar
from itertools import product

# notas em valor, risco baixo, costura e aprendizado
notas = {
    "ver notas": (3, 5, 5, 4),
    "matrícula": (5, 1, 2, 5),
    "segunda via": (1, 5, 4, 1),
}


def placar(passos=10):
    vitorias = {nome: 0 for nome in notas} | {"empate": 0}
    for pesos in product(range(passos + 1), repeat=4):
        if sum(pesos) != passos:
            continue
        somas = {nome: sum(p * n for p, n in zip(pesos, linha)) for nome, linha in notas.items()}
        topo = max(somas.values())
        donos = [n for n, s in somas.items() if s == topo]
        chave = donos[0] if len(donos) == 1 else "empate"
        vitorias[chave] += 1
    return vitorias


resultado = placar()
total = sum(resultado.values())
print("combinações de pesos:", total)
for nome, vezes in resultado.items():
    print(f"{nome:12}{vezes:4}{vezes / total:7.1%}")
```

Ver notas vence em 73% das distribuições. Não leia isso como "73% de chance de estar certa": as distribuições não são igualmente razoáveis. Leia assim: para a matrícula ganhar, o grupo precisa defender uma das 71 combinações em que ela vence. Em todas elas, valor e aprendizado somam pelo menos 70 dos 100 pontos, e o risco fica com no máximo 30. Alguém defende isso em voz alta? Se sim, a conversa é sobre esse peso, e não sobre as jornadas. O limite da soma, e os outros jeitos de juntar notas, estão em [aula:tradeoff].

## Valor: para quem, e quem consegue ver
A nota de valor junta duas coisas que se separam na primeira jornada.

**Valor entregue** é o quanto a vida de alguém melhora. **Valor visível** é o quanto essa melhora chega a quem decide o futuro do programa. Trocar o motor de cálculo da mensalidade por um igual, mais barato de manter, pode ter muito valor entregue e nenhum visível. A tela de notas tem os dois, em dose média.

Na sétima jornada, a visibilidade é vaidade. Na primeira, é sustento: o programa ainda não tem crédito. Por isso Cartwright e colegas querem uma peça com receita suficiente para que a escolha importe [@cartwright2021, exemplo da seguradora]. O perigo mora ao lado. Quem escolhe *só* pelo visível escolhe uma fachada bonita sobre o mesmo sistema velho, e a parte "Quebre de propósito" conta o que aconteceu com 25 serviços escolhidos para dar exemplo.

Uma pergunta separa as duas: **se ninguém publicasse a notícia, quem notaria a diferença, e em que dia?** Para ver notas, a resposta é "quem estuda, na segunda-feira". Para a segunda via, "umas doze pessoas por mês". Se a resposta for "quem lê o relatório", o valor é da vitrine.

## Risco baixo: três perguntas dentro de uma nota
O 5 de ver notas esconde três respostas diferentes. Vale escrevê-las.

1. **Se falhar, o que quebra?** A tela não abre. Ninguém perde nota, vaga nem dinheiro.
2. **Quanto tempo até voltar?** Minutos, se o desvio for uma configuração e ninguém tiver gravado nada. O que entra nessa conta está em [aula:reversivel].
3. **Quem é atingido, e quem não consegue se defender?** Um estudante que precisa do boletim para renovar uma bolsa *hoje* é atingido de um jeito que a média não mostra.

A terceira pergunta quase nunca entra na nota. Ela muda a jornada escolhida, ou pelo menos o dia da estreia. A tela de notas é inofensiva em abril e delicada na semana em que saem os editais de bolsa.

E há o risco que a folha não tem: **o risco de não começar por ela.** O sistema antigo continua atendendo a matrícula. Se ele cair sozinho na próxima semana de pico, a decisão prudente terá sido a perigosa. A primeira condição de validade da decisão existe por isso. Notas em escala têm outros defeitos, que [aula:matrizrisco] demonstra: não multiplique valor por risco sem ler aquela aula.

## Costura: o critério que não se soma
As outras três notas admitem troca. Um pouco menos de valor por um pouco menos de risco é uma escolha razoável. A costura, não: sem ponto de desvio, não existe migração por partes daquela jornada. A primeira passada mostrou a soma escondendo esse zero.

A regra geral tem duas etapas: primeiro o que **elimina**, depois o que **pontua**. O cuidado está em não deixar a lista de eliminação crescer. Cada "isto é obrigatório" que entra nela tira jornadas da mesa sem discussão. Duas perguntas ajudam a manter a lista curta:

- *Se esta condição falhar, a jornada fica pior ou fica impossível?* Só o impossível elimina.
- *A condição pode ser criada com trabalho?* Se pode, vira tarefa com custo, como a do boleto, e a jornada volta para a lista depois.

A segunda pergunta tem um efeito curioso. **Abrir uma costura às vezes é a melhor primeira jornada.** Na migração do sistema de problemas em automóveis, a primeira peça refeita foi uma tela de entrada, e foi ela que passou a dividir o tráfego entre o sistema velho e o novo [@fritzsch2019, p. 3]. Uma peça de valor modesto comprou a possibilidade de todas as outras. Na folha, isso aparece como aprendizado alto e valor baixo, e o grupo tende a subestimar. A migração por partes de um sistema em uso, com a operação de pé durante a troca, já era proposta e medida em um sistema real no começo dos anos 2000 [@bianchi2003]. As opções de costura são assunto de [aula:strangler].

## Aprendizado: conte as voltas, e não os pedidos
A nota de aprendizado costuma ser dada pelo volume. A matrícula tem 12 mil pedidos em poucos dias, logo ensina muito. Há duas coisas diferentes aí.

**O volume mostra defeitos.** Suponha que a tela nova recebeu $n$ pedidos independentes e nenhum falhou. Qual a maior taxa de falha compatível com isso?

::: lema A regra do três
Se nenhum de $n$ pedidos independentes falhou, toda taxa de falha maior que $3/n$ teria dado esse resultado limpo com chance menor que 5%.
:::

::: demonstracao
Com taxa $r$, a chance de nenhuma falha é $(1-r)^n \le e^{-rn}$, porque $1-r \le e^{-r}$. Se $r > 3/n$, então $e^{-rn} < e^{-3} \approx 0{,}0498$.
:::

Com 40 mil acessos limpos, a taxa de falha fica, com essa confiança, abaixo de 1 em cada 13 mil. Com os 60 da segunda via, abaixo de 1 em 20. É a diferença entre saber e torcer.

**As repetições ensinam a consertar.** Aprender exige mudar algo e olhar de novo. Conte quantas vezes, em cinco meses, a equipe consegue fazer isso.

```svg alt="Cinco meses em três linhas: ver notas tem 21 pontos, um por semana; segunda via tem 5; matrícula tem um único ponto no fim" legenda="Leia da esquerda para a direita. O volume da matrícula é enorme e cabe em um ponto só. Quem aprende por tentativa precisa de muitos pontos, e não de um ponto grande."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="153.8" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">mês 1</text><path d="M128.0 34V186" stroke="#334155" stroke-width="1.5"/><text x="205.4" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><path d="M179.6 34V186" stroke="#334155" stroke-width="1.5"/><text x="257.0" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><path d="M231.2 34V186" stroke="#334155" stroke-width="1.5"/><text x="308.6" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><path d="M282.8 34V186" stroke="#334155" stroke-width="1.5"/><text x="360.2" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><path d="M334.4 34V186" stroke="#334155" stroke-width="1.5"/><path d="M386 34V186" stroke="#334155" stroke-width="1.5"/><text x="14" y="67" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Ver notas</text><path d="M128 62H386" stroke="#34d399" stroke-width="1.5" opacity=".5"/><circle cx="134.1" cy="62" r="4" fill="#34d399"/><circle cx="146.4" cy="62" r="4" fill="#34d399"/><circle cx="158.7" cy="62" r="4" fill="#34d399"/><circle cx="171.0" cy="62" r="4" fill="#34d399"/><circle cx="183.3" cy="62" r="4" fill="#34d399"/><circle cx="195.6" cy="62" r="4" fill="#34d399"/><circle cx="207.9" cy="62" r="4" fill="#34d399"/><circle cx="220.1" cy="62" r="4" fill="#34d399"/><circle cx="232.4" cy="62" r="4" fill="#34d399"/><circle cx="244.7" cy="62" r="4" fill="#34d399"/><circle cx="257.0" cy="62" r="4" fill="#34d399"/><circle cx="269.3" cy="62" r="4" fill="#34d399"/><circle cx="281.6" cy="62" r="4" fill="#34d399"/><circle cx="293.9" cy="62" r="4" fill="#34d399"/><circle cx="306.1" cy="62" r="4" fill="#34d399"/><circle cx="318.4" cy="62" r="4" fill="#34d399"/><circle cx="330.7" cy="62" r="4" fill="#34d399"/><circle cx="343.0" cy="62" r="4" fill="#34d399"/><circle cx="355.3" cy="62" r="4" fill="#34d399"/><circle cx="367.6" cy="62" r="4" fill="#34d399"/><circle cx="379.9" cy="62" r="4" fill="#34d399"/><text x="14" y="115" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Segunda via</text><path d="M128 110H386" stroke="#6aaeff" stroke-width="1.5" opacity=".5"/><circle cx="153.8" cy="110" r="4" fill="#6aaeff"/><circle cx="205.4" cy="110" r="4" fill="#6aaeff"/><circle cx="257.0" cy="110" r="4" fill="#6aaeff"/><circle cx="308.6" cy="110" r="4" fill="#6aaeff"/><circle cx="360.2" cy="110" r="4" fill="#6aaeff"/><text x="14" y="163" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Matrícula</text><path d="M128 158H386" stroke="#fb8b8b" stroke-width="1.5" opacity=".5"/><circle cx="377.0" cy="158" r="9" fill="#fb8b8b"/><text x="200" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">cada ponto: uma chance de mudar algo e ver</text></svg>
```

Ver notas dá umas 21 voltas, uma por semana. A matrícula dá uma. Se algo sair torto na terça-feira do pico, a próxima chance de testar o conserto é daqui a seis meses. Uma jornada pode ter **muito volume e pouca repetição**, e a nota única esconde a diferença. Para mostrar um defeito, volume. Para aprender a trabalhar, repetição.

A conta tem uma armadilha. Quarenta mil acessos em uma semana de abril são uma semana de abril. Não incluem a virada do semestre, o dia em que as notas finais saem nem a madrugada da cópia de segurança. Os pedidos não são independentes, e a regra do três fica otimista. Liste os **dias diferentes** do calendário e veja quantos a primeira jornada atravessa.

## A folha de perguntas vale mais do que a nota
Trocar a nota de aprendizado por uma lista resolve quase todos os problemas anteriores. Escreva o que o programa precisa saber. Depois marque qual jornada responde.

| O que precisamos saber | Ver notas | Matrícula | Segunda via |
|---|---|---|---|
| O desvio aguenta o volume de um dia comum? | sim | sim | não |
| Dá para voltar em minutos? | sim | sim, com medo | sim |
| Os números do novo batem com os do antigo? | sim | sim | em parte |
| Conseguimos gravar nos dois lados sem perder nada? | não | sim | não |
| O novo aguenta a semana de pico? | não | sim | não |
| A secretaria confia no que vê? | sim | sim | quase ninguém vê |
| Sabemos desligar a parte antiga? | sim | não, por anos | sim |

Três usos para a tabela.

**Ela mostra o que a segunda jornada precisa ter.** Ver notas deixa duas perguntas abertas: gravar e atravessar o pico. A segunda jornada deve responder à primeira delas em um lugar barato. O trancamento de disciplina grava pouco, e fora do pico. A sequência deixa de ser "da mais fácil para a mais difícil" e passa a ser "a cada passo, uma dúvida nova".

**Ela impede a conclusão exagerada.** Quando ver notas der certo, alguém dirá "provamos que a migração funciona". A tabela responde: provamos quatro linhas, e a matrícula depende das outras.

**Ela denuncia a pergunta que ninguém quer fazer.** Se todas as jornadas da lista deixam a mesma linha em branco, falta uma jornada na lista.

A última linha costuma surpreender. **Saber desligar** é uma lição que só se aprende desligando, e quase todo programa a deixa para o fim. Escolha, se puder, uma primeira jornada cuja parte antiga possa ser apagada em semanas. A disciplina de apagar é de [aula:extrato].

## Se nenhuma jornada serve, corte uma mais fina
Às vezes a tabela mostra um vazio: a jornada segura não ensina, e a que ensina machuca. A saída costuma ser **fabricar** a primeira jornada, em vez de escolher uma da lista. Há quatro lugares por onde cortar.

| Corte | Na matrícula, vira | O que se perde |
|---|---|---|
| Ler antes de gravar | Consultar vagas disponíveis | A lição de gravar |
| Um momento do calendário | Matrícula fora de prazo, com 40 casos por mês | O pico |
| Uma parte do caminho | Conferir pré-requisitos, com o resto no antigo | Atravessar o sistema inteiro |
| Um grupo de pessoas | Matrícula de um curso | Quase nada do dano por pessoa |

A segunda linha é a menos lembrada e a mais rica. A matrícula fora de prazo usa as mesmas telas, as mesmas regras e a mesma gravação da matrícula do pico. Acontece toda semana. Cada caso é acompanhado por uma pessoa da secretaria, que percebe o erro e o conserta na hora. Ela tem a dificuldade da jornada mais valiosa com o dano da jornada pequena.

A última linha engana. Cortar por grupo reduz **quantas** pessoas são atingidas, e não o que acontece com cada uma, como a decisão da primeira passada avisa. Serve para limitar o estrago, e pouco para baratear a lição.

Procure na sua jornada perigosa a versão dela que já acontece devagar. Quase toda operação crítica tem uma: o pagamento avulso, o pedido por telefone, a segunda chamada.

## Duas dúvidas juntas não valem a soma das duas
Se ver notas responde a quatro perguntas e a segunda via a duas, vale fazer as duas ao mesmo tempo? Howard avisou, no mesmo artigo de 1966, que tirar juntas duas dúvidas independentes pode ter um valor diferente da soma dos valores de tirar cada uma [@howard1966]. Pode ser menos e pode ser mais.

Um exemplo inventado mostra o "mais". O programa rende 100 se o desvio *e* a gravação funcionarem, e perde 80 se qualquer um falhar. Cada um funciona com chance de 60%, sem relação entre si. A chance de os dois funcionarem é 36%. Seguir às cegas vale $0{,}36 \times 100 - 0{,}64 \times 80 = -15{,}2$: o melhor é não seguir.

- Saber só do desvio: se ele funciona, a chance total sobe para 60%, e seguir vale $60 - 32 = 28$. Isso acontece 60% das vezes. O valor é 16,8.
- Saber só da gravação: pela simetria, 16,8.
- Saber dos dois: segue-se só quando ambos funcionam. O valor é $0{,}36 \times 100 = 36$.

A soma das partes é 33,6 e o conjunto vale 36. Agora o "menos": se o programa já fosse bom o bastante para seguir às cegas, uma das duas informações costuma cobrir parte do que a outra cobriria.

A lição para a escolha: **uma jornada que responde a duas perguntas ligadas pode valer mais do que duas jornadas que respondem a uma cada.** E a ordem de investigar não precisa seguir a ordem de importância das perguntas. Quando as dúvidas são independentes e cada uma pode encerrar o projeto sozinha, existe uma regra para a ordem de testá-las, demonstrada em [aula:opcoes].

# quebre
## A mais fácil: o piloto que ficou sem o que testar
O Reino Unido decidiu juntar seis benefícios sociais em um só, o Universal Credit. O plano previa um piloto em abril de 2013, a seis meses do lançamento nacional. O órgão de auditoria do Parlamento acompanhou o programa e deixou a história em dois relatórios.

Em 2011, o piloto teria quatro cidades e quase todos os tipos de pedido: desemprego, doença, renda mínima, moradia, crédito para quem trabalha e ganha pouco, crédito por filhos, casais. No plano de 2012 sobrou um tipo. Em abril de 2013, o piloto abriu em **uma** cidade, só para pedidos novos de gente solteira, sem filhos, apta ao trabalho, com moradia, conta em banco e documento em ordem [@nao2013, p. 22 e 23].

```svg alt="Tabela de sete tipos de pedido em três momentos. Em 2011 todos estavam no piloto; em 2012 e em abril de 2013 só o de desemprego" legenda="Compare a primeira coluna com as outras duas. O nome do piloto continuou o mesmo enquanto quase tudo o que ele deveria testar saía dele. Quadro refeito a partir da figura 8 da auditoria."
<svg viewBox="0 0 400 273" font-family="system-ui"><rect width="400" height="273" fill="#0f1419"/><text x="222" y="20" font-size="15" text-anchor="middle" fill="#a9b7c6">plano</text><text x="222" y="37" font-size="15" text-anchor="middle" fill="#a9b7c6">2011</text><text x="290" y="20" font-size="15" text-anchor="middle" fill="#a9b7c6">plano</text><text x="290" y="37" font-size="15" text-anchor="middle" fill="#a9b7c6">2012</text><text x="358" y="20" font-size="15" text-anchor="middle" fill="#a9b7c6">abril</text><text x="358" y="37" font-size="15" text-anchor="middle" fill="#a9b7c6">2013</text><text x="12" y="67" font-size="15" text-anchor="start" fill="#e6edf3">Desemprego</text><circle cx="222" cy="62" r="9" fill="#34d399"/><circle cx="290" cy="62" r="9" fill="#34d399"/><circle cx="358" cy="62" r="9" fill="#34d399"/><text x="12" y="94" font-size="15" text-anchor="start" fill="#e6edf3">Doença ou invalidez</text><circle cx="222" cy="89" r="9" fill="#34d399"/><circle cx="290" cy="89" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="358" cy="89" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="12" y="121" font-size="15" text-anchor="start" fill="#e6edf3">Renda mínima</text><circle cx="222" cy="116" r="9" fill="#34d399"/><circle cx="290" cy="116" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="358" cy="116" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="12" y="148" font-size="15" text-anchor="start" fill="#e6edf3">Moradia</text><circle cx="222" cy="143" r="9" fill="#34d399"/><circle cx="290" cy="143" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="358" cy="143" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="12" y="175" font-size="15" text-anchor="start" fill="#e6edf3">Trabalho com renda baixa</text><circle cx="222" cy="170" r="9" fill="#34d399"/><circle cx="290" cy="170" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="358" cy="170" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="12" y="202" font-size="15" text-anchor="start" fill="#e6edf3">Crédito por filhos</text><circle cx="222" cy="197" r="9" fill="#34d399"/><circle cx="290" cy="197" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="358" cy="197" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="12" y="229" font-size="15" text-anchor="start" fill="#e6edf3">Casais e casos difíceis</text><circle cx="222" cy="224" r="9" fill="#34d399"/><circle cx="290" cy="224" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="358" cy="224" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="261" font-size="15" text-anchor="middle" fill="#a9b7c6">cheio: incluído; vazio: fora</text></svg>
```

Cada corte teve um motivo sensato. O órgão adiou três cidades para não atrapalhar a operação e ter controle [@nao2013, p. 22]. O resultado foi um piloto que não fazia o que o programa precisava saber. Mudanças na vida da pessoa eram informadas por telefone. A renda era calculada à mão. Uma revisão do próprio governo apontou que ele não daria conta de grandes volumes, porque os casos complexos eram tratados à mão [@nao2013, p. 20 e 23]. E o objetivo central da política, levar mais gente ao trabalho, não estava dentro dele [@nao2013, p. 20].

Houve boa notícia, e ela era verdadeira: mais de 90% dos pedidos começavam pela internet, contra uma meta de 50% [@nao2013, p. 22]. Agora pergunte *de quem*. Pessoas solteiras, com conta em banco e sem complicação. O número diz muito sobre elas e pouco sobre as outras.

O segundo relatório, de novembro de 2014, mostra o preço de aprender no lugar errado.

- O plano era levar o serviço simples a todo o país. A auditoria registrou que isso ensinaria pouco sobre os casos complexos, a não ser que a vida de alguém mudasse no caminho [@nao2014, p. 9 e 35].
- Quando casais passaram a ser aceitos, vieram cerca de 400 pedidos em quatro meses. Esperavam-se 3 mil [@nao2014, p. 38]. Uma jornada pode estar aberta e ainda assim não ensinar, por falta de gente.
- Dos sistemas feitos até ali, que custaram 196 milhões de libras, o órgão esperava reaproveitar 34 milhões, 17%, no serviço definitivo [@nao2014, p. 55].

Seria injusto parar aqui. O mesmo relatório diz que a operação real trouxe melhorias: o compromisso assinado com quem procura trabalho, testado ali, foi adotado em todas as agências [@nao2014, p. 9]. O piloto ensinou **a atender**. Não ensinou **se o sistema aguentaria**. E houve muitos outros problemas, de gestão, de contrato e de cultura, que a escolha do piloto não explica. A leitura de que o recorte virou obstáculo é da aula, apoiada no que os auditores escreveram.

O sinal de alerta que dá para copiar é a figura. **Guarde a primeira versão da lista do que a primeira jornada deveria provar.** A cada redução de escopo, risque da lista a pergunta que saiu junto. Quando sobrar só o que ninguém duvidava, a jornada ainda pode valer a pena por outro motivo, mas já não é um teste.

## A escolhida pelo vizinho: o hospital de Spokane
Em 2018 o Departamento de Assuntos de Veteranos dos Estados Unidos contratou um sistema de prontuário para substituir o seu, com mais de 40 anos. São 170 centros médicos. Qual seria o primeiro?

A região foi escolhida por um motivo lógico: a Defesa já usava o mesmo sistema ali perto, e suas lições seriam aproveitadas [@oig2020, p. 3]. O primeiro centro foi o de Spokane, com 36 leitos hospitalares e quatro clínicas [@oig2020, p. 1]. Pequeno, próximo de quem já tinha feito, com direção engajada. No papel, uma primeira jornada de manual.

As lições do vizinho chegaram, e eram ruins. Na Defesa, a produtividade ainda estava 30% abaixo 18 meses depois da troca [@oig2020, p. i]. A direção de Spokane planejou com esse número. Mas partes do sistema não ficariam prontas a tempo, entre elas a renovação de receitas pela internet, a forma mais usada ali. Na data prevista, o hospital operaria com até 84 improvisos para cobrir 62 sistemas em risco de faltar. Os inspetores avisaram, antes da estreia, que isso trazia risco para os pacientes [@oig2020, p. ii]. A data foi adiada. O sistema entrou em outubro de 2020.

Quatro dias depois, alguém abriu um chamado sobre pedidos médicos perdidos. O sistema novo mandava para uma fila sem dono os pedidos com destino mal preenchido, e **não avisava quem pediu**. Até junho de 2021 foram mais de 11 mil. A revisão clínica encontrou 149 casos de dano a pacientes, dois deles graves [@oig2022, p. i e ii]. O departamento contestou a contagem dos 11 mil, dizendo que parte não deveria estar ali [@oig2022, apêndice C].

Depois de cinco centros, em abril de 2023, o departamento parou tudo para corrigir o sistema e padronizar o jeito de trabalhar. A pausa durou cerca de três anos [@gao2026, p. 2]. Em 2026 a implantação voltou: 13 centros em seis meses, um ritmo muito maior que o dos primeiros. Segundo o departamento, quatro deles cumprem em geral as metas; a auditoria ressalva que não verificou a qualidade desses dados e que a pesquisa de satisfação ainda não terminou [@gao2026, destaques e p. 3].

O que o caso ensina sobre a **escolha**, separado do que ensina sobre a execução:

- **Pequeno não é o mesmo que inofensivo.** Trinta e seis leitos limitam quantas pessoas são atingidas. Para cada uma, o dano é inteiro.
- **A primeira jornada estreia com o sistema menos pronto.** Quem vai na frente recebe o produto mais verde de todos. Se a jornada não tolera improviso, ela não pode ser a primeira, por melhor que seja a direção do lugar.
- **O defeito grave era silencioso.** Nenhuma nota de risco o previu. Ele apareceu quando alguém reclamou. A primeira jornada precisa de um jeito de perceber o que *não* chegou, além do que deu erro.
- **A lição custa tempo.** O próprio departamento passou a usar um perfil de risco de prontidão para definir a sequência dos hospitais [@va2021, p. 4]. Isso é aprender. Foi depois.

Não sabemos se outro hospital teria ido melhor. Um maior talvez tivesse ido pior.

## A pequena demais: cem gestantes e cem profissionais
Na Dinamarca, um portal nacional de saúde testou um prontuário eletrônico da gravidez. O piloto foi desenhado com capricho: dez médicos de família, uma clínica de parteiras com um grupo de cinco pessoas, um hospital e cerca de cem mulheres, por doze meses. Pouca gente, usando sempre, para todos ficarem fluentes [@hertzum2012, p. 8 e 9 do manuscrito].

Funcionou nos consultórios. No hospital, desabou. Ninguém escolhe a hora do parto, e os plantões rodam. Para atender cem mulheres que podiam chegar a qualquer momento, era preciso que **mais de cem** médicos e enfermeiros usassem o sistema. Cada um o encontrava uma vez ou outra, nunca aprendia, e o via como estorvo. Para que todos praticassem, o piloto teria de incluir mais de mil gestantes, e já não seria piloto [@hertzum2012, p. 9 do manuscrito]. Foi encerrado antes de sete meses, sem conclusão. Os pesquisadores que acompanharam o caso apontam três dificuldades: definir o recorte, lidar com o imprevisto e manter o compromisso de quem testa e de seus chefes [@bansler2010].

O mesmo artigo traz o contraste. Em uma unidade de AVC, outro prontuário foi usado por **cinco dias**, depois de cinco meses de preparo, com uma equipe de apoio que simulava à mão, 24 horas por dia, a ligação com o resto do hospital. Ensinou muito, inclusive o que ninguém tinha previsto [@hertzum2012, p. 7 e 9 do manuscrito].

A regra que sai daí é aritmética. **Conte quantas vezes por semana cada pessoa que trabalha com a jornada vai encontrar o jeito novo.** Se a resposta para algum grupo for "menos de uma", esse grupo não vai aprender, e o julgamento dele sobre o sistema será sobre a falta de prática. Na universidade, é o caso da segunda via: doze pedidos por mês, divididos entre quatro atendentes, dão três encontros por mês para cada uma.

## A vistosa: 25 serviços para dar exemplo
Em 2012 o governo britânico escolheu 25 serviços de grande volume para refazer de ponta a ponta. Seriam **exemplares**, e mostrariam aos ministérios um jeito novo de trabalhar [@nao2017, p. 29]. O ministério da justiça escolheu quatro, entre eles marcar visitas a prisões, com 4,6 milhões de transações por ano segundo o próprio ministério, e disse com clareza que o valor estava também no modo de construir, para depois repetir em todos os serviços [@moj2013].

Em março de 2015, 15 estavam no ar e outros cinco abertos em teste [@gds2015]. Pelo critério "entregar algo visível", foi um sucesso. A auditoria de 2017 olhou outros critérios. Só seis dos que estavam no ar e dois dos que estavam em teste tinham serviço integrado de ponta a ponta. Dos 22 com dados, 12 tinham benefício maior que o custo em dez anos, e dez tinham custo maior. Quando o programa acabou, não havia nova iniciativa do mesmo tipo para continuar [@nao2017, p. 30].

O volume alto atendeu ao emprego de **entregar**. O de **informar** ficou no meio do caminho: refazer a tela sem mexer no sistema de trás ensina a refazer telas. Leve uma pergunta para a sua lista: *esta jornada atravessa o sistema antigo de um lado ao outro, ou para na porta?* Uma primeira jornada fina e que atravessa ensina mais do que uma larga que para na porta.

## A vitrine também tem razão, desde que tenha outro nome
Os 25 serviços foram escolhidos para mostrar. Dentro de uma equipe, essa escolha tem rosto, e quem prefere o visível quase nunca é tolo. A cena é composta e fictícia, com números inventados.

Uma empresa opera balsas entre quatro cidades de um rio largo. O sistema de travessias tem 19 anos e vai sair por partes. Há dois candidatos a abrir a fila. O **mapa ao vivo** mostra no celular onde está cada balsa. Fica pronto em 6 semanas, não toca no sistema antigo e responde a uma das seis perguntas que o programa precisa responder. **Remarcar a reserva do carro**, no porto menor, leva 11 semanas. Acontece umas 45 vezes por semana, passa pelo sistema de ponta a ponta e responde a cinco das seis. Ninguém fora do porto vai notar.

Raimunda, a diretora, quer o mapa. Em 20 semanas há a audiência que decide se a concessão continua. "Sem concessão, não existe segunda jornada", diz. Vicente, que conduz a parte técnica, acha que o mapa não ensina nada. Na reunião, o que ele diz é: "é um ótimo começo". Socorro, que atende no porto menor, não foi chamada. Ela remarca carros em um caderno quando o sistema cai.

### O silêncio de Vicente tem lógica
O cartaz da empresa manda "errar rápido". A bonificação de Vicente depende de entregar sem incidente. Fiona Lee e colegas estudaram justamente sinais que se contradizem: valores que apoiam o experimento e recompensas que não. Sob **forte** pressão de avaliação, as pessoas experimentaram menos quando os sinais brigavam. Sob pressão fraca, aconteceu o contrário: a incoerência veio com mais experimentos [@lee2004]. Lemos o resumo, de um estudo de campo seguido de um de laboratório. Ele ajuda a entender por que Vicente concordou com o mapa: a jornada que ensina é também a que pode falhar com o nome dele.

Raimunda também tem pesquisa do seu lado. Catrien Termeer e Art Dewulf defendem, para políticas públicas, avaliar o avanço por vitórias pequenas: elas dão energia a quem participa, em vez de paralisar. O mapa serve para isso. Os autores acrescentam um segundo passo, que o aplauso costuma pular: conferir se as vitórias estão **se somando** em uma mudança maior [@termeer2018]. É uma proposta, lida no resumo, e não uma medida do quanto funciona. O mapa passa no primeiro passo. No segundo, sozinho, não.

### O que Vicente disse na segunda vez
Ele voltou à sala de Raimunda com uma conta de três linhas.

- As duas em fila cabem: $6 + 11 = 17$ semanas, antes das 20 da audiência.
- Começar pela remarcação protege o aprendizado e deixa a direção 11 semanas sem nada para mostrar.
- Começar pelo mapa protege a audiência e deixa 3 semanas de folga, todas do lado da remarcação.

"Eu disse que o mapa era um ótimo começo. Não é o que penso. Ele é uma ótima **vitrine**, e a gente precisa de uma. A primeira jornada é a remarcação. Proponho o mapa na frente, com uma frase na ata."

A frase: *"O mapa mostra que sabemos entregar. Ele não prova que sabemos migrar. Isso será respondido pela remarcação, que começa na semana 7 com qualquer resultado do mapa."*

Raimunda cortou "não prova que sabemos migrar", por medo de a ata chegar à audiência. Vicente pediu que a ideia ficasse, com outras palavras. Ficou: "a capacidade de migrar será demonstrada pela remarcação". É mais fraco. Os dois assinaram.

O mapa saiu na semana 6 e teve 38 mil acessos na primeira semana. O jornal da região publicou uma foto. Na terça-feira seguinte, Raimunda perguntou: "e se a gente fizesse mais dois desses?". Vicente abriu a ata. A remarcação começou na semana 7, com Socorro na equipe, dois dias por semana. No terceiro dia ela mostrou o caderno. Metade das remarcações trocava também o **motorista**, e o sistema não tinha campo para isso.

O arranjo custou. As 3 semanas de folga foram gastas nesse campo, e a remarcação entrou no ar na véspera da audiência. Vicente dormiu mal por um mês. Se atrasasse mais, a empresa chegaria lá com um mapa bonito e nenhuma migração.

::: exercicio Dê o nome certo ao começo
Quem dirige quer abrir o programa por uma entrega vistosa que ensina pouco. Você já concordou em público. Escreva: (a) a frase com que volta atrás, em até quatro linhas; (b) a linha da ata que impede o sucesso da vitrine de adiar a jornada que ensina.
:::
::: solucao
(a) "Na reunião eu disse que era um ótimo começo, e devia ter dito mais. A entrega serve para mostrar serviço antes da audiência, e concordo com ela. Ela não toca no sistema antigo, então não saberemos se conseguimos migrar. Proponho mantê-la na frente e deixar marcada a que responde a isso." (b) "A jornada X começa no dia 14, com qualquer resultado da entrega Y. Para mudar esta data, os dois nomes abaixo assinam o motivo."

**Correção, de 0 a 5.** Corrige a própria fala sem culpar ninguém (1). Reconhece o que a vitrine compra, com o motivo de quem a quer (1). Diz o que ela não responde, em uma frase concreta (1). A linha da ata tem data e vale também em caso de **sucesso** (2). Perde um ponto quem esconde a discordância e planeja a jornada de ensino em segredo.
:::

**Um degrau acima.** Uma principal chama a vitrine de vitrine no primeiro dia, e então pode apoiá-la inteira. Uma diretora escuta a palavra "ótimo" dita depressa demais e pergunta o que falta. Raimunda tinha montado as duas coisas que calaram Vicente: a bonificação por não errar e a frase "sem concessão não existe segunda", que fazia qualquer dúvida soar como deslealdade. E só soube do motorista porque alguém, enfim, chamou quem usava o caderno.

## A de quem se ofereceu: três estreias brasileiras
O Brasil tem exemplos públicos de primeira etapa bem pensada, e cada um resolve um problema diferente.

**Nota fiscal eletrônica, 2006: sem valer.** O piloto começou em abril com 19 empresas voluntárias, em seis estados. Elas emitiam a nota eletrônica *junto* da nota em papel, e a eletrônica **não tinha validade tributária**. Em setembro, passou a ter. Em dezembro, São Paulo credenciou mais 50 voluntárias. A abertura geral veio depois [@sefazsp]. A sequência separa duas perguntas: "o sistema funciona?" e "a sociedade consegue usá-lo?". A primeira foi respondida em cinco meses sem que um erro custasse uma multa. O ponto fraco é o de Allcott: empresa grande que se oferece não representa a padaria. A página oficial conta as fases e não diz o que cada uma ensinou.

**Pix, 2020: amostra parecida com o todo.** O Banco Central marcou a operação restrita para 3 de novembro e a plena para 16 [@pix2020, art. 9º]. Na fase restrita, cada instituição escolhia quem podia *pagar*. A regra não deixou a escolha solta: a amostra devia **refletir o perfil de clientes da instituição**. Recomendava incluir funcionários, e também pessoas com conta em **mais de uma instituição** [@pix2020, art. 108 do regulamento]. A segunda recomendação é uma escolha pela informação: quem tem duas contas testa a passagem de um banco para outro, que era a novidade. O regulamento também dizia o que aconteceria com quem tivesse problema e não resolvesse [@pix2020, art. 110 do regulamento]. Esses artigos cumpriram a função e foram revogados em 2025. A ideia ficou: quem entra hoje no Pix também passa por uma etapa restrita.

**Open Finance, 2020 e 2021: do que não machuca ao que move dinheiro.** A norma fixou quatro datas. Primeiro, dados públicos de canais e produtos. Depois, cadastro e transações de clientes, com consentimento. Depois, serviços como o pagamento. Por último, os demais produtos [@openfinance2020, art. 55]. É quase a ordem crescente de dano do teorema da aula. E cobra o preço que o teorema não vê: dado público de agência e de tarifa interessa a pouca gente. Usamos a ordem da redação de maio de 2020, lida em 29 de dezembro de 2026; confira no Banco Central as datas que valeram na prática.

Os três casos têm algo que uma empresa sozinha não tem: um regulador que pode **obrigar** a segunda etapa. Onde a adesão é livre, uma primeira fase sem graça pode ser a última.

E um lembrete de que o contexto pesa. Três instituições do governo brasileiro que passaram a serviços menores ao longo de dois anos relataram menos tempo de desenvolvimento e menos risco nas publicações, e também a necessidade de automatizar publicação e vigilância [@luz2018]. A primeira jornada paga essa conta de entrada. Se o preparo não estiver no plano, a estreia parecerá um fracasso de produtividade.

## A primeira que nunca acaba
Willem van Winden e Daniel van den Buuse estudaram projetos-piloto de cidades, com casos em Amsterdã. Muitos somem depois da fase piloto. Os autores separam três jeitos de crescer: lançar para todos, ampliar o próprio projeto e repetir em outro lugar, cada um com exigências próprias [@vanwinden2017].

Nas migrações, a primeira jornada que não acaba tem três formas.

**A eterna segunda-feira.** A tela nova serve 10% das pessoas há um ano. Ninguém decide aumentar nem voltar. O sistema antigo e o novo são mantidos juntos, e o programa paga os dois.

**A ilha.** A jornada foi feita com um jeito próprio, por um time especial, e nada do que construiu serve à segunda. Foi rápida por isso.

**O troféu.** A apresentação do primeiro sucesso é usada por dois anos. A segunda jornada não tem data.

As três têm o mesmo remédio, e ele é escrito antes: **a data em que a segunda começa, e o que precisa ser verdade para isso.** Se o critério não for cumprido, o programa para e discute. O critério de cada passo é de [aula:gateonda].

## Quando a mais valiosa é mesmo a primeira
A aula insistiu nos perigos de começar pela matrícula. Seria desonesto parar aí, porque há situações em que esse é o conselho certo. As contas da parte "Veja acontecer" dizem quais.

**Quando a espera é o maior risco.** Se o sistema antigo tem chance real de cair na próxima semana de pico, o dano $h$ da matrícula existe *nos dois caminhos*. Ele deixa de contar contra ela. A comparação passa a ser entre falhar com o sistema que ninguém mais entende e falhar com o que a equipe acabou de escrever.

**Quando o dano pode ser desfeito à mão.** O 90 da conta supõe uma vaga perdida. Se a secretaria consegue garantir a vaga em papel no mesmo dia, para todos os atingidos, o dano cai para o de uma fila e uma desculpa. Isso precisa ser testado com gente e relógio. "A secretaria resolve" é uma suposição sobre o trabalho de outra pessoa.

**Quando quem decide só se convence com ela.** Para alguém na posição do não, as jornadas pequenas valem zero. Há um jeito honesto de usar isso: combinar *antes* qual resultado, na matrícula de um curso só, mudaria a decisão. Sem essa combinação, a equipe assume um risco grande para ouvir "vamos ver no semestre que vem".

**Quando a equipe já errou em outro lugar.** Com $q$ baixo, a ordem por valor é a melhor. Contratar quem já migrou, por seis meses, pode sair mais barato do que três jornadas de treino.

Nenhuma dessas condições é "porque é a mais importante". Se esse for o único argumento na mesa, a conversa ainda não começou.

## Quem paga pela sua aula?
A primeira jornada é um lugar onde se aceita errar para que os outros recebam algo melhor. Alguém ocupa esse lugar. Vale olhar quem.

A escolha mais cômoda é a de quem reclama menos: o campus pequeno, o turno da noite, o curso com menos influência. A nota de risco dessa escolha é ótima, porque a queixa não chega à reitoria. O risco não diminuiu. **Mudou de dono.** Em Spokane, quem perdeu o encaminhamento foi um paciente que não sabia ser o primeiro.

Quatro compromissos cabem em meia página:

1. **Avisar** quem está entre os primeiros, em linguagem comum, e dizer por onde reclamar.
2. **Dar saída:** um jeito de usar o caminho antigo, sem justificativa, enquanto ele existir.
3. **Cuidar primeiro** de quem foi atingido, antes de consertar o sistema.
4. **Alternar:** quem foi primeiro nesta jornada não é o primeiro na próxima.

Há ainda quem trabalha. A secretaria opera dois sistemas durante a primeira jornada. Se a carga extra não aparece no plano, ela aparece no humor das pessoas e vira "resistência à mudança". Quem opera a jornada deve dar nota a ela, e com motivo, como Zuleica fez.

## O que não encontramos
Procuramos, em bases abertas em português e inglês, um estudo que comparasse migrações parecidas com primeiras jornadas diferentes e medisse o resultado do programa inteiro. **Não encontramos nesta busca.** Também não achamos medida de quanto o que se aprende na primeira jornada chega à segunda.

O que sustenta esta aula, portanto, vem de três lugares: casos auditados, em que muita coisa acontece junto; estudos de aprendizado em foguetes, cirurgia e energia, que são vizinhos; e contas com premissas escritas. Desconfie de quem apresentar uma regra com mais certeza do que isso.

# agora
## Na segunda-feira: a escolha em noventa minutos
Reserve uma sala, quem opera as jornadas, quem decide o dinheiro e quem constrói. Leve a lista de jornadas e nenhuma nota pronta.

1. **A intenção (10 min).** Cada pessoa escreve, sem falar: "a primeira jornada precisa servir principalmente para...". Leiam as respostas. Se forem diferentes, resolvam agora.
2. **As perguntas (20 min).** O que o programa não sabe e precisa saber? Escrevam até oito perguntas. Risquem as que não mudariam nenhuma decisão.
3. **O que elimina (10 min).** Quais jornadas não têm onde desviar? Virem tarefa.
4. **A tabela (20 min).** Jornadas nas colunas, perguntas nas linhas. Quem opera a jornada preenche a coluna dela.
5. **Dano e volta (15 min).** Para cada uma que sobrou: o que acontece com a pessoa atingida, quanto tempo até voltar, quantas repetições em três meses.
6. **A escolha e a segunda (15 min).** Escolham a primeira. Escrevam a **segunda** e o que precisa acontecer para ela começar.

O resultado cabe em uma ficha. Esta é a da universidade, preenchida:

| Campo | Resposta |
|---|---|
| Primeira jornada | Ver notas, todos os cursos, com entrada aos poucos |
| Intenção principal | Aprender a operar; mostrar resultado vem em segundo |
| Perguntas que ela responde | Volume de um dia comum; voltar em minutos; números iguais; desligar a parte antiga |
| Perguntas que ela **não** responde | Gravar nos dois lados; semana de pico |
| O que tem de especial e não vai se repetir | Duas pessoas emprestadas do fornecedor; nenhuma gravação |
| Resultado que faria parar | Mais de 1 nota diferente em 1.000 comparações, ou volta acima de 15 minutos |
| Quem vai primeiro, e como sai | Sorteio de 5% por curso; link para a tela antiga no topo |
| Segunda jornada | Trancamento, fora do pico, até 40 dias depois |
| Previsões antes do resultado | Heitor: "ninguém vai notar". Zuleica: "vão ligar perguntando se a nota mudou". Lia: "a volta vai falhar na primeira vez" |

A linha das previsões custa dois minutos e é a mais divertida de reler.

**Quando não usar isto.** Se há uma jornada só, ou se todas vão mudar no mesmo dia por força de lei, a escolha não existe. Se o sistema antigo está caindo, a primeira é a que está pegando fogo, e o método é outro. Se a equipe já migrou três jornadas parecidas, use a fila comum.

## O que dizer a quem queria outra
A escolha da primeira cria uma pessoa decepcionada, e o programa vai precisar dela. Heitor queria a matrícula. Lia precisa falar com ele antes da ata. Uma conversa que funciona tem quatro partes:

- **O que ele tem razão em querer.** "A matrícula é a que mais alivia. Está escrito com nota 5, e ninguém contestou."
- **O que impede agora, em uma frase que ele possa repetir.** "Se falhar na terça do pico, alguém perde a vaga, e a gente ainda não ensaiou a volta."
- **Quando será a vez dela, e o que precisa acontecer.** "Depois de duas jornadas no ar e fora do pico. Se em 60 dias não estivermos nesse ponto, eu mesma trago a conversa de volta."
- **O que ele ganha antes.** "Em seis semanas você mostra a tela de notas ao conselho. A fila da matrícula ainda não terá diminuído, e é melhor que você ouça isso de mim."

A última frase custa a dizer. Quem a omite passa cinco meses devendo uma explicação.

## Exercícios
::: exercicio 1. Primeira ou número 1?
Diga, em cada caso, se a jornada é "a primeira" no sentido da aula ou apenas a que vai na frente: (a) uma rede de bibliotecas começa pela renovação de empréstimos e já assinou contrato para as outras nove telas, com datas; (b) uma cooperativa começa pelo cadastro de sócios, e o conselho só libera o dinheiro da segunda etapa depois de ver o resultado; (c) uma prefeitura começa pelo agendamento de vacinas porque a lei exige que ele mude até março.
:::

::: solucao
(a) É a número 1. O resultado não muda nada, porque o resto está contratado. Ainda pode ensinar *como* fazer, e vale perguntar se o contrato permite mudar a ordem. (b) É a primeira: existe uma decisão esperando. Falta saber que resultado faria o conselho dizer não. (c) É a número 1, por obrigação. A lei escolheu. A equipe pode aproveitar para aprender, e deve procurar outra jornada, menor e anterior, para fazer o papel de primeira, se houver tempo.
:::

::: exercicio 2. A conta com outros números
Uma rede de farmácias populares vai migrar a consulta de estoque ou a venda com receita. A chance de defeito é 50%, e repeti-lo no resto custaria 60. O defeito, quando existe, atinge 1 em 200 pedidos. Consulta de estoque: ganho 6, dano 2, 5 mil pedidos, exercita 40%. Venda com receita: ganho 20, dano 50, 800 pedidos, exercita 90%. Sem informação, o programa seguiria. (a) Qual vale mais? (b) Que dano na venda empataria as duas?
:::

::: solucao
(a) Consulta: $1-(0{,}995)^{5000} \approx 1$, logo $d = 0{,}40$. A informação vale $0{,}5 \times 0{,}4 \times 60 = 12$. O total é $6 - 1 + 12 = 17$. Venda: $1-(0{,}995)^{800} \approx 0{,}98$, logo $d \approx 0{,}88$. A informação vale $0{,}5 \times 0{,}88 \times 60 \approx 26{,}5$. O total é $20 - 25 + 26{,}5 = 21{,}5$. Aqui a **venda** ganha.

(b) Empata quando $46{,}5 - 0{,}5h = 17$, ou $h \approx 59$. A venda ganha com pouca folga, e a nota de dano 50 é um palpite sobre pessoas doentes que podem sair sem remédio. A resposta responsável é: "a conta favorece a venda, e não vamos decidir por ela antes de saber quem garante o remédio se o sistema falhar".
:::

::: exercicio 3. Dominância
Quatro jornadas têm notas em valor, risco baixo, costura e aprendizado: A (4, 3, 4, 3), B (3, 3, 4, 2), C (2, 5, 3, 3), D (4, 2, 4, 3). Quais podem ser descartadas antes de falar em pesos? O que muda se o critério "risco baixo" for retirado?
:::

::: solucao
A domina B (4≥3, 3≥3, 4≥4, 3≥2) e domina D (igual em tudo, melhor em risco). Sobram A e C, que trocam valor e costura por segurança. Sem o critério de risco, A (4, 4, 3) empata com D em tudo, e passa a dominar C (2, 3, 3). Retirar um critério pode *criar* dominância. É um bom teste para achar quem está sustentando uma opção: C só está na mesa por causa do risco.
:::

::: exercicio 4. Quantos dias limpos?
A tela de notas recebeu 9 mil acessos sem erro em três dias. Amara diz: "a taxa de falha é menor que 1 em 3 mil, com 95% de confiança". (a) A conta está certa? (b) Dê dois motivos para não acreditar nela. (c) O que você mediria a seguir?
:::

::: solucao
(a) Está: $3/9000 = 1/3000$. (b) Os acessos não são independentes: a mesma pessoa atualiza a página dez vezes, e a mesma turma tem o mesmo tipo de nota. E três dias comuns não incluem o fechamento do semestre. Um terceiro: "sem erro" quer dizer que ninguém *viu* erro; em Spokane, o sistema também não avisava. (c) Conte pessoas e tipos de nota diferentes, em vez de acessos. E compare a nota mostrada pelo sistema novo com a do antigo, em vez de esperar reclamação.
:::

::: exercicio 5. Quando a ordem importa menos
No modelo das lições, mostre que, se todas as jornadas usam exatamente as mesmas lições, o dano esperado depende apenas da primeira da fila. O que isso diz sobre migrar dez telas quase iguais?
:::

::: solucao
Se todas usam o conjunto $K$, a primeira jornada usa todas as lições pela primeira vez, e nenhuma outra tem primeira vez. O dano esperado é $q\,\lvert K\rvert\,h_1$, em que $h_1$ é o dano da primeira. A ordem das outras nove não altera o dano, e deve seguir a regra da fila, por valor e duração. Para dez telas iguais: escolha com cuidado a menos danosa para a estreia, e depois esqueça o risco de aprendizado e ordene pelo que rende mais. O cuidado com a ordem *inteira* só se justifica quando cada jornada traz algo novo.
:::

::: exercicio 6. Demonstração: juntar dúvidas
Um programa rende $G$ se duas condições independentes valerem, cada uma com chance $a$, e perde $L$ caso contrário. Suponha que, às cegas e também depois de conhecer só uma condição favorável, o melhor é **não** seguir. Mostre que cada informação sozinha vale zero e que as duas juntas valem $a^2G > 0$.
:::

::: solucao
Às cegas, o valor é zero, porque não se segue. Ao saber só da primeira: se ela falha, seguir daria $-L$, e não se segue; se ela vale, seguir daria $aG - (1-a)L$, que por hipótese não é positivo, e não se segue. O valor com a informação é zero, igual ao sem ela. Pela simetria, o mesmo para a segunda. Com as duas, segue-se exatamente quando ambas valem, o que acontece com chance $a^2$ e rende $G$. O valor é $a^2G$.

Consequência: um grupo que avalia as dúvidas uma a uma pode concluir, sem errar nenhuma conta, que nenhuma investigação vale a pena, quando a investigação conjunta vale. É um argumento forte a favor de uma primeira jornada fina que atravessa o sistema inteiro, e contra três testes de laboratório separados.
:::

## Um caso de qualificação: o prontuário da Serra do Mel
A cidade fictícia de Serra do Mel tem 14 unidades de saúde e um sistema de prontuário de 1998. A secretaria vai trocá-lo por partes. Todos os números são inventados.

Quatro candidatas a primeira jornada:

- **Carteira de vacinação.** Consulta e registro. 900 usos por semana, em todas as unidades. Um erro no registro pode levar alguém a tomar uma dose de novo ou a perder uma. Há um arquivo diário que o sistema antigo já exporta.
- **Renovação de receita de uso contínuo.** 2.200 por semana. É a maior fila. Falhar significa ficar sem remédio. O pedido passa por um ponto único, um serviço que outra equipe mantém e que muda em dois meses.
- **Agenda da unidade do bairro Alto.** 150 usos por semana, uma unidade só. A coordenadora se ofereceu, é respeitada e entende de tecnologia. O bairro tem a melhor internet da cidade.
- **Relatório mensal para o estado.** Uma vez por mês. Ninguém na cidade o vê. Se atrasar, a cidade perde repasse. Usa dados de todas as outras partes do sistema.

O prefeito quer anunciar algo em seis meses. O sindicato teme demissão nas recepções. A equipe tem cinco pessoas, e uma já participou de uma migração. Um relatório de 2023 diz que a exportação diária das vacinas "tem falhas ocasionais", sem número. A coordenadora do Alto diz que, se não for ela, não participará depois.

**Pedido.** Em até três páginas: recomende a primeira e a segunda jornada; diga o que cada uma ensina e o que deixa sem resposta; escreva o que faria a recomendação mudar; trate dos dados que se contradizem ou faltam; e escreva o parágrafo que você leria para o sindicato.

::: solucao Uma resposta defensável, e outra que também é
**Primeira resposta: vacinação, só consulta, em três unidades sorteadas; depois, registro.** Separar a consulta do registro cria uma jornada que lê, como ver notas, e deixa o registro para quando os números baterem. Tem repetição (900 usos por semana), gente de todo tipo e uma saída de dados pronta. Antes de tudo, uma semana medindo a exportação: quantos registros faltam por dia? Se faltar mais do que se corrige à mão, a costura não existe, e a jornada volta para a lista. A segunda é o registro de vacinas, que ensina a gravar.

**Segunda resposta: agenda no Alto, com data para sair de lá.** O aprendizado sobre operação é bom, e a adesão da coordenadora vale muito em uma equipe de cinco. O problema é Allcott inteiro: a melhor internet, a pessoa mais disposta, uma unidade só. A resposta é defensável **se** a segunda unidade for escolhida agora, por ser difícil, e se ninguém usar o resultado do Alto para prever o prazo das outras 13.

**O que quase nenhuma boa resposta escolhe.** A receita, como primeira: dano alto, equipe sem ensaio e um ponto de desvio que muda em dois meses. O relatório: uma repetição por mês e dependência de tudo. Mas ele tem uma virtude que merece uma linha: por juntar dados de todas as partes, é o melhor **teste de conferência** para as outras jornadas.

**O dado que falta.** "Falhas ocasionais" pode ser uma por ano ou uma por dia. A recomendação muda conforme o caso. Quem não notou isso escolheu com base em um adjetivo.

**O sindicato.** Um parágrafo honesto diz o que se sabe (nenhuma recepção será reduzida nesta etapa, se isso foi decidido), o que não se sabe (o que muda no trabalho depois) e quando as pessoas serão ouvidas. Prometer "ninguém perde o emprego" sem ter esse poder é falta grave.

**Critérios de correção (10 pontos).** Distingue entregar, ensaiar e informar: 2. Trata a costura como eliminatória e verifica a exportação: 2. Compara repetição, e não só volume: 1. Reconhece o desvio de quem se oferece: 1. Escreve a segunda jornada e o critério para começá-la: 2. Diz o que mudaria a recomendação, com número: 1. Fala com o sindicato sem prometer o que não pode: 1. Perde 2 pontos quem apresenta uma soma de notas sem dizer de onde vieram.
:::

## Uma pesquisa pequena e viável
**Pergunta.** A primeira jornada de uma migração prevê o prazo das seguintes?

**Método.** Estudo de casos múltiplos com 8 a 12 organizações que terminaram ao menos quatro jornadas. Para cada jornada, colete a previsão feita na véspera e o prazo real. Calcule o erro da previsão para a segunda, a terceira e a quarta jornada, com e sem a lista do que a primeira tinha de especial. Entreviste duas pessoas por organização, uma que construiu e uma que opera.

**Dado.** Registros de tarefas e atas. Documentos da época valem mais do que lembranças.

**Ameaças à validade.** Quem abandonou a migração não está na amostra, e é quem mais ensinaria; procure ao menos dois casos parados. A definição de jornada varia entre organizações. O prazo real depende de férias, contratos e crises. Com 12 casos, o estudo descreve e sugere. Não estima efeito.

**O que mudaria o conselho desta aula.** Se as previsões feitas a partir de uma primeira jornada escolhida por ser parecida com as demais não forem melhores do que as feitas a partir de uma escolhida por ser segura, a ênfase da aula em informar está exagerada.

# lembrar
## O que está firme e o que ainda é aposta
**Firme, porque se demonstra.** Uma jornada dominada não vence com peso nenhum. Uma informação que não muda a decisão vale zero, e para quem duvida existe um mínimo abaixo do qual a prova é inútil. Com lições que se aprendem uma vez, a ordem crescente de dano é a que menos machuca, e pode ser cara em tempo. Tudo isso vale dentro das premissas escritas.

**Bem apoiado, em outros lugares.** Quem vai primeiro costuma ser diferente de quem vai depois, e a diferença infla a previsão. Foi medido em um programa de energia, com amostra enorme.

**Mostrado em casos.** Recortar o piloto até sobrar o simples tira dele o que ensinaria. Um lugar pequeno pode sofrer danos graves. Um grupo que usa raramente não aprende. São casos auditados, e não experimentos.

**Aposta razoável.** Que a melhor primeira jornada costuma ser a do meio: algum valor, dano reversível, muita repetição. A experiência de consultoria e os relatos de equipes vão nessa direção, e ninguém comparou com o contrário.

## Três discussões abertas
**O risco deve ser atacado ou evitado no começo?** Boehm manda olhar para ele cedo; a prudência manda fugir. As duas posições se encontram se você separar *testar* de *sofrer*. Procure cedo a dúvida perigosa, em um lugar onde a resposta ruim não machuque ninguém. Quando esse lugar não existe, a discussão continua sem solução geral. **Como investigar:** comparar programas que fizeram um teste isolado da dúvida maior antes da primeira jornada com programas que não fizeram. **Ameaça:** quem faz o teste pode ser mais organizado em tudo.

**Quanto do que se aprende passa adiante?** Os modelos da aula supõem que uma lição aprendida fica. Madsen e Desai encontraram que o conhecimento se perde, e que o vindo das falhas se perde mais devagar [@madsen2010]. Se entre a primeira e a segunda jornada passam oito meses e metade da equipe muda, quanto sobra? **Como investigar:** medir quantos defeitos da primeira se repetem na segunda, por tempo decorrido e por troca de pessoas. **Ameaça:** times que registram melhor os defeitos parecem repetir mais.

**Um piloto pode ser honesto e político ao mesmo tempo?** O estudo inglês mostra intenções empilhadas e tensões sem solução [@ettelt2014, p. 8 do manuscrito]. Há quem veja nisso um defeito a corrigir e quem veja o modo normal de as organizações decidirem. Esta aula fica no meio: a política é inevitável, e escrever a intenção antes a torna discutível. É uma opinião.

## O que faria esta aula mudar de conselho
- Um estudo que comparasse programas e mostrasse que começar pela mais valiosa dá melhor resultado, mesmo contando os que fracassaram.
- Evidência de que o aprendizado quase não passa de uma jornada para outra. Nesse caso, a primeira não teria nada de especial, e a fila comum bastaria.
- Ferramentas que barateassem tanto a volta que o dano da primeira vez ficasse perto de zero. A conta das cinco jornadas mostra o que acontece: a mais valiosa vai para a frente.

## Se você guardar quatro frases
- **A primeira tem três empregos:** entregar, ensaiar e informar. Pergunte qual está faltando.
- **A mais segura pode não ensinar; a mais valiosa pode ensinar na pessoa errada.**
- **Conte as repetições**, e não só os pedidos.
- **Escreva a segunda** no dia em que escolher a primeira.
