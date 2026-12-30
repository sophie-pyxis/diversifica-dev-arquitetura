# ideia
## Três usos dividem o mesmo nome, e cada um responde a uma pergunta
A primeira passada separou sombra de execução paralela: na sombra ninguém recebe a resposta nova, e na execução paralela alguém a compara com a antiga. Na prática, as duas palavras se misturam com outras quatro, e a confusão tem custo. Uma equipe que mediu carga pode sair da reunião com a fama de ter provado que o cálculo está certo.

Martin Fowler registra o problema em um dos termos. *Dark launching* queria dizer chamar um código novo sem que a pessoa perceba, para medir carga e desempenho antes do anúncio. Com o tempo, ele ouviu a mesma expressão ser usada para liberação parcial, em que gente de verdade recebe a versão nova [@fowler2020]. São situações opostas para quem está do outro lado da tela.

| O que a equipe quer saber | O que faz com a resposta nova | Nome que se ouve | O que continua sem saber |
|---|---|---|---|
| O novo aguenta a carga? | Joga fora | Tráfego-sombra, *dark launch*, *dark canary* | Se a resposta está certa |
| O novo responde igual ao antigo? | Compara e guarda a diferença | Execução paralela, experimento, *shadow testing* | Se o antigo está certo |
| O novo acerta o que acontece no mundo? | Guarda e espera o desfecho | Ensaio silencioso, na medicina | O que muda quando alguém age pela resposta |
| O novo funciona para as pessoas? | Entrega a uma parte delas | Canário | Quem ficou fora da parte |

A última linha não é sombra, e está na tabela para marcar a fronteira. A escolha do grupo que recebe primeiro pertence a [aula:coorte], e o mecanismo de liberação, a [aula:canario]. Aqui fica tudo o que acontece **antes** de a primeira pessoa receber uma resposta nova.

::: definicao Execução em sombra, nesta aula
Um sistema candidato roda **em sombra** de um sistema titular, para um conjunto de observadores $O$, quando recebe as entradas do titular e nada do que os observadores em $O$ veem depende dele. A sombra é **comparada** quando existe uma regra escrita que recebe as duas respostas e diz "igual", "diferente com causa conhecida" ou "diferente sem causa".
:::

A definição é da aula. Ela obriga a completar duas frases que costumam ficar soltas. A primeira é "invisível **para quem**?". A sombra pode ser invisível para clientes e bem visível para o fornecedor que cobra por consulta. A segunda é "igual **segundo qual regra**?". Sem a regra escrita, cada pessoa decide na hora o que é diferença, e a contagem do dia não quer dizer nada.

## A ideia nasceu pelo menos três vezes
**Nos escritórios**, rodar o sistema novo ao lado do velho por um tempo e conferir os resultados é prática conhecida em folhas de pagamento. Um relatório da Câmara dos Comuns do Canadá, de 2018, a descreve como prática reconhecida na troca de um sistema por outro [@camara2018]. O motivo de o parlamento se ocupar do assunto é triste, e a parte "Quebre de propósito" conta.

**Nos serviços de internet**, a ideia virou mecanismo em 2008, por dois caminhos. Em maio, a equipe do bate-papo do Facebook contou como foi de zero a setenta milhões de usuários de um dia para o outro. Durante um período de lançamento no escuro, as páginas abriam conexão com os servidores de conversa, perguntavam quem estava presente e simulavam envios, sem desenhar nada na tela [@letuchy2008]. Era carga, e não comparação. Em junho, a Amazon pediu a patente de um serviço de teste em sombra, que manda cópias dos pedidos de produção a uma versão candidata e procura diferenças entre as respostas [@amazon2008]. Era comparação.

**Na medicina**, o mesmo desenho aparece com outro nome e outra ética. Um modelo que ajuda a decidir recebe os dados dos pacientes do dia, e quem atende não vê a previsão. Jethro Kwong e colegas, em Toronto, chamam isso de ensaio silencioso e o colocam entre o desenvolvimento e o ensaio clínico, com uma razão que vale para qualquer sistema: descobrir o erro em um ambiente de risco mínimo [@kwong2022]. Uma revisão de 2026 achou 891 artigos sobre avaliações desse tipo, ficou com 75 e concluiu que nem os termos nem o que se relata seguem um padrão, e que ainda não há diretriz formal [@tikhomirov2026].

As três origens ensinam coisas diferentes. A folha de pagamento ensina a comparar por ciclo, e não por dia. A internet ensina a copiar pedidos sem que a pessoa espere. A medicina ensina que acertar o passado e acertar o presente são duas provas.

## A comparação mede igualdade, e igualdade não é acerto
Para dizer que uma resposta está errada, é preciso saber qual seria a certa. Testes de software chamam de **oráculo** o que fornece essa resposta. Elaine Weyuker descreveu, em 1982, os programas para os quais não existe oráculo, ou para os quais conferir a resposta custa tempo demais [@weyuker1982]. Uma tarifa de seguro com trinta anos de exceções é um caso assim: ninguém na empresa sabe calculá-la de cabeça, e o documento está incompleto.

A sombra contorna a falta de oráculo usando o sistema antigo no lugar dele. Earl Barr e colegas, em uma revisão ampla do assunto, tratam versões anteriores e implementações alternativas do mesmo programa como fontes de onde se **deriva** um oráculo [@barr2015]. A palavra importa. Um oráculo derivado herda os defeitos de onde veio.

Daí saem três resultados possíveis quando os dois concordam, e só um deles é bom:

1. Os dois estão certos.
2. Os dois estão errados do mesmo jeito. O novo copiou uma regra que o negócio já queria mudar, ou as duas equipes entenderam mal a mesma frase.
3. Um dos dois está errado, e a regra de comparação não olhou para o campo certo.

O segundo caso tem evidência antiga. Vinte e sete versões de um programa, escritas em separado a partir da mesma especificação, passaram por um milhão de testes, e as falhas em comum foram mais numerosas do que a independência faria prever [@knight1986]. Quem escreve o sistema novo lendo o código do antigo está em situação pior que a desse experimento: nem tentou ser independente.

Por isso a frase honesta ao fim de uma sombra bem feita é "o novo faz o que o antigo fazia, nos casos que vimos". Ela é suficiente para trocar uma peça sem que ninguém perceba. Ela não prova que a peça devia continuar fazendo aquilo.

## O que fica nas aulas vizinhas
A sombra é uma ferramenta dentro de um plano maior, e o plano tem outras aulas. Quanto custa manter os dois ligados, e em que mês parar de comparar, está em [aula:dualrun], com a fórmula. A troca da peça por dentro do código, com uma chave que escolhe o caminho, está em [aula:branchabs]. O desvio dos pedidos na borda está em [aula:strangler]. A cópia dos **dados**, em vez dos pedidos, é o assunto de [aula:migrarbanco]. A conferência diária que continua depois do corte é [aula:reconciliar].

Aqui, a pergunta é uma só: **o que precisa ser verdade para que "não houve diferença" signifique alguma coisa, sem que ninguém de fora pague pelo teste?**

# imagine
## O que as duas balanças mostram e o que escondem
A feirante acerta em três pontos. Ela pesa a **mesma** compra nas duas, e não uma compra parecida. Ela decidiu antes qual balança vale. E ela anota cada diferença com o caso ao lado, em vez de contar quantas foram.

A imagem engana em outros quatro.

**Pesar não muda a laranja.** Colocar o saco na segunda balança deixa o saco igual. Processar um pedido pela segunda vez pode criar outra cobrança, mandar outra mensagem, gastar o último item do estoque. A balança só lê. A maioria dos sistemas lê e escreve.

**A freguesa espera alguns segundos e vê tudo.** Ela enxerga as duas balanças e pode perguntar. Quem usa um aplicativo não sabe que o pedido foi copiado, nem para onde. A parte sobre dados pessoais existe por causa dessa diferença.

**A feirante pesa tudo.** Com trinta compras por dia, dá. Com trinta milhões, a equipe escolhe uma parte, e a escolha pode deixar de fora justamente a compra estranha.

**As duas balanças começam o dia zeradas.** Um sistema traz memória: saldos, cadastros, contadores. Se a balança nova já começasse com duzentos gramas no prato, todas as pesagens do dia sairiam diferentes, por uma causa só.

A imagem também esconde uma pergunta que a feirante faria a si mesma na terceira semana. A balança velha está certa? Ela é a referência por hábito. Para saber, é preciso um peso de um quilo aferido por alguém de fora. No seu sistema, esse peso é uma lista de casos calculados à mão por quem responde pela regra.

# preveja
## Quatro palpites que a experiência derruba
Você previu quantos pedidos sairiam diferentes. Equipes fazem previsões maiores antes de ligar uma sombra, e quatro delas falham com regularidade. A lista abaixo junta relatos públicos e contas; onde a frase é inferência da aula, está dito.

**"As diferenças vão mostrar os defeitos do novo."** O GitHub trocou, em 2015, o código que junta duas versões de um projeto. O experimento comparou o caminho antigo com o novo em produção, sempre devolvendo o resultado antigo. A maior parte das primeiras diferenças vinha do **antigo**, que estourava o tempo enquanto o novo terminava. As seguintes eram de horário: cada lado carimbava a hora em que rodou. Entre os casos de resultado errado que o relato detalha, dois eram defeitos antigos do próprio Git, parados ali havia anos, e um era uma etapa que faltava no novo [@marti2015].

Um dos dois defeitos antigos merece ser contado. Um arquivo tinha exatamente 768 conflitos, e o Git dizia que a junção estava limpa. O programa devolvia o número de conflitos como código de saída, e o terminal só guarda os oito bits de baixo desse código. Como 768 é três vezes 256, sobrava zero, e zero quer dizer "deu tudo certo" [@marti2015]. Ninguém escreveria um teste com 768 conflitos. O tráfego real trouxe um.

**"Uma taxa de 99,9% de acerto está ótima."** Depende do volume e de quem está no resto. Com 40 mil pedidos por dia, 0,1% são 40 pessoas por dia. E as diferenças quase nunca se espalham por igual. Elas se juntam em um tipo de contrato, em um dia do mês, em um grupo de clientes. Uma média alta convive bem com um grupo pequeno em que tudo sai errado.

**"Se os números andam juntos, os sistemas concordam."** Esta falha tem nome e data. Em 1986, Martin Bland e Douglas Altman mostraram que a medicina comparava instrumentos com o coeficiente de correlação, e que ele responde a outra pergunta. Dois medidores de fluxo de ar tinham correlação de 0,94, quase perfeita à primeira vista. As leituras podiam divergir em cerca de 80 litros por minuto para um lado e 76 para o outro, o que os autores consideram inaceitável para uso clínico [@bland1986]. O exemplo deles cabe em uma frase: se um aparelho sempre marca o dobro do outro, a correlação é 1 e a concordância é nenhuma.

**"Um mês sem diferença é bastante."** Um mês sem diferença sustenta uma afirmação precisa sobre o mês seguinte, bem mais modesta do que parece. A próxima parte faz a conta.

## O palpite sobre o próprio palpite
Existe um quinto erro, que é de método. A equipe olha as diferenças, decide que são "ruído" e muda a regra de comparação até a tela ficar verde. Cada mudança parece razoável. No fim, a regra foi escrita **depois** de ver o resultado, para produzir aquele resultado.

