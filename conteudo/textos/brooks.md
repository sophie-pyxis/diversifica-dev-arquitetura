# ideia
## Quatro afirmações usam o mesmo nome
A primeira passada terminou com uma conta: depende do que falta e de quem chega. Fora da aula, a conversa costuma ser mais confusa, porque a expressão "lei de Brooks" virou etiqueta para quatro afirmações diferentes. Cada uma pede uma prova própria, e uma pode ser verdadeira com as outras falsas.

::: definicao As quatro afirmações
**Atraso.** Pôr gente em um projeto já atrasado faz o fim chegar mais tarde.

**Custo.** Pôr gente em um projeto já atrasado faz o trabalho inteiro consumir mais horas pagas.

**Rendimento.** Em times maiores, cada pessoa produz, em média, menos.

**Teto.** A partir de certo tamanho, o time inteiro produz menos do que produzia com menos gente.
:::

As duas primeiras falam de uma **mudança**: o que acontece com este projeto se alguém entrar agora. As duas últimas falam de uma **comparação**: o que se vê ao pôr lado a lado times de tamanhos diferentes. Trocar uma pela outra é o erro mais comum do assunto. Um estudo que compara mil times não diz o que acontecerá com o seu na segunda-feira. E um projeto que piorou depois de uma contratação não prova que times grandes rendem menos.

Repare também na distância entre rendimento e teto. Se cada pessoa rende 25% menos quando o time dobra, o time dobrado ainda produz 50% a mais: $2 \times 0{,}75 = 1{,}5$. O rendimento caiu, e o total subiu. Quem lê "produtividade cai com o tamanho" e conclui "time maior entrega menos" pulou uma multiplicação.

## De onde veio: um sistema operacional em apuros
Frederick Brooks dirigiu na IBM o desenvolvimento da família de computadores System/360 e, depois, o do sistema operacional que a acompanhava. Em uma entrevista de 2020 para o acervo do prêmio Turing, ele contou que os compiladores iam bem, que o sistema operacional estava em sérios apuros e que por isso aceitou adiar por um ano a mudança para a universidade [@brooks2020, p. 22].

O livro nasceu de uma pergunta feita no fim desse período. O presidente da empresa quis saber qual era a diferença entre conduzir um grande projeto de máquina e um grande projeto de programa, já que Brooks era o único ali que tinha conduzido os dois. Ele achou a pergunta difícil demais para responder na hora, foi para casa pensar, e o resultado foi *The Mythical Man-Month* [@brooks2020, p. 25].

Essa origem importa por dois motivos. O primeiro é o tamanho: a frase nasceu de um projeto enorme, de software de base, nos anos 1960. O segundo é o tipo de conhecimento. Na mesma entrevista, Brooks diz que o livro se apoiava em experiência, e não em pesquisa nova [@brooks2020, p. 26]. Uma observação de quem esteve lá vale muito como hipótese. Ela só vira lei depois de testada, e o teste demorou mais de dez anos.

## As três causas que Brooks deu, e uma quarta
Lucas Gren, da Universidade de Gotemburgo, resume as três explicações do livro: o tempo para a pessoa nova entender o trabalho, o custo de mais comunicação e o fato de que certas tarefas não se dividem [@gren2019, p. 2-3]. A folha de Joana, na primeira passada, tem as duas primeiras. A terceira ficou de fora, e ela aparece adiante.

Gren propõe uma quarta. Grupos passam por fases até trabalhar bem: primeiro as pessoas procuram segurança, depois discutem papéis e objetivos, depois combinam uma estrutura, e só então rendem de verdade. Quando alguém entra, o grupo recua nessas fases e precisa refazer parte dos combinados [@gren2019, p. 2-3].

A diferença prática é boa. As três causas originais dizem respeito à **tarefa**: um manual melhor e uma divisão melhor as reduzem. A quarta diz respeito às **pessoas entre si**, e nenhum manual a elimina. Um time que recebe três colegas em um mês refaz, sem perceber, a conversa sobre quem decide o quê. O texto de Gren é um argumento apoiado em teoria de grupos, com quatro páginas e sem dados próprios. Trate-o como hipótese bem formulada.

## O primeiro teste separou custo de atraso
Em 1987, Tarek Abdel-Hamid e Stuart Madnick, do MIT, observaram que a lei era citada em toda parte, para projetos de qualquer tamanho e tipo, sem nunca ter sido testada formalmente [@abdelhamid1987, p. 25-26]. Eles tinham construído um modelo de simulação a partir de 27 entrevistas com gerentes de cinco organizações e da literatura da época, e o usaram para perguntar o que acontece quando se põe gente em um projeto atrasado de porte médio.

A resposta separa as duas primeiras afirmações da nossa lista. Pôr mais gente **encareceu** sempre o projeto. Pôr mais gente **nem sempre** o fez terminar mais tarde. Para o prazo piorar, a queda de rendimento precisa ser tão grande e tão tardia que a contribuição somada da pessoa nova, do dia em que chega até o fim, seja negativa. No modelo, isso só ocorreu com contratação muito agressiva, mantida até os últimos momentos dos testes [@abdelhamid1987, p. 25-26].

Essa condição é a melhor frase curta que existe sobre o assunto, e a próxima parte da aula a transforma em prova. Márcio Barros, em tese de doutorado na COPPE, no Rio de Janeiro, formula a mesma ideia de outro jeito: a lei de Brooks vale localmente, no curto prazo, e não globalmente, porque depois do treinamento quem era novato passa a contribuir [@barros2001, p. 18].

::: debate Lei, tendência ou aviso?
**Brooks** escreveu uma frase de alerta, com base em experiência. **Abdel-Hamid e Madnick** encontraram custo sempre maior e atraso só em condições extremas. **Craig Caulfield e colegas**, na Austrália, montaram um modelo menor, com oito pessoas de experiência variada, e puseram mais quatro no oitavo mês. O fim adiantou pouco, e eles sugeriram reescrever a frase: mais gente pode não atrasar, mas a ajuda será marginal [@caulfield2004, p. 7-8].

Os três podem estar certos ao mesmo tempo. O primeiro fala de um projeto gigantesco. O segundo, de aplicações médias. O terceiro, de um time pequeno em que nem todo mundo precisa conversar com todo mundo. O que muda é quanto tempo sobra, quanto custa ensinar e como o trabalho está dividido. A frase curta apaga as três condições.
:::

## A economia tinha chegado antes, por outra porta
Dez anos antes do livro de Brooks, o economista Mancur Olson estudou grupos que tentam produzir um bem comum, como sindicatos e associações. Schweik, English e colegas chamam a atenção para o parentesco: Olson argumentou que grupos grandes pagam mais para se organizar, com comunicação, negociação e manutenção da estrutura, e que por isso têm mais dificuldade de agir pelo próprio interesse [@schweik2007, p. 6-7].

As duas ideias se encontram no custo de combinar e se separam na motivação. Para Olson, em um grupo grande, cada pessoa também tem menos motivo para contribuir, porque o resultado chega a ela de qualquer jeito. A folha de Joana não tem nada disso: supõe que todo mundo quer entregar e que a perda vem do tempo.

O psicólogo Ivan Steiner deu nome às duas perdas, e Abdel-Hamid e Madnick usaram a fórmula dele por dentro do modelo: produtividade real é a produtividade possível **menos** as perdas de processo, que são de comunicação e de motivação [@abdelhamid1987, p. 14]. Guarde a distinção. Se o seu time rende menos depois de crescer, o remédio para perda de comunicação é outro corte do trabalho. O remédio para perda de motivação é outra conversa, sobre sentido, reconhecimento e responsabilidade. Aplicar o primeiro ao segundo problema custa uma reorganização e não resolve.

## Vizinhos com que ela é confundida
| Ideia | O que afirma | O que falta para ser a lei de Brooks |
|---|---|---|
| Efeito Ringelmann | Em grupos maiores, cada pessoa contribui menos | Não fala de atraso nem de quem chega no meio |
| Deseconomia de escala | Dobrar o produto mais do que dobra o esforço | Fala do tamanho do produto, e não de quem entra |
| Parte que não se divide | Há um trecho que só uma pessoa faz por vez | Vale mesmo com gente que já sabe tudo |
| Rendimento marginal decrescente | Cada pessoa extra soma menos do que a anterior | Não exige que a soma diminua |

O **efeito Ringelmann** leva o nome de um engenheiro agrícola francês, cujo artigo original foi localizado e apresentado em inglês por David Kravitz e Barbara Martin em 1986 [@kravitz1986]. É pesquisa sobre grupos que executam a mesma tarefa física juntos. A semelhança com software é uma analogia, e não uma prova.

A **deseconomia de escala** aparece nos modelos de estimativa. No COCOMO II, da Universidade do Sul da Califórnia, o esforço cresce com o tamanho do produto elevado a um expoente, e o manual atribui o expoente maior que 1 a dois fatores: mais caminhos de comunicação entre pessoas e mais trabalho de integração [@cocomo2, p. 15]. A causa é parente da de Brooks, e a pergunta é outra. O assunto de estimar está em [aula:estimativa] e [aula:faixa].

# imagine
## O que a cozinha ensina e o que ela esconde
**Onde acerta.** A ajuda chega com três preços juntos: a pergunta sobre a peneira, a receita explicada no meio do serviço e o corredor apertado. São o aprendizado, o ensino e a coordenação. E a data manda: os mesmos três ajudantes salvariam o sábado se tivessem chegado na segunda-feira.

**Onde engana.** O corredor apertado é um limite **físico**. Na construção civil, ele é estudado com esse nome: gente demais no mesmo espaço, ferramenta faltando, supervisão diluída [@hanna2004, p. 11]. Em software, o corredor é feito de combinados, e combinados podem ser redesenhados. Dá para dividir o trabalho de modo que duas pessoas quase nunca precisem se falar. Não dá para dividir a cozinha no meio do jantar.

**O que esconde.** Na história, as cozinheiras param para explicar, e ninguém pergunta o que isso custa a elas. Ensinar no meio do atraso é um trabalho extra que raramente aparece na planilha e quase sempre cai nas mesmas mãos. A parte sobre o que dá errado volta a isso.

# preveja
## As pessoas sabem que há perda e, mesmo assim, a subestimam
Quem errou a previsão da aula está em boa companhia. Bradley Staats, Katherine Milkman e Craig Fox deram a esse erro um nome, **falácia da escala do time**: quanto maior o time, mais a pessoa subestima as horas de trabalho que o projeto vai consumir [@staats2012, p. 132].

No primeiro experimento, 267 estudantes de um MBA executivo montaram um boneco de 50 peças, em times sorteados de duas ou de quatro pessoas. Outras 178 pessoas, em outra universidade, previram quanto trabalho seria gasto e ganhavam bônus por acertar.

| | Trabalho real | Previsão média | Erro |
|---|---|---|---|
| Times de 2 | 36,33 pessoa-minutos | 22,93 | 13,40 |
| Times de 4 | 52,64 pessoa-minutos | 30,07 | 22,58 |

