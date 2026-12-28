# ideia
## A vaidade mora na relação entre o número e quem olha
Na primeira passada, Selma fez a pergunta que desmontou o painel de Raul: "o que você fez diferente na última vez que ele subiu?" Repare no que ela **não** disse. Ela não disse que o total estava errado. Ele estava certo até a última unidade.

O nome "métrica de vaidade" costuma cair sobre o número, como se fosse um defeito de fabricação. Isso leva a listas prontas: curtidas são vaidade, receita não é. A lista falha no primeiro caso difícil. O total de cadastros não diz a Raul se a campanha funcionou. Para quem contrata o servidor que guarda esses cadastros, o mesmo total decide a compra do mês que vem.

::: definicao Métrica de vaidade, nesta aula
Um número é de vaidade **para uma pessoa, em um período**, quando duas coisas acontecem juntas: nenhum valor plausível dele mudaria o que essa pessoa faz, e ver o valor subir a deixa satisfeita. Sem a primeira condição, ele é um instrumento. Sem a segunda, ele é só um número parado.
:::

A definição tem duas consequências. A pergunta passa a ser "vaidade para quem?", e isso permite tirar o número de uma tela sem apagá-lo de outra. E o adjetivo deixa de ser insulto. Quem criou o painel do total pode ter feito um bom trabalho para uma pergunta que acabou.

## O nome nasceu em empresas novas e mudou de sentido nas redes
Quem popularizou a expressão foi Eric Ries, que escreve sobre empresas iniciantes. Em um texto de 2009 ele escolheu o exemplo preferido: os *hits*, a contagem de arquivos servidos por um site. O número conta um processo técnico, e não gente. É bruto, e não por cliente. Quase ninguém entende o que entra nele. E não diz o que o causou [@ries2009].

O argumento mais interessante do texto vem depois, e quase não é repetido. Quando o número sobe, cada área atribui a alta ao que estava fazendo naquela semana. Quando cai, a culpa é de outra. Com o tempo, cada equipe vive em uma realidade própria, e a conversa sobre o que fazer fica impossível [@ries2009]. É relato de experiência, sem medida. Ele descreve um dano que a tela não mostra: um número sem causa conhecida serve de prova para **todas** as histórias ao mesmo tempo.

Richard Rogers, pesquisador de mídias digitais em Amsterdã, levou a palavra para outro lugar em 2018. Ele reconhece a origem nos negócios e acrescenta que o termo também descreve bem a atração por números que dizem como cada um está indo na internet, e o ato vaidoso de mostrá-los. Daí uma pergunta que Ries não fez: o número mede o comportamento ou o provoca? Um placar de influência convida a pessoa a continuar se apresentando para o placar [@rogers2018, p. 450, 453].

| | Ries (2009) | Rogers (2018) |
|---|---|---|
| Onde está o problema | O número não aponta causa nem ação | O número alimenta a exibição de si |
| Quem sai prejudicado | A equipe que precisa escolher | O assunto público que some atrás do placar |
| O que pôr no lugar | Números ligados a uma ação testável | Medidas de preocupação, compromisso e posição em torno de uma causa |
| O que a definição deixa escapar | Usos legítimos que não são decisão | O caso em que ninguém se exibe, e o número só está velho |

Nesta aula o critério de corte vem de Ries: a decisão. O aviso vem de Rogers: se Raul abre cada reunião com o total, o total já está ensinando a empresa a gostar de cadastro.

## Um total não perde informação; ele esconde o gesto
Há uma explicação apressada para o defeito dos acumulados: "eles jogam informação fora". A conta mostra que não.

Chame de $n_t$ os cadastros novos do mês $t$ e de $T_t$ o total. Então

$$ T_t = n_1 + n_2 + \dots + n_t \qquad\text{e}\qquad n_t = T_t - T_{t-1} $$

Quem tem a série inteira dos totais recupera cada mês por subtração. As duas séries carregam a mesma informação. O que muda é o que o **olho** recebe.

::: teorema O total sobe mesmo quando a atividade não cresce
Suponha que entrem $n$ pessoas por mês, sempre o mesmo número, e que a cada mês uma fração $c$ das ativas vá embora, com $0 < c < 1$. O total de cadastros cresce sem limite. O número de pessoas ativas nunca passa de $n/c$.
:::

::: demonstracao
O total depois de $t$ meses é $T_t = nt$, que cresce sem limite. Seja $A_t$ o número de ativas depois de contadas as saídas e a entrada do mês, com $A_0 = 0$ e $A_t = (1-c)A_{t-1} + n$. Se $A_{t-1} \le n/c$, então $A_t \le (1-c)\,n/c + n = n/c$. Como $A_0 = 0 \le n/c$, a desigualdade vale para todo $t$, por indução. Além disso, a distância até o teto encolhe a cada mês: $n/c - A_t = (1-c)(n/c - A_{t-1})$. Logo $A_t$ se aproxima de $n/c$ e para por ali.
:::

Ponha números, inventados. Entram 500 pessoas por mês, e 20% das ativas somem a cada mês. O teto é $500/0{,}2 = 2.500$.

| Mês | Total de cadastros | Pessoas ativas |
|---|---|---|
| 1 | 500 | 500 |
| 6 | 3.000 | 1.845 |
| 12 | 6.000 | 2.328 |
| 24 | 12.000 | 2.488 |
| 36 | 18.000 | 2.499 |

```svg alt="Duas linhas em 36 meses. O total de cadastros sobe em reta até 18.000. As pessoas ativas sobem no começo e param perto de 2.500" legenda="As duas linhas nascem das mesmas entradas: 500 por mês. A cheia só soma. A tracejada também perde quem sai. Números inventados, conta da aula."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M44 34V206H384" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M53.0 201.6L368.0 46.0" stroke="#6aaeff" stroke-width="4" fill="none"/><path d="M53.0 201.6L62.0 198.0L71.0 195.2L80.0 192.9L89.0 191.1L98.0 189.6L107.0 188.4L116.0 187.5L125.0 186.8L134.0 186.2L143.0 185.7L152.0 185.3L161.0 185.0L170.0 184.8L179.0 184.6L188.0 184.4L197.0 184.3L206.0 184.2L215.0 184.1L224.0 184.0L233.0 184.0L242.0 183.9L251.0 183.9L260.0 183.9L269.0 183.9L278.0 183.8L287.0 183.8L296.0 183.8L305.0 183.8L314.0 183.8L323.0 183.8L332.0 183.8L341.0 183.8L350.0 183.8L359.0 183.8L368.0 183.8" stroke="#facc15" stroke-width="4" fill="none" stroke-dasharray="9 5"/><circle class="pulso" r="6" fill="#6aaeff"><animateMotion dur="5s" repeatCount="indefinite" path="M53.0 201.6L368.0 46.0"/></circle><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M53.0 201.6L62.0 198.0L71.0 195.2L80.0 192.9L89.0 191.1L98.0 189.6L107.0 188.4L116.0 187.5L125.0 186.8L134.0 186.2L143.0 185.7L152.0 185.3L161.0 185.0L170.0 184.8L179.0 184.6L188.0 184.4L197.0 184.3L206.0 184.2L215.0 184.1L224.0 184.0L233.0 184.0L242.0 183.9L251.0 183.9L260.0 183.9L269.0 183.9L278.0 183.8L287.0 183.8L296.0 183.8L305.0 183.8L314.0 183.8L323.0 183.8L332.0 183.8L341.0 183.8L350.0 183.8L359.0 183.8L368.0 183.8"/></circle><text x="196" y="84" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">total de cadastros</text><text x="372" y="36" font-size="16" fill="#6aaeff" text-anchor="end" font-weight="700">18.000</text><text x="300" y="170" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">pessoas ativas</text><text x="376" y="200" font-size="16" fill="#facc15" text-anchor="end" font-weight="700">2.499</text><text x="53" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><text x="152" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">12</text><text x="260" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">24</text><text x="368" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">36</text><text x="214" y="249" font-size="15" fill="#a9b7c6" text-anchor="middle">meses</text></svg>
```

Entre o segundo e o terceiro ano, a rede ganhou 11 pessoas ativas e 6.000 cadastros. A frase "crescemos 50% no ano" é verdadeira. Ela descreve o passado inteiro da empresa, somado. A pergunta de Raul era sobre o trimestre.

## Números bons também envelhecem, e por quatro caminhos
Até aqui o problema parecia de nascença. Muitas vezes é de idade. Sandra van Thiel e Frans Leeuw chamam de paradoxo do desempenho a ligação fraca entre o indicador e o desempenho que ele devia mostrar. A causa que apontam é um desgaste: com o tempo, os indicadores perdem a capacidade de separar o bom do ruim. Eles organizam o desgaste em quatro processos, tirados de um trabalho de Marshall Meyer e Vipin Gupta de 1994, que não abrimos [@thiel2002, p. 271].

O artigo é teórico, com exemplos do setor público de vários países. A última coluna é desta aula: cada tipo de desgaste pede um destino diferente.

| Processo | O que aconteceu | Como aparece no painel | Destino |
|---|---|---|---|
| Aprendizado de verdade | Todos ficaram bons naquilo | Linha reta perto de 100% | Aposentar com festa e vigiar por amostra |
| Aprendizado torto | As pessoas aprenderam o que o número olha | Número ótimo, reclamação igual | Trocar a medida; veja [aula:goodhart] |
| Seleção | Quem ia mal saiu do grupo | Média melhora sem ninguém melhorar | Comparar os mesmos participantes |
| Supressão | A diferença existe, e ninguém quer falar dela | Todos "dentro do esperado" | Manter, e mudar a reunião |

O primeiro caso é o mais bonito e o menos lembrado. Um número pode merecer aposentadoria **porque funcionou**. A quarta linha avisa o contrário: há números sem uso que são justamente os que incomodam. Aposentá-los porque "ninguém comenta" termina o serviço de quem não queria comentar.

## Os arquivos públicos estudam isto há setenta anos
A regra da primeira passada diz: há decisão, o painel fica. É uma boa primeira pergunta. Ela é estreita, e quem mostra isso melhor é uma profissão que vive de escolher o que guardar.

Em 1956, Theodore Schellenberg escreveu, para os Arquivos Nacionais dos Estados Unidos, um boletim sobre avaliar documentos públicos. Ele separou dois valores. O **primário** é o que o documento tem para quem o criou: administrar, pagar, cumprir a lei. O **secundário** é o que ele terá para outras pessoas, muito depois. O secundário se divide em dois: a prova de como o órgão funcionava e a informação sobre as pessoas e as coisas de que ele tratou [@schellenberg1956].

O mesmo texto recusa o atalho que Plínio queria. Não há técnica que transforme a decisão de valor em operação mecânica, e o único descarte barato seria destruir tudo [@schellenberg1956].

Traduzido para a manhã da revisão, um painel pode ter quatro razões para existir, e só a primeira é decisão corrente.

| Razão | Pergunta que a revela | Onde ele deve morar |
|---|---|---|
| **Decisão** | O que você faz diferente quando ele muda? | Na tela de quem decide |
| **Prova** | Alguém pode exigir isto de nós? Que lei ou contrato? | Guardado, com prazo e responsável |
| **Memória** | Alguém vai querer comparar com hoje daqui a três anos? | Congelado, uma cópia com data |
| **Celebração** | A quem ele agradece? | No mural, com o nome certo |

O mapa de 2023 não decide nada. Pode ser memória: quais lojas existiam e por que fecharam. Memória não precisa de atualização de hora em hora. Uma cópia parada resolve, e as 72 horas de máquina por mês somem.

## Aposentar são cinco gestos, do mais leve ao definitivo
A palavra "apagar" junta coisas muito diferentes. Separá-las tira o medo da conversa.

1. **Tirar da frente.** O painel existe, e sai da primeira página.
2. **Congelar.** Para de atualizar e ganha uma tarja com a data.
3. **Bloquear.** Quem tenta abrir encontra um aviso e um jeito de pedir de volta.
4. **Arquivar.** Sai do sistema de painéis. A definição e a última cópia ficam guardadas.
5. **Apagar.** Não volta.

Os quatro primeiros têm volta, com custo crescente. O quinto não tem. A maior parte do alívio (menos opções na tela, menos custo de atualização, menos dúvida sobre qual vale) chega nos três primeiros. Por isso não há pressa para o quinto, com uma exceção, que a seção "Linha a linha" explica: dado pessoal guardado sem finalidade.

## O que fica com as aulas vizinhas
Descobrir se um painel **mudou** uma escolha recente, com método, é [aula:cincodecisoes]. Escolher um bom indicador é [aula:bomkpi]. O que fazem as pessoas quando o número vira meta é [aula:goodhart]. A folha da diretoria é [aula:execpainel], e medir o uso de um conjunto de dados é [aula:metricadado]. Aqui a pergunta vem depois de todas essas: **já sabemos que este número não muda nada; como ele sai, sem levar junto algo que importava?**

# imagine
## O hodômetro também decide, só que em outro dia
**Onde acerta.** Os dois mostradores são verdadeiros, e só um muda os próximos quilômetros. A diferença está na pergunta de quem dirige agora.

**Onde engana.** A cena faz do hodômetro um enfeite. Ele decide a troca de óleo, a revisão e o preço na venda. Quem o arrancasse do painel por inútil ficaria sabendo disso na oficina. Ele só não serve para a **próxima meia hora**. Muitos números acusados de vaidade são hodômetros: valem em outra data, para outra pessoa.

**O que esconde.** O painel do carro foi desenhado por alguém que podia pôr os dois lado a lado. Em uma reunião de vinte minutos, cada número na tela tira tempo de outro. E o carro não tem quem aplauda quando o hodômetro sobe. Na empresa, há uma pessoa que construiu aquele painel, uma que o apresenta e uma que gosta do que ele diz sobre o trabalho dela. O número sai mais depressa que o significado.

# preveja
## Quase ninguém pensa em tirar
Peça a dez pessoas para melhorar um painel. Você vai receber dez coisas para acrescentar. Gabrielle Adams e colegas mostraram, em oito experimentos, que as pessoas deixam de ver a melhora que vem de **remover** algo. Isso acontece mais quando a tarefa não lembra essa possibilidade, quando há uma chance só de pensar e quando a cabeça está ocupada [@adams2021].

Um resultado tão citado merece repetição. Adrien Fillon e colegas repetiram três dos experimentos com 477 adultos na França, com o plano registrado antes. Vieram 1.155 ideias de acrescentar e 297 de tirar. Lembrar às pessoas que elas podiam "acrescentar ou tirar" multiplicou por 2,5 a chance de aparecer ao menos uma ideia de remoção [@fillon2025].