Bland e Altman dão o antídoto em uma linha: o tamanho da diferença que se aceita deve ser definido antes, porque é uma questão de julgamento, e não de estatística [@bland1986]. Antes de ligar a sua sombra, escreva três coisas em um lugar com data:

1. Os campos que serão comparados, e a folga de cada um.
2. O que você espera encontrar, com números. "Espero até 2% de diferença, quase toda de horário."
3. O que faria você **não** avançar.

O segundo item parece um exercício escolar, e é o que mais ensina. Quem escreveu "até 2%" e viu 9% sabe na hora que não entende algum pedaço do sistema. Quem não escreveu nada acha 9% normal para uma primeira semana.

# rodar
## Quantas comparações bastam: a conta do zero
O programa da primeira passada comparou três pedidos. Suponha agora que a Farol comparou $n$ e não achou nenhuma diferença. O que ela pode dizer sobre os pedidos que ainda não viu?

A resposta não é "zero". É um teto.

::: teorema A regra do três
Se cada pedido tem a mesma chance $p$ de sair diferente, se um pedido não influencia o outro, e se $n$ comparações deram zero diferença, então, com 95% de confiança, $p \le 1 - 0{,}05^{1/n}$, que é menor que $3/n$.
:::

::: demonstracao
A chance de não ver nenhuma diferença em $n$ pedidos é $(1-p)^n$. Procure os valores de $p$ para os quais esse silêncio ainda seria plausível, isto é, teria chance de pelo menos 5%. A condição $(1-p)^n \ge 0{,}05$ equivale a $p \le 1 - 0{,}05^{1/n}$. Para valores de $p$ acima disso, ver zero seria um golpe de sorte de menos de 1 em 20.

Falta o $3/n$. Como $1 - x \le e^{-x}$ para todo $x$, temos $1 - e^{-y} \le y$. Com $y = \ln(20)/n$, vem $1 - 0{,}05^{1/n} \le \ln(20)/n$. E $\ln 20 = 2{,}996 < 3$.
:::

A regra é velha conhecida da medicina, onde a pergunta é "operamos cem pessoas sem nenhuma complicação grave; qual é o risco?". Ernst Eypasch e colegas a relembraram em 1995, porque muitos relatos de cirurgia apresentavam "nenhuma ocorrência" como se fosse risco zero [@eypasch1995]. Com cem operações, o teto é 3%.

| Quero poder dizer que a taxa é menor que | Comparações sem nenhuma diferença | Com 99% em vez de 95% |
|---|---|---|
| 1 em 1.000 | 2.995 | 4.603 |
| 1 em 10.000 | 29.956 | 46.050 |
| 1 em 100.000 | 299.572 | 460.515 |
| 1 em 1 milhão | 2.995.731 | 4.605.168 |

Leia a tabela pelo lado do bolso. A Farol tem 40 mil pedidos por dia, número inventado. Em um dia inteiro sem diferença, ela sustenta "menos de 1 em 13 mil". Em 25 dias, um milhão de pedidos, sustenta "menos de 3 em um milhão". Cada dez vezes de certeza custa dez vezes de tempo. Não há atalho na conta. O atalho que existe é repetir pedidos do passado, que dá meses em horas e tem os limites que veremos.

## A mesma conta, dita para a diretoria
"Taxa menor que 3 em um milhão" não ajuda ninguém a decidir. Traduza para o período seguinte. Se um mês de comparação tem $n$ pedidos e nenhuma diferença, o próximo mês, com o mesmo volume, tem em média até $n \times 3/n = 3$ diferenças. O tamanho da empresa some da conta.

**Um período limpo sustenta, no pior caso razoável, até três casos no período seguinte de mesmo tamanho.** Três tarifas erradas em um centavo são toleráveis. Três sinistros negados por engano talvez não sejam. A pergunta para quem decide passa a ser concreta: "aceitamos até três no mês que vem?".

Bev Littlewood e Lorenzo Strigini chegaram a algo parecido por outro caminho, e o resultado deles é ainda mais frio. Para quem começa sem opinião formada sobre o sistema, depois de um período sem falha há cerca de 50% de chance de atravessar **outro período igual** sem falha [@littlewood1993]. Um mês limpo compra uma moeda jogada para o mês seguinte.

As duas frases não se contradizem. A primeira dá um teto para a média. A segunda dá uma chance central, com uma suposição sobre o que se pensava antes. Ricky Butler e George Finelli levaram o raciocínio ao extremo, em sistemas de que dependem vidas, e concluíram que medir por teste uma confiabilidade tão alta exige uma quantidade de teste inviável [@butler1993]. Quando a exigência é altíssima, a sombra sozinha não a sustenta, com nenhum prazo. É preciso outro tipo de prova.

```svg alt="Curva que desce: com 100 comparações sem diferença o teto é 3%; com mil, 0,3%; com dez mil, 0,03%; com um milhão, 0,0003%" legenda="Cada passo para a direita multiplica as comparações por dez e divide o teto por dez. O que está acima da linha o silêncio permite descartar. O que está abaixo continua possível."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M84 26V214H384" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M84 44L364 196V214H84Z" fill="#6aaeff" opacity=".18"/><path d="M84 44L364 196" stroke="#6aaeff" stroke-width="4"/><circle cx="84" cy="44" r="6" fill="#facc15"/><text x="76" y="49" font-size="15" text-anchor="end" fill="#a9b7c6">3%</text><text x="84" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><circle cx="154" cy="82" r="6" fill="#facc15"/><text x="76" y="87" font-size="15" text-anchor="end" fill="#a9b7c6">0,3%</text><text x="154" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">1 mil</text><circle cx="224" cy="120" r="6" fill="#facc15"/><text x="76" y="125" font-size="15" text-anchor="end" fill="#a9b7c6">0,03%</text><text x="224" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">10 mil</text><circle cx="294" cy="158" r="6" fill="#facc15"/><text x="76" y="163" font-size="15" text-anchor="end" fill="#a9b7c6">0,003%</text><text x="294" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">100 mil</text><circle cx="364" cy="196" r="6" fill="#facc15"/><text x="76" y="201" font-size="15" text-anchor="end" fill="#a9b7c6">0,0003%</text><text x="352" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">1 milhão</text><text x="268" y="66" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">descartado</text><text x="160" y="190" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">ainda possível</text><text x="234" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">comparações sem diferença</text></svg>
```

## A suposição vale mais que a conta
A regra do três tem três suposições, e em software todas costumam falhar um pouco.

**Os pedidos são independentes.** Se um cliente consulta a mesma apólice quarenta vezes, são quarenta comparações e uma informação. Conte casos distintos, e não chamadas. Uma sombra com 1 milhão de pedidos e 800 combinações distintas de produto, faixa e situação examinou 800 coisas.

**Amanhã se parece com ontem.** A conta fala da população de onde veio a amostra. Se a amostra é de terça-feira, ela fala de terças-feiras. Fechamento, reajuste anual e feriado são outras populações.

**O programa comparado é o mesmo do começo ao fim.** Se no dia 20 a equipe corrigiu um defeito, os pedidos dos dias 1 a 19 testaram outro programa. O contador volta a zero. Isso incomoda, e é a mesma disciplina que Littlewood e Strigini pedem quando falam em tempo sem falha **desde a última correção** [@littlewood1993].

O caso da AWS mostra a disciplina em escala. A empresa trocou o motor que decide se cada chamada aos seus serviços é permitida, usado um bilhão de vezes por segundo. O motor novo tinha sido **provado** em relação a uma especificação, com um verificador automático. Mesmo assim, passou 2023 em sombra. Começou comparando 0,1% das decisões e subiu até 100% conforme as diferenças rareavam. Foram oito versões em sombra. Cada uma recomeçou a contagem, e a última concordou com o motor antigo em $10^{15}$ decisões [@chakarov2025, p. 4-5 e 9].

Faça a conta com o número deles. O teto é $3 \times 10^{-15}$ por decisão. A um bilhão por segundo, isso ainda permite um caso a cada 3,9 dias. A maior comparação pública que encontramos nesta pesquisa não chega a "nunca", e os autores não dizem que chega.

Repare também no que a sombra achou: sete diferenças, **nenhuma** na prova ou nas ferramentas. Todas vinham da especificação, que não descrevia bem o sistema antigo. Uma delas era de datas. O motor novo descartava os milissegundos, porque a equipe achou que ninguém precisaria deles, e o antigo guardava [@chakarov2025, p. 9]. A prova garante que o programa cumpre o que foi escrito. A sombra verifica se o que foi escrito é o que existia.

## Esperar até dar zero não é o mesmo que dar zero
Existe um modo honesto e um modo enganoso de zerar o contador, e no gráfico eles são idênticos. No honesto, a equipe achou a causa, corrigiu e recomeçou. No enganoso, apareceu uma diferença, alguém disse "deve ser caso isolado", e o contador recomeçou do mesmo jeito.

::: teorema Quem espera sempre alcança um período limpo
Se a taxa de diferença é $p > 0$ e nada é corrigido, uma sequência de $n$ pedidos seguidos sem diferença acaba aparecendo com certeza, e a espera média é de $\dfrac{(1-p)^{-n} - 1}{p}$ pedidos.
:::

::: demonstracao
Seja $q = 1-p$ e $E_k$ a espera média até completar $k$ pedidos limpos seguidos, com $E_0 = 0$. Para chegar a $k$, é preciso primeiro chegar a $k-1$ e fazer mais um pedido. Com chance $q$, acabou. Com chance $p$, o contador zera e a espera recomeça do início. Logo $E_k = E_{k-1} + 1 + p\,E_k$, e portanto $E_k = (E_{k-1} + 1)/q$.

Some $1/p$ aos dois lados: $E_k + \frac{1}{p} = \frac{1}{q}\left(E_{k-1} + 1 + \frac{q}{p}\right) = \frac{1}{q}\left(E_{k-1} + \frac{1}{p}\right)$, porque $1 + \frac{q}{p} = \frac{1}{p}$. Então $E_n + \frac{1}{p} = \frac{1}{p}\,q^{-n}$, que é o resultado. Como a espera média é finita, a sequência aparece com certeza.
:::

Ponha números. A equipe quer poder dizer "menos de $3/n$", e a taxa real é exatamente $3/n$. Se ela recomeça o contador a cada diferença sem corrigir nada, consegue a janela limpa em pouco mais de seis janelas, em média.

```python rodar
from random import Random


def ate_janela_limpa(taxa, janela, sorte):
    seguidos = total = 0
    while seguidos < janela:
        total += 1
        seguidos = 0 if sorte.random() < taxa else seguidos + 1
    return total


def equipes(quantas, taxa, janela):
    sorte = Random(3)
    return [ate_janela_limpa(taxa, janela, sorte) for _ in range(quantas)]


janela = 300
taxa = 3 / janela
espera = equipes(400, taxa, janela)
print("todas as tentativas chegaram ao zero:", len(espera))
print(f"espera média: {sum(espera) / len(espera) / janela:.1f} janelas")
print(f"pela fórmula: {((1 - taxa) ** -janela - 1) / taxa / janela:.1f}")
```

Quatrocentas equipes imaginárias, com o mesmo sistema defeituoso, e todas terminaram com uma janela limpa para mostrar. Por isso o relatório precisa trazer **a história do contador**: quantas vezes zerou, em que data, e qual correção justificou cada vez. Um zero depois de três correções é um resultado. Um zero depois de três desculpas é paciência.