Os dados estão na tabela 1 do artigo [@staats2012, p. 135]. Quem previa sabia que o time de quatro gastaria mais no total. Só não sabia **quanto**: o erro cresceu junto com o time.

O segundo experimento repetiu o resultado com outro brinquedo e pediu a cada pessoa as duas previsões. O time de quatro gastou 54% mais trabalho que o de dois. Entre quem olhava de fora, 84% previram uma diferença menor que essa. Entre quem ia montar, 75% [@staats2012, p. 136-137]. Participar da tarefa não curou o erro.

## Por que erramos: o ganho fala mais alto
Os autores pediram que as pessoas explicassem a própria previsão. Ganhos de dividir o trabalho apareceram em 54,3% das respostas. Perdas de coordenação, em 37,6%. E quem mais falava de ganhos era quem mais errava [@staats2012, p. 137].

Faz sentido. A divisão do trabalho é visível: dá para apontar o pedaço de cada um. A coordenação só existe depois, em perguntas que ninguém fez ainda. Na reunião com Américo, os três nomes cabem no quadro. As 18 conversas novas, não.

O estudo tem ainda uma parte de campo. Em 1.118 projetos de uma empresa de software, times maiores apareceram ligados a esforço mais subestimado, mesmo com estimativas feitas por profissionais treinados, que recebiam retorno sobre os próprios erros [@staats2012, p. 138-139]. O efeito foi pequeno: um desvio-padrão a mais no tamanho do time, 3,5% a mais de otimismo. E o modelo explicou menos de 10% da variação entre projetos.

::: limite O detalhe que muda a leitura
Divida o trabalho real pelo número de pessoas. No primeiro experimento, o time de dois levou cerca de 18 minutos e o de quatro, cerca de 13. No segundo, 36 e 28. O time maior gastou **mais trabalho** e terminou **mais cedo**. A conta é nossa, sobre as médias publicadas, e no primeiro experimento 20 times foram interrompidos aos 30 minutos, o que torna a média imprecisa.

O experimento, portanto, sustenta a afirmação sobre custo e contraria a leitura apressada de que mais gente sempre demora mais. E há uma diferença de fundo: ali todo mundo começou junto, sabendo o mesmo. Ninguém chegou no meio.
:::

## O gráfico certo é lido do jeito errado
Mesmo com a linha do time maior desenhada na parede, muita gente erra a pergunta "quando ele alcança o outro?". O motivo foi estudado em um problema com cara de quebra-cabeça.

Matthew Cronin, Cleotilde Gonzalez e John Sterman mostraram a 173 estudantes de pós-graduação do MIT um gráfico com quantas pessoas entravam e saíam de uma loja a cada minuto. Quase todo mundo acertou quando mais gente entrou, 96%, e quando mais gente saiu, 95%. Quando a pergunta foi em que minuto havia **mais gente dentro da loja**, só 44% acertaram. Para o minuto com menos gente, 31% [@cronin2009, p. 10-11 da versão dos autores].

O erro mais comum foi apontar o momento em que a **diferença** entre entrada e saída era maior. A pessoa olhou para a velocidade e respondeu sobre o acumulado. Outros experimentos do artigo trocaram o gráfico por tabela e por texto, deram motivação e retorno, e a dificuldade continuou.

A folha de Joana é o mesmo problema. Na quinta semana, o time de oito passa a produzir **mais por semana**. É aí que Américo sorri e diz "viu?". Mas o acumulado só empata na semana 10,3. Entre a quinta semana e a décima existe um intervalo em que o painel mostra o time mais rápido e o projeto continua atrás. Se alguém for avaliar a contratação nesse período, vai comemorar cedo, ou desistir cedo se olhar só para o total. Combine antes **qual** das duas linhas será olhada, e em que data.

## Três previsões erradas que aparecem em reunião
**"Uma pessoa a mais, um quinto a mais de trabalho."** Vale para tijolos já assentados por quem conhece a obra. Aqui, a sexta pessoa leva o time de 4,5 para 5,1 por semana depois de aprender: 13% a mais, e não 20%.

**"Se três atrasam, nunca contrate."** É a mesma conta, lida do avesso. Com 120 por fazer, as três pessoas adiantaram três semanas.

**"Contrato alguém experiente e pulo o aprendizado."** Experiência em outro lugar encurta uma parte e deixa o resto. Em oito grupos de produto da Microsoft, pessoas contratadas com mais experiência levaram um pouco **mais** tempo que as recém-formadas para chegar ao ritmo mediano da casa em linhas e arquivos alterados: de 6% a 22% a mais na mediana [@rastogi2015, p. 8]. Uma explicação possível é que recebem tarefas mais difíceis. O estudo não testou isso.

# rodar
## A folha de Joana, escrita como modelo
A conta da primeira passada tem uma estrutura que serve para qualquer time. Ela usa três velocidades, todas em semanas-pessoa por semana.

::: definicao As três velocidades
$r_0$ é a velocidade **de hoje**, sem ninguém novo.

$r_1$ é a velocidade **do começo**, enquanto as pessoas novas aprendem e parte do time ensina.

$r_2$ é a velocidade **depois**, com todo mundo produzindo.

$L$ é a duração do começo, em semanas. $W$ é o trabalho que falta.
:::

Com $n$ pessoas, existem $\binom{n}{2} = n(n-1)/2$ pares. Se cada par consome uma fração $c$ da capacidade, se $m$ pessoas novas chegam a um time de $n_0$ e se cada uma ocupa uma fração $s$ do tempo de alguém, então:

$$ r_0 = n_0\left(1 - c\tbinom{n_0}{2}\right) \qquad r_1 = (n_0 - s\,m)\left(1 - c\tbinom{n}{2}\right) \qquad r_2 = n\left(1 - c\tbinom{n}{2}\right) $$

com $n = n_0 + m$. No caso da aula, $n_0 = 5$, $m = 3$, $c = 0{,}01$ e $s = 0{,}5$. Saem $r_0 = 4{,}5$, $r_1 = 2{,}52$ e $r_2 = 5{,}76$, os números da folha.

Agora dá para ver o movimento inteiro. Nas quatro primeiras semanas, o time deixa de fazer $(4{,}5 - 2{,}52) \times 4 = 7{,}92$ semanas-pessoa. É uma **dívida**. Da quinta semana em diante, ele ganha $5{,}76 - 4{,}5 = 1{,}26$ por semana em relação ao que faria. A dívida leva $7{,}92 / 1{,}26 \approx 6{,}3$ semanas para ser paga. Somadas às quatro do começo, dão 10,3.

```svg alt="Duas linhas de trabalho acumulado: a do time com três pessoas novas fica abaixo até a semana 10,3, quando cruza a do time de cinco" legenda="A barra amarela é o que o time deixou de fazer enquanto ensinava. Se o trabalho acaba antes do ponto verde, chamar gente atrasa. Se acaba depois, adianta."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><path d="M50 20V250H385" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M50.0 250.0L379.0 42.1" stroke="#6aaeff" stroke-width="3.5" fill="none"/><path d="M50.0 250.0L144.0 216.7L367.2 36.2" stroke="#f472b6" stroke-width="3.5" fill="none" stroke-dasharray="9 5"/><path d="M144.0 216.7V190.6" stroke="#facc15" stroke-width="4"/><circle cx="291.7" cy="97.2" r="7" fill="#34d399"/><path d="M291.7 105.2V250" stroke="#34d399" stroke-width="2" stroke-dasharray="4 4"/><text x="152.0" y="221.0" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">a dívida</text><text x="279.721" y="91.24300000000002" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">as duas se igualam</text><text x="144.0" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">4</text><text x="291.721" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">10,3</text><text x="50.0" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">0</text><text x="215" y="294" font-size="15" text-anchor="middle" fill="#a9b7c6">semanas depois da chegada</text><path d="M20 312h34" stroke="#6aaeff" stroke-width="4"/><text x="60" y="317" font-size="15" text-anchor="start" fill="#6aaeff">as 5 de hoje</text><path d="M210 312h34" stroke="#f472b6" stroke-width="4" stroke-dasharray="9 5"/><text x="250" y="317" font-size="15" text-anchor="start" fill="#f472b6">5 + 3 novas</text><text x="56" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">trabalho acumulado</text></svg>
```

O ponto verde do desenho é a resposta completa para "quando vale a pena?". Se o trabalho acaba antes de 10,3 semanas, a dívida não foi paga e a contratação atrasou o fim. Se acaba depois, adiantou. Em trabalho, o ponto fica em $4{,}5 \times 10{,}3 \approx 46$ semanas-pessoa. Isso explica o que a primeira passada achou por tentativa: com 40 não compensa, com 50 compensa.

## Mexa nos números antes de acreditar neles
O programa abaixo calcula o ponto de virada, em semanas e em trabalho restante. Troque os valores pelos do seu time. Quando a resposta é `None`, o time maior nunca passa o menor, por mais que se espere.

```python rodar
def pares(n):
    return n * (n - 1) // 2


def virada(time, novas, aprender, par=0.01, ensino=0.5):
    n = time + novas
    hoje = time * (1 - par * pares(time))
    cheio = 1 - par * pares(n)
    comeco = (time - ensino * novas) * cheio
    depois = n * cheio
    if depois <= hoje:
        return None
    semanas = aprender * (depois - comeco) / (depois - hoje)
    return round(semanas, 1), round(semanas * hoje, 1)


print("aula:", virada(5, 3, 4))
for semanas in (1, 2, 4, 12):
    print("aprender em", semanas, "->", virada(5, 3, semanas))
for par in (0, 0.005, 0.01, 0.015, 0.018):
    print("custo por par", par, "->", virada(5, 3, 4, par))
```

Duas leituras saem daí.

**O tempo de aprender multiplica tudo.** Dobrar o aprendizado dobra o ponto de virada. Neste modelo, ele fica sempre em 2,57 vezes o tempo de aprender. Se as pessoas levam 12 semanas para começar a render, são precisas quase 31 semanas de trabalho pela frente.

**O custo por par tem um precipício.** De zero a 1%, a virada vai de 6 para 10 semanas. Com 1,5%, salta para quase 27. Com 1,8%, some. Uma suposição que ninguém mediu, e que muda de 1% para 1,8% sem que ninguém perceba, separa "boa ideia" de "nunca". Quando uma decisão depende assim de um número chutado, o número precisa ser medido, ou a decisão precisa ser outra.

**Os dois números juntos dizem mais que cada um.** A tabela mostra quantas semanas a chegada das três pessoas acrescenta ao prazo (+) ou tira dele (−), conforme o que falta e o tempo de aprender.

