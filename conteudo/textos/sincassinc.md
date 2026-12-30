# ideia
## A diferença entre chamar e avisar é um número: quanto atraso você tolera
A primeira passada separou os passos com um sim ou não: "a pessoa consegue seguir sem esta resposta?". A pergunta é boa para começar e esconde uma quantidade. O e-mail do ingresso pode chegar um minuto depois. Pode chegar uma hora depois? E na noite do espetáculo, com a pessoa na porta?

Quase nenhum passo está solto para sempre. O que muda entre eles é o prazo.

::: definicao Dependência no tempo e tolerância, nesta aula
A operação $A$, iniciada no instante $t$, **depende de $B$ no tempo com tolerância $D$** quando só termina bem se $B$ fizer a sua parte em algum momento entre $t$ e $t + D$.

- $D$ perto de zero: $A$ é uma **chamada**. Os dois precisam estar de pé juntos.
- $D$ finito: $A$ é um **aviso com prazo**. Os dois podem se desencontrar, até certo ponto.
- $D$ sem limite: $A$ não depende de $B$. Se $B$ nunca agir, ninguém tem do que reclamar.
:::

A definição é da aula. Ela serve para duas coisas. Primeiro, tira a discussão do gosto: "aqui eu usaria evento" vira "quanto atraso este passo aguenta, e quem disse?". Segundo, mostra que o terceiro caso é raro. Um aviso que ninguém sentiria falta de receber é um aviso que talvez não precise existir.

```svg alt="Régua de tolerância: reservar o lugar tolera um segundo e é chamada; o ingresso por e-mail tolera minutos e os pontos toleram dias, e os dois são avisos com prazo" legenda="Da esquerda para a direita, cresce o atraso que cada passo aguenta. A escala é ilustrativa. Nenhum dos três chega ao lado direito, onde o atraso não teria limite."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">quanto atraso o passo tolera</text><path d="M22 130H378" stroke="#a9b7c6" stroke-width="4"/><path d="M388 130L376 123V137z" fill="#a9b7c6"/><circle cx="48" cy="130" r="10" fill="#6aaeff"/><path d="M48 118V94" stroke="#6aaeff" stroke-width="2"/><text x="48" y="84" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">reservar</text><text x="48" y="164" font-size="15" text-anchor="middle" fill="#e6edf3">1 s</text><circle cx="170" cy="130" r="10" fill="#facc15"/><path d="M170 118V94" stroke="#facc15" stroke-width="2"/><text x="170" y="84" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">ingresso</text><text x="170" y="164" font-size="15" text-anchor="middle" fill="#e6edf3">1 hora</text><circle cx="280" cy="130" r="10" fill="#34d399"/><path d="M280 118V94" stroke="#34d399" stroke-width="2"/><text x="280" y="84" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">pontos</text><text x="280" y="164" font-size="15" text-anchor="middle" fill="#e6edf3">3 dias</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M22 130H376"/></circle><rect x="14" y="186" width="82" height="34" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="55" y="208" font-size="15" text-anchor="middle" fill="#6aaeff">chamada</text><rect x="106" y="186" width="214" height="34" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="213" y="208" font-size="15" text-anchor="middle" fill="#facc15">aviso com prazo</text><text x="358" y="202" font-size="15" text-anchor="middle" fill="#a9b7c6">sem</text><text x="358" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">limite</text></svg>
```

## "Desacoplado" responde a três perguntas, e só uma é sobre o tempo
Patrick Eugster, Pascal Felber, Rachid Guerraoui e Anne-Marie Kermarrec organizaram essa conversa em 2003. Para eles, o que une as muitas variantes de publicar e assinar é separar as partes em três dimensões: **tempo**, **espaço** e **sincronização** [@eugster2003]. Em palavras de teatro:

1. **Tempo.** O site e o serviço de pontos precisam estar no ar no mesmo momento?
2. **Espaço.** O site precisa saber quem vai receber o aviso, e onde essa parte mora?
3. **Sincronização.** O programa do site fica parado enquanto espera?

Lachlan Aldred e colegas voltaram ao tema em 2009, com uma queixa que continua atual: termos como "síncrono", "assíncrono" e "bloqueante" são usados com sentidos variados, e faltava um quadro formal que evitasse a confusão ao falar de requisitos de arquitetura [@aldred2009]. Eles também chegam a três dimensões e as definem formalmente.

As três se combinam. Um programa pode disparar uma chamada, fazer outra coisa e buscar a resposta depois: está solto em sincronização e **preso no tempo**, porque o outro lado precisava estar de pé. A aula [aula:assincc4] mostra como esse duplo sentido de "assíncrono" estraga um desenho. Aqui interessa a decisão: quem escolhe "assíncrono" para sobreviver à queda do vizinho precisa conferir se comprou a dimensão certa. `async` na linguagem de programação libera o processador. Não libera a compra.

Gregor Hohpe, coautor do livro de padrões de integração, põe outro limite no entusiasmo. Ele compara chamada remota, mensagem ponto a ponto e publicação com assinatura, e conclui que o nível de acoplamento das soluções com mensagem é igual na maior parte das dimensões. O **tempo** é uma das que mudam: na chamada, a lentidão e a queda de quem responde passam para quem pediu; no envio de mão única, não [@hohpe2024a]. O formato do dado continua amarrando os dois lados. A fila não resolve um campo que mudou de nome.

No livro, ele e Bobby Woolf já mediam acoplamento pelas **suposições** que um lado faz sobre o outro. Quanto mais suposições, mais eficiente é a conversa, e menos ela aguenta interrupção ou mudança [@hohpewoolf2003, p. 10]. Repare que essa régua dá um ganho a quem acopla. O mesmo livro diz considerar mensagens, em geral, a melhor forma de integrar aplicações, e lembra que é um livro sobre mensagens [@hohpewoolf2003, p. 55]. Leia o conselho com essa ressalva, que é dos próprios autores.

## Frouxo não quer dizer solto
A expressão "sistema de acoplamento frouxo" circulava nos estudos de organizações antes de virar conselho de software. James Orton e Karl Weick reviram essa literatura em 1990 e apontaram um vício: autores escorregam de uma leitura de duas faces para uma leitura de uma face só, e o conceito perde a força de explicar [@orton1990].

O vício se repete nos nossos quadros brancos. "Baixo acoplamento" vira sinônimo de "um não sabe do outro", e some a outra metade: as partes continuam **respondendo** uma à outra. O serviço de pontos que ignora vendas por três semanas está muito desacoplado do teatro. Também está quebrado. Esta leitura é da aula, inspirada na crítica dos dois autores: uma fronteira boa tem as duas metades escritas, o que cada lado pode fazer sozinho e em quanto tempo precisa reagir.

## A discussão tem mais de quarenta anos, e já foi declarada encerrada
Em 1979, Hugh Lauer e Roger Needham separaram os sistemas operacionais em dois grupos: os orientados a mensagens, com poucos processos que trocam recados, e os orientados a procedimentos, com muitos processos pequenos e dados compartilhados. Mostraram que os dois são **duais**: cada construção de um tem correspondente direta no outro. A conclusão era que nenhum é preferível por si, e que a escolha depende da máquina sobre a qual se constrói, e não da aplicação que se quer atender [@lauer1979].

O encerramento não durou. Rob von Behren, Jeremy Condit e Eric Brewer reabriram o assunto em 2003, defendendo que o estilo de chamadas chega ao mesmo desempenho do estilo de eventos em servidores muito concorridos, e que as vantagens atribuídas a eventos vinham de implementações ruins do outro lado [@vonbehren2003, p. 19 e 20]. Um ano antes, Atul Adya e colegas tinham mostrado que o debate juntava duas escolhas independentes. Uma é como as tarefas dividem o processador. A outra é quem guarda o ponto em que a tarefa parou [@adya2002, p. 2 e 3].

A segunda escolha é a que dói. Quando uma função passa a esperar por algo de modo manual, ela precisa ser partida em duas, antes e depois da espera. A função que a chamava também, e a que chamava essa. Os autores deram ao efeito um nome que lembra tecido se rasgando [@adya2002, p. 5 e 6]. Uma compra que vira três avisos sofre o mesmo rasgo, em escala de empresa: a história que estava em uma página agora está em três serviços, e ninguém guarda o "onde eu estava".

Se os dois estilos são duais, por que esta aula existe? Porque a dualidade foi demonstrada **dentro de uma máquina**, onde as duas partes ligam e desligam juntas. Entre serviços, uma parte pode morrer e a outra seguir viva. Aí os estilos deixam de ser espelho um do outro: um transforma a queda do vizinho em erro agora, o outro a transforma em atraso depois. Essa separação é inferência da aula, e as duas próximas partes a põem em números.

## A terceira forma nasceu para juntar as duas
Barbara Liskov e Liuba Shrira propuseram em 1988 um tipo de dado chamado **promessa**. Quem pede continua trabalhando e recebe na hora um objeto que será trocado pelo resultado mais tarde. O detalhe que costuma ser esquecido é o que vem dentro: o objeto entrega o resultado **ou a exceção** que o pedido levantou [@liskov1988, p. 260 e 262]. As autoras notam que as linguagens que conheciam não levavam a exceção de volta a quem precisava saber [@liskov1988, p. 264].

Guarde essa ideia. O recibo com endereço do desafio desta aula, o código 202, é a promessa de Liskov e Shrira entre empresas. E o defeito mais comum desse recibo é o mesmo que elas quiseram evitar: ele avisa quando fica pronto e se cala quando falha.

## O Código Civil já tinha separado presentes e ausentes
A distinção é mais velha que o computador, e o direito precisou resolvê-la. O que vale uma proposta quando quem recebe não está na sua frente?

O Código Civil brasileiro responde com três prazos. Feita **sem prazo a pessoa presente**, a proposta deixa de obrigar se não for aceita imediatamente. Quem contrata por telefone conta como presente. Feita **sem prazo a pessoa ausente**, ela obriga até passar tempo suficiente para a resposta chegar. Feita **com prazo**, obriga até o fim dele [@codigocivil2002, art. 428].

Repare no critério. O telefone põe duas pessoas distantes na categoria dos presentes, e a carta não. O que define presença não é a distância: é a possibilidade de responder **agora**. São os três casos da nossa definição, com $D$ perto de zero, $D$ "razoável" e $D$ combinado.

A lei também precisou dizer quando o negócio está fechado, se um já aceitou e o outro ainda não sabe. Entre ausentes, a regra geral é que o contrato se completa quando a aceitação é **enviada**, com exceções. Uma delas é o caso de quem propôs ter se comprometido a esperar a resposta [@codigocivil2002, art. 434]. Quem desenha eventos toma a mesma decisão, quase sempre sem perceber: a venda existe quando o aviso sai, quando ele chega ou quando alguém o trata? Escolha uma e escreva. As compras pela internet têm regras próprias, e enquadrar o seu caso é trabalho para uma pessoa advogada. O empréstimo aqui é da pergunta.

## Vizinhas que dividem o assunto
**[aula:fila]** ensina a tirar trabalho lento da resposta. **[aula:eventos]** separa os tipos de evento. **[aula:polling]** compara formas de saber que algo mudou. **[aula:outbox]** cuida de gravar o fato e o aviso juntos, e **[aula:duplaescrita]** prova por que isso é necessário.