## Quando a discussão é sobre a suposição, e não sobre a conta
Um exemplo inventado mostra a briga mais comum sobre uma prova destas. Uma rede tem 641 lojas, e cada uma tem o seu servidor de caixa. Em uma noite, o time repete em todas o mesmo conjunto de vendas, com resultado já conhecido, no programa antigo e no novo. Nenhuma loja diverge.

Aplique a regra do três: zero em 641 dá um teto de 0,47%, **se** as lojas fossem independentes, cada uma com a sua sorte. Lúcia, da auditoria, acha a amostra pequena e faz a conta supondo que muitos servidores podem ter problema, porque ninguém provou o contrário. Caio, da operação, responde que todos rodam o mesmo programa, conferido na instalação, e supõe 0,01%.

Os dois usam a mesma matemática. Discordam sobre o que se sabe **antes** de testar. E cada premissa carrega o próprio trabalho:

- Se as unidades são todas iguais, porque rodam o mesmo programa conferido, um punhado de testes fala por todas. A confiança passa a depender da prova de que são iguais, que é outra auditoria.
- Se cada unidade pode falhar por conta própria, a amostra precisa crescer, e a homogeneidade não pode ser usada como argumento.

Uma amostra de 641 lojas acharia pelo menos uma com problema quase com certeza, se 5% tivessem problema. Se fosse 0,01%, a chance de achar alguma seria de 6%. Nenhum dos dois números sai do teste. A lição para a sua sombra é escrever a premissa ao lado do resultado: "zero diferença em 641, supondo que os servidores rodam a mesma versão, o que conferimos assim".

Keith Miller e colegas deram forma matemática a essa ideia em 1992: fórmulas para estimar a chance de falha quando os testes não acharam nenhuma, que incluem o que se supunha antes e aceitam pedidos com frequências desiguais [@miller1992]. A premissa deixa de ser conversa e vira um termo da conta, que se pode discutir.

## Quanto do mundo você ainda não viu
A regra do três responde "com que frequência". Falta outra pergunta: **que tipos de pedido nunca apareceram?** Alan Turing achou, durante a guerra, quebrando códigos, um modo de estimar isso olhando só para a amostra. I. J. Good o publicou, e Marcel Böhme o trouxe para o teste de software [@bohme2018, p. 18].

::: teorema O que apareceu uma vez mede o que não apareceu nenhuma
Cada pedido é do tipo $k$ com chance $p_k$, de forma independente. Depois de $n$ pedidos, seja $M_n$ a soma das chances dos tipos ainda não vistos e $f_1$ o número de tipos vistos **exatamente uma vez**. Então a média de $f_1/n$ é igual à média de $M_{n-1}$ e, por isso, nunca menor que a de $M_n$.
:::

::: demonstracao
Um tipo $k$ aparece exatamente uma vez com chance $n\,p_k(1-p_k)^{n-1}$. Somando os tipos e dividindo por $n$, a média de $f_1/n$ é $\sum_k p_k(1-p_k)^{n-1}$. Por outro lado, um tipo continua inédito depois de $n-1$ pedidos com chance $(1-p_k)^{n-1}$, e então contribui com $p_k$. A média de $M_{n-1}$ é a mesma soma. Como $(1-p_k)^n \le (1-p_k)^{n-1}$, a média de $M_n$ não passa dela.
:::

Traduzindo: conte os tipos que apareceram uma única vez, divida pelo número de pedidos, e você tem uma estimativa da chance de o próximo pedido ser de um tipo que a sombra nunca viu. O programa confere isso com 2.000 tipos inventados, alguns muito comuns e a maioria rara. Como os tipos são inventados, dá para calcular a verdade e pôr ao lado.

```python rodar
from collections import Counter
from random import Random


def medir(n, semente, tipos=2000):
    peso = [1 / (k + 1) for k in range(tipos)]
    sorte = Random(semente)
    vistos = Counter(sorte.choices(range(tipos), peso, k=n))
    uma_vez = sum(1 for vezes in vistos.values() if vezes == 1)
    falta = sum(p for k, p in enumerate(peso) if k not in vistos)
    return len(vistos), uma_vez / n, falta / sum(peso)


print("pedidos  tipos  estimativa  verdade")
for n in (500, 2000, 8000, 32000):
    tipos, estimado, verdade = medir(n, semente=15)
    print(f"{n:7}  {tipos:5}  {estimado:10.2%}  {verdade:7.2%}")
```

Depois de 2.000 pedidos, a equipe viu 651 tipos, e um em cada cinco pedidos seguintes seria de um tipo inédito. A mesma amostra, se não achou nenhuma diferença, sustenta pela regra do três uma taxa menor que 0,15%. As duas frases são verdadeiras ao mesmo tempo. A primeira diz onde a segunda se apoia: na esperança de que os tipos não vistos se comportem como os vistos.

Defina "tipo" com quem conhece o negócio, e não com o programa. Na Farol, pode ser a combinação de produto, forma de pagamento, situação da apólice e dia do mês. Tipo largo demais esconde a novidade. Tipo estreito demais faz tudo parecer inédito. Uma boa regra é: duas entradas são do mesmo tipo se quem escreveu a regra acha que passam pelo mesmo caminho.

::: limite O que esta conta não alcança
Good e Turing supõem pedidos sorteados sempre da mesma população. Um tipo que só existe em dezembro tem chance zero em junho, e a estimativa de junho não o enxerga. A conta mede o que falta **neste** regime. Os regimes que faltam saem de uma lista feita à mão, com o calendário ao lado.
:::

## A amostra que foge do horário difícil
Copiar pedidos custa máquina. O conselho comum, dado pelo próprio Google em um guia sobre lançamentos no escuro, é marcar o tráfego copiado como o primeiro a ser descartado quando o sistema aperta [@hilton2017]. É o conselho certo para proteger clientes. Ele tem um efeito colateral sobre a prova, que é inferência desta aula: **a sombra perde justamente os pedidos do momento de aperto.**

```python rodar
def um_dia(chegadas, sombra_por_hora):
    linhas, vistos = [], 0
    for hora, pedidos in chegadas:
        comparados = min(pedidos, sombra_por_hora)
        vistos += comparados
        linhas.append((hora, pedidos, comparados))
    return linhas, vistos


normal = [(f"{h}h", 1000) for h in range(8, 17)]
dia = normal + [("17h, fechamento", 6000)]
linhas, vistos = um_dia(dia, sombra_por_hora=1500)
total = sum(pedidos for _, pedidos, _ in linhas)
print(f"cobertura do dia: {vistos / total:.0%}")
for hora, pedidos, comparados in linhas[-2:]:
    print(f"{hora}: {comparados / pedidos:.0%} de {pedidos}")
```

```svg alt="Barras por hora, das 8 às 17: nove horas com mil pedidos todos comparados e a última com seis mil, dos quais mil e quinhentos comparados" legenda="O verde é o que a sombra comparou. O contorno é o que chegou. A média do dia é 70%, e a hora que mais importa ficou com 25%."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><path d="M34 196H388" stroke="#94a3b8" stroke-width="2"/><rect x="40" y="169" width="24" height="27" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="40" y="169" width="24" height="27" fill="#34d399"/><text x="52" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">8h</text><rect x="74" y="169" width="24" height="27" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="74" y="169" width="24" height="27" fill="#34d399"/><rect x="108" y="169" width="24" height="27" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="108" y="169" width="24" height="27" fill="#34d399"/><rect x="142" y="169" width="24" height="27" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="142" y="169" width="24" height="27" fill="#34d399"/><text x="154" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">11h</text><rect x="176" y="169" width="24" height="27" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="176" y="169" width="24" height="27" fill="#34d399"/><rect x="210" y="169" width="24" height="27" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="210" y="169" width="24" height="27" fill="#34d399"/><rect x="244" y="169" width="24" height="27" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="244" y="169" width="24" height="27" fill="#34d399"/><text x="256" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">14h</text><rect x="278" y="169" width="24" height="27" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="278" y="169" width="24" height="27" fill="#34d399"/><rect x="312" y="169" width="24" height="27" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="312" y="169" width="24" height="27" fill="#34d399"/><rect x="346" y="34" width="24" height="162" fill="none" stroke="#fb8b8b" stroke-width="2"/><rect x="346" y="155.5" width="24" height="40.5" fill="#34d399"/><text x="358" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">17h</text><text x="330" y="28" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">4.500 fora</text><text x="330" y="48" font-size="15" text-anchor="end" fill="#fb8b8b">da comparação</text><text x="180" y="136" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">tudo comparado</text><text x="200" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">hora do dia</text></svg>
```

O painel mostraria "cobertura do dia: 70%", e alguém acharia razoável. No fechamento, foram comparados 25% dos pedidos. Se o defeito mora no fechamento, a sombra olhou menos para onde ele mora.

Duas correções funcionam. A primeira é mostrar a cobertura **por faixa de hora e por tipo**, e não a média. A segunda é guardar os pedidos descartados e repeti-los depois, à noite, com o relógio e os dados daquele instante. Quem não pode fazer nenhuma das duas deve ao menos escrever no relatório: "o pico não foi comparado".

A mesma preocupação vale para a escolha do sorteio. Sortear 1% dos pedidos ao acaso dá, em 200 mil, dois casos de um tipo que aparece uma vez em mil. A chance de não vir nenhum é de 14%. Sorteie por tipo: todos os raros e 1% dos comuns custam quase o mesmo e respondem a outra pergunta. E sorteie por **pessoa ou contrato**, e não por chamada, quando o resultado de hoje depende do de ontem.

# linhas
## Quando a sombra é mesmo invisível
A linha 12 do programa chama os dois sistemas. O comentário dizia que a chamada à sombra não pode atrasar quem espera. Atraso é um dos modos de aparecer. Para achar os outros, vale escrever a condição inteira.

Quem estuda segurança já resolveu a parte difícil. Uma política de **não interferência** exige que nada do que certos usuários veem seja afetado pelo que deve ficar escondido deles; os programas podem usar o dado secreto à vontade, desde que as saídas visíveis não mudem por causa dele [@sabelfeld2003, p. 4]. Troque "dado secreto" por "sistema em sombra" e "usuário sem permissão" por "cliente", e a definição serve sem mais ajustes.

::: teorema Três condições tornam a sombra invisível
O titular tem um estado $s$ e, a cada pedido $r_i$, produz a resposta $o_i$ e o estado seguinte a partir de $s_{i-1}$ e $r_i$. A sombra tem um estado próprio $z$. Suponha que:
1. a sombra nunca altera $s$, nem nada que o titular ou o mundo de fora leia;
2. o titular calcula $o_i$ e $s_i$ sem ler $z$ e sem esperar a sombra;
3. as saídas da sombra vão só para o registro de comparação.

Então, para todo $i$, a resposta $o_i$ e o estado $s_i$ são os mesmos que seriam sem a sombra.
:::

::: demonstracao
Por indução em $i$. No começo, $s_0$ é o mesmo nos dois mundos, porque a condição 1 impede que ligar a sombra o altere. Suponha $s_{i-1}$ igual nos dois. Pela condição 2, $o_i$ e $s_i$ dependem só de $s_{i-1}$ e $r_i$, que são iguais. Logo $o_i$ e $s_i$ são iguais logo depois do pedido. Entre um pedido e o seguinte, só a sombra poderia mexer em $s$, e a condição 1 proíbe. A condição 3 garante que nenhuma outra saída chegou a quem observa.
:::

