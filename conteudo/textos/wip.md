# ideia
## O limite é a definição, e o cartão é só um jeito de cumpri-lo
A engenharia de produção discutiu por vinte anos o que torna um sistema "puxado". Uns diziam que era usar cartões. Outros, que era produzir só depois do pedido do cliente. Wallace Hopp e Mark Spearman, que ensinavam o assunto, cansaram da confusão nas próprias turmas e escreveram uma resposta seca. Um sistema é **puxado** quando limita de forma explícita a quantidade de trabalho que pode estar em andamento. Se não há limite explícito, é **empurrado**, mesmo que use cartões e trabalhe por encomenda [@hopp2004].

A palavra que pesa é "explícito". Todo lugar tem um limite: uma hora a mesa enche, a chefia se assusta e manda parar. Os autores notam que esse limite implícito é grande e chega tarde, quando a quantidade já saiu do controle [@hopp2004]. Combinar o número antes é o que muda.

::: definicao Limite de trabalho em andamento, nesta aula
Um número inteiro $w$, combinado antes, e uma regra: enquanto houver $w$ itens começados e não terminados, nenhum outro começa. A regra tem quatro partes. **O que conta** (de que ponto até que ponto). **Quanto** ($w$). **Quem autoriza a exceção**, e quantas. **O que a pessoa faz** quando não pode começar nada.
:::

Sem a primeira parte, o limite tem porta dos fundos, como na sexta-feira de Omar. Sem a terceira, dura até a primeira urgência. Sem a quarta, vira castigo para quem terminou cedo. O guia de 2025 cobre as três primeiras: define andamento como tudo entre o começo e o fim, manda controlar a quantidade e pede que as exceções aceitas estejam por escrito [@guide2025].

A distinção também desfaz uma falsa oposição. O planejamento por computador, símbolo do sistema empurrado, já conhecia em 1970 uma versão da ideia: controlar a entrada pela saída, para que a fila não crescesse. Hopp e Spearman a citam para mostrar que um programa de planejamento com teto de itens abertos vira um sistema puxado, e que um painel de cartões sem teto não é [@hopp2004]. A ferramenta não decide de que lado você está. Uma planilha com a frase "no máximo seis" puxa. Um quadro caro, com colunas coloridas e nenhum número, empurra.

## Por que controlar a quantidade, se o que se quer é velocidade
Helena poderia tentar outro caminho: aceitar no máximo quatro pedidos por semana. É o controle pela **taxa** de entrada. Parece equivalente e não é.

Para acertar a taxa, é preciso conhecer a capacidade, e ninguém enxerga a capacidade. Ela depende de férias, de pedidos tortos, de imprevistos. A quantidade aberta, ao contrário, está no quadro e se conta com o dedo. Hopp e Spearman tratam essa diferença como um benefício central do limite: um sistema que controla a quantidade aguenta muito melhor um erro de regulagem [@hopp2004].

::: exemplo Dois erros na mesma equipe
A equipe da biblioteca entrega, no melhor caso, 0,8 item por dia: quatro pessoas, cinco dias de trabalho por item.

**Erro na taxa.** Alguém estima mal e aceita 0,84 por dia, 5% a mais. Sobram 0,04 item por dia. Em 250 dias úteis, a pilha tem 10 itens a mais. No ano seguinte, 20. Nada a detém.

**Erro no limite.** Alguém põe 9 em vez de 6, 50% a mais. Pela conta da próxima parte, o tempo por item vai de 8,2 para 11,3 dias, e para aí. O erro é dez vezes maior, e o estrago tem teto.
:::

Daí sai um conselho de vida prática. Você não precisa acertar o limite. Precisa **ter** um e corrigi-lo olhando. Uma equipe que passa dois meses discutindo se o número é 5 ou 7 já perdeu mais do que a diferença entre eles.

## Um limite para tudo ou um para cada etapa
O limite da aula vale para o quadro inteiro. O cartão da Toyota vale para cada par de etapas. A escolha tem nome na literatura: limite único, chamado CONWIP, e limite por etapa, o kanban clássico.

A teoria favorece o primeiro. Com o mesmo número de itens, a linha sem bloqueio interno entrega mais, porque uma etapa rápida não precisa parar quando a vizinha está cheia; e um resultado citado por Hopp e Spearman aponta o limite único como a melhor estrutura quando se quer o máximo de entregas para uma quantidade limitada [@hopp2004]. Simulamos uma linha de três etapas iguais, com durações muito variáveis, para ver o tamanho da diferença. Os números são da aula.

| Regra | Itens em andamento, em média | Entregas por dia | Dias por item |
|---|---|---|---|
| No máximo 2 em cada etapa | 4,5 | 0,67 | 6,8 |
| No máximo 6 no total | 6,0 | 0,75 | 8,0 |
| No máximo 4 no total | 4,0 | 0,67 | 6,0 |

Compare a primeira linha com a terceira. As entregas são as mesmas, e o limite único consegue isso com menos itens e menos dias.

Então a questão está resolvida? Não. Stella Bachega, em tese na Universidade Federal de São Carlos, simulou uma fábrica brasileira do setor automobilístico com três sistemas. No caso real da empresa, o limite por etapa e uma mistura dos dois foram melhores que o limite único. Quando os tempos variavam mais, o limite por etapa deixou menos itens parados no meio, e o único teve o pior resultado. Com muitos gargalos, a ordem se inverteu [@bachega2013, p. 150 e 154].

As duas coisas são compatíveis. O resultado teórico supõe uma medida, entregas por item em andamento, e uma linha simplificada. A fábrica tinha várias medidas e outra estrutura. Para uma equipe de escritório, o que decide é uma pergunta menos técnica: **as pessoas podem trabalhar em mais de uma etapa?** Se todas podem, um limite único é menor e mais claro. Se só Bianca revisa, a fila dela cresce escondida dentro do limite geral, e a etapa precisa do próprio número. O caso da etapa que manda no todo é de [aula:restricao].

## Quatro vizinhos que não são o limite
- **Capacidade.** Quanto a equipe consegue entregar. O limite não a aumenta. Ele evita que ela se gaste em troca e em espera.
- **Prioridade.** Qual item vem primeiro. O limite obriga a escolher, e não diz qual escolher. Para isso, veja [aula:atrasocusto].
- **Tamanho do item.** Um limite de 6 com itens de um mês é mais pesado que um de 12 com itens de dois dias. Cortar itens costuma render mais do que baixar o número.
- **Meta da sprint.** O Scrum limita o que entra em um período. É um limite por tempo, e nada impede que os oito itens do período estejam todos abertos na quarta-feira.

## O que o limite mostra quando incomoda
Existe uma segunda razão para limitar, mais antiga que as contas. Na Toyota, o estoque entre etapas era comparado à água de um rio, que cobre as pedras. Baixar a água um pouco faz aparecer uma pedra: uma máquina que quebra, um preparo demorado, um material que chega errado. Conserta-se a pedra e baixa-se de novo. O limite serve para descobrir problemas, e só depois para ir mais rápido [@hopp2004].

Marvin Lieberman e Lieven Demeester testaram a ideia com dados de 52 empresas japonesas do setor automobilístico. Em média, cada 10% de redução no estoque foi seguido, cerca de um ano depois, por 1% de aumento na produtividade. A média esconde o mais interessante. Nas empresas ligadas à Toyota, o efeito veio antes. Nos fornecedores próximos da Nissan, não apareceu [@lieberman1999].

O dado combina com a metáfora e a corrige. Baixar a água não conserta pedra nenhuma. Quem baixou e não consertou ficou só com menos água. Para a equipe da biblioteca, a pergunta depois de adotar o limite 6 é: **o que travou a equipe esta semana, e o que mudou por causa disso?** Se nada muda, o limite virou só um incômodo.

# imagine
## O que os doze livros mostram e o que escondem
**Onde acerta.** Ler doze livros em paralelo dá a sensação de avançar em todos. A leitura do dia é real. O que falta é o fim, e só o fim serve para alguma coisa quando alguém espera o livro para devolver.

**Onde engana.** Na estante, os doze livros são seus. Atrasar um não prejudica ninguém. No trabalho, cada item aberto pertence a uma pessoa que espera, e a ordem em que você lê decide quem espera mais. O limite é também uma decisão sobre gente.

**O que esconde.** Trocar de livro parece de graça. Quem lê sabe que não é: ao voltar, relê uma página para se lembrar de quem era quem. Esse custo existe no trabalho e é o assunto de [aula:multitarefa]. As contas desta aula o deixam de fora de propósito. Mesmo que trocar não custasse nada, abrir demais já seria ruim, e um argumento que não depende dessa medida convence mais gente.

Há ainda um caso em que ler vários ao mesmo tempo é o certo. Se um dos doze é um dicionário de duas mil páginas e os outros são contos, terminar o dicionário primeiro faz onze pessoas esperarem por ele. A parte sobre a fila que muda de lugar volta a esse ponto, com números.

# preveja
## Trabalhar em paralelo não adianta nem o último
A intuição de Helena tem um defeito que se pode provar. Ela imagina uma troca: os primeiros demoram mais, e em compensação os últimos saem antes. Para uma pessoa sozinha, a compensação não existe.

::: teorema Fazer em sequência nunca atrasa ninguém
Uma pessoa tem $n$ itens disponíveis desde o começo, com durações $p_1, \dots, p_n$, e alterna entre eles do jeito que quiser. Existe uma ordem de fazer um de cada vez, até o fim, em que **todo** item termina no mesmo dia ou antes.
:::
::: demonstracao
Numere os itens pela ordem em que terminaram no plano alternado, e seja $C_j$ o momento em que o $j$-ésimo terminou. Até $C_j$, a pessoa completou os itens $1, \dots, j$. Ela trabalhou neles, portanto, ao menos $p_1 + \dots + p_j$. Logo $C_j \ge p_1 + \dots + p_j$.

Agora faça um de cada vez, na mesma ordem. O $j$-ésimo termina em $p_1 + \dots + p_j$, que é no máximo $C_j$. Isso vale para todo $j$.
:::

Dois itens de dez dias mostram o tamanho do efeito. Alternando um dia para cada um, terminam no 19º e no 20º dia. Em sequência, no 10º e no 20º. O segundo não perdeu nada. O primeiro ganhou nove dias. O exemplo é de Decio Coviello, Andrea Ichino e Nicola Persico, que o usam para abrir um estudo sobre juízes [@coviello2010, p. 2].

O teorema tem três hipóteses, e cada uma avisa onde ele falha. Uma pessoa: com várias, quem ficar sem item próprio pode ficar parado. Tudo disponível desde o começo: se algo urgente chega no meio, interromper pode valer a pena. E ninguém trava: um bloqueio muda tudo, como a próxima parte mostra.

## Em Milão, um sorteio respondeu o que a opinião não respondia
Mostrar que equipes com menos itens abertos entregam antes não prova que o limite causa a rapidez. Talvez as equipes boas façam as duas coisas. Para separar, seria preciso que alguém sorteasse a quantidade de trabalho paralelo.

Na justiça do trabalho de Milão, quase aconteceu. As causas são distribuídas por sorteio. E uma regra manda fazer a primeira audiência em até 60 dias. Quando o sorteio junta, por acaso, muitos casos perto dos 60 dias, a juíza ou o juiz é obrigado a abrir mais processos ao mesmo tempo, queira ou não. Coviello e colegas usaram esse empurrão, em dados de seis anos, com 21 magistradas e magistrados que recebiam carga cheia e comparável [@coviello2010, p. 3-6].

O resultado: abrir dez processos a menos no trimestre, cerca de 8%, encurtou a duração média dos casos recebidos em 8,6 dias, ou 3%. Para conseguir o mesmo com esforço, seriam precisas cerca de 15 audiências a mais por trimestre [@coviello2010, p. 24].

A diferença entre pessoas era enorme. Com cargas parecidas, uma levava 398 dias, em média, e outra, 178 [@coviello2010, p. 6].

::: limite O que três por cento querem dizer
O efeito é real, foi medido com um desenho forte e é **modesto**. Quem promete cortar prazos pela metade com um limite está falando de outra coisa, em geral de uma equipe que estava muito além do ponto de saturação. O estudo é de um tribunal, com um tipo de causa, e vale para o entorno da carga que aquelas pessoas tinham. Quando os autores deixam de descontar o esforço, o efeito diminui e perde precisão, porque quem recebe mais trabalho também se esforça mais [@coviello2010, p. 26].
:::

## Por que todo mundo abre demais, mesmo sabendo
Se terminar antes é melhor para todos, por que ninguém faz? Os mesmos autores propõem uma explicação que não acusa ninguém de desorganização. Cada parte em um processo pressiona para que o **seu** caso ande. Atender a uma dessas pressões ajuda aquela pessoa e atrasa um pouco todas as outras, que não estão na sala. Somadas, as pressões levam a abrir tudo [@coviello2010, p. 2-3].

A economia tem um modelo de 1969 para isso. Pinhas Naor estudou uma fila em que cada pessoa decide se entra, e mostrou que a decisão de cada uma, sensata, pode levar a uma fila maior do que a melhor para o conjunto; uma cobrança na entrada pode corrigir [@naor1969]. Refizemos a conta com números simples.

Uma pessoa atende um pedido por dia, em média, e chegam 0,9 por dia, ao acaso. Cada pedido pronto vale, para quem pediu, o mesmo que dez dias de espera. Quem chega e encontra menos de dez na frente entra: ainda sai ganhando. Só que cada um que entra empurra todos os que vêm depois, e essa conta ele não vê.