| Falta | Aprender em 1 | Em 4 | Em 8 | Em 12 |
|---|---|---|---|---|
| 20 | −0,4 | +1,3 | +3,5 | +3,5 |
| 30 | −0,9 | +0,8 | +3,0 | +5,2 |
| 50 | −1,9 | −0,2 | +2,1 | +4,3 |
| 80 | −3,3 | −1,6 | +0,6 | +2,9 |
| 120 | −5,3 | −3,6 | −1,3 | +0,9 |

Leia por coluna antes de ler por linha. Quem aprende em uma semana ajuda sempre, em todos os tamanhos da tabela. Quem aprende em doze atrapalha até com 120 por fazer. O tempo de aprender separa os casos com mais força que o tamanho do trabalho, e é justamente o número que a diretoria não pergunta. Repare também na assimetria: perto do fim, o erro de chamar gente custa semanas inteiras; longe do fim, o acerto rende semanas inteiras. No meio, a decisão quase não mexe na data, e outros motivos podem decidir.

## O modelo da aula quebra em times grandes, e é bom saber onde
Leve a mesma fórmula adiante. Com 1% por par, a capacidade do time sobe até 8 ou 9 pessoas, fica igual entre elas e depois cai.

```svg alt="Barras de capacidade por tamanho de time, de 1 a 14 pessoas: sobem até 8 e 9 e depois descem" legenda="Trabalho por semana quando cada par gasta 1% da capacidade. A descida é consequência da fórmula, e não de uma medição."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M30 220H390" stroke="#94a3b8" stroke-width="2"/><rect x="34" y="192.0" width="19" height="28.0" rx="3" fill="#475569"/><text x="43.5" y="240" font-size="15" text-anchor="middle" fill="#e6edf3">1</text><rect x="59" y="164.6" width="19" height="55.4" rx="3" fill="#475569"/><rect x="84" y="138.5" width="19" height="81.5" rx="3" fill="#475569"/><rect x="109" y="114.7" width="19" height="105.3" rx="3" fill="#475569"/><rect x="134" y="94.0" width="19" height="126.0" rx="3" fill="#6aaeff"/><text x="143.5" y="240" font-size="15" text-anchor="middle" fill="#e6edf3">5</text><text x="143.5" y="88.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">4,5</text><rect x="159" y="77.2" width="19" height="142.8" rx="3" fill="#475569"/><rect x="184" y="65.2" width="19" height="154.8" rx="3" fill="#475569"/><rect x="209" y="58.7" width="19" height="161.3" rx="3" fill="#34d399"/><text x="218.5" y="240" font-size="15" text-anchor="middle" fill="#e6edf3">8</text><text x="218.5" y="52.72" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">5,76</text><rect x="234" y="58.7" width="19" height="161.3" rx="3" fill="#34d399"/><text x="243.5" y="240" font-size="15" text-anchor="middle" fill="#e6edf3">9</text><rect x="259" y="66.0" width="19" height="154.0" rx="3" fill="#475569"/><rect x="284" y="81.4" width="19" height="138.6" rx="3" fill="#475569"/><rect x="309" y="105.8" width="19" height="114.2" rx="3" fill="#475569"/><rect x="334" y="139.9" width="19" height="80.1" rx="3" fill="#475569"/><rect x="359" y="184.7" width="19" height="35.3" rx="3" fill="#475569"/><text x="368.5" y="240" font-size="15" text-anchor="middle" fill="#e6edf3">14</text><text x="210" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">pessoas no time</text><text x="34" y="30" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">topo: 8 ou 9 pessoas</text><text x="34" y="282" font-size="15" text-anchor="start" fill="#a9b7c6">Com 15, a fórmula dá número negativo.</text></svg>
```

Com 15 pessoas são 105 pares, e a fórmula cobra 105% da capacidade: o time produziria menos que nada. É absurdo, e o absurdo ensina o mesmo que a linha das 30 pessoas na planilha da primeira passada. Lá, a divisão supunha conversa zero. Aqui, a fórmula supõe que **todo mundo conversa com todo mundo**, para sempre, com o mesmo custo.

Times reais não fazem isso. Quando a conversa fica cara, as pessoas criam subgrupos, escrevem documentos, escolhem alguém para representar o grupo. O número de pares possíveis cresce com o quadrado do time, e o de pares que de fato precisam conversar depende de como o trabalho foi cortado. Eric Raymond usou esse argumento contra a lei, em defesa do software livre, e ele aparece resumido em Schweik e colegas: a conta supõe que todos falam com todos, enquanto nos projetos abertos o custo cheio só é pago dentro do pequeno grupo central [@schweik2007, p. 7].

Por isso, use a fórmula dos pares para times pequenos e para intuição. Não a use para dizer que um departamento de 60 pessoas é impossível.

## Simular ajuda a decidir? Um teste brasileiro
Uma dúvida honesta: esse tipo de conta melhora decisões ou só as enfeita? Márcio Barros testou algo próximo na COPPE. Dezoito pessoas conduziram, em um emulador, um mesmo projeto de software. Um grupo recebeu treinamento e ferramentas para simular cenários antes de decidir, e o outro decidiu pela própria experiência [@barros2001, p. 8 e 105].

Quem simulou terminou o projeto em menos tempo, em média. Sobre custo, o teste não permitiu conclusão. E um detalhe chama a atenção: experiência anterior em liderança parecia ter pouca relação com o resultado [@barros2001, p. 120-122].

O estudo é pequeno, e isso pesa. Depois de retirar valores extremos, a comparação de tempo ficou com 13 pessoas. Quem usou a ferramenta também recebeu treinamento, de modo que os dois efeitos estão misturados. E o projeto era um emulador construído pelo próprio autor. O resultado sustenta que a técnica é viável, como diz a tese. Não sustenta que uma planilha substitui conversa com quem conhece o trabalho.

## Faça com o seu time em uma hora
::: experimento Meça antes de discutir
1. Escreva o que falta, em semanas-pessoa, com uma faixa: o menor e o maior valor em que o time acredita.
2. Procure as duas últimas pessoas que entraram. Em que semana cada uma entregou a primeira coisa útil sozinha? E em que semana parou de precisar de ajuda diária?
3. Durante cinco dias, cada pessoa marca as horas gastas em combinar e em explicar. Não marque quem falou com quem: o objetivo é o total, e não vigiar alguém.
4. Ponha os três resultados no programa e calcule a virada para o menor e para o maior valor da faixa.
5. Se a decisão é a mesma nos dois extremos, decida. Se muda, o próximo passo é reduzir a faixa, e não discutir a contratação.

Com duas pessoas observadas, o passo 2 é um relato, e não uma estatística. Ele ainda é melhor do que "umas quatro semanas", dito de memória na reunião.
:::

# linhas
## A prova: o que decide é a contribuição somada até o fim
O desenho das duas linhas esconde um teorema. Ele vale para qualquer formato de aprendizado, e não só para o degrau da folha de Joana.

Chame de $A(t)$ o trabalho acumulado até a semana $t$ sem ninguém novo, e de $B(t)$ o acumulado com as pessoas novas. As duas funções começam em zero e crescem. A diferença $D(t) = B(t) - A(t)$ é a contribuição somada da mudança: tudo o que ela acrescentou, menos tudo o que ela custou, até $t$.

::: teorema A mudança atrasa se, e só se, a conta ainda está no vermelho
Seja $T_A$ a semana em que o trabalho $W$ termina sem ninguém novo, com $A$ e $B$ contínuas e estritamente crescentes. Então o time aumentado termina **depois** de $T_A$ se $D(T_A) < 0$, **antes** se $D(T_A) > 0$, e junto se $D(T_A) = 0$.
:::

::: demonstracao
Por definição, $A(T_A) = W$. Logo $B(T_A) = W + D(T_A)$.

Se $D(T_A) < 0$, então $B(T_A) < W$: na semana $T_A$ o time aumentado ainda não terminou. Como $B$ cresce, ele só chega a $W$ mais tarde.

Se $D(T_A) > 0$, então $B(T_A) > W$: ele já passou de $W$. Como $B$ é contínua, começa em zero e cresce, atingiu $W$ em algum momento anterior.

Se $D(T_A) = 0$, os dois atingem $W$ juntos.
:::

É a condição que Abdel-Hamid e Madnick descreveram em palavras: a contribuição líquida acumulada precisa ser negativa [@abdelhamid1987, p. 25-26]. A escrita em símbolos é desta aula. O ganho está no que o teorema **não** pede. Ele não supõe pares, nem 1%, nem degrau. Se você tem um jeito próprio de estimar $D$, use-o.

Para o degrau, a conta fecha em uma fórmula. Se $r_1 < r_0 < r_2$, a dívida é $(r_0 - r_1)L$ e o ganho semanal é $r_2 - r_0$. O cruzamento ocorre em:

$$ T^{*} = L + \frac{(r_0 - r_1)L}{r_2 - r_0} = L\,\frac{r_2 - r_1}{r_2 - r_0} \qquad\qquad W^{*} = r_0\,T^{*} $$

Com os números da aula, $T^{*} = 4 \times 3{,}24 / 1{,}26 \approx 10{,}29$ e $W^{*} \approx 46{,}3$. Se $r_2 \le r_0$, o denominador é zero ou negativo e o cruzamento não existe.

## "Quatro semanas" quer dizer duas coisas, e a resposta depende de qual
A folha de Joana diz que quem chega leva quatro semanas **para começar a produzir**. É um degrau: zero até a quarta semana, tudo a partir da quinta. Agora suponha outra leitura, igualmente natural: quatro semanas **até render por inteiro**, com a produção subindo aos poucos e o ensino diminuindo na mesma medida.

Nesse caso, a velocidade média do começo é a metade do caminho entre $r_1$ e $r_2$: $(2{,}52 + 5{,}76)/2 = 4{,}14$. A dívida cai de 7,92 para $(4{,}5 - 4{,}14) \times 4 = 1{,}44$. A virada vem em $4 + 1{,}44/1{,}26 \approx 5{,}1$ semanas, ou cerca de 23 semanas-pessoa.

Com 30 por fazer, o time de oito terminaria em 6,3 semanas, e o de cinco, em 6,7. A resposta da primeira passada se inverte por pouco, e em semanas inteiras os dois empatam em 7.

Isso não torna a folha errada, porque ela declarou a suposição que usou. Mostra que a pergunta "em quanto tempo a pessoa rende?" está mal feita. Pergunte duas coisas: **quando ela entrega a primeira coisa útil?** e **quando ela deixa de precisar de ajuda diária?** A primeira data diz quando a curva sai do zero. A segunda diz quando a dívida para de crescer.

## O que se mediu sobre o tempo de aprender
O modelo multiplica o tempo de aprender por 2,57. Vale a pena saber quanto ele costuma ser.

Minghui Zhou e Audris Mockus estudaram o histórico de projetos industriais. O número de tarefas concluídas por mês subiu com o tempo de casa e se estabilizou depois de cerca de 6 a 7 meses em três projetos pequenos e médios, e de 12 meses em um grande. As gerentes e os gerentes entrevistados deram respostas parecidas, de 2 a 6 meses nos menores e cerca de 12 no grande [@zhou2010, p. 2 e 5].