A prova é curta, e o valor dela está em fazer da frase "não afeta ninguém" uma lista de três itens para verificar. Ela também mostra o que ficou de fora. O modelo não tem relógio, máquina, dinheiro nem gente. São quatro caminhos por onde uma sombra correta no papel ainda aparece.

```svg alt="O pedido vai ao titular, que responde à pessoa; uma cópia vai para a sombra, cercada; cinco saídas da sombra aparecem barradas: grava no banco, manda mensagem, faz esperar, ocupa máquina e gera conta" legenda="A cerca tracejada é a promessa. As três saídas em vermelho quebram uma condição do teorema. As duas em amarelo passam por fora do modelo, que não tem máquina nem dinheiro."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="12" y="22" width="84" height="42" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="54" y="48" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">pedido</text><rect x="150" y="22" width="100" height="42" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="48" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">titular</text><rect x="304" y="22" width="84" height="42" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="346" y="48" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">pessoa</text><path d="M96 43L141.0 43.0" stroke="#6aaeff" stroke-width="2.5"/><path d="M150 43L141.0 49.0L141.0 37.0z" fill="#6aaeff"/><path d="M250 43L295.0 43.0" stroke="#6aaeff" stroke-width="2.5"/><path d="M304 43L295.0 49.0L295.0 37.0z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M96 43H304"/></circle><rect x="12" y="104" width="150" height="180" rx="12" fill="#173a30" stroke="#34d399" stroke-width="2.5" stroke-dasharray="8 6"/><text x="87" y="190" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">sombra</text><text x="87" y="212" font-size="15" text-anchor="middle" fill="#a9b7c6">cópia do pedido</text><path d="M54 64L54.0 95.0" stroke="#34d399" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M54 104L48.0 95.0L60.0 95.0z" fill="#34d399"/><path d="M162 122L213.0 122.0" stroke="#fb8b8b" stroke-width="2.5"/><path d="M222 122L213.0 128.0L213.0 116.0z" fill="#fb8b8b"/><path d="M184 114l14 16M198 114l-14 16" stroke="#e6edf3" stroke-width="3"/><text x="230" y="127" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">grava no banco</text><path d="M162 158L213.0 158.0" stroke="#fb8b8b" stroke-width="2.5"/><path d="M222 158L213.0 164.0L213.0 152.0z" fill="#fb8b8b"/><path d="M184 150l14 16M198 150l-14 16" stroke="#e6edf3" stroke-width="3"/><text x="230" y="163" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">manda mensagem</text><path d="M162 194L213.0 194.0" stroke="#fb8b8b" stroke-width="2.5"/><path d="M222 194L213.0 200.0L213.0 188.0z" fill="#fb8b8b"/><path d="M184 186l14 16M198 186l-14 16" stroke="#e6edf3" stroke-width="3"/><text x="230" y="199" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">faz esperar</text><path d="M162 230L213.0 230.0" stroke="#facc15" stroke-width="2.5"/><path d="M222 230L213.0 236.0L213.0 224.0z" fill="#facc15"/><path d="M184 222l14 16M198 222l-14 16" stroke="#e6edf3" stroke-width="3"/><text x="230" y="235" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">ocupa máquina</text><path d="M162 266L213.0 266.0" stroke="#facc15" stroke-width="2.5"/><path d="M222 266L213.0 272.0L213.0 260.0z" fill="#facc15"/><path d="M184 258l14 16M198 258l-14 16" stroke="#e6edf3" stroke-width="3"/><text x="230" y="271" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">gera conta</text></svg>
```

## Sete vazamentos e onde fechar cada um
Descartar a resposta fecha um caminho. Os outros precisam ser fechados um a um, e cada um tem um lugar em que a trava funciona melhor.

| O que escapa | Exemplo na Farol | Onde travar |
|---|---|---|
| Gravação no banco do titular | A tarifa nova entra na fatura | Credencial só de leitura |
| Mensagem a pessoas | E-mail, SMS, aviso no aplicativo | Sem rota de rede até o provedor |
| Chamada a outra empresa | Consulta cobrada por uso | Resposta gravada do titular, devolvida à sombra |
| Evento em fila comum | Outro sistema cobra duas vezes | Fila própria, com nome que ninguém assina |
| Memória rápida compartilhada | A sombra apaga ou aquece o cache | Cache próprio |
| Contadores e relatórios | O número de cotações do dia dobra | Marca "sombra" em toda medição |
| Tempo e máquina | O titular fica lento no fechamento | Cópia sem espera, limite e descarte |

A equipe do GitHub, autora da Scientist, uma biblioteca aberta de comparação, é direta sobre as primeiras linhas: ela não deve ser usada em código que tem efeitos. Um candidato que grava no mesmo banco ou invalida um cache é "perigoso e incorreto", e por isso eles só a usam em leituras [@toth2016]. E "leitura" engana. Abrir um perfil parece leitura pura, e no caminho alguém pode somar um no contador de visitas.

Uma linha da tabela merece explicação. **Chamar outra empresa** duas vezes por pedido pode custar dinheiro e deixar rastro no nome da pessoa. A saída é a sombra receber a resposta que o titular recebeu, gravada, em vez de perguntar de novo. O preço é que a sombra não testa a própria chamada. Escreva isso na lista do que ficou sem prova.

## Trave na credencial, e não no programa
O conserto da primeira passada usa um `if`. Ele funciona no dia em que foi escrito. Três meses depois, alguém acrescenta um aviso novo em outra parte do código, e nenhum `if` o conhece.

A alternativa é tirar da sombra o **poder** de fazer o efeito. O programa abaixo abre o mesmo banco duas vezes: a dona pode tudo, e a sombra recebe uma conexão de leitura. Ele roda na sua máquina, com um arquivo que ele próprio cria.

```python rodar
import sqlite3

dona = sqlite3.connect("contas.db")
dona.execute("create table conta(id integer, saldo integer)")
dona.execute("insert into conta values (1, 5000)")
dona.commit()

sombra = sqlite3.connect("file:contas.db?mode=ro", uri=True)
ler = "select saldo from conta"
(saldo,) = sombra.execute(ler).fetchone()
print("a sombra leu:", saldo)
try:
    sombra.execute("update conta set saldo = saldo - 167")
except sqlite3.OperationalError as erro:
    print("a sombra tentou gravar:", erro)
(saldo,) = dona.execute(ler).fetchone()
print("saldo de verdade:", saldo)
```

A sombra tentou, e o banco recusou. Quem escreveu o programa novo não precisou lembrar de nada. É o menor privilégio, assunto de [aula:menorpriv], aplicado a um ensaio: em vez de confiar na boa memória da equipe, a permissão não existe.

O erro também é um dado. Cada recusa vai para o registro como "a sombra tentou gravar isto", e a equipe compara a **intenção** de gravar com o que o titular gravou. É assim que se testa escrita sem escrever.

## O dobro da carga não é o dobro
A última linha da tabela dos vazamentos, tempo e máquina, é a que derruba serviços. O guia do Google é explícito: cada pedido passa a custar duas vezes, e todos os sistemas de trás precisam aguentar o dobro, inclusive os de outras equipes [@hilton2017]. O "dobro" costuma ser um engano para cima e para baixo.

**Para cima, por multiplicação.** Se um pedido faz duzentas consultas a outros serviços, a cópia faz mais duzentas. O custo aparece em equipes que nem sabem do experimento, e por isso o guia manda aumentar também a cota combinada com elas [@hilton2017].

**Para baixo, por falta de aquecimento.** Uma sombra que recebe 5% dos pedidos acha pouca coisa pronta na memória rápida. Ela parece mais lenta e mais cara do que será com 100%. O guia chama a atenção para isso: abaixo de metade do tráfego, a estimativa de carga tende a sair exagerada [@hilton2017].

Três decisões mantêm a promessa de não atrasar ninguém. A cópia sai **depois** da resposta, ou em paralelo, e nunca na frente. A fila de cópias tem tamanho máximo, e o que passa dele é descartado e contado. E existe um botão que desliga a sombra em segundos, na mão de quem está de plantão, sem reunião. Ensaie o botão no primeiro dia.

## O que fazer com pedidos que mudam o mundo
Ler é a parte tranquila. Metade do trabalho de uma seguradora é gravar. Há quatro saídas, e nenhuma é completa. As duas primeiras estão no guia do Google sobre lançamentos no escuro, com as desvantagens ditas pelo próprio autor [@hilton2017].

1. **Parar antes de gravar.** A sombra monta o comando e devolve uma resposta de mentira. É seguro, e não se descobre se a gravação daria certo.
2. **Gravar em uma cópia.** A sombra tem banco próprio. É mais fiel. O risco é a cópia envelhecer, ou alguém um dia responder a uma pessoa com ela, ou o sistema novo entrar no ar ainda apontando para ela.
3. **Comparar a intenção.** Os dois produzem uma lista de efeitos pretendidos, e compara-se a lista. Exige que o sistema antigo saiba dizer o que gravou.
4. **Gravar nos dois de verdade.** Já não é sombra. É escrita dupla, com os problemas que [aula:duplaescrita] demonstra.

A segunda saída tem uma armadilha que gasta semanas. Na sombra com estado próprio, **um erro único vira um erro por dia**.

```python rodar
def dia_a_dia(contas, dias):
    antigo = {c: 0 for c in range(contas)}
    novo = dict(antigo)
    diferencas = []
    for dia in range(1, dias + 1):
        for conta in antigo:
            antigo[conta] += 100
            novo[conta] += 100
            if dia == 3 and conta == 7:
                novo[conta] -= 1
            if antigo[conta] != novo[conta]:
                diferencas.append((dia, conta))
    return diferencas


todas = dia_a_dia(contas=50, dias=30)
primeira = {}
for dia, conta in todas:
    primeira.setdefault(conta, dia)
print("diferenças anotadas:", len(todas))
print("contas e o primeiro dia de cada uma:", primeira)
```

Um centavo errado no dia 3, em uma conta, e o relatório do mês traz 28 diferenças. Com mil contas afetadas, traria 28 mil, e a equipe pediria socorro. Agrupe por conta e olhe **a primeira** diferença de cada uma. As seguintes são eco. Depois de achar a causa, copie de novo o estado daquela conta, para que o próximo erro não se esconda atrás do velho.

Stefan Strobl descreve o cuidado inicial no aeroporto europeu cuja troca de sistema acompanhou: no começo de cada ciclo, os dados do ambiente de teste e da produção precisavam ser idênticos, e o melhor era partir de uma cópia completa [@strobl2019, p. 65]. Em outro caso da mesma tese, ele lista o que ainda produz diferença sem defeito: a transação refeita em outra hora ou outro dia e a ordem de execução que não é fixa [@strobl2019, p. 47].

## A gêmea que mede o ruído
Tirar a hora da comparação resolveu o caso da primeira passada. Em um sistema com trezentos campos, ninguém sabe de antemão quais mudam sozinhos. A Diffy, uma ferramenta aberta usada em produção no Twitter e em outras empresas, responde com uma ideia elegante: rodar **três** instâncias. A candidata tem o código novo. A principal e uma gêmea têm o código antigo. O que difere entre as duas antigas é ruído, porque elas são iguais. Se a candidata difere da principal com a mesma frequência, não há sinal de defeito [@diffy].