```svg alt="Curva do ganho coletivo por tamanho máximo da fila. Ela sobe até 4 e depois cai. Um ponto verde marca 4 e um vermelho marca 10, mais baixo" legenda="No ponto verde, o grupo ganha o máximo. No vermelho, cada pessoa que chega ainda acha que vale a pena entrar. A distância entre os dois é o que um limite combinado pode recuperar."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">O bom para cada um passa do bom para todos</text><path d="M36 44V226H384" stroke="#94a3b8" stroke-width="2" fill="none"/><polyline points="60,115 84,86 108,77 132,76 156,79 180,83 204,88 228,94 252,101 276,107 300,113 324,120 348,126 372,132" fill="none" stroke="#6aaeff" stroke-width="3.5"/><path d="M132 76V226" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><circle cx="132" cy="76" r="7" fill="#34d399"/><text x="132" y="246" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">4</text><path d="M276 107V226" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><circle cx="276" cy="107" r="7" fill="#fb8b8b"/><text x="276" y="246" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">10</text><text x="142" y="163.6" font-size="15" fill="#34d399" text-anchor="start">melhor para</text><text x="142" y="184.4" font-size="15" fill="#34d399" text-anchor="start">o conjunto</text><text x="286" y="163.6" font-size="15" fill="#fb8b8b" text-anchor="start">cada pessoa</text><text x="286" y="184.4" font-size="15" fill="#fb8b8b" text-anchor="start">para de entrar</text><text x="44" y="50" font-size="15" fill="#a9b7c6" text-anchor="start">ganho do grupo por dia</text><text x="200" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">tamanho máximo da fila</text><text x="200" y="290" font-size="15" fill="#e6edf3" text-anchor="middle">Quem entra não paga a espera que causa.</text></svg>
```

O melhor para o grupo é parar de aceitar em 4. Ali o ganho conjunto é de 5,8 por dia. Com todos decidindo por si, a fila vai até 10, e o ganho cai para 4,6. A diferença de 20% não é culpa de ninguém em particular.

Repare no preço do limite 4: 16% dos pedidos encontram a porta fechada, contra 5% no outro caso. O ganho coletivo é maior **e** mais gente ouve um não. As duas frases precisam ser ditas juntas.

É por isso que pedir "disciplina" costuma falhar. O pedido de uma diretora é razoável. O problema está na soma, e a soma só aparece para quem cuida do quadro. Um limite escrito tira de Yara o peso de recusar em nome próprio: quem diz "ainda não" é o acordo.

# rodar
## Uma fórmula que cabe em um guardanapo e refaz a simulação
A primeira passada trouxe números de simulação: com imprevistos, limite 4 entrega 552 itens em mil dias, limite 6 entrega 733. De onde eles vêm? Dá para prever cada um sem sortear nada.

Pense em um dia qualquer. Há $w$ itens abertos. Cada um está livre com chance $p$ (aqui, 0,7) e travado no resto. O número de itens livres hoje, $N_w$, segue a distribuição binomial. As $c$ pessoas (aqui, 4) cuidam de um item livre cada. Então trabalham $\min(c, N_w)$ pessoas. Se um item pede em média $s$ dias de trabalho (aqui, 5), as entregas por dia são:

$$ X(w) = \frac{E[\min(c, N_w)]}{s} $$

E o tempo por item é a quantidade aberta dividida pelas entregas, $T(w) = w / X(w)$. Essa divisão é a lei de Little, provada em [aula:littleproc]; aqui ela entra como ferramenta.

| Limite | Entregas em 1.000 dias, pela fórmula | Na primeira passada | Dias por item, pela fórmula | Na primeira passada |
|---|---|---|---|---|
| 4 | 560 | 552 | 7,1 | 7,2 |
| 6 | 732 | 733 | 8,2 | 8,1 |
| 8 | 786 | 784 | 10,2 | 10,2 |
| 16 | 800 | 830 | 20,0 | 19,2 |

As três primeiras linhas batem. A última, não: 830 é mais do que quatro pessoas conseguem, em média, com itens de cinco dias. Repetimos a simulação com 300 sorteios. A média foi 799, e o maior resultado, 831. A primeira passada mostrou **um** sorteio, e ele foi dos mais felizes. A conclusão sobrevive e fica mais forte: de 8 para 16, o ganho esperado é de 14 itens, e não de 46.

::: limite Uma simulação é uma amostra
Um único sorteio serve para entender o mecanismo, e não para comparar números próximos. Com limite 6, os 300 sorteios ficaram entre 695 e 762. Quando um relatório trouxer uma simulação, pergunte quantas vezes ela foi repetida e qual foi a faixa.
:::

```svg alt="Gráfico com duas curvas. A de entregas sobe até perto do limite 6 e fica plana. A de dias por item é plana até 4 e depois sobe sem parar. Uma faixa verde marca o trecho de 5 a 8" legenda="A linha cheia são as entregas em 1.000 dias, de 140 a 800. A tracejada são os dias por item, de 7 a 20. As duas têm escalas próprias: compare as formas. Na faixa verde, uma ainda sobe e a outra ainda não disparou."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Depois do joelho, só o prazo sobe</text><rect x="142" y="44" width="62" height="166" fill="#1b3a30"/><path d="M40 40V210H384" stroke="#94a3b8" stroke-width="2" fill="none"/><polyline points="40,210 60,185 81,160 102,134 122,109 142,90 163,78 184,72 204,69 224,67 245,66 266,66 286,66 306,66 327,66 348,66 368,66" fill="none" stroke="#6aaeff" stroke-width="3.5"/><polyline points="60,159 81,159 102,159 122,159 142,156 163,151 184,144 204,137 224,128 245,120 266,111 286,102 306,93 327,84 348,75 368,66" fill="none" stroke="#facc15" stroke-width="3.5" stroke-dasharray="8 4"/><text x="122.0" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="204.0" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="286.0" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><text x="368.0" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">16</text><text x="212" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">limite de itens abertos</text><text x="318" y="58" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">entregas</text><text x="318" y="134" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">dias por item</text><text x="174" y="202" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">joelho</text><text x="200" y="282" font-size="15" fill="#e6edf3" text-anchor="middle">As entregas param em 800; o prazo não para.</text><text x="200" y="304" font-size="15" fill="#a9b7c6" text-anchor="middle">4 pessoas, 30% de chance de travar</text></svg>
```

## A vaga extra vale cada vez menos, e isso se prova
A primeira passada pediu para comparar cada limite com o anterior. Há um motivo para o ganho sempre encolher.

::: teorema Rendimento decrescente do limite
No modelo acima, a vaga de número $w+1$ acrescenta às entregas de cada dia
$$ X(w+1) - X(w) = \frac{p}{s}\, \Pr[N_w \le c-1], $$
e esse acréscimo nunca aumenta quando $w$ cresce.
:::
::: demonstracao
Acrescente um item aos $w$. Ele muda o número de pessoas trabalhando só quando duas coisas acontecem juntas: o item novo está livre, com chance $p$, e sobra ao menos uma pessoa, ou seja, $N_w \le c-1$. As duas são independentes. Nesse caso, uma pessoa a mais trabalha, e rende $1/s$ item. Daí a fórmula.

Agora, $N_{w+1}$ é $N_w$ mais um número que vale 0 ou 1. Logo $N_{w+1} \ge N_w$ sempre, e a chance de $N_{w+1} \le c-1$ é no máximo a de $N_w \le c-1$.
:::

A frase da prova é mais útil que a fórmula. **Um item a mais só ajuda no dia em que ele está livre e alguém está sem nada para fazer.** Com 4 itens e 4 pessoas, isso acontece muito, porque quase todo dia algo trava. Com 9, quase nunca.

```svg alt="Barras que caem: a quarta vaga rende 140 entregas, a quinta 106, a sexta 66, a sétima 36, a oitava 18, a nona 8, a décima 4 e a décima primeira 2" legenda="Leia cada barra como a pergunta: se eu abrir só mais esta vaga, quantas entregas ganho em 1.000 dias? O custo de cada vaga é quase igual, um item a mais esperando. O ganho encolhe depressa."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Cada vaga nova rende menos que a anterior</text><rect x="22" y="59" width="34" height="147" rx="4" fill="#6aaeff"/><text x="39" y="53.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">140</text><text x="39" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">4º</text><rect x="68" y="95" width="34" height="111" rx="4" fill="#6aaeff"/><text x="85" y="88.69999999999999" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">106</text><text x="85" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">5º</text><rect x="114" y="137" width="34" height="69" rx="4" fill="#6aaeff"/><text x="131" y="130.7" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">66</text><text x="131" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">6º</text><rect x="160" y="168" width="34" height="38" rx="4" fill="#33506f"/><text x="177" y="162.2" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">36</text><text x="177" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">7º</text><rect x="206" y="187" width="34" height="19" rx="4" fill="#33506f"/><text x="223" y="181.1" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">18</text><text x="223" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">8º</text><rect x="252" y="198" width="34" height="8" rx="4" fill="#33506f"/><text x="269" y="191.6" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">8</text><text x="269" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">9º</text><rect x="298" y="202" width="34" height="4" rx="4" fill="#33506f"/><text x="315" y="195.8" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">4</text><text x="315" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">10º</text><rect x="344" y="204" width="34" height="2" rx="4" fill="#33506f"/><text x="361" y="197.9" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><text x="361" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">11º</text><text x="200" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">vaga aberta no quadro</text><text x="200" y="274" font-size="15" fill="#facc15" text-anchor="middle">entregas a mais em 1.000 dias</text></svg>
```

Do outro lado da balança, o tempo por item nunca melhora quando se abre mais. Se cada vaga rende no máximo o que rendeu a anterior, a média de entregas por vaga, $X(w)/w$, só pode ficar igual ou cair. O tempo é o inverso dela.

## Se tudo trava junto, a folga não ajuda
O modelo tem uma hipótese escondida, e ela é a mais perigosa de todas: cada item trava **por conta própria**. É por isso que ter dois itens a mais adianta. Quando um para, há outro.

Troque a causa. Em 30% dos dias, o sistema que publica as páginas sai do ar, e nenhum item anda. A chance de um item qualquer estar travado continua em 30%. Só que agora todos travam no mesmo dia. Trabalham quatro pessoas em 70% dos dias e nenhuma nos outros. São $0{,}7 \times 4/5 = 0{,}56$ entrega por dia, com limite 4, 6 ou 16. A folga de vagas não compra nada. Só alonga o tempo.

| Limite | Entregas em 1.000 dias, travas separadas | Entregas em 1.000 dias, trava comum |
|---|---|---|
| 4 | 560 | 560 |
| 6 | 732 | 560 |
| 16 | 800 | 560 |

A maioria das equipes vive entre as duas colunas. Por isso a anotação da semana 1, no roteiro mais adiante, precisa de uma segunda pergunta: **quando dois itens travam no mesmo dia, é pelo mesmo motivo?** Se sim, não suba o limite. Ataque o motivo. Cinco itens à espera da mesma pessoa não são cinco azares. São um só, contado cinco vezes.

## O limite baixo perdoa uma escolha ruim
Até aqui, só médias. Quem espera não vive a média. Vive o próprio caso, e o que estraga a confiança é o caso esquecido.

Repetimos o modelo por 60 mil dias, com três jeitos de escolher em qual item livre trabalhar: o mais velho, um sorteado ou o mais novo. As entregas ficam iguais nos três. O tempo médio também. O que muda é a cauda.

| Limite | Regra de escolha | Metade termina em até | 85% em até | 99% em até |
|---|---|---|---|---|
| 6 | o mais velho primeiro | 8 dias | 12 | 17 |
| 6 | o mais novo primeiro | 7 dias | 13 | 26 |
| 16 | o mais velho primeiro | 20 dias | 24 | 30 |
| 16 | sorteado | 19 dias | 32 | 51 |
| 16 | o mais novo primeiro | 7 dias | 17 | 164 |

Olhe a última linha. Com 16 abertos, uma equipe que se deixa levar pela novidade entrega metade dos itens em uma semana. Parece ótimo. Um em cada cem leva mais de cinco meses. Ninguém decidiu esquecê-lo. Ele só perdeu, todo dia, para algo mais recente. Um relatório com a mediana elogiaria essa equipe.

Com limite 6, a mesma mania produz um pior caso de 26 dias. O item velho não consegue se esconder, porque há poucos na frente dele. Esse é um benefício do limite que as médias não mostram: **ele reduz o estrago de escolher mal**. Uma equipe madura, que sempre cuida do mais velho, ganha menos com o limite do que uma equipe distraída. Como quase ninguém se julga distraído, vale medir: veja a idade do item mais velho antes de concluir que vocês não precisam de número.

## Escolher o número com uma pergunta de dinheiro ou de cuidado
A vaga vale a pena enquanto o que ela rende passa do que ela custa. O que ela custa é um item a mais esperando, todos os dias. Falta comparar as duas coisas na mesma moeda, e a moeda pode ser a própria espera: **uma entrega a mais vale quantos dias de um item parado?**

| Abrir mais uma vaga | Entregas a mais por 1.000 dias | Compensa se uma entrega valer mais que |
|---|---|---|
| de 4 para 5 | 106 | 9 dias de um item aberto |
| de 5 para 6 | 66 | 15 dias |
| de 6 para 7 | 36 | 28 dias |
| de 7 para 8 | 18 | 57 dias |
| de 8 para 9 | 8 | 123 dias |

Para o site da biblioteca, uma página pronta vale talvez duas ou três semanas de espera de outra. O limite fica em 6. Se cada entrega fosse uma cirurgia que evita a perda da visão, a resposta seria maior. Se cada item aberto ocupasse uma cama, seria menor. O modelo não escolhe por ninguém. Ele obriga a dizer em voz alta uma preferência que costuma ficar escondida atrás de "o ideal é".

Este é também o melhor argumento contra a receita pronta. "Número de pessoas mais um", "uma vez e meia o time": cada regra dessas embute uma chance de travar e um valor para a espera. A de vocês é outra.

## Quatro semanas para descobrir o seu número
O roteiro é da aula. Ele funciona com papel.

1. **Conte tudo o que começou e não terminou (dia 1).** Com as esperas. O número costuma assustar.
2. **Estime a chance de travar (semana 1).** Todo dia, no mesmo horário, conte quantos itens ninguém conseguiria tocar. Divida pelo total. Uma semana de anotações dá uma ideia grosseira.
3. **Escolha um começo.** Procure o menor $w$ em que, na maioria dos dias, há ao menos um item livre por pessoa. Com 30% de trava e 4 pessoas, 6 itens dão 74% dos dias. Com 10%, 5 itens dão 92%.
4. **Não corte de uma vez.** Se há 16 abertos e o alvo é 6, pare de abrir até chegar lá. Devolver dez pedidos já começados joga trabalho fora e irrita dez pessoas.
5. **Anote dois números por semana (semanas 2 a 4).** Itens entregues e dias do item mais velho.
6. **Anote cada exceção.** Quem pediu, por quê, quem autorizou.
7. **Decida em conjunto (fim da semana 4).** Se alguém ficou sem o que ajudar em muitos dias, suba um. Se ninguém ficou e a idade cresce, desça um. Mude um número de cada vez.