Lemos os dois estudos no resumo. As tarefas são de laboratório, e não painéis de uma rede de lojas. A sugestão que sai daí custa uma frase na pauta: em vez de "como melhoramos o painel?", escreva **"o que tiramos do painel?"**. São duas reuniões diferentes.

## O silêncio pesa menos do que parece
Plínio manda o aviso. Passam trinta dias, e ninguém responde. O que ele aprendeu? Depende de quanta gente que usa costuma responder a avisos.

Chame de $p$ a chance, antes do aviso, de alguém precisar do painel. Chame de $q$ a chance de essa pessoa responder. Depois do silêncio, a chance de alguém precisar é

$$ \Pr[\text{precisa} \mid \text{silêncio}] = \frac{p(1-q)}{p(1-q) + (1-p)} $$

| Chance antes | Responde 30% das vezes | Responde 50% | Responde 90% |
|---|---|---|---|
| 5% | 3,6% | 2,6% | 0,5% |
| 20% | 14,9% | 11,1% | 2,4% |
| 50% | 41,2% | 33,3% | 9,1% |

Olhe a primeira coluna. Se só 30% das pessoas leem avisos, o silêncio quase não muda o que Plínio já achava. Um e-mail a uma lista de quatrocentas pessoas costuma viver nessa coluna. Bloquear o painel por alguns dias vive na terceira: quem tenta abrir descobre na hora. É a razão para o passo do bloqueio existir **entre** o aviso e o arquivo.

## Noventa dias dizem muito sobre o frequente e quase nada sobre o anual
A regra da primeira passada olhou 90 dias. Que chance ela tem de deixar passar um uso que existe? Suponha um uso anual em data fixa, como o balanço de Selma, e uma revisão marcada em dia qualquer. A janela de 90 dias pega o uso com chance $90/365$. Perde em 75% das vezes.

```svg alt="Barras com a chance de não ver um uso anual de data fixa: 92 por cento com 30 dias, 75 com 90, 51 com 180 e zero com 365" legenda="Quanto mais curta a janela, mais o balanço de Selma parece abandonado. Conta da aula para um uso por ano, em data fixa, com revisão em dia qualquer."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">chance de não ver um uso anual</text><path d="M20 206H384" stroke="#94a3b8" stroke-width="2"/><rect x="34" y="72.6" width="56" height="133.4" rx="3" fill="#fb8b8b"/><text x="62" y="62.6" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">92%</text><text x="62" y="230" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">30</text><rect x="126" y="97.2" width="56" height="108.8" rx="3" fill="#fb8b8b"/><text x="154" y="87.2" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">75%</text><text x="154" y="230" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">90</text><rect x="218" y="132.1" width="56" height="74.0" rx="3" fill="#facc15"/><text x="246" y="122.0" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">51%</text><text x="246" y="230" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">180</text><rect x="310" y="206.0" width="56" height="3.0" rx="3" fill="#34d399"/><text x="338" y="196.0" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">0%</text><text x="338" y="230" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">365</text><text x="200" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">dias de registro observados</text></svg>
```

Para usos que caem ao acaso, a conta muda pouco. Um uso que acontece em média uma vez por ano fica invisível em 90 dias com chance $e^{-90/365} \approx 78\%$. Quatro vezes por ano, 37%. Doze, 5%. A janela serve para achar o que é usado todo mês. Para o anual, só um ano inteiro de registro, ou uma pergunta a quem fecha o balanço.

## "Se ninguém pegou até hoje, ninguém pega mais"
As bibliotecas discutem essa previsão desde os anos 1970, com registros de empréstimo em vez de cliques. O estudo mais famoso acompanhou os livros comprados em 1969 pela biblioteca central da Universidade de Pittsburgh. Ao fim de 1975, 40% nunca tinham sido emprestados, e 14% tinham saído uma vez só. Para um livro parado há seis anos, a chance de algum dia sair foi calculada em uma em cinquenta. Contamos o estudo pela resenha publicada por Maurice Line, que elogia e aponta falhas [@line1979, p. 557].

Parece o argumento de Plínio com capa dura. Só que outra biblioteca encontrou outra coisa. Jonathan Eldredge acompanhou, em uma biblioteca de saúde do Novo México, os livros comprados em 1993. Em quatro anos, 84% tinham circulado. Somando o uso dentro da biblioteca, 90,7% tinham sido usados ao menos uma vez [@eldredge1998].

As duas leituras ensinam juntas. Tempo parado é um bom sinal, e melhora com a duração da janela. O número, porém, é da casa em que foi medido: "40% de tudo é inútil" não viaja. E o que se conta importa. Eldredge ganhou quase sete pontos quando incluiu quem lê na mesa e devolve à estante, sem passar pelo balcão. Todo painel tem leitores assim.

# rodar
## Dois totais quaisquer sobem juntos
Raul tem uma prova do efeito das campanhas: o total de cadastros acompanha o total gasto em anúncios há dois anos. O gráfico é lindo. O programa abaixo mostra quanto ele vale. Ele sorteia cadastros por mês e cafés tomados na copa por mês, sem ligação nenhuma entre os dois. Depois mede a semelhança das duas séries, de $-1$ a $1$, primeiro mês a mês e depois com os totais acumulados. Repete isso para 300 anos inventados.

```python rodar
import random
from itertools import accumulate
from statistics import correlation, median

sorteio = random.Random(7)


def semelhanca(repeticoes):
    por_mes, somados = [], []
    for _ in range(repeticoes):
        cadastros = [sorteio.randint(400, 600) for _ in range(12)]
        cafes = [sorteio.randint(20, 60) for _ in range(12)]
        por_mes.append(abs(correlation(cadastros, cafes)))
        total_a = list(accumulate(cadastros))
        total_b = list(accumulate(cafes))
        somados.append(correlation(total_a, total_b))
    return median(por_mes), median(somados), min(somados)


mes, soma, pior = semelhanca(300)
print(f"mês a mês, em geral: {mes:.2f}")
print(f"totais, em geral: {soma:.2f}")
print(f"totais, no pior dos 300 anos: {pior:.2f}")
```

Mês a mês, a semelhança típica é 0,22, em valor absoluto. É o que doze sorteios produzem sozinhos. Com os totais, ela vai a 1,00, e no pior de 300 anos ainda é 0,99. Café e cadastro passam a "andar juntos" porque os dois só podem subir.

A regra prática é direta. **Nunca compare dois acumulados.** Volte às partes por mês e compare essas. Se a ligação sumir, ela estava na soma.

Troque `randint(20, 60)` por qualquer outra coisa que não fique negativa: chamados, multas, dias de chuva. O resultado mal se mexe.

## A taxa que entrou no lugar também precisa de cuidado
A primeira passada trocou o total pela porcentagem que compra de novo em 60 dias. É uma troca boa, e cria três deveres.

**Esperar o grupo amadurecer.** Quem se cadastrou ontem não teve 60 dias para voltar. Se o painel mostrar esse grupo, ele parecerá péssimo, sempre, no mês mais recente. A regra é mostrar só grupos que já completaram o prazo. O preço é um atraso de dois meses, e ele precisa estar escrito na tela.

**Mostrar a folga.** De 34% para 20% parece muito. Com 500 e 560 pessoas, a diferença de 14 pontos tem uma margem de cerca de 5 para cada lado, no intervalo de 95%: algo entre 9 e 19 pontos. A queda é real mesmo no pior caso. Se os grupos tivessem 50 pessoas, a mesma diferença poderia ser sorte.

**Não festejar a melhora que vem da peneira.** Este é o mais traiçoeiro. Imagine 1.000 clientes de um mesmo mês: 500 fiéis, que ficam 95% das vezes a cada mês, e 500 de passagem, que ficam 40%. Ninguém muda de comportamento.

| Mês | Quantos ficam, entre os que restavam |
|---|---|
| 1 | 67,5% |
| 2 | 78,7% |
| 3 | 86,7% |
| 4 | 91,2% |
| 5 | 93,3% |

A taxa subiu quase 26 pontos, e cada pessoa continuou igual. Quem era de passagem saiu primeiro, e sobraram os fiéis. Peter Fader e Bruce Hardie construíram um modelo de clientes sobre essa ideia, e mostram que a retenção do grupo cresce com o tempo mesmo quando a de cada pessoa é constante [@fader2007]. Lemos a versão preliminar, de 2006. O dado deles é de assinatura, em que a saída é registrada. Loja de tinta é mais difícil: ninguém avisa que não volta.

O conserto é comparar **grupos com a mesma idade**: os 60 primeiros dias de março contra os 60 primeiros de junho. Foi o que a primeira passada fez. Um painel que mistura idades troca uma vaidade por outra, com aparência científica.

## Manter, arquivar ou apagar: três preços decidem
Plínio quer uma regra que não dependa de coragem. Dê a ele quatro números por painel, para um ano:

- $M$, o custo de manter: atualização, conserto, dúvida;
- $K$, o custo de arquivar direito: avisar, copiar, escrever a definição;
- $L$, o custo de refazer do zero algo que foi apagado;
- $r$, o custo de trazer de volta algo arquivado;

e a chance $p$ de alguém precisar dele no ano.

::: teorema Quando vale arquivar em vez de apagar
Apagar custa, em média, $pL$. Arquivar custa $K + pr$. Se $L > r$, arquivar é mais barato exatamente quando
$$ p > \frac{K}{L - r} $$
:::

::: demonstracao
Arquivar ganha quando $K + pr < pL$, isto é, $K < p(L-r)$. Como $L - r > 0$, dividir por ele mantém o sentido da desigualdade.
:::

Suponha $L = 40$ horas, $r = 1$ e $K = 2$. O corte é $2/39$, ou 5,1%. Um painel com mais de uma chance em vinte de fazer falta merece o arquivo. Junte com a tabela do silêncio: quem começa com 20% de chance e recebe silêncio de uma lista que responde pouco ainda está em 15%. **O silêncio, sozinho, não autoriza apagar.** Autoriza arquivar.

A comparação com manter surpreende mais. Meia hora de cuidado por mês dá $M = 6$ horas por ano. Mesmo que alguém **certamente** precise do painel uma vez, arquivar custa $2 + 1 = 3$. Para uso anual, congelar e trazer de volta sai mais barato que manter vivo, desde que quem precisa aguente esperar a hora da volta. Selma, na véspera do balanço, talvez não aguente. Então a solução é marcar a volta no calendário, em fevereiro, e não manter 365 atualizações por causa de uma.

Os valores são inventados. A conta deixa de fora o custo de decidir com um painel velho que alguém achou que valia. Para muitos painéis esse custo é o maior, e é o mais difícil de estimar.

## Um ministério fez a manhã de Plínio com 305 relatórios
Em 2010 o governo britânico prometeu rever todas as coletas de dados que o ministério da Saúde da Inglaterra e seus órgãos pediam aos hospitais. A frase da promessa é a definição desta aula: os dados deviam servir a quem decide sobre o cuidado, e não repetir o que se coletava por hábito. A resposta à consulta pública, publicada em 2013, conta como foi [@dh2013, p. 5, 20-21].

1. **A lista.** Reunir tudo já deu trabalho. Alguns itens da lista inicial nem eram coletas: um era repetido, outros eram definições de campos [@dh2013, p. 9].
2. **A proposta.** De 305 coletas, 76 deviam acabar: uma em cada quatro. A economia estimada era de cerca de 9 milhões de libras por ano, 21% do custo conhecido. Para mais da metade das coletas, 166, ninguém sabia dizer quanto custavam [@dh2013, p. 21].
3. **A suspensão antes da resposta.** 58 das que iam acabar foram suspensas já durante a preparação da consulta, com a condição de voltarem se alguém mostrasse um bom motivo [@dh2013, p. 7]. É o passo do bloqueio, em escala nacional.
4. **A pergunta pública.** Doze semanas, 75 respostas. Sobre a lista do que manter, 39 concordaram e 11 não. Sobre a lista do que cortar, 24 concordaram e **30 não** [@dh2013, p. 5, 9-10].
5. **O que mudou.** Em vários casos, a coleta antiga e a substituta passariam a correr juntas por um tempo, até a nova se mostrar boa [@dh2013, p. 10, 12].
6. **O que ficou.** Uma regra: a partir de 2013, um órgão reveria as coletas a cada três anos [@dh2013, p. 21].

Compare os passos 2 e 4. A mesma pessoa que acha ótimo "reduzir burocracia" discorda quando vê o nome do relatório. Quem responde a uma consulta também é quem tem mais a perder, então 30 contra 24 não é uma pesquisa de opinião. Serve de aviso: **a lista do que sai sempre terá mais defensores do que o total de acessos sugere**, e eles só aparecem quando a lista tem nomes.

O documento é do próprio governo e conta intenções. Não achamos nele uma medida posterior do tempo que os hospitais ganharam.

## Três semanas depois, na sala de Raul
De volta à rede fictícia. Plínio conversou com Raul na véspera, como a primeira passada sugeriu. Três semanas depois, há um detalhe novo.

Raul abriu a reunião com a taxa: 20%. A diretora de compras perguntou o que tinha mudado nas campanhas. Ninguém soube. Um analista foi ver e descobriu que, desde o mês 2, o cadastro dava um pincel de brinde. O total subiu com o brinde. A volta caiu com ele.

E o total? Raul pediu que ficasse no mural da entrada, com outra frase: "2.120 pessoas já passaram por aqui. Obrigado a quem atendeu cada uma." Selma achou justo. O número voltou a ser verdadeiro e parou de responder a uma pergunta que não era a dele.

# linhas
## Linhas 1 e 4: o que um acesso conta, e quem ele não vê
"900 pessoas abriram" parece um fato sobre interesse. É um fato sobre **cliques em um lugar**. Antes de usar a contagem, passe por quatro perguntas.

**Conta pessoas ou aberturas?** Uma pessoa que deixa a página aberta em uma televisão pode virar centenas de aberturas e nenhum olhar.

**Conta robôs?** Um processo que copia o painel toda noite aparece como o usuário mais fiel da casa.

**Quem recebe por fora?** Melanie Tory e colegas entrevistaram 20 pessoas de 18 organizações, 13 delas usuárias de painéis e 7 analistas que as atendem. Quem usa painel costuma puxar os números para outra ferramenta, mexer neles e montar outro material para mostrar a colegas [@tory2023, p. 2, 5]. Quarenta pessoas podem decidir com um slide que alguém montou a partir de **um** acesso. É entrevista, com amostra pequena: mostra que o caminho existe, e não quanto pesa.

**Quem usa sem deixar rastro?** Gabriela Silva perguntou a 118 bibliotecas universitárias do Brasil e de Portugal como mediam o uso de revistas impressas, que quase nunca são emprestadas. O jeito mais comum é contar o que ficou sobre as mesas. Uma biblioteca da Unicamp encontrou uma saída bonita: cada revista tem um cartão, e quem a usa deposita o cartão em uma urna [@silva2021, p. 70-72]. Com painéis, a urna é uma frase no rodapé: "este número ajudou em alguma escolha hoje? Clique aqui". Pouca gente clica. Cada clique vale mais que cem aberturas.