Do lado das falhas, **[aula:falhaparcial]** trata da resposta que nunca chegou, **[aula:timeout]** do prazo, **[aula:retry]** da nova tentativa e **[aula:idem]** do pedido repetido. **[aula:sagatempo]** decide quem comanda uma sequência inteira.

Esta aula fica com a escolha que vem antes de todas: neste passo, com esta tolerância e estas pessoas esperando, chamar ou avisar?

# imagine
## O sino não guarda o som
A padaria acerta no essencial. No balcão, duas pessoas gastam o mesmo minuto. No sino, cada uma gasta o seu.

**Onde engana.** Quem chega depois do sino não o ouve. O som passa e não fica. Um aviso por fila é diferente: ele espera quem estava fora. O retrato mais fiel é o sino **mais** um quadro de giz com "saiu pão às 16h10". O sino chama quem está perto; o quadro serve a quem estava no banho. Sistemas que têm sino sem quadro perdem avisos quando o leitor cai, e as equipes costumam descobrir isso no dia da queda.

**O que esconde.** O quadro envelhece. Às 19h, "saiu pão às 16h10" ainda é verdade e já não serve. Alguém precisa apagar. A tolerância da definição mora aí: um aviso guardado além do prazo é lixo com cara de informação.

**Quem não aparece.** A cena tem padeiro e fregueses, e falta quem responde pela fila. Se o pão queima, o padeiro toca o sino de novo? Risca o quadro? Vai até quem já pagou? No balcão, a má notícia tem destino óbvio, porque a pessoa está na sua frente. No sino, a má notícia precisa de um caminho desenhado de propósito.

# preveja
## "Com fila, tudo fica mais disponível": um experimento mediu, e a conta dele não fecha
A previsão mais popular sobre este assunto é que trocar chamadas por mensagens aumenta a disponibilidade. Benyamin Shafabakhsh, Robert Lagerström e Simon Hacks testaram isso em 2020 com cinco serviços de uma loja fictícia, comparando duas formas de chamada (REST e gRPC) com uma fila (RabbitMQ). Concluíram que a forma assíncrona oferece disponibilidade maior [@shafabakhsh2020, p. 59 e 61].

Vale refazer a conta deles. O artigo define disponibilidade como o tempo médio até falhar, dividido por esse tempo mais o tempo médio de recuperação. No primeiro teste, com 200 usuários simultâneos, a fila aguentou perto de 7 minutos e levou cerca de 30 segundos para voltar. O gRPC aguentou perto de 5 minutos e voltou em cerca de 20 segundos [@shafabakhsh2020, p. 59].

$$ \frac{420}{420 + 30} \approx 93{,}3\% \qquad\qquad \frac{300}{300 + 20} \approx 93{,}8\% $$

Pela fórmula do próprio artigo, e com os números arredondados do texto, a chamada empata ou ganha. A fila **demorou mais a cair** e também **demorou mais a voltar**, porque tinha uma peça a mais para religar. A conta é da aula, e os tempos vêm com "cerca de" no original, então ela não inverte o resultado. Ela mostra que o resultado não está demonstrado.

Há um problema maior, que os autores reconhecem. A tela do teste espera a resposta de todos os serviços, com ou sem fila. Eles mesmos dizem que, nesse cenário, a forma síncrona pode ser a mais adequada [@shafabakhsh2020, p. 60]. Uma fila entre duas partes que continuam esperando uma pela outra acrescenta uma peça e não tira nenhuma dependência.

## "Assíncrono é mais rápido"
O mesmo experimento ajuda a corrigir a segunda previsão. Com 50 usuários, o gRPC atendeu 147 pedidos **a mais** que a fila em três minutos. Com o quádruplo de usuários, a fila passou à frente: 4.480 pedidos, contra 4.348 do gRPC, uma diferença de 3% [@shafabakhsh2020, p. 58].

São três máquinas pequenas, uma configuração de cada tecnologia e uma rodada relatada por caso. O padrão, porém, combina com o que a teoria espera: a fila cobra um pedágio quando há folga e devolve estabilidade quando falta. Quem propõe eventos "para ficar rápido" em um sistema folgado vai entregar algo um pouco mais lento e bem mais difícil de seguir.

Duas confusões alimentam o palpite. A primeira troca **paralelo** por assíncrono. Hohpe e Woolf comparam consultar um fornecedor por vez com consultar todos juntos, chamam o primeiro jeito de síncrono e o segundo de assíncrono, e estimam um ganho de quase $n$ vezes com $n$ fornecedores parecidos [@hohpewoolf2003, p. 364-365]. O ganho é do paralelo. Se o site do teatro pergunta a três bilheterias parceiras, com 200 ms cada, uma após a outra leva 600 ms; as três juntas, perto de 200. Chamadas comuns também fazem isso: Kleppmann cita as promessas como meio de pedir a vários serviços em paralelo e juntar os resultados [@kleppmann2017, p. 135].

A segunda troca **responder logo** por terminar logo. Richards e Ford separam as duas coisas: aceitar o pedido em milissegundos melhora a espera de quem está na tela e não encurta o trabalho [@richardsford2020, p. 196-197]. O preço vem depois, quando o pedido aceito é recusado e é preciso achar a pessoa para contar.

## O que se sabe de fato é menos do que se repete
Işıl Karabey Aksakalli e colegas procuraram a literatura sobre comunicação em microsserviços e ficaram com 38 estudos. Destes, 24 eram estudos de caso e **três** eram experimentos [@aksakalli2021, p. 8]. Os padrões mais citados foram a comunicação síncrona e a de publicar e assinar, e as autoras e os autores avisam que não dá para declarar um deles o mais popular: a escolha muda com a necessidade [@aksakalli2021, p. 15].

Muhammad Waseem e colegas montaram um modelo de decisão e o levaram a profissionais. Nele, a mensagem assíncrona favorece escala e acoplamento, e atrapalha testar e depurar; a síncrona responde mais depressa [@waseem2022, modelo de comunicação]. É opinião organizada de gente experiente. É útil, e é opinião.

Por isso esta aula não vai dizer que "estudos mostram" que eventos são melhores. Não encontramos, nesta busca, estudo com sistemas em produção que isole o efeito da escolha. Encontramos contas que você pode refazer, relatos de incidentes com números e pesquisas sobre quem espera. É com isso que se decide.

## O palpite que mais custa: "se falhar, a gente vai ver"
Em uma chamada, a falha aparece na tela de alguém. Muita gente leva essa expectativa para os avisos. Xiang Zhou e colegas entrevistaram 16 profissionais e reuniram 22 casos de falha em sistemas de microsserviços. O primeiro da lista é uma mensagem mostrada na ordem errada, porque o envio assíncrono não controlava a sequência. Achar a causa levou **sete dias** [@zhou2021, p. 4 e 5].

Repare no sintoma. As mensagens chegavam, só que trocadas. Não havia um erro para ler, havia uma tela esquisita. É esse o palpite a corrigir: um aviso pode falhar sem produzir nada que se pareça com uma falha.

# rodar
## Multiplicar é quase o pior caso, e isso é uma boa notícia
A primeira passada multiplicou 99,9%, 99% e 98% e chegou a 96,9%. Também avisou que a conta vale quando as falhas são independentes. E quando não são? A resposta honesta não é um número. É uma faixa, e ela se demonstra.

::: teorema Faixa da chamada em série
Uma compra só dá certo se os passos $1, \dots, n$ derem certo, e o passo $i$ funciona na parte $a_i$ do tempo. Qualquer que seja a dependência entre as falhas,
$$ 1 - \sum_{i=1}^{n} (1 - a_i) \;\le\; \Pr[\text{todos funcionam}] \;\le\; \min_i a_i . $$
Se, além disso, a única ligação entre as falhas for uma causa comum que piora ou melhora todos os passos no mesmo sentido, então $\Pr[\text{todos funcionam}] \ge \prod_i a_i$.
:::

::: demonstracao
**Limite de cima.** Se todos funcionam, o passo $i$ funciona. Logo a chance de todos funcionarem não passa de $a_i$, para cada $i$, nem do menor deles.

**Limite de baixo.** A compra falha quando ao menos um passo falha. A chance de uma união não passa da soma das chances: $\Pr[\text{algum falha}] \le \sum_i (1 - a_i)$. Tire de 1.