Os mesmos gerentes disseram outra coisa curiosa: não entregariam tarefas críticas a quem estava ali havia menos de alguns anos [@zhou2010, p. 5]. Quando a pesquisa ajustou a produção pela dificuldade da tarefa, a curva continuou subindo durante os três anos observados [@zhou2010, p. 1]. "Rende" é, portanto, pelo menos duas marcas: fazer a quantidade esperada e poder receber o que é difícil. Em um projeto atrasado, o que sobra para o fim costuma ser o difícil.

O número pode mudar. Um gerente do estudo contou que o prazo caiu de 6 a 8 meses para cerca de 3 depois que passou a haver gente experiente suficiente para orientar quem chegava [@zhou2010, p. 9]. É um depoimento, e aponta para a alavanca mais barata da fórmula.

Na Microsoft, Ayushi Rastogi e colegas analisaram oito grupos de produto. Documentação ruim aumentava muito o tempo até a primeira contribuição em cinco dos sete grupos que responderam, e conseguir acessos e permissões também o aumentava. Ter uma pessoa como mentora e já conhecer as ferramentas apareciam como ajuda na maioria [@rastogi2015, p. 6-9]. Os autores publicaram os tempos como porcentagem do máximo, e não em semanas, de modo que o estudo serve para comparar causas, e não para copiar um prazo.

Igor Steinmacher, em tese defendida na USP, organizou 58 barreiras enfrentadas por quem tenta contribuir pela primeira vez para software livre. Elas cabem em seis grupos: diferenças culturais, características de quem chega, recepção, orientação, obstáculos técnicos e documentação [@steinmacher2015]. Só uma parte é técnica. A tese avisa que voluntárias e voluntários desistem com facilidade maior que pessoas contratadas, e que por isso o resultado não se transfere direto para empresas.

::: limite Seis meses não cabem na fórmula sem cuidado
Se você puser $L = 26$ semanas na fórmula do degrau, a virada vai para 67 semanas. É um exagero: ninguém passa seis meses produzindo zero. Os seis meses de Zhou e Mockus são o tempo até a curva **parar de subir**. Use a versão gradual, ou estime as duas datas da seção anterior.
:::

## Pares, times e o corte do trabalho
Volte ao fator $1 - c\binom{n}{2}$. Há duas maneiras de melhorá-lo: conversar melhor, o que reduz $c$, ou precisar de menos conversas, o que reduz o número de pares.

Divida as oito pessoas em dois times de quatro, com um único par fazendo a ligação. Os pares caem de 28 para $6 + 6 + 1 = 13$. Refaça a conta com o mesmo 1% e o mesmo ensino:

$$ r_1 = 3{,}5 \times 0{,}87 = 3{,}045 \qquad r_2 = 8 \times 0{,}87 = 6{,}96 \qquad T^{*} = 4 \times \frac{3{,}915}{2{,}46} \approx 6{,}4 $$

O ponto de virada cai de 46 para cerca de 29 semanas-pessoa. Ninguém aprendeu mais rápido e ninguém trabalhou mais. O corte do trabalho fez a diferença.

Há uma condição escondida: o trabalho precisa **aceitar** o corte. Se as duas metades mexem nas mesmas partes do sistema, os pares que saíram do organograma continuam existindo, agora sem horário para conversar. A relação entre o desenho do time e o desenho do sistema é o assunto de [aula:conway], e os formatos de time estão em [aula:topologies].

Os dados disponíveis apontam na mesma direção. Christoph Gote e colegas examinaram 201 projetos abertos, de 2 a 1.711 pessoas. A produção por pessoa caía quando a fração de alterações feitas em código **alheio** aumentava [@gote2022, p. 14]. O tamanho do time, sozinho, explicava menos de 15% da variação. Com duas medidas de como as pessoas colaboravam, o modelo passou a explicar perto da metade. Quem só pergunta "quantos somos?" está olhando para a parte menor da história.

## Todos de uma vez ou um por mês?
Se o ensino é o que mais dói no começo, parece melhor receber as pessoas em fila. O modelo dá uma resposta menos óbvia. Compare as três chegando juntas com uma chegando a cada quatro semanas, todas com o mesmo aprendizado em degrau.

| | Velocidade mais baixa | Fim com 30 por fazer | Fim com 120 por fazer |
|---|---|---|---|
| Ninguém novo | 4,50 | 6,7 semanas | 26,7 semanas |
| Três juntas | 2,52 | 7,5 semanas | 23,1 semanas |
| Uma a cada 4 semanas | 3,83 | 7,4 semanas | 23,9 semanas |

A fila quase não muda a data de quem está perto do fim e atrasa um pouco quem está longe, porque a terceira pessoa começa a aprender dois meses depois. O que ela compra é o vale mais raso. O time cai 15% no começo, em vez de 44%.

Isso vale dinheiro quando há algo que não pode parar: o suporte a quem usa, uma correção de segurança, uma obrigação com data. E combina com o achado sobre qualidade que aparece na parte sobre falhas, em que crescer cada vez mais rápido vinha antes de períodos piores. O modelo não tem qualidade dentro dele, então não pode dizer quanto. Se as três pessoas puderem aprender **juntas**, com uma só explicação para o grupo, o custo do ensino cai, e a chegada conjunta ganha de novo.

## O trecho que não se divide põe um piso
Falta a terceira causa de Brooks. Suponha que, das 30 semanas-pessoa, 6 sejam uma sequência: uma migração que só começa depois do teste, que só começa depois da correção, e cada etapa cabe a uma pessoa por vez. Nenhum time termina em menos de 6 semanas.

::: teorema Dois pisos para o prazo
Se o trabalho total é $W$, a velocidade máxima do time é $r$ e a maior sequência de etapas dependentes dura $S$, então o prazo $T$ satisfaz $T \ge \max(S,\; W/r)$.
:::

::: demonstracao
As etapas da sequência não se sobrepõem, porque cada uma espera a anterior. A soma das durações é $S$, logo $T \ge S$. Em $T$ semanas o time produz no máximo $rT$, e precisa produzir $W$, logo $T \ge W/r$. Como as duas desigualdades valem, vale o máximo.
:::

A consequência é direta. Se $S$ é o maior dos dois, aumentar $r$ não muda o prazo. Contratar para um projeto preso em uma sequência compra capacidade que vai esperar na fila. Por isso, antes da conta desta aula, vem a pergunta de [aula:critico]: o que segura a data é falta de braços ou uma ordem obrigatória? Quem espera por quem está em [aula:dependencia].

O COCOMO II trata do limite por outro caminho. A tabela de compressão de prazo do manual começa em 75% do prazo nominal, classificado como muito baixo, e não oferece valor abaixo disso [@cocomo2, p. 38]. O manual não diz que é impossível. Diz que o modelo não foi calibrado para prometer.

## O custo sobe mesmo quando o prazo melhora
A primeira passada comparou semanas. Compare agora pessoas pagas por semana, com prazos arredondados para cima.

| Falta | Com 5 | Com 8 | Prazo | Custo |
|---|---|---|---|---|
| 30 | 7 semanas, 35 pagas | 8 semanas, 64 pagas | 1 a mais | 83% a mais |
| 50 | 12 semanas, 60 pagas | 11 semanas, 88 pagas | 1 a menos | 47% a mais |
| 120 | 27 semanas, 135 pagas | 24 semanas, 192 pagas | 3 a menos | 42% a mais |

Na última linha, a contratação "deu certo": três semanas ganhas. Cada uma custou 19 semanas-pessoa. Pode ser um ótimo negócio, se três semanas de atraso custarem mais que isso, e um péssimo, se ninguém estiver esperando. O modelo diz quanto custa. Quem diz quanto vale é a conta de [aula:atrasocusto].

É o resultado de Abdel-Hamid e Madnick em miniatura: mais caro nos três casos, mais tarde em um só. Se depois deste projeto as três pessoas seguem no time, parte do custo é investimento, porque o aprendizado não some. Se saem no dia da entrega, tudo é custo deste projeto.

## Cortar trabalho e somar gente, na mesma moeda
Joana ofereceu tirar itens da entrega. Quanto precisa sair? O modelo responde, e a resposta costuma surpreender quem só tinha pensado em pessoas.

Suponha que a data seja fixa, daqui a 6 semanas. O time de cinco entrega nesse prazo $4{,}5 \times 6 = 27$ semanas-pessoa. Faltam 30, então é preciso cortar 3, ou **10%** do que resta.

Com as três pessoas novas, o time entrega $2{,}52 \times 4 + 5{,}76 \times 2 = 21{,}6$. Seria preciso cortar 8,4, ou **28%**. Aceitar a ajuda, com essa data, quase triplica o que precisa sair da entrega.

A comparação muda o tom da reunião. "Não aceito gente" soa como teimosia. "Com gente, tiramos 28% da entrega; sem gente, 10%" é uma escolha entre duas perdas, que a diretoria sabe fazer. E deixa claro que a data fixa, e não a falta de pessoas, é o que obriga o corte. Que itens saem é uma decisão de quem conhece o valor de cada um, e não uma conta de horas: dez por cento do trabalho pode ser metade do que interessa a quem usa.

## Sair também tem curva
A conta da chegada tem um espelho. Quando alguém sai, o time perde a produção dessa pessoa de uma vez e perde também quem respondia às perguntas dela. O número de pares cai, o que devolve um pouco de capacidade.

No modelo da aula, passar de cinco para quatro pessoas leva a velocidade de 4,5 para $4 \times 0{,}94 = 3{,}76$, uma queda de 16%. A fórmula só enxerga braços e pares. Ela não vê que, se quem saiu era a única pessoa que entendia o fechamento do mês, o trabalho que falta **cresceu**, porque alguém terá de redescobrir aquilo.

Isso liga dois problemas que costumam ser tratados em separado. Abdel-Hamid e Madnick registram que prazos apertados por muito tempo aumentam a saída de pessoas, e que a troca de gente reduz o rendimento do projeto [@abdelhamid1987, p. 6-7]. O ciclo se fecha: o atraso gera pressão, a pressão faz alguém sair, a vaga é preenchida, e quem ficou para de produzir para ensinar. Visto assim, a melhor contratação para um projeto atrasado pode ser a que não precisou acontecer, porque ninguém foi embora. A capacidade que se perde com ausências e imprevistos comuns é o assunto de [aula:capreal].

## O número que mais erra é o do trabalho que falta
Toda a conta depende de $W$. E um projeto atrasado é justamente aquele em que $W$ já foi estimado errado uma vez.