```python rodar
from random import Random


def responder(valor, sorte, defeito):
    tarifa = (valor * 5 + (0 if defeito else 50)) // 100
    aviso = sorte.choice(["A", "B"])
    hora = sorte.randrange(10**6)
    return {"tarifa": tarifa, "aviso": aviso, "hora": hora}


def medir(quantos):
    sorte, conta = Random(7), {}
    for _ in range(quantos):
        valor = sorte.randrange(1000, 9000)
        principal = responder(valor, sorte, False)
        gemea = responder(valor, sorte, False)
        nova = responder(valor, sorte, True)
        for campo in principal:
            ruido, sinal = conta.get(campo, (0, 0))
            ruido += principal[campo] != gemea[campo]
            sinal += principal[campo] != nova[campo]
            conta[campo] = (ruido, sinal)
    return conta


n = 4000
for campo, (ruido, sinal) in medir(n).items():
    print(f"{campo:7} gêmeas {ruido / n:4.0%}  nova {sinal / n:4.0%}")
```

A tarifa nunca difere entre as gêmeas, e difere em 51% das vezes na nova: defeito. O aviso difere em metade das vezes nos dois casos: sorteio. A hora difere sempre. A ferramenta separou os três sem que ninguém listasse campos.

A mesma tabela mostra o limite. O aviso podia ter um defeito, e ele estaria escondido no ruído. A hora podia estar três horas errada, e ninguém veria. Declarar um campo como ruído é decidir **não olhar** para ele. Há três respostas melhores do que ignorar, em ordem de preferência:

- **Fixar a causa.** Passar a mesma hora e o mesmo sorteio para os dois lados. Foi o conserto do GitHub: o horário virou um dado do pedido, e as diferenças sumiram [@marti2015].
- **Comparar uma propriedade.** A hora está dentro de cinco segundos do pedido? O aviso é um dos dois permitidos?
- **Comparar a distribuição.** Entre dez mil avisos, a proporção de A e B é a mesma?

## Em que instante os dois são lidos
Duas respostas certas, tiradas em instantes diferentes, são diferentes. O artigo sobre a troca do motor de armazenamento do Facebook mostra o cuidado levado a sério. Para comparar dois bancos que recebem as mesmas gravações, a ferramenta abria uma leitura congelada em cada um, **na mesma posição do registro de transações**, e só então contava linhas e somava. Para comparar consultas reais, repetia nos dois as que tinham sido capturadas, e ainda precisava descartar falsos alarmes, como consultas que perguntam a hora atual [@matsunobu2020, p. 3225].

Se os seus dois sistemas não têm posição comum, sobra a segunda melhor opção: guardar as diferenças e repeti-las alguns minutos depois. A diferença de instante some sozinha. O defeito fica. Escreva quanto tempo esperou e quantas sumiram, porque uma diferença que some também pode ser um defeito que aparece e desaparece.

## A cópia do pedido leva a pessoa junto
Um pedido real traz nome, documento, endereço, às vezes dado de saúde. Copiá-lo para um sistema em construção é um tratamento de dado pessoal, com regras próprias. A LGPD não fala em sombra. Ela fala em princípios, e vários deles alcançam o caso [@lgpd, art. 6º, 15, 16, 37 e 46].

| O que a lei pede | O que vira na sombra |
|---|---|
| Finalidade e compatibilidade (art. 6º, I e II) | Escrever para que serve a cópia, e por que combina com o motivo da coleta |
| Necessidade: o mínimo (art. 6º, III) | Copiar os campos que a regra usa, e não o pedido inteiro |
| Segurança desde a concepção (art. 46) | A mesma proteção do original, no ambiente que costuma ter menos |
| Registro das operações (art. 37) | A sombra entra no inventário, com dono |
| Fim do tratamento e eliminação (art. 15 e 16) | Data de apagar, marcada antes de ligar |

O caso que melhor ilustra a última linha é europeu. A Digi, empresa húngara de telecomunicações, criou um banco de teste com dados de clientes para corrigir uma falha. O problema foi resolvido, e ninguém apagou o banco. Ele continuou lá de abril de 2018 a setembro de 2019, quando um pesquisador de segurança avisou que um defeito do site permitia alcançá-lo. O Tribunal de Justiça da União Europeia separou duas perguntas. **Criar** a cópia para testar e corrigir podia ser compatível com o motivo original da coleta. **Guardá-la** além do necessário para isso, não. A multa, depois dos recursos, ficou em 80 milhões de florins, cerca de 208 mil euros [@birdbird2024].

O caso não é precedente no Brasil, e a lei brasileira tem texto próprio. A lógica das duas perguntas serve mesmo assim. Quase toda discussão sobre sombra gasta uma hora em "podemos copiar?" e nenhum minuto em "quando apagamos?". O guia de controles do NIST acrescenta a terceira pergunta: o ambiente de pré-produção precisa de proteção no mesmo nível do dado real que recebe, e o uso precisa ser aprovado, documentado e controlado [@nist80053, SA-3(2)].

A alternativa óbvia seria usar dados inventados. Ela ajuda, e tem um limite que a pesquisa brasileira mostra bem. Helena Nogueira, na UFMG, estudou a biblioteca de dados falsos mais popular do Python e 500 projetos que a usam. Encontrou 589 geradores, para 91 regiões do mundo, com diversidade muito desigual entre elas, e os três mais pedidos eram nome, e-mail e primeiro nome [@nogueira2025]. Dado inventado cobre bem o que alguém **pensou** em inventar. A sombra existe para achar o que ninguém pensou. O desenho mais defensável usa os dois: inventados para desenvolver, reais e reduzidos ao mínimo para comparar, por pouco tempo.

O lugar mais perigoso costuma ser o **registro de diferenças**. Ele guarda pedidos completos, por muito tempo, em uma ferramenta de acompanhamento que metade da empresa abre. E ele guarda justamente os casos incomuns, os mais fáceis de ligar a uma pessoa. Registre o identificador interno, os campos que divergiram e um resumo dos outros.

Resumo tem um detalhe técnico que engana gente experiente. Transformar um CPF em um código de mão única não o esconde. Há um bilhão de CPFs possíveis, porque nove dígitos são livres e dois são calculados. Uma máquina que teste dez milhões por segundo percorre todos em cem segundos. O programa mostra isso com cinco dígitos.

```python rodar
import hashlib
import hmac


def resumo(numero):
    return hashlib.sha256(numero.encode()).hexdigest()


def com_chave(numero, chave):
    return hmac.new(chave, numero.encode(), "sha256").hexdigest()


def adivinhar(alvo, digitos):
    for n in range(10**digitos):
        if resumo(f"{n:0{digitos}}") == alvo:
            return f"{n:0{digitos}}"


segredo = "04821"
print("só com o resumo:", adivinhar(resumo(segredo), 5))
chave = b"guardada fora do registro"
print("com chave:", adivinhar(com_chave(segredo, chave), 5))
```

Com uma chave guardada fora do registro, quem tem só o registro não consegue testar palpites. A comparação continua funcionando, porque os dois lados usam a mesma chave. O dado ainda é pessoal para quem tem a chave. As técnicas e o risco que sobra em cada uma estão em [aula:protecao].

Nada disto é parecer jurídico. A base legal, o relatório de impacto e o prazo são conversa com quem responde por proteção de dados na sua empresa, **antes** de ligar a cópia.

# quebre
## Uma diferença pode ter seis causas, e só uma é defeito do novo
A mensagem em dobro da primeira passada era um efeito que escapou. Suponha que nada escapou e a comparação está rodando. O próximo modo de falhar é ler mal o que ela diz.

| Causa | Sinal que a denuncia | O que fazer |
|---|---|---|
| Ruído | As duas gêmeas também diferem | Fixar a hora e o sorteio, ou comparar uma propriedade |
| Estado diferente | Some quando se repete depois | Ler os dois na mesma posição |
| Eco | A mesma conta, todo dia, a partir de uma data | Olhar a primeira e recopiar o estado |
| Mudança desejada | A regra nova está escrita e assinada | Trocar a referência por casos calculados à mão |
| Defeito do antigo | O caso conferido à mão dá razão ao novo | Levar a quem responde pela regra |
| Defeito do novo | O caso conferido à mão dá razão ao antigo | Corrigir e zerar o contador |

A tabela tem uma ausência proposital: "irrelevante". Quem marca uma diferença como irrelevante está dizendo que ela tem uma causa conhecida e que alguém aceitou a consequência. São duas informações. Escreva as duas, com nome e data.

```svg alt="Cinco perguntas em sequência: a gêmea também difere, some ao repetir, já houve na conta, a regra mudou, o novo está certo à mão; cada sim dá uma causa e o último não é defeito do novo" legenda="Faça as perguntas nesta ordem. As três em azul uma máquina responde. As duas em roxo precisam de uma pessoa, e por isso convém que poucas diferenças cheguem até elas."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><rect x="10" y="14" width="226" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="123" y="36" font-size="15" text-anchor="middle" fill="#e6edf3">A gêmea também difere?</text><path d="M236 31H271" stroke="#34d399" stroke-width="2.5"/><path d="M280 31l-9 -6v12z" fill="#34d399"/><text x="254" y="25" font-size="15" text-anchor="middle" fill="#34d399">sim</text><text x="286" y="36" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">ruído</text><path d="M60 48V57" stroke="#a9b7c6" stroke-width="2.5"/><path d="M60 64l-6 -9h12z" fill="#a9b7c6"/><text x="74" y="61" font-size="15" text-anchor="start" fill="#a9b7c6">não</text><rect x="10" y="64" width="226" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="123" y="86" font-size="15" text-anchor="middle" fill="#e6edf3">Some ao repetir depois?</text><path d="M236 81H271" stroke="#34d399" stroke-width="2.5"/><path d="M280 81l-9 -6v12z" fill="#34d399"/><text x="254" y="75" font-size="15" text-anchor="middle" fill="#34d399">sim</text><text x="286" y="86" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">estado</text><path d="M60 98V107" stroke="#a9b7c6" stroke-width="2.5"/><path d="M60 114l-6 -9h12z" fill="#a9b7c6"/><text x="74" y="111" font-size="15" text-anchor="start" fill="#a9b7c6">não</text><rect x="10" y="114" width="226" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="123" y="136" font-size="15" text-anchor="middle" fill="#e6edf3">Já houve antes na conta?</text><path d="M236 131H271" stroke="#34d399" stroke-width="2.5"/><path d="M280 131l-9 -6v12z" fill="#34d399"/><text x="254" y="125" font-size="15" text-anchor="middle" fill="#34d399">sim</text><text x="286" y="136" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">eco</text><path d="M60 148V157" stroke="#a9b7c6" stroke-width="2.5"/><path d="M60 164l-6 -9h12z" fill="#a9b7c6"/><text x="74" y="161" font-size="15" text-anchor="start" fill="#a9b7c6">não</text><rect x="10" y="164" width="226" height="34" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="123" y="186" font-size="15" text-anchor="middle" fill="#e6edf3">A regra mudou de propósito?</text><path d="M236 181H271" stroke="#34d399" stroke-width="2.5"/><path d="M280 181l-9 -6v12z" fill="#34d399"/><text x="254" y="175" font-size="15" text-anchor="middle" fill="#34d399">sim</text><text x="286" y="186" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">desejada</text><path d="M60 198V207" stroke="#a9b7c6" stroke-width="2.5"/><path d="M60 214l-6 -9h12z" fill="#a9b7c6"/><text x="74" y="211" font-size="15" text-anchor="start" fill="#a9b7c6">não</text><rect x="10" y="214" width="226" height="34" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="123" y="236" font-size="15" text-anchor="middle" fill="#e6edf3">À mão, o novo está certo?</text><path d="M236 231H271" stroke="#34d399" stroke-width="2.5"/><path d="M280 231l-9 -6v12z" fill="#34d399"/><text x="254" y="225" font-size="15" text-anchor="middle" fill="#34d399">sim</text><text x="286" y="236" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">defeito antigo</text><path d="M60 248V257" stroke="#a9b7c6" stroke-width="2.5"/><path d="M60 264l-6 -9h12z" fill="#a9b7c6"/><text x="74" y="261" font-size="15" text-anchor="start" fill="#a9b7c6">não</text><rect x="10" y="264" width="226" height="34" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="123" y="286" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">defeito do novo</text><text x="286" y="286" font-size="15" text-anchor="start" fill="#a9b7c6">corrija, zere</text></svg>
```

