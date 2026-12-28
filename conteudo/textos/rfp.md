# ideia
## Um pedido de proposta compra informação antes de comprar o sistema
Na primeira passada, o pedido servia para comparar empresas pelas mesmas perguntas. Falta dizer por que perguntar é tão trabalhoso. O fornecedor sabe coisas que a escola não sabe: quanto o serviço vai custar de verdade, que parte do produto ainda não existe, quem vai atender a conta depois da assinatura. A economia chama isso de **informação assimétrica**. O pedido de proposta é uma máquina para diminuir a diferença, e cada parte dele puxa um tipo de informação.

::: definicao Pedido de proposta, nesta aula
Um conjunto de regras, publicado antes das respostas, que diz **qual problema** será resolvido, **o que elimina**, **o que pontua**, **que prova** acompanha cada resposta e **como** as respostas viram uma escolha. Se faltar a última parte, o documento é uma pesquisa de mercado com prazo.
:::

A definição é da aula e foi feita para separar três pedidos que recebem siglas parecidas. O guia do NIST sobre risco na cadeia de fornecedores descreve a ordem comum: um pedido de informação ou um questionário ajuda na triagem inicial; depois vem o pedido de proposta ou de cotação, acompanhado do que será feito [@nist161, p. 41].

| Pedido | O que você já sabe | O que quer descobrir | O que não deve fazer com ele |
|---|---|---|---|
| De informação (RFI) | O problema | Quem existe e que caminhos há | Escolher o vencedor |
| De proposta (RFP) | O problema, os mínimos e os critérios | Como cada empresa resolveria, com que prova e a que preço | Copiar a solução de uma e pedir preço às outras |
| De cotação (RFQ) | A solução inteira | O preço | Usar quando a solução ainda é discutível |

Os pesos, a régua de cada nota e o ponto de virada têm uma aula só para eles, [aula:ponderar]. Aqui o peso entra pronto. O assunto é o que vem antes e depois dele: quantas empresas chamar, o que perguntar, quem lê, como um preço baixo pode ser má notícia e o que uma demonstração prova.

## Competir e conversar puxam em direções opostas
Existem dois jeitos antigos de comprar. No primeiro, você descreve o que quer, várias empresas disputam e ganha a melhor oferta. No segundo, você escolhe uma empresa e desenha o contrato com ela. Quem estudou os dois não chegou a um vencedor. Chegou a uma troca.

Patrick Bajari, Robert McMillan e Steven Tadelis examinaram contratos privados de construção no norte da Califórnia, de 1995 a 2000. A análise deles indica que a disputa funciona mal quando o projeto é complexo, o desenho está incompleto e há poucas empresas. E ela abafa a conversa: quem compra perde a chance de usar o conhecimento de quem constrói [@bajari2008]. Nesses dados, 43% dos contratos foram negociados com uma empresa só, e 18% passaram por concorrência aberta [@herweg2017, p. 1].

Fabian Herweg e Klaus Schmidt explicam o silêncio com um modelo. Imagine que uma empresa percebeu um erro no seu projeto. Se ela avisar antes da disputa, todas as concorrentes passam a saber, e o aviso não lhe rende nada. O melhor para ela é calar, oferecer um preço agressivo, ganhar e só então propor a mudança, quando você já não tem com quem comparar [@herweg2017, p. 2]. O resultado é um teorema sobre pessoas que fazem conta, e não uma acusação. Ele diz que **a regra da disputa pode punir quem ajuda**.

O mesmo artigo mostra a saída, com a condição. Se quem compra consegue descrever de antemão as características que tornariam uma melhoria valiosa, uma disputa por pontos obtém as duas coisas: conversa cedo e concorrência. Se não consegue, precisa escolher qual perder [@herweg2017, p. 2]. Traduzindo para o pedido da rede Horizonte: "aceitamos outra forma de exportar, desde que a secretaria consiga ler o arquivo sem o sistema" recompensa a boa ideia. "Exportação em CSV, conforme o anexo 3" manda guardá-la.

::: debate Pontuar qualidade ou exigir um mínimo e olhar o preço?
**A favor dos pontos.** John Asker e Estelle Cantillon provaram que, do ponto de vista de quem compra, a disputa por pontos supera a disputa por preço com um mínimo de qualidade [@asker2008, p. 70]. A razão é intuitiva: com o mínimo, a empresa que faria melhor por pouco mais não tem motivo para oferecer.

**A favor do mínimo.** O teorema supõe que a pontuação usada representa o que o comprador quer, que o preço entra de forma linear e que a qualidade prometida será a entregue. Com nota subjetiva, pessoas cansadas e promessa difícil de cobrar, a suposição se quebra. O guia do governo britânico recomenda o mínimo seguido de preço quando a organização sabe bem de que nível precisa e é **indiferente** ao que passar dele [@bideval2021, p. 13].

**O que decide.** Pergunte se alguém pagaria a mais por um nível acima do mínimo. Em uma cópia diária dos dados, provavelmente não. Em uma tela que 400 professoras usam toda semana, provavelmente sim. Um mesmo pedido pode tratar os dois itens de jeitos diferentes.
:::

## Mais empresas na disputa ajudam até certo ponto
"Quanto mais propostas, melhor" é a frase que mais se ouve nessa hora. Dois estudos com o mesmo desenho, em países diferentes, mostram onde ela para de valer. Os dois aproveitam um limite de valor na lei: contratos logo abaixo e logo acima do limite são parecidos, e só a regra muda.

| Estudo | O que a regra mudava | Preço | Execução |
|---|---|---|---|
| Carril, Gonzalez-Lira e Walker, Departamento de Defesa dos EUA | Divulgar em portal público contratos perto de US\$ 25 mil | 6% menor, com cerca de 60% mais propostas | Chance de estouro de custo 7% maior e de atraso 8% maior, sobretudo em **serviços** e contratos complexos [@carril2022, p. 1-2] |
| Coviello, Guglielmo e Spagnolo, obras públicas na Itália | Permitir que o órgão escolha quem convidar | Sem mudança na amostra principal | Sem piora robusta; a mesma empresa ganha mais vezes [@coviello2016, p. 4] |

As leituras se completam. Abrir a porta traz preço menor e traz também empresas que quem compra não teria chamado, em geral por um motivo. Fechar a porta não piorou as obras italianas, e deixou no ar a pergunta que os próprios autores fazem: repetir a mesma empresa é confiança merecida, economia de preparo ou favor? Os dados não separam as três [@coviello2016, p. 4].

::: limite O que não dá para transportar
Os contratos americanos do estudo ficam entre US\$ 10 mil e US\$ 40 mil [@carril2022, p. 1], e os italianos são obras. Nenhum é um sistema de notas para cinco anos. Um desenho de limite mede o efeito **perto do limite**. O que se leva é o mecanismo, com um cuidado: a vantagem de ampliar a disputa diminui quando o que se compra é difícil de descrever.
:::

## O que o pedido não resolve
Quatro perguntas vizinhas ficam fora desta aula. Se vale construir em vez de comprar, a resposta está em [aula:makebuy]. O quanto você ficará preso, em [aula:lockin]. Se os documentos da finalista são verdadeiros, atuais e do serviço certo, em [aula:duedil], a próxima etapa desta mesma compra. E o que entra no contrato, em [aula:clausulas].

Há também um limite de princípio. Debra Howcroft e Ben Light acompanharam por um longo período a escolha de um pacote de software em uma organização pequena. Eles criticam a literatura que trata a escolha como um processo racional que encontra a melhor tecnologia, e mostram como vários grupos moldam a decisão [@howcroft2010]. O pedido de proposta não retira a disputa interna. Ele a obriga a deixar rastro.

# imagine
## O que o concurso de bolos mostra e o que ele esconde
**Onde acerta.** A foto e a fatia são tipos diferentes de resposta. A foto custa pouco a quem tem um bolo ruim. A fatia só custa pouco a quem tem um bolo bom. Essa diferença de custo é o que faz a fatia valer como prova.

**Onde engana.** A jurada prova o bolo que vai premiar. Quem compra um sistema prova uma demonstração e recebe, meses depois, outra coisa: aquele produto, com os seus dados, atendido por outra equipe. A fatia do concurso é o próprio produto. A do fornecedor é uma amostra escolhida por ele.

**O que esconde.** Assar um bolo de amostra custa farinha e uma tarde. Se vinte confeiteiras assam e uma ganha, dezenove trabalharam de graça. O concurso não menciona essa conta, e ela existe em todo pedido de proposta. A seção sobre quantas empresas chamar volta a ela.

# preveja
## Quem ganha pelo menor preço costuma ser quem mais errou a conta
A primeira previsão errada é a mais cara: "a proposta mais barata é a da empresa mais eficiente". Às vezes é. Há outra explicação, que nasceu nos leilões de petróleo. Engenheiros notaram que as empresas que ganhavam os lotes não obtinham o retorno que haviam calculado. O nome é **maldição do vencedor**, e a ideia é contada assim por Regis Signor e colegas, que a trouxeram para a lei brasileira de licitações [@signor2022].

O raciocínio dispensa má-fé. Três empresas estimam o custo do mesmo trabalho. Uma erra para cima, uma acerta, uma erra para baixo. A que errou para baixo oferece menos e ganha. A disputa **seleciona o erro**.