Abdel-Hamid e Madnick descrevem o mecanismo. No começo, o progresso é medido pelo que se gastou, e o relatório vira um eco do plano. Perto do fim, a diferença entre gasto e feito aparece de uma vez, e o projeto fica parado em "90% pronto" [@abdelhamid1987, p. 21-22]. No caso real que eles usaram, um sistema da Nasa para controlar um satélite, a estimativa era de 1.100 pessoas-dia e 320 dias. Foram gastas 2.220 pessoas-dia, o dobro, em 380 dias [@abdelhamid1987, p. 28].

Volte ao caso da aula com essa lente. Joana diz que faltam 30. Suponha que o time já tenha errado antes e que, com probabilidade $p$, faltem na verdade 60.

- Se faltam 30, chamar as três pessoas custa uma semana.
- Se faltam 60, chamar as três pessoas economiza uma: 13 semanas em vez de 14.

Olhando só para as semanas, chamar compensa quando $p > 0{,}5$. Há uma ironia aqui. Quanto mais o time tem o hábito de subestimar, mais a contratação faz sentido, e mais convencida a folha diz o contrário. **Antes de discutir quem entra, refaça a estimativa do que falta**, de preferência a partir do que foi entregue nas últimas semanas, como em [aula:previsao].

::: exemplo O valor de esperar uma semana
Américo aceita aguardar cinco dias. Nesse tempo, o time fecha dois itens pequenos e descobre que cada um levou o dobro do previsto. A probabilidade de "faltam 60" sobe. Outra possibilidade: os itens fecham no tempo esperado, e ela desce. Nos dois casos, uma semana de espera comprou informação que muda a decisão. O preço também é real: se a resposta for contratar, as três pessoas começam a aprender uma semana depois.
:::

# quebre
## Um site do governo que chamou gente duas vezes
O caso mais bem documentado que encontramos tem duas ondas de contratação no mesmo projeto atrasado, com resultados opostos. É o HealthCare.gov, o site federal em que moradoras e moradores de parte dos Estados Unidos compram plano de saúde. A inspetoria do departamento de saúde do país entrevistou 86 pessoas, examinou milhares de documentos e publicou a cronologia [@oig2016].

**Primeira onda, agosto de 2013.** Faltavam menos de dois meses para o lançamento. A agência responsável tinha 51 pessoas da sua área técnica no projeto e deslocou mais 60 de outros trabalhos: 117% a mais. Parte de quem viveu aquilo contou à inspetoria que parecia tarde demais para envolver outras pessoas, dado o tanto que havia para aprender, e que dava vergonha acrescentar gente a uma bagunça [@oig2016, p. 25]. O site abriu em 1º de outubro e falhou no mesmo dia. A agência e as empresas contratadas continuaram pondo gente, antes e depois da abertura, sem que existisse uma pessoa ou um sistema que coordenasse o conjunto. Equipes em lugares diferentes operavam centros de comando separados, cada uma enxergando só a sua parte [@oig2016, p. 34].

**Segunda onda, outubro e novembro.** Três semanas depois da abertura, o governo anunciou uma nova liderança. Um grupo de especialistas de fora se juntou ao trabalho, a maior parte das pessoas adicionais chegou em cerca de três semanas e uma das empresas passou a integrar o conjunto. As tarefas eram distribuídas por habilidade e disponibilidade, sem olhar o crachá [@oig2016, p. 34-36 e 45]. Em dois meses, o site suportava uso intenso.

```svg alt="Dois quadros: em agosto, 60 pessoas somadas a 51 sem coordenação e o site cai; em outubro, nova onda com uma liderança e o site se recupera" legenda="As duas ondas trouxeram gente a um projeto atrasado. Compare a segunda linha de cada quadro: é ali que elas mais se separam. Fonte: inspetoria do departamento de saúde dos EUA."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="12" y="20" width="376" height="138" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="26" y="46" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Agosto de 2013: 51 + 60 pessoas</text><circle cx="34" cy="70" r="6" fill="#fb8b8b"/><text x="50" y="75" font-size="15" text-anchor="start" fill="#e6edf3">menos de 2 meses até o lançamento</text><circle cx="34" cy="100" r="6" fill="#fb8b8b"/><text x="50" y="105" font-size="15" text-anchor="start" fill="#e6edf3">ninguém coordena o conjunto</text><circle cx="34" cy="130" r="6" fill="#fb8b8b"/><text x="50" y="135" font-size="15" text-anchor="start" fill="#e6edf3">site cai no dia 1º de outubro</text><rect x="12" y="176" width="376" height="138" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="26" y="202" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Outubro de 2013: segunda onda</text><circle cx="34" cy="226" r="6" fill="#34d399"/><text x="50" y="231" font-size="15" text-anchor="start" fill="#e6edf3">especialistas chegam em 3 semanas</text><circle cx="34" cy="256" r="6" fill="#34d399"/><text x="50" y="261" font-size="15" text-anchor="start" fill="#e6edf3">uma liderança, um centro de comando</text><circle cx="34" cy="286" r="6" fill="#34d399"/><text x="50" y="291" font-size="15" text-anchor="start" fill="#e6edf3">site estável em cerca de 2 meses</text></svg>
```

Uma frase de alguém da agência abre o capítulo da recuperação: não faltava um reforço de tecnologia, faltava um reforço de organização [@oig2016, p. 32].

O que o caso permite dizer? A segunda onda desmente a versão absoluta da lei: gente nova, em um projeto muito atrasado, ajudou. E mostra as condições em que ajudou. As pessoas que chegaram tinham experiência no tipo exato de problema. Houve uma decisão cedo de corrigir o código existente, em vez de recomeçar [@oig2016, p. 36]. E havia autoridade clara para decidir a ordem do trabalho. Meses depois, para a etapa seguinte, a agência cortou cerca de metade das funções pedidas [@oig2016, p. 46].

::: limite O que o caso não prova
As duas ondas diferem em quase tudo: urgência, dinheiro, atenção da presidência, qualidade das pessoas, tipo de trabalho. Construir funções novas e consertar gargalos medidos são tarefas distintas. A segunda onda também encontrou um sistema que já rodava e mostrava onde doía. E a inspetoria escreveu depois do desfecho, quando é tentador achar que o que deu certo foi causa. O relatório atribui o fracasso inicial sobretudo à falta de liderança clara. Ele não testou a lei de Brooks, e a ligação com ela é leitura desta aula.
:::

## Os mesmos projetos, duas conclusões opostas
A afirmação sobre rendimento foi testada muitas vezes em software livre, onde o histórico é público. Os resultados brigaram.

Didier Sornette, Thomas Maillart e Giuseppe Ghezzi analisaram projetos abertos e concluíram que o grupo produz mais que a soma das partes: dobrar o grupo multiplicaria a produção por cerca de 2,5 [@sornette2014]. Ingo Scholtes, Pavlin Mavrodiev e Frank Schweitzer, com outros 58 projetos, encontraram o contrário: quanto maior o time, menor a produção por pessoa [@scholtes2016]. Eram dois grupos ligados à mesma universidade, em Zurique, com dados do mesmo tipo.

Sornette e Maillart responderam que Scholtes tinha escolhido só projetos grandes, com mais de 50 pessoas, onde o efeito positivo já teria sumido, e que usar médias engana quando poucas pessoas fazem quase tudo [@maillart2019, p. 10-12]. A explicação parecia encerrar o assunto: amostras diferentes, respostas diferentes.

Christian Gut e Alfredo Goldman, da Universidade de São Paulo, foram verificar. Refizeram os dois métodos e os aplicaram **cruzados**, cada um sobre os projetos do outro grupo.

```svg alt="Duas barras: com um método, 58 de 58 projetos perdem produtividade ao crescer; com o outro, 55 de 58 ganham" legenda="Nenhum projeto mudou entre uma barra e outra. Mudou o modo de medir. Fonte: Gut e Goldman, 2024, tabela 2."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Os mesmos 58 projetos, dois métodos</text><text x="20" y="64" font-size="15" text-anchor="start" fill="#a9b7c6">método do grupo de Scholtes</text><rect x="20" y="76" width="350.0" height="36" fill="#f472b6"/><text x="20" y="178" font-size="15" text-anchor="start" fill="#a9b7c6">método do grupo de Sornette</text><rect x="20" y="190" width="18.1" height="36" fill="#f472b6"/><rect x="41.1" y="190" width="331.9" height="36" fill="#6aaeff"/><text x="195" y="100" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">58 projetos</text><text x="210" y="214" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">55 projetos</text><rect x="20" y="256" width="16" height="16" fill="#f472b6"/><text x="42" y="269" font-size="15" text-anchor="start" fill="#e6edf3">rende menos</text><rect x="215" y="256" width="16" height="16" fill="#6aaeff"/><text x="237" y="269" font-size="15" text-anchor="start" fill="#e6edf3">rende mais</text></svg>
```

Nos 58 projetos de Scholtes, o método dele encontrou perda em todos. O método de Sornette, nos mesmos 58, encontrou ganho em 55 [@gut2024, p. 7]. A escolha dos projetos explicava só uma parte pequena da briga. O resto estava no instrumento.

De um lado, o método que via ganho descartava os períodos em que o resultado não era estatisticamente significativo. Isso apaga justamente as inclinações perto de zero e empurra a média para cima. Do outro, o método que via perda incluía os primeiros dias do projeto, quando uma pessoa sozinha publica de uma vez código escrito antes. Parece produtividade enorme de um time minúsculo, e tudo o que vem depois parece queda [@gut2024, p. 7-8].

Um segundo trabalho do grupo de Scholtes, com 201 projetos escolhidos para cobrir todos os tamanhos, manteve a conclusão negativa: dobrar o time vinha junto de 22% a 30% menos produção por pessoa [@gote2022, p. 14]. Repare no que isso diz sobre o **teto**. Duas vezes mais gente, com 22% a 30% menos cada, produz de 1,4 a 1,56 vez o total. O time grande produz mais. Quem cita esse estudo para dizer que time maior entrega menos está citando outra coisa.

## O paradoxo que transforma perda em ganho
O estudo de Gote traz uma armadilha estatística que vale para qualquer painel de gestão. Nos dados, quem colabora com mais pessoas produz mais. E times maiores têm, em média, mais colaboração. Se a análise junta tudo sem separar, o time maior parece mais produtivo, embora **dentro de cada nível de colaboração** o tamanho reduza a produção [@gote2022, p. 15]. É um caso do **paradoxo de Simpson**: a tendência do conjunto aponta para um lado, e a de cada grupo, para o outro.

::: exemplo Com números inventados
Vinte times. Cada célula traz a produção por pessoa.

| Colaboração | Time pequeno | Time grande |
|---|---|---|
| Baixa | 10 (nove times) | 8 (um time) |
| Alta | 20 (um time) | 16 (nove times) |

Em cada linha, o time grande perde 20%. Agora ignore a coluna da colaboração e tire a média: os pequenos ficam com $(9 \times 10 + 20)/10 = 11$, e os grandes, com $(8 + 9 \times 16)/10 = 15{,}2$. O time grande "ganha" de 38%. As duas contas estão certas. Só uma responde à pergunta "o que acontece se este time crescer?".
:::