O mapa de 2023, com zero, parece o caso limpo. Confira só uma coisa antes: se o contador estava ligado.

## Linhas 2 e 3: acesso ordena mal o que importa
Plínio propôs ordenar pelo uso. Quando essa ordem acerta?

::: teorema Frequência só ordena valor em um caso especial
Seja $f_i$ o número de usos do painel $i$ no ano e $v_i$ o valor médio de cada uso. O valor do painel é $f_i v_i$. Se todos os $v_i$ são iguais, a ordem por frequência é a ordem por valor. Se os $v_i$ podem variar livremente, para quaisquer frequências positivas $f_1 > f_2$ existem valores que põem o painel 2 na frente.
:::

::: demonstracao
Com $v_i = v > 0$ para todos, $f_i v$ tem a mesma ordem de $f_i$. No caso geral, tome $v_1 = 1$ e $v_2 = 2f_1/f_2$. Então $f_2 v_2 = 2f_1 > f_1 = f_1 v_1$.
:::

O fechamento anual tem $f$ pequeno e $v$ enorme. O total de cadastros tem $f$ enorme e, para decisão, $v$ perto de zero. Nada nos registros de acesso informa o $v$. É por isso que a regra **precisa** de uma conversa: a informação que falta não está no computador.

A contagem continua útil para uma coisa. Ela diz por onde começar a perguntar: pelo topo, onde está a vaidade cara, e pelo zero, onde está o abandono. O meio pode esperar.

## Linha 5: perguntar de um jeito que a gentileza não responda
"Que decisão muda quando este número muda?" é uma boa pergunta e convida a uma resposta educada: "apoia a gestão". Três perguntas menores fecham essa porta.

1. **"Quando foi a última vez?"** Pede data, e não opinião. "Em maio, pedi mais tinta branca" vale. "Sempre olho" não vale ainda.
2. **"Se ele viesse com metade do valor amanhã, o que você faria até sexta?"** Se a resposta for "ia ver se o painel quebrou", o número não tem função de alarme para essa pessoa.
3. **"Se ele sumisse, o que você usaria?"** Às vezes a resposta é outro painel. Achou-se uma repetição.

A terceira é a melhor para a pessoa que defende o que criou. Ela fala de alternativas, e não de culpa.

Alex Deng e Xiaolin Shi, que desenvolvem métricas para experimentos em serviços da internet, pedem duas qualidades de um número que vai guiar escolhas: ele precisa ter **direção** clara, para se saber se subir é bom, e **sensibilidade**, para se mexer quando algo mudou [@deng2016]. O estudo é sobre testes com muitos usuários, e o lemos no resumo. A tradução para a sala de Raul é nossa. O total de cadastros falha nas duas: ele só tem uma direção possível e quase não sente um mês ruim. No mês 4, os cadastros novos poderiam cair a zero e o total continuaria no seu recorde.

## Linha 6: a ordem dos passos é a segurança do processo
O maior relato público de remoção automática que encontramos vem da Meta. O sistema interno procura tipos de dados sem uso combinando duas evidências: nenhum código aponta para eles, e nenhuma leitura chega em produção. Aí avisa a equipe responsável, espera, **bloqueia leitura e escrita** por um período, e só depois apaga. O bloqueio funciona como ensaio: se algo quebrar, quebra enquanto ainda há volta. Segundo a empresa, em um ano saíram 12,8 milhões de tipos de dados, em 21 sistemas [@meta2023; @shackleton2023].

```svg alt="Escada de cinco passos: tirar da frente, congelar, bloquear, arquivar e apagar. Os quatro primeiros têm volta; o último, não" legenda="Leia à direita o que cada passo ainda permite. O terceiro é o ensaio: mostra quem usa antes de qualquer perda."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="12" y="14" width="172" height="36" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="24" y="38" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">1. tirar da frente</text><text x="388" y="38" font-size="15" fill="#e6edf3" text-anchor="end">volta em um clique</text><path d="M40 50V61" stroke="#94a3b8" stroke-width="3"/><rect x="26" y="61" width="172" height="36" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="38" y="85" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">2. congelar</text><text x="388" y="85" font-size="15" fill="#e6edf3" text-anchor="end">volta em minutos</text><path d="M54 97V108" stroke="#94a3b8" stroke-width="3"/><rect x="40" y="108" width="172" height="36" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="52" y="132" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">3. bloquear</text><text x="388" y="132" font-size="15" fill="#e6edf3" text-anchor="end">quem usa avisa</text><path d="M68 144V155" stroke="#94a3b8" stroke-width="3"/><rect x="54" y="155" width="172" height="36" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="66" y="179" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">4. arquivar</text><text x="388" y="179" font-size="15" fill="#e6edf3" text-anchor="end">volta com um pedido</text><path d="M82 191V202" stroke="#94a3b8" stroke-width="3"/><rect x="68" y="202" width="172" height="36" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="80" y="226" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">5. apagar</text><text x="388" y="226" font-size="15" fill="#e6edf3" text-anchor="end">não volta</text><text x="200" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">de cima para baixo, com tempo entre os passos</text></svg>
```

Dois detalhes merecem atenção.

**O silêncio, lá, autoriza.** O sistema não espera a equipe confirmar o recebimento do aviso; ele prefere remover [@meta2023]. Isso é defensável porque a evidência é forte: o código foi vasculhado, e não só os cliques. Um painel não tem essa segunda evidência. Ninguém sabe quem imprimiu.

**A cadeia pode travar.** Um programa esquecido que ainda menciona o dado impede a remoção, mesmo que ninguém rode o programa [@meta2023]. Na rede de lojas, o equivalente é o painel morto que alimenta outro painel morto. Comece pela ponta: o que ninguém lê e de que nada depende.

É um relato da própria empresa, sem auditoria externa, e fala de dados de produto. O que se transporta é a ordem, e não a velocidade.

## O aviso que recebe resposta
O aviso da primeira passada tinha duas frases. Aqui está a versão completa, com o motivo de cada linha.

| Linha do aviso | Por que ela está ali |
|---|---|
| "O **mapa de lojas de 2023** sai do ar em 30 de abril." | O nome vem primeiro: quem usa reconhece |
| "Ninguém o abriu desde janeiro, e quatro das lojas já fecharam." | O motivo pode ser contestado com um fato |
| "De 20 a 30 de abril ele mostrará um aviso no lugar do mapa." | O ensaio tem data |
| "Se você usa, responda **para quê** e **de quanto em quanto tempo**." | A resposta já traz o que falta para decidir |
| "A última versão fica guardada até 31 de julho; peça a Plínio." | Diz quem devolve, e em quanto tempo |
| "Obrigado à equipe de expansão, que o fez para escolher os pontos de 2023." | O trabalho serviu; acabou a pergunta |

Mande para as pessoas que abriram o painel no último ano, uma a uma, e não só para a lista geral. A tabela do silêncio mostrou a diferença que isso faz.

## A certidão de quem saiu
Um painel arquivado sem explicação volta em seis meses, refeito por alguém que não sabia dele. Guarde uma ficha curta. O modelo vem de um lugar inesperado: a orientação de 2020 da comissão de valores dos Estados Unidos sobre indicadores que empresas divulgam. Ela espera, junto do número, uma definição clara, a razão de ele ser útil e o uso que a direção faz dele. Se o cálculo mudar, a empresa deve considerar explicar **a diferença, o motivo, o efeito** no que já tinha sido divulgado e o que mais for relevante [@sec2020, p. 4-5].

A regra é para empresas abertas, com informação que pesa na decisão de investir. Para um painel interno, a ficha cabe em cinco linhas:

::: exemplo Ficha de um painel aposentado
**Mapa de lojas de 2023.** Respondia: "onde abrir em 2023?" Parou em 30 de abril, porque a pergunta acabou. Substituto: nenhum; para lojas atuais, use "Lojas ativas". Última cópia: pasta Arquivo, até 31 de julho. Quem decidiu: Plínio, com a área de expansão.
:::

## O arquivo também tem prazo, e aqui a lei entra
"Guarda tudo, por segurança" parece prudente. Quando há dado de pessoas no painel, pode ser o contrário. A Lei Geral de Proteção de Dados diz que o tratamento termina quando a finalidade foi alcançada ou o dado deixou de ser necessário para ela. Depois disso os dados devem ser eliminados, com exceções: cumprir obrigação legal ou regulatória, estudo por órgão de pesquisa, transferência a terceiro dentro das regras da lei, e uso exclusivo de quem controla os dados, desde que anonimizados [@lgpd2018, art. 15-16].

Um painel sem finalidade declarada, com nome e telefone de cliente, está em uma posição ruim. "Alguém pode querer um dia" não aparece na lista do artigo 16. Para os 90 dias de guarda, faça duas coisas: tire as pessoas da cópia, deixando os totais por loja, e anote por que se guarda e até quando. Se houver obrigação de guardar, fiscal ou trabalhista, por exemplo, ela vence a faxina. Esta aula não é aconselhamento jurídico. Quem responde por dados pessoais na empresa precisa ver a regra antes de ela valer.

## Por que painéis se multiplicam sem ninguém querer
Ninguém planejou 240 painéis. Cada um nasceu de um pedido razoável. Um modelo pequeno mostra como a soma de decisões sensatas entope a tela.

Suponha $N$ equipes que usam a mesma ferramenta. Cada painel novo traz um benefício $b$ para a equipe que o pediu. E traz um custo $c$ repartido por todas: mais um item na busca, mais uma versão do mesmo número, mais manutenção no time de dados.

::: teorema O painel que vale para quem pede e não vale para a casa
Se o custo é repartido igualmente, a equipe ganha com o pedido quando $b > c/N$. A empresa ganha quando $b > c$. Todo painel com $c/N < b < c$ é criado e deixa a empresa pior.
:::

::: demonstracao
A equipe recebe $b$ e paga a sua parte, $c/N$: o saldo é positivo quando $b > c/N$. A soma de todos recebe $b$ e paga $c$: o saldo é positivo quando $b > c$. Entre os dois valores, o primeiro saldo é positivo e o segundo, negativo. A faixa só some com $N = 1$, e cresce com $N$.
:::

Com 20 equipes, um painel que custa 40 horas por ano à casa toda é pedido por quem ganha mais que duas. Não há má-fé em lugar nenhum. Por isso a campanha "peçam menos painéis" dura uma semana. O que muda o resultado é o preço que quem pede enxerga: uma vaga limitada na tela, uma hora própria de manutenção, uma data de saída.

O estoque obedece a outra conta simples. Se nascem $\lambda$ painéis por mês e cada um vive em média $W$ meses, o número de painéis vivos se estabiliza em $\lambda W$. É a lei explicada em [aula:little]. Com 8 por mês e nenhuma saída, $W$ não tem limite, e o estoque também não. Com vida média de 18 meses, o estoque para em 144. Uma faxina única reduz o estoque hoje e não mexe em $\lambda$ nem em $W$. Em dois anos, tudo volta.

## Nascer com data para morrer
A decisão da primeira passada pede que todo painel novo venha com decisão, responsável e data de revisão. O terceiro item é o que muda o jogo, porque inverte quem precisa agir. Sem data, alguém precisa reunir coragem para tirar. Com data, alguém precisa ter um motivo para manter.

O texto que acompanha a data também importa. "Revisar em junho" vira "ok, revisado". Escreva a condição: **"em 30 de junho sai, a menos que alguém aponte uma escolha feita com ele desde março"**.

O governo federal brasileiro já escreveu essa inversão em um decreto. Em 2019, mandou os órgãos revisarem suas portarias e resoluções. Deviam ser revogadas as normas já sem efeito e também as **vigentes cuja necessidade ou cujo significado ninguém conseguisse identificar** [@decreto10139, art. 8º]. A dúvida passou a pesar para a saída. O decreto foi revogado em 2024, e o Tribunal de Contas, ao acompanhar a execução, criticou a coordenação fraca. Entre os órgãos, o trabalho ia de 0,4 a quase 40 normas para cada pessoa examinar por mês [@tcu2022]. Escrever a regra foi a metade mais curta do caminho.

Prazo automático tem um custo que a próxima seção mostra em escala de governo: se renovar der menos trabalho que pensar, todo mundo renova. Uma defesa é limitar o total. Para entrar um painel, sai outro. A regra é grosseira. Ela obriga a comparação que ninguém faria sozinho, e só serve para a tela principal, nunca para o que a lei exige.

## Cinco frases que vão aparecer, e uma resposta para cada
Quem conduz a revisão ouve sempre as mesmas defesas. Elas quase nunca são má-fé. Cada uma diz algo verdadeiro, e a resposta começa por aí. As respostas são proposta desta aula.

**"Mas a diretoria gosta."** Gostar conta. Pergunte em que momento da reunião o número é usado. Se for na abertura, para dar ânimo, ele pode virar uma frase no começo da pauta, sem ocupar a tela onde se escolhe.

**"Um dia alguém vai pedir."** Pode ser. Quanto tempo levaria para refazer? Se a resposta for uma tarde, a definição escrita é seguro suficiente. Se for um mês, arquive a cópia. A pergunta troca um medo sem tamanho por um número de horas.

**"Deu tanto trabalho para fazer."** O trabalho já foi gasto, com o painel no ar ou fora dele. O que está em jogo é o trabalho de amanhã. Diga isso com cuidado, porque quem ouve pode entender que o esforço dela não valeu. Valeu, para a pergunta de 2023.

**"Tira o deles, não o meu."** Peça a cada área que traga um painel **seu** para sair antes de apontar os alheios. Quem conduz começa pelo próprio.

**"Se tirar, vão achar que estamos escondendo algo."** É a melhor das cinco, e às vezes é verdade. A resposta está nos quatro sinais da seção "Quebre de propósito": publicar a regra, a data e o motivo, e deixar a série antiga acessível.

## Como saber se a faxina prestou
Contar painéis removidos é a armadilha final. "Saíram 90" sobe sempre, agrada a todos e não diz o que melhorou. Seria a métrica de vaidade da campanha contra a vaidade.

Três medidas dizem mais. Escolha-as antes de começar.

| O que medir | Como, com pouco trabalho | O que seria má notícia |
|---|---|---|
| Tempo para achar o número certo | Peça a cinco pessoas, antes e depois: "quantos clientes voltaram em abril?" Anote os minutos e a resposta | Igual ou pior: a limpeza não chegou aonde elas procuram |
| Pedidos de volta | Conte quantos arquivados voltaram, e por quê | Muitos: a conversa foi mal feita. Nenhum, em um ano inteiro: talvez a regra esteja tímida |
| Horas devolvidas | Pergunte a quem mantinha o que passou a fazer com o tempo | Ninguém sabe dizer: o custo que se cortou não era o que pesava |