::: experimento Refaça a tabela com os seus números
Em uma planilha, a função da distribuição binomial dá $\Pr[N_w \le 3]$ direto. Ponha a sua equipe em $c$, a sua chance de estar livre em $p$ e o trabalho médio em $s$. Depois compare o tempo previsto com o que o quadro mostrou no mês. Se o real for muito maior, há fila que não está na conta: uma etapa com uma pessoa só, itens que nascem maiores do que se diz, ou gente dividida com outra equipe.
:::

## Se agentes escrevem, o limite se muda para a mesa de quem revisa
A conta desta parte usa $c$, o número de pessoas que tocam os itens. Um time que põe agentes de IA para escrever em paralelo costuma aumentar o $c$ na cabeça e esquecer uma etapa. O agente abre a mudança em minutos. Alguém ainda precisa ler, entender e responder por ela.

Faça a conta com números inventados. Duas pessoas revisam com cuidado três mudanças por dia cada uma: saem 6. Os agentes, soltos, abrem 9. Sobram 3 por dia. Em 20 dias úteis há 60 mudanças à espera, e a que chegar agora esperará $60/6 = 10$ dias. Ninguém trabalhou mal.

Agora ponha um teto: no máximo 12 mudanças à espera de leitura. Quando a décima segunda chega, os agentes param de abrir. As entregas continuam em 6 por dia, porque quem manda nelas é a leitura. A espera nunca passa de $12/6 = 2$ dias. O teto custou zero entregas e devolveu oito dias.

```svg alt="Gráfico de 20 dias. A fila sem teto sobe em reta até 60 mudanças. A fila com teto sobe até 12 no quarto dia e fica ali" legenda="A linha vermelha é a fila de leitura quando os agentes não param. A verde é a mesma equipe, com teto de 12. Os números são inventados; a altura é a espera."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">O teto não tira entrega. Tira espera.</text><path d="M44 50V208H364" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M44.0 208.0L344.0 58.0" stroke="#fb8b8b" stroke-width="3.5" fill="none"/><path d="M44.0 208.0L104.0 178.0H344.0" stroke="#34d399" stroke-width="3.5" fill="none"/><text x="352.0" y="64.0" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">60</text><text x="352.0" y="184.0" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">12</text><g transform="translate(72 56) scale(1.0)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2l0 -4" /><path d="M12 2v2" /><path d="M9 12v9" /><path d="M15 12v9" /><path d="M5 16l4 -2" /><path d="M15 14l4 2" /><path d="M9 18h6" /><path d="M10 8v.01" /><path d="M14 8v.01" /></g><text x="102" y="68" font-size="15" fill="#fb8b8b" text-anchor="start">sem teto:</text><text x="102" y="88" font-size="15" fill="#fb8b8b" text-anchor="start">espera de 10 dias</text><text x="338" y="200" font-size="15" fill="#34d399" text-anchor="end">com teto: 2 dias</text><text x="44" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="194.0" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="344.0" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><text x="200" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">dias úteis</text><text x="36" y="46" font-size="15" fill="#a9b7c6" text-anchor="start">à espera de leitura</text><g transform="translate(60 264) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="92" y="282" font-size="15" fill="#e6edf3" text-anchor="start">Nos dois casos, saem 6 por dia.</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="5s" repeatCount="indefinite" path="M44.0 208.0L344.0 58.0"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="5s" repeatCount="indefinite" path="M44.0 208.0L104.0 178.0H344.0"/></circle></svg>
```

Três estudos de 2026 olharam para essa mesa, todos com projetos públicos.

- **A leitura afrouxa com a repetição.** Haoran Yu e colegas seguiram 400 pessoas que revisaram, cada uma, dez ou mais mudanças feitas por agentes, em sete meses. Das primeiras às últimas revisões de cada pessoa, a aprovação subiu de 27,9% para 42,4%, e os comentários por revisão caíram 22%. Da primeira para a segunda metade, o tempo até a revisão passou de 3,9 para 13,5 horas [@yu2026, p. 1-3]. O grupo lê isso como hábito sob carga crescente, e avisa que não mediu a qualidade do código: se os agentes melhoraram, aprovar mais seria razoável [@yu2026, p. 4].
- **Pôr outra máquina para revisar não fecha a conta.** Kowshik Chowdhury e colegas compararam mudanças comentadas por gente e por programas de revisão. Entraram 68% das primeiras e 45% das segundas [@chowdhury2026, p. 1 e 3]. É uma associação: mudanças que ninguém quis ler podem ter ficado com a máquina por isso mesmo.
- **Mais rápido não veio junto com melhor.** Em 1,02 milhão de mudanças de 207 projetos, as revisões iniciadas por agentes decidiam mais depressa em dois dos três modos de adoção, sem ganho de qualidade medida, e apareciam mais ligadas a mudanças grandes demais [@zhong2026, p. 1, 9 e 11].

Na prática da autora, quem põe agentes em paralelo combina **quatro tetos antes de começar**: quantos trabalham ao mesmo tempo, quantas mudanças podem esperar leitura, uma nova tentativa por parte e duas rodadas de conserto. O que passa do teto vai para uma pessoa, com os dois lados em meia página. O motivo é que consertar em círculo gasta e piora. O preço é ver agente parado, o que incomoda quem pagou por ele. Não use em exploração livre, com verba já aprovada e nada indo para o ar. A única nova tentativa e as duas rodadas são números dela, sem estudo por trás. O teto de um agente só, em passos e dinheiro, é de [aula:limiteagente].

**Em uma frase:** conte como equipe quem consegue responder pela mudança, e ponha o limite na frente dessa pessoa.

# linhas
## O limite não some com a fila: ele a muda de lugar
Eis a objeção mais séria a tudo o que foi dito, e Bento, da biblioteca, a faria melhor do que ninguém. "Antes, meu pedido ficava 18 dias dentro do quadro. Agora fica 8 dentro e 10 fora. O que eu ganhei?"

Às vezes, nada. Há um caso em que isso se demonstra.

::: teorema Quando o limite só muda o endereço da espera
Suponha que os pedidos entrem no quadro por ordem de chegada, que as $c$ pessoas peguem os itens nessa mesma ordem, que cada uma leve o seu até o fim sem trocar e que nada trave. Então, para qualquer limite $w \ge c$, a data de entrega de cada pedido é a mesma.
:::
::: demonstracao
Com $w \ge c$, sempre que uma pessoa fica livre, o próximo pedido da ordem de chegada já está no quadro ou pode entrar nele naquele instante, porque há no máximo $c - 1$ itens nas mãos das outras. Logo o momento em que cada pedido começa a ser trabalhado depende só da ordem de chegada, das durações e de $c$. O limite não aparece. Como ninguém interrompe, o fim também não depende dele.
:::

O limite, então, não é mágica. O que ele muda é o comportamento: impede que as pessoas alternem entre itens. Quando já não alternavam, o ganho está em outros lugares.

- **O pedido fora do quadro ainda pode mudar.** Bento pode corrigir o texto, desistir ou ceder a vez. Dentro, cada mudança desfaz trabalho.
- **A prioridade fica viva.** A ordem do lado de fora se refaz sem custo quando chega uma urgência.
- **O defeito aparece cedo.** Quem termina em uma semana descobre em uma semana que entendeu errado.
- **A promessa fica honesta.** "Está em 12º lugar, e saem quatro por semana" é uma resposta melhor que "já começamos".

Nada disso acontece se a fila de fora for invisível. Um limite sem lista de espera pública faz a equipe parecer mais rápida e deixa Bento sem resposta. **Publique as duas partes do tempo**, a de fora e a de dentro, com o mesmo destaque.

## Quando alternar é o certo: tamanhos muito desiguais
Simulamos as quatro pessoas da biblioteca com pedidos chegando ao acaso, 0,7 por dia, e a regra de alternar a cada dia. Ninguém trava. Medimos o tempo **total**, do pedido à entrega.

```svg alt="Quatro barras. Com pedidos parecidos, limite 4 dá 9,5 dias e sem limite 11,5. Com pedidos muito desiguais, limite 4 dá 17 dias e sem limite 11,4" legenda="O trecho tracejado é a espera antes de entrar no quadro. Olhe a barra inteira, que é o que vive quem pediu. No primeiro par, o limite ajuda um pouco. No segundo, atrapalha: um pedido enorme segura os pequenos do lado de fora."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">O limite muda a fila de lugar</text><text x="14" y="52" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">pedidos de tamanho parecido</text><rect x="92" y="62" width="57" height="34" fill="#23303f" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 4"/><rect x="149" y="62" width="63" height="34" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="86" y="85" font-size="15" fill="#a9b7c6" text-anchor="end">limite 4</text><text x="216.7" y="85" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">9,5 dias</text><rect x="92" y="104" width="145" height="34" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="86" y="127" font-size="15" fill="#a9b7c6" text-anchor="end">sem limite</text><text x="241.9" y="127" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">11,5 dias</text><text x="14" y="164" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">muitos pequenos, poucos enormes</text><rect x="92" y="174" width="151" height="34" fill="#23303f" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 4"/><rect x="243" y="174" width="63" height="34" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="86" y="197" font-size="15" fill="#a9b7c6" text-anchor="end">limite 4</text><text x="311.2" y="197" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">17,0 dias</text><rect x="92" y="216" width="144" height="34" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="86" y="239" font-size="15" fill="#a9b7c6" text-anchor="end">sem limite</text><text x="240.64" y="239" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">11,4 dias</text><rect x="70" y="266" width="20" height="14" fill="#23303f" stroke="#94a3b8" stroke-dasharray="4 3"/><text x="98" y="279" font-size="15" fill="#e6edf3" text-anchor="start">fora do quadro</text><rect x="230" y="266" width="20" height="14" fill="#173a30" stroke="#34d399"/><text x="258" y="279" font-size="15" fill="#e6edf3" text-anchor="start">dentro do quadro</text></svg>
```

Com pedidos de 2 a 8 dias, limite 4 dá 9,5 dias, e sem limite, 11,5. O limite ajuda, e pouco: 17%. Em outra simulação, os pedidos tinham a mesma média de 5 dias, mas oito em cada dez levavam 1 dia e os outros, 21. O resultado virou. Limite 4 dá 17 dias; sem limite, 11,4.

O motivo está nos quatro grandes. Quando eles ocupam as quatro vagas, uma fila de pedidos de um dia espera do lado de fora por três semanas. Sem limite, os pequenos entram, recebem o seu dia e saem.

A teoria das filas conhece isso há muito tempo. Com um atendente e ordem de chegada, a espera média é proporcional a $1 + c_s^2$, em que $c_s^2$ mede a desigualdade dos tamanhos [@adan2015, p. 70]. Tamanhos iguais dão 1. Tamanhos muito desiguais multiplicam a espera, com a mesma carga.

O que fazer com isso, na ordem:

1. **Corte os grandes.** Um pedido de 21 dias quase sempre são cinco entregas. É o remédio que melhora tudo ao mesmo tempo.
2. **Reserve vagas por tamanho.** De seis vagas, no máximo três para itens de mais de uma semana. Os pequenos sempre têm por onde passar.
3. **Só então aumente o limite.**

Quem lê só que "limitar reduz o prazo" aplica a regra em uma central que recebe de tudo, piora o serviço e conclui que o método não presta. A regra estava incompleta: ela supõe tamanhos parecidos.

## Quando só uma pessoa revisa, o limite geral engorda a fila dela
O modelo supõe que qualquer pessoa cuida de qualquer item. Troque uma peça. Três pessoas escrevem páginas, três dias cada uma, sem travas. Bianca revisa todas, e uma revisão leva um dia e meio. Quem escreve produziria uma página por dia. Bianca dá conta de duas a cada três dias.

A conta sem sorteio é curta. Saem $2/3 \approx 0{,}67$ página por dia, haja o que houver. Para manter esse ritmo, são necessários dois itens em redação, em média, e um com Bianca: três. Tudo o que passar disso só pode estar em um lugar, na mesa dela.

| Limite geral | Em redação | Com Bianca | Esperando Bianca | Dias por item |
|---|---|---|---|---|
| 3 | 2 | 1 | 0 | 4,5 |
| 6 | 2 | 1 | 3 | 9 |
| 9 | 2 | 1 | 6 | 13,5 |

O limite geral funcionou, no sentido de que ninguém o furou, e a fila inteira se juntou em um ponto. Três consequências. A equipe olha para Bianca como se ela fosse lenta, quando ela é a única. Quem escreve parece ocupado e, na verdade, abastece uma pilha. E baixar o limite de 9 para 6 encurta o prazo sem mudar as entregas, o que leva alguém a achar que o problema acabou.

Aqui o remédio não é o número. É ensinar uma segunda pessoa a revisar, cortar o que Bianca faz e outra pessoa poderia fazer, ou mudar o que precisa de revisão. Enquanto isso não acontece, ponha um limite na etapa dela, por exemplo dois à espera, para que a pilha apareça na mesa de quem escreve e a conversa comece. O raciocínio completo sobre a etapa que manda nas outras é de [aula:restricao].

## Quem fica do lado de fora: quatro porteiros possíveis
Um limite cria uma porta, e toda porta tem um critério, escrito ou não. Quando não está escrito, costuma ser "quem insiste mais".

| Critério | A favor | Contra | Quem perde |
|---|---|---|---|
| Ordem de chegada | Todo mundo entende e confere | Um pedido enorme segura os pequenos | Quem tem urgência e chegou depois |
| Uma pessoa decide | Leva em conta o que não cabe em regra | Depende de quem tem acesso a ela | Quem não a conhece |
| Vagas por área | Cada área resolve as próprias brigas | Vaga vazia de uma não serve à outra | A área que cresceu |
| Pagamento, em dinheiro ou em pontos | Quem pede sente o custo que causa | Quem tem mais pontos passa na frente | Quem já tinha menos |