Schweik, English e colegas dão outro exemplo de número que engana. Em mais de 46 mil projetos do SourceForge, cada desenvolvedora ou desenvolvedor a mais vinha junto de uma chance relativa 1,24 vez maior de o projeto dar certo, e o texto conclui que a lei de Brooks foi rejeitada naquele contexto [@schweik2007, p. 18-19]. A própria conclusão reconhece o problema do ovo e da galinha: mais gente faz o projeto dar certo, ou projeto que dá certo atrai mais gente? O retrato é de um único momento e não separa as duas coisas [@schweik2007, p. 20]. E nenhum daqueles projetos tinha prazo. Falta a palavra "atrasado".

## Quando a pressa vira defeito
O modelo da aula mede quantidade. Quem chega com pressa pode produzir e estragar ao mesmo tempo.

Andrew Meneely, Pete Rotella e Laurie Williams acompanharam por cinco anos um produto de rede da Cisco. Segundo o resumo do artigo, crescimento constante do time vinha seguido de períodos de **melhor** qualidade. Crescimento **acelerado**, mais rápido do que nos meses anteriores, vinha seguido de períodos de qualidade pior [@meneely2011]. É correlação em um único produto, e a resenha em que lemos o resumo lembra que o produto amadureceu no período, o que melhoraria a qualidade de qualquer jeito.

A distinção é preciosa para o planejamento. O problema pode não ser crescer, e sim crescer mais rápido do que o time consegue receber. No nosso modelo, receber três pessoas de uma vez ocupa 1,5 pessoa de um time de cinco. Receber uma ocupa meia.

## A obra tem a mesma lei e um motivo para aumentá-la
A construção civil estuda o assunto com outro nome, **excesso de gente na obra**, e por outra razão: dinheiro. Quando a dona da obra exige prazo menor, a empreiteira põe mais gente, perde rendimento e quer ser paga pela perda.

Awad Hanna, da Universidade de Wisconsin, mediu isso em empresas de dutos e chapas metálicas. Considera que houve excesso quando o pico de trabalhadoras e trabalhadores passa de 1,6 vez a média do projeto. No exemplo do relatório, o pico foi 15 e a média, 6,7. A equação estimou perda de 14,65% nas horas do período apertado: 1.713 horas [@hanna2004, p. 11-13]. Entre as causas aparecem velhas conhecidas: espaço congestionado, supervisão diluída e o tempo de quem chega para se familiarizar, até a segunda ou terceira semana.

Leia o rodapé. O estudo foi publicado por uma fundação ligada às próprias empreiteiras, e um dos seus usos declarados é ajudá-las a recuperar prejuízos. Isso não o torna falso. Torna obrigatório perguntar quem ganha se o número for alto. Vale o mesmo quando um fornecedor de software cita Brooks para explicar um atraso que tem outra causa.

## Conhecer-se importa mais que os anos de casa
Se a quarta causa de Gren existe, times que já trabalharam juntos deveriam sofrer menos. Há evidência nessa direção.

Robert Huckman, Bradley Staats e David Upton estudaram uma empresa indiana de serviços de software. Times cujas pessoas já tinham trabalhado juntas mais vezes tiveram desempenho melhor. Anos de empresa não mostraram relação consistente com o resultado [@huckman2009]. Fora do software, Emmanouil Avgerinos e Bilal Gokpinar analisaram 6.206 cirurgias cardíacas de um hospital europeu. Além da familiaridade média, pesava a distribuição: times com pares muito desiguais eram menos produtivos, e um único par que mal se conhecia podia atrapalhar o time inteiro [@avgerinos2017].

Isso sugere uma emenda à folha de Joana. A pergunta "alguém já conhece o sistema?" tem uma irmã: "alguém já trabalhou **com vocês**?". Uma pessoa emprestada pelo time do lado, que conhece metade do grupo, pode ter um começo mais curto que alguém brilhante e desconhecido. Os dois estudos são observacionais, de um setor cada, e lemos só os resumos.

## Quem paga a conta do ensino
Olga, na primeira passada, fez a pergunta que a diretoria não tinha feito: "quem vai ensinar os três? Eu, de novo?". Existe pesquisa sobre o "de novo".

Linda Babcock e colegas estudaram tarefas que todo mundo quer que sejam feitas, e que cada um prefere que outra pessoa faça, porque não contam para a promoção. Em experimentos de laboratório com grupos mistos, mulheres se ofereceram 50% mais que homens. Também foram mais solicitadas e aceitaram mais. Quando os grupos eram só de homens ou só de mulheres, a diferença sumiu [@babcock2017, p. 717]. A interpretação das autoras é que pesa a **expectativa** de que elas aceitarão, e não um gosto por esse trabalho.

O estudo não trata de ensinar colegas em times de software, e aplicar o resultado a isso é inferência desta aula. Ela é forte o bastante para uma verificação barata: liste quem recebeu as últimas cinco pessoas que entraram. Se dois nomes se repetem, há uma decisão a tomar. Ou o ensino entra no plano, com horas e reconhecimento, ou gira entre mais gente. Quem ensina três pessoas em um mês aparece no painel como alguém que produziu pouco.

Do outro lado está quem chega. No Brasil, o contrato de experiência tem no máximo 90 dias, pelo parágrafo único do artigo 445 da Consolidação das Leis do Trabalho [@clt445]. Os projetos industriais de Zhou e Mockus levaram de 6 a 12 meses até a curva de produção se estabilizar. Avaliar alguém aos 90 dias pelo volume entregue mede sobretudo a velocidade do aprendizado e a qualidade da recepção. Em um projeto atrasado, em que ninguém teve tempo de receber, mede o atraso. Avalie o que faz sentido naquela altura: se a pessoa pergunta bem, se corrige o que apontam, se a segunda tarefa saiu melhor que a primeira. Dúvida sobre contrato é para a área jurídica ou para uma advogada.

## Por que a diretoria oferece gente
Sobra uma pergunta que a conta não responde: se o risco é conhecido há meio século, por que a oferta continua chegando?

Uma parte é a falácia da seção sobre previsões. Outra é o que a oferta **comunica**. Contratar é visível, tem data e mostra que alguém agiu. Cortar itens também é agir, e parece desistir. Quem oferece três pessoas pode apresentar isso na reunião de quinta-feira. Quem propõe tirar dois relatórios precisa explicar a perda a quem os pediu. Esta explicação é da aula, e não de um estudo.

Há também o calendário do dinheiro. Américo disse que a verba vence no fim do mês. Quando o orçamento se perde se não for gasto, contratar na hora errada é uma resposta racional a uma regra ruim. O conserto, nesse caso, não está no time. Está em negociar que a verba acompanhe o trabalho seguinte.

Por isso a resposta "não, por causa da lei de Brooks" costuma falhar. Ela derruba a única ajuda que a pessoa sabia oferecer e não põe nada no lugar. Leve sempre a troca: "com essa verba, o que nos ajuda **nesta** data é outra coisa". Como conduzir essa conversa é o assunto de [aula:renegociar].

## A primeira semana de Yuri em um projeto que já estava atrasado
As contas desta aula olham o time de cima. Olhe agora de baixo, pela agenda de quem chega. A empresa administra pedágios e é fictícia. Faltam nove semanas para trocar o sistema das cancelas. Eram seis pessoas; Mirian, a diretora, conseguiu mais quatro. Yuri é uma delas.

| Dia | O que Yuri anotou |
|---|---|
| Segunda | Onze perguntas. Socorro respondeu nove, com pressa e gentileza. |
| Terça | Sete perguntas. Leandro, o coordenador, passou e disse: "gente, a Socorro precisa produzir". |
| Quarta | Quatro. Descobri que o manual está velho. Não disse a ninguém. |
| Quinta | Duas. Quebrei o ambiente de teste e arrumei sozinho. Levou o dia. |
| Sexta | Nenhuma. Leandro me elogiou: "já está voando sozinho". |

Leandro lê a queda como aprendizado. Yuri aprendeu mesmo alguma coisa: **perguntar tem preço ali**. O manual continua velho, e na semana seguinte outra pessoa quebrará o mesmo ambiente.

### Quatro pessoas de boa vontade
Mirian lutou no conselho por aquelas vagas e quer que elas ajudem. Leandro prometeu o prazo e protege Socorro da única forma que conhece. Socorro ensina os quatro, cinco horas por semana cada um. São 20 das 36 horas dela, mais da metade, e o cartão com o nome dela não anda. Yuri largou um emprego estável, está em experiência e não quer ser a prova de que contratar foi um erro.

Ninguém contou a Yuri que o projeto estava atrasado antes dele. Ele soube no corredor: "vocês são o reforço que atrasa". A frase é uma piada com a lei desta aula. Quem a ouve na primeira semana não ri.

John Kammeyer-Mueller e colegas seguiram 264 pessoas recém-chegadas por 14 medições nos primeiros 90 dias. O apoio de colegas e chefias **cai** ao longo desse período. E o apoio, ou o desgaste, do começo se relacionou mais com os resultados posteriores do que as mudanças que vieram depois. Quando era a chefia quem desgastava, a saída da empresa ficava mais provável [@kammeyermueller2013]. Lemos o resumo. É associação, e a pesquisa não tratou de projetos atrasados. A direção já pede um cuidado: a primeira semana não se recupera na décima.

### O que fazer na segunda segunda-feira
Leandro chama Socorro, e os dois põem três saídas no papel.

**Dividir o ensino entre os seis.** Ninguém se afoga, e todos param um pouco. Com dez pessoas, porém, são 45 pares, contra 15 antes, e quatro iniciantes ouvirão seis versões do mesmo sistema.

**Deixar tudo com Socorro, e tirar dela as entregas.** Ela ensina bem. O projeto perde a pessoa que mais conhece a parte crítica.

**Receber em duas levas.** Dois ficam, com um par fixo cada, e Socorro é só uma das duas referências. Os outros dois vão para uma parte sem data, a dos relatórios das praças, com o time que já cuida dela. Dois itens saem da entrega para pagar as horas de ensino. A folha que mostra essas horas é a de [aula:capreal].

Ficou a terceira. Leandro acrescentou uma regra que nasceu da tabela de Yuri: quem chega conserta o manual, e cada pergunta repetida vira uma linha nele. Pergunta deixou de ser incômodo e virou entrega.

E ele pediu desculpas pela terça: "eu disse aquilo para proteger a Socorro, e protegi mal. O atraso é anterior a vocês".

**O preço da escolha.** Os dois que foram para os relatórios se sentiram postos de lado, e um deles disse isso. Mirian teve de voltar ao conselho e explicar por que metade do reforço não estava no projeto que o justificou. E dois itens prometidos às praças ficaram para depois.