Em tecnologia, o caso clássico é de Thomas Kern, Leslie Willcocks e Eric van Heck. Eles acompanharam ao longo do tempo um caso de terceirização em que o fornecedor prometeu mais do que cabia no preço. O artigo descreve o efeito na gestão do contrato e na relação, e conta que o alívio veio quando as duas partes aceitaram renegociar [@kern2002]. A lição que interessa a quem compra está nesse final: a maldição tem o nome do vencedor e cai também sobre o cliente.

## Ver o preço muda a nota do resto
Imagine que você precisa dar nota à qualidade de duas propostas. Na capa, uma diz R\$ 280 mil e a outra, R\$ 340 mil. Você acha que consegue ignorar a capa?

Omer Dekel e Amos Schurr fizeram uma pesquisa e três experimentos, com participação de gente que trabalha avaliando compras públicas. Quem via o preço enquanto avaliava a qualidade dava vantagem indevida à proposta mais barata. O desvio desapareceu quando o preço só era revelado depois de fechadas as notas [@dekel2014]. É raro um viés ter um remédio tão barato: dois envelopes e um calendário.

Anos depois, Dekel e Yoav Dotan testaram outra decisão das mesmas pessoas: aceitar ou recusar uma proposta defeituosa e barata. Ali o viés não apareceu. Os autores atribuem a diferença, com cautela, ao tipo de tarefa: dar nota é diferente de decidir se passa ou não passa [@dekel2017]. Para o seu pedido, a consequência é organizar a leitura em duas perguntas separadas. Primeiro, passa? Depois, com o preço escondido, quanto vale?

## Uma nota antiga vaza para assuntos que não são dela
Ricky Wong deu a 104 pessoas com experiência em avaliar fornecedores a mesma ficha de desempenho recente. Só um dado mudava: a nota de **custo** do ano anterior, 9 para um grupo e 1 para o outro. O texto avisava que as quatro dimensões eram independentes.

| O que foi perguntado | Passado 9 em custo | Passado 1 em custo |
|---|---|---|
| Nota atual de custo | 7,08 | 3,39 |
| Chance de contratar de novo | 71% | 59% |

As notas de atendimento e de outras dimensões também subiram ou desceram junto, e um segundo estudo, com cerca de 400 pessoas e valores menos extremos, repetiu o padrão [@wong2024]. Duas correções baratas funcionaram pela metade. Pedir dois motivos para o passado estar errado ajudou contra a nota alta. Imaginar antes o melhor e o pior fornecedor possível ajudou contra a nota baixa.

Leia com cuidado o que isso condena. Usar o histórico não é erro: ele informa. O erro é deixar que ele responda perguntas que não eram dele. Ponha o histórico como **critério próprio**, com prova, e tire o nome da empresa das outras folhas quando for possível. O guia britânico avisa que o anonimato quase nunca se sustenta de verdade [@bideval2021, p. 23], e então a separação por assunto é a defesa que resta.

## Texto bem escrito deixou de ser sinal de cuidado
Por muito tempo, uma proposta feita sob medida dizia algo sobre quem a escreveu. Dava trabalho, e quem não pretendia caprichar não caprichava ali. Anaïs Galdin e Jesse Silbert mediram isso em uma plataforma de trabalho freelancer, na área de programação. Antes dos modelos de linguagem, uma proposta mais personalizada em um desvio padrão valia, para quem contratava, o mesmo que cobrar US\$ 26 a menos. A personalização previa trabalho concluído com sucesso. Depois da adoção em massa, as duas relações enfraqueceram muito ou sumiram [@galdin2025, p. 3].

As autorias simularam um mercado em que escrever não custa nada e o texto deixa de informar. As pessoas do quinto mais capaz são contratadas 19% menos, e as do quinto menos capaz, 14% mais [@galdin2025, p. 5]. O número vem de um modelo, e não de uma contagem direta.

O estudo fala de pessoas em trabalhos pequenos. A passagem para pedidos entre empresas é inferência desta aula, e parece difícil escapar dela: **a parte do pedido que só pede prosa perdeu valor**. Pontue menos o parágrafo sobre metodologia. Pontue mais o arquivo exportado, o acesso de teste e a ligação para um cliente atual, que continuam custando mais a quem não tem.

# rodar
## Com dez concorrentes, a proposta que ganha erra mais
A maldição do vencedor parece uma história sobre gente afobada. Ela é aritmética. Suponha que o trabalho custe 100 para qualquer empresa, em milhares de reais, e que ninguém saiba disso. Cada uma estima com um erro que vai de 20 para menos a 20 para mais, todos os valores com a mesma chance. Ninguém é otimista: na média, cada empresa acerta. Todas somam 10 de margem e enviam o preço.

::: teorema A disputa escolhe o erro mais baixo
Se $n$ empresas estimam o mesmo custo com erros independentes e uniformes entre $-d$ e $d$, o erro médio da estimativa **mais baixa** é

$$ -\,d\,\frac{n-1}{n+1} $$
:::

::: demonstracao
Escreva cada erro como $-d + 2d\,U_i$, com $U_i$ uniforme entre 0 e 1. O menor erro corresponde ao menor $U_i$, que chamamos de $M$. A chance de $M$ passar de $t$ é a chance de todos passarem: $(1-t)^n$. A média de uma variável entre 0 e 1 é a área sob essa curva, então $\mathbb{E}[M] = \int_0^1 (1-t)^n\,dt = \frac{1}{n+1}$. Logo, o erro médio é $-d + \frac{2d}{n+1} = -d\,\frac{n-1}{n+1}$.
:::

Com $n = 1$, o erro médio é zero. Com 3, é metade de $d$. Com 10, passa de 80% de $d$. O programa refaz a conta com erros inteiros, de 1 em 1, e por isso dá números um pouco diferentes dos da fórmula.

```python rodar
from fractions import Fraction as F

CUSTO = 100
erros = range(-20, 21)
total = len(erros)


def erro_do_menor(n):
    soma = F(0)
    for e in erros:
        maior_ou_igual = F(20 - e + 1, total) ** n
        maior = F(20 - e, total) ** n
        soma += e * (maior_ou_igual - maior)
    return float(soma)


print("empresas  erro médio de quem ganha  lucro")
for n in (1, 2, 3, 5, 10):
    e = erro_do_menor(n)
    preco = CUSTO + e + 10
    print(f"{n:8} {e:25.1f} {preco - CUSTO:6.1f}")
```

Leia a última coluna. Com duas propostas, quem ganha lucra um pouco. Com três, empata. Com cinco, assinou um prejuízo de 3,7 sobre 100, e com dez, de 6,8. Nenhuma empresa mudou de comportamento. Só o número de concorrentes mudou.

```svg alt="Quatro linhas, uma para 2, 3, 5 e 10 empresas. A estimativa de quem ganha se afasta do custo real para a esquerda, e o preço passa de um lucro de 3 para uma perda de 7" legenda="A linha amarela é o custo real. A bolinha é o que a vencedora calculou; o quadrado é o que ela cobra. Quando o quadrado fica à esquerda da linha, há prejuízo."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><path d="M293 34V262" stroke="#facc15" stroke-width="3"/><text x="292.8" y="24" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">custo real: 100</text><text x="20" y="56" font-size="15" fill="#e6edf3" text-anchor="start">2 empresas</text><path d="M208 74H324" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="208" cy="74" r="7" fill="#6aaeff"/><rect x="325" y="67" width="14" height="14" rx="2" fill="#34d399"/><circle class="pulso" r="4" fill="#ffffff"><animateMotion dur="2.6s" repeatCount="indefinite" path="M208 74H324"/></circle><text x="392" y="56" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">lucro 3</text><text x="20" y="110" font-size="15" fill="#e6edf3" text-anchor="start">3 empresas</text><path d="M166 128H282" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="166" cy="128" r="7" fill="#6aaeff"/><rect x="283" y="121" width="14" height="14" rx="2" fill="#a9b7c6"/><circle class="pulso" r="4" fill="#ffffff"><animateMotion dur="2.6s" repeatCount="indefinite" path="M166 128H282"/></circle><text x="392" y="110" font-size="15" fill="#a9b7c6" text-anchor="end" font-weight="700">empata</text><text x="20" y="164" font-size="15" fill="#e6edf3" text-anchor="start">5 empresas</text><path d="M123 182H239" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="123" cy="182" r="7" fill="#6aaeff"/><rect x="240" y="175" width="14" height="14" rx="2" fill="#fb8b8b"/><circle class="pulso" r="4" fill="#ffffff"><animateMotion dur="2.6s" repeatCount="indefinite" path="M123 182H239"/></circle><text x="392" y="164" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">perde 4</text><text x="20" y="218" font-size="15" fill="#e6edf3" text-anchor="start">10 empresas</text><path d="M84 236H200" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="84" cy="236" r="7" fill="#6aaeff"/><rect x="201" y="229" width="14" height="14" rx="2" fill="#fb8b8b"/><circle class="pulso" r="4" fill="#ffffff"><animateMotion dur="2.6s" repeatCount="indefinite" path="M84 236H200"/></circle><text x="392" y="218" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">perde 7</text><circle cx="30" cy="287" r="7" fill="#6aaeff"/><text x="46" y="292" font-size="15" fill="#a9b7c6" text-anchor="start">estimativa média de quem ganha</text><rect x="23" y="306" width="14" height="14" rx="2" fill="#34d399"/><text x="46" y="318" font-size="15" fill="#a9b7c6" text-anchor="start">preço, já com margem de 10</text></svg>
```