A quarta linha é a saída que o artigo de Naor estudou, uma cobrança na entrada [@naor1969]. Ela é elegante e supõe que um ponto vale o mesmo para todos. Entre a biblioteca do centro e a do bairro mais afastado, não vale.

A recomendação da aula é misturar. Vagas reservadas para os pequenos, ordem de chegada dentro de cada tipo, e uma pessoa com direito a poucas exceções à vista de todos. No aeroporto de Boston, a ordem de chegada foi mantida, e a equipe ainda conferiu, companhia por companhia, se alguém saía prejudicado [@simaiakis2011, p. 9]. Faça o mesmo a cada três meses: separe por área os pedidos que esperaram mais, e pergunte se o padrão tem defesa.

## Contar é a parte difícil
Três perguntas decidem se o limite existe de verdade.

**O item travado conta?** Conta, como mostrou a sexta-feira de Omar. A conta desta aula acrescenta um detalhe. Com 30% de chance de travar, um limite 6 **já prevê** cerca de dois itens parados. O número foi calculado com a trava dentro. Tirar os travados da conta é usar a folga duas vezes.

**E se a trava dura meses?** O modelo supõe que cada dia é um novo sorteio. Um pedido que espera uma licitação não é assim: ocupa a vaga até o fim do ano. Para esses, a equipe pode tirar o item do quadro, com três condições: avisar quem pediu, escrever o que o fará voltar e contar a retirada como uma desistência no relatório. Se devolver virar hábito, a lista de devolvidos é a nova porta dos fundos.

**O trabalho que não tem cartão conta?** Plantão, dúvidas, reuniões. Ou ele ganha uma vaga fixa, ou o $c$ da conta diminui. Se uma das quatro pessoas passa metade do tempo em atendimento, há três e meia, e o limite deve ser pensado para três.

## Baixar de 16 para 6 custa duas semanas e meia de "ainda não"
Quase ninguém começa com o quadro vazio. A equipe tem 16 itens abertos e combina 6. O que acontece no caminho?

Se nenhum item novo entrar, a equipe precisa terminar dez. Com muita coisa aberta, as entregas estão no máximo, 0,8 por dia. São $10 / 0{,}8 = 12{,}5$ dias úteis sem abrir nada: duas semanas e meia. Nesse período, tudo o que chega ouve "ainda não", inclusive o que chegou de quem manda.

É aqui que a maior parte das tentativas morre, e não por falta de fé no método. O custo vem todo no começo, e o benefício, depois. Quem anuncia o limite sem anunciar essas duas semanas prepara a própria derrota.

Três maneiras de atravessar, com o que cada uma cobra:

- **Parar de abrir.** É a mais rápida e a mais visível. Funciona se quem tem poder avisar todo mundo no mesmo dia, com a data do fim.
- **Um para dois.** A cada dois itens terminados, entra um. O caminho dobra, para 25 dias, e as queixas diminuem.
- **Devolver.** Tirar do quadro os que mal começaram. Resolve em uma tarde, joga fora algum trabalho e quebra promessas. Serve quando muitos itens foram "começados" só para poder dizer que sim.

Nos três casos, escreva na parede quantos faltam. Dez, nove, oito. É o único momento em que um número que cai todo dia anima a equipe de verdade.

## Uma exceção custa quase um dia para cada um
A diretora pediu um sétimo item "só desta vez". A tabela dá o preço. De 6 para 7 abertos, o tempo por item vai de 8,2 para 9,1 dias. Enquanto a exceção durar, cada pessoa que espera uma página espera, em média, 0,9 dia a mais.

Dito assim, a conversa muda. "Não podemos" soa como má vontade. "Podemos, e os outros seis recebem quase um dia depois; quer que eu avise a eles?" é uma informação. Poucas urgências resistem a essa pergunta, e essas são as verdadeiras.

A regra escrita precisa de quatro linhas:

- quem pode autorizar, com nome e substituto;
- quantas por mês, com o número à vista;
- o que ela desloca: se o item entra **no lugar** de outro ou **além** do limite;
- quando será revista. Três exceções iguais em um mês são um tipo de trabalho que o limite não previu.

O guia pede que as exceções aceitas façam parte da definição do fluxo [@guide2025]. É a diferença entre uma exceção e um furo.

## O que faz quem não pode começar nada
Esta é a parte que decide se as pessoas vão respeitar o número. Hélio terminou o item dele, o quadro está cheio, e quatro pares de olhos percebem que ele está parado. Se o lugar trata isso como preguiça, amanhã ele guardará um item quase pronto para ter o que fazer.

Escreva a lista **antes**, em ordem: destravar um item parado; ajudar a terminar o mais velho; revisar o que espera revisão; melhorar algo que travou a equipe no mês; estudar uma parte que só uma pessoa conhece. A última é a que mais rende e a primeira a ser esquecida: cada pessoa que aprende outra etapa aumenta a chance de que um item livre encontre alguém livre, que é exatamente o que a fórmula mede.

Há uma teoria por trás. Hopp e Spearman lembram que toda variação acaba amortecida por alguma coisa: estoque, tempo ou capacidade. Quem baixa o estoque sem pôr nada no lugar paga em atraso. A Toyota, quando reduziu o estoque, deixou de propósito um intervalo de duas horas entre os turnos [@hopp2004]. A folga das pessoas, no limite, tem esse papel. **Ela é o preço do prazo curto, e não um desperdício a eliminar.** Uma chefia que quer limite baixo e ninguém parado está pedindo duas coisas que se excluem.

## Quem decide lê o quadro por onde a bola está
Uma diretora abre o quadro e vê 19 itens em andamento. Parece bastante trabalho. O número não diz a única coisa que ela pode mudar: **de quem cada item espera alguma coisa**.

Na prática da autora, todo item aberto tem a bola na mão de uma pessoa, e o quadro que sobe para a liderança é agrupado por essa mão, e não por coluna. Quatro grupos servem para quase tudo: conosco, em trabalho; à espera de leitura; à espera de outra organização; à espera de quem está lendo o quadro.

```svg alt="Quatro faixas com 4, 8, 5 e 2 cartões: conosco, à espera de leitura, à espera do parceiro e à espera de quem lê. Cada faixa traz o gesto que pede" legenda="Cada quadradinho é um item aberto. A cor diz de quem é a bola; a última linha da faixa diz o que quem lidera pode fazer."
<svg viewBox="0 0 400 366" font-family="system-ui"><rect width="400" height="366" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">19 abertos pedem quatro gestos diferentes</text><rect x="12" y="40" width="376" height="66" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(24 61) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="60" y="61" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">conosco, em trabalho</text><rect x="60" y="69" width="16" height="12" rx="3" fill="#6aaeff"/><rect x="82" y="69" width="16" height="12" rx="3" fill="#6aaeff"/><rect x="104" y="69" width="16" height="12" rx="3" fill="#6aaeff"/><rect x="126" y="69" width="16" height="12" rx="3" fill="#6aaeff"/><text x="376" y="81" font-size="20" fill="#6aaeff" text-anchor="end" font-weight="700">4</text><text x="60" y="99" font-size="15" fill="#6aaeff" text-anchor="start">deixe trabalhar</text><rect x="12" y="114" width="376" height="66" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(24 135) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="60" y="135" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">à espera de leitura</text><rect x="60" y="143" width="16" height="12" rx="3" fill="#facc15"/><rect x="82" y="143" width="16" height="12" rx="3" fill="#facc15"/><rect x="104" y="143" width="16" height="12" rx="3" fill="#facc15"/><rect x="126" y="143" width="16" height="12" rx="3" fill="#facc15"/><rect x="148" y="143" width="16" height="12" rx="3" fill="#facc15"/><rect x="170" y="143" width="16" height="12" rx="3" fill="#facc15"/><rect x="192" y="143" width="16" height="12" rx="3" fill="#facc15"/><rect x="214" y="143" width="16" height="12" rx="3" fill="#facc15"/><text x="376" y="155" font-size="20" fill="#facc15" text-anchor="end" font-weight="700">8</text><text x="60" y="173" font-size="15" fill="#facc15" text-anchor="start">proteja horas de leitura</text><rect x="12" y="188" width="376" height="66" rx="8" fill="#2f2447" stroke="#c084fc" stroke-width="2"/><g transform="translate(24 209) scale(1.0)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M9 8l1 0" /><path d="M9 12l1 0" /><path d="M9 16l1 0" /><path d="M14 8l1 0" /><path d="M14 12l1 0" /><path d="M14 16l1 0" /><path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16" /></g><text x="60" y="209" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">à espera do parceiro</text><rect x="60" y="217" width="16" height="12" rx="3" fill="#c084fc"/><rect x="82" y="217" width="16" height="12" rx="3" fill="#c084fc"/><rect x="104" y="217" width="16" height="12" rx="3" fill="#c084fc"/><rect x="126" y="217" width="16" height="12" rx="3" fill="#c084fc"/><rect x="148" y="217" width="16" height="12" rx="3" fill="#c084fc"/><text x="376" y="229" font-size="20" fill="#c084fc" text-anchor="end" font-weight="700">5</text><text x="60" y="247" font-size="15" fill="#c084fc" text-anchor="start">telefone, com o pedido pronto</text><rect x="12" y="262" width="376" height="66" rx="8" fill="#3f2020" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(24 283) scale(1.0)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="60" y="283" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">à espera de quem lê</text><rect x="60" y="291" width="16" height="12" rx="3" fill="#fb8b8b"/><rect x="82" y="291" width="16" height="12" rx="3" fill="#fb8b8b"/><text x="376" y="303" font-size="20" fill="#fb8b8b" text-anchor="end" font-weight="700">2</text><text x="60" y="321" font-size="15" fill="#fb8b8b" text-anchor="start">decida</text><rect class="move" x="12" y="40" width="376" height="66" rx="9" fill="none" stroke="#e6edf3" stroke-width="3"><animate attributeName="y" values="40;114;188;262;40" dur="9s" repeatCount="indefinite" calcMode="spline" keySplines=".7 0 .3 1;.7 0 .3 1;.7 0 .3 1;.7 0 .3 1" keyTimes="0.000;0.250;0.500;0.750;1.000"/></rect><text x="200" y="354" font-size="15" fill="#a9b7c6" text-anchor="middle">4 + 8 + 5 + 2 = 19</text></svg>
```

O porquê: cada grupo pede uma ação diferente. No primeiro, a liderança deixa trabalhar. No segundo, protege horas de leitura. No terceiro, telefona. No quarto, decide. Uma barra de progresso junta os quatro e não pede nada a ninguém.

O preço é o desconforto. O último grupo tem o cargo de quem lê, e na primeira semana alguém achará que é cobrança. Avise antes, em particular. E não use quando a equipe tem três pessoas e a chefia senta ao lado: a pergunta em voz alta custa menos. A mesma pergunta, aplicada à fila de uma pessoa só, está em [aula:semanaespecialista].

## O pedido que já chega preenchido sai mais depressa da mesa dos outros
Itens à espera de outra organização são os que mais envelhecem dentro do limite. A equipe não consegue terminá-los, e eles ocupam vaga. O que dá para mudar é o pedido.

Na prática da autora, antes de pedir algo a quem cuida de outro sistema, a equipe olha tudo o que já consegue ver sozinha. Depois manda a lista com três marcas: **pronto, só confirme**; **confirme que continua valendo**; **falta fazer**. A contagem vai no alto.

```svg alt="À esquerda, um pedido vazio com vinte linhas iguais. À direita, o mesmo pedido em três grupos: 15 prontos, 3 a confirmar e 2 a fazer" legenda="Os dois pedidos têm as mesmas vinte linhas. No da direita, quem recebe vê primeiro o que falta e quando cada coisa foi conferida."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Vinte linhas que são dois trabalhos</text><rect x="12" y="40" width="112" height="216" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><g transform="translate(24 50) scale(1.0)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="56" y="62" font-size="15" fill="#a9b7c6" text-anchor="start">pedido</text><text x="56" y="80" font-size="15" fill="#a9b7c6" text-anchor="start">vazio</text><rect x="24" y="94.0" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="101.6" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="109.2" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="116.8" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="124.4" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="132.0" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="139.6" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="147.2" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="154.8" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="162.4" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="170.0" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="177.6" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="185.2" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="192.8" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="200.4" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="208.0" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="215.6" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="223.2" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="230.8" width="88" height="3.6" rx="1.8" fill="#475569"/><rect x="24" y="238.4" width="88" height="3.6" rx="1.8" fill="#475569"/><path d="M130 148H148" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M156 148l-10 -6v12z" fill="#a9b7c6"/><rect x="162" y="40" width="226" height="66" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><g transform="translate(170 61) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="202" y="81" font-size="20" fill="#34d399" text-anchor="start" font-weight="700">15</text><text x="232" y="68" font-size="14" fill="#e6edf3" text-anchor="start">prontos, só confirme</text><text x="232" y="90" font-size="14" fill="#34d399" text-anchor="start">visto em 3 de março</text><rect x="162" y="114" width="226" height="66" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(170 135) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="202" y="155" font-size="20" fill="#facc15" text-anchor="start" font-weight="700">3</text><text x="232" y="142" font-size="14" fill="#e6edf3" text-anchor="start">ainda valem? confirme</text><text x="232" y="164" font-size="14" fill="#facc15" text-anchor="start">visto em janeiro</text><rect x="162" y="188" width="226" height="66" rx="8" fill="#3f2020" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(170 209) scale(1.0)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="202" y="229" font-size="20" fill="#fb8b8b" text-anchor="start" font-weight="700">2</text><text x="232" y="216" font-size="14" fill="#e6edf3" text-anchor="start">falta fazer</text><text x="232" y="238" font-size="14" fill="#fb8b8b" text-anchor="start">só você consegue</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M130 148H156"/></circle><text x="200" y="284" font-size="15" fill="#a9b7c6" text-anchor="middle">A contagem no alto muda o tamanho do favor.</text></svg>
```