::: exercicio Leia a queda das perguntas
Uma pessoa nova fez dez perguntas por dia na primeira semana e uma por dia na segunda. Escreva duas explicações possíveis, o que você olharia para distinguir uma da outra e o que diria a ela, em até quatro frases, sem que pareça uma avaliação.
:::
::: solucao
Explicações: aprendeu o caminho, ou aprendeu que perguntar incomoda. Para distinguir: quanto tempo ela passa travada antes de falar, se outras pessoas novas tropeçam no mesmo lugar, se o que entrega volta por falta de informação. A conversa: "Na semana passada você perguntava mais. Às vezes isso é bom sinal, e às vezes fomos nós que passamos pressa. O que você precisou descobrir sozinha esta semana que alguém podia ter dito? Quero pôr no manual".

**Correção, de 0 a 5.** Dá duas explicações plausíveis, uma delas sobre o time (1). Escolhe sinais observáveis (1). A fala assume uma parte da causa (1). Pede um fato, e não um sentimento (1). Usa a resposta para melhorar algo além daquela pessoa (1).
:::

**Um degrau acima.** Quem é principal desenha a chegada antes de aceitar a vaga: quem ensina, o que sai do plano, qual é a primeira tarefa inteira. Uma diretora olha para a data em que pediu o reforço. Mirian teve a verba negada em março e concedida em julho, e a usou em julho porque era isso ou perder. Ninguém errou sozinho, e Yuri pagou com a primeira semana. O conselho dela aprova cadeiras; ela pode pedir que aprove também o mês de ensino.

## Um roteiro para quando a resposta é sim
Às vezes a conta manda contratar, e às vezes a decisão já veio tomada. O roteiro abaixo ataca cada termo do modelo. A coluna da direita diz de onde vem a ideia.

| Quando | O que fazer | Por quê |
|---|---|---|
| Antes do primeiro dia | Pedir acessos e máquina, escrever como rodar o sistema | Acesso e documentação atrasavam a primeira entrega [@rastogi2015, p. 6-7] |
| Primeiro dia | Dizer quem é a pessoa de referência e quantas horas ela tem para isso | Ter mentora encurtou o caminho na maioria dos grupos [@rastogi2015, p. 8-9] |
| Primeira semana | Uma tarefa pequena e verdadeira, que chegue a quem usa | Mostra o caminho inteiro e revela o que falta na documentação |
| Segunda semana em diante | Uma parte do sistema com dono claro | Mexer em código alheio andou junto com produção menor [@gote2022, p. 14] |
| Quarta semana | Conversa de 30 minutos com o time inteiro sobre combinados | O grupo refaz papéis quando alguém entra [@gren2019, p. 2-3] |
| A cada duas semanas | Conferir a dívida: o que deixou de sair, o que já voltou | É o sinal de $D$, e ele muda devagar |

As linhas sem citação são recomendação da aula. Nenhum dos estudos testou este roteiro como um conjunto. Use-o como lista de verificação, corte o que não couber e anote o que funcionou: essa anotação é o $L$ medido da próxima contratação.

## O que mais dá para fazer com três salários
Se gente nova não ajuda agora, o dinheiro ainda pode ajudar. A lista abaixo é uma proposta desta aula, em ordem do que costuma pedir menos aprendizado.

- **Tirar trabalho de cima do time.** Alguém assume o suporte, o relatório semanal, a compra parada. São tarefas que não exigem conhecer o sistema por dentro.
- **Destravar espera.** Pagar pelo ambiente de testes que falta, pela licença, pela hora de quem aprova. Se a data está presa em uma sequência, só isso a move.
- **Trazer especialista para um problema delimitado.** Foi o que funcionou na segunda onda do caso acima: alguém que já resolveu aquele gargalo, com alguém do time ao lado.
- **Contratar para depois.** As três pessoas entram, com calma, em uma parte que não está no caminho da data.
- **Começar a preparar a chegada.** Acessos, ambiente, três tarefas pequenas de começo. Encurta o $L$ da próxima vez.

# agora
## Exercícios, da contagem à decisão
::: exercicio 1. Pares e pontes
Um time tem 12 pessoas. Quantos pares existem? E se ele virar três times de quatro, com uma pessoa de cada time formando um trio de ligação? Com 1% da capacidade por par, qual fração sobra em cada desenho?
:::

::: solucao
Com 12 juntas: $12 \times 11 / 2 = 66$ pares. Sobram $1 - 0{,}66 = 34\%$ da capacidade, ou $12 \times 0{,}34 = 4{,}08$ por semana.

Em três times: cada um tem 6 pares, o que dá 18, e o trio de ligação acrescenta 3. São 21 pares. Sobram 79%, ou $12 \times 0{,}79 = 9{,}48$ por semana.

O segundo desenho rende mais que o dobro. Só vale se o trabalho aceitar o corte em três. Caso contrário, os 45 pares que sumiram da conta reaparecem como surpresa.
:::

::: exercicio 2. O aprendizado cortado pela metade
O time de cinco preparou acessos e tarefas de começo, e as três pessoas passam a levar duas semanas, e não quatro, para produzir. Calcule o ponto de virada em semanas e em trabalho. Com 25 semanas-pessoa por fazer, o que você recomenda?
:::

::: solucao
$T^{*} = 2 \times 3{,}24 / 1{,}26 \approx 5{,}1$ semanas, e $W^{*} = 4{,}5 \times 5{,}14 \approx 23{,}1$ semanas-pessoa.

Com 25 por fazer, passamos do ponto por pouco. O time de cinco leva $25/4{,}5 = 5{,}6$ semanas. O de oito leva $2 + (25 - 5{,}04)/5{,}76 = 5{,}5$. Em semanas inteiras, 6 e 6.

Recomendação defensável: não contratar **por causa desta data**, porque o ganho é menor que o erro de qualquer estimativa. Contratar pelo que vem depois é outra decisão, e a preparação já feita a torna mais barata.
:::

::: exercicio 3. A afirmação trocada
Uma apresentação diz: "Estudo com 201 projetos prova que dobrar o time reduz a produtividade em até 30%. Logo, se dobrarmos o nosso, entregaremos menos." Aponte dois erros.
:::

::: solucao
**Confundiu rendimento com teto.** O estudo fala da produção **por pessoa**. Com 30% a menos cada, o dobro de gente produz $2 \times 0{,}7 = 1{,}4$ vez o total. Entrega mais, a um custo maior por unidade.

**Confundiu comparação com mudança.** O estudo compara períodos de projetos abertos, de tamanhos diferentes. Não acompanhou um time que dobrou de propósito por estar atrasado. A palavra "prova" também sobra: são regressões em dados observados, em projetos de software livre, em que entrar e sair é livre.

Quem achou um terceiro erro, o de tratar alteração de código como sinônimo de valor entregue, está certo também.
:::

::: exercicio 4. Demonstre o limite do custo por par
Um time de $n_0$ pessoas recebe $m$. Mostre que o time maior só passa o menor, algum dia, se o custo por par for menor que
$$ c^{*} = \frac{m}{n\binom{n}{2} - n_0\binom{n_0}{2}}, \qquad n = n_0 + m $$
e calcule $c^{*}$ para o caso da aula.
:::

::: solucao
O cruzamento existe quando $r_2 > r_0$, isto é:

$$ n - c\,n\tbinom{n}{2} > n_0 - c\,n_0\tbinom{n_0}{2} $$

Passe os termos em $c$ para a direita: $n - n_0 > c\left[n\binom{n}{2} - n_0\binom{n_0}{2}\right]$. O colchete é positivo, porque $n > n_0$ e $\binom{n}{2} > \binom{n_0}{2}$. Dividindo por ele, e lembrando que $n - n_0 = m$, sai $c < c^{*}$.

No caso da aula, $c^{*} = 3 / (8 \times 28 - 5 \times 10) = 3/174 \approx 1{,}72\%$. É o precipício que o programa mostrou entre 1,5% e 1,8%. Observe que nem $L$ nem $s$ aparecem: aprender rápido encurta a dívida, e não salva um time em que a conversa consome tudo.
:::

::: exercicio 5. A dívida em um aprendizado qualquer
Suponha que a velocidade do time aumentado, no começo, seja uma função crescente $v(t)$, com $v(0) < r_0$ e $v(t) = r_2$ para $t \ge L$. Mostre que, se $r_2 > r_0$, existe um único $T^{*} > 0$ em que os dois times empatam. O que muda no argumento se $v$ puder cair no meio do caminho, por exemplo porque alguém pediu demissão?
:::

::: solucao
A diferença acumulada é $D(t) = \int_0^t \left(v(u) - r_0\right)du$. No início o integrando é negativo, logo $D$ começa em zero e desce. Como $v$ é crescente e termina em $r_2 > r_0$, existe um instante $t_0$ a partir do qual $v \ge r_0$, e antes do qual $v < r_0$. Então $D$ desce até $t_0$ e não desce mais depois.

Para $t \ge L$, $D$ cresce à taxa constante $r_2 - r_0 > 0$, portanto vai ao infinito e cruza o zero em algum ponto. Depois de $t_0$, $D$ não diminui, e no trecho em que cruza o zero ela está crescendo de fato, porque precisa passar de um valor negativo a um positivo. Se $D$ ficasse parada exatamente em zero por um intervalo, teríamos $v = r_0$ ali, com $D = 0$. Mas $D(t_0) < 0$, e para sair do negativo é preciso $v > r_0$. Como $v$ é crescente, ela continua acima de $r_0$ dali em diante. O cruzamento é único.

Se $v$ pode cair, a unicidade se perde. $D$ pode ficar positiva, voltar ao negativo e cruzar o zero várias vezes. O teorema da aula continua valendo, porque só olha para o sinal de $D$ na data final. O que deixa de existir é **um** ponto de virada. Na prática: se a pessoa que ensinou pede demissão no terceiro mês, a pergunta "já compensou?" pode ter resposta sim em março e não em maio.
:::

## Um documento pronto: a resposta para a diretoria
A primeira passada termina com uma frase para a diretoria. Este é o bilhete inteiro que Joana poderia mandar a Américo, com os números do caso. Copie a estrutura e troque o conteúdo.

::: exemplo Uma página, seis blocos
**Pedido.** Decidir até sexta-feira o que fazer com a verba de três pessoas.

**Recomendação.** Não receber as três nesta entrega. Tirar dois itens agora e receber as três no trabalho seguinte.

**Conta.** Com o time atual, 7 semanas. Com mais três, 8, porque nas quatro primeiras o time produz pouco mais da metade do normal. O custo desta entrega subiria de 35 para 64 semanas de trabalho pagas.

**O que supusemos.** Faltam 30 semanas-pessoa. Quem chega leva quatro semanas para produzir. Cada par gasta 1% da capacidade. Nenhum dos três números foi medido.

**O que mudaria a recomendação.** Se faltarem 50 ou mais, receber já compensa. Se alguém do time vizinho puder vir, com uma semana de adaptação, também.

**O que pedimos.** Que a verba acompanhe o próximo trabalho, que começa em sete semanas. Se ela não puder esperar, preferimos receber **uma** pessoa agora, sem prometer que isso adiante a data.
:::