::: limite O que o modelo deixa de fora
Empresas experientes conhecem a maldição e sobem o preço para se proteger, tanto mais quanto maior a disputa. Se todas fizerem isso bem, o prejuízo médio some, e **a proposta mais barata deixa de cair** quando você chama mais gente. O modelo também supõe um custo igual para todas. Quando as empresas são de fato diferentes, parte do preço baixo é eficiência. A dificuldade prática é que, de fora, as duas partes têm a mesma aparência: um número pequeno.
:::

## O preço muito baixo volta depois da assinatura
O que acontece com quem ganhou errando? Francesco Decarolis aproveitou que a disputa pelo menor preço chegou aos órgãos públicos italianos em datas diferentes. Pelo menos **metade da economia** obtida na assinatura se perdeu em renegociação. Quando a proposta mais baixa era examinada antes de ser aceita, a execução não piorava, e o exame também tinha preço: a economia inicial encolhia um terço e a contratação demorava mais [@decarolis2014].

No Brasil, Caroline Frison mediu a diferença em obras de uma universidade federal. Uma delas foi contratada com 14,5% de desconto. Somados os aditivos e subtraído o que foi retirado do contrato, o desconto real caiu para 7,7%. Em outra, o desconto de 4% virou um acréscimo de 5% [@frison2025, p. 70]. Ela visitou oito prédios para saber se desconto maior trazia qualidade pior. Não encontrou correlação forte, e a maldição do vencedor não se confirmou naquela amostra. Um detalhe do trabalho explica parte disso: todos os preços estavam dentro da faixa considerada exequível [@frison2025, p. 141-142].

Os dois estudos cabem juntos. O alarme do preço baixo serve para o que está **fora** da faixa. Dentro dela, desconto é só desconto, e a qualidade depende mais do projeto e da fiscalização.

| Regra para desconfiar do preço | De onde vem | O que ela manda fazer |
|---|---|---|
| Mais de 10% abaixo da média das propostas ou do custo estimado por quem compra | Governo britânico | Levar a uma revisão central [@alt2026, p. 4] |
| Abaixo de 50% do valor orçado, em bens e serviços do governo federal | Norma federal brasileira, segundo o TCU | Investigar; a empresa pode demonstrar que consegue [@tcu541] |
| Abaixo de 75% do valor orçado, em obras e serviços de engenharia | Lei 14.133, art. 59 | O TCU lê como presunção que admite prova em contrário [@tcu541] |

As três têm um ponto em comum: o número **abre uma conversa**, e não elimina. A empresa pode ter uma técnica melhor ou aceitar perder para entrar no mercado. O documento britânico acrescenta que até quem entra para perder precisa mostrar de onde sairá o dinheiro [@alt2026, p. 4].

## Quantas empresas chamar é uma conta que se faz
Cada proposta a mais aumenta a chance de encontrar uma boa e cobra horas de quem lê. Eli Snir e Lorin Hitt estudaram um mercado eletrônico de serviços de programação e viram o segundo efeito: projetos de maior valor atraíam mais propostas, com qualidade média menor, e eram fechados com muito menos frequência [@snir2003]. Quem recebe demais acaba não escolhendo.

Um modelo pequeno mostra a forma da conta. Diga que a diferença de valor entre a pior e a melhor proposta possível seja $D$, que cada uma caia em qualquer ponto dessa faixa e que ler e testar cada proposta custe $c$. Com $n$ propostas, a melhor fica em média a $\frac{n}{n+1}$ do caminho. É o mesmo cálculo do teorema anterior, visto pelo outro lado.

$$ \text{saldo}(n) = D\,\frac{n}{n+1} - c\,n, \qquad n^{*} \approx \sqrt{D/c} - 1 $$

A segunda expressão sai de igualar o ganho de mais uma proposta, perto de $D/(n+1)^2$, ao custo $c$. Para a rede Horizonte, com números inventados: $D$ = R\$ 300 mil em cinco anos, $c$ = R\$ 12 mil em horas da comissão e das escolas.

```python rodar
DISTANCIA = 300
LER = 12
RESPONDER = 20

print("n  ganho esperado  gasto de ler  saldo  gasto delas")
for n in range(1, 9):
    ganho = DISTANCIA * n / (n + 1)
    saldo = ganho - LER * n
    print(f"{n} {ganho:15.0f} {LER * n:13} {saldo:6.0f} {RESPONDER * n:12}")
```

O melhor número é 4, e a curva é chata no topo: 3 e 5 perdem R\$ 3 mil ou menos. A partir daí, cada empresa a mais custa mais do que rende. A última coluna quase nunca aparece nas reuniões. Se responder custa R\$ 20 mil a cada empresa, um pedido com oito participantes consome R\$ 160 mil do lado de lá, e sete delas não recebem nada. Esse dinheiro volta no preço das próximas propostas, e quem tem menos fôlego para jogar fora é a empresa pequena.

::: experimento Faça a conta do seu último pedido
Some as horas de todas as pessoas que leram, assistiram e testaram, e divida pelo número de propostas. Esse é o seu $c$. Depois escreva quanto valeu, em dinheiro ou tempo, a diferença entre a escolhida e a segunda. Se for menor do que $c$, a última proposta lida saiu cara. Uma triagem com três exigências, antes do pedido completo, teria poupado os dois lados.
:::

## Dar a nota por mais gente ajuda só com o erro que é de cada um
Duas propostas valem, de verdade, 7,1 e 6,5. Quem avalia erra: o desvio típico de uma pessoa é 1,5 ponto. Qual a chance de a melhor vencer? A solução habitual é juntar mais avaliadoras e tirar a média. Ela funciona, com um teto.

::: teorema A média apaga o erro separado e conserva o comum
Suponha que o erro de cada pessoa tenha variância $\sigma^2$, e que uma fração $\rho$ dela seja **comum** a todas as que avaliam aquela proposta. A média de $k$ pessoas tem variância $\sigma^2\left(\rho + \frac{1-\rho}{k}\right)$.
:::

::: demonstracao
Escreva o erro da pessoa $j$ como $C + E_j$, em que $C$ é o mesmo para todas, com variância $\rho\sigma^2$, e os $E_j$ são independentes entre si e de $C$, com variância $(1-\rho)\sigma^2$. A média é $C + \frac{1}{k}\sum_j E_j$. A parte $C$ passa intacta pela média. A soma de $k$ termos independentes, dividida por $k$, tem variância $\frac{(1-\rho)\sigma^2}{k}$. As duas partes são independentes, e as variâncias somam.
:::

```python rodar
from math import sqrt
from statistics import NormalDist

DIFERENCA = 0.6
DESVIO = 1.5


def chance_de_acerto(pessoas, comum):
    parte = comum + (1 - comum) / pessoas
    erro = DESVIO * sqrt(2 * parte)
    return NormalDist().cdf(DIFERENCA / erro)


print("pessoas  erros separados  metade em comum")
for k in (1, 3, 5, 9, 100):
    a = chance_de_acerto(k, 0)
    b = chance_de_acerto(k, 0.5)
    print(f"{k:7} {100 * a:15.0f}% {100 * b:15.0f}%")
```

Com erros separados, uma pessoa acerta em 61% das vezes, e nove, em 80%. Se metade do erro é compartilhada, nove pessoas param em 65%, e cem também. Mais gente não conserta o que todo mundo viu do mesmo ângulo.

O que torna o erro comum? A mesma apresentação brilhante, assistida por todas na mesma sala. O preço na capa. O colega mais antigo que fala primeiro. O nome conhecido. A primeira passada pede que cada pessoa dê a nota sem ver a das outras. O teorema diz por quê: isso transforma erro comum em erro separado, que a média consegue apagar.

O tamanho do desacordo é maior do que se imagina. Elizabeth Pier e colegas refizeram todas as etapas da avaliação de projetos de saúde nos Estados Unidos, com 43 avaliadores lendo os mesmos 25 projetos. Não houve acordo entre eles sobre a qualidade, nem nas notas nem nos comentários. O resultado parecia depender mais de quem lia do que do projeto [@pier2018]. São projetos científicos já bons, e não propostas comerciais. Não encontramos, nesta busca, um estudo equivalente que medisse a concordância em pedidos de proposta.

## Vencer por 7,10 a 6,75 é quase um empate
Agora dá para olhar de novo o placar da primeira passada. Com o relatório de segurança aceito, a Cajueiro venceu por 7,10 a 6,75. Suponha que cada nota venha da média de três pessoas, que cada uma erre 1 ponto para mais ou para menos em um dia típico e que os erros sejam separados. O zero da Aroeira em exportação sai de uma regra e não treme.

A incerteza de cada total é a soma dos quadrados dos pesos, dividida por três. Para a Aroeira, $(0{,}40^2 + 0{,}35^2)/3 \approx 0{,}094$. Para a Cajueiro, $(0{,}40^2 + 0{,}35^2 + 0{,}25^2)/3 = 0{,}115$. A diferença entre as duas tem desvio de $\sqrt{0{,}209} \approx 0{,}46$. A vantagem de 0,35 fica a menos de um desvio do zero, e a chance de a Cajueiro ser de fato a melhor, pela régua combinada, é de cerca de 78%.

Setenta e oito por cento bastam? Depende do que custa descobrir mais. A rede escolheu gastar duas semanas em um teste, e a conta apoia a escolha: com três chances em quatro, a informação extra ainda pode mudar a decisão. Se o placar fosse 7,10 a 5,85, a mesma conta daria mais de 99%, e o teste valeria só como ensaio da implantação.