- **Por que funciona.** Quem recebe vê que faltam dois itens, e não vinte. E percebe que alguém fez a própria parte antes de pedir.
- **O preço.** Cerca de um dia de verificação, gasto antes de qualquer resposta. E o risco de marcar como pronto o que se supôs. Por isso cada linha leva a data em que foi vista e como.
- **Quando não usar.** Se olhar exige um acesso que você não tem, peça o acesso. E se a outra pessoa precisa pensar do zero, a lista pronta estreita a conversa cedo demais.

Há um perigo do outro lado: a linha marcada como pronta convida ao sim sem leitura. Peça que a pessoa **ache o erro** em uma linha escolhida por ela, no lugar de confirmar as vinte.

## O que cobra enquanto se espera fica para o fim
Nem todo item aberto custa o mesmo. Um rascunho parado custa espaço no quadro. Uma sala reservada, uma licença contratada ou um espaço separado no sistema do vizinho cobram por dia, com ou sem uso. Quem "adianta" essa etapa abre uma torneira na casa de alguém.

```svg alt="Duas linhas do tempo até o uso. Na de cima, a reserva começa em janeiro e a área do custo cresce até o fim. Na de baixo, começa na véspera e a área é pequena" legenda="O foguete é o dia do uso. A área colorida é o que se acumula na conta de alguém enquanto nada é usado."
<svg viewBox="0 0 400 318" font-family="system-ui"><rect width="400" height="318" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Quem reserva cedo paga a espera inteira</text><text x="16" y="54" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">reserva em janeiro</text><path d="M20 116H372" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M48 116L340 69V116Z" fill="#3f2020" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(36 122) scale(1.0)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 3l0 7l6 0l-8 11l0 -7l-6 0l8 -11" /></g><g transform="translate(330 122) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 13a8 8 0 0 1 7 7a6 6 0 0 0 3 -5a9 9 0 0 0 6 -8a3 3 0 0 0 -3 -3a9 9 0 0 0 -8 6a6 6 0 0 0 -5 3" /><path d="M7 14a6 6 0 0 0 -3 6a6 6 0 0 0 6 -3" /><path d="M14 9a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /></g><text x="16" y="166" font-size="15" fill="#a9b7c6" text-anchor="start">custa no espaço do vizinho por meses</text><text x="16" y="190" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">reserva na véspera do uso</text><path d="M20 252H372" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M296 252L340 245V252Z" fill="#173a30" stroke="#34d399" stroke-width="2"/><g transform="translate(284 258) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><g transform="translate(330 258) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 13a8 8 0 0 1 7 7a6 6 0 0 0 3 -5a9 9 0 0 0 6 -8a3 3 0 0 0 -3 -3a9 9 0 0 0 -8 6a6 6 0 0 0 -5 3" /><path d="M7 14a6 6 0 0 0 -3 6a6 6 0 0 0 6 -3" /><path d="M14 9a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /></g><text x="16" y="302" font-size="15" fill="#a9b7c6" text-anchor="start">custa pouco; se falhar, a margem é curta</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="5s" repeatCount="indefinite" path="M48 116H340"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="5s" repeatCount="indefinite" path="M296 252H340"/></circle></svg>
```

Na prática da autora, a equipe marca em cada sequência o passo que **começa a cobrar assim que existe** e o põe por último, encostado no uso. Se o uso atrasar alguns dias, desfaz e refaz. O preço é uma corrida no final, com pouca margem se o passo falhar. Não use quando o prazo de obtenção é longo ou incerto: aí peça cedo, escreva quem vigia e em que dia se desiste.

O limite de itens não vê essa diferença, porque conta 1 para cada um. Um sinal ao lado do cartão resolve: uma torneira desenhada, o valor por dia e de quem é a conta.

## Trazer e usar são dois cartões, porque andam em dois ritmos
"Integrar o sistema da catraca" parece um item. São dois trabalhos. Trazer o dado do parceiro até uma cópia conferida depende dele e muda pouco. Usar o dado em uma tela depende de vocês e muda toda semana. Em um cartão só, o ritmo do pior manda nos dois, e o item fica meses na coluna do meio.

Na prática da autora, o primeiro cartão fecha quando a cópia foi conferida por quem é dono da origem. O segundo só abre depois disso. Ganha-se um item que termina. Paga-se com uma entrega que ninguém consegue mostrar em uma tela, e é preciso dizer isso à direção no dia em que o cartão nasce. Em uma prova que será jogada fora na sexta, junte os dois.

## O que manda na conta da leitura: quantas vezes ou quanto?
Antes de fixar um teto para quem revisa, a autora faz uma pergunta que serve a qualquer custo: **qual variável manda aqui, o número de vezes ou o volume?** Na leitura de mudanças, as duas pesam. Há um preço fixo para começar, que é lembrar o assunto e abrir o contexto. E há um preço por linha.

Suponha 15 minutos para começar e 1 minuto a cada 10 linhas. Dez mudanças de 30 linhas custam $10 \times (15 + 3) = 180$ minutos. Uma só, de 300 linhas, custa $15 + 30 = 45$. A conta parece mandar juntar tudo. Ela esquece que ninguém lê bem 300 linhas de uma vez, e que uma mudança com quatro assuntos volta inteira quando um deles está errado.

O uso honesto da conta é outro: **atacar o preço fixo**. Dez mudanças do mesmo assunto, lidas em seguida pela mesma pessoa, pagam o começo uma vez: $15 + 10 \times 3 = 45$ minutos. O ganho vem da ordem da fila, e não do tamanho do pacote. Os minutos são inventados. Cronometre cinco revisões suas antes de usar os da aula. Se a fila tem três itens por semana, não vale a pena medir.

**Em uma frase:** o limite diz quantos; a bola, o pedido, a torneira e o corte dizem quais merecem a vaga.

# quebre
## Aviões no portão: um limite que deu certo, e por quê
Em um aeroporto cheio, os aviões saem do portão, ligam os motores e fazem fila na pista. Além de certo número, mais aviões taxiando não fazem decolar nenhum a mais. Só queimam combustível. É a coluna "fazendo" com asas.

Em 2010, uma equipe do MIT e da autoridade de aviação dos Estados Unidos testou, em Boston, segurar os aviões no portão quando a pista já tinha o bastante. Em vez de uma regra complicada, a torre recebia, a cada quinze minutos, uma sugestão de quantos liberar. Em oito períodos com congestionamento, 247 voos esperaram no portão, 4,3 minutos em média. O combustível poupado foi estimado entre 12 e 15 toneladas [@simaiakis2011, p. 1 e 8-10].

Quatro coisas nesse caso merecem ser copiadas.

- **O número ficou acima do mínimo.** O alvo era maior que o ponto em que a pista satura, para que ela nunca ficasse sem avião [@simaiakis2011, p. 1]. É a folga de Yara.
- **A espera foi para onde custa menos.** No portão, o motor está desligado.
- **A justiça foi medida.** A equipe verificou se alguma companhia era segurada mais que as outras. Não era: cada uma foi retida na proporção dos seus voos [@simaiakis2011, p. 9].
- **O limite só agiu quando havia fila.** Em dias tranquilos, quase não houve controle.

A economia de combustível foi calculada a partir do tempo de portão, e não medida nos tanques. E os autores do teste são os do método. O mecanismo, porém, já estava nos dados do aeroporto antes do experimento: a curva de decolagens sobe e fica plana.

## Uma cidade desligou os limites por oito semanas
Há um caso ainda melhor, porque alguém **tirou** o limite. Em Minneapolis e Saint Paul, semáforos nas entradas das vias expressas soltam os carros aos poucos. Muita gente achava que eles só atrapalhavam. Em 2000, o parlamento estadual mandou desligar todos para ver o que acontecia. Ficaram apagados de 16 de outubro a 8 de dezembro.

Sem os semáforos, a espera na entrada sumiu: 2,3 minutos a menos por veículo. E o tempo de viagem na via subiu 22%. No pico, a via passou a transportar 14% **menos**. As batidas aumentaram 26%, já descontada a época do ano. O tempo de viagem ficou quase duas vezes mais imprevisível [@cambridge2001, p. 9-2 a 9-5].

O número dos 14% ensina algo que o modelo desta aula não mostra. No modelo, passar do ponto não reduz as entregas; elas param de crescer. Na via, **reduz**. Carros demais atrapalham uns aos outros, e a capacidade cai. Equipes têm mecanismos parecidos: trocas de contexto, conflitos entre partes que mudam juntas, perguntas de quem espera. Quando eles existem, o excesso sai mais caro do que a tabela diz.

O relatório também conta o outro lado. O consumo de combustível **aumentou** com os semáforos, o único item em que eles perderam. E, passado o teste, mais gente queria mudanças no sistema: esperas menores e menos horas de funcionamento [@cambridge2001, p. 9-4 e 9-5]. O limite era bom para o conjunto e pesado para quem ficava na rampa. A recomendação foi criar regras que levassem em conta a espera na entrada. É a mesma conversa que Helena precisa ter com Bento.

## Quando o limite empurra o dano para fora
Agora um caso em que tudo parece igual e o resultado é grave. Um pronto-socorro tem um número de leitos. Quando enche, não entra mais ninguém. É um limite perfeito, e a fila se forma do lado de fora, dentro das ambulâncias.

O órgão que investiga a segurança do paciente na Inglaterra acompanhou o caso de uma mulher levada inconsciente a um hospital. A ambulância chegou às 11h46. O pronto-socorro estava cheio, e o primeiro exame foi feito no veículo. A entrega formal ocorreu às 15h07, três horas e vinte e um minutos depois. A norma nacional pede no máximo 15 minutos. Naquele dia, a fila de ambulâncias chegou a seis, e uma pessoa esperou mais de sete horas [@hssib2023].

Enquanto espera, a ambulância não atende a rua. Equipes contaram que ouviam colegas pedirem ajuda pelo rádio sem poder ir. O limite de um setor virou falta de capacidade em outro, com gente que ninguém no hospital via.

E a causa estava do outro lado do prédio. Pacientes com alta não tinham para onde ir, por falta de vaga em cuidados fora do hospital; os leitos não vagavam; o pronto-socorro virava enfermaria. A investigação pediu resposta do sistema inteiro, e não mais esforço na porta [@hssib2023].

Três perguntas saem daí para qualquer quadro. **O que acontece com quem fica de fora?** Se o dano de esperar fora é maior que o de esperar dentro, o limite está no lugar errado. **Quem paga?** Se é alguém que não participou do acordo, falta uma pessoa na sala. **O que está segurando a saída?** Quando a etapa seguinte não anda, limitar a entrada protege a equipe e não resolve nada.

## O Brasil tem um limite desses em lei, e metade das obras paradas
A Lei de Responsabilidade Fiscal diz, no artigo 45, que o orçamento só incluirá projetos novos depois de adequadamente atendidos os que estão em andamento e reservado o dinheiro para conservar o que já existe [@lrf2000]. É a regra de Yara, com força de lei, desde 2000. Falta-lhe um número: "adequadamente" fica para a lei de diretrizes de cada ano.

Em abril de 2025, o Tribunal de Contas da União contava 22.621 obras com dinheiro federal. Estavam paradas 11.469, metade. Educação e saúde somavam 70% das paralisações. O dado que mais interessa aqui é outro: das 5.505 obras iniciadas no ano anterior, cerca de 1.200 já tinham parado [@tcu2025]. Começar não estava sendo contido pela quantidade de coisas por terminar.

Uma reportagem do Senado traz a explicação de pesquisadores ouvidos, e ela lembra a segunda-feira de Helena. Iniciar rende placa, cerimônia e autoria. Retomar rende processo, projeto refeito e a conclusão de algo prometido por outra pessoa [@senado2026]. O mesmo que acontece com quem gosta de avisar "já começamos", em escala de bilhões.

Cuidado com a leitura apressada. As causas registradas são muitas: falha de projeto, licença, abandono pela empresa, falta de pagamento, prefeitura sem equipe técnica. Menos da metade das obras paradas tem o motivo anotado. O critério de "parada" muda conforme o órgão que informa [@senado2026]. Nada disso prova que um limite resolveria. O caso permite uma afirmação menor, e útil: **uma regra sem número, sem dono e sem consequência não limita nada**, mesmo quando é lei.

Aplique ao seu quadro. O acordo da equipe tem um número? Quem diz não? O que acontece quando alguém começa assim mesmo? Se as três respostas são vagas, vocês têm um artigo 45.

## O estudo que contraria a promessa
A primeira passada citou Dag Sjøberg. Ele analisou mais de 8 mil itens de cinco times, em quatro anos. Menos itens abertos vieram com prazos menores, como prometido. Mais itens abertos vieram com **mais** produtividade, ao contrário do prometido [@sjoberg2018].

O modelo desta aula diz que isso não é um paradoxo. Volte à tabela: de 4 para 8 itens abertos, as entregas sobem de 560 para 786, e os dias, de 7,1 para 10,2. Um time que trabalhe nesse trecho e varie de um mês para outro mostrará exatamente as duas correlações. O achado indicaria que aqueles times estavam **antes** do ponto plano, e não que o limite falha. É uma leitura nossa, que o resumo do estudo não testa.

Existe outra, igualmente possível: em meses de mais gente ou mais energia, começa-se mais e entrega-se mais. Aí a quantidade aberta é efeito, e não causa. O autor avisa que a produtividade foi medida com ameaças à validade, que faltavam dados de qualidade e que indicar um limite ótimo ali era difícil [@sjoberg2018].

O que fica: "limite menor, mais entregas" é falso como regra geral. "Limite menor, prazo menor" é quase aritmética. Quem vende as duas frases juntas está vendendo uma e meia.

Giulio Concas e colegas foram pelo outro caminho e simularam a manutenção de software com dados de um projeto da Microsoft e de uma empresa chinesa. Com limite, o tempo médio para concluir os pedidos diminuiu [@concas2013]. A simulação mostra que o mecanismo é possível com números realistas. Ela não mostra que as equipes reais se comportam como o programa.

## Mais de um por pessoa: até onde ajuda
A pergunta individual tem estudos próprios, e eles concordam na forma da curva.