A segunda linha merece atenção. Zero pedidos de volta parece sucesso e pode ser excesso de cuidado, como um goleiro que nunca sai do gol. Alguns retornos são o preço normal de uma regra que decide. O que não pode acontecer é um retorno impossível.

Cinco pessoas e uma pergunta não provam nada sobre a empresa toda. Servem para flagrar uma limpeza que não mudou o dia de ninguém.

# quebre
## O número saiu, e levou junto o que ele sustentava
Esta é a falha mais séria de uma faxina, e a menos comentada. Um número pode não mudar **decisão** nenhuma e ainda assim segurar um **hábito**.

O sistema público de saúde inglês pagava aos consultórios de clínica geral por dezenas de indicadores. Em 2014, retirou o pagamento de doze deles e manteve outros. Mark Minchin e colegas acompanharam 2.819 consultórios, com mais de 20 milhões de pessoas registradas. No primeiro ano, **os doze caíram** em relação ao que se esperava pela tendência. A queda foi de 5,8 pontos no registro de quem fuma e de 62,3 pontos no registro de conselho sobre estilo de vida a quem tem pressão alta. Seis indicadores que continuaram pagos quase não se mexeram [@minchin2018, p. 952-954].

```svg alt="Barras para baixo. Quatro indicadores que perderam o pagamento caíram 5,8, 12,1, 28,5 e 62,3 pontos. Dois que o mantiveram caíram 0,4 e 1,7" legenda="Da esquerda para a direita: registro de fumo, exame de tireoide, exame de glicose em pessoas com transtorno mental grave e conselho sobre estilo de vida. À direita, colesterol na diabetes e pressão após derrame. Minchin e colegas (2018), tabela 2."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M20 60H384" stroke="#94a3b8" stroke-width="2"/><rect x="26" y="60" width="38" height="12.2" rx="3" fill="#fb8b8b"/><text x="45" y="90.2" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">−5,8</text><rect x="82" y="60" width="38" height="25.4" rx="3" fill="#fb8b8b"/><text x="101" y="103.4" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">−12,1</text><rect x="138" y="60" width="38" height="59.9" rx="3" fill="#fb8b8b"/><text x="157" y="137.8" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">−28,5</text><rect x="194" y="60" width="38" height="130.8" rx="3" fill="#fb8b8b"/><text x="213" y="208.8" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">−62,3</text><rect x="268" y="60" width="38" height="3.0" rx="3" fill="#34d399"/><text x="287" y="81.0" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">−0,4</text><rect x="324" y="60" width="38" height="3.6" rx="3" fill="#34d399"/><text x="343" y="81.6" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">−1,7</text><path d="M254 40V226" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 5"/><text x="130" y="26" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">pagamento retirado</text><text x="136" y="46" font-size="15" fill="#a9b7c6" text-anchor="middle">4 dos 12 indicadores</text><text x="326" y="26" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">mantido</text><text x="200" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">pontos percentuais no primeiro ano</text></svg>
```

Os autores pedem cuidado com a leitura. Os maiores tombos estão no que dependia de marcar uma caixa na tela. Não dá para separar o conselho que deixou de ser **dado** do conselho que deixou de ser **anotado**. Já os exames de laboratório entram sozinhos no prontuário, e também caíram: para eles, os autores acreditam em mudança real [@minchin2018, p. 954-956].

Há um detalhe que fala direto com quem cuida de painéis. Junto com o pagamento, sumiram da tela os lembretes automáticos daqueles indicadores. Os autores listam isso entre as explicações possíveis [@minchin2018, p. 955]. Uma linha em um painel pode ser, para alguém, o único lugar que lembra uma tarefa.

## Outro estudo viu quase nada mudar, e os dois podem estar certos
Quatro anos antes, no mesmo sistema de saúde, Evangelos Kontopantelis e colegas tinham estudado oito indicadores retirados em 2006 e 2011, em 644 consultórios. O desempenho ficou estável, com quedas muito pequenas [@kontopantelis2014].

E nos Estados Unidos, em 35 unidades da rede Kaiser Permanente, Helen Lester e colegas viram um meio-termo. O exame de fundo de olho para quem tem diabetes subiu de 84,9% para 88,1% enquanto era premiado. Nos quatro anos seguintes sem prêmio, caiu ano após ano, até 80,5% [@lester2010].

| Estudo | O que saiu | O que ficou | Resultado |
|---|---|---|---|
| Inglaterra, 2006 e 2011 | O prêmio por **medir** a pressão | O prêmio por **controlar** a pressão | Quase estável |
| Kaiser, Califórnia | O prêmio e, em um dos exames, a lista de quem faltava examinar | Nenhum prêmio ligado | Queda lenta, por anos |
| Inglaterra, 2014 | O prêmio e o lembrete na tela | Pouca coisa | Queda imediata |

A coluna do meio resolve boa parte da briga. No primeiro caso, para ganhar pelo controle da pressão ainda era preciso medi-la. Os próprios autores avisam que esse incentivo indireto continuava forte [@kontopantelis2014]. A regra que tiramos daí é inferência da aula: **antes de tirar um número, procure o que mais segura a mesma atividade.** Se houver outra coisa, tire. Se ele for a única corda, ponha outra antes.

Os três estudos retiram **dinheiro** ligado a um indicador, e não um gráfico. A força do efeito em um painel comum deve ser bem menor. O sentido do risco é o mesmo.

## Um contador sumiu sem aviso, e gente voltou a descansar
Os casos anteriores são de números que sustentavam um cuidado. Existe o caso contrário: o número que sustentava um mau hábito.

O GitHub, onde pessoas guardam e publicam programas, mostrava no perfil de cada uma dois contadores: há quantos dias seguidos ela contribuía e qual tinha sido a sua maior sequência. É vaidade em estado puro, no sentido de Rogers: um número sobre si, exposto, que convida a continuar. Em 19 de maio de 2016, os contadores desapareceram, sem anúncio.

Lukas Moldon e colegas aproveitaram o susto como experimento natural, com 433.138 pessoas. As sequências longas foram abandonadas e ficaram mais raras: entre as que passavam de 14 dias, a fatia que chegava a 100 caiu de 4,4% para 2,0% de um ano para o outro. O trabalho em fim de semana diminuiu um pouco. E caíram os dias com **uma** contribuição só, de 36% para 32% dos dias nas sequências longas, o que sugere gente que fazia o mínimo para não zerar o contador [@moldon2021, p. 1, 4-7].

As diferenças são pequenas. A fatia de atividade no fim de semana, entre quem tinha sequências de 30 dias ou mais, foi de 24,87% para 24,59%. O estudo não mede a qualidade do que se deixou de fazer; a ideia de que eram contribuições fracas é especulação declarada dos autores. E nem todo mundo dependia do contador: entre quem perseguia a meta pública de cem dias, muitos continuaram chegando a ela [@moldon2021, p. 2, 7-8].

Junte com a Inglaterra e sai a pergunta mais útil desta seção. Antes de tirar um número, pergunte **o que as pessoas fazem por causa dele, e se isso é bom**. "Não muda decisão nenhuma" pode ser verdade para a diretoria e falso para quem é contado. Se o que ele provoca é bom, ponha outro apoio no lugar. Se é ruim, tire, e avise: a falta de anúncio não ajudou ninguém a se despedir de um objetivo.

## O corte de relatórios que não cortou
Em 2011 uma lei americana mandou os órgãos do governo revisar todo ano os relatórios que mandavam ao Congresso e propor o fim dos velhos ou repetidos. O órgão de auditoria do Congresso conferiu em 2017 [@gao2017].

Os órgãos fizeram 523 propostas novas em três rodadas. Sete em cada dez pediam eliminar o relatório. Em 2014 o Congresso acabou com 51 exigências ou as modificou. Só **34** tinham vindo daquele processo [@gao2017, p. 2, 8-11]. São 6,5% das propostas.