Há duas ressalvas. O desvio de 1 ponto é uma suposição, e o seu se mede com as notas que as pessoas deram antes de conversar. E a conta supõe erros separados. Se todas assistiram juntas à mesma apresentação, a certeza é menor do que parece.

Combine antes a frase que resolve o caso apertado: "se a diferença final for menor que meio ponto, as duas primeiras fazem o teste". Escrita depois, a mesma frase parece favor.

# linhas
## Cada parte do pedido tem uma resposta que ela quer evitar
Um bom pedido se escreve de trás para a frente. Pense na resposta inútil que cada item pode receber e mude a pergunta até que ela não caiba mais. Abaixo está o pedido da rede Horizonte, com os textos já preenchidos. O caso é fictício.

| Parte | Texto preenchido | Resposta inútil que ele impede |
|---|---|---|
| Problema | "Hoje 400 professoras lançam notas em planilhas. A secretaria refaz 1 em cada 8 boletins." | Um catálogo de funções |
| Resultado esperado | "Boletim fechado em 2 dias, com menos de 1 correção a cada 100." | "Melhoria significativa da eficiência" |
| Mínimos (passa ou não passa) | "1. Lançar nota usando leitor de tela. 2. Exportar tudo sem ajuda da empresa." | Nota alta em tela bonita compensando a exclusão de uma professora |
| Critérios, pesos e régua | "Exportação: 0 = só com pedido; 5 = arquivo com notas; 10 = notas, histórico e anexos, lidos em outro programa." | Três pessoas usando três réguas |
| Prova por item | "Envie o arquivo exportado da escola fictícia do anexo 2." | "Sim, atende plenamente" |
| Preço | "Preencha a planilha do anexo 3 para 5 anos, com 12 mil e com 20 mil estudantes." | Um valor por usuário com três asteriscos |
| O que pode mudar | "Aceitamos outra solução que cumpra o resultado. Explique o que ela troca." | O silêncio de quem viu um erro no pedido |
| Perguntas | "Até 12 de março, por escrito. Resposta a todas as empresas no dia 16." | Uma empresa sabendo mais que as outras |
| Decisão | "Quem lê o quê, quando os preços são abertos e o que acontece em caso de empate." | Regra criada depois |

Três linhas costumam faltar. A do **resultado**, porque dá trabalho medir a situação atual. A do **que pode mudar**, porque parece fraqueza admitir que o pedido pode estar errado. E a do **preço para dois tamanhos**: um valor bom para 12 mil estudantes pode esconder um degrau aos 15 mil. O custo de cinco anos tem método próprio em [aula:tco].

De onde tirar os critérios, sem copiar os do pedido anterior? Um estudo brasileiro mostra um caminho. Alberto de Medeiros Júnior, Gilberto Perez e Sérgio Lex reuniram na literatura 28 fatores usados para escolher sistemas de gestão empresarial. Consultaram 41 especialistas em duas rodadas, com 27 respostas válidas, ficaram com 18 e aplicaram a lista em uma pequena fabricante de acessórios para carros. Os autores avisam que cada empresa tem particularidades e que os usuários principais precisam entrar na conversa [@medeiros2014]. Use a lista pronta para não esquecer nada, e as pessoas que vão usar o sistema para cortar. Dezoito ainda é muito para um pedido pequeno: se dois critérios nunca separariam duas empresas reais, fique com um.

## Um requisito mínimo precisa ser caro de quebrar para os dois lados
Exigência que elimina é a ferramenta mais forte do pedido e a mais fácil de usar mal. Faça um teste com cada uma: **se a melhor proposta falhar só aqui, vamos mesmo recusá-la?** Se a sala hesita, o item é critério, e não mínimo.

O guia britânico faz a mesma pergunta em outras palavras: a exigência é importante o bastante para rejeitar uma proposta, sejam quais forem as outras vantagens dela? [@bideval2021, p. 9]. O motivo do cuidado aparece na próxima parte da aula, em um contrato de £6,2 bilhões que caiu, em parte, por causa de mínimos que ninguém queria aplicar.

Mínimo bom tem três qualidades. Alguém o defende em voz alta. Dá para verificar em um dia. E está ligado a um dano concreto: uma lei, uma pessoa que fica de fora, um dado que se perde.

## O calendário impede que uma nota contamine a outra
A ordem dos passos é uma proteção que não custa dinheiro. Cada passo fecha antes que a informação do seguinte apareça.

```svg alt="Sete etapas de cima para baixo. Uma faixa ao lado mostra que o preço fica fechado durante os mínimos, as notas e a comparação, e só abre na sexta etapa" legenda="Leia de cima para baixo. A faixa vermelha marca as etapas em que ninguém que dá nota pode conhecer o preço."
<svg viewBox="0 0 400 376" font-family="system-ui"><rect width="400" height="376" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Régua, depois qualidade e, no fim, preço</text><rect x="20" y="40" width="270" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="42" y="64" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">1</text><text x="62" y="64" font-size="15" fill="#e6edf3" text-anchor="start">ensaiar a fórmula</text><path d="M155 76V87" stroke="#a9b7c6" stroke-width="2.5"/><rect x="20" y="87" width="270" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="42" y="111" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">2</text><text x="62" y="111" font-size="15" fill="#e6edf3" text-anchor="start">publicar e responder</text><path d="M155 123V134" stroke="#a9b7c6" stroke-width="2.5"/><rect x="20" y="134" width="270" height="36" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="42" y="158" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">3</text><text x="62" y="158" font-size="15" fill="#e6edf3" text-anchor="start">conferir os mínimos</text><path d="M155 170V181" stroke="#a9b7c6" stroke-width="2.5"/><rect x="20" y="181" width="270" height="36" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="42" y="205" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">4</text><text x="62" y="205" font-size="15" fill="#e6edf3" text-anchor="start">dar notas em separado</text><path d="M155 217V228" stroke="#a9b7c6" stroke-width="2.5"/><rect x="20" y="228" width="270" height="36" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="42" y="252" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">5</text><text x="62" y="252" font-size="15" fill="#e6edf3" text-anchor="start">comparar e registrar</text><path d="M155 264V275" stroke="#a9b7c6" stroke-width="2.5"/><rect x="20" y="275" width="270" height="36" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="42" y="299" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">6</text><text x="62" y="299" font-size="15" fill="#e6edf3" text-anchor="start">abrir os preços</text><path d="M155 311V322" stroke="#a9b7c6" stroke-width="2.5"/><rect x="20" y="322" width="270" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="42" y="346" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">7</text><text x="62" y="346" font-size="15" fill="#e6edf3" text-anchor="start">demonstração com roteiro</text><rect x="306" y="134" width="78" height="130" rx="8" fill="#3b1d24" stroke="#fb8b8b" stroke-width="2"/><text x="345" y="192" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">preço</text><text x="345" y="212" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">fechado</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M155 76V328"/></circle></svg>
```

1. **Teste a fórmula com propostas inventadas.** Antes de publicar, crie quatro: uma barata e ruim, uma cara e ótima, duas parecidas. Veja quem ganha. O guia britânico manda fazer esse ensaio e incluir uma proposta de preço muito baixo [@bideval2021, p. 22]. Foi o passo que faltou no caso de £6,2 bilhões.
2. **Publique e responda perguntas.** Toda resposta vai para todas as empresas. Uma pergunta que revela um erro seu merece agradecimento e uma correção com data.
3. **Confira os mínimos.** Uma pessoa confere, outra repete. Falha pequena, como um anexo esquecido, recebe prazo igual para todas.
4. **Dê as notas por assunto, com o preço fechado.** A mesma pessoa lê a **mesma questão** em todas as propostas, uma atrás da outra. Isso mantém a régua constante [@bideval2021, p. 7]. Troque a ordem das empresas entre uma questão e outra.
5. **Compare e registre.** Cada pessoa já escreveu a nota e o motivo. Alguém que não deu nota conduz a conversa. Quem muda de nota escreve por quê.
6. **Só então abra os preços**, aplique a fórmula e teste a firmeza do resultado.
7. **Leve as finalistas para a demonstração com roteiro.** O que elas mostrarem pode mudar notas, desde que o pedido tenha dito isso no começo. Quem der nota ali não deve ter estado na abertura dos preços; se todos já os conhecem, a demonstração serve para confirmar, e não para pontuar.

::: exemplo Uma régua escrita antes evita uma discussão depois
Sem régua, Teresa deu 8 e Ivo deu 4 à exportação da mesma empresa. Parecia uma briga de temperamentos. Com a régua da tabela, os dois abriram o arquivo. Ele tinha as notas e não tinha o histórico. Pela descrição, era 5.

A divergência era sobre o que "exportar" queria dizer, e não sobre a empresa. Desacordo grande entre duas pessoas é um aviso sobre a **pergunta**. Tirar a média, 6, teria apagado o aviso.
:::

O guia britânico concorda com essa parte: a nota de consenso não deve ser uma simples média [@bideval2021, p. 24]. O teorema da parte anterior recomenda a média de notas independentes. Os dois conselhos se conciliam pela origem do erro. Se as pessoas leram a mesma prova e discordam sobre o que a pergunta pede, conversem e acertem a régua. Se a régua está clara e as notas ainda diferem em 1 ponto, é ruído: tirem a média e sigam.

## Demonstração é teatro até alguém trocar o texto
O fornecedor ensaia a demonstração com dados que nunca falham. Para que ela vire prova, quem compra precisa controlar três coisas: **os dados, a sequência e quem segura o mouse**.