A quinta linha é a que mais causa atrito. O antigo está errado há oito anos, e o novo está certo. Ligar o novo **muda** o que as pessoas pagam. Para elas, não houve correção de defeito: houve um aumento. A decisão entre copiar o erro, corrigir no mesmo dia da troca ou corrigir depois não é técnica. Quase sempre é mais seguro copiar o erro primeiro, com a decisão registrada, e corrigir em outra data. Assim, se algo der errado, há uma causa candidata, e não duas.

## Trinta e sete linhas que não eram do projeto
"Só faltam 37. São todas iguais, e o erro é do antigo. Marco como esperada e a gente corta no dia 30?"

A mensagem é de Hélder, que conduz a troca do sistema de bolsas da Fundação Arandu. Salete, que tria a lista, leu e não respondeu por dois dias. O caso, com pessoas e números, é fictício.

A fundação paga 4.180 bolsistas por mês. O regulamento dá um adicional de campo de R\$ 90 **por projeto**. O programa antigo paga um por pessoa. Trinta e sete bolsistas têm dois projetos. O novo calcula certo, e por isso eles aparecem na lista todo mês, com a mesma diferença e o mesmo sinal.

Salete cuida do sistema antigo há catorze anos, e não foi a primeira vez que viu aquilo. Em 2021, escreveu ao coordenador da época: "quem tem dois projetos recebe um adicional só, está certo?". Ele não respondeu, e ela não perguntou de novo. Agora a pergunta voltou com nome, matrícula e valor.

### O silêncio de dois dias tinha três explicações
**Hélder** não queria esconder nada. A meta do projeto é "zero diferença sem causa", e esta tem causa. Pela letra da regra, ele está certo. Dívida antiga não está no escopo, e ele já viu projeto morrer por tentar consertar o mundo no caminho.

**Salete** temia uma frase: "então você sabia?". Ela sabia de uma dúvida, e não de um erro. A diferença é grande para ela e some em uma ata.

**Aurélia**, diretora financeira, ainda não sabia de nada. Hélder supôs que ela diria não, com o orçamento do ano fechado. Ninguém tinha perguntado.

As contas que estavam em jogo:

- Por mês, faltam R\$ 3.330.
- O erro tem pelo menos seis anos. Se fossem sempre 37 pessoas, seriam R\$ 239.760, ou R\$ 6.480 para cada uma. É uma ordem de grandeza: o número de pessoas mudou, e alguém precisa contar mês a mês.

### Duas decisões estavam coladas em uma
Hélder perguntava o que fazer **com a linha da lista**. Havia outra pergunta, sobre o que fazer **com as pessoas**, e ela não era dele nem de Salete.

Para a linha, a seção anterior aconselha copiar o erro e corrigir em outra data. Aqui o conselho dói. Copiar significa escrever, em um programa novo, uma regra que se sabe errada, e pagar a menos por mais um mês. Corrigir no dia do corte paga certo e estraga a prova: se o total mudar, não se sabe se foi a regra ou um defeito.

Salete achou uma terceira saída. Os dois sistemas seguem iguais, com o erro, até um fechamento depois do corte. Enquanto isso, os 37 recebem o adicional por um lançamento manual, já na folha do mês. A comparação continua limpa, e ninguém espera o projeto para receber.

O preço também tem nome. São 37 lançamentos à mão por mês, feitos por ela. E há uma armadilha com data: no dia em que o novo for corrigido, o lançamento precisa parar, ou todos recebem duas vezes. A linha entrou no plano do corte, com dona e conferência.

A dívida antiga foi para Aurélia no mesmo dia. Quanto tempo para trás, de que forma e com que aviso são perguntas para ela, com o jurídico. A equipe levou o fato, a conta e a mensagem de 2021.

::: exercicio Conte a quem não perguntou
Escreva a mensagem de Hélder e Salete a Aurélia, em até sete frases. Ela não sabe que a comparação encontrou um erro antigo e prometeu ao conselho o corte no dia 30.
:::
::: solucao
Uma versão: "Aurélia, a comparação dos dois sistemas mostrou um erro do antigo, e não do novo. Há pelo menos seis anos, quem tem dois projetos recebe um adicional de campo em vez de dois. Hoje são 37 pessoas e R\$ 3.330 por mês. O total para trás pode chegar perto de R\$ 240 mil, e ainda falta contar. O corte do dia 30 continua de pé. Pedimos duas coisas: autorizar até sexta o pagamento manual deste mês, e decidir com o jurídico como tratar o passado. Salete levantou a dúvida em 2021 e não teve resposta; mandamos a mensagem junto, porque você vai precisar da data."

**Correção, de 0 a 5.** Diz de quem é o erro e quem foi atingido, com número (1). Separa o que se sabe do que é estimativa (1). Separa o mês corrente da dívida antiga (1). Pede uma decisão com data (1). Conta a história de 2021 como fato, sem acusar o coordenador nem expor Salete (1). Perde um ponto quem esconde o assunto no fim de um relatório sobre o corte.
:::

### A pesquisa sobre erros que aparecem
Amy Edmondson estudou erros de medicação em equipes de dois hospitais. As equipes diferiam em quantos erros cometiam, e também na chance de **perceber** e aprender com eles [@edmondson1996]. Para quem lê uma lista de diferenças, a consequência é direta: uma lista curta pode ser sinal de sistema bom ou de triagem com medo. O número sozinho não separa as duas.

E o receio de que contar traga uma enxurrada de cobranças? Um hospital universitário de Michigan passou a contar os erros aos pacientes e a oferecer compensação. Os processos caíram de 2,13 para 0,75 por mês a cada 100 mil atendimentos [@kachalia2010]. É um antes e depois, as ações já vinham caindo no estado, e os autores dizem que o desenho não prova causa. Dos dois estudos, lemos o resumo. Nenhum trata de folha de pagamento. Eles não garantem que Aurélia será bem recebida. Tiram a força da frase "se contarmos, será pior".

**Um degrau acima.** Quem é principal combina antes de ligar a sombra para onde vai o defeito **do antigo**, com dono e prazo, porque ele quase sempre aparece. Aurélia tem mais a rever. Ela pediu "lista zerada até o dia 30" e, sem querer, premiou quem fechasse a linha mais depressa. Também foi a casa dela que deixou uma pergunta de 2021 sem resposta. A sombra só a repetiu, com 37 nomes.

## A folga de um centavo que custa dez mil reais
"Aceitamos diferença de até um centavo." A frase parece prudente, e a primeira passada já deu o exemplo que a derruba. O programa compara 8.000 valores com a folga ligada.

```python rodar
def comparar(valores, folga):
    fora, soma, sinais = 0, 0, {-1: 0, 0: 0, 1: 0}
    for valor in valores:
        antigo = (valor * 5 + 50) // 100
        novo = valor * 5 // 100
        d = novo - antigo
        fora += abs(d) > folga
        soma += d
        sinais[(d > 0) - (d < 0)] += 1
    return fora, soma, sinais


fora, soma, sinais = comparar(range(1000, 9000), folga=1)
print("fora da folga de 1 centavo:", fora)
print("novo menor, igual, maior:", tuple(sinais.values()))
print("soma das diferenças, em centavos:", soma)
```

Nenhum caso ficou fora da folga. O painel está verde. Metade das tarifas saiu um centavo menor, e **nenhuma** saiu maior. Em dois milhões de tarifas por mês, número inventado, são um milhão de centavos: dez mil reais por mês em uma direção só.

A folga por caso esconde o viés. Um erro honesto de arredondamento erra para os dois lados, e a soma fica perto de zero. Por isso toda folga pede uma segunda medida: a **soma** das diferenças, com sinal, e a contagem de quantas foram para cada lado. Bland e Altman recomendam exatamente esse par, a média das diferenças e o espalhamento delas, em vez de um índice único [@bland1986]. Se de 4.000 diferenças as 4.000 foram para o mesmo lado, não existe acaso que explique.

## O governo que recebeu o conselho e não o seguiu
Em fevereiro de 2016, o Canadá começou a trocar a folha de pagamento de cerca de 290 mil servidores federais por um sistema chamado Phoenix. Dezesseis meses depois, havia 51 mil pessoas com 228 milhões de dólares canadenses a receber, e 59 mil que tinham recebido 295 milhões a mais [@senado2018, p. 14].

A auditoria e as comissões do parlamento reconstruíram as decisões. O projeto tinha previsto um piloto com um departamento. Em junho de 2015, a direção o cancelou, porque havia defeitos graves e não dava tempo de remarcar sem atrasar. Uma consultoria recomendou, antes da entrada no ar, começar por poucos departamentos e manter o sistema antigo rodando em paralelo, para comparar os resultados. A auditoria concluiu que a direção do projeto não considerou essas recomendações [@camara2018].

Leia a sequência com cuidado, porque ela é comum. Os defeitos encontrados foram a **razão para não fazer** a verificação que os mediria. O prazo venceu a prova. Quem decidiu não escondeu nada de si: tinha um relatório dizendo o risco.

Este caso não prova que a execução paralela teria evitado o desastre. O sistema entrou sem funções importantes, havia pouca gente treinada, e o problema tinha muitas partes. O que ele mostra é mais estreito: comparar uma folha com a outra, por um ciclo, teria posto números em uma conversa que só tinha opiniões.

## O ensaio que derrubou um modelo de 0,90 para 0,50
O caso oposto vem de um hospital infantil em Toronto. A equipe tinha um modelo que lê ultrassom de rins e estima quais bebês precisarão de cirurgia. Nos dados guardados, ele ia muito bem: 0,90 em uma medida em que 0,50 equivale a cara ou coroa. No ensaio silencioso, com os pacientes do dia e as equipes de atendimento sem ver as previsões, caiu para 0,50 [@kwong2022].

Os pacientes novos eram mais jovens, e a equipe suspeitou disso. Ajustar pela idade quase não mudou nada. A causa principal era o **formato do arquivo**. As imagens antigas tinham sido gravadas em um formato que comprime e perde detalhe. As novas chegavam em outro. Regravar as novas no formato antigo levou a medida a 0,85, e um segundo ensaio silencioso, com pacientes diferentes, deu 0,91 [@kwong2022].