**Causa comum.** Seja $Z$ o estado do que é compartilhado, como a rede, e $p_i(z)$ a chance de o passo $i$ funcionar quando $Z = z$, com todas as $p_i$ crescentes em $z$. Dado $Z$, os passos são independentes, então $\Pr[\text{todos}] = E[\prod_i p_i(Z)]$. Tome duas funções crescentes e não negativas, $f$ e $g$, e uma cópia independente $Z'$ de $Z$. O produto $(f(Z) - f(Z'))(g(Z) - g(Z'))$ nunca é negativo, porque os dois fatores têm o mesmo sinal. A média dele é $2E[fg] - 2E[f]E[g]$, portanto $E[fg] \ge E[f]E[g]$. O produto de funções crescentes e não negativas também é crescente, então o passo se repete $n - 1$ vezes e dá $E[\prod_i p_i] \ge \prod_i E[p_i] = \prod_i a_i$.
:::

A segunda parte é um caso particular da noção de variáveis **associadas**, estudada por James Esary, Frank Proschan e David Walkup em 1967 com aplicações em confiabilidade [@esary1967]. A demonstração acima é da aula.

```python rodar
from math import prod


def faixa(partes):
    pior = max(0, 1 - sum(1 - a for a in partes))
    return pior, prod(partes), min(partes)


casos = {
    "teatro": [0.999, 0.99, 0.98],
    "dez de 99,9%": [0.999] * 10,
    "três de 70%": [0.70] * 3,
}
print("caso          | pior  | produto | melhor")
for nome, partes in casos.items():
    a, b, c = faixa(partes)
    print(f"{nome:<13} | {a:.1%} | {b:.1%}   | {c:.1%}")
```

Leia a primeira linha. No teatro, o produto e o pior caso são **iguais** na primeira casa decimal. Isso acontece sempre que as partes são altas: multiplicar equivale a somar as indisponibilidades. Dá para fazer de cabeça. Um passo falha 0,1% do tempo, outro 1%, outro 2%; a compra falha perto de 3,1%.

A última linha mostra quando o atalho quebra. Com partes baixas, o produto fica longe das duas pontas e a dependência decide quase tudo.

O caso da causa comum inverte uma intuição. Colocar os três serviços na mesma rede parece piorar a compra. Para uma cadeia de chamadas, com cada $a_i$ mantido, falhar **junto** é melhor do que falhar em horas diferentes: são menos minutos ruins no total. O que a causa comum estraga é a **redundância**, em que se quer que uma cópia esteja de pé quando a outra cai.

## Quem conta dependências precisa contar cada uma só uma vez
Ben Treynor, Mike Dahlin, Vivek Rau e Betsy Beyer, do Google, descrevem a mesma conta do ponto de vista de quem tem uma meta. Um serviço que promete 99,99% pode ficar fora 53 minutos por ano. Se ele tem cinco dependências críticas de 99,999%, elas consomem 26 desses minutos, e sobram 27 para os defeitos próprios [@treynor2017, p. 54]. Daí a regra prática da empresa: uma dependência crítica deve ter um nove a mais que o serviço que a usa [@treynor2017, p. 52].

Dois cuidados do artigo são pouco repetidos. O primeiro: uma dependência que aparece três vezes na árvore conta **uma**, porque a queda dela é uma queda só [@treynor2017, p. 56 e 57]. O segundo é o conselho que dá nome a esta aula: desenhe dependências assíncronas onde for possível, para que elas não se tornem críticas **por acidente** [@treynor2017, p. 62].

"Por acidente" é a expressão certa. No teatro, ninguém decidiu que os pontos eram essenciais para vender. Alguém escreveu a chamada na linha seguinte.

## A fila troca uma queda por um atraso, e o câmbio tem fórmula
Falta a conta do outro lado. Quando os avisos vão para uma fila e o leitor para, ninguém perde a compra. Os avisos se acumulam. Quando o leitor volta, ele precisa atender os que chegam e os que esperavam. Quanto tempo dura a ressaca?

Considere chegadas constantes de $\lambda$ avisos por minuto, um leitor que atende até $\mu$ por minuto, na ordem de chegada, e uma queda de $d$ minutos. Chame de $\rho = \lambda/\mu$ a parte da capacidade usada em um dia comum.

::: teorema O que uma queda vira depois que passa pela fila
Se $\rho < 1$ e a fila estava vazia, então:

1. a fila volta a ficar vazia no instante $T = d/(1 - \rho)$, contado do começo da queda;
2. $\lambda d/(1 - \rho)$ avisos atrasam, com atraso médio $d/2$ e máximo $d$;
3. passam da tolerância $D < d$ exatamente $\lambda (d - D)/(1 - \rho)$ avisos.

Portanto, a fila deixa **menos** gente fora do prazo do que uma chamada, que falharia $\lambda d$ vezes, se e só se
$$ D > \rho\, d . $$
:::

::: demonstracao
Até o instante $T$ chegaram $\lambda T$ avisos, e o leitor atendeu $\mu (T - d)$, trabalhando sem parar desde a volta. A fila esvazia quando os dois são iguais: $\lambda T = \mu(T - d)$, que dá $T = \mu d/(\mu - \lambda) = d/(1 - \rho)$.

O aviso que chega no instante $s \le T$ tem $\lambda s$ à frente. Ele é atendido em $d + \lambda s/\mu$, e espera
$$ w(s) = d + \rho s - s = d - (1 - \rho)s . $$
A espera começa em $d$, cai em linha reta e chega a zero em $T$. A média de uma reta entre $d$ e $0$ é $d/2$, e o número de atrasados é $\lambda T$.

A espera passa de $D$ enquanto $s < (d - D)/(1 - \rho)$, o que dá $\lambda (d - D)/(1 - \rho)$ avisos. Esse número é menor que $\lambda d$ quando $d - D < d - \rho d$, ou seja, $D > \rho d$.
:::

O modelo trata avisos como um fluido, sem sorteio. Confira com uma fila contada aviso por aviso. O teatro vende 6 ingressos por minuto, o serviço de e-mail envia até 10, e ele parou por 30 minutos. Números inventados.

```python rodar
CHEGA, SAI, QUEDA = 6, 10, 30  # por minuto; minutos


def esperas(validade=None):
    """Minutos de espera de cada aviso; None = descartado."""
    fim, saida = QUEDA, []
    for i in range(CHEGA * 120):
        chegou = i / CHEGA
        comeca = max(fim, chegou)
        if validade and comeca - chegou > validade:
            saida.append(None)
            continue
        fim = comeca + 1 / SAI
        saida.append(comeca - chegou)
    return saida


def resumo():
    fila = esperas()
    tarde = [e for e in fila if e > 0.2]
    print("vendas durante a queda:", CHEGA * QUEDA)
    print("avisos atrasados:", round(len(tarde), -1))
    print("atraso médio:", round(sum(tarde) / len(tarde)), "min")
    print("tolera | fora do prazo | fora, com validade")
    for d in (5, 10, 18, 20, 25):
        fora = sum(e > d for e in fila)
        vence = sum(e is None for e in esperas(d))
        print(f"{d:>3} min | {fora:>13} | {vence:>8}")


resumo()
```

A queda pegou 180 vendas. A fila entregou **450** avisos atrasados. Os 270 a mais são de gente que comprou depois do conserto e ficou atrás de quem já esperava. Com $\rho = 0{,}6$ e $d = 30$, a virada está em 18 minutos, e a tabela a mostra: com tolerância de 18, são 181 fora do prazo, praticamente os 180 que uma chamada teria recusado.

```svg alt="Triângulo da espera: quem compra no começo da queda espera 30 minutos, a espera cai em linha reta e chega a zero aos 75 minutos; a linha da tolerância de 10 minutos corta o triângulo aos 50 minutos" legenda="Na horizontal, a hora da compra. Na vertical, quanto o e-mail demorou. A queda acaba em 30 minutos e o atraso só acaba em 75. Tudo o que está acima da linha amarela passou do prazo."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">minutos de espera do e-mail</text><rect x="52" y="56" width="120" height="150" fill="#fb8b8b" opacity=".16"/><path d="M52 56L352 206H52z" fill="#6aaeff" opacity=".35"/><path d="M52 56L252 156H52z" fill="#fb8b8b" opacity=".55"/><path d="M52 40V206H384" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M52 56L352 206" stroke="#6aaeff" stroke-width="3.5"/><path d="M52 156H384" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="384" y="148" font-size="15" text-anchor="end" fill="#facc15">tolera 10</text><text x="44" y="62" font-size="15" text-anchor="end" fill="#a9b7c6">30</text><text x="44" y="161" font-size="15" text-anchor="end" fill="#facc15">10</text><text x="44" y="211" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><path d="M172 206v7" stroke="#a9b7c6" stroke-width="2"/><text x="172" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><path d="M252 206v7" stroke="#a9b7c6" stroke-width="2"/><text x="252" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">50</text><path d="M352 206v7" stroke="#a9b7c6" stroke-width="2"/><text x="352" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">75</text><text x="56" y="230" font-size="15" text-anchor="start" fill="#a9b7c6">0</text><text x="180" y="71" font-size="15" text-anchor="start" fill="#fb8b8b">fim da queda</text><text x="60" y="133.5" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">fora do prazo</text><text x="60" y="189" font-size="15" text-anchor="start" fill="#e6edf3">atrasado, mas serve</text><text x="216" y="254" font-size="15" text-anchor="middle" fill="#e6edf3">minuto da compra</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M52 56L352 206"/></circle></svg>
```

Três consequências mudam a reunião.

**A folga compra mais do que a fila.** O tempo de ressaca é $d/(1-\rho)$. Um leitor usado a 60% leva 75 minutos para apagar uma queda de meia hora. Usado a 90%, levaria 300 minutos, cinco horas. Quem adota eventos e dimensiona o leitor "para a média" comprou uma fila que nunca se recupera a tempo.

**Uma tolerância curta torna a fila pior que a chamada.** Se o ingresso precisa chegar em 5 minutos, a fila deixa 376 pessoas fora do prazo e a chamada recusaria 180. As duas falhas não são iguais: a recusada sabe na hora e pode tentar outro caminho; a atrasada pagou e está esperando sem saber. Às vezes isso torna a comparação ainda pior para a fila.

**O aviso precisa de validade.** Olhe a última coluna da tabela.

::: teorema Com validade, a fila nunca perde da chamada
Se o leitor descarta todo aviso que já esperou mais que $D$, com $0 \le D < d$, então exatamente $\lambda(d - D)$ avisos são descartados e nenhum dos atendidos passa do prazo.
:::

::: demonstracao
Na volta, em $d$, os avisos chegados antes de $d - D$ já venceram: são $\lambda(d - D)$, e saem sem ocupar o leitor. O primeiro válido chegou em $d - D$ e é atendido em $d$, com espera $D$. Um aviso chegado em $s \ge d - D$ tem à frente $\lambda(s - d + D)$ válidos e espera
$$ d + \rho\,(s - d + D) - s = D - (1 - \rho)(s - d + D) \le D . $$
Nenhum vence depois da volta.
:::

Como $\lambda(d - D) \le \lambda d$, a fila com validade nunca deixa mais gente fora do prazo que a chamada. O conserto custa uma linha de configuração e **uma obrigação**: alguém precisa contar às pessoas cujo aviso foi descartado (120 no teatro, com tolerância de 10 minutos) que o e-mail delas não vai sair, e oferecer outro caminho. Descartar calado transforma o teorema em desculpa. Hohpe lista a validade entre as três formas de controlar uma fila, ao lado de recusar o que chega e de pedir calma a quem envia [@hohpe2024b]. A aula [aula:pressao] cuida das outras duas.

## Uma queda é um exemplo; um ano de quedas é uma decisão
A virada em $\rho d$ pede que você saiba quanto vai durar a queda. Ninguém sabe. O histórico, porém, costuma mostrar muitas quedas curtas e algumas longas. Um modelo simples para isso é a duração exponencial, em que a chance de a queda acabar no próximo minuto é sempre a mesma.

::: teorema Virada com quedas de duração incerta
Se a duração das quedas é exponencial com média $m$, e elas são raras a ponto de uma não encontrar a ressaca da outra, então, por queda, a chamada recusa em média $\lambda m$ pedidos e a fila deixa fora do prazo
$$ \frac{\lambda\, m\, e^{-D/m}}{1 - \rho} . $$
A fila ganha se e só se $D > m \ln \dfrac{1}{1 - \rho}$.
:::

::: demonstracao
Pelo teorema anterior, uma queda de duração $d$ deixa $\lambda (d - D)^+/(1 - \rho)$ avisos fora do prazo, em que $(x)^+$ é $x$ quando positivo e zero nos outros casos. A média de $(d - D)^+$ é a chance de $d$ passar de $D$, que é $e^{-D/m}$, vezes o excesso médio, que na exponencial é outra vez $m$. A chamada recusa $\lambda d$, em média $\lambda m$. Compare: $e^{-D/m} < 1 - \rho$, e tire o logaritmo.
:::

```python rodar
from math import exp, log

MEDIA = 30  # duração média de uma queda, em minutos


def fora(tolera, uso):
    """Fora do prazo na fila, por recusa evitada na chamada."""
    return exp(-tolera / MEDIA) / (1 - uso)


print("uso | tolera 10 | tolera 30 | tolera 60 | virada")
for uso in (0.3, 0.6, 0.8, 0.9):
    linha = [f"{fora(d, uso):>9.2f}" for d in (10, 30, 60)]
    virada = MEDIA * log(1 / (1 - uso))
    print(f"{uso:.0%} | {' | '.join(linha)} | {virada:.0f} min")
```

Cada célula é uma razão: abaixo de 1, a fila deixa menos gente na mão do que a chamada. Leia por linha. Com o leitor a 30%, uma tolerância de 10 minutos quase empata. A 90%, nem uma hora de tolerância chega: a virada sobe para 69 minutos, mais que o dobro da queda média.

Compare as duas viradas para o teatro, com uso de 60%. Com quedas de exatos 30 minutos, eram 18. Com quedas de 30 minutos **em média**, são 27. A incerteza sobre a duração encarece a promessa, porque as quedas longas pesam mais do que as curtas aliviam. Se o seu histórico tem quedas ainda mais desiguais do que a exponencial supõe, a virada pode ficar mais alta que a da tabela. Use as durações que você tem: some $(d - D)^+$ de cada queda registrada, divida por $1 - \rho$ e compare com a soma das durações.

## O ano do teatro, com as duas contas na mesma folha
Junte as peças. O e-mail funciona 99% do tempo. Suponha que o 1% restante venha em quedas de 30 minutos em média, e que o leitor trabalhe a 60%.

**Chamando tudo**, uma em cada cem compras é recusada por causa do e-mail e duas por causa dos pontos. Com a reserva, são 3,1%.

**Avisando os dois**, nenhuma compra é recusada por eles. Dos e-mails, passam da tolerância de uma hora 1% vezes 0,34, o que dá 0,34%. Dos pontos, com três dias de tolerância, praticamente nenhum. As compras recusadas caem para 0,1%.

A frase honesta para a diretoria tem duas metades: "deixamos de perder três vendas em cada cem, e três ou quatro ingressos em cada mil vão chegar tarde demais". A segunda metade é a que costuma sumir da apresentação. Sem ela, o primeiro cliente na porta do teatro sem ingresso vira uma surpresa, quando era uma conta.

E ela traz a tarefa. Esses 0,34% precisam de um segundo caminho. O ingresso visível na conta da pessoa desde a hora da compra derruba o problema sem mexer na fila.

::: limite O que a conta deixa de fora
Chegada constante, quedas que não se encontram, um leitor só, ordem de chegada. Na vida real o pico vem junto com a queda, e a volta costuma ser acompanhada de repetições, que aumentam $\lambda$ justamente na hora em que falta capacidade. O modelo também pressupõe que **a fila** ficou de pé. A parte "Quebre de propósito" mostra o que acontece quando não fica.
:::

# linhas
## A linha 9 decide sozinha, e merece quatro perguntas
O programa resolve tudo com `if plano == "chamar tudo" or decide`. A palavra `decide` chegou pronta. De onde ela vem?

| Pergunta | Se a resposta for sim | Exemplo no teatro |
|---|---|---|
| A resposta deste passo muda o que a pessoa lê **agora**? | Chame | O lugar 14 está livre? |
| Este passo gasta algo que só existe uma vez? | Chame, ou reserve com prazo | A cadeira |
| Desfazer depois machuca alguém? | Chame, mesmo que demore | Cobrar o cartão duas vezes |
| Alguém sentiria falta se o passo nunca acontecesse? | Avise, com prazo e responsável | O e-mail e os pontos |

A segunda linha tem história. Pat Helland e Dave Campbell descreveram em 2009 a **reserva de lugar**. Comprar uma cadeira pela internet entrega o controle a uma pessoa que o sistema não conhece e que pode sumir no meio. A saída que a indústria achou usa três estados: disponível, compra pendente com dono, comprada. A pendência dura minutos e depois expira [@helland2009, p. 10].

Olhe bem o que esse desenho faz. Ele parte um passo em dois: uma chamada curta, que garante a cadeira, e uma espera longa e solta, que termina sozinha. A pergunta "chamar ou avisar?" recebeu a resposta "chamar o pedaço que não pode errar". Muitas discussões travadas se resolvem assim, achando o pedaço.

## Quando ninguém sabe dizer a tolerância
Pergunte "quanto atraso este aviso aguenta?" e a resposta costuma ser "o mínimo possível". Isso não é um número, é um receio. Três perguntas arrancam o número.

**Qual é o próximo compromisso que usa este aviso?** O ingresso é usado na entrada do teatro. O preparo do exame, na hora de jantar. A tolerância é o tempo até esse compromisso, menos o que a pessoa precisa para reagir se algo der errado. Uma sessão às 20h, com meia hora de caminho e meia hora para resolver um problema na bilheteria, dá um limite às 19h, e não às 20h.

**Quando as pessoas começaram a perguntar, da última vez?** O histórico do atendimento guarda a hora da compra e a hora da ligação. O minuto em que as ligações sobem é uma medida melhor que a opinião da sala.

**O que faríamos diferente se chegasse uma hora depois?** Se a resposta é "nada", a tolerância passa de uma hora, e a equipe pode parar de discutir segundos.

As três podem discordar. O atendimento diz 10 minutos, o próximo compromisso diz 6 horas. As duas respostas estão certas e falam de coisas diferentes: em 10 minutos a pessoa fica **ansiosa**, em 6 horas ela fica **prejudicada**. A primeira se trata com um recibo melhor. A segunda, com folga e validade. Escreva os dois números. Projetar o sistema inteiro para a ansiedade sai caro, e responder à ansiedade com "está dentro do prazo" é um jeito de perder gente.

Um cuidado com avisos em cadeia. Se o e-mail depende de um arquivo que outro leitor gera a partir de outro aviso, os dois dividem a **mesma** tolerância. Uma hora no total não é uma hora para cada um. A aula [aula:sagatempo] mostra como repartir um prazo entre etapas sem desperdiçá-lo.

## Confirmar já ou esperar: a escolha tem um ponto de virada
Suponha que confirmar a compra na hora, antes de o serviço de reservas responder, evite que parte das pessoas desista. Em troca, às vezes o lugar já tinha ido embora, e alguém precisa se desculpar. Vale a pena?

Helland e Campbell tratam disso como regra de negócio, e não de tecnologia. Toda resposta dada antes de saber é um palpite. Quem palpita precisa de um plano para pedir desculpas. É possível nunca se desculpar, ao preço de recusar negócios que se queria fazer [@helland2009, p. 9]. A formulação pede uma conta.

::: teorema O preço da pressa
Seja $V$ a margem de uma venda, $A$ o custo de desfazê-la com desculpas, $r$ a chance de o passo recusar depois e $q$ a parte das pessoas que desiste se tiver de esperar. Confirmar já rende mais do que esperar quando
$$ q\,(1 - r)\,V > r\,A, \qquad\text{isto é,}\qquad r < r^* = \frac{qV}{qV + A} . $$
:::

::: demonstracao
Confirmando já, a venda boa rende $V$ e a recusada custa $A$: a média é $(1 - r)V - rA$. Esperando, só $1 - q$ das pessoas ficam, e a recusada não custa desculpa: $(1 - q)(1 - r)V$. A diferença entre as duas é $q(1 - r)V - rA$. Ela é positiva quando $qV > r(qV + A)$.
:::

```python rodar
margem, desculpa, desiste = 30, 90, 0.04


def ganho(recusa):
    ja = (1 - recusa) * margem - recusa * desculpa
    espera = (1 - desiste) * (1 - recusa) * margem
    return ja, espera


print("recusa depois | confirmar já | esperar")
for recusa in (0.002, 0.010, 0.013, 0.020, 0.100):
    ja, espera = ganho(recusa)
    m = "já" if ja > espera else "esperar"
    print(f"{recusa:>12.1%} | {ja:>12.2f} | {espera:.2f} {m}")
virada = desiste * margem / (desiste * margem + desculpa)
print(f"ponto de virada: {virada:.2%}")
```

Com estes números inventados, uma recusa em cada cem vendas ainda justifica confirmar na hora. Duas em cada cem, não. O ponto de virada, 1,32%, sai mais do tamanho da desculpa do que do tempo de espera.

Três avisos sobre o uso. A chance $r$ não é fixa: com a casa vazia ela é quase zero, e nas últimas dez cadeiras ela dispara. Um sistema pode confirmar na hora no começo da venda e passar a esperar no fim. O custo $A$ é o que a equipe mais subestima, porque inclui a pessoa que viajou para o espetáculo. E a conta fala do ganho da **casa**. Quando o dano cai sobre alguém que não participou da escolha, ela não autoriza nada.

## Três verbos que a tela confunde
A falha do teatro, na primeira passada, foi dizer "confirmada" quando a verdade era "recebida". Existem três fatos diferentes, e cada um tem um dono.

1. **Recebemos.** O pedido está guardado e não vai se perder. Quem afirma é a porta de entrada.
2. **Decidimos.** O lugar é seu, ou não é. Quem afirma é o serviço de reservas.
3. **Terminamos.** O ingresso está no seu e-mail. Quem afirma é o serviço de envio.

O HTTP já traz o primeiro verbo pronto. O código 202 é descrito na norma como intencionalmente sem compromisso: o pedido foi aceito e pode acabar não sendo cumprido. O texto acrescenta que o protocolo não tem como reenviar um código de situação depois [@rfc9110, seção 15.3.3]. O segundo e o terceiro verbos precisam de outro caminho, e esse caminho é parte do seu projeto.

A lei brasileira separa os mesmos fatos. O decreto do comércio eletrônico manda **confirmar imediatamente o recebimento** da aceitação da oferta e, logo depois da contratação, disponibilizar o contrato [@decreto7962, art. 4º, III e IV]. São duas obrigações, e a primeira é sobre o recebimento. O decreto do atendimento ao consumidor, de outubro de 2026, vai adiante. Garante o direito de acompanhar cada demanda por um registro que gere protocolo, proíbe exigir que a pessoa reinicie o contato e dá até sete dias corridos para responder ao que não é urgente [@decreto13135, art. 7º, 18 e 21]. Um protocolo consultável em vários canais e com prazo é um 202 bem feito. O decreto vale para os setores que ele define; confirme com a área jurídica se o seu está neles.

```svg alt="Linha do tempo com três fatos: recebemos em um segundo, decidimos em minutos, terminamos em até uma hora; embaixo de cada um, a frase que a tela pode dizer" legenda="Cada bolinha é um fato novo, dito por um serviço diferente. A tela só pode usar a frase do último fato que já aconteceu. A barra tracejada é o trecho em que a pessoa espera sem garantia."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><path d="M66 92H200" stroke="#facc15" stroke-width="5" stroke-dasharray="6 5"/><path d="M200 92H334" stroke="#a9b7c6" stroke-width="5"/><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M66 92H334"/></circle><circle cx="66" cy="92" r="13" fill="#6aaeff"/><text x="66" y="36" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Recebemos</text><text x="66" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">1 segundo</text><rect x="7" y="126" width="118" height="62" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="66" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">“está</text><text x="66" y="174" font-size="15" text-anchor="middle" fill="#e6edf3">guardado”</text><circle cx="200" cy="92" r="13" fill="#34d399"/><text x="200" y="36" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Decidimos</text><text x="200" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">minutos</text><rect x="141" y="126" width="118" height="62" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">“o 14</text><text x="200" y="174" font-size="15" text-anchor="middle" fill="#e6edf3">é seu”</text><circle cx="334" cy="92" r="13" fill="#c084fc"/><text x="334" y="36" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">Terminamos</text><text x="334" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">até 1 hora</text><rect x="275" y="126" width="118" height="62" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="334" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">“está no</text><text x="334" y="174" font-size="15" text-anchor="middle" fill="#e6edf3">seu e-mail”</text><text x="200" y="216" font-size="15" text-anchor="middle" fill="#facc15">tracejado: espera sem garantia</text></svg>
```

O que escrever no recibo? O guia de arquitetura da Microsoft, lido em 29 de dezembro de 2026, sugere endereço para consultar, intervalo antes de perguntar de novo, situação com nomes combinados, hora do aceite e hora da última mudança [@azure2026]. A última é a mais útil e a mais esquecida. É ela que separa "ainda trabalhando" de "parado desde as 14h02". O guia manda também conferir o pedido **antes** de aceitá-lo. Um 202 para um pedido malformado promete um trabalho que não vai existir.

## Chamar até certo ponto, e então virar recibo
Entre a chamada e o aviso existe uma forma que muda de ideia no meio do caminho. Quem pede diz quanto aceita esperar. Se o trabalho terminar antes, a resposta vem pronta. Se não, vem um recibo.

O HTTP tem isso padronizado desde 2014. Um cabeçalho opcional permite dizer "prefiro resposta assíncrona" e "espero até 10 segundos" no mesmo pedido; passando do limite, o servidor pode devolver o 202 [@rfc7240, seções 2.1, 4.1 e 4.3]. É uma preferência, e não uma ordem: o servidor pode ignorá-la, e quem pede precisa estar pronto para os dois finais.

A forma combina com tarefas de duração desigual. Um relatório que quase sempre sai em 3 segundos, e às vezes em 3 minutos, serve bem a maioria sem deixar a minoria diante de uma tela travada. O custo é escrever e testar **dois** caminhos. O raro será o menos testado e o que aparece no pior dia. Se a equipe não puder manter os dois, escolha o recibo sempre e deixe a tela buscar o resultado depressa.

Há ainda quem inverta a direção. Em vez de o site avisar, o serviço de pontos pergunta a cada minuto: "quais vendas houve desde a última que eu vi?". Não há fila nova para vigiar, porque a própria lista de vendas guarda o que falta. Quem estava fora volta e continua do ponto em que parou. A tolerância vira o intervalo entre perguntas. O preço é perguntar à toa quando não há nada, e exigir que o site mantenha uma lista em ordem. Para poucos leitores com tolerância de minutos, costuma ser a saída com menos peças. Os detalhes estão em [aula:polling].

## O que a espera faz com quem espera
A tolerância $D$ não mora no servidor. Mora em gente. Quatro linhas de pesquisa ajudam a estimá-la, com alcances diferentes.

**Quanto se espera por uma página.** Fiona Nah estudou quanto tempo as pessoas aguentam ao buscar informação na web, e chegou a perto de 2 segundos. A presença de um retorno visível estende esse limite [@nah2004]. O estudo é de 2004 e fala de carregar páginas. Leve dele a direção, não o número.

**Mostrar o trabalho pode valer mais que ser rápido.** Ryan Buell e Michael Norton simularam um site de viagens com 266 pessoas. O resultado era sempre o mesmo. Mudava a espera, de zero a 60 segundos, e se a tela listava as companhias pesquisadas. Quem viu o trabalho avaliou melhor o serviço em todos os tempos de espera [@buell2011, p. 1566 e 1567]. Em outro experimento, com 118 pessoas, 62% preferiram esperar 30 segundos vendo o trabalho a receber a mesma resposta na hora. Sem ver o trabalho, só 42% [@buell2011, p. 1568].

O limite vem no mesmo artigo. Quando o resultado era **ruim**, ver o esforço piorou a avaliação: em um site de encontros simulado, 15 segundos de trabalho visível seguidos de uma opção pouco atraente renderam nota 2,47, contra 3,24 da resposta imediata [@buell2011, p. 1575]. Mostrar esforço aumenta a promessa. Se o ingresso pode ser recusado, a animação caprichada joga contra você.

**Saber onde se está.** Nira Munichor e Anat Rafaeli compararam, em filas de telefone, música, pedidos de desculpa e a posição na fila. Com a posição, menos gente desligou e a avaliação foi melhor. No segundo estudo, o que explicou a reação foi a sensação de **progresso**, e não o tempo percebido [@munichor2007]. Para uma tela: "seu ingresso é o 41º a sair" informa mais que "aguarde, sua compra é importante".

**De quem é a culpa.** Shirley Taylor ouviu passageiros de voos atrasados. O atraso afetou a avaliação do serviço por meio de incerteza e raiva, e contaram também o quanto a empresa parecia ter controle sobre a demora e o quanto o tempo da pessoa estava ocupado [@taylor1994].

David Maister já tinha posto essas ideias em lista em 1985, como proposições a testar [@maister1985]. Muita apresentação sobre experiência cita a lista dele como se fosse resultado. As pesquisas acima testaram pedaços dela.

::: limite Do laboratório para a sua tela
Os três experimentos de Buell e Norton citados usaram sites simulados e pagaram os participantes. Munichor e Rafaeli trataram de telefone. De Nah, Taylor, Munichor e Rafaeli lemos só os resumos. Nenhum desses estudos mede um aviso que chega por e-mail uma hora depois. Use-os para formular hipóteses e meça a sua: em que minuto as pessoas abrem um chamado perguntando pelo ingresso? Essa curva é a tolerância.
:::

Há também uma pergunta ética no resultado mais famoso. Se mostrar trabalho vale tanto, por que não fingir? Porque a lista na tela deixa de ser informação e passa a ser encenação, e quem espera paga com tempo de verdade. Mostre o trabalho que existe.

## Hospitais tropeçaram na mesma escolha, com gente no lugar de servidores
Enrico Coiera e Vanessa Tombs acompanharam oito médicos e duas enfermeiras em um hospital inglês. Os médicos geravam por telefone e bipe o **dobro** das interrupções que recebiam. Entre as causas levantadas estava uma preferência por meios que interrompem, mesmo havendo outros [@coiera1998]. É um estudo pequeno, de observação, e os autores o chamam de exploratório.

O paralelo com sistemas é da aula. Quem chama resolve o próprio problema agora e deixa o custo com quem atende. Quem recebe não vê uma chamada: vê a soma de todas. Por isso a escolha entre chamar e avisar não deveria ficar só com quem está do lado de cá do telefone. Pergunte ao time de pontos quantas chamadas por minuto ele atende no pico, e quantas delas precisavam de resposta naquela hora.

## Quem é chamado não assinou nada
Até aqui, a comparação olhou para quem pede e para quem espera. Do lado de quem recebe, uma chamada nova muda a vida de um time que talvez nem saiba dela.

Moses Kiggundu separou, em 1983, duas dependências que costumam ser chamadas pelo mesmo nome. Na **iniciada**, o trabalho dos outros depende do meu. Na **recebida**, o meu depende do trabalho deles. Ele esperava que a primeira motivasse, porque a pessoa se sente responsável por alguém, e que a segunda pesasse. Os dados apoiaram a primeira metade e **não** a segunda [@kiggundu1983]. Quase quarenta anos depois, Marthe Berntzen e Sut Wong ouviram 101 profissionais de times distribuídos. A autonomia do time vinha junto com boa coordenação quando a dependência iniciada era alta e a recebida, baixa [@berntzen2021]. Dos dois, lemos os resumos, e nenhum trata de serviços que se chamam.

A cena seguinte tem as duas pontas. A locadora de ferramentas e andaimes, as pessoas e os números são fictícios.

### Sábado, 9h12
São 14 lojas. Desde abril, o balcão só libera uma ferramenta depois que o serviço de fotos responde "registrada". As fotos mostram o estado da peça na saída. Quem cuida do serviço são Alcides e mais uma pessoa.

Às 9h12, Alcides começou a manutenção que faz a cada seis meses, sempre em um sábado. Avisou a lista de interessados, como nas outras vezes. O balcão não estava nela. Durante 48 minutos, nenhuma loja alugou nada: 56 locações, cerca de R\$ 7.840.

Na segunda, Eunice, dos balcões, disse que o time de fotos tinha derrubado a empresa. Alcides respondeu: "ninguém me contou que eu era a porta da loja". Mirtes, a diretora, propôs plantão de sábado para o time de fotos.

A frase de Alcides é exata. O serviço dele tinha sido desenhado para guardar imagens até a noite. Alguém escreveu uma chamada em outro sistema, e um serviço que podia parar 48 minutos virou um que não pode parar um. Ele recebeu a **responsabilidade** da dependência iniciada, sem o pedido, sem as pessoas e sem a notícia.

### A chamada tinha um bom motivo
Antes de culpar o balcão, olhe abril. Até então, a foto ia por aviso e às vezes não chegava. Sem ela, a loja cobrava o risco na furadeira, e o cliente jurava que já estava lá. Eram 31 disputas por mês. Com a chamada, caíram para 6. A R\$ 260 cada, são R\$ 6.500 por mês que clientes e loja deixaram de brigar para saber de quem eram. Eunice tinha resolvido um problema de verdade, que ela ouvia todo dia no balcão.

Por isso nenhuma das duas respostas rápidas serve. Voltar ao aviso devolve as disputas. Manter a chamada com plantão custa os sábados de duas pessoas, para sempre, por uma decisão que não foi delas.

A pergunta desta aula parte o passo em dois. O que não pode esperar? **Existir** uma foto. O que pode? Ela chegar ao serviço de Alcides.

O balcão passou a gravar a foto na própria loja e a liberar a ferramenta. O envio virou aviso, com tolerância de 24 horas. Faltava a linha da falha, e ela decidiu a discussão: se a foto não chegar no prazo, **a loja não cobra o dano**. Eunice relutou. A regra põe na conta dela o prejuízo que antes caía no cliente ou no sábado de Alcides. Ela aceitou por três meses, com a contagem de quantos danos deixou de cobrar.

E a manutenção? Alcides também cedeu. Passou para a terça à noite, porque agora ele sabe quem depende dele, e gostou de saber. Na ficha do serviço há uma linha nova: "quem me chama e espera", com a data em que cada um avisou.

::: exercicio Peça para depender
Seu sistema vai passar a **chamar**, a cada venda, um serviço de outro time que hoje só recebe avisos. Escreva o pedido, em até seis frases.
:::
::: solucao
Uma versão: "Queremos chamar o cálculo de frete a cada venda, com o cliente na tela, a partir de maio. Hoje, se vocês param por uma hora, ninguém percebe; com a mudança, a venda para. No pico, seriam umas 40 chamadas por minuto. Antes de escrever qualquer código, quero saber se isso cabe na equipe de vocês, inclusive em sábados e manutenções. Se não couber, a nossa alternativa é mostrar a última tabela de frete conhecida e assumir a diferença. Podem responder não, e eu levo o motivo ao projeto."

**Correção, de 0 a 5.** Diz o que muda para **eles** quando falharem (2). Dá o volume no pico (1). Oferece uma alternativa cujo custo fica com quem pede (1). O "não" é uma resposta possível de verdade (1).
:::

**Um degrau acima.** Uma principal revisa toda chamada nova como um pedido de trabalho a outro time, com aceite escrito. Uma diretora nota que cobrou plantão de quem recebeu a dependência, porque foi ali que a luz apagou. Ela tinha comemorado a queda das disputas em abril e não perguntou de onde vinha. Um ganho que aparece sem custo costuma ter o custo em um time que não foi à reunião.

## O que muda quando dá errado
Esta é a parte que as comparações costumam deixar em uma linha. A chamada e o aviso falham de modos tão diferentes que mudam o trabalho de pessoas reais.

| Pergunta | Na chamada | No aviso |
|---|---|---|
| Quem descobre a falha? | Quem pediu, na hora | Quem vigia a fila, se houver alguém |
| Quem ainda está presente? | A pessoa, na tela | Ninguém: ela fechou a página |
| O que se sabe do pedido? | Tudo o que estava na memória | O que coube na mensagem |
| Quem pode decidir outro caminho? | A pessoa: outro lugar, outro cartão | Uma regra escrita antes |
| O que acontece com os seguintes? | Cada um falha por si | Podem ficar presos atrás do primeiro |
| Repetir é seguro? | Só com chave [aula:idem] | Só com chave, e vai acontecer sem você pedir |

```svg alt="Na chamada, o erro volta para a pessoa que ainda está na tela. No aviso, a pessoa já foi embora, o erro fica na fila e precisa de um caminho até quem decide" legenda="Em cima, o erro volta pela mesma linha do pedido. Embaixo, a linha de volta não existe: a tracejada é a que alguém precisa construir."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">chamada</text><g opacity="1"><circle cx="44" cy="54" r="11" fill="#d9a066"/><path d="M29 94c0-36 30-36 30 0z" fill="#6aaeff"/></g><rect x="270" y="46" width="116" height="48" rx="9" fill="#3b2226" stroke="#fb8b8b" stroke-width="2"/><text x="328" y="75" font-size="15" text-anchor="middle" fill="#e6edf3">reservas</text><path d="M70 58L257.0 58.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M266 58L257.0 52.5L257.0 63.5z" fill="#6aaeff"/><path d="M266 86L83.0 86.0" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M74 86L83.0 91.5L83.0 80.5z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M266 86L74 86"/></circle><text x="168" y="50" font-size="15" text-anchor="middle" fill="#6aaeff">pedido</text><text x="168" y="108" font-size="15" text-anchor="middle" fill="#fb8b8b">erro, agora</text><path d="M14 126H386" stroke="#475569" stroke-width="1.5"/><text x="14" y="152" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">aviso</text><g opacity="0.35"><circle cx="44" cy="182" r="11" fill="#d9a066"/><path d="M29 222c0-36 30-36 30 0z" fill="#a9b7c6"/></g><rect x="138" y="170" width="92" height="48" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="184" y="199" font-size="15" text-anchor="middle" fill="#e6edf3">fila</text><rect x="270" y="170" width="116" height="48" rx="9" fill="#3b2226" stroke="#fb8b8b" stroke-width="2"/><text x="328" y="199" font-size="15" text-anchor="middle" fill="#e6edf3">e-mail</text><path d="M70 194L125.0 194.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M134 194L125.0 188.5L125.0 199.5z" fill="#facc15"/><path d="M232 194L257.0 194.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M266 194L257.0 188.5L257.0 199.5z" fill="#facc15"/><text x="44" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">já saiu</text><path d="M328 220V268H196" stroke="#fb8b8b" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/><path d="M184 268L194 262V274z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M328 220V268H186"/></circle><text x="178" y="273" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">quem decide?</text><text x="258" y="290" font-size="15" text-anchor="middle" fill="#a9b7c6">a construir</text></svg>
```

A terceira linha é a mais cara de consertar depois. Na chamada, o programa que recebe o erro conhece o carrinho, a sessão e a tela anterior. No aviso, o leitor conhece a mensagem. Se ela diz "ingresso 14" e o endereço de e-mail está errado, o leitor não tem a quem perguntar. **Escreva a mensagem pensando em quem vai tratar a falha**: o número do pedido, o canal de contato e até quando o assunto ainda importa.

Hohpe observou em 2004 como uma cafeteria trata os erros da própria fila de copos, e listou três saídas: aceitar a perda, tentar de novo ou compensar. Uma quarta, confirmar tudo em duas fases, pararia a fila no caixa [@hohpe2004]. O valor da lista está em obrigar uma escolha **por passo**, com nome de responsável. No teatro:

| Passo que falhou | Saída | Quem decide | Prazo |
|---|---|---|---|
| E-mail do ingresso | Tentar de novo; depois, mostrar o ingresso na conta | Time de vendas | 1 hora, ou 3 h antes da sessão |
| Pontos | Tentar de novo durante dias | Time de fidelidade | Fechamento do mês |
| Aviso ao parceiro do estacionamento | Aceitar a perda e contar | Time de parcerias | O dia da sessão |

Como repetir sem piorar está em [aula:retry]. Para onde vai a mensagem que nunca dá certo, em [aula:dlq]. Como desfazer o que já foi feito, em [aula:saga]. A contribuição desta aula é a coluna da direita, que nenhuma dessas técnicas inventa por você.

## Quanto custa seguir o fio
Zhou e colegas mediram o esforço de depurar. O tempo relatado crescia com o número de serviços envolvidos: 9,5 horas quando a falha estava em um, 20 em dois, 40 em três e 48 em mais de três [@zhou2021, p. 7]. São estimativas de participantes, conferidas com colegas e registros. Correlação, e não causa: falhas difíceis podem envolver mais serviços justamente por serem difíceis.

Rodrigo Laigner e colegas olharam o mesmo problema pelo lado das perguntas. Analisaram mais de 8 mil dúvidas de um fórum de programação sobre eventos em microsserviços e leram 628 a fundo. Encontraram mensagens grandes demais, formatos difíceis de definir, fluxos que ninguém consegue auditar e ordem que precisa ser garantida. Notaram ainda algo que conversa com esta aula: gente que adotou eventos para soltar os serviços acaba precisando sincronizá-los de novo para processar direito [@laigner2024, p. 1 e 3]. Um fórum reúne quem teve dificuldade, então o estudo mostra **quais** problemas existem, e não com que frequência.

# quebre
## Quando a fila está na porta, ela é a dependência mais síncrona de todas
Na madrugada de 28 de agosto de 2025, o PagerDuty, serviço que acorda equipes quando um sistema cai, teve a própria fila derrubada. O relato público da empresa descreve o Kafka como a espinha dorsal de uma arquitetura desacoplada e assíncrona [@pagerduty2025]. Vale acompanhar o que esse desacoplamento segurou e o que não segurou.

**A origem.** Uma função nova registrava o uso de chaves da API, para auditoria. Era um aviso secundário, do tipo que ninguém imagina derrubando nada. Um erro de lógica criava um produtor novo de mensagens a cada pedido, em vez de reaproveitar um só. No pico, foram perto de 4,2 milhões de produtores a mais por hora, 84 vezes o normal. A memória da fila se esgotou, primeiro em uma máquina e depois no conjunto.

**O que a fila não segurou.** Os eventos dos clientes entram por uma API que precisa **colocar na fila** para poder responder "recebido". Sem fila, não há recibo. No auge, cerca de 95% dos eventos foram rejeitados, durante 38 minutos.

**O que foi segurado.** As pessoas continuaram agindo sobre os incidentes, e as mensagens dessas ações não se perderam, porque eram gravadas junto com o dado antes de ir para a fila. É o padrão de [aula:outbox]. O preço foi o previsto: atraso. Perto de 23% das notificações saíram com cinco minutos ou mais de demora, em uma janela de 209 minutos. Houve também avisos em dobro.

O mesmo sistema, no mesmo dia, falhou dos dois modos. Onde havia um banco entre a pessoa e a fila, a queda virou atraso. Onde a fila estava **na porta**, a queda virou erro. A diferença não estava no estilo escolhido. Estava em quem precisava estar de pé para dizer "recebemos".

Traduza para a conta de disponibilidade. O plano "avisar o resto" da primeira passada vale 99,9% só se publicar o aviso não for mais um passo obrigatório da compra. Se for, multiplique também a fila. Uma fila de 99,95% leva os 99,9% da reserva para 99,85%, e a compra ficou **pior** do que com a reserva sozinha. O registro na mesma transação tira esse fator, e é por isso que a decisão da aula o exige.

Parte da confusão vem de uma premissa que mudou. No sistema de mensagens que Hohpe e Woolf descrevem, a mensagem é guardada primeiro **no computador de quem envia**, e só depois segue pela rede [@hohpewoolf2003, p. xxxiii, 123]. Publicar ali não depende do vizinho. Kleppmann descreve o arranjo de muitos produtos atuais: a fila é um servidor, e quem publica se liga a ele como cliente [@kleppmann2017, p. 443]. Publicar virou uma chamada remota. O conselho de "enviar e esquecer" foi herdado sem a guarda local que o sustentava. Gravar o aviso no próprio banco a devolve. A comparação entre os dois livros é da aula.

A aula [aula:assincc4] conta um caso irmão, de 2020, em que um aviso que não deveria parar ninguém parou o serviço de login de uma nuvem, porque a memória reservada para ele encheu. Os dois casos pedem a mesma pergunta em toda revisão: **o que faz quem publica quando não consegue publicar?**

## Quatro milhões de e-mails que chegaram quarenta minutos depois
O segundo caso mostra a fila funcionando como prometido, e o que isso custa. Em 16 de junho de 2026, a Brevo, que envia e-mails transacionais, ficou perto de 40 minutos sem entregar. Os pedidos continuaram aceitos e guardados. Segundo a empresa, nenhum e-mail se perdeu, e cerca de 4 milhões atrasaram [@brevo2026].

Pela disponibilidade da API, foi um bom dia. Agora pense no conteúdo. Um recibo de compra aguenta 40 minutos. Um código de acesso que vale dez minutos chegou morto. Uma confirmação de mudança de senha chegou depois do susto. O relato não separa os tipos de mensagem; os exemplos são da aula. O ponto é que **a tolerância pertence à mensagem, e não ao canal**. Quem coloca tudo na mesma fila dá a todos a mesma espera.

Daí uma regra de projeto. Separe filas por tolerância, e não por assunto. Uma para o que perde o valor em minutos, com validade curta e folga grande. Outra para o que pode esperar a noite.

## O caso que anda na direção contrária: a nota fiscal eletrônica
A história costuma ser contada em um sentido só: sistemas amadurecem e passam de chamadas a eventos. O maior exemplo brasileiro que encontramos está fazendo o caminho de volta.

Para autorizar uma nota fiscal eletrônica, a empresa podia enviar um lote, receber o número de um recibo e consultar o resultado mais tarde. É o recibo com endereço desta aula. No fim de outubro de 2026 saiu a versão 1.02 da Nota Técnica 2023.002. Segundo o resumo de uma empresa do setor, ela elimina esse modo: a partir de **5 de abril de 2027**, em produção, todo pedido com resposta assíncrona será rejeitado com o código 129, e o resultado passa a vir no retorno do próprio envio [@inventti2026].

Não abrimos a nota técnica original, porque o portal nacional não respondeu à leitura. Confira lá antes de planejar. O resumo também não informa os motivos da mudança, e não vamos adivinhá-los.

O detalhe que ensina está no mesmo texto. A empresa avisa os clientes de que, na integração **deles com ela**, os dois modos continuam. A chamada passa a existir só entre ela e o fisco [@inventti2026]. A assincronia não sumiu. Ela mudou de lugar, para dentro de quem tem o que fazer com ela. A fronteira entre chamar e avisar é uma linha que se desloca, e quem oferece uma interface pode apresentar um estilo para fora e usar outro por dentro.

O fisco e os emissores têm uma tolerância que o teatro não tem: a mercadoria está no caminhão e só sai com a nota autorizada. Para esse passo, $D$ é o tempo que o motorista aceita esperar no pátio. Esta leitura é da aula.

## Um banco que trocou tudo, e contou o que melhorou
Nicola Dragoni e colegas relatam a troca do sistema de câmbio de um banco dinamarquês, o Danske Bank. A equipe escolheu que os serviços novos se integrassem por mensagens, sem coordenador, por ser um estilo assíncrono que separa os serviços por completo [@dragoni2017, p. 11].

Dois trechos do balanço merecem mais citação do que recebem. Repartir as funções em serviços **não ajudou muito a vazão**, porque os componentes continuavam muito ligados entre si; o que ajudou foi ter cópias e dividir a carga. E a combinação de fila com banco tornou o sistema consistente só depois de um tempo [@dragoni2017, p. 7]. Mensagem que não pode ser tratada vai para uma fila de erros, e **quem desenvolve é avisado** [@dragoni2017, p. 11]. A coluna da falha estava preenchida.

O texto foi escrito por gente ligada ao projeto, descreve o desenho e não publica medidas de antes e depois. Vale como registro de decisão, e não como prova de ganho.

## O pedido disfarçado de aviso
Um time adota eventos, publica `calcular frete` e fica lendo outra fila até aparecer `frete calculado`. A pessoa está na tela. O prazo é de segundos.

Conte as dependências. Antes, a compra precisava do serviço de frete. Agora precisa do serviço, da fila de ida, da fila de volta e de alguém que ligue a resposta ao pedido certo. As partes se multiplicam como antes, com mais fatores. O experimento de Shafabakhsh e colegas tinha essa forma, e os autores foram honestos em dizer que o cenário não aproveita o que a fila oferece [@shafabakhsh2020, p. 60].

O disfarce às vezes compensa. Uma fila na frente de um serviço que não aguenta picos protege esse serviço, mesmo com alguém esperando. O nome do ganho, porém, é **proteção contra pico**, e não independência. Quem escreve o nome certo no registro de decisão consegue saber depois se funcionou.

Há um segundo ganho possível, do lado de quem pede. Hohpe e Woolf tratam pedido e resposta por mensagens como padrão legítimo, com um canal para cada sentido. Se quem pediu fica parado à espera e cai, dificilmente retoma. Se uma parte separada lê as respostas, ele reinicia e continua [@hohpewoolf2003, p. 155-156]. Isso só funciona se estiver gravado a que compra cada resposta pertence.

Um teste rápido, da aula: desligue o serviço que recebe os avisos e tente comprar. Se a compra falha, você tem uma chamada, qualquer que seja o nome da biblioteca.

## A ordem volta pela janela
Soltar no tempo costuma vir com uma promessa implícita: os avisos podem ser atendidos por muitos leitores ao mesmo tempo. Aí aparece um passo que precisa de ordem.

Felipe Morais da Silva estudou isso em uma empresa brasileira de software tributário, em mestrado na UFRN. Parte dos cálculos era independente e podia correr em paralelo. Outra parte dependia do resultado anterior e tinha de ser processada uma por vez, por cliente. A dissertação compara dois jeitos de garantir a sequência e registra a regra geral: ordem se paga em vazão [@silva2024, p. 34].

A consequência para a nossa fórmula é direta. Se um cliente grande exige ordem, o $\mu$ que vale para ele é o de **um** leitor, por mais leitores que existam. A ressaca dele depois de uma queda é muito maior que a média do painel. Duas das 22 falhas de Zhou e colegas, além da primeira, também são de ordem [@zhou2021, p. 5 e 8].

## Decidir pelo produto antes de decidir pela tolerância
Outra confusão comum é tratar "qual fila comprar" como a decisão de arquitetura. A diferença entre produtos existe. Fernando Araújo comparou dois deles em uma arquitetura inspirada no Open Finance, no mestrado da UnB. Na mediana, um processou 1.923 transações por segundo e o outro 913 [@araujo2026, p. 30]. Um fator de dois importa para quem está perto do limite.

Ele não importa se a tolerância não foi perguntada. Nenhum dos dois produtos sabe que o ingresso tem de chegar três horas antes da sessão. O mesmo trabalho incluiu um grupo focal com profissionais para discutir se os números se aplicavam ao dia a dia deles, um passo que comparações de fornecedor raramente dão.

## Tudo verde, e ninguém atendido
Uma chamada que falha pinta o painel de vermelho. Uma fila que cresce mantém tudo verde: o site responde, a fila aceita, o leitor lê. Hohpe descreve essa cena como um sistema tecnicamente em pé que já não atende o que as pessoas esperavam [@hohpe2024b].

O conserto é medir o que a pessoa sente. Troque "tamanho da fila" por **idade do aviso mais antigo**, e compare com a tolerância escrita. Quinhentos avisos podem ser dois segundos de trabalho ou duas horas. A idade não tem essa ambiguidade. O alarme deve tocar bem antes de $D$, com tempo para alguém agir.

## Quem paga quando a espera muda de lugar
Avisar em vez de chamar quase sempre melhora o número da casa. A tela ficou rápida. O que aconteceu com a espera? Parte dela sumiu de verdade. Parte foi empurrada para quem comprou, que agora confere o e-mail, atualiza a página e liga para perguntar.

No Brasil, a espera já foi parar na Justiça. Municípios limitaram por lei o tempo em fila de banco, em geral entre 15 e 40 minutos. Em 2024, o Superior Tribunal de Justiça decidiu que passar desse limite **não gera sozinho** o direito a indenização por dano moral: é preciso mostrar o dano no caso concreto [@stj2024]. O julgamento trata de agência bancária, e não de sistemas. Mostra como é difícil cobrar pelo tempo dos outros, e por que ele some das planilhas de arquitetura.

Há quem perca mais. Quem compra pelo celular emprestado não volta para consultar o recibo. Quem não usa e-mail não recebe o aviso. Quem trabalha por turno não atende às 14h o telefonema que resolveria o problema. Um passo que na chamada se resolvia **com a pessoa presente** passa a exigir que ela tenha aparelho, tempo e crédito depois. Ao desenhar o aviso, escolha pelo menos dois caminhos para a notícia chegar, e um deles sem tela.

## Quando não usar avisos
- **Um time, um programa, um banco.** Uma função e uma transação resolvem, com menos peças. Veja [aula:chamardireto].
- **A resposta é o produto.** Consultar saldo, buscar um endereço, calcular um preço na tela.
- **Ninguém vai cuidar da fila.** Sem responsável com nome, o aviso parado será descoberto por um cliente.
- **A tolerância é menor que $\rho d$.** O teorema diz que a fila vai piorar o que você quer melhorar, a menos que tenha validade e um segundo caminho.

::: limite O que esta aula não encontrou
Não encontramos estudo que acompanhe a mesma organização antes e depois da troca, com grupo de comparação. Os casos do PagerDuty e da Brevo são contados pelas próprias empresas, com interesse em mostrar controle. Eles servem para entender o mecanismo. Não servem para estimar com que frequência ele acontece.
:::

# agora
## Trinta minutos para decidir um passo, com quem espera na sala
Leve um fluxo real, uma folha e três pessoas: quem cuida do código, quem recebe o aviso e quem atende o cliente.

1. **Liste os passos** que a ação dispara. Todos, inclusive o registro de auditoria.
2. **Escreva a tolerância** de cada um em minutos. Quem atende o cliente fala primeiro.
3. **Marque quem precisa estar de pé** para a tela dizer "recebemos". Inclua a fila.
4. **Escolha o pior caso plausível**: uma queda de quantos minutos já aconteceu aqui?
5. **Faça a conta** $\rho\, d$ para cada aviso e compare com a tolerância.
6. **Preencha a linha da falha**: saída, responsável, prazo e como a pessoa fica sabendo.
7. **Escreva a frase da tela** para cada um dos três verbos.

O resultado cabe em uma tabela, e ela entra no registro da decisão.

| Passo | Tolera | Escolha | Queda de 30 min, $\rho = 0{,}6$ | Se falhar |
|---|---|---|---|---|
| Reservar lugar | 1 s | Chamar | A venda para, e a tela diz por quê | Outro lugar |
| E-mail | 60 min | Avisar | Atrasa até 30 min: cabe | Ingresso na conta |
| Pontos | 3 dias | Avisar | Atrasa até 30 min: cabe | Time de fidelidade |
| Vaga do estacionamento | 10 min | Avisar com validade | 18 min > 10: não cabe sem validade | Mensagem com outro estacionamento |

Os números são do teatro fictício. A última linha é a que rende a reunião.

## Exercícios
::: exercicio 1. Qual é a tolerância?
Uma clínica fictícia marca exames pela internet. Ao confirmar um horário, o sistema: (a) bloqueia o horário na agenda; (b) envia o preparo do exame, que exige jejum de 12 horas; (c) atualiza o painel de ocupação da diretoria. Dê a tolerância de cada passo e diga se é chamada ou aviso. O exame é amanhã às 8h, e são 19h.
:::

::: solucao
(a) Chamada. O horário é único, e a pessoa precisa saber se conseguiu.

(b) Aviso com prazo, e o prazo é **1 hora**: o jejum começa às 20h. Se o exame fosse na semana seguinte, a tolerância seria de dias. A mesma mensagem tem tolerâncias diferentes conforme a data, então o prazo deve viajar **dentro** dela. Uma saída melhor é mostrar o preparo já na tela de confirmação e deixar a mensagem como reforço: a informação que não pode atrasar sai do caminho que atrasa.

(c) Aviso. Tolera até a próxima reunião da diretoria. Se ninguém souber dizer quando é, pergunte se o painel é usado.
:::

::: exercicio 2. Faixa em vez de número
Uma compra chama quatro serviços, com 99,5%, 99,5%, 99% e 98%. Dê a faixa possível para a compra sem supor nada sobre a dependência. Depois diga quanto a compra ganha se o último virar aviso gravado na mesma transação.
:::

::: solucao
Por baixo: $1 - (0{,}005 + 0{,}005 + 0{,}01 + 0{,}02) = 96\%$. Por cima: 98%, o menor deles. O produto é 96,05%, colado no limite de baixo.

Sem o último, a faixa vai de $1 - 0{,}02 = 98\%$ a 99%. O ganho garantido é zero, porque 98% aparece nas duas faixas; o ganho com falhas independentes é de 96,05% para 98,01%, perto de 2 pontos. A resposta honesta diz as duas coisas.
:::

::: exercicio 3. A folga que falta
O leitor de uma fila trabalha a 80% da capacidade. A maior queda dos últimos dois anos durou 45 minutos, e a tolerância combinada é de 30. (a) A fila deixa menos gente fora do prazo que uma chamada? (b) Que uso da capacidade faria a resposta mudar? (c) Quanto tempo dura a ressaca nos dois casos?
:::

::: solucao
(a) $\rho d = 0{,}8 \times 45 = 36 > 30$. Não: a fila deixa $\lambda \times 15/0{,}2 = 75\lambda$ avisos fora do prazo, contra $45\lambda$ chamadas recusadas.

(b) É preciso $\rho < D/d = 30/45 \approx 0{,}667$. Com a mesma chegada, a capacidade tem de crescer $0{,}8/0{,}667 = 1{,}2$ vez, ou seja, 20%.

(c) A 80%, $45/0{,}2 = 225$ minutos. A 66,7%, 135 minutos. Vinte por cento a mais de capacidade cortam a ressaca em 40%.
:::

::: exercicio 4. Conserte a tela
Depois do clique em comprar, a tela diz: "Compra realizada com sucesso! Em instantes você receberá seu ingresso." O lugar é reservado por chamada, e o ingresso sai por fila com tolerância de 1 hora. Reescreva, e escreva também a mensagem para quando o envio falhar.
:::

::: solucao
"O lugar 14 é seu. O ingresso chega em ana@exemplo.com até as 16h10. Se não chegar, ele estará em **Meus ingressos** a partir desse horário. Pedido 3381."

A primeira frase usa o verbo "decidimos" e é verdadeira. A segunda promete um horário, e não "instantes". A terceira dá o que fazer sem telefonar. O número do pedido permite perguntar.

Na falha: "Não conseguimos enviar o ingresso do lugar 14 para ana@exemplo.com. O lugar continua seu. Abra o ingresso em **Meus ingressos** ou retire na bilheteria com um documento." Diga primeiro o que **não** mudou. Quem lê "não conseguimos" pensa que perdeu a cadeira.
:::

::: exercicio 5. Quanto aviso falta
Uma fila tem $\lambda = 20$ e $\mu = 25$ avisos por minuto. Ela fica parada 10 minutos, e a tolerância é de 4. (a) Sem validade, quantos passam do prazo? (b) Com validade de 4 minutos? (c) Mostre que, para qualquer $\rho$, a razão entre os dois números é $1/(1-\rho)$ e explique com palavras.
:::

::: solucao
(a) $\rho = 0{,}8$, e $20 \times 6/0{,}2 = 600$. (b) $20 \times 6 = 120$. (c) $\frac{\lambda(d-D)/(1-\rho)}{\lambda(d-D)} = \frac{1}{1-\rho}$, aqui 5.

Sem validade, o leitor gasta a volta atendendo avisos que já não servem, e com isso atrasa os que ainda serviriam. Cada vencido atendido faz novas vítimas. Quanto menor a folga, mais tempo dura a corrente.
:::

## Um caso de qualificação: a farmácia comunitária e o estoque
::: exercicio Decida com dados que discordam
A rede fictícia Raiz de Minas tem 40 farmácias. O site vende para retirada na loja em 1 hora. Hoje, ao comprar, o site **chama** o sistema de estoque da loja. A diretoria quer trocar por evento, para "parar de perder venda". Você recebeu cinco fatos.

1. O sistema de estoque responde em 99,2% das vezes. O site, sozinho, em 99,9%.
2. As quedas do estoque são locais: uma loja perde a internet por, em média, 25 minutos.
3. O time de dados mediu que 1,5% das compras confirmadas terminam em "produto em falta", **mesmo com a chamada**.
4. O atendimento diz que são 6%. Eles contam as ligações de reclamação.
5. Um terço das vendas do site é de remédio de uso contínuo. A responsável técnica pede que esse grupo nunca seja confirmado sem checagem.

Proponha uma decisão, diga que dado falta e defenda o que faria com o fato 5.
:::

::: solucao
**Primeiro, os dados.** Os fatos 3 e 4 parecem se contradizer e podem ser os dois verdadeiros. Um divide faltas por compras; o outro pode dividir ligações sobre falta por ligações. Peça numerador e denominador. Enquanto não vierem, trabalhe com 1,5% e teste a decisão com 6%.

O fato 3 traz a surpresa: a chamada **já mente** 1,5% das vezes. O sistema diz que há produto e a prateleira não tem. A chamada garante a resposta do computador da loja, e não a do balcão. Então a comparação justa não é "certeza contra palpite". É palpite de 1,5% contra palpite de $r$ um pouco maior.

**O que se ganha com o evento.** Até 0,8% das vendas, as que hoje falham quando a loja está fora do ar.

**O que se arrisca.** Durante uma queda de 25 minutos, o site venderia com base no último estoque conhecido. A retirada é em 1 hora, então o aviso ainda chega a tempo se a loja tiver folga: com $\rho = 0{,}5$, $\rho d = 12{,}5$ minutos, bem abaixo dos 60. A fila cabe na tolerância.

**Uma decisão defensável.** Manter a chamada como caminho normal. Quando ela falhar, não recusar: aceitar com a frase "Recebemos seu pedido. A loja confirma até as 15h20", e avisar a pessoa nos dois casos. Isso não é confirmar no escuro, é usar o primeiro verbo. Para o uso contínuo, a checagem continua obrigatória: sem resposta da loja, o site oferece a unidade mais próxima que respondeu.

**Por que o fato 5 não entra na conta de margem.** A fórmula $r^* = qV/(qV + A)$ mede o ganho da rede. Quem fica sem o remédio paga um $A$ que não está na planilha e que não aceitou. Quando o dano cai sobre quem não escolheu, a restrição vem antes da otimização.

**Outra decisão defensável** é trocar tudo por eventos com estoque de segurança: o site só vende o que tem três ou mais unidades. É a reserva folgada de Helland e Campbell [@helland2009, p. 9]. Perde vendas dos itens raros e dispensa a chamada.

**Critérios de correção.** (a) Pergunta pelo denominador dos fatos 3 e 4. (b) Percebe que a chamada também erra. (c) Calcula o ganho máximo de 0,8% em vez de repetir "parar de perder venda". (d) Compara $\rho d$ com a tolerância. (e) Trata o fato 5 como restrição, com alternativa para a pessoa. (f) Escreve a frase da tela. (g) Diz o que faria mudar de ideia: por exemplo, quedas de duas horas, ou $r$ medido acima de 5% durante quedas. Uma resposta que escolhe "eventos" ou "API" sem (b) e (d) não passa, mesmo bem escrita.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em que minuto as pessoas deixam de esperar um aviso e procuram a empresa, e isso muda com o tipo de recibo?

**Método.** Escolha uma mensagem de baixo risco, como o comprovante de inscrição em um curso livre. Sorteie duas telas: uma com "em instantes" e outra com horário prometido e lugar para consultar. Não atrase ninguém de propósito: use os atrasos que já acontecem. Registre a hora do pedido, a da entrega e a do primeiro contato.

**Análise.** Curva de sobrevivência do tempo até o contato, com as entregas tratadas como censura, e comparação entre as duas telas. Calcule antes o tamanho da amostra para a diferença que importaria.

**Ameaças.** Quem recebe cedo nunca revela a própria tolerância. Atrasos naturais acontecem no pico, quando o público é outro. Quem desiste em silêncio não aparece: combine com uma pergunta curta uma semana depois. Peça aprovação ética e diga às pessoas que a tela está em teste.

**O que mudaria.** Se as duas curvas forem iguais, o recibo caprichado é enfeite, e o esforço deve ir para a folga do leitor.

# lembrar
## O que está firme, o que é costume e o que é aposta
**Demonstrado.** A faixa da chamada em série. A conta da queda que vira atraso, com a virada em $D = \rho d$. A vantagem da validade. São teoremas de modelos simples, e valem dentro das hipóteses deles.

**Medido, com limites.** Pessoas toleram melhor a espera com progresso visível e julgam pior o esforço que termina mal. Depurar fica mais demorado com mais serviços envolvidos, em relatos de um grupo pequeno. Uma fila perde para a chamada quando sobra capacidade e ganha quando falta, em um experimento.

**Costume.** "Eventos são mais modernos." "Síncrono é ruim." A frase que circula em textos acadêmicos, de que chamadas são prejudiciais pelo efeito multiplicativo da queda [@zhou2021, p. 2], é verdadeira sobre a multiplicação e silenciosa sobre a ressaca.

## O debate: chamada por padrão ou aviso por padrão?
::: debate Dois conselhos de gente séria
**Aviso por padrão.** Treynor e colegas aconselham dependências assíncronas onde for possível, e admitem que isso complica código e infraestrutura [@treynor2017, p. 62]. Quem escreve é uma empresa com metas de quatro noves e equipes de plantão.

**Chamada por padrão.** Shafabakhsh e colegas concluem que a escolha segue o que a função exige, e que a tela que espera resposta combina com a chamada [@shafabakhsh2020, p. 60 e 61]. Laigner e colegas mostram gente se afogando em ordem, formato e auditoria de eventos [@laigner2024].

**Em que condição cada lado tem razão.** O primeiro conselho supõe folga para absorver a ressaca, alguém que vigie a idade da fila e gente capaz de seguir um fluxo espalhado. Com isso, tornar uma dependência não crítica vale muito. Sem isso, o time troca um erro visível por um atraso invisível. A posição desta aula: comece pela chamada quando a pessoa está esperando, e **promova a aviso** um passo de cada vez, com tolerância, responsável e folga escritos.
:::

## Problemas em aberto
::: aberto Dar ao aviso a visibilidade que a chamada tem
Laigner e colegas encontraram dificuldade persistente para auditar fluxos de eventos e concluem que as ferramentas correntes não atendem bem quem desenvolve [@laigner2024, p. 1]. **Como investigar:** sortear equipes entre dois modos de ver o mesmo fluxo e medir o tempo para responder "onde está o pedido 3381?". **Dado:** registros de execução de um sistema de teste aberto. **Ameaça:** sistema de laboratório é menor e mais limpo que o real.
:::

::: aberto Medir a disponibilidade de um processo, e não de uma interface
A fila aceita e a API responde, enquanto o ingresso não chega. Uma medida útil seria a parte dos pedidos **concluídos dentro da tolerância**. Não encontramos nesta busca uma definição aceita para processos com tolerâncias diferentes por passo. **Como investigar:** definir a medida, aplicá-la a incidentes públicos com números e ver se a ordem de gravidade muda. **Ameaça:** poucos relatos publicam o atraso por mensagem.
:::

## Leve isto para a segunda-feira
1. Pergunte a tolerância em minutos, e a quem espera.
2. Some as indisponibilidades de tudo o que é chamado. Se passou da meta, promova um passo a aviso.
3. Para cada aviso, compare a tolerância com $\rho$ vezes a pior queda. Se não couber, compre folga ou ponha validade.
4. Confira se a fila virou porteira. Sem ela, a tela ainda consegue dizer "recebemos"?
5. Use três verbos diferentes na tela: recebemos, decidimos, terminamos.
6. Preencha a coluna da falha antes de publicar o primeiro aviso.

**O que mudaria esta aula.** Um estudo com organizações reais que acompanhasse incidentes, atrasos e reclamações antes e depois da troca. Ou a evidência de que as pessoas não distinguem os três verbos. Até lá, o critério é a tolerância, e ela se pergunta a quem espera.