::: exemplo Roteiro de 50 minutos, igual para as duas finalistas
1. **Cinco minutos.** A escola envia, na véspera, o arquivo com 30 estudantes inventados. Dois têm o mesmo nome. Um mudou de turma no meio do ano.
2. **Quinze minutos.** Uma professora que nunca viu o sistema lança as notas de uma turma. A empresa pode responder a perguntas, mas não toca no teclado. Conta-se o tempo e as vezes em que ela travou.
3. **Dez minutos.** Um colega que usa leitor de tela faz o mesmo lançamento.
4. **Dez minutos.** Uma nota está errada depois de fechado o bimestre. A secretaria corrige e mostra onde ficou registrado quem mudou.
5. **Dez minutos.** A secretaria exporta tudo e abre o arquivo em outro programa, em outro computador.

No fim, cada pessoa escreve sozinha o que viu, antes de conversar. "Não conseguiu" vale tanto quanto "conseguiu". A frase "isso entra na próxima versão" é anotada como **não tem**.
:::

O item 4 é o mais revelador e o mais esquecido. Toda demonstração mostra o caminho feliz. O trabalho de verdade mora na correção.

## A folha de notas de um critério, do começo ao fim
O preenchimento abaixo é fictício e segue o caso da primeira passada, na parte em que as duas empresas já responderam à carta.

| Campo | Aroeira | Cajueiro |
|---|---|---|
| Pergunta | Envie o arquivo exportado da escola do anexo 2 | A mesma |
| Prova recebida | Nenhuma até o dia 10 | Arquivo com 30 estudantes |
| O que foi feito com ela | Nada a abrir | Aberto em outro programa por Rute, dia 11 |
| Frase da régua que se aplica | "0 = só com pedido à empresa" | Notas presentes, histórico parcial |
| Nota de Rute, sozinha | 0 | 6 |
| Nota de Ivo, sozinho | 0 | 7 |
| Motivo da diferença | Não houve | Ivo achou o histórico em um segundo arquivo |
| Nota combinada e razão | 0, provisória | 6; o segundo arquivo não se liga ao primeiro |
| Pedido que volta à empresa | O arquivo, até o dia 10 | Como ligar os dois arquivos |

A folha tem duas virtudes. Uma pessoa de fora consegue refazer a nota. E as linhas "motivo da diferença" e "pedido que volta" são as únicas que alguém vai reler daqui a dois anos, quando a escola quiser sair do sistema.

## Conversar antes de fechar o pedido, sem dar vantagem a ninguém
Quando o problema é novo, escrever o pedido sozinho é adivinhar. Existe um meio-termo entre a disputa muda e a negociação com uma empresa só: o **diálogo competitivo**, criado na Europa em 2004 para compras complexas. Quem compra conversa em separado com cada candidata, aprende, e só depois publica o pedido final para todas [@herweg2017, p. 3-4].

A lei brasileira adotou o formato com limites estreitos. Ele serve quando há inovação, quando nenhuma solução pronta atende sem adaptação e quando o órgão não consegue especificar com precisão. As reuniões são gravadas, a solução de uma empresa não pode ser mostrada às outras sem consentimento, e a comissão tem pelo menos três servidores ou empregados permanentes [@lei14133, art. 32].

O formato traz a dificuldade de volta por outra porta. Se a sua ideia vai aparecer no pedido final aberto a todas, por que contá-la? O modelo de Herweg e Schmidt diz que o diálogo só produz troca de informação sob certas condições; fora delas, vira uma disputa de preço com mais reuniões [@herweg2017, p. 4]. E ele deixa um compromisso: o que foi dito na conversa precisa bater com a nota dada depois. No caso das usinas nucleares, contado adiante, houve nove meses de diálogo, e quem deu as notas não tinha anotações do que fora combinado [@holliday2021, p. 142].

Uma empresa privada pode copiar a parte boa em duas semanas. Meia hora com cada candidata, a mesma pauta, três perguntas: o que neste pedido vai custar caro sem trazer benefício? O que você faria de outro jeito? O que falta saber para dar um preço firme? Depois, publique o que mudou no pedido e o motivo, sem dizer de quem veio.

## Prova de conceito tem regra própria no setor público brasileiro
A decisão da primeira passada, levar duas finalistas para um teste, é boa para uma rede privada. Em um órgão público brasileiro ela não funciona assim. A Lei 14.133 permite exigir amostra ou prova de conceito do licitante **provisoriamente vencedor**, se o edital previu [@lei14133, art. 17]. O manual do Tribunal de Contas da União, atualizado em dezembro de 2026, trata a exigência como excepcional e pede justificativa. Exigir de todos é apontado como risco, porque encarece a participação [@tcu5412].

O manual reúne decisões que valem como lista de boas práticas em qualquer lugar:

- O roteiro do teste e os critérios de aceitação vão no edital, em detalhe. "Serão executados todos os testes necessários" é o exemplo do que não fazer.
- As outras empresas podem acompanhar e conhecer o resultado.
- Prazo de 48 horas para entregar amostra foi considerado curto demais.
- Defeito que dá para corrigir pede nova chance antes da eliminação.
- O produto entregue precisa ser o que foi testado [@tcu5412].

Há ainda uma decisão que surpreende quem vem do setor privado: o Tribunal não admite usar prova de conceito na fase interna, para **escolher** a solução. Ela serve para conferir se o que foi ofertado atende ao que já estava escrito [@tcu5412]. Para aprender antes de escrever, os caminhos são outros, como a consulta ao mercado. Este trecho explica a lógica. Um edital de verdade precisa da área de licitações e da jurídica.

## A carta de quem perdeu também é parte do sistema
Quando a escolha termina, sobra uma tarefa que ninguém quer: contar às outras. Uma boa carta tem quatro linhas por critério: a nota da empresa, a nota da vencedora, o que faltou e um exemplo tirado da proposta. Ela sai da folha de notas em meia hora, se a folha foi bem feita. Se leva uma semana, o problema está na folha.

A carta serve a quem compra. Escrever "vocês receberam 5 em exportação porque o arquivo não trazia o histórico" obriga a comissão a ter um motivo. E é a melhor chance de receber de novo, no próximo pedido, uma empresa que se preparou melhor.

# quebre
## Setecentos critérios, quatro propostas e o vencedor errado
Em 2012, a autoridade britânica que cuida do desmonte de usinas nucleares abriu uma disputa por doze locais, com valor estimado em £6,2 bilhões. Em 2014, anunciou o vencedor com 86,48 pontos. O segundo lugar fez 85,42. Uma empresa do consórcio derrotado foi à Justiça. Em 2016, o tribunal refez as notas contestadas: o vencedor desceu para 85,56, e o segundo subiu para 91,48 [@holliday2021, p. 67-68, 70]. A autoridade pagou perto de £97,5 milhões em acordos com duas empresas do consórcio derrotado [@holliday2021, p. 6].

O caso vale o estudo porque não havia corrupção. O tribunal não encontrou má-fé, e a investigação independente que veio depois não achou sinal de preferência pela empresa que ganhou [@holliday2021, p. 19]. Pelo contrário: por fora, o processo era exemplar. Tinha metodologia conhecida, equipe grande, consultores, auditoria interna e revisão externa. O relatório chama a atenção para isso: uma aparência impressionante produziu confiança sem base [@holliday2021, p. 15].

O que falhou, na ordem em que uma equipe pequena pode repetir:

**Critério demais.** Eram mais de 700 itens pontuáveis, com pelo menos 20 métodos de avaliação diferentes. Cerca de 40 pessoas precisaram dar mais de 2.800 notas, algumas depois de ler milhares de páginas [@holliday2021, p. 58, 68]. O relatório ressalva que um contrato daquele porte pede muitos itens. O excesso estava nos métodos.

**Mínimo demais.** Mais de 300 exigências eliminavam quem falhasse [@holliday2021, p. 75]. Várias eram administrativas. Quando a proposta que acabaria vencendo tropeçou em duas, as notas foram mudadas para mantê-la na disputa. O relatório atribui a mudança ao desejo de preservar a competição, e não de favorecer alguém [@holliday2021, p. 19]. Foi assim que uma exigência que ninguém queria aplicar virou o motivo da condenação.

**Isolamento sem conversa.** Para evitar influência, cada grupo de avaliação trabalhava em separado, e isso é bom. Faltou o passo seguinte: ninguém comparou as réguas dos grupos [@holliday2021, p. 66]. A mesma omissão valeu nota 1 para uma empresa e nota 3 para a outra [@holliday2021, p. 142].

**Registro tratado como ameaça.** Quem avaliava era desencorajado de anotar, e uma versão do treinamento falava em destruir as folhas. O tribunal considerou isso inaceitável [@holliday2021, p. 143]. A preocupação era não dar munição a quem processasse. O efeito foi não conseguir explicar as próprias notas.

**Auditoria do processo lida como auditoria do resultado.** A auditoria interna deu sinal verde: os procedimentos tinham sido seguidos. Ela não afirmava que as notas estavam certas, e a direção entendeu que sim [@holliday2021, p. 72]. Um escritório de advocacia havia encontrado incoerências entre notas e comentários, em número suficiente para ampliar a revisão a todos os itens. A direção não foi informada [@holliday2021, p. 67, 72].