```svg alt="Grade com 523 marcas, uma por proposta. As 34 primeiras estão em verde; as outras 489, em cinza" legenda="Cada marca é uma proposta de eliminar ou mudar um relatório, de 2012 a 2016. Verde: as que o Congresso adotou até a auditoria. Dados do GAO (2017)."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">523 propostas</text><rect x="16.0" y="48" width="6" height="9" fill="#34d399"/><rect x="23.7" y="48" width="6" height="9" fill="#34d399"/><rect x="31.4" y="48" width="6" height="9" fill="#34d399"/><rect x="39.1" y="48" width="6" height="9" fill="#34d399"/><rect x="46.8" y="48" width="6" height="9" fill="#34d399"/><rect x="54.5" y="48" width="6" height="9" fill="#34d399"/><rect x="62.2" y="48" width="6" height="9" fill="#34d399"/><rect x="69.9" y="48" width="6" height="9" fill="#34d399"/><rect x="77.6" y="48" width="6" height="9" fill="#34d399"/><rect x="85.3" y="48" width="6" height="9" fill="#34d399"/><rect x="93.0" y="48" width="6" height="9" fill="#34d399"/><rect x="100.7" y="48" width="6" height="9" fill="#34d399"/><rect x="108.4" y="48" width="6" height="9" fill="#34d399"/><rect x="116.1" y="48" width="6" height="9" fill="#34d399"/><rect x="123.8" y="48" width="6" height="9" fill="#34d399"/><rect x="131.5" y="48" width="6" height="9" fill="#34d399"/><rect x="139.2" y="48" width="6" height="9" fill="#34d399"/><rect x="146.9" y="48" width="6" height="9" fill="#34d399"/><rect x="154.6" y="48" width="6" height="9" fill="#34d399"/><rect x="162.3" y="48" width="6" height="9" fill="#34d399"/><rect x="170.0" y="48" width="6" height="9" fill="#34d399"/><rect x="177.7" y="48" width="6" height="9" fill="#34d399"/><rect x="185.4" y="48" width="6" height="9" fill="#34d399"/><rect x="193.1" y="48" width="6" height="9" fill="#34d399"/><rect x="200.8" y="48" width="6" height="9" fill="#34d399"/><rect x="208.5" y="48" width="6" height="9" fill="#34d399"/><rect x="216.2" y="48" width="6" height="9" fill="#34d399"/><rect x="223.9" y="48" width="6" height="9" fill="#34d399"/><rect x="231.6" y="48" width="6" height="9" fill="#34d399"/><rect x="239.3" y="48" width="6" height="9" fill="#34d399"/><rect x="247.0" y="48" width="6" height="9" fill="#34d399"/><rect x="254.7" y="48" width="6" height="9" fill="#34d399"/><rect x="262.4" y="48" width="6" height="9" fill="#34d399"/><rect x="270.1" y="48" width="6" height="9" fill="#34d399"/><rect x="277.8" y="48" width="5" height="9" fill="#475569"/><rect x="285.5" y="48" width="5" height="9" fill="#475569"/><rect x="293.2" y="48" width="5" height="9" fill="#475569"/><rect x="300.9" y="48" width="5" height="9" fill="#475569"/><rect x="308.6" y="48" width="5" height="9" fill="#475569"/><rect x="316.3" y="48" width="5" height="9" fill="#475569"/><rect x="324.0" y="48" width="5" height="9" fill="#475569"/><rect x="331.7" y="48" width="5" height="9" fill="#475569"/><rect x="339.4" y="48" width="5" height="9" fill="#475569"/><rect x="347.1" y="48" width="5" height="9" fill="#475569"/><rect x="354.8" y="48" width="5" height="9" fill="#475569"/><rect x="362.5" y="48" width="5" height="9" fill="#475569"/><rect x="370.2" y="48" width="5" height="9" fill="#475569"/><rect x="377.9" y="48" width="5" height="9" fill="#475569"/><rect x="16.0" y="60" width="5" height="9" fill="#475569"/><rect x="23.7" y="60" width="5" height="9" fill="#475569"/><rect x="31.4" y="60" width="5" height="9" fill="#475569"/><rect x="39.1" y="60" width="5" height="9" fill="#475569"/><rect x="46.8" y="60" width="5" height="9" fill="#475569"/><rect x="54.5" y="60" width="5" height="9" fill="#475569"/><rect x="62.2" y="60" width="5" height="9" fill="#475569"/><rect x="69.9" y="60" width="5" height="9" fill="#475569"/><rect x="77.6" y="60" width="5" height="9" fill="#475569"/><rect x="85.3" y="60" width="5" height="9" fill="#475569"/><rect x="93.0" y="60" width="5" height="9" fill="#475569"/><rect x="100.7" y="60" width="5" height="9" fill="#475569"/><rect x="108.4" y="60" width="5" height="9" fill="#475569"/><rect x="116.1" y="60" width="5" height="9" fill="#475569"/><rect x="123.8" y="60" width="5" height="9" fill="#475569"/><rect x="131.5" y="60" width="5" height="9" fill="#475569"/><rect x="139.2" y="60" width="5" height="9" fill="#475569"/><rect x="146.9" y="60" width="5" height="9" fill="#475569"/><rect x="154.6" y="60" width="5" height="9" fill="#475569"/><rect x="162.3" y="60" width="5" height="9" fill="#475569"/><rect x="170.0" y="60" width="5" height="9" fill="#475569"/><rect x="177.7" y="60" width="5" height="9" fill="#475569"/><rect x="185.4" y="60" width="5" height="9" fill="#475569"/><rect x="193.1" y="60" width="5" height="9" fill="#475569"/><rect x="200.8" y="60" width="5" height="9" fill="#475569"/><rect x="208.5" y="60" width="5" height="9" fill="#475569"/><rect x="216.2" y="60" width="5" height="9" fill="#475569"/><rect x="223.9" y="60" width="5" height="9" fill="#475569"/><rect x="231.6" y="60" width="5" height="9" fill="#475569"/><rect x="239.3" y="60" width="5" height="9" fill="#475569"/><rect x="247.0" y="60" width="5" height="9" fill="#475569"/><rect x="254.7" y="60" width="5" height="9" fill="#475569"/><rect x="262.4" y="60" width="5" height="9" fill="#475569"/><rect x="270.1" y="60" width="5" height="9" fill="#475569"/><rect x="277.8" y="60" width="5" height="9" fill="#475569"/><rect x="285.5" y="60" width="5" height="9" fill="#475569"/><rect x="293.2" y="60" width="5" height="9" fill="#475569"/><rect x="300.9" y="60" width="5" height="9" fill="#475569"/><rect x="308.6" y="60" width="5" height="9" fill="#475569"/><rect x="316.3" y="60" width="5" height="9" fill="#475569"/><rect x="324.0" y="60" width="5" height="9" fill="#475569"/><rect x="331.7" y="60" width="5" height="9" fill="#475569"/><rect x="339.4" y="60" width="5" height="9" fill="#475569"/><rect x="347.1" y="60" width="5" height="9" fill="#475569"/><rect x="354.8" y="60" width="5" height="9" fill="#475569"/><rect x="362.5" y="60" width="5" height="9" fill="#475569"/><rect x="370.2" y="60" width="5" height="9" fill="#475569"/><rect x="377.9" y="60" width="5" height="9" fill="#475569"/><rect x="16.0" y="72" width="5" height="9" fill="#475569"/><rect x="23.7" y="72" width="5" height="9" fill="#475569"/><rect x="31.4" y="72" width="5" height="9" fill="#475569"/><rect x="39.1" y="72" width="5" height="9" fill="#475569"/><rect x="46.8" y="72" width="5" height="9" fill="#475569"/><rect x="54.5" y="72" width="5" height="9" fill="#475569"/><rect x="62.2" y="72" width="5" height="9" fill="#475569"/><rect x="69.9" y="72" width="5" height="9" fill="#475569"/><rect x="77.6" y="72" width="5" height="9" fill="#475569"/><rect x="85.3" y="72" width="5" height="9" fill="#475569"/><rect x="93.0" y="72" width="5" height="9" fill="#475569"/><rect x="100.7" y="72" width="5" height="9" fill="#475569"/><rect x="108.4" y="72" width="5" height="9" fill="#475569"/><rect x="116.1" y="72" width="5" height="9" fill="#475569"/><rect x="123.8" y="72" width="5" height="9" fill="#475569"/><rect x="131.5" y="72" width="5" height="9" fill="#475569"/><rect x="139.2" y="72" width="5" height="9" fill="#475569"/><rect x="146.9" y="72" width="5" height="9" fill="#475569"/><rect x="154.6" y="72" width="5" height="9" fill="#475569"/><rect x="162.3" y="72" width="5" height="9" fill="#475569"/><rect x="170.0" y="72" width="5" height="9" fill="#475569"/><rect x="177.7" y="72" width="5" height="9" fill="#475569"/><rect x="185.4" y="72" width="5" height="9" fill="#475569"/><rect x="193.1" y="72" width="5" height="9" fill="#475569"/><rect x="200.8" y="72" width="5" height="9" fill="#475569"/><rect x="208.5" y="72" width="5" height="9" fill="#475569"/><rect x="216.2" y="72" width="5" height="9" fill="#475569"/><rect x="223.9" y="72" width="5" height="9" fill="#475569"/><rect x="231.6" y="72" width="5" height="9" fill="#475569"/><rect x="239.3" y="72" width="5" height="9" fill="#475569"/><rect x="247.0" y="72" width="5" height="9" fill="#475569"/><rect x="254.7" y="72" width="5" height="9" fill="#475569"/><rect x="262.4" y="72" width="5" height="9" fill="#475569"/><rect x="270.1" y="72" width="5" height="9" fill="#475569"/><rect x="277.8" y="72" width="5" height="9" fill="#475569"/><rect x="285.5" y="72" width="5" height="9" fill="#475569"/><rect x="293.2" y="72" width="5" height="9" fill="#475569"/><rect x="300.9" y="72" width="5" height="9" fill="#475569"/><rect x="308.6" y="72" width="5" height="9" fill="#475569"/><rect x="316.3" y="72" width="5" height="9" fill="#475569"/><rect x="324.0" y="72" width="5" height="9" fill="#475569"/><rect x="331.7" y="72" width="5" height="9" fill="#475569"/><rect x="339.4" y="72" width="5" height="9" fill="#475569"/><rect x="347.1" y="72" width="5" height="9" fill="#475569"/><rect x="354.8" y="72" width="5" height="9" fill="#475569"/><rect x="362.5" y="72" width="5" height="9" fill="#475569"/><rect x="370.2" y="72" width="5" height="9" fill="#475569"/><rect x="377.9" y="72" width="5" height="9" fill="#475569"/><rect x="16.0" y="84" width="5" height="9" fill="#475569"/><rect x="23.7" y="84" width="5" height="9" fill="#475569"/><rect x="31.4" y="84" width="5" height="9" fill="#475569"/><rect x="39.1" y="84" width="5" height="9" fill="#475569"/><rect x="46.8" y="84" width="5" height="9" fill="#475569"/><rect x="54.5" y="84" width="5" height="9" fill="#475569"/><rect x="62.2" y="84" width="5" height="9" fill="#475569"/><rect x="69.9" y="84" width="5" height="9" fill="#475569"/><rect x="77.6" y="84" width="5" height="9" fill="#475569"/><rect x="85.3" y="84" width="5" height="9" fill="#475569"/><rect x="93.0" y="84" width="5" height="9" fill="#475569"/><rect x="100.7" y="84" width="5" height="9" fill="#475569"/><rect x="108.4" y="84" width="5" height="9" fill="#475569"/><rect x="116.1" y="84" width="5" height="9" fill="#475569"/><rect x="123.8" y="84" width="5" height="9" fill="#475569"/><rect x="131.5" y="84" width="5" height="9" fill="#475569"/><rect x="139.2" y="84" width="5" height="9" fill="#475569"/><rect x="146.9" y="84" width="5" height="9" fill="#475569"/><rect x="154.6" y="84" width="5" height="9" fill="#475569"/><rect x="162.3" y="84" width="5" height="9" fill="#475569"/><rect x="170.0" y="84" width="5" height="9" fill="#475569"/><rect x="177.7" y="84" width="5" height="9" fill="#475569"/><rect x="185.4" y="84" width="5" height="9" fill="#475569"/><rect x="193.1" y="84" width="5" height="9" fill="#475569"/><rect x="200.8" y="84" width="5" height="9" fill="#475569"/><rect x="208.5" y="84" width="5" height="9" fill="#475569"/><rect x="216.2" y="84" width="5" height="9" fill="#475569"/><rect x="223.9" y="84" width="5" height="9" fill="#475569"/><rect x="231.6" y="84" width="5" height="9" fill="#475569"/><rect x="239.3" y="84" width="5" height="9" fill="#475569"/><rect x="247.0" y="84" width="5" height="9" fill="#475569"/><rect x="254.7" y="84" width="5" height="9" fill="#475569"/><rect x="262.4" y="84" width="5" height="9" fill="#475569"/><rect x="270.1" y="84" width="5" height="9" fill="#475569"/><rect x="277.8" y="84" width="5" height="9" fill="#475569"/><rect x="285.5" y="84" width="5" height="9" fill="#475569"/><rect x="293.2" y="84" width="5" height="9" fill="#475569"/><rect x="300.9" y="84" width="5" height="9" fill="#475569"/><rect x="308.6" y="84" width="5" height="9" fill="#475569"/><rect x="316.3" y="84" width="5" height="9" fill="#475569"/><rect x="324.0" y="84" width="5" height="9" fill="#475569"/><rect x="331.7" y="84" width="5" height="9" fill="#475569"/><rect x="339.4" y="84" width="5" height="9" fill="#475569"/><rect x="347.1" y="84" width="5" height="9" fill="#475569"/><rect x="354.8" y="84" width="5" height="9" fill="#475569"/><rect x="362.5" y="84" width="5" height="9" fill="#475569"/><rect x="370.2" y="84" width="5" height="9" fill="#475569"/><rect x="377.9" y="84" width="5" height="9" fill="#475569"/><rect x="16.0" y="96" width="5" height="9" fill="#475569"/><rect x="23.7" y="96" width="5" height="9" fill="#475569"/><rect x="31.4" y="96" width="5" height="9" fill="#475569"/><rect x="39.1" y="96" width="5" height="9" fill="#475569"/><rect x="46.8" y="96" width="5" height="9" fill="#475569"/><rect x="54.5" y="96" width="5" height="9" fill="#475569"/><rect x="62.2" y="96" width="5" height="9" fill="#475569"/><rect x="69.9" y="96" width="5" height="9" fill="#475569"/><rect x="77.6" y="96" width="5" height="9" fill="#475569"/><rect x="85.3" y="96" width="5" height="9" fill="#475569"/><rect x="93.0" y="96" width="5" height="9" fill="#475569"/><rect x="100.7" y="96" width="5" height="9" fill="#475569"/><rect x="108.4" y="96" width="5" height="9" fill="#475569"/><rect x="116.1" y="96" width="5" height="9" fill="#475569"/><rect x="123.8" y="96" width="5" height="9" fill="#475569"/><rect x="131.5" y="96" width="5" height="9" fill="#475569"/><rect x="139.2" y="96" width="5" height="9" fill="#475569"/><rect x="146.9" y="96" width="5" height="9" fill="#475569"/><rect x="154.6" y="96" width="5" height="9" fill="#475569"/><rect x="162.3" y="96" width="5" height="9" fill="#475569"/><rect x="170.0" y="96" width="5" height="9" fill="#475569"/><rect x="177.7" y="96" width="5" height="9" fill="#475569"/><rect x="185.4" y="96" width="5" height="9" fill="#475569"/><rect x="193.1" y="96" width="5" height="9" fill="#475569"/><rect x="200.8" y="96" width="5" height="9" fill="#475569"/><rect x="208.5" y="96" width="5" height="9" fill="#475569"/><rect x="216.2" y="96" width="5" height="9" fill="#475569"/><rect x="223.9" y="96" width="5" height="9" fill="#475569"/><rect x="231.6" y="96" width="5" height="9" fill="#475569"/><rect x="239.3" y="96" width="5" height="9" fill="#475569"/><rect x="247.0" y="96" width="5" height="9" fill="#475569"/><rect x="254.7" y="96" width="5" height="9" fill="#475569"/><rect x="262.4" y="96" width="5" height="9" fill="#475569"/><rect x="270.1" y="96" width="5" height="9" fill="#475569"/><rect x="277.8" y="96" width="5" height="9" fill="#475569"/><rect x="285.5" y="96" width="5" height="9" fill="#475569"/><rect x="293.2" y="96" width="5" height="9" fill="#475569"/><rect x="300.9" y="96" width="5" height="9" fill="#475569"/><rect x="308.6" y="96" width="5" height="9" fill="#475569"/><rect x="316.3" y="96" width="5" height="9" fill="#475569"/><rect x="324.0" y="96" width="5" height="9" fill="#475569"/><rect x="331.7" y="96" width="5" height="9" fill="#475569"/><rect x="339.4" y="96" width="5" height="9" fill="#475569"/><rect x="347.1" y="96" width="5" height="9" fill="#475569"/><rect x="354.8" y="96" width="5" height="9" fill="#475569"/><rect x="362.5" y="96" width="5" height="9" fill="#475569"/><rect x="370.2" y="96" width="5" height="9" fill="#475569"/><rect x="377.9" y="96" width="5" height="9" fill="#475569"/><rect x="16.0" y="108" width="5" height="9" fill="#475569"/><rect x="23.7" y="108" width="5" height="9" fill="#475569"/><rect x="31.4" y="108" width="5" height="9" fill="#475569"/><rect x="39.1" y="108" width="5" height="9" fill="#475569"/><rect x="46.8" y="108" width="5" height="9" fill="#475569"/><rect x="54.5" y="108" width="5" height="9" fill="#475569"/><rect x="62.2" y="108" width="5" height="9" fill="#475569"/><rect x="69.9" y="108" width="5" height="9" fill="#475569"/><rect x="77.6" y="108" width="5" height="9" fill="#475569"/><rect x="85.3" y="108" width="5" height="9" fill="#475569"/><rect x="93.0" y="108" width="5" height="9" fill="#475569"/><rect x="100.7" y="108" width="5" height="9" fill="#475569"/><rect x="108.4" y="108" width="5" height="9" fill="#475569"/><rect x="116.1" y="108" width="5" height="9" fill="#475569"/><rect x="123.8" y="108" width="5" height="9" fill="#475569"/><rect x="131.5" y="108" width="5" height="9" fill="#475569"/><rect x="139.2" y="108" width="5" height="9" fill="#475569"/><rect x="146.9" y="108" width="5" height="9" fill="#475569"/><rect x="154.6" y="108" width="5" height="9" fill="#475569"/><rect x="162.3" y="108" width="5" height="9" fill="#475569"/><rect x="170.0" y="108" width="5" height="9" fill="#475569"/><rect x="177.7" y="108" width="5" height="9" fill="#475569"/><rect x="185.4" y="108" width="5" height="9" fill="#475569"/><rect x="193.1" y="108" width="5" height="9" fill="#475569"/><rect x="200.8" y="108" width="5" height="9" fill="#475569"/><rect x="208.5" y="108" width="5" height="9" fill="#475569"/><rect x="216.2" y="108" width="5" height="9" fill="#475569"/><rect x="223.9" y="108" width="5" height="9" fill="#475569"/><rect x="231.6" y="108" width="5" height="9" fill="#475569"/><rect x="239.3" y="108" width="5" height="9" fill="#475569"/><rect x="247.0" y="108" width="5" height="9" fill="#475569"/><rect x="254.7" y="108" width="5" height="9" fill="#475569"/><rect x="262.4" y="108" width="5" height="9" fill="#475569"/><rect x="270.1" y="108" width="5" height="9" fill="#475569"/><rect x="277.8" y="108" width="5" height="9" fill="#475569"/><rect x="285.5" y="108" width="5" height="9" fill="#475569"/><rect x="293.2" y="108" width="5" height="9" fill="#475569"/><rect x="300.9" y="108" width="5" height="9" fill="#475569"/><rect x="308.6" y="108" width="5" height="9" fill="#475569"/><rect x="316.3" y="108" width="5" height="9" fill="#475569"/><rect x="324.0" y="108" width="5" height="9" fill="#475569"/><rect x="331.7" y="108" width="5" height="9" fill="#475569"/><rect x="339.4" y="108" width="5" height="9" fill="#475569"/><rect x="347.1" y="108" width="5" height="9" fill="#475569"/><rect x="354.8" y="108" width="5" height="9" fill="#475569"/><rect x="362.5" y="108" width="5" height="9" fill="#475569"/><rect x="370.2" y="108" width="5" height="9" fill="#475569"/><rect x="377.9" y="108" width="5" height="9" fill="#475569"/><rect x="16.0" y="120" width="5" height="9" fill="#475569"/><rect x="23.7" y="120" width="5" height="9" fill="#475569"/><rect x="31.4" y="120" width="5" height="9" fill="#475569"/><rect x="39.1" y="120" width="5" height="9" fill="#475569"/><rect x="46.8" y="120" width="5" height="9" fill="#475569"/><rect x="54.5" y="120" width="5" height="9" fill="#475569"/><rect x="62.2" y="120" width="5" height="9" fill="#475569"/><rect x="69.9" y="120" width="5" height="9" fill="#475569"/><rect x="77.6" y="120" width="5" height="9" fill="#475569"/><rect x="85.3" y="120" width="5" height="9" fill="#475569"/><rect x="93.0" y="120" width="5" height="9" fill="#475569"/><rect x="100.7" y="120" width="5" height="9" fill="#475569"/><rect x="108.4" y="120" width="5" height="9" fill="#475569"/><rect x="116.1" y="120" width="5" height="9" fill="#475569"/><rect x="123.8" y="120" width="5" height="9" fill="#475569"/><rect x="131.5" y="120" width="5" height="9" fill="#475569"/><rect x="139.2" y="120" width="5" height="9" fill="#475569"/><rect x="146.9" y="120" width="5" height="9" fill="#475569"/><rect x="154.6" y="120" width="5" height="9" fill="#475569"/><rect x="162.3" y="120" width="5" height="9" fill="#475569"/><rect x="170.0" y="120" width="5" height="9" fill="#475569"/><rect x="177.7" y="120" width="5" height="9" fill="#475569"/><rect x="185.4" y="120" width="5" height="9" fill="#475569"/><rect x="193.1" y="120" width="5" height="9" fill="#475569"/><rect x="200.8" y="120" width="5" height="9" fill="#475569"/><rect x="208.5" y="120" width="5" height="9" fill="#475569"/><rect x="216.2" y="120" width="5" height="9" fill="#475569"/><rect x="223.9" y="120" width="5" height="9" fill="#475569"/><rect x="231.6" y="120" width="5" height="9" fill="#475569"/><rect x="239.3" y="120" width="5" height="9" fill="#475569"/><rect x="247.0" y="120" width="5" height="9" fill="#475569"/><rect x="254.7" y="120" width="5" height="9" fill="#475569"/><rect x="262.4" y="120" width="5" height="9" fill="#475569"/><rect x="270.1" y="120" width="5" height="9" fill="#475569"/><rect x="277.8" y="120" width="5" height="9" fill="#475569"/><rect x="285.5" y="120" width="5" height="9" fill="#475569"/><rect x="293.2" y="120" width="5" height="9" fill="#475569"/><rect x="300.9" y="120" width="5" height="9" fill="#475569"/><rect x="308.6" y="120" width="5" height="9" fill="#475569"/><rect x="316.3" y="120" width="5" height="9" fill="#475569"/><rect x="324.0" y="120" width="5" height="9" fill="#475569"/><rect x="331.7" y="120" width="5" height="9" fill="#475569"/><rect x="339.4" y="120" width="5" height="9" fill="#475569"/><rect x="347.1" y="120" width="5" height="9" fill="#475569"/><rect x="354.8" y="120" width="5" height="9" fill="#475569"/><rect x="362.5" y="120" width="5" height="9" fill="#475569"/><rect x="370.2" y="120" width="5" height="9" fill="#475569"/><rect x="377.9" y="120" width="5" height="9" fill="#475569"/><rect x="16.0" y="132" width="5" height="9" fill="#475569"/><rect x="23.7" y="132" width="5" height="9" fill="#475569"/><rect x="31.4" y="132" width="5" height="9" fill="#475569"/><rect x="39.1" y="132" width="5" height="9" fill="#475569"/><rect x="46.8" y="132" width="5" height="9" fill="#475569"/><rect x="54.5" y="132" width="5" height="9" fill="#475569"/><rect x="62.2" y="132" width="5" height="9" fill="#475569"/><rect x="69.9" y="132" width="5" height="9" fill="#475569"/><rect x="77.6" y="132" width="5" height="9" fill="#475569"/><rect x="85.3" y="132" width="5" height="9" fill="#475569"/><rect x="93.0" y="132" width="5" height="9" fill="#475569"/><rect x="100.7" y="132" width="5" height="9" fill="#475569"/><rect x="108.4" y="132" width="5" height="9" fill="#475569"/><rect x="116.1" y="132" width="5" height="9" fill="#475569"/><rect x="123.8" y="132" width="5" height="9" fill="#475569"/><rect x="131.5" y="132" width="5" height="9" fill="#475569"/><rect x="139.2" y="132" width="5" height="9" fill="#475569"/><rect x="146.9" y="132" width="5" height="9" fill="#475569"/><rect x="154.6" y="132" width="5" height="9" fill="#475569"/><rect x="162.3" y="132" width="5" height="9" fill="#475569"/><rect x="170.0" y="132" width="5" height="9" fill="#475569"/><rect x="177.7" y="132" width="5" height="9" fill="#475569"/><rect x="185.4" y="132" width="5" height="9" fill="#475569"/><rect x="193.1" y="132" width="5" height="9" fill="#475569"/><rect x="200.8" y="132" width="5" height="9" fill="#475569"/><rect x="208.5" y="132" width="5" height="9" fill="#475569"/><rect x="216.2" y="132" width="5" height="9" fill="#475569"/><rect x="223.9" y="132" width="5" height="9" fill="#475569"/><rect x="231.6" y="132" width="5" height="9" fill="#475569"/><rect x="239.3" y="132" width="5" height="9" fill="#475569"/><rect x="247.0" y="132" width="5" height="9" fill="#475569"/><rect x="254.7" y="132" width="5" height="9" fill="#475569"/><rect x="262.4" y="132" width="5" height="9" fill="#475569"/><rect x="270.1" y="132" width="5" height="9" fill="#475569"/><rect x="277.8" y="132" width="5" height="9" fill="#475569"/><rect x="285.5" y="132" width="5" height="9" fill="#475569"/><rect x="293.2" y="132" width="5" height="9" fill="#475569"/><rect x="300.9" y="132" width="5" height="9" fill="#475569"/><rect x="308.6" y="132" width="5" height="9" fill="#475569"/><rect x="316.3" y="132" width="5" height="9" fill="#475569"/><rect x="324.0" y="132" width="5" height="9" fill="#475569"/><rect x="331.7" y="132" width="5" height="9" fill="#475569"/><rect x="339.4" y="132" width="5" height="9" fill="#475569"/><rect x="347.1" y="132" width="5" height="9" fill="#475569"/><rect x="354.8" y="132" width="5" height="9" fill="#475569"/><rect x="362.5" y="132" width="5" height="9" fill="#475569"/><rect x="370.2" y="132" width="5" height="9" fill="#475569"/><rect x="377.9" y="132" width="5" height="9" fill="#475569"/><rect x="16.0" y="144" width="5" height="9" fill="#475569"/><rect x="23.7" y="144" width="5" height="9" fill="#475569"/><rect x="31.4" y="144" width="5" height="9" fill="#475569"/><rect x="39.1" y="144" width="5" height="9" fill="#475569"/><rect x="46.8" y="144" width="5" height="9" fill="#475569"/><rect x="54.5" y="144" width="5" height="9" fill="#475569"/><rect x="62.2" y="144" width="5" height="9" fill="#475569"/><rect x="69.9" y="144" width="5" height="9" fill="#475569"/><rect x="77.6" y="144" width="5" height="9" fill="#475569"/><rect x="85.3" y="144" width="5" height="9" fill="#475569"/><rect x="93.0" y="144" width="5" height="9" fill="#475569"/><rect x="100.7" y="144" width="5" height="9" fill="#475569"/><rect x="108.4" y="144" width="5" height="9" fill="#475569"/><rect x="116.1" y="144" width="5" height="9" fill="#475569"/><rect x="123.8" y="144" width="5" height="9" fill="#475569"/><rect x="131.5" y="144" width="5" height="9" fill="#475569"/><rect x="139.2" y="144" width="5" height="9" fill="#475569"/><rect x="146.9" y="144" width="5" height="9" fill="#475569"/><rect x="154.6" y="144" width="5" height="9" fill="#475569"/><rect x="162.3" y="144" width="5" height="9" fill="#475569"/><rect x="170.0" y="144" width="5" height="9" fill="#475569"/><rect x="177.7" y="144" width="5" height="9" fill="#475569"/><rect x="185.4" y="144" width="5" height="9" fill="#475569"/><rect x="193.1" y="144" width="5" height="9" fill="#475569"/><rect x="200.8" y="144" width="5" height="9" fill="#475569"/><rect x="208.5" y="144" width="5" height="9" fill="#475569"/><rect x="216.2" y="144" width="5" height="9" fill="#475569"/><rect x="223.9" y="144" width="5" height="9" fill="#475569"/><rect x="231.6" y="144" width="5" height="9" fill="#475569"/><rect x="239.3" y="144" width="5" height="9" fill="#475569"/><rect x="247.0" y="144" width="5" height="9" fill="#475569"/><rect x="254.7" y="144" width="5" height="9" fill="#475569"/><rect x="262.4" y="144" width="5" height="9" fill="#475569"/><rect x="270.1" y="144" width="5" height="9" fill="#475569"/><rect x="277.8" y="144" width="5" height="9" fill="#475569"/><rect x="285.5" y="144" width="5" height="9" fill="#475569"/><rect x="293.2" y="144" width="5" height="9" fill="#475569"/><rect x="300.9" y="144" width="5" height="9" fill="#475569"/><rect x="308.6" y="144" width="5" height="9" fill="#475569"/><rect x="316.3" y="144" width="5" height="9" fill="#475569"/><rect x="324.0" y="144" width="5" height="9" fill="#475569"/><rect x="331.7" y="144" width="5" height="9" fill="#475569"/><rect x="339.4" y="144" width="5" height="9" fill="#475569"/><rect x="347.1" y="144" width="5" height="9" fill="#475569"/><rect x="354.8" y="144" width="5" height="9" fill="#475569"/><rect x="362.5" y="144" width="5" height="9" fill="#475569"/><rect x="370.2" y="144" width="5" height="9" fill="#475569"/><rect x="377.9" y="144" width="5" height="9" fill="#475569"/><rect x="16.0" y="156" width="5" height="9" fill="#475569"/><rect x="23.7" y="156" width="5" height="9" fill="#475569"/><rect x="31.4" y="156" width="5" height="9" fill="#475569"/><rect x="39.1" y="156" width="5" height="9" fill="#475569"/><rect x="46.8" y="156" width="5" height="9" fill="#475569"/><rect x="54.5" y="156" width="5" height="9" fill="#475569"/><rect x="62.2" y="156" width="5" height="9" fill="#475569"/><rect x="69.9" y="156" width="5" height="9" fill="#475569"/><rect x="77.6" y="156" width="5" height="9" fill="#475569"/><rect x="85.3" y="156" width="5" height="9" fill="#475569"/><rect x="93.0" y="156" width="5" height="9" fill="#475569"/><rect x="100.7" y="156" width="5" height="9" fill="#475569"/><rect x="108.4" y="156" width="5" height="9" fill="#475569"/><rect x="116.1" y="156" width="5" height="9" fill="#475569"/><rect x="123.8" y="156" width="5" height="9" fill="#475569"/><rect x="131.5" y="156" width="5" height="9" fill="#475569"/><rect x="139.2" y="156" width="5" height="9" fill="#475569"/><rect x="146.9" y="156" width="5" height="9" fill="#475569"/><rect x="154.6" y="156" width="5" height="9" fill="#475569"/><rect x="162.3" y="156" width="5" height="9" fill="#475569"/><rect x="170.0" y="156" width="5" height="9" fill="#475569"/><rect x="177.7" y="156" width="5" height="9" fill="#475569"/><rect x="185.4" y="156" width="5" height="9" fill="#475569"/><rect x="193.1" y="156" width="5" height="9" fill="#475569"/><rect x="200.8" y="156" width="5" height="9" fill="#475569"/><rect x="208.5" y="156" width="5" height="9" fill="#475569"/><rect x="216.2" y="156" width="5" height="9" fill="#475569"/><rect x="223.9" y="156" width="5" height="9" fill="#475569"/><rect x="231.6" y="156" width="5" height="9" fill="#475569"/><rect x="239.3" y="156" width="5" height="9" fill="#475569"/><rect x="247.0" y="156" width="5" height="9" fill="#475569"/><rect x="254.7" y="156" width="5" height="9" fill="#475569"/><rect x="262.4" y="156" width="5" height="9" fill="#475569"/><rect x="270.1" y="156" width="5" height="9" fill="#475569"/><rect x="277.8" y="156" width="5" height="9" fill="#475569"/><rect x="285.5" y="156" width="5" height="9" fill="#475569"/><rect x="293.2" y="156" width="5" height="9" fill="#475569"/><rect x="300.9" y="156" width="5" height="9" fill="#475569"/><rect x="308.6" y="156" width="5" height="9" fill="#475569"/><rect x="316.3" y="156" width="5" height="9" fill="#475569"/><rect x="324.0" y="156" width="5" height="9" fill="#475569"/><rect x="331.7" y="156" width="5" height="9" fill="#475569"/><rect x="339.4" y="156" width="5" height="9" fill="#475569"/><rect x="347.1" y="156" width="5" height="9" fill="#475569"/><rect x="354.8" y="156" width="5" height="9" fill="#475569"/><rect x="362.5" y="156" width="5" height="9" fill="#475569"/><rect x="370.2" y="156" width="5" height="9" fill="#475569"/><rect x="377.9" y="156" width="5" height="9" fill="#475569"/><rect x="16.0" y="168" width="5" height="9" fill="#475569"/><rect x="23.7" y="168" width="5" height="9" fill="#475569"/><rect x="31.4" y="168" width="5" height="9" fill="#475569"/><rect x="39.1" y="168" width="5" height="9" fill="#475569"/><rect x="46.8" y="168" width="5" height="9" fill="#475569"/><rect x="54.5" y="168" width="5" height="9" fill="#475569"/><rect x="62.2" y="168" width="5" height="9" fill="#475569"/><rect x="69.9" y="168" width="5" height="9" fill="#475569"/><rect x="77.6" y="168" width="5" height="9" fill="#475569"/><rect x="85.3" y="168" width="5" height="9" fill="#475569"/><rect x="93.0" y="168" width="5" height="9" fill="#475569"/><rect x="100.7" y="168" width="5" height="9" fill="#475569"/><rect x="108.4" y="168" width="5" height="9" fill="#475569"/><rect x="116.1" y="168" width="5" height="9" fill="#475569"/><rect x="123.8" y="168" width="5" height="9" fill="#475569"/><rect x="131.5" y="168" width="5" height="9" fill="#475569"/><rect x="139.2" y="168" width="5" height="9" fill="#475569"/><rect x="146.9" y="168" width="5" height="9" fill="#475569"/><rect x="154.6" y="168" width="5" height="9" fill="#475569"/><rect x="162.3" y="168" width="5" height="9" fill="#475569"/><rect x="170.0" y="168" width="5" height="9" fill="#475569"/><rect x="177.7" y="168" width="5" height="9" fill="#475569"/><rect x="185.4" y="168" width="5" height="9" fill="#475569"/><rect x="193.1" y="168" width="5" height="9" fill="#475569"/><rect x="200.8" y="168" width="5" height="9" fill="#475569"/><rect x="208.5" y="168" width="5" height="9" fill="#475569"/><rect x="216.2" y="168" width="5" height="9" fill="#475569"/><rect x="223.9" y="168" width="5" height="9" fill="#475569"/><rect x="231.6" y="168" width="5" height="9" fill="#475569"/><rect x="239.3" y="168" width="5" height="9" fill="#475569"/><rect x="247.0" y="168" width="5" height="9" fill="#475569"/><rect x="254.7" y="168" width="5" height="9" fill="#475569"/><rect x="262.4" y="168" width="5" height="9" fill="#475569"/><rect x="270.1" y="168" width="5" height="9" fill="#475569"/><rect x="277.8" y="168" width="5" height="9" fill="#475569"/><rect x="285.5" y="168" width="5" height="9" fill="#475569"/><rect x="293.2" y="168" width="5" height="9" fill="#475569"/><rect x="300.9" y="168" width="5" height="9" fill="#475569"/><rect x="308.6" y="168" width="5" height="9" fill="#475569"/><rect x="316.3" y="168" width="5" height="9" fill="#475569"/><rect x="324.0" y="168" width="5" height="9" fill="#475569"/><rect x="331.7" y="168" width="5" height="9" fill="#475569"/><rect x="339.4" y="168" width="5" height="9" fill="#475569"/><text x="200" y="204" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">34 viraram lei em 2014</text><text x="200" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">as outras ficaram na lista</text></svg>
```