Diwas KC seguiu médicas e médicos de um pronto-socorro. O tempo para dar alta a um grupo de pacientes tem forma de U: cuidar de vários ao mesmo tempo ajuda no começo, porque um exame corre enquanto outro paciente é visto, e atrapalha depois de certo ponto. Passado ele, também se detectam menos diagnósticos, e mais gente volta em 24 horas [@kc2014].

Bogdan Vasilescu e colegas analisaram quase 1.200 pessoas que programam em projetos abertos. Trabalhar em mais projetos no mesmo dia vinha com mais produção, com ganho decrescente, desde que a pessoa não passasse de quatro projetos por semana [@vasilescu2016]. Karina Kohl e Rafael Prikladnicki, da PUC do Rio Grande do Sul, repetiram o estudo com o primeiro autor em uma empresa brasileira, com 372 pessoas. Concentrar-se em menos projetos e manter a rotina de um dia para o outro continuaram associados a mais produção. O efeito de ter mais projetos por dia, esse, não apareceu [@kohl2020, p. 5-6].

Quem compara os dois precisa notar duas diferenças que os próprios autores apontam: a repetição tinha cerca de 3 mil semanas de dados, contra 78 mil, e media arquivos tocados, e não linhas. A ausência de efeito pode ser falta de dados. Nos dois casos, a produção é um número tirado do repositório, e pessoas que produzem mais podem ser chamadas para mais projetos.

O que essas curvas dizem sobre o limite: o melhor número por pessoa costuma ser maior que um e pequeno. "Uma coisa de cada vez" é um exagero útil quando alguém tem nove. Quando alguém tem duas, e uma delas vive esperando resposta, é um conselho ruim.

## Limite baixo também é pressão
Falta olhar para quem trabalha sob o limite. Kenneth Schultz e colegas mostraram em laboratório que as pessoas aceleram quando percebem que são elas que estão parando a linha. O efeito foi grande o bastante para anular toda a perda que a teoria previa para estoques baixos [@schultz1998].

A gerência lê esse resultado como boa notícia. Leia de novo: o sistema funcionou porque cada pessoa, exposta, correu mais. Isso tem duração. Diwas KC e Christian Terwiesch encontraram, em um hospital, o mesmo impulso e o seu custo. Com 10% a mais de carga, a internação na cirurgia cardíaca encurtava cerca de 20%. Depois de um período prolongado acima do normal, a velocidade caía, e um aumento de 10% nesse excesso acumulado vinha com cerca de 2% a mais de mortalidade [@kc2009, p. 3 e 23].

O limite pode ir para qualquer dos dois lados. Ele protege as pessoas quando impede que se empilhe trabalho sobre elas. Ele as espreme quando expõe quem está lento. Robert Conti e colegas ouviram 1.391 pessoas em 21 fábricas britânicas e concluíram que a produção enxuta não é estressante por natureza: o nível de estresse depende das escolhas de quem a desenha [@conti2006].

Para a equipe da biblioteca, a escolha cabe em uma frase: quando a coluna enche, pergunta-se "o que está travando?" ou "quem está travando?".

## Como um limite morre
Gustavo Bagni reuniu, em sua dissertação, relatos de sistemas de cartões que falharam. Um deles vem de um serviço de radioterapia. O limite funcionava, e por isso a agenda da semana seguinte parecia vazia. Médicas e médicos temeram que a máquina ficasse ociosa, marcaram pacientes por fora, e a fila entre o exame e o tratamento voltou [@bagni2019, p. 88]. O sucesso do limite tinha cara de problema.

Outras mortes são mais lentas. Nas seis startups ouvidas pela pesquisa de São Carlos, nenhuma tinha limite formal, só acordos de boca [@santos2022, p. 48]. Um acordo de boca não falha com estrondo. Ele se afrouxa.

| Sinal | O que costuma ser | O que fazer |
|---|---|---|
| O número sobe a cada aperto | O limite segue o trabalho, em vez de o trabalho seguir o limite | Congelar por quatro semanas e anotar as exceções |
| Nasce uma coluna que "não conta" | Porta dos fundos | Contar do começo ao fim |
| Itens cada vez maiores | O limite conta itens, então juntam-se dois em um | Combinar um tamanho máximo |
| Ninguém nunca bate no limite | Está alto demais para dizer algo | Baixar até incomodar uma vez por semana |
| O quadro está ótimo e quem pede reclama | A fila mudou de lugar | Publicar a espera de fora |

## Na quarta-feira, o limite já tinha três furos, todos da mesma sala
A sala de amostras de uma fábrica de calçados monta os modelos que vão para a feira. A cena é composta e fictícia, com números inventados. Saem 2 modelos por dia. Rosângela, que coordena a sala, anunciou na sexta um limite de 8. Ataliba, diretor comercial, respondeu ao e-mail com um polegar para cima.

Na quarta, há 11 modelos abertos. Os três a mais vieram dele, um de cada vez, pela porta e não pela lista. Com 8 abertos e 2 saídas por dia, um modelo fica cerca de 4 dias na sala. Com 11, fica 5,5. Vera, a modelista, faz a pergunta que todos guardam: "o limite é para todo mundo ou é para a gente?".

### O que havia em cada furo
Rosângela não foi à sala dele com a conta. Foi com uma pergunta: "o que estava em jogo em cada um?". As respostas são diferentes entre si.

- **O primeiro** era de um cliente que decide na feira, dali a nove dias. Ataliba tinha prometido o modelo antes de o limite existir.
- **O segundo** era um favor a um representante antigo, sem data nenhuma.
- **O terceiro** era "só trocar a cor". Trocar a cor ocupa a mesa de corte como qualquer outro.

Ataliba também tem razão em algo. Ninguém lhe perguntou nada antes de fixar o número. O polegar queria dizer "vi", e Rosângela leu "aceito". Ele vive de pedidos que chegam sem aviso, e as metas da equipe dele vencem no fim da feira. Ela tem outra coisa a proteger: na semana passada, garantiu a três clientes menores que a vez deles não seria trocada.

### Três respostas possíveis
| Resposta | O que se ganha | O que se perde |
|---|---|---|
| Fazer os três e não comentar | Paz com a diretoria nesta semana | A sala aprende que o número vale para quem não tem sala |
| Recusar os três pela regra | Coerência | O cliente da feira, e uma regra que Ataliba nunca aceitou |
| Reservar 2 das 8 vagas para o comercial, com escolha dele | Ele decide o que entra, sem passar do total | As outras áreas ficam com 6, e o privilégio passa a estar escrito |

Ela propôs a terceira, e pediu que ele a anunciasse. Ataliba pôs o cliente da feira em uma das vagas, a cor na outra e telefonou ao representante. Na quinta, disse à sala: "abri três sem perguntar o que eu estava empurrando. As minhas vagas são duas".

**O preço.** Duas vagas com dono podem ficar vazias em uma semana fraca, e a sala não pode usá-las sem perguntar. Uma compradora de outra área perguntou, com razão, por que o comercial tem reserva e ela não. A resposta honesta é que ele tem mais poder para furar, e que a reserva torna esse poder visível e contável. Pode não ser suficiente para ela. A reserva será revista depois da feira.

### Por que o furo de cima custa mais
Tony Simons chamou de **integridade percebida** o quanto as pessoas veem alinhamento entre o que uma chefia diz e o que faz. No artigo que propôs a ideia, ele argumenta que quem observa tende a explicar o desencontro pelo caráter, "é falsa", e não pela situação. Propõe também que, com o tempo, a própria chefia presta menos atenção ao desencontro [@simons2002, p. 14 e 28 do manuscrito]. São proposições, e não medidas. Uma metanálise posterior, com o mesmo autor à frente, encontrou esse alinhamento associado a confiança, a desempenho na tarefa e a ajuda espontânea [@simons2015]. Lemos o resumo dela. São associações, e nenhum dos dois textos trata de limites de trabalho.

A teoria dá um motivo para Rosângela começar perguntando. Vera já tinha a explicação pelo caráter pronta. A visita mostrou uma promessa anterior à regra, um hábito e um engano sobre a mesa de corte.

::: exercicio A exceção veio de quem assinou
Sua equipe combinou no máximo 12 pedidos abertos e termina 3 por dia. Na primeira semana, a diretora que aprovou o limite pôs mais 3, dizendo a cada vez "é só este". Escreva o que diria a ela, em até seis frases, e uma frase para a equipe.
:::
::: solucao
Uma versão: "Os três entraram, e hoje há 15 abertos. Cada pedido passou de uns 4 para uns 5 dias. Preciso entender o que cada um protege, porque talvez o limite tenha esquecido um tipo de trabalho. Se algum tem data de fora, digo o que sai para ele entrar. Se isso vai se repetir, prefiro reservar vagas suas dentro das 12. Você conta à equipe, ou contamos juntas?" À equipe: "a diretora e eu vamos decidir até amanhã o que sai; até lá, ninguém começa o décimo sexto".

**Correção, de 0 a 5.** Traz a conta certa, 4 e 5 dias (1). Pergunta o que há em cada pedido antes de julgar (1). Oferece uma saída que cabe no total (1). Pede que a própria diretora fale com a equipe (1). Não a expõe na mensagem à equipe nem finge que nada houve (1).
:::

**Um degrau acima.** Quem é principal não anuncia um limite antes de conversar com quem tem poder para furá-lo, e trata um polegar em e-mail como leitura, não como acordo. Uma diretora se pergunta quantas regras aprovou sem notar que valiam para ela. A sala não mediu o que Ataliba disse na sexta. Mediu quem entrou pela porta na segunda.

## Do pedido ao resultado: a ferrovia com 19 cartões abertos
O caso é composto e fictício, com números inventados. Uma ferrovia turística vende passeios de trem na serra. A equipe de sistemas tem quatro pessoas que constroem e duas que revisam. Rosimeire é a gerente. Belarmino é o principal. Graciela dirige a operação.

**O pedido.** Em março, Graciela escreve: "quero a venda pela internet pronta para o feriado de junho. Vi que há 19 itens andando, ótimo. O que falta para acelerar?". Dois meses antes, a equipe tinha começado a usar agentes de IA para escrever. Os itens abertos foram de 7 a 19. As entregas ficaram em 5 por semana, como antes.

**O que Rosimeire vê.** Pela lei de Little, de [aula:littleproc], 19 itens com 5 saídas por semana dão 3,8 semanas por item. Com 7, davam 1,4. A equipe parecia quase três vezes mais ocupada e estava quase três vezes mais lenta. Ela reagrupa o quadro pela bola: 4 em trabalho, 8 à espera de leitura, 5 à espera do parceiro das catracas, 2 à espera da própria Graciela.

**As opções, com o que cada uma piora.**

- **Contratar mais uma pessoa para construir.** Aumenta a pilha de leitura, que já tem 8.
- **Aprovar com a revisão automática.** Abre a porta e perde o que só Iolene sabe: que dois trilhos têm horário de manutenção e não podem ser vendidos.
- **Limite 8 no total, com no máximo 3 à espera de leitura.** Obriga a ficar pouco mais de duas semanas sem abrir nada, porque são 11 itens a terminar e saem 5 por semana.

### O que foi dito na sala
Belarmino foi contra o limite. "Os agentes são a primeira coisa em anos que nos deixa tentar três desenhos no lugar de um. Vocês vão desligar isso para o quadro ficar bonito." Ele tinha razão em um ponto: tentar três desenhos melhorou a tela de venda.

Iolene, que revisa, falou por último. "Eu aprovei onze mudanças ontem. Consigo explicar quatro." Ninguém respondeu por alguns segundos.

Graciela perguntou se aquilo era um pedido de mais prazo. Rosimeire respondeu com a troca: "É um pedido de duas decisões suas, que estão paradas há nove dias, e de duas semanas sem começo novo. O feriado continua de pé. O que sai é a loja de lembranças". Graciela decidiu os dois itens ali. Não gostou de perder a loja e disse isso.

### O que ficou por escrito
- Limite 8, até 30 de junho. No máximo 3 à espera de leitura. Quem quiser abrir o quarto ajuda a ler um.
- Tentativas com vários desenhos continuam, fora do quadro, com teto de dois dias. Só o escolhido vira item. Dono: Belarmino.
- O pedido ao parceiro sai preenchido até quinta. Dona: Rosimeire.
- A loja de lembranças volta à lista de fora. Decidiu: Graciela, com o motivo ao lado.
- Um dia por semana, uma terceira pessoa aprende a revisar com Iolene. Nesse dia, constrói-se menos.

### O que ninguém previu
**Os itens incharam.** Com três vagas de leitura, cada mudança passou a trazer dois ou três assuntos, "para aproveitar". Na terceira semana, combinaram um assunto por item. O corte pequeno é de [aula:prpequeno].

**A torneira estava aberta.** Laurindo, que cuida das catracas no parceiro, respondeu ao pedido em dois dias e contou outra coisa. Belarmino tinha pedido, em janeiro, um espaço no sistema deles para guardar as passagens até a primeira cópia. A cópia nunca veio, e o espaço encheu. "Eu ia ligar para reclamar. Como o pedido chegou direito, resolvi responder primeiro." A reserva foi desfeita no mesmo dia e refeita em maio, na véspera do uso.

### O resultado, e quem pagou
Seis semanas depois do acerto, havia 8 itens abertos e tinham saído 33, ou 5,5 por semana. Cada um levava perto de sete dias úteis, contra 19. A venda abriu quatro dias antes do feriado.