## A curva que deixou £300 milhões invisíveis
O erro mais instrutivo do caso está na fórmula do preço. A autoridade esperava propostas com economia entre 10% e 20%. Fez uma curva em S, com a parte inclinada nessa faixa, para separar bem as empresas. Quem oferecesse 35% levava a nota máxima; acima de 40%, a proposta seria tratada como baixa demais e zerada. A tabela foi publicada, como a lei recomenda.

As quatro empresas leram a tabela e foram para o topo dela. Todas ofereceram perto de 35% [@holliday2021, p. 62]. Entre a primeira e a segunda havia quase £300 milhões, que viraram menos de 1,5 ponto [@holliday2021, p. 70]. O custo, que valia 64% da nota [@holliday2021, p. 60], quase não separou ninguém. A decisão passou para os outros 36%, onde estavam os 700 itens e os erros.

```svg alt="Curva em S. A nota sobe depressa entre 10% e 20% de economia, fica plana perto de 35% e cai a zero depois de 40%. As quatro ofertas estão juntas no trecho plano" legenda="Desenho aproximado, feito pela descrição do relatório. No trecho inclinado, um pouco de economia vale muitos pontos. No plano, quase £300 milhões valem menos de 1,5 ponto."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><rect x="120" y="60" width="74" height="190" fill="#6aaeff" fill-opacity=".16"/><path d="M46 44V250H388" fill="none" stroke="#64748b" stroke-width="2"/><path d="M46 248 L53 248 L61 247 L68 246 L76 244 L83 242 L90 240 L98 236 L105 232 L113 226 L120 219 L127 210 L135 199 L142 187 L150 174 L157 160 L164 146 L172 133 L179 121 L187 110 L194 101 L201 94 L209 88 L216 84 L224 80 L231 78 L238 76 L246 74 L253 73 L261 72 L268 72 L275 71 L283 71 L290 71 L298 70 L305 70 L312 70 L320 70 L327 70 L335 70 L342 70 V250" fill="none" stroke="#facc15" stroke-width="3.5" stroke-linejoin="round"/><circle cx="287" cy="70" r="6" fill="#fb8b8b" stroke="#0f1419" stroke-width="1.5"/><circle cx="297" cy="70" r="6" fill="#fb8b8b" stroke="#0f1419" stroke-width="1.5"/><circle cx="306" cy="70" r="6" fill="#fb8b8b" stroke="#0f1419" stroke-width="1.5"/><circle cx="316" cy="70" r="6" fill="#fb8b8b" stroke="#0f1419" stroke-width="1.5"/><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="5s" repeatCount="indefinite" path="M46 248 L53 248 L61 247 L68 246 L76 244 L83 242 L90 240 L98 236 L105 232 L113 226 L120 219 L127 210 L135 199 L142 187 L150 174 L157 160 L164 146 L172 133 L179 121 L187 110 L194 101 L201 94 L209 88 L216 84 L224 80 L231 78 L238 76 L246 74 L253 73 L261 72 L268 72 L275 71 L283 71 L290 71 L298 70 L305 70 L312 70 L320 70 L327 70 L335 70 L342 70"/></circle><text x="48" y="30" font-size="15" fill="#a9b7c6" text-anchor="start">nota do custo</text><text x="217" y="306" font-size="15" fill="#a9b7c6" text-anchor="middle">economia oferecida</text><text x="157" y="272" font-size="15" fill="#6aaeff" text-anchor="middle">10 a 20%</text><text x="305" y="272" font-size="15" fill="#fb8b8b" text-anchor="middle">35%</text><text x="202" y="200" font-size="15" fill="#6aaeff" text-anchor="start">onde a autoridade</text><text x="202" y="220" font-size="15" fill="#6aaeff" text-anchor="start">esperava as ofertas</text><text x="301.3" y="98" font-size="15" fill="#fb8b8b" text-anchor="middle">onde elas</text><text x="301.3" y="117" font-size="15" fill="#fb8b8b" text-anchor="middle">vieram</text><text x="392" y="34" font-size="15" fill="#facc15" text-anchor="end">acima de 40%: zero</text></svg>
```

Três coisas são verdade ao mesmo tempo. Publicar a fórmula era correto: esconder abriria a porta para escolher a régua depois, problema discutido em [aula:ponderar]. A curva era defensável para as propostas que a autoridade **imaginava**. E ninguém fez a pergunta que uma empresa faz em cinco minutos: "qual é a proposta que tira nota máxima aqui?".

::: definicao Teste da empresa esperta
Antes de publicar, uma pessoa que não escreveu a fórmula recebe a tarefa de obter a nota máxima gastando o mínimo. Se a proposta que ela inventar for ruim para você, a fórmula está errada.
:::

A escolha da fórmula importa mesmo sem curva em S. Przemyslaw Stilger e colegas reuniram 38 fórmulas em uso e aplicaram 27 delas a 382 licitações holandesas reais. O primeiro lugar coincidiu entre 62% e 100% das vezes, conforme o par de fórmulas comparado [@stilger2017, p. 95]. A mesma proposta, com a mesma nota de qualidade e o mesmo preço, ganha ou perde pela conta de divisão.

## O defeito oposto: um pedido que quase ninguém consegue responder
O portal de planos de saúde do governo dos Estados Unidos abriu em outubro de 2013 com falhas graves. A inspetoria do departamento de saúde examinou os 60 contratos feitos com 33 empresas e estudou seis a fundo. Além da falta de uma estratégia geral de compra, encontrou decisões de contratação que podem ter **limitado o número de propostas aceitáveis** para boa parte do trabalho principal, e contratos em que o risco de aumento de custo ficava só com o governo [@oig2015].

Repare na palavra "podem". O relatório não afirma que mais propostas teriam evitado a falha. O que ele mostra é que as escolhas de quem compra moldam o mercado que aparece. Um pedido com quarenta exigências, prazo de dez dias e certificado que duas empresas têm vai receber duas propostas. Depois, alguém escreverá na ata que "o mercado é concentrado".

O teste é direto. Antes de publicar, liste cinco empresas que você gostaria de ver competindo. Passe o pedido por cada uma e anote onde ela pararia. Se três param no mesmo lugar, decida se aquele item vale o preço.

## Quem avalia também tem interesses
A teoria trata quem compra como uma pessoa só. Na prática, a organização paga, e outra pessoa escolhe. Os interesses dela são legítimos e diferentes: aprender uma tecnologia que melhora o currículo, evitar a empresa que deu trabalho no passado, não ser culpada se algo der errado. O último é o mais forte e explica muita compra da marca conhecida.

| Situação | O que pode acontecer | Proteção proporcional |
|---|---|---|
| Quem escreve o pedido já trabalhou na empresa | A exigência sai com o formato dela | Declarar por escrito; outra pessoa revisa os mínimos |
| Almoço, viagem ou brinde durante a disputa | Boa vontade sem que ninguém perceba | Tudo suspenso até a assinatura, para todas |
| Consultoria ajuda a escrever e depois concorre | Informação que as outras não têm | Escolher um dos dois papéis no começo |
| A chefia já disse de quem gosta | As notas se aproximam da preferência | Entregar as notas antes da reunião com a chefia |

O guia britânico põe os formulários de conflito de interesse no cronograma, com tempo para as pessoas devolverem [@bideval2021, p. 5]. Parece burocracia até o dia em que a empresa derrotada pergunta. A declaração protege, antes de tudo, quem avaliou direito.

## Quem já está dentro responde melhor, e não só por mérito
A empresa atual conhece os nomes das pessoas, os defeitos do sistema antigo e o que a comissão gosta de ouvir. Isso aparece nas notas. Gian Luigi Albano e colegas analisaram propostas de serviços de TI para o Ministério da Economia da Itália. Cada contrato anterior ganho acrescentava cerca de 6% à nota técnica da empresa [@albano2008, p. 691].

Uma parte dessa vantagem é legítima: quem aprendeu serve melhor. Outra parte é informação que as concorrentes não receberam. O pedido separa as duas quando **entrega a todas** o que a atual já sabe: volume de chamados, integrações, defeitos conhecidos, calendário de picos. Se você sente resistência em escrever esse anexo, encontrou o tamanho da vantagem.

O extremo oposto também tem estudo. Na plataforma holandesa que Ulad Radkevitch analisou na sua tese, quem comprava serviços pequenos de programação trocava a disputa pela negociação direta conforme repetia um fornecedor [@radkevitch2008, p. 42]. É razoável enquanto a pessoa puder voltar à disputa. O papel dela, para a empresa atual, é de lembrete.

O mesmo trabalho traz um número útil para quem escreve o pedido. Anexar um arquivo com a descrição aumentava em 10,5% a chance de o projeto ser contratado. O comprimento do texto, sozinho, não teve efeito significativo [@radkevitch2008, p. 66]. A leitura é desta aula: ajuda mais acrescentar informação que se possa usar do que acrescentar páginas.

## A pergunta sobre a empresa pequena tem uma resposta inesperada
A crítica comum diz que critérios de qualidade e formulários longos afastam empresas pequenas. Um mestrado da Universidade de Twente testou a ideia com 4.957 licitações holandesas de 2021 a 2023 e encontrou o sinal contrário. Quanto maior o peso do que não é preço, maior a chance de a vencedora ser pequena ou média [@vandermost2025, p. 35-36].

Antes de comemorar, leia o que foi medido. O dado diz quem **ganhou**, e não quem desistiu de participar. O modelo explica muito pouco da variação, menos de 1%. E correlação não mostra que mudar o peso mudaria o vencedor. O que o estudo faz bem é tirar a certeza da frase "qualidade favorece os grandes". Se o preço for o único critério, vence quem tem escala, e essa também é uma barreira.