O quarto bloco é o que dá credibilidade ao resto. Ele diz onde a conta pode estar errada antes que alguém descubra. E o quinto transforma um "não" em condição, que a diretoria pode ajudar a cumprir.

## Um caso de qualificação: a rede de postos de saúde
::: exercicio 6. A recepção que não pode parar
O município fictício de Vila Serena está trocando o sistema de agendamento de 14 postos de saúde. Os números são inventados. Faltam 9 semanas para o contrato do sistema antigo acabar.

- Lídia, que coordena, estima que faltam 48 semanas-pessoa. Nas últimas quatro semanas, o time de seis entregou 17, e o plano previa 24.
- Um terço do que falta é migrar os dados de cada posto, um por um. A migração de um posto só pode ser feita à noite, por duas pessoas, e já foi feita em dois postos.
- A secretaria oferece quatro pessoas de uma empresa contratada, por três meses. Duas trabalharam no sistema antigo. Nenhuma conhece o novo.
- Bento, o mais experiente do time, responde hoje sozinho pelo suporte aos dois postos já migrados. Ele calcula gastar metade da semana nisso.
- A última pessoa que entrou levou cinco semanas para entregar algo sozinha.
- O fornecedor antigo aceita prorrogar por dois meses, por um valor equivalente ao salário das quatro pessoas no mesmo período.
- Uma reportagem já marcou a data de troca. A secretária não quer recuar.

Escreva uma recomendação de uma página: o que fazer com as quatro pessoas, com a data e com a prorrogação. Diga que número você mediria antes de assinar e o que mudaria a sua resposta.
:::

::: solucao Uma resposta defensável, comentada
**Primeiro, o tamanho do problema.** O time entregou 17 em quatro semanas, ou 4,25 por semana. Nesse ritmo, 48 semanas-pessoa levam 11,3 semanas. A data de 9 não fecha sem mudar alguma coisa. Se o time subestima na proporção em que errou no último mês, o que falta pode ser maior: $48 \times 24/17 \approx 68$, ou 16 semanas. A faixa honesta vai de 11 a 16.

**Segundo, a conta das quatro pessoas como desenvolvedoras.** Com cinco semanas até render, e um time de seis que já está sobrecarregado, a dívida seria cobrada nas semanas de que o time mais precisa. Sobrariam quatro semanas para pagá-la. É o pior uso possível da oferta.

**Terceiro, o uso que não exige aprender o sistema novo.** Duas pessoas conhecem o sistema **antigo**, e a migração começa justamente nele. Doze postos ainda faltam. Se elas formarem a dupla noturna, com alguém do time nas duas primeiras noites, um terço do trabalho muda de mãos. As outras duas podem assumir o suporte de primeiro contato aos postos migrados, com roteiro escrito por Bento. Isso devolve até meia pessoa, e a mais experiente.

**Quarto, a data.** Mesmo assim, 9 semanas são otimistas. A recomendação separa a troca em ondas: os postos já migrados e mais alguns na data anunciada, os outros durante a prorrogação. A secretária mantém um marco público verdadeiro, e nenhum posto troca de sistema sem suporte.

**O que medir antes de assinar.** Quantas noites a migração dos dois primeiros postos levou, e quantas correções foram necessárias depois. Se cada posto leva três noites, 12 postos pedem 36 noites de uma dupla, e a sequência decide a data, e não o tamanho do time.

**O que mudaria a resposta.** Se a dupla puder ser duplicada, porque a migração de postos diferentes não disputa o mesmo recurso, a sequência encurta. Se a prorrogação for impossível por lei ou contrato, o corte de funções precisa ser muito maior. Se as duas pessoas que "conhecem o sistema antigo" só o usaram, sem nunca mexer nos dados, o plano perde a sua melhor peça.

**Critérios de correção.** Vale mais quem recalculou o ritmo pelo que foi entregue, separou as quatro pessoas em vez de tratá-las como um bloco, achou a sequência noturna, cuidou de Bento e escreveu o que o faria mudar de ideia. Vale menos quem respondeu "a lei de Brooks proíbe" ou "aceitar, porque o prazo é político". Recusar as quatro pessoas e pagar a prorrogação inteira também é defensável, desde que explique o que fazer com a sobrecarga de Bento. Decisão sobre prorrogar contrato público pede parecer jurídico.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em times brasileiros de software, quanto cai a entrega de quem recebe uma pessoa nova, e por quantas semanas?

**Por que vale a pena.** O modelo desta aula depende de $s$, a fração de tempo de quem ensina, e quase tudo o que lemos mede quem chega. A revisão de Santos e colegas, com 32 estudos sobre ferramentas de integração, mostra que a avaliação é feita sobretudo em laboratório [@santos2024, p. 1].

**Método.** Estudo de eventos. Para cada chegada, compare as oito semanas anteriores e as dezesseis seguintes das pessoas que já estavam no time, com times da mesma organização que não receberam ninguém no período.

**Dado.** Itens concluídos por semana, com data de entrada de cada pessoa. Peça também um registro curto, de cinco dias, de horas gastas em explicar. Vinte chegadas em cinco organizações já permitem um resultado exploratório.

**Ameaças à validade.** Times recebem gente quando estão atrasados, e o atraso sozinho derruba a entrega. A comparação com times parecidos reduz esse problema e não o elimina. Item concluído não é valor. E medir pessoas individualmente pode causar dano: publique só o total do time, peça consentimento e combine por escrito que o dado não entra em avaliação.

**O que mudaria a conclusão.** Se a queda de quem já estava for indistinguível de zero, a parte do ensino no modelo está superestimada, e a explicação da lei teria de se apoiar na coordenação e no próprio aprendizado.

# lembrar
## O que está em disputa hoje
**Se o tamanho prejudica ou se o que prejudica é mexer no trabalho alheio.** Gote e colegas acharam os dois efeitos separados: tamanho e alteração de código de outra pessoa [@gote2022, p. 14]. Se o segundo for a causa principal, a pergunta certa em uma contratação é "que parte vai ser dela?", e não "quantos seremos?". Dados observados não resolvem isso, porque os times escolhem como dividir o trabalho.

**Se vinte anos de estudos em repositórios mediram o que pensavam.** Gut e Goldman mostraram que detalhes do método invertem a conclusão, e lembram que quase ninguém refaz os estudos dos outros nessa área [@gut2024, p. 7-10]. A lição vai além de Brooks. Quando alguém disser "um estudo com milhares de projetos provou", pergunte como a produção foi medida, em que janela de tempo e o que ficou de fora.

**Se a lei vale para agentes de inteligência artificial.** Yubin Kim e colegas testaram 260 combinações de um ou vários agentes de modelo de linguagem em seis conjuntos de tarefas. Em uma tarefa financeira que se divide bem, vários agentes coordenados renderam até 80,8% mais que um. Em planejamento sequencial, todas as formas de grupo pioraram o resultado, de 39% a 70% [@kim2025, p. 1 e 4]. O custo de coordenação foi de 58% a 515% em relação ao agente sozinho [@kim2025, p. 12].

A semelhança com Brooks é tentadora: o que decide é se o trabalho se divide. As causas são diferentes. Um agente não leva seis meses para aprender o sistema nem fica constrangido de perguntar. Ele recebe só o pedaço de contexto que cabe na mensagem, e o resto se perde. A preprintagem é recente, os números valem para aqueles modelos e tarefas, e as tarefas têm resposta certa. Se um agente entra no seu time, a conta que falta é outra: quantas horas das pessoas vão para conferir o que ele fez?

## Três perguntas abertas e como investigar cada uma
::: aberto Quanto custa ensinar, em horas de quem ensina?
**Por que está aberta:** as ferramentas de integração são avaliadas sobretudo em laboratório, e muitas barreiras continuam sem solução proposta [@santos2024, p. 1]. Nesta busca, não encontramos uma medida de campo do tempo de quem recebe.
**Método:** o estudo de eventos descrito na parte anterior, com registro de horas em uma amostra.
**Dado:** entrega semanal e horas de explicação de quem já estava no time.
**Ameaça:** quem ensina bem pode ser escolhido por estar menos ocupado.
**O que mudaria a conclusão:** se o custo cair muito quando duas pessoas chegam juntas, receber em dupla passa a ser melhor que em fila.
:::

::: aberto O tamanho causa a queda de rendimento?
**Por que está aberta:** os estudos comparam projetos que cresceram por motivos próprios, e o método escolhido muda o sinal do resultado [@gut2024, p. 7-9].
**Método:** aproveitar mudanças que ninguém no time escolheu, como uma reorganização geral ou um congelamento de vagas decidido fora dali.
**Dado:** entrega e qualidade antes e depois, em times afetados e não afetados.
**Ameaça:** uma reorganização muda muita coisa além do tamanho.
**O que mudaria a conclusão:** se times que encolheram por decisão externa não ganharem produção por pessoa, o tamanho é sintoma, e não causa.
:::

::: aberto O grupo recua quando alguém entra?
**Por que está aberta:** Gren propõe a explicação por fases do grupo e não a testa [@gren2019, p. 3-4].
**Método:** aplicar um questionário de desenvolvimento de grupo antes da chegada e a cada quatro semanas depois, em times que recebem gente e em times estáveis.
**Dado:** as fases medidas, a entrega e quantas pessoas a nova já conhecia.
**Ameaça:** responder ao questionário faz o time conversar sobre si, e isso já é uma intervenção.
**O que mudaria a conclusão:** se a entrega cair e as fases não mudarem, as três causas de Brooks bastam para explicar a queda.
:::

## Leve isto para a segunda-feira
Quando alguém oferecer mais gente para um trabalho atrasado, responda com seis perguntas, nesta ordem:

1. Quanto falta, medido pelo que foi entregue no último mês, e não pelo plano?
2. O que segura a data é falta de braços ou uma sequência que ninguém encurta?
3. Que parte do trabalho pode ser entregue inteira a quem chega?
4. Em que semana a última pessoa que entrou entregou algo sozinha?
5. Quem vai ensinar, e o que essa pessoa deixa de fazer?
6. O que mais esta verba compraria que ajude **nesta** data?

A regra de bolso que sai do modelo: se o trabalho que falta dura menos de duas vezes e meia o tempo de aprender, a ajuda provavelmente chega tarde. Ela vem de suposições inventadas para a aula. Serve para começar a conversa, e a sua própria conta deve substituí-la.

**Quando não usar.** Se a pessoa que chega já conhece o sistema e o time, a dívida é quase nula: aceite. Se o trabalho são peças separadas, como conferir cadastros ou traduzir telas, divida e siga. Se o time está adoecendo de cansaço, a pergunta não é de prazo, e alguém a mais pode ser necessário mesmo que atrase. E não use a lei para recusar toda contratação: o time que nunca recebe ninguém também fica sem quem o substitua.