```svg alt="Barras de antes e depois. Abertos: de 19 para 8. Dias úteis por item: de 19 para 7. Saídas por semana: de 5 para 5,5" legenda="Compare cada linha da esquerda para a direita. As duas primeiras encolhem muito. A terceira quase não muda, e isso é o esperado."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Menos da metade aberta, quase o mesmo saindo</text><text x="150" y="54" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">antes</text><text x="310" y="54" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">depois</text><g transform="translate(8 80) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 5a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v14a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-14" /><path d="M3 10h18" /><path d="M10 3v18" /></g><text x="38" y="88" font-size="15" fill="#e6edf3" text-anchor="start">itens</text><text x="38" y="108" font-size="15" fill="#e6edf3" text-anchor="start">abertos</text><rect x="112" y="76" width="122" height="30" rx="5" fill="#5b6b7f"/><rect x="272" y="76" width="51" height="30" rx="5" fill="#34d399"/><text x="240.60000000000002" y="97" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">19</text><text x="330.2" y="97" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">8</text><g transform="translate(8 144) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="38" y="152" font-size="15" fill="#e6edf3" text-anchor="start">dias</text><text x="38" y="172" font-size="15" fill="#e6edf3" text-anchor="start">por item</text><rect x="112" y="140" width="122" height="30" rx="5" fill="#5b6b7f"/><rect x="272" y="140" width="47" height="30" rx="5" fill="#34d399"/><text x="240.60000000000002" y="161" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">19</text><text x="325.72" y="161" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">7</text><g transform="translate(8 208) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 13a8 8 0 0 1 7 7a6 6 0 0 0 3 -5a9 9 0 0 0 6 -8a3 3 0 0 0 -3 -3a9 9 0 0 0 -8 6a6 6 0 0 0 -5 3" /><path d="M7 14a6 6 0 0 0 -3 6a6 6 0 0 0 6 -3" /><path d="M14 9a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /></g><text x="38" y="216" font-size="15" fill="#e6edf3" text-anchor="start">saem por</text><text x="38" y="236" font-size="15" fill="#e6edf3" text-anchor="start">semana</text><rect x="112" y="204" width="32" height="30" rx="5" fill="#5b6b7f"/><rect x="272" y="204" width="35" height="30" rx="5" fill="#34d399"/><text x="151.0" y="225" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">5</text><text x="314.2" y="225" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">5,5</text><path d="M262 62V252" fill="none" stroke="#475569" stroke-width="2" stroke-dasharray="6 5"/><rect class="move" x="4" y="70" width="392" height="46" rx="9" fill="none" stroke="#e6edf3" stroke-width="3"><animate attributeName="y" values="70;134;198;70" dur="7s" repeatCount="indefinite" calcMode="spline" keySplines=".7 0 .3 1;.7 0 .3 1;.7 0 .3 1" keyTimes="0.000;0.333;0.667;1.000"/></rect><text x="200" y="284" font-size="15" fill="#a9b7c6" text-anchor="middle">Seis semanas, números inventados.</text></svg>
```

Os dois tempos vêm da divisão de abertos por saídas. Valem quando o ritmo é estável, e o começo do limite não era: leia como ordem de grandeza. A meia entrega a mais por semana pode ter vindo da terceira revisora, da loja que saiu ou do acaso de seis semanas.

**Quem ganhou.** Quem comprou passagem, Iolene e o parceiro, que recuperou o espaço. **Quem perdeu.** A equipe da loja, que esperou até agosto. Belarmino, que passou a ver os agentes parados parte do dia e levou um mês para achar isso aceitável. E Graciela, que ficou duas semanas sem uma novidade para contar ao conselho.

**Hora de mudar.** Se a terceira pessoa revisar sozinha, o teto de leitura sobe para 4 ou 5. Se a fila de fora passar de 20, a conversa deixa de ser sobre limite e passa a ser sobre gente ou escopo.

## Quando não usar um limite
- **Quando esperar fora é mais perigoso que esperar dentro.** O caso das ambulâncias.
- **Quando os tamanhos são muito desiguais e ninguém pode cortá-los.** Primeiro as vagas por tamanho.
- **Quando sobra gente.** Se nunca há fila, o limite é uma regra sem função, e regras sem função ensinam a ignorar regras.
- **Quando a equipe não escolhe o que começa.** Se pedidos entram por ordem de fora, o limite pune quem não decide. O acordo precisa ser feito com quem manda pedir.
- **Em uma emergência real.** Durante uma enchente, começa-se tudo o que salva alguém. Volte ao limite depois, em data marcada.

# agora
## Para segunda-feira: o acordo em meia página
Preenchido para a equipe fictícia da biblioteca. O que protege o limite são as linhas do fim.

| Cláusula | O que combinamos |
|---|---|
| O que conta | Todo pedido entre "alguém começou" e "a página está no ar", com as esperas |
| Quanto | 6, até 27 de fevereiro |
| Tamanho máximo | 8 dias de trabalho. Acima disso, dividimos |
| Quem escolhe o próximo | Helena, na segunda e na quinta, na lista pública |
| Exceção | Helena autoriza; na falta dela, Yara. Até 2 por mês. Entra além do limite e sai em até 5 dias |
| Item travado há mais de 10 dias | Volta à lista de fora, com aviso a quem pediu e a condição para voltar |
| Quem não pode começar nada | 1. destrava; 2. ajuda no mais velho; 3. revisa; 4. aprende uma etapa nova |
| O que publicamos toda sexta | Entregues na semana, idade do mais velho, tamanho da fila de fora, exceções do mês |
| O que não fazemos | Contar itens por pessoa |
| Quando mudamos o número | Em 27 de fevereiro, de um em um, com os números na mesa |

## A folha que sobe para a direção, preenchida e em branco
Uma página, toda sexta, com a mesma ordem. Esta é a da ferrovia, na semana em que o limite começou.

| Campo | Preenchido |
|---|---|
| Uma decisão, de quem, até quando | Vender ou não os vagões abertos em dia de chuva. Graciela, até terça |
| Abertos e limite | 14 abertos, limite 8. Sem abrir nada até o dia 9 |
| Onde está a bola | Conosco 4, leitura 6, parceiro 3, direção 1 |
| O mais velho | Cadastro de grupos, 31 dias. Espera o parceiro desde o dia 2 |
| O que cobra enquanto espera | Nada, depois que a reserva no parceiro foi desfeita |
| Fila de fora | 14 pedidos; saem cerca de 5 por semana |
| O que saiu e já se usa | Escolha de assento, desde quarta |
| O que não sabemos | Se a leitura aguenta 3 vagas na semana do feriado |

A linha do que não sabemos é a que mais custa escrever e a que evita a surpresa. Para copiar:

```
Quadro para quem decide. Semana de ____.
Decisão que peço: ____. De quem: ____. Até: ____.
Se a decisão não vier: ____.
Abertos: ____. Limite: ____. Exceções no mês: ____.
A bola: conosco ____, leitura ____, outra organização ____, quem lê esta folha ____.
O mais velho: ____, com ____ dias. Espera: ____.
Cobra enquanto espera: ____, por dia: ____. De quem é a conta: ____. Desfazer em: ____.
Fila de fora: ____ pedidos. Saem por semana: ____.
Saiu e já se usa: ____.
O que não sabemos: ____.
```

## Três cargos olham o mesmo quadro
A situação é a da ferrovia: 19 abertos, 8 à espera de leitura. O que cada cargo faz, e o que não deve fazer pelos outros:

- **Principal.** Corta o trabalho em partes que se leem sozinhas; diz o que pode ir a agentes e o que fica em uma mão; prepara a segunda e a terceira pessoa que revisa. **Não** fixa o limite sem a gerente, nem negocia com a direção pelas costas dela.
- **Gerente.** Combina o limite, a exceção e a fila de fora; protege horas de leitura; leva a decisão a quem decide. **Não** escolhe o desenho técnico para caber no prazo, nem revisa no lugar de quem falta.
- **Diretora.** Decide o que sai; cumpre o limite que aprovou; paga a revisão junto com a ferramenta. **Não** escolhe o próximo cartão, nem telefona para quem constrói pedindo "só este".

A parte do **não** é a mais desrespeitada, e quase sempre por gentileza. A gerente que revisa à noite para ajudar esconde da diretora que falta gente. A diretora que liga para quem constrói resolve um caso e desfaz o acordo de todos. A delegação em si é de [aula:delegar].

## O que a IA prepara no quadro, e o que alguém assina
**Ela rascunha.** A folha de sexta a partir dos cartões, o pedido preenchido ao parceiro, o aviso a quem ficou de fora.

**Ela compara.** O quadro de hoje com o da semana passada: o que não se mexeu, o que mudou de dono sem ninguém dizer, que cartão tem dois assuntos no título.

**Ela acha.** Itens que esperam a mesma pessoa, e reservas que cobram sem uso.

**A pessoa decide e assina.** O limite, o que sai, quem espera, cada frase que vai a outra organização. O resumo de "por que está parado" também: a máquina lê o cartão, e não a conversa do corredor. Se ela escrever que alguém "não respondeu", confira antes. A pessoa pode estar de folga.

**Como se confere.** Escolha três cartões por sorteio, abra os originais e compare com a folha. Some os grupos da bola: o total precisa bater com os abertos. Peça que cada "parado por" traga a frase do cartão em que se apoia. Sem frase, vira "não sabemos".

## A semana que vem, em 2 horas e 40 minutos
- **Segunda, 40 min.** Contar tudo o que começou e não terminou, com as esperas, e agrupar pela bola.
- **Terça, 45 min.** Escolher o item mais velho parado em outra organização e refazer o pedido com as três marcas.
- **Quarta, 20 min.** Perguntar, item por item, o que cobra enquanto espera, e desfazer uma reserva.
- **Quinta, 25 min.** Conversar a sós com quem tem poder para furar o limite, antes de anunciá-lo.
- **Sexta, 30 min.** Escrever a folha e ler em voz alta uma vez.

Se só houver tempo para um dia, faça a segunda-feira. O número que aparece costuma mudar a conversa da semana inteira.

::: exercicio Vinte agentes e uma gerente contente
Uma equipe tem três pessoas que revisam 4 mudanças por dia cada uma. Os agentes abrem 15. A gerente mostra à diretora: "abrimos 25% mais do que entregamos em janeiro". Calcule a fila depois de 10 dias úteis e a espera de quem chega nesse dia. Escolha um teto de leitura para que ninguém espere mais de um dia e meio. Escreva a frase que a gerente deveria levar no lugar da que levou.
:::
::: solucao
Saem $3 \times 4 = 12$ por dia e entram 15: a fila cresce 3 por dia. Em 10 dias são 30, e a espera é $30/12 = 2{,}5$ dias. Para um dia e meio, o teto é $12 \times 1{,}5 = 18$.

A frase: "Entregamos 12 por dia, o mesmo que a leitura aguenta. O que abrimos a mais está em uma fila de 30. Proponho parar em 18 e usar o tempo dos agentes para preparar testes. A sua decisão é se vale formar uma quarta pessoa para revisar".

**Correção, de 0 a 5.** Acha 12, 30 e 2,5 (1). Acha o teto de 18 (1). Fala de entregues, e não de abertos (1). Diz o que os agentes fazem quando o teto fecha (1). Termina com uma decisão que é mesmo da diretora (1).
:::

## As conversas difíceis, com as palavras
**Com quem quer "só começar".** "Começo hoje e entrego em três semanas, ou começo na quinta e entrego em duas. Qual você prefere?" As contas são da sua equipe; a pergunta serve a qualquer uma.

**Com a chefia que vê alguém sem item.** "Ela está livre porque deixamos essa folga de propósito. É o que faz a página urgente sair em dois dias."

**Com quem ouviu "ainda não".** "O seu pedido é o quarto da fila, e saem quatro por semana. Se alguma coisa mudar, eu aviso. Se o texto mudar, mande agora, enquanto ninguém começou."

**Com você, quando a equipe está sob ameaça.** Limite nenhum compensa falta de gente. Se a fila de fora cresce todo mês, a demanda é maior que a capacidade, e a única função honesta do limite é tornar isso visível para quem pode contratar, cortar ou recusar.

## Exercícios
::: exercicio 1. Básico: quantos estão abertos?
Um quadro mostra: a fazer 9, fazendo 3, esperando resposta 4, em teste 2, pronto para publicar 1, publicado 30. O limite é 8 e vale do começo do trabalho até a publicação. Dá para puxar mais um? Quem decide o próximo passo?
:::
::: solucao
Contam fazendo, esperando, em teste e pronto para publicar: $3 + 4 + 2 + 1 = 10$. O limite foi passado em 2, e nada deve ser puxado. "A fazer" fica fora porque ninguém começou, e "publicado", porque terminou.

O próximo passo não é de quem puxa, é de quem termina: publicar o que está pronto é o mais barato e abre uma vaga hoje; depois, cobrar as quatro respostas. Mesmo assim, ficam 9. O acordo deveria dizer como se chegou a 10.
:::

::: exercicio 2. Básico: a ordem que não atrasa ninguém
Uma pessoa tem três pedidos, A de 4 dias, B de 2 e C de 6, e alterna um dia em cada, na ordem A, B, C. Calcule quando cada um termina. Depois faça em sequência, na ordem em que terminaram, e compare.
:::
::: solucao
Alternando: dia 1 A, 2 B, 3 C, 4 A, 5 B (B termina no 5), 6 C, 7 A, 8 C, 9 A (A termina no 9), 10 C, 11 C, 12 C (C termina no 12). Média: $26/3 \approx 8{,}7$ dias.

Em sequência B, A, C: 2, 6 e 12. Média: $20/3 \approx 6{,}7$. B ganhou 3 dias, A ganhou 3, C não perdeu nada. É o teorema em ação. Fazer A primeiro daria 4, 6 e 12: ainda melhor que alternar, e pior que começar pelo menor.
:::

::: exercicio 3. Intermediário: o preço da exceção
A equipe trabalha com limite 7 e pede, em média, uma exceção permanente: sempre há um oitavo item. Use a tabela da aula para dizer quantas entregas isso traz por mil dias e quanto cada item espera a mais. Escreva a frase para quem pede a exceção.
:::
::: solucao
De 7 para 8, as entregas sobem de 768 para 786: 18 em mil dias, menos de uma a cada 50 dias. O tempo vai de $7/0{,}768 \approx 9{,}1$ para $8/0{,}786 \approx 10{,}2$ dias: 1,1 dia a mais para cada item.

"Podemos manter esta exceção. Ela acrescenta uma entrega a cada dois meses, mais ou menos, e atrasa todas as outras em um dia. Se este assunto vai existir sempre, vamos dar a ele uma das sete vagas."
:::

::: exercicio 4. Intermediário: outra equipe, outro número
Três pessoas, itens de 4 dias de trabalho, 20% de chance de cada item estar travado em um dia. Calcule as entregas por dia para os limites 3, 4 e 5 e os dias por item. Qual você escolheria se uma entrega valesse 12 dias de espera de um item?
:::
::: solucao
Com $p = 0{,}8$, $c = 3$ e $s = 4$:

- $w = 3$: $E[N] = 2{,}4$; entregas $2{,}4/4 = 0{,}60$ por dia; tempo $3/0{,}60 = 5{,}0$ dias.
- $w = 4$: o ganho é $\frac{0{,}8}{4}\Pr[N_3 \le 2] = 0{,}2 \cdot (1 - 0{,}512) = 0{,}0976$; entregas 0,698; tempo 5,7 dias.
- $w = 5$: o ganho é $0{,}2 \cdot \Pr[N_4 \le 2] = 0{,}2 \cdot 0{,}1808 \approx 0{,}0362$; entregas 0,734; tempo 6,8 dias.

A quarta vaga compensa se a entrega valer mais que $1/0{,}0976 \approx 10$ dias de espera; a quinta, se valer mais que $1/0{,}0362 \approx 28$. Com 12, escolha 4. Pontos extras para quem disser que a resposta muda com a chance de travar, e que medir essa chance vale mais do que discutir o número.
:::

::: exercicio 5. Avançado: prove que o tempo não melhora
No modelo da aula, prove que $T(w) = w/X(w)$ nunca diminui quando $w$ aumenta.
:::
::: solucao
Seja $g_i = X(i) - X(i-1)$, com $X(0) = 0$. Pelo teorema do rendimento decrescente, $g_1 \ge g_2 \ge \dots$. Então $X(w) = g_1 + \dots + g_w$, e $X(w)/w$ é a média dos $w$ primeiros termos.

Acrescentar $g_{w+1}$, que é menor ou igual a todos os anteriores e portanto à média deles, não aumenta a média: $X(w+1)/(w+1) \le X(w)/w$. Invertendo os dois lados, que são positivos, $T(w+1) \ge T(w)$.

O argumento usa só o rendimento decrescente. Vale para qualquer equipe em que a vaga extra nunca renda mais que a anterior, com ou sem a distribuição binomial.
:::

::: exercicio 6. Avançado: por que o melhor para cada um passa do ponto
No modelo de fila da aula, quem chega entra se houver menos de 10 na frente. Explique, sem fórmulas, por que esse número não depende de quantas pessoas chegam por dia, e por que o melhor para o conjunto depende. O que isso diz sobre pedir "bom senso" em épocas de muita procura?
:::
::: solucao
Quem chega compara o que ganha com o que **ele** vai esperar. Isso depende do tamanho da fila à frente e da velocidade de atendimento. Quantos virão depois não o afeta, porque ficam atrás.

O conjunto paga a espera que cada entrada causa a quem vem depois. Quanto mais gente chega, mais pessoas sofrem esse atraso, e menor deve ser o limite: na nossa conta, ele cai de 5 para 3 quando a procura vai de 0,5 para 1,2 por dia, e o individual fica em 10.

O bom senso de cada um não muda justamente quando o do grupo deveria ficar mais rigoroso. Por isso o limite precisa ser combinado em tempos calmos, e escrito.
:::

::: exercicio 7. Avançado: critique a promessa
Um curso anuncia: "Limite o trabalho em andamento e aumente a produtividade. Estudo com 8 mil itens comprova a relação entre WIP e desempenho". Escreva uma crítica em até dez linhas, com o que o estudo achou, uma explicação compatível com ele e o que você aceitaria dizer no lugar.
:::
::: solucao
O estudo achou relação, e a da produtividade tem o sinal contrário ao do anúncio: mais itens abertos vieram com mais produtividade. A relação com o prazo tem o sinal prometido, mas é em parte aritmética.

Uma explicação compatível: os times estavam no trecho em que a vaga extra ainda rende. Outra: meses melhores produzem mais começos e mais entregas. Correlação em cinco times de uma empresa não separa as duas.

No lugar, eu diria: "um limite costuma encurtar o tempo de cada item. Se vai aumentar ou reduzir as entregas depende de onde a equipe está hoje, e isso se descobre medindo os dois números por algumas semanas". A frase vende menos. O autor do estudo pede repetição em outros contextos, e o anúncio diz "comprova".
:::

::: exercicio 8. De qualificação: o limite que melhorou tudo, menos a fila
**O caso, fictício.** O setor de projetos de uma cooperativa de energia analisa pedidos de ligação de painéis solares. Tem 8 analistas. Em janeiro adotou limite 10, contado do começo da análise ao parecer. Os dados, antes e depois de seis meses:

- dias dentro do quadro: de 34 para 12;
- pareceres por mês: de 41 para 40;
- pedidos novos por mês: de 40 para 46;
- fila antes do quadro: de 15 para 58 pedidos; ninguém a publicava;
- 70% dos pedidos são casas, com 1 a 2 dias de análise; 30% são comércios e indústrias, com 10 a 25 dias;
- a entrada no quadro é por ordem de chegada;
- exceções: 31 em seis meses, todas autorizadas pela presidência;
- só 2 dos 8 analistas assinam pareceres de indústria;
- a pesquisa com a equipe mostra menos cansaço;
- as reclamações de moradores dobraram.

A presidência quer apresentar o resultado, "prazo caiu 65%", em um congresso. A ouvidoria quer acabar com o limite. Escreva um parecer de até duas páginas.
:::
::: solucao
**O que aconteceu, pelo que os dados permitem.** O prazo dentro do quadro caiu 65%, e a frase é verdadeira. O tempo de quem pede, provavelmente, subiu. Com 58 na fila e 40 pareceres por mês, quem chega hoje espera cerca de um mês e meio antes de entrar, contra uns 11 dias em janeiro. Somando dentro e fora: de perto de 45 dias para perto de 55. É uma estimativa grosseira, e já desaconselha levar ao congresso o número de dentro.

O limite não causou o crescimento da fila. A procura subiu 15%, e as entregas ficaram iguais. Com 46 entrando e 40 saindo, a fila cresce 6 por mês com qualquer limite. A presidência premia a peça errada, e a ouvidoria culpa a mesma peça.

**O que o limite pode estar piorando.** A mistura de tamanhos. Com entrada por ordem de chegada e só 10 vagas, alguns casos de indústria ocupam o quadro e seguram casas de um dia do lado de fora. É o caso em que limitar aumenta o tempo total. As duas assinaturas para indústria agravam: esses itens ficam mais tempo em cada vaga.

**O que os dados não dizem.** Se a queda do cansaço vem do limite. Quanto as 31 exceções deslocaram. Se as reclamações vêm da espera maior ou do silêncio sobre ela. O valor inicial da fila, que ninguém publicava, pode estar subestimado.

**Recomendação.** (1) Publicar a fila de fora, com posição e prazo provável, nesta semana. (2) Dividir as vagas: seis para casas e quatro para os grandes, para começar. (3) Preparar mais dois analistas para assinar indústria. (4) Exceções: no máximo duas por mês, com o deslocado avisado. (5) Levar à presidência a conta que importa: faltam seis pareceres por mês, e nenhum limite os produz. Rever em oito semanas.

**Outra resposta defensável.** Tirar as casas do quadro e atendê-las em um mutirão semanal, com o limite só para os grandes. É mais rápido de fazer, e corre o risco de o mutirão ser cancelado na primeira semana difícil.

**O que mudaria a opinião.** Se o tempo total por tipo mostrasse casas entrando em poucos dias, a mistura não seria o problema. Se a procura voltasse a 40, a fila pararia de crescer, e a dívida de 58 poderia ser paga com um esforço de prazo marcado.

**Como corrigir.** Dois pontos por somar dentro e fora; dois por notar que entram mais do que saem; dois por ligar os tamanhos à ordem de chegada; um pelas duas assinaturas; um por tratar as exceções sem acusar a presidência; dois por propor algo reversível, com data. Quem defende o congresso com o número de 65%, sem ressalva, não passa. Quem manda acabar com o limite sem explicar o que aconteceria com os 34 dias fica com no máximo três.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em que ponto da curva as equipes trabalham: antes ou depois do trecho plano?

**Método.** Doze equipes que já registram começo e fim de cada item. Por quatro meses, a cada quinzena, o limite de cada uma sobe ou desce um, por sorteio, em torno do valor habitual. A equipe sabe do limite da quinzena, e não do seguinte.

**Dado.** Entregas por quinzena, tempo de cada item, itens livres por dia em uma amostra de dias, tamanho estimado de cada item antes de começar, fila de fora.

**Análise.** Para cada equipe, o efeito de uma vaga a mais nas entregas e no tempo. Compare com o que a fórmula prevê a partir da chance de travar que foi medida. A pergunta não é se o efeito é zero, e sim se a previsão acerta o sinal e a ordem de grandeza.

**Ameaças à validade.** O efeito de uma quinzena invade a outra, porque itens atravessam a troca; descarte os primeiros dias. Uma vaga muda pouco: doze equipes talvez sejam poucas para ver o efeito nas entregas, e isso deve ser calculado antes. E mexer no número chama atenção para ele, o que por si só pode mudar o comportamento.

**Ética.** Nenhum resultado por pessoa. Qualquer equipe pode voltar ao seu número no dia em que quiser.

# lembrar
## O que está em disputa hoje
::: debate O limite funciona pela matemática ou pelo comportamento?
Hopp e Spearman dão uma explicação de fluxo: além de um ponto, mais trabalho só alonga o tempo, e um teto explícito impede que se passe dele [@hopp2004]. Schultz e colegas mostram outra coisa em laboratório: com pouco estoque, as pessoas mudam de velocidade, e supor que elas são independentes erra a previsão [@schultz1998]. O estudo de Milão acrescenta uma terceira: o limite resiste a pressões que cada pessoa, sozinha, não consegue recusar [@coviello2010].

A diferença importa na hora de copiar. Se é matemática, funciona até com quem não acredita. Se é comportamento, depende de como as pessoas o vivem. Se é resistência à pressão, só funciona quando alguém com poder sustenta o "ainda não". A posição desta aula é que o prazo é principalmente matemática, a quantidade entregue é principalmente comportamento, e a sobrevivência do limite é principalmente poder. Nenhum estudo que encontramos separa os três.
:::

::: debate Um número para o time ou um número para cada pessoa?
Os estudos sobre pessoas, no pronto-socorro e no código, encontram um máximo individual [@kc2014; @vasilescu2016]. O modelo desta aula é coletivo e trata as pessoas como intercambiáveis.

Um limite por pessoa protege quem não sabe recusar. Tem dois custos: esconde a ajuda, porque terminar o item da colega não abre vaga para mim, e convida a contar itens por pessoa. Um limite do time favorece a ajuda e deixa que alguém fique com cinco sem que o quadro acuse. Uma saída é ter o limite do time na parede e o individual só como pergunta em conversa particular: "quantas coisas estão com você agora?".
:::

::: debate Folga é desperdício?
Uma tradição vê pessoa parada como perda. A leitura de Hopp e Spearman é oposta: a variação será amortecida por estoque, por tempo ou por capacidade, e só se escolhe por qual [@hopp2004]. Quem corta a folga das pessoas não elimina a perda. Transfere para quem espera, que não aparece em nenhuma planilha de custo.
:::

## Problemas em aberto, e como investigá-los
::: aberto Existe um limite que sirva de ponto de partida para equipes de conhecimento?
O estudo com cinco times considera difícil indicar um valor ótimo e pede repetição em outros contextos, com medidas de qualidade [@sjoberg2018]. A síntese brasileira encontra o fluxo entre os benefícios mais apoiados do Kanban, sem dizer qual limite o produz [@santos2018].

*Como investigar:* o experimento da parte anterior, com a chance de travar medida em cada equipe. *Ameaça:* o tamanho dos itens muda junto com o limite, e confunde tudo.
:::

::: aberto O que acontece com quem fica do lado de fora?
A maior parte das medidas que lemos começa quando o trabalho começa. O caso das ambulâncias mostra que o dano pode morar antes disso [@hssib2023].

*Como investigar:* acompanhar pedidos desde o primeiro contato, em organizações que adotam o limite em datas diferentes, e registrar também as desistências. *Ameaça:* quem desiste não aparece em nenhum sistema. Será preciso procurar.
:::

::: aberto Qual é o limite quando programas começam trabalho sozinhos?
Agentes de linguagem abrem tarefas em segundos. Um relato de 2026 descreve um quadro para eles em que a função do limite cabe a um planejador, o único que pode marcar uma tarefa como pronta para começar [@hunt2026, p. 2]. As autorias trabalham na empresa que faz o sistema, e a escolha não é comparada com outras.

Nossa inferência, a partir do modelo: se produzir ficou barato e **revisar** continua sendo de pessoas, o $c$ da fórmula é o número de quem revisa, e não o de agentes. Dez agentes e uma revisora são uma equipe de uma pessoa com muita coisa aberta. *Como investigar:* variar por sorteio quantas tarefas os agentes podem ter à espera de revisão, e medir tempo até o uso, defeitos encontrados depois e cansaço de quem revisa. *Ameaça:* a tecnologia muda em meses, e o resultado precisa ser sobre a etapa humana.
:::

## O que faria esta aula mudar de conclusão
- **"Comece perto do número de pessoas, com folga."** Cairia se, em equipes sorteadas, limites duas vezes maiores dessem o mesmo tempo total, de fora e de dentro, e mais entregas.
- **"O travado conta."** Cairia se tirá-lo da conta não fizesse o número de travados crescer.
- **"A folga compra prazo."** Cairia se equipes com todos ocupados o tempo inteiro entregassem com a mesma rapidez. A teoria das filas diz que não. Um dado bem colhido teria a última palavra.
- **"Publique a fila de fora."** Cairia se a publicação aumentasse as pressões por exceção a ponto de destruir o limite. É possível, e vale observar.

## O que levar para uma entrevista ou uma reunião
Se perguntarem "qual é o limite ideal?", devolva três perguntas: quantas pessoas podem pegar qualquer item? Em um dia comum, que parte dos itens está travada? Quanto custa a quem espera um dia a mais? Com as três respostas, o número sai em cinco minutos. Sem elas, qualquer número é um palpite.