As razões das propostas são ótimas de ler. Um relatório tratava de uma missão de paz que os fatos já tinham ultrapassado. Outro contava violações de uma lei sobre pele de cães e gatos: em cinco anos, houve uma. Em outro, ninguém sabia dizer se a condição que o exigia tinha acontecido alguma vez [@gao2017, p. 12-13].

Por que tão pouco saiu? A auditoria aponta o processo, e três falhas cabem em qualquer empresa.

- **Quem podia decidir não viu a lista.** Ela devia ir junto do orçamento. Foi publicada em um site, na página de perguntas frequentes. Funcionários do Congresso ouvidos não sabiam que existia [@gao2017, p. 14-15].
- **A cota virou zero.** No primeiro ano pediu-se que cada órgão apontasse ao menos 10% dos seus relatórios. Dezoito de 35 não chegaram lá. Depois a cota deixou de ser cobrada [@gao2017, p. 16-17].
- **Reviram a lista velha, e não o todo.** Na terceira rodada, a instrução foi atualizar as propostas anteriores. Ao menos um órgão não pôde confirmar que tinha olhado os demais relatórios [@gao2017, p. 18].

A quarta explicação é nossa. Quem escreve o relatório paga o custo. Quem o recebe tem o benefício de saber que ele existe. Quando quem paga só pode **propor**, e quem não paga decide, a fila anda devagar. Na rede de lojas, dê a caneta a quem mantém, e o direito de veto a quem usa, com a obrigação de dizer para quê.