O que afasta empresa pequena, pela conta da parte anterior, é o **custo de responder** multiplicado pela chance de perder. Então as medidas que ajudam são de processo: triagem curta antes do pedido completo, provas pedidas só às finalistas, prazo decente e um modelo de planilha pronto.

## Quando as concorrentes combinam, o processo perfeito escolhe o acordo
Tudo o que foi dito supõe que as empresas disputam. Se elas combinam quem ganha, a melhor régua do mundo mede uma encenação. Rodrigo Vilela de Souza, em mestrado na Universidade de Brasília, treinou modelos para apontar conluio em pregões do portal federal de compras. Os melhores passaram de 87% de acerto geral [@souza2023, p. 7].

Um acerto geral alto não serve de prova contra ninguém, porque a maioria dos lances é honesta e um modelo distraído também acerta muito. O valor está em indicar onde olhar. Para uma compra comum, há sinais que cabem em uma folha: propostas com o mesmo erro de digitação, preços que diferem por uma porcentagem redonda, uma empresa que sempre desiste, a perdedora que aparece como subcontratada da vencedora. Um sinal pede uma pergunta. Dois pedem a área jurídica. Acusar não é tarefa da comissão.

## Uma regra contra preço alto pode congelar o preço baixo
A Lei 14.133 manda estimar o valor de bens e serviços comuns com base em parâmetros, entre eles a mediana de compras públicas anteriores. A intenção é evitar sobrepreço. Signor e colegas perguntaram o que acontece se esse for o **único** parâmetro, repetido por anos. Cada nova compra precisa ficar abaixo da mediana, entra na base e puxa a mediana para baixo. Na simulação deles, em menos de 100 rodadas o preço encosta no mínimo viável e para ali [@signor2022].

O exemplo usado no artigo é a contratação de pessoas para servir café. O mínimo viável, nesse caso, é o piso salarial da categoria. Uma regra de planilha decide o salário de quem não está na sala. Os autores apontam a saída dentro da própria lei: usar também preços de mercado, colhidos fora das compras públicas.

O artigo é uma simulação com hipóteses fixas, publicado logo depois da lei, e não uma medição do que ocorreu desde então. O mecanismo, porém, vale para qualquer empresa que estabeleça como teto "o que pagamos da última vez, menos 5%".

## Uma máquina pode ler as propostas, desde que se saiba onde ela decide
Modelos de linguagem já leem propostas e sugerem notas. Ali Alsayegh e Salisu Uba partem de duas limitações: os modelos são avaliadores inconstantes, e a revisão humana também falha. A proposta deles é gastar a atenção das pessoas onde a nota pode mudar o resultado: itens perto do limite de eliminação, placares apertados, provas fracas.

Em uma simulação com erros injetados, revisar 37,5% das notas por esse critério recuperou a vencedora certa em 59,9% dos casos em que ela havia sido trocada. Revisar a mesma quantidade ao acaso recuperou 43,5%. As autorias são claras sobre o limite: são resultados simulados, e não uma medida de como modelos ou pessoas se saem no trabalho real [@alsayegh2026].

O número que mais importa é o que sobra. Mesmo com a revisão bem dirigida, 4 em cada 10 trocas passaram. Se usar uma ferramenta dessas, exija três coisas: o trecho da proposta que sustenta cada nota, a mesma versão do modelo para todas as empresas e uma pessoa que responda pela escolha. E diga às empresas, no pedido, que haverá leitura automática.

::: limite Quando não fazer um pedido de proposta
**A compra é barata e reversível.** Teste direto custa menos.

**A escolha já foi feita.** Pedir proposta a três empresas para justificar uma é cobrar trabalho de duas por uma encenação. Contrate direto e escreva o motivo.

**Você ainda não sabe descrever o problema.** Compre primeiro uma investigação curta, paga, e avise se quem a fizer poderá concorrer depois.

**Só uma empresa consegue.** Negocie, e gaste a energia em verificar e em planejar a saída.
:::

# agora
## Exercícios, da pergunta única ao caso de banca

::: exercicio 1. Troque a pergunta que aceita qualquer resposta
Reescreva três itens de um pedido para que a resposta traga prova: (a) "A empresa possui equipe qualificada?"; (b) "O sistema é escalável?"; (c) "Descreva sua metodologia de implantação."
:::

::: solucao
(a) "Diga o nome e a função das duas pessoas que atenderão a escola nos primeiros seis meses e envie, de cada uma, um projeto parecido, com um contato que possa ser chamado." A resposta agora pode ser conferida e vira cláusula.

(b) "Mostre o tempo de abertura da tela de notas com 50 e com 500 professoras ao mesmo tempo, e diga como mediu." Se o número real de uso não passa de 60, corte o item: ele não decide nada.

(c) "Envie o cronograma da última implantação de tamanho parecido, com a data prevista e a data real de cada etapa." A diferença entre as duas colunas diz mais do que dez páginas de método.
:::

::: exercicio 2. O desconto que assusta
Cinco empresas oferecem, em milhares de reais: 300, 310, 295, 305 e 220. O custo estimado por quem compra é 290. (a) A proposta de 220 passa pelo critério britânico dos 10%? (b) Escreva a mensagem para a empresa. (c) Que resposta faria você aceitar e que resposta faria recusar?
:::

::: solucao
(a) A média é 286. Dez por cento abaixo dela dá 257,4; do custo estimado, 261. A proposta fica abaixo dos dois e pede exame.

(b) "O preço de vocês está 23% abaixo da média das propostas. Antes de seguir, precisamos entender como ele se forma. Enviem até dia 20 as horas por etapa, o que ficou fora do preço e o que muda se o volume dobrar." Sem insinuação. A mesma mensagem iria para qualquer empresa na mesma faixa.

(c) Aceitar: a empresa já tem a integração pronta com o sistema da secretaria e mostra onde a usa; as horas batem com a descrição. Recusar: "erramos a migração, mas mantemos o preço". É uma promessa de prejuízo com data marcada, e quem vai viver com ele é a secretaria.
:::

::: exercicio 3. Quantas pessoas lendo?
No modelo da aula, a diferença verdadeira é 0,6 e o desvio de cada pessoa é 1,5. (a) Mostre que, com $\rho = 0{,}5$, nenhum número de pessoas passa de 65,5% de acerto. (b) A equipe pode escolher entre dobrar de 4 para 8 pessoas ou esconder preço e marca, o que reduziria $\rho$ de 0,5 para 0,2 com as mesmas 4. O que rende mais?
:::

::: solucao
(a) A diferença entre as duas médias tem variância $2\sigma^2\left(\rho + \frac{1-\rho}{k}\right)$. Quando $k$ cresce sem limite, sobra $2\sigma^2\rho = 2 \cdot 2{,}25 \cdot 0{,}5 = 2{,}25$, com desvio 1,5. A chance é $\Phi(0{,}6/1{,}5) = \Phi(0{,}4) \approx 65{,}5\%$. Para $k$ finito, o desvio é maior e a chance, menor.

(b) Com 4 pessoas e $\rho = 0{,}5$: $\rho + (1-\rho)/k = 0{,}625$. Com 8: $0{,}5625$. Com 4 pessoas e $\rho = 0{,}2$: $0{,}4$. As chances são $\Phi(0{,}358) \approx 64{,}0\%$, $\Phi(0{,}377) \approx 64{,}7\%$ e $\Phi(0{,}447) \approx 67{,}3\%$. Esconder o preço rende quase cinco vezes mais que dobrar a equipe e não custa hora nenhuma.

Repare também como todos os números são modestos. Com propostas tão próximas, a nota não resolve, e um teste curto entre as duas vale mais que uma terceira rodada de leitura.
:::

::: exercicio 4. O convite certo
Com a fórmula do saldo, $D\,\frac{n}{n+1} - cn$: (a) deduza a regra exata para saber se vale chamar mais uma empresa quando já há $n$; (b) aplique-a para $D = 300$ e $c = 12$; (c) o que muda se quem compra também se importar com o gasto das empresas, 20 cada?
:::

::: solucao
(a) O ganho de passar de $n$ para $n+1$ é $D\left(\frac{n+1}{n+2} - \frac{n}{n+1}\right) = \frac{D}{(n+1)(n+2)}$. Vale chamar enquanto isso for maior que $c$.

(b) De 3 para 4: $300/20 = 15 > 12$, vale. De 4 para 5: $300/30 = 10 < 12$, não vale. Quatro.

(c) O custo por proposta passa a 32. De 1 para 2: $300/6 = 50 > 32$. De 2 para 3: $300/12 = 25 < 32$. Duas. Do ponto de vista do conjunto, o convite largo gasta trabalho alheio. Uma triagem barata antes do pedido completo permite conhecer dez e pedir proposta a três.
:::

## Caso de qualificação: o portal da Cooperativa Maré
A Cooperativa Maré é fictícia, e os números são inventados. São 3.200 famílias pescadoras, e a cooperativa quer um portal para registrar entregas e pagamentos por quatro anos. O preço vale 40 e a qualidade, 60. A nota de preço é $10 \times$ (menor preço $\div$ preço da proposta).

| | Preço (R\$ mil) | Qualidade (0 a 10) | Funciona com sinal fraco | O que se sabe |
|---|---|---|---|---|
| Garoa | 410 | 7,5 | Mostrou em vídeo | Empresa atual; conhece os dados |
| Ilhota | 520 | 8,5 | Testou no cais, com dois pescadores | Cinco pessoas; dois clientes |
| Norte Digital | 260 | 6,5 | "Previsto para o segundo semestre" | Grande; ganhou três disputas parecidas |