Três lições passam para qualquer sistema. O teste com dados guardados **não** substitui a sombra, porque o caminho do dado de hoje é outro. A primeira explicação plausível estava errada, e só um experimento a descartou. E depois do conserto a equipe fez outro ensaio, com casos que o conserto nunca tinha visto. A amostra é pequena, 150 pacientes no primeiro ensaio e 202 no segundo, e vem de um só hospital.

## Concordar com o antigo e desagradar às pessoas
Volte ao GitHub. Em 2015, a troca terminou com 24 horas de comparação total e dezenas de milhões de junções praticamente idênticas nos dois caminhos [@marti2015]. É uma das sombras mais bem relatadas que existem.

Oito anos depois, a empresa trocou de novo aquela peça, e contou o motivo. Havia um fluxo constante de chamados de pessoas perguntando por que o site não juntava dois arquivos que o programa na máquina delas juntava sem reclamar. Para elas, a resposta do site estava errada [@cooper2023].

As duas histórias são verdadeiras. A sombra de 2015 comparou o novo **com o antigo do site**. As pessoas comparavam o site **com o programa que tinham em casa**. A referência certa para elas nunca entrou no experimento. A leitura é da aula, e a pergunta que sai dela serve em qualquer projeto: com o que a pessoa do outro lado vai comparar a nossa resposta? Se não for com o sistema antigo, falta um terceiro na comparação.

## O que a sombra não consegue ver, por construção
Alguns resultados só existem depois que alguém age, e a sombra não age.

Suponha que a Farol teste em sombra um novo critério para aceitar propostas. O antigo recusou Jonas, e o novo o aceitaria. Quem está certo? Não há como saber: Jonas não tem apólice, e nunca se verá se ele teria sinistro. Himabindu Lakkaraju e colegas chamam isso de problema dos **rótulos seletivos**: só se observa o desfecho dos casos que o decisor antigo deixou acontecer, e esses casos não são uma amostra justa do todo. Eles o descrevem em fianças, saúde e seguros [@lakkaraju2017].

A consequência é desconfortável. Nas decisões em que os dois concordam, a sombra confirma. Nas decisões em que discordam, que são as que interessam, ela fica muda em um dos lados. Para sair disso é preciso **agir** em uma parte pequena dos casos, com consentimento de quem responde pelo risco, e aí já não é sombra.

O mesmo vale para o que muda quando a pessoa vê a resposta: um texto confuso, um botão no lugar errado, uma recomendação que ninguém segue. E vale ao contrário. Se a equipe de atendimento **enxerga** o resultado da sombra, começa a usá-lo, e o ensaio deixa de ser silencioso. O estudo de Toronto escondeu as previsões de quem atendia justamente para que não influenciassem a conduta [@kwong2022].

## Uma lista que ninguém lê
Uma comparação em produção gera uma lista por dia. No começo há milhares de linhas, com meia dúzia de causas. Se a equipe trabalha linha por linha, desiste na segunda semana, e a lista vira paisagem.

O trabalho rende por **causa**. Agrupe as diferenças por uma assinatura simples: campos que divergiram, direção, tipo de pedido. Trate o maior grupo primeiro e veja se ele some. O número que vale acompanhar é quantas causas novas apareceram na semana, e não quantas linhas. Enquanto aparecem causas novas, a comparação está ensinando. Quando só aparecem linhas de causas conhecidas, ela está cobrando.

Há um motivo mais fundo para reduzir a lista, e ele vem do estudo da atenção. Jeremy Wolfe e colegas mediram o que acontece com quem procura um alvo **raro**, como uma arma em uma bagagem ou um tumor em um exame. Quando o alvo aparece em 1% ou 2% dos casos, as pessoas o deixam passar muito mais do que quando aparece em metade [@wolfe2007]. O problema não some com esforço: várias tentativas de fazer os participantes mudarem de critério falharam. Uma lista em que 98 de cada 100 diferenças são de horário fabrica essa situação. O defeito passa na frente de uma pessoa competente e atenta, e ela não o vê.

O mesmo estudo traz a saída que funcionou: períodos curtos de treino em que o alvo é frequente e a resposta certa aparece na hora [@wolfe2007]. Traduzido para a triagem, o que é inferência da aula: plante, toda semana, algumas diferenças falsas e conhecidas. Se a pessoa as encontra, a leitura está viva. Se passam, o problema é a lista, e não a pessoa.

Reserve a pessoa antes de ligar o experimento. Alguém que conheça a **regra**, com horas marcadas, e não quem sobrar da equipe técnica. A sombra sem triagem custa o dobro da máquina e produz uma sensação de cuidado, que é pior do que saber que não houve cuidado.

## Quem fica no resto
"Zero diferença em 99,8% dos tipos" soa bem até se perguntar quem são os outros. Os tipos raros costumam ser gente: a pensão dividida entre três filhos, a apólice com decisão judicial, o nome sem sobrenome, o endereço que é um barco. São raros no banco de dados e inteiros na vida de quem os tem.

A média os apaga duas vezes. A amostra ao acaso quase não os sorteia. E, quando aparecem, a diferença deles é pequena demais para mudar a taxa. O remédio é o mesmo das duas vezes: uma lista, feita com o atendimento, dos casos que precisam ser comparados **um a um**, ainda que sejam vinte.

## Quando não vale a pena
Dispense a sombra, ou pare de insistir nela, nestas situações:

- **A regra mudou de propósito em quase tudo.** Não há referência. Use casos calculados à mão.
- **O volume é pequeno e o caso é grave.** Com 30 pedidos por mês, a regra do três não vai dizer nada útil em um ano. Confira todos, à mão, com duas pessoas.
- **Dá para repetir o passado.** Se os pedidos e o estado de meses fechados existem, repita-os em uma semana antes de esperar um mês novo. A sombra ao vivo fica para o que o passado não mostra.
- **O efeito não pode ser separado do cálculo.** Se o sistema antigo calcula gravando, e ninguém sabe onde uma coisa acaba, o risco de vazamento supera o ganho.
- **Um erro é barato e volta em minutos.** Um canário pequeno responde mais depressa e fala de gente de verdade.

::: limite O que a evidência desta aula não alcança
Os relatos do GitHub, da AWS e do Facebook foram escritos por quem fez o trabalho, sobre projetos que deram certo. Não encontramos, nesta busca, estudo que comparasse equipes com e sem execução em sombra e medisse defeitos depois da troca. O que está provado é a conta e a condição de invisibilidade. O que está bem documentado é que tráfego real acha casos que os testes não tinham. Quanto isso economiza, ninguém mediu de forma independente que tenhamos visto.
:::

# agora
## A ficha da sombra, preenchida
O desafio da primeira passada faz a triagem. A ficha vem antes dela, e cabe em uma página. Este é o modelo com o caso da Farol, e todos os números são inventados.

| Campo | Preenchimento |
|---|---|
| Pergunta | O cálculo novo da tarifa dá o mesmo valor que o antigo? Não mede carga nem tela |
| Invisível para quem | Clientes, corretores e o provedor de mensagens |
| O que é copiado | Produto, valor, forma de pagamento, data. Sem nome, documento nem endereço |
| Regra de igualdade | Tarifa: idêntica. Data de vencimento: idêntica. Hora: até 5 segundos do pedido |
| Folga e soma | Folga zero por caso; soma das diferenças do dia com sinal |
| Efeitos travados | Banco só leitura; sem rota para o provedor; fila própria; marca "sombra" nas medições |
| Tipos que precisam aparecer | 14 combinações, mais 22 apólices com decisão judicial, uma a uma |
| Regimes | Dia comum, fechamento, reajuste anual (repetindo janeiro passado) |
| Quanto falta | 1 milhão de pedidos seguidos sem diferença sem causa, desde a última correção |
| Quem tria | Dalva, da área de tarifas, duas horas por dia, até 30 de junho |
| Quem decide se o antigo está errado | Ícaro, responsável pelo produto, em até dois dias úteis |
| Quando desligar a sombra | Se o tempo de resposta do titular subir 5% |
| Quando apagar | Pedidos copiados: 15 dias. Registro de diferenças: 30 dias após o corte |
| O que esperamos achar | Até 2% de diferença na primeira semana, quase toda de horário |
| O que ficará sem prova | A chamada ao provedor e a reação das pessoas à tela |

Os campos que as equipes mais deixam em branco são os três últimos. Eles são os que valem mais em uma auditoria, porque foram escritos antes do resultado.

## Seis perguntas para segunda-feira
Leve estas perguntas a quem disser "já está rodando em sombra". Não precisa saber programar para fazê-las.

1. O que acontece com a resposta nova: vai para o lixo ou é comparada com uma regra escrita?
2. Se o sistema novo tentar mandar uma mensagem agora, o que o impede?
3. Quantos pedidos seguidos sem diferença, **desde a última correção**?
4. Que tipos de caso ainda não apareceram nenhuma vez? Quem fez essa lista?
5. Que dados pessoais foram copiados, e em que dia serão apagados?
6. Quem leu a lista de diferenças ontem?

Se a resposta à sexta for silêncio, as outras cinco não importam muito.

## Exercícios
::: exercicio 1. O que dá para dizer?
Uma sombra comparou 12 mil pedidos em um mês e não achou diferença. Escreva a frase que a equipe pode dizer, com o teto, e a que ela não pode.
:::

::: solucao
Pode dizer: "com 95% de confiança, menos de 0,025% dos pedidos **como estes** sairiam diferentes; no mês que vem, com o mesmo volume, esperamos no máximo uns três". O teto é $3/12.000 = 0{,}025\%$. Não pode dizer "está igual", nem falar de tipos que não apareceram, nem de dezembro se o mês foi maio.
:::

::: exercicio 2. O contador
São 8 mil pedidos por dia, durante 30 dias. No dia 20, à noite, a equipe corrigiu um defeito. Dos dias 21 a 30 não houve diferença. Quantas comparações contam?
:::

::: solucao
As dos dez últimos dias: 80 mil, com teto de $3/80.000$, ou 3,75 em 100 mil. As 160 mil anteriores testaram outro programa. Elas ainda servem para uma coisa: repetidas contra o programa corrigido, voltam a contar. É o argumento mais forte para guardar os pedidos, e ele precisa caber no prazo de apagar combinado com quem cuida dos dados.
:::

::: exercicio 3. Doze tipos ao mesmo tempo
A Farol tem 12 tipos de contrato e quer afirmar, com 95% de confiança para o conjunto, que **em cada um** a taxa de diferença é menor que 1%. Quantas comparações por tipo?
:::

::: solucao
Se cada afirmação falha com chance de 5%, doze juntas podem falhar bem mais. Divida o risco: $0{,}05/12$ para cada tipo. A soma das doze chances de errar não passa de 5%, sejam os tipos independentes ou não. A condição é $0{,}99^{n} \le 0{,}05/12$, o que dá $n \ge \ln(0{,}05/12)/\ln(0{,}99) = 545{,}3$. São 546 por tipo, 6.552 no total. Sem dividir o risco seriam 299 por tipo.

O custo é menos que o dobro, e a frase ficou muito mais forte. O difícil não é a conta: um tipo com 20 contratos por mês levaria mais de dois anos. Para ele, confira todos à mão.
:::

::: exercicio 4. A gêmea falou
Em 10 mil pedidos, as duas instâncias antigas diferem em 4% e a nova difere da principal em 7%. Há defeito?
:::

::: solucao
Compare com o tamanho do acaso. O desvio da diferença entre as duas proporções é cerca de $\sqrt{0{,}04 \cdot 0{,}96/10^4 + 0{,}07 \cdot 0{,}93/10^4} = 0{,}0032$. A distância é 0,03, mais de nove desvios. Há sinal.