## Trocar de número justo quando ele começa a cair
Em fevereiro de 2019, o Twitter anunciou que deixaria de divulgar os usuários **ativos no mês** depois do trimestre seguinte. No lugar, passaria a mostrar os ativos **por dia** que podiam ver anúncios. O número que ia sair tinha caído de 330 para 321 milhões em um ano. O que ia entrar tinha subido de 115 para 126 milhões [@cnbc2019].

As duas leituras são possíveis com esses fatos.

**A favor.** Contar gente que entra uma vez por mês é mais perto da vaidade. Contar quem vem todo dia e pode ver um anúncio está ligado à receita. A troca segue o conselho desta aula.

**Contra.** O número que saiu era o que dava a má notícia. E o que entrou não servia para comparar com concorrentes, porque a definição era só daquela empresa.

A intenção não está nos números, e não vamos adivinhá-la. O que dá para julgar é a **forma**. Uma aposentadoria honesta tem quatro sinais: a regra foi escrita antes da queda; os dois números correm juntos por um tempo; a série antiga continua disponível; e alguém de fora da área que melhora com a troca concordou com ela. Falhou em todos? Trate a troca como a notícia.

Dentro da empresa isso é diário. Quando Raul pedir para tirar a taxa de volta "porque confunde", olhe o mês. Ela caiu? Então o pedido vai para a pauta, com os outros três sinais ao lado.

## Quando a série se parte
O Brasil trocou, a partir de 2014, a forma de captar os dados de emprego formal. O eSocial passou a substituir os sistemas próprios de dois registros antigos: o Caged, criado em 1965, e a Rais, de 1975. A razão era boa, com empresas informando uma vez só o que antes informavam várias. Quem estuda trabalho recebeu a mudança como ameaça, com medo de perder a continuidade das séries. Felipe Pateo e Mariana Almeida, do Ipea e do Ministério do Trabalho, contam que a transição foi longa e trouxe dificuldades. Avaliam que, terminada, ela aumentou a cobertura e a qualidade [@pateo2025, p. 207-208].

Uma das pessoas autoras trabalha no órgão que conduziu a mudança. Leia a avaliação sabendo disso.

A lição serve ao painel mais humilde. Quando um número substitui outro, o prejuízo mais comum não é perder o dado: é perder a **comparação**. Um ano depois, alguém pergunta "isto é mais ou menos que antes?", e não há resposta. O remédio é rodar os dois por um período que cubra um ciclo do negócio e publicar a ponte: "de janeiro a junho, o novo foi em média 4% menor que o velho, porque não conta devoluções".

## Quanto custa medir, em um hospital
Todo mundo concorda que medir custa. Quase ninguém mostra a conta. Anirudh Saraswathula e colegas fizeram isso no hospital Johns Hopkins, para o ano de 2018. O hospital informava **162** medidas de qualidade a órgãos de fora. Preparar e mandar consumiu 108.478 horas de trabalho e cerca de 5 milhões de dólares em pessoal, mais 600 mil em fornecedores [@saraswathula2023]. Em jornadas de 2.080 horas por ano, a conta da aula dá umas 52 pessoas em tempo integral.

A surpresa está no tipo. Medidas tiradas das contas enviadas aos planos de saúde custavam 37.554 dólares cada uma por ano. As eletrônicas, 1.902 [@saraswathula2023]. "Já temos o dado" não quer dizer "sai de graça".

E as medidas valiam a pena? Uma comissão de médicos avaliou 87 medidas para clínica geral nos Estados Unidos. Considerou válidas 37%. Inválidas, 35%. Para as outras, não havia certeza [@maclean2018].

É **um** hospital, enorme, em um país com muitos pagadores. O estudo separa o custo de informar do custo de melhorar o cuidado, e não mede o benefício. A conta também engana quem dividir e multiplicar: cortar metade das medidas não devolve metade das pessoas, porque várias saem do mesmo trabalho.

## Uma empresa de petróleo no Rio passou de catorze para oito
Falta um caso pequeno e nosso. Joana Rocha, em dissertação na PUC-Rio, acompanhou o redesenho das medidas de estoque em uma empresa de óleo e gás. Ela entrevistou 11 profissionais e encontrou 14 indicadores em quatro áreas. **Um** tinha meta. Para os outros 13, não havia ação combinada em caso de desvio [@rocha2019, p. 31-37].

Com perguntas próximas das desta aula (dá para agir com isto? é relevante? já existe um parecido?), ficaram oito. Entraram para todas as áreas dois de nível de serviço, que só uma área usava. A empresa fechou o ano de 2018 no formato velho, para não perder o vínculo com o histórico, e começou 2019 com o novo, em um teste de quatro meses feito em planilha [@rocha2019, p. 37-41].

O que aconteceu na divulgação merece um quadro na parede. As áreas que ficaram **pior** na medida nova passaram a questionar os dados e os critérios. As sugestões foram avaliadas, e as que faziam sentido entraram [@rocha2019, p. 40]. Discussão sobre método aparece quando o resultado dói. Isso não torna a crítica falsa. Um critério sobre consumo de peças, por exemplo, foi melhorado durante o teste [@rocha2019, p. 41].

É um caso só, contado por quem participou, e termina no piloto. Não sabemos se os oito continuavam oito dois anos depois.

## O medo guarda mais que a utilidade
Por que tanta coisa inútil fica? Noemi Penha entrevistou servidores de duas prefeituras do interior de São Paulo, Limeira e Rio Claro, que definem por quanto tempo guardar documentos. Ela encontrou, repetidas vezes, guarda movida por medo e receio das consequências legais. E encontrou também o antídoto: a tabela de prazos aprovada pela instituição dava respaldo e diminuía a insegurança de descartar [@penha2025, p. 179].

No serviço público o medo tem base. A mesma tese lembra que destruir documento público pode ser crime e que há um processo a cumprir [@penha2025, p. 179]. Um painel de prefeitura pode ser documento. Consulte o arquivo antes de apagar.

Para a rede de lojas, a consequência é prática. Pedir coragem a Plínio é má gestão. **Escreva a regra, e quem aprova a regra assume o risco.** "Arquivei o mapa porque ele cumpriu os três critérios da norma de março" é uma frase que se diz sem suar.

## O critério da decisão também erra
Esta aula apostou em "que decisão muda?". Quem discorda tem bons argumentos.

::: debate Só merece existir o número que muda uma decisão?
**Sim, na tela principal.** Atenção é curta. Cada número sem função rouba tempo de um que tem. E "pode ser útil um dia" justifica qualquer coisa.

**Não, porque a pergunta é feita a quem manda.** Um painel que nenhuma diretora usa pode ser o único lugar em que um cliente, um sindicato ou uma jornalista confere uma promessa. Para essas pessoas, prestar contas é o uso. Na consulta inglesa, alguém defendeu a contagem de leitos de terapia intensiva porque ela serviria em uma **pandemia**. O governo encerrou aquela coleta, porque os mesmos leitos já apareciam em outro relatório, mensal [@dh2013, p. 56].

**Não, porque há usos que só aparecem depois.** É o valor secundário de Schellenberg. O que ninguém consulta hoje pode ser a linha de base de amanhã.

**Onde a aula fica.** O critério da decisão manda na **primeira tela**. Para existir em algum lugar, valem também prova e memória. E quem é afetado por um número público precisa ser ouvido antes de ele sumir, mesmo que nunca tenha clicado.
:::

## Quem perde com uma boa faxina
- **Quem fez o painel.** Para algumas pessoas, aquilo é a única entrega visível do ano. O aviso com agradecimento e a data de criação é o mínimo. O registro de que o painel cumpriu a missão ajuda na avaliação.
- **Quem usa e não aparece.** A estagiária que tira uma tela toda segunda-feira não está na lista de diretores. Pergunte a quem monta os slides.
- **Quem se protegia com ele.** Um número público de horas extras pode incomodar a direção e proteger a equipe. Se o pedido de retirada vem de quem fica mal nele, a resposta padrão é não.
- **Quem trabalhava para alimentá-lo ganha.** Costuma ser gente que ninguém consultou quando o painel nasceu. Vale começar a faxina pelas medidas que exigem digitação.

## Quando não usar esta regra
- **A lei ou o contrato exige.** Guarde, com o prazo certo, mesmo sem um leitor.
- **O painel é de segurança.** Alarme que nunca tocou pode ser a prova de que a prevenção funciona. Teste-o em vez de aposentá-lo.
- **Há gente que se organiza por ele.** Um grupo que usa o número como meta combinada merece ser ouvido antes, mesmo que a direção o ache decorativo.
- **A empresa está em disputa judicial ou auditoria.** Suspenda a faxina e chame quem cuida do jurídico.
- **São cinco painéis.** Uma conversa de quinze minutos resolve. Regra, ficha e bloqueio servem a quem tem dezenas.
- **O número é ruim porque ninguém age.** Se a decisão existe e está sendo evitada, o problema está na reunião. Veja [aula:revisarmetrica] e [aula:medonumero].

# agora
## Exercícios, do mural à demonstração

::: exercicio 1. Vaidade para quem?
"Temos 40 mil livros no acervo." Para cada pessoa, diga se o número é instrumento, vaidade, prova, memória ou nenhum deles: (a) a diretora que abre o discurso com ele; (b) quem contrata o seguro contra incêndio; (c) a historiadora que escreve os cinquenta anos da biblioteca; (d) quem compra os livros do próximo semestre.
:::

::: solucao
(a) Vaidade, se nenhum valor mudaria o que ela faz. (b) Instrumento: o valor segurado depende dele. (c) Memória. (d) Nenhum: ela precisa de falta, fila de espera e uso por assunto. O número é o mesmo nas quatro linhas. O exercício serve para notar que tirar o total do painel de compras não exige apagá-lo da apólice.
:::

::: exercicio 2. O teto
Um clube recebe 300 pessoas novas por mês e perde 15% das ativas a cada mês. (i) Qual é o teto de pessoas ativas? (ii) Em dois anos, quantas inscrições o painel mostrará? (iii) A direção pode dobrar as inscrições ou reduzir a perda para 10%. O que cada uma faz com o teto?
:::

::: solucao
(i) $300/0{,}15 = 2.000$. (ii) $300 \times 24 = 7.200$ inscrições. (iii) Dobrar as inscrições leva o teto a 4.000. Reduzir a perda leva a $300/0{,}10 = 3.000$. Dobrar parece melhor. Falta o custo de cada caminho e um detalhe do modelo: ele supõe que as pessoas novas ficam tanto quanto as antigas. Foi essa a suposição que falhou com o pincel de brinde de Raul.
:::

::: exercicio 3. Quanto vale o silêncio
Você acha que há 30% de chance de alguém usar um painel. Mandou um aviso e ninguém respondeu. Quem usa responde em 40% das vezes. Depois bloqueou o painel por duas semanas, e quem usa reclamaria em 90% das vezes. Ninguém reclamou. Qual é a chance agora? O que você supôs ao fazer a conta?
:::

::: solucao
Depois do aviso: $0{,}3 \times 0{,}6 = 0{,}18$, dividido por $0{,}18 + 0{,}70 = 0{,}88$. Dá 20,5%. Depois do bloqueio: $0{,}205 \times 0{,}1 = 0{,}0205$, dividido por $0{,}0205 + 0{,}795 = 0{,}8155$. Dá 2,5%.

Duas suposições. A primeira: responder ao aviso e reclamar do bloqueio são independentes, dado que a pessoa usa. Alguém de licença falha nos dois. A segunda: a pessoa precisaria do painel **durante** as duas semanas. Para uso anual, os 90% são falsos, e o bloqueio informa quase nada. Por isso a pergunta "de quanto em quanto tempo?" está no aviso.
:::