Os fatos conflitam:

1. As três pessoas que deram nota de qualidade viram os preços na primeira reunião.
2. O pedido diz que funcionar com sinal fraco é "importante". Não diz se elimina.
3. O custo estimado pela cooperativa, feito antes, era de R\$ 450 mil.
4. A Ilhota perguntou por que o pedido exigia servidor próprio. A resposta foi enviada só a ela.
5. A diretoria quer anunciar o resultado na assembleia, em doze dias.

::: exercicio 5. Recomende e defenda
Em até uma página: calcule as notas, diga o que está comprometido no processo, o que ainda dá para salvar nos doze dias e o que você recomenda à diretoria.
:::

::: solucao Solução comentada
**As contas.** Notas de preço: Norte Digital 10; Garoa $10 \times 260/410 = 6{,}34$; Ilhota 5. Totais: Garoa $0{,}4 \cdot 6{,}34 + 0{,}6 \cdot 7{,}5 = 7{,}04$; Ilhota 7,10; Norte Digital 7,90. Vence a mais barata, que não funciona onde os pescadores trabalham.

**Tire a Norte Digital e o placar muda sozinho.** Sem ela, o menor preço passa a 410. A Garoa sobe para 10 em preço e fica com 8,50. A Ilhota vai a 7,88 em preço e termina com 8,25. Com a Norte na mesa, a Ilhota estava à frente da Garoa. É o defeito da régua relativa, explicado em [aula:ponderar], e aqui ele inverte a ordem entre as duas que restam.

**O que está comprometido.** As notas de qualidade foram dadas com o preço à vista, e o efeito esperado favorece a mais barata. Uma empresa recebeu uma informação que as outras não têm. O preço da Norte está 42% abaixo do estimado e não foi questionado. E o ponto central do serviço, o sinal fraco, ficou sem regra.

**O que dá para salvar.** Dia 1: enviar às três a resposta sobre o servidor e a pergunta à Norte sobre o preço. Dia 2: a diretoria decide, por escrito e antes de qualquer conta nova, se funcionar com sinal fraco elimina. Dias 3 a 8: as empresas que passarem fazem o mesmo teste no cais, com o mesmo roteiro e os mesmos pescadores. Dias 9 e 10: duas pessoas que não viram os preços dão novas notas de qualidade. Dia 11: fecha a conta com régua fixa, por exemplo 0 em R\$ 650 mil e 10 em R\$ 250 mil.

**Recomendação.** Na assembleia, anunciar o processo e a data, e não o vencedor, se o teste ainda não tiver acabado. Se a Garoa passar no cais, ela e a Ilhota disputam de verdade. A Garoa conhece os dados, e essa vantagem deve ser reduzida entregando o mesmo material à Ilhota. A Ilhota tem cinco pessoas, e a solidez dela é assunto da verificação seguinte.

**Outra resposta defensável.** Refazer o pedido inteiro, porque a falha da informação desigual atinge a confiança das empresas. Custa cerca de dois meses. É a melhor saída se a cooperativa recebe dinheiro público ou se alguma empresa já reclamou por escrito.

**Resposta fraca.** "Norte Digital, porque teve a maior nota." Ou "Ilhota, porque é a única que testou no cais", sem dar às outras a mesma chance.

**Critérios de correção (10 pontos).** Contas certas, incluindo o efeito de retirar uma proposta (2). Reconhece que o sinal fraco precisa de decisão antes da nova conta (2). Trata o preço baixo com pergunta, e não com acusação (1,5). Corrige a informação desigual (1,5). Desenha o teste igual para todas (1,5). Diz o que falar na assembleia (1). Apresenta condição que mudaria a recomendação (0,5).
:::

## Um projeto de pesquisa que cabe em seis meses
**Pergunta.** Em propostas reais de software, quanto da diferença de nota vem da proposta e quanto vem de quem lê?

**Método.** Peça a três organizações as propostas de um pedido já encerrado, sem nomes e sem preços. Doze pessoas com experiência em avaliação leem todas, com a mesma régua. Metade vê o preço na capa, por sorteio. Registre a hipótese e a análise antes da coleta.

**Medida.** Divida a variação das notas em três partes: proposta, pessoa e encontro das duas. O coeficiente de correlação intraclasse resume a primeira. Compare os grupos com e sem preço.

**Dado.** Poucas propostas por pedido é o limite principal. Trate cada pedido como um experimento pequeno e junte os resultados no fim, sem somar notas de réguas diferentes.

**Ameaças à validade.** Quem lê sabe que não haverá contrato e pode se esforçar menos. Tirar a marca pode ser impossível. E organizações que aceitam mostrar propostas antigas são, talvez, as que avaliam melhor.

**Cuidados.** Autorização das empresas autoras, termo de sigilo e aprovação ética quando exigida. Nenhum resultado sobre uma pessoa volta para a chefia dela.

# lembrar
## O que está em disputa
**Regra rígida ou bom senso de quem compra?** Mais regra dificulta o favor e também impede o acerto. O estudo italiano mostrou que dar liberdade a quem convida não piorou as obras e aumentou a repetição de vencedores [@coviello2016, p. 4]. O americano, que divulgar tudo barateia e piora a execução do que é complexo, e os autores calculam que ajustar a exigência ao tipo de compra pouparia cerca de 2% [@carril2022, p. 4]. A resposta honesta depende de quanto se confia em quem compra e de quão fácil é descrever o que se quer. Em organizações onde ninguém confere depois, a liberdade é cara.

**Transparência total ajuda ou ensina a jogar?** O caso das usinas mostra empresas otimizando a fórmula publicada. Os dados italianos de TI trazem o outro lado: quando a nota de preço não dependia das ofertas alheias e podia ser calculada de antemão, a relação entre preço e qualidade das propostas melhorava de 26% a 33% [@albano2008, p. 667]. Previsível é bom. O defeito britânico foi ser previsível **em torno de uma hipótese não testada**.

**A melhor proposta existe antes do pedido?** Quem trata a compra como medida responde que sim, e procura a régua certa. Howcroft e Light respondem que a escolha é formada pelos grupos envolvidos enquanto acontece [@howcroft2010]. As duas leituras servem em momentos diferentes. A primeira desenha a folha de notas. A segunda lembra de perguntar quem não foi chamado para desenhá-la.

## A fronteira de agora: propostas escritas e lidas por máquinas
Se escrever ficou grátis e ler também está ficando, o pedido de proposta perde a fricção que o fazia funcionar. Empresas podem responder a cem pedidos por semana, e quem compra pode receber cem respostas impecáveis. A evidência disponível é de mercados vizinhos: o de trabalhos pequenos de programação, em que o texto deixou de prever o resultado [@galdin2025, p. 3], e a simulação de revisão assistida, que ainda deixa passar 4 em cada 10 trocas [@alsayegh2026].

A aposta desta aula é que o peso migrará do texto para o que continua custando a quem não tem: funcionar diante de você, com os seus dados. É uma previsão, e pode estar errada. Um sinal contrário seria um estudo mostrando que, em compras entre empresas, a qualidade do texto ainda prevê a entrega.

## Problemas em aberto e como atacar cada um
| Pergunta | Como investigar | Ameaça principal |
|---|---|---|
| Quanto as notas de propostas de tecnologia concordam entre avaliadores? | O projeto da parte anterior | Poucas propostas por pedido |
| A demonstração com roteiro prevê o uso um ano depois melhor que a livre? | Sortear o formato entre pedidos e medir uso e chamados depois | Só a vencedora é observada |
| Quanto custa, no Brasil, responder a um pedido? | Pesquisa com empresas, por porte, com horas registradas durante a resposta | Memória e interesse em exagerar |
| A regra da mediana reduziu preços até o mínimo desde 2021? | Séries do portal federal, comparando itens com e sem outra fonte de preço | Inflação e mudança do que é comprado |
| A revisão dirigida funciona com erros reais de um modelo? | Repetir o teste de Alsayegh e Uba com propostas já julgadas | O julgamento antigo também tem erro |

As quatro primeiras perguntas foram formuladas nesta aula. Não encontramos, nesta busca, estudos que as respondam, o que não prova que eles não existam.

## O que mudaria esta aula
- Uma medida de campo mostrando que avaliadores de propostas concordam bastante enfraqueceria a insistência em notas separadas.
- Se um experimento com compras reais não repetisse o efeito do preço visto na capa, os dois envelopes virariam zelo opcional. Eles custam tão pouco que ainda valeriam o hábito.
- Um estudo que contasse também as empresas que **desistiram** poderia inverter a leitura sobre as pequenas.

## Perguntas para a segunda-feira
1. Que informação eu quero que cada pergunta deste pedido traga? Alguma aceita só "sim"?
2. Se a melhor proposta falhar neste mínimo, vamos mesmo recusá-la?
3. Qual é a proposta que tira nota máxima aqui gastando o mínimo? Eu a contrataria?
4. Quem dá a nota de qualidade já viu o preço?
5. O que a empresa atual sabe e as outras não?
6. Quantas propostas conseguimos ler com atenção, e quantas estamos pedindo?
7. O que está escrito sobre um preço baixo demais, antes que ele apareça?
8. Eu consigo escrever a carta da perdedora com as notas que temos hoje?