Quanto? Se ruído e defeito são independentes, um pedido concorda quando nenhum dos dois aparece: $0{,}93 = 0{,}96\,(1-d)$, e $d = 3{,}1\%$. O próximo passo não é mais estatística. É abrir os casos e procurar o que têm em comum. A conta trata as duas proporções como se viessem de amostras separadas; elas usam os mesmos pedidos, e uma análise por pares seria mais precisa.
:::

::: exercicio 5. Prove que ruído total esconde qualquer defeito
Um campo tem $m$ valores possíveis. No titular, ele é sorteado com a mesma chance para cada valor, sem relação com a sombra. Mostre que a taxa de diferença é a mesma para **qualquer** comportamento do sistema novo nesse campo.
:::

::: solucao
Seja $X$ o valor do titular e $Y$ o da sombra, independentes, com $\Pr[X = x] = 1/m$ para todo $x$. Então
$$ \Pr[X = Y] = \sum_{y} \Pr[Y = y]\,\Pr[X = y] = \frac{1}{m}\sum_y \Pr[Y = y] = \frac{1}{m}. $$
A taxa de diferença é $1 - 1/m$, e a distribuição de $Y$ sumiu da conta. Um sistema novo que devolve sempre "A", ou que sorteia direito, dá o mesmo número. É o que o programa das gêmeas mostrou: o aviso difere em metade das vezes nos dois casos.

Consequência: comparar um a um é inútil nesse campo. Contar quantas vezes cada valor aparece na sombra denuncia o "sempre A" em poucas dezenas de pedidos.
:::

::: exercicio 6. Corte o pedido
O pedido de cotação da Farol traz: nome, CPF, data de nascimento, CEP, modelo do carro, uso do carro, cupom, telefone, valor, data. A tarifa usa idade em anos, região, modelo, uso, valor e data. O que vai para a sombra?
:::

::: solucao
Modelo, uso, valor e data seguem como estão. Da data de nascimento, mande a **idade em anos**, calculada antes da cópia. Do CEP, mande a **região** que a tarifa usa. Nome, CPF, telefone e cupom ficam. Para ligar as duas respostas, um número do pedido criado para isso.

Dois cuidados. Se o defeito estiver no cálculo da idade, esta sombra não o verá: anote no campo "o que ficará sem prova" e teste a idade com datas inventadas. E idade, região e modelo juntos ainda podem apontar para uma pessoa em uma cidade pequena. Cortar diminui o risco e não transforma o dado em anônimo.
:::

## Um caso com mais de uma resposta defensável
::: exercicio 7. Questão de qualificação: a folha de Serra Clara
O Instituto de Previdência de Serra Clara, fictício, paga 62 mil benefícios por mês. O sistema novo está em sombra há três meses. Você decide se ele assume no mês que vem.

**Os fatos.** No primeiro mês houve 41 diferenças. No segundo, a equipe corrigiu 38 e declarou 3 como "ruído de arredondamento". No terceiro, sem mudanças no programa, houve zero diferença sem causa e as mesmas 3 de arredondamento, sempre um centavo a menos no novo. As pensões divididas entre dependentes são 140 por mês. Há 22 benefícios com decisão judicial, que o sistema antigo não calcula: uma servidora faz a conta em uma planilha. O décimo terceiro só é pago em dezembro, e estamos em agosto. O contrato do sistema antigo vence em 40 dias e só renova por 12 meses. O registro de diferenças tem nome e CPF e está em uma pasta aberta ao fornecedor. A servidora da planilha se aposenta em outubro.

Decida, diga o que faria nesta semana e o que mudaria a sua decisão.
:::

::: solucao
**O que os números sustentam.** Só o terceiro mês conta para o programa atual: zero em 62 mil, teto de 0,005%, até três casos no mês seguinte. Nas pensões divididas, zero em 140 dá um teto de 2,1%, que também são até três casos, agora entre 140 famílias. Os 22 judiciais têm **zero** comparações, porque não há com o que comparar. Dezembro também tem zero.

**O que não é ruído.** Três diferenças iguais, sempre para o mesmo lado, têm causa: provavelmente uma regra de arredondamento. O valor é pequeno. Ainda assim alguém precisa dizer qual regra é a certa, e a palavra "ruído" impede essa conversa.

**O que é desta semana, seja qual for a decisão.** Fechar a pasta e avaliar o acesso do fornecedor com quem cuida de proteção de dados. Calcular os 22 casos com a servidora, à mão, enquanto ela está lá, e comparar com o novo. Repetir dezembro passado nos dois sistemas. Perguntar ao fornecedor do antigo quanto custa um prazo avulso.

**Três respostas defensáveis.**

*Assumir no mês que vem*, com os 22 casos conferidos um a um, dezembro passado repetido e uma conferência total na primeira folha antes do pagamento. Apoia-se no terceiro mês limpo e na aposentadoria, que tira do prédio quem sabe conferir.

*Assumir em parte*: os benefícios comuns no mês que vem, e as pensões divididas e os judiciais quando a comparação deles existir. Custa manter dois caminhos e precisa de algum acordo sobre o contrato.

*Adiar*, pagando os 12 meses, se a repetição de dezembro mostrar diferença sem causa ou se os 22 não puderem ser conferidos a tempo. É a mais cara e a única que protege contra o que ainda não se sabe.

**Critérios de correção.** Usou só o mês sem mudanças? Traduziu o teto em pessoas? Viu que os 22 e dezembro têm zero comparações, e não zero diferenças? Recusou a palavra "ruído"? Tratou o dado pessoal como urgente, e não como nota de rodapé? Usou a data de outubro? Disse o que a faria mudar? Quem respondeu "aprovado, 99,99% de acerto" não passou, mesmo acertando a decisão.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Para achar defeitos de cálculo, sortear por tipo exige menos comparações do que sortear ao acaso?

**Material.** Uma biblioteca aberta de cálculo com histórico público de correções: datas, impostos, moedas. Escolha 30 correções em que a versão antiga devolvia um valor errado. Cada par, antes e depois da correção, faz o papel de titular e sombra.

**Método.** Monte uma população de entradas realista, a partir de dados abertos. Defina os tipos **antes** de olhar os defeitos, com duas pessoas trabalhando em separado. Para cada defeito, meça quantas comparações cada sorteio gasta até a primeira diferença, com 200 repetições. Compare as medianas por defeito.

**Dado a publicar.** A lista de defeitos, os tipos e os programas. Mostre também os defeitos que nenhum dos dois sorteios encontrou.

**Ameaças.** Defeitos já corrigidos são os que alguém achou, e podem ser mais fáceis. As entradas inventadas podem não ter os casos estranhos da vida real. Se os tipos forem definidos por quem conhece os defeitos, o resultado já nasce pronto.

# lembrar
## O que está firme e o que é aposta
**Está firme**, porque foi demonstrado: com três condições, a sombra não altera nenhuma resposta do titular; um silêncio de $n$ comparações deixa um teto perto de $3/n$; os tipos vistos uma única vez estimam o que nunca foi visto. As três contas têm suposições escritas, e a discussão honesta é sobre elas.

**Está bem documentado**, em relatos de quem fez: o tráfego real encontra casos que ninguém escreveu nos testes, uma parte das diferenças é defeito do antigo, e até um programa com prova formal teve sete diferenças achadas em sombra [@chakarov2025, p. 9].

**É aposta**: quanto tempo rodar, quanto isso economiza, e se a equipe vai continuar lendo a lista no segundo mês.

## Prova, sombra ou canário?
::: debate Três escolas para o mesmo medo
**Quem vem da verificação formal** diz que comparar casos nunca cobre todos, e que só a prova fala do que não foi visto. **Quem vem da operação** responde que a especificação também é um texto escrito por gente, e que o sistema antigo é a única descrição completa do que ele faz. **Quem vem do produto** acha as duas lentas e prefere um canário de 1%, com volta em minutos, porque só ele mede gente.

O caso da AWS sugere que as três falam de coisas diferentes. A prova pegou o que a sombra não pegaria: entradas que ninguém mandou ainda. A sombra pegou o que a prova não tinha como pegar: sete pontos em que a especificação descrevia outro sistema. Depois da troca, a equipe ainda manteve o motor antigo em sombra por um mês, com os papéis invertidos [@chakarov2025, p. 9].

A ordem que propomos é inferência da aula: prove o que é pequeno e central, ponha em sombra o que tem regra não escrita, e use o canário para o que depende de gente. O que faria trocar a ordem é o custo de errar. Se um erro custa um clique, comece pelo canário.
:::

A inversão de papéis merece virar hábito. Depois do corte, o antigo pode ficar algumas semanas recebendo cópias, sem responder a ninguém. Ele deixa de ser a verdade e vira o segundo par de olhos. O preço e o prazo dessa convivência estão em [aula:dualrun].

## Problemas em aberto
::: aberto Um relato padronizado de execução em sombra
**Pergunta.** O que um relato precisa trazer para que outra equipe confie nele? A revisão de 2026 sobre ensaios silenciosos na medicina encontrou nomes e relatos muito diferentes entre si, e nenhuma diretriz formal [@tikhomirov2026]. Não achamos nada equivalente para software. **Método.** Reunir relatos públicos, extrair volume, cobertura por tipo, regra de comparação, causas e critério de avanço, e testar um modelo com equipes. **Ameaça.** Só se publica o que deu certo.
:::

::: aberto Estimar o que falta quando a amostra se adapta
**Pergunta.** A estimativa de Turing supõe sorteio sempre igual. Uma equipe que aumenta a amostra dos tipos em que achou defeito quebra essa suposição. Böhme trata esse viés de adaptação nos geradores automáticos de teste e propõe correções [@bohme2018]. **Método.** Repetir a análise com pedidos reais e sorteio que muda ao longo do mês. **Mudaria a conclusão:** ver que o erro da estimativa é pequeno na prática.
:::

::: aberto Comparar decisões que o antigo não deixou acontecer
**Pergunta.** Quanto dá para saber sobre os casos recusados sem agir sobre eles? A técnica de Lakkaraju e colegas aproveita que decisores humanos têm rigores diferentes [@lakkaraju2017]. Um sistema antigo é um decisor só, sempre igual a si mesmo, e essa saída fecha. **Ameaça.** Qualquer resposta depende de suposições que a própria sombra não consegue verificar.
:::

## O que faria esta aula mudar de conselho
Um conjunto de trocas em que equipes sorteadas para usar sombra tivessem o mesmo número de defeitos das que não usaram. Isso diria que os testes e o canário bastavam, e que a sombra é um ritual caro. No sentido contrário, um levantamento de incidentes causados pela própria sombra, com mensagens em dobro e dados vazados, mostraria que o ensaio tem um risco que hoje contamos por casos soltos.

## Se você guardar quatro frases
1. A sombra prova que o novo faz **o que o antigo fazia**, nos casos que vimos. Escreva os casos que não vimos.
2. Zero diferença em $n$ quer dizer "até três no próximo período igual". Corrigiu algo, o contador volta a zero.
3. Trave o efeito na **permissão**, e não em um `if`. E marque o dia de apagar a cópia antes de ligar.
4. Agrupe por causa, olhe a primeira de cada conta e some com sinal. Folga sem soma esconde dinheiro.