::: exercicio 4. Três preços
Manter custa 10 horas por ano. Arquivar custa 3. Trazer de volta, 2. Refazer do zero, 25. (i) Com que chance de uso anual vale arquivar em vez de apagar? (ii) Com 60% de chance, compare as três saídas. (iii) Que custo falta na conta se o painel for o de temperatura da geladeira de vacinas?
:::

::: solucao
(i) $p > 3/(25-2) = 13\%$. (ii) Manter: 10. Arquivar: $3 + 0{,}6 \times 2 = 4{,}2$. Apagar: $0{,}6 \times 25 = 15$. Arquivar ganha. (iii) Falta o dano durante a espera. Se a vacina estraga em horas, "trazer de volta em 2 horas" não é um custo de 2 horas. O painel fica vivo, e a conta não se aplica: ela serve para informação que pode esperar.
:::

::: exercicio 5. A melhora que ninguém fez
Um curso tem 200 alunos que quase nunca desistem (2% por mês) e 200 que desistem muito (50% por mês). (i) Calcule a permanência do grupo no primeiro e no segundo mês. (ii) A coordenação criou uma tutoria no segundo mês e atribui a ela a melhora. O que você pede para ver?
:::

::: solucao
(i) Primeiro mês: ficam $196 + 100 = 296$ de 400, ou 74%. Segundo: ficam $192{,}08 + 50 = 242{,}08$ de 296, ou 81,8%. (ii) A subida de quase oito pontos apareceria sem tutoria nenhuma. Peça a permanência no segundo mês da turma **anterior**, que não teve tutoria. Melhor ainda: ofereça a tutoria por sorteio, se não couber todo mundo.
:::

::: exercicio 6. Demonstração
Prove que, no modelo da seção "A ideia", se a entrada mensal $n$ subir para $n' > n$ em um certo mês e a fração de saída continuar $c$, o número de ativas sobe todo mês a partir daí, até perto do novo teto. Suponha que as ativas estavam em $n/c$. Depois explique por que isso torna **perigoso** julgar uma campanha pelos três primeiros meses.
:::

::: solucao
Seja $D_t = n'/c - A_t$. Da recorrência, $D_t = n'/c - (1-c)A_{t-1} - n' = (1-c)\,(n'/c - A_{t-1}) = (1-c)D_{t-1}$. No começo, $D_0 = (n'-n)/c > 0$. Logo $D_t = (1-c)^t D_0$ é positivo e diminui sempre, e $A_t$ sobe a cada mês sem passar de $n'/c$.

O perigo: os primeiros meses mostram a maior parte da subida **mensal**, porque os ganhos encolhem na razão $1-c$. O primeiro ganho é $n'-n$; o segundo, $(1-c)(n'-n)$. Quem projeta a reta dos três primeiros meses promete um crescimento que o próprio modelo desmente, mesmo que a campanha continue igual.
:::

::: exercicio 7. A retirada suspeita
O gerente de uma central de atendimento pede para trocar "chamados resolvidos na primeira ligação" por "satisfação de quem respondeu à pesquisa". O primeiro caiu de 71% para 62% no trimestre. O segundo está em 94%, com 6% de respostas. Escreva a resposta em até cinco frases.
:::

::: solucao
Uma possível: "Podemos discutir a troca, e a decisão não sai neste trimestre, porque o número atual está caindo e precisamos entender por quê. Os 94% são de 6 em cada 100 pessoas; não sabemos o que as outras 94 acham. Proponho mostrar os dois até setembro. Enquanto isso, a sua equipe traz os dez motivos mais comuns de segunda ligação. Se em setembro a satisfação explicar algo que a resolução não explica, ela entra, e a série antiga continua guardada." A resposta não acusa. Ela aplica os quatro sinais da aposentadoria honesta.
:::

## Um caso de qualificação: duzentos e quarenta painéis e um prazo
::: exercicio 8. O caso
A Rede Ipê, fictícia, administra 60 postos de saúde de um município. Tem 240 painéis. O contrato da ferramenta será renovado em 45 dias, e o preço cai 40% se ela ficar com até 150. A diretora administrativa mandou uma ordem de uma linha: "apaguem tudo que teve menos de cinco acessos em 90 dias". São 118 painéis.

Você recebeu estes fatos:

- O contador de acessos foi ligado há **quatro meses**. Ele não registra as televisões das salas de espera nem o que é enviado por e-mail.
- Dos 118, 31 mostram dados com nome de paciente. Ninguém sabe quem os criou.
- Um dos 118 mostra horas extras por posto. O sindicato o cita em uma negociação em curso. A gerência de pessoal pediu a retirada em separado, na semana passada.
- Outro mostra a temperatura das geladeiras de vacina. Teve um acesso. Uma enfermeira conta que ele manda uma mensagem quando passa do limite, e que por isso ninguém abre.
- O painel mais aberto da rede, com 1.300 pessoas, é o "Total de atendimentos desde 2015". O prefeito o usa em discursos.
- Doze painéis são entregues por exigência de um convênio com o estado. Seis estão entre os 118.
- Quatro pessoas mantêm tudo. Duas saem de férias em três semanas.

Escreva, em até duas páginas: (1) a resposta à diretora; (2) o que fazer com cada grupo; (3) o plano de 45 dias; (4) o que dizer ao sindicato, à gerência de pessoal e ao prefeito; (5) o que você não conseguirá saber no prazo; (6) a regra que fica.
:::

::: solucao Uma resposta defensável, comentada
**(1) À diretora.** Dá para chegar a 150 sem apagar quase nada. A ordem, como está, apagaria o alarme das vacinas e seis entregas obrigatórias, e apagaria um documento citado em uma negociação. Proponho **retirar da ferramenta** no lugar de apagar. É a contagem na ferramenta que muda o preço. Antes de prometer, confirmo com o fornecedor se painel arquivado conta.

**(2) Os grupos.** *Convênio (6) e vacinas (1):* ficam. *Horas extras (1):* fica, e o pedido da gerência é respondido por escrito. *Com nome de paciente (31):* prioridade máxima, por outro motivo: acesso fechado hoje, consulta a quem responde por dados pessoais e, para cada um, finalidade ou eliminação conforme a lei [@lgpd2018, art. 15-16]. Dado de saúde pede cuidado maior, e prontuário tem regra própria de guarda; quem decide é a área habilitada. *Os outros 79:* aviso, bloqueio, arquivo.

Conta: $118 - 6 - 1 - 1 = 110$. Se os 110 saírem da ferramenta, ficam 130, abaixo de 150. Há folga de 20 para quem reclamar com razão.

**(3) O plano.** *Dias 1 a 5:* fechar o acesso aos 31; congelar pedidos de painel novo; lista completa com criador, última edição e o que depende de cada um. *Dias 6 a 15:* aviso pessoal a quem abriu ou editou no último ano, com "para quê" e "de quanto em quanto tempo"; conversa com seis postos sobre televisões e e-mails. *Dias 16 a 35:* bloqueio. A equipe estará com metade das pessoas; por isso o bloqueio, que dá pouco trabalho, cai nesse período. *Dias 36 a 42:* arquivo, com ficha. *Dia 43:* número final à diretora. Nada é apagado antes de um ano, exceto o que a lei manda eliminar.

**(4) As conversas.** *Sindicato:* o painel continua, e a definição não muda durante a negociação. *Gerência de pessoal:* se o número está errado, vamos corrigi-lo com a definição à vista; se incomoda, essa é a razão para ele ficar. *Prefeito:* o total continua disponível para discursos; para decidir, oferecemos a espera por consulta. A escolha é dele, e a conversa é a sós, antes de qualquer mudança.

**(5) O que não saberei.** Uso anual: o contador tem quatro meses. Uso por televisão e e-mail, salvo o que os postos contarem. Escrevo isso no relatório, e a guarda de um ano existe para cobrir essa ignorância.

**(6) A regra.** Todo painel nasce com pergunta, responsável e data de saída. Quem mantém pode retirar; quem usa pode vetar, dizendo para quê. Os que têm dado de pessoas passam por aprovação antes de nascer.

**Critérios de correção.** Excelente: separa retirar de apagar; percebe que zero acesso pode ser um alarme saudável; trata os 31 como problema de proteção de dados, e não de limpeza; recusa o pedido da gerência sem acusar; declara o limite do contador; faz a conta fechar. Bom: monta o plano com aviso e volta, e acha os seis do convênio. Insuficiente: cumpre a ordem; ou recusa tudo e perde o desconto; ou promete que "nada será perdido". Também é defensável pedir ao fornecedor sessenta dias a mais e fazer com calma, se a resposta disser quanto isso custa.
:::

## A folha da revisão, pronta para copiar
| Painel | Pergunta que responde | Última escolha feita com ele | Outra razão para existir | Destino | Data |
|---|---|---|---|---|---|
| Estoque baixo | O que comprar esta semana? | 12 de maio, tinta branca | Nenhuma | Fica | Rever em novembro |
| Fechamento anual | O balanço pode ser aprovado? | Março | Prova, exigida por lei | Congela em abril, volta em fevereiro | 1º de fevereiro |
| Total de cadastros | Quantos já passaram por aqui? | Nenhuma | Celebração | Mural da entrada | 30 de junho |
| Mapa de 2023 | Onde abrir em 2023? | Pergunta encerrada | Memória | Uma cópia parada | 31 de julho |

A terceira coluna é a que dá trabalho. Se a reunião só tiver tempo para uma, preencha essa. O caso é fictício.

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Perguntar "o que tiramos?" muda o resultado de uma revisão de painel, em comparação com "como melhoramos?"

**Método.** Sessenta pessoas que usam painéis no trabalho, sorteadas em dois grupos. Todas recebem o mesmo painel de catorze números, com uma descrição da empresa e das decisões da semana. Metade lê "como você melhoraria este painel?". A outra lê "como você melhoraria este painel? Você pode acrescentar ou tirar". Cada uma entrega uma lista de mudanças. Depois, outras pessoas usam os painéis resultantes para responder a cinco perguntas da semana.

**Medida.** Quantos números saem; quantos entram; acertos e tempo de quem usa o painel resultante.

**Ameaças.** Um painel de mentira não tem dono, e o apego é metade do problema real. Trinta por grupo só mostram diferenças grandes. Quem escolhe as cinco perguntas decide, sem querer, que números eram úteis: elas precisam ser escritas antes e por outra pessoa.

**O que seria uma surpresa.** Se o lembrete aumentar as remoções e piorar os acertos, tirar mais não é melhorar. Isso mudaria o tom desta aula.

# lembrar
## O que está firme, o que é razoável e o que falta medir
- **Firme, por demonstração:** um total acumulado cresce mesmo com a atividade parada; a frequência de uso não ordena o valor; uma taxa de permanência pode subir sem ninguém mudar.
- **Medido, em contextos específicos:** as pessoas esquecem de propor remoções; tirar o prêmio de um indicador derrubou o registro em consultórios ingleses quando não havia outro incentivo; informar medidas custa milhões a um hospital grande.
- **Razoável, com relato e lógica:** a ordem avisar, bloquear, arquivar, apagar; a ficha de saída; a data de revisão.
- **Inferência desta aula:** os quatro sinais da aposentadoria honesta; as quatro razões para um painel existir.
- **Não encontrado nesta busca:** um estudo que compare empresas que limparam painéis com outras que não limparam e meça a qualidade das decisões. As porcentagens de "painéis nunca usados" que circulam em textos de fornecedores não trazem método, e por isso ficaram fora daqui.

## O debate de fundo: quem precisa provar?
**Quem quer manter.** Atenção e manutenção são pagas todo dia. Se ninguém consegue apontar um uso, a dúvida deve pesar para a saída. É a escolha da Meta, com muita evidência automática antes.

**Quem quer tirar.** Quem usa pouco costuma ter pouca voz. O arquivista de 1956 lembrava que o lixo de um pesquisador pode ser precioso para outro [@schellenberg1956]. Exigir prova de quem não está na sala é decidir contra ele.

**Uma saída.** Dividir a prova conforme a volta. Para tirar da frente, congelar e bloquear, que se desfazem em minutos, a dúvida pesa para **tirar**. Para apagar, pesa para **manter**, salvo quando a lei mandar eliminar. A mesma dúvida recebe duas respostas, porque o erro custa diferente.

## Três perguntas abertas
::: aberto Quanto do que some com um indicador é trabalho, e quanto é registro?
Minchin e colegas dizem que os dados não separam as duas coisas e pedem retirada por sorteio, para se saber mais [@minchin2018, p. 956]. **Pergunta:** quando um número sai do painel, o trabalho que ele acompanhava continua? **Método:** retirar por sorteio, em metade das equipes, um indicador sem prêmio ligado, e medir o trabalho por outra fonte que ninguém avisa. **Ameaça ética:** se o indicador protege alguém, a retirada não pode ser experimento.
:::

::: aberto Existe janela certa para declarar um painel sem uso?
Bibliotecas chegaram a respostas opostas com registros de empréstimo [@line1979; @eldredge1998]. Não achamos estudo equivalente com painéis. **Pergunta:** depois de quantos meses parado a chance de voltar a ser usado fica abaixo de 2%? **Dado:** registros de acesso de várias empresas, por dois anos ou mais. **Ameaça:** os registros não veem televisões, e-mails e capturas de tela, e o erro cresce onde há mais gente que usa sem acesso próprio.
:::

::: aberto Trocar de número quando ele cai engana alguém?
A orientação americana pede que a mudança seja explicada [@sec2020]. **Pergunta:** quem lê relatórios percebe quando um número some? **Método:** mostrar a pessoas da área dois relatórios seguidos, um com a troca avisada e outro com a troca silenciosa, e perguntar como vai a empresa. **Ameaça:** quem participa de estudo lê com mais atenção que quem lê na sexta-feira à tarde.
:::

## O que faria esta aula mudar de conselho
- Prova de que painéis com números sem função decidem tão bem quanto os enxutos. Nesse caso a faxina seria só economia.
- Evidência de que o bloqueio de teste causa mais dano do que evita.
- Um registro de uso que enxergue quem lê sem clicar. Aí a contagem mereceria mais peso.

## Para a segunda-feira
1. Escreva na pauta: "o que tiramos do painel?". Só isso, por quinze minutos.
2. Pegue o número mais aberto e pergunte a quem o apresenta: "quando foi a última vez que você fez algo diferente por causa dele?".
3. Pegue o painel com zero acesso. Confira se o contador funciona e se há alguém que o recebe por outro caminho.
4. Congele um. Escreva a tarja: até quando, por quê, a quem pedir.
5. Se houver nome de cliente em um painel sem dono, feche o acesso hoje e procure quem cuida de dados pessoais.
6. Para o próximo painel novo, peça a data de saída antes da cor.
7. Agradeça, pelo nome, a quem fez o que está saindo.
