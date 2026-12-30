# ideia
## Uma faixa é uma afirmação sobre uma série de promessas
A cooperativa errou cinco vezes em dez. Olhe só para a geladeira, que cabia na faixa, e pergunte se aquela frase estava certa. A pergunta não tem resposta. Uma faixa de 90% pode falhar e ainda ser boa, porque prometia falhar uma vez em dez. Pode acertar e ser ruim, se só acertou por sorte.

Magne Jørgensen, Karl Halvor Teigen e Kjetil Moløkken, do laboratório Simula e da Universidade de Oslo, partem desse ponto. Uma estimativa sozinha se compara com o resultado. Uma faixa sozinha não tem com o que se comparar: só em uma sequência longa a frequência de acertos pode ser posta ao lado da confiança declarada [@jorgensen2004, p. 3].

::: definicao Faixa de previsão, cobertura e calibração
Uma **faixa de previsão** com confiança $1-\alpha$ é um par de números, mínimo $L$ e máximo $U$, dito antes do resultado $X$, com a afirmação de que $\Pr(L \le X \le U) = 1-\alpha$. Para 90% de confiança, $\alpha = 0{,}10$.

A **cobertura observada** é a fração de resultados que caíram dentro das faixas já conferidas. Quem estima está **calibrada** quando, em muitas previsões, a cobertura observada fica perto da confiança que declarou.
:::

Duas consequências mudam o trabalho de segunda-feira. A primeira: a unidade de avaliação é a **coleção** de faixas de uma pessoa ou equipe, e nunca uma faixa. Cobrar alguém por um único estouro é um erro de estatística antes de ser um erro de convivência. A segunda: sem registro feito antes, a frase "90%" não pode ser verdadeira nem falsa. Ela é decoração.

## Calibração sozinha é pouco, e dá para provar com uma piada
Imagine uma estimadora esperta. Em nove de cada dez orçamentos ela escreve "de 0 a 1.000 dias". No décimo escreve "de 3 a 4 minutos". Ela acerta nove em dez, com calibração perfeita, e não ajuda ninguém.

Por isso a literatura avalia duas qualidades ao mesmo tempo. Tilmann Gneiting e Adrian Raftery, da Universidade de Washington, usam uma nota que cobra a cobertura e também a largura, e recompensa quem consegue ser estreita sem mentir [@gneiting2007, p. 370]. O grupo da Simula diz o mesmo para software: entre duas pessoas com a mesma taxa de acerto, a que dá faixas mais estreitas sabe mais ou usa melhor o que sabe [@jorgensen2004, p. 4].

```svg alt="Quadro de quatro casas. Eixo de baixo: faixa larga ou estreita. Eixo do lado: acerta o que promete ou erra. A casa boa é estreita e acerta" legenda="Ache onde está a cooperativa: embaixo, à direita. Alargar leva para cima e para a esquerda. Só aprender sobre o trabalho leva à casa verde."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="70" y="20" width="150" height="110" rx="10" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><rect x="236" y="20" width="150" height="110" rx="10" fill="#12302a" stroke="#34d399" stroke-width="3"/><rect x="70" y="146" width="150" height="110" rx="10" fill="#1b2028" stroke="#94a3b8" stroke-width="2"/><rect x="236" y="146" width="150" height="110" rx="10" fill="#3a1d22" stroke="#fb8b8b" stroke-width="2"/><g font-size="15" text-anchor="middle" fill="#e6edf3"><text x="145" y="60" font-weight="700">honesta</text><text x="145" y="84">"de 0 a 1.000</text><text x="145" y="104">dias"</text><text x="311" y="60" font-weight="700" fill="#34d399">útil</text><text x="311" y="84">o meteorologista</text><text x="311" y="104">de Denver</text><text x="145" y="196" font-weight="700">perdida</text><text x="145" y="220">larga e errada</text><text x="311" y="186" font-weight="700" fill="#fb8b8b">confiante</text><text x="311" y="210">"90%", e só</text><text x="311" y="230">5 em 10 cabem</text></g><path d="M250 162L216 126" fill="none" stroke="#facc15" stroke-width="3"/><path d="M206 115l16 6l-10 9z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M250 162L216 126"/></circle><g font-size="15" fill="#a9b7c6"><text x="145" y="280" text-anchor="middle">faixa larga</text><text x="311" y="280" text-anchor="middle">faixa estreita</text><text x="34" y="72" text-anchor="middle">cumpre</text><text x="34" y="92" text-anchor="middle">o dito</text><text x="34" y="200" text-anchor="middle">não</text><text x="34" y="220" text-anchor="middle">cumpre</text></g><text x="200" y="314" font-size="15" text-anchor="middle" fill="#facc15">alargar conserta a palavra, e não o saber</text></svg>
```

## Excesso de confiança são três coisas, e a faixa mostra uma
"Vocês são confiantes demais" é uma frase vaga. Don Moore e Paul Healy leram a literatura e separaram três fenômenos que recebiam o mesmo nome [@moore2008, p. 502]:

- **Superestimar** o próprio desempenho: achar que acertou oito, tendo acertado cinco.
- **Colocar-se acima** dos outros: achar que se está entre as melhores.
- **Precisão excessiva**: ter certeza demais sobre o valor. A faixa fica estreita.

Os três não andam juntos. Em tarefas difíceis, as pessoas superestimam o próprio resultado e ao mesmo tempo se julgam piores que as outras. Nas fáceis, acontece o inverso. A precisão excessiva foi a mais persistente das três [@moore2008, p. 502]. Denis Hilton e colegas chegaram perto disso por outro caminho: medidas de ilusão positiva sobre si mesma, como a tendência a se achar acima da média, não se correlacionaram com a estreiteza das faixas que a pessoa produzia [@hilton2011].

A consequência é prática e gentil. Uma faixa estreita demais não prova arrogância. Uma pessoa modesta, que fala baixo e se acha pior que as colegas, pode dar faixas tão estreitas quanto as de quem se gaba. O problema não se resolve com um sermão sobre humildade.

## Seis vizinhos com cara de faixa
A mesma notação, "de 6 a 17", aparece com seis sentidos. Misturá-los é a origem de muita discussão sem fim.

| Nome | O que afirma | O que não afirma |
|---|---|---|
| Faixa de previsão | Onde deve cair o **próximo** resultado | Onde está a média |
| Intervalo de confiança | Com que precisão se conhece uma **média** ou outro parâmetro | Onde cai o próximo caso |
| Mínimo e máximo observados | O que já aconteceu | O que ainda pode acontecer |
| Tolerância de contrato | Até onde o atraso não gera multa | Com que frequência o prazo se cumpre |
| Expectativa de nível de serviço | Um prazo e a chance de cumpri-lo, tirados do histórico | Uma garantia para um item |
| Margem | Tempo guardado para proteger uma data | A incerteza de cada tarefa |

A segunda linha é a troca mais cara. Com mil consertos passados, a média fica conhecida com muita precisão, talvez "9,4 dias, mais ou menos 0,2". O próximo conserto continua podendo levar 5 ou 20. Quem apresenta o intervalo da média como se fosse a faixa do próximo caso entrega uma certeza que não tem, com a conta correta.

A quinta linha é a versão do Kanban. O guia pede exatamente duas partes, um tempo decorrido e uma probabilidade, de preferência baseadas no histórico; sem histórico, aceita o melhor palpite até haver dados [@kanban2025]. Como tirar esse número do passado por sorteio é assunto de [aula:previsao]. A sexta é de [aula:buffer].

## Três tradições pedem coisas diferentes de quem estima
A ideia de conferir probabilidades ditas por pessoas não nasceu na gestão de projetos. Três tradições a construíram, e elas ainda discordam.

A **meteorologia** queria saber se quem prevê o tempo podia dizer números honestos. Em 1974, Allan Murphy e Robert Winkler publicaram o experimento de Denver, em que quatro previsores experientes deram faixas para a temperatura máxima e mínima [@murphy1974]. O critério é o da aula: conte.

A **psicologia da decisão** encontrou o contrário em salas de aula. No estudo clássico de Marc Alpert e Howard Raiffa, relatado por Yaniv e Foster, estudantes deram faixas de 98%. Deviam errar 2% e erraram 42% [@yaniv1997, p. 21-22]. Dali saiu a imagem de um defeito humano muito resistente.

A terceira tradição pergunta **para quem** se estima. Ilan Yaniv e Dean Foster propuseram avaliar a faixa como parte de uma conversa. Quem ouve quer precisão e quer informação, e as duas brigam. "A inflação será de 2% a 20%" tem ótima chance de acertar e não serve para escolher uma hipoteca [@yaniv1997, p. 22]. Nessa leitura, a faixa estreita é uma concessão ao ouvinte, e não um erro de cálculo.

Quem segue a primeira tradição treina e mede. Quem segue a segunda corrige a pessoa. Quem segue a terceira muda a pergunta e o que acontece depois da resposta. A seção sobre o que dá errado mostra que evidência cada uma tem.

# imagine
## O que o forno da padeira ensina e o que ele esconde
**Onde acerta.** A frase dela tem as três partes: faixa, chance e condição. E a chance pode ser conferida por qualquer pessoa que passe na calçada às 6h20.

**Onde engana.** O pão se repete todo dia, no mesmo forno, com a mesma receita. Projetos não. O previsor do tempo também vive no mundo do pão: muitas previsões parecidas e resposta no dia seguinte. A equipe que entrega três sistemas por ano junta trinta casos em dez anos, e no fim da década a equipe, a tecnologia e os clientes já são outros. A padeira aprende a calibrar quase sem querer. Quem faz projeto precisa construir o calendário de propósito.

**O que esconde.** A condição "se a farinha chegar na véspera" parece um detalhe honesto. Suponha que a farinha só chegue em 60% das vésperas. A frase continua verdadeira e o motorista fica na mão em quase metade dos dias. A chance da própria condição precisa aparecer. A parte seguinte sobre o que acontece por dentro faz essa conta.

# preveja
## Quase todo mundo prevê que o "90%" fará a faixa crescer
Antes de ver a contagem, é comum apostar em 7 acertos: "90% deve ser exagero, mas nem tanto". A pesquisa sugere um motivo mais fundo para a surpresa. A porcentagem pedida quase não entra na conta mental.

No estudo C do grupo da Simula, 105 estudantes de computação estimaram o esforço de um mesmo programa. Um grupo devia dar a faixa de 50% de confiança, outro a de 75%, outro a de 90%, outro a de 99%. A largura deveria crescer muito. Se o erro seguisse a curva normal e a largura 0,8 fosse a certa para 50%, a de 90% pediria 2,0 e a de 99%, 3,1. As medianas observadas foram 0,8, 0,7, 0,7 e 0,7 [@jorgensen2004, p. 13].

::: limite O que esse estudo não prova
Eram estudantes de um curso introdutório, cada pessoa viu um só nível de confiança, e ninguém escreveu o programa. O próprio artigo avisa que a mesma pessoa provavelmente alargaria a faixa se recebesse os dois pedidos lado a lado [@jorgensen2004, p. 14]. Ferdinand Langnickel e Stefan Zeisberger relatam, em outro contexto, que a confiança sentida também não mudou quando mudou o nível pedido [@langnickel2016].
:::

Se isso vale para a sua equipe, pedir "99% em vez de 90%" não compra segurança. Compra um número maior na frase.

## "Provavelmente até sexta" é uma faixa sem número
Muita equipe foge da porcentagem com uma palavra: provável, quase certo, dificilmente. A palavra parece mais humilde. Ela só esconde a discordância.

José Emerson Firmino, em dissertação do programa conjunto da UnB, da UFPB e da UFRN, perguntou a 48 auditores independentes que porcentagem corresponde a certos termos das normas contábeis brasileiras. São pessoas cujo trabalho é aplicar aquelas palavras. Para **provável**, a média foi 73%, e as respostas foram de 0 a 100. Para **remota**, a média foi 19%, e as respostas foram de 0 a 90 [@firmino2011, p. 36-37]. Alguns extremos podem ser erro de preenchimento, como o próprio autor sugere. Mesmo sem eles, dois auditores podem ler a mesma frase e decidir registrar, ou não, o mesmo valor.

O painel do clima da ONU tentou resolver isso com um dicionário. No guia para quem escreve os relatórios, "provável" quer dizer de 66% a 100% de chance, e o texto recomenda dar a faixa numérica quando houver informação para isso [@ipcc2010, p. 3]. David Budescu e colegas testaram a leitura com amostras de 24 países e 17 línguas. As pessoas puxaram os termos para perto de 50%, mais do que os autores pretendiam, e o padrão se repetiu nas línguas testadas [@budescu2014].

A regra que sobra é curta: **palavra e número, na mesma frase**. "Provável, 8 em 10" dá à pessoa o tom e o tamanho. Só a palavra dá a ela a liberdade de ouvir o que já queria.

## Mais experiência deveria melhorar a faixa, e melhora outra coisa
A segunda previsão comum é "chame a pessoa mais técnica". No estudo B, vinte profissionais de uma empresa norueguesa estimaram um projeto já concluído, que tinha consumido cerca de 2.400 horas. Só 2 das 20 faixas de 90% incluíram esse valor. As duas eram de gerentes de relacionamento com clientes. Nenhuma pessoa desenvolvedora, nenhuma gerente de projeto e nenhuma designer acertou [@jorgensen2004, p. 11].

A leitura dos autores: quem conhece os detalhes monta uma lista de atividades, e a lista esquece o que ninguém sabia. Quem não conhece compara o conjunto com outros projetos. É a diferença entre olhar para dentro e olhar para fora, desenvolvida em [aula:atraso]. Um único projeto não prova regra nenhuma, e o estudo diz isso. Ele é motivo suficiente para desconfiar da frase "ela conhece o código, então a faixa dela é boa".

No Brasil, o quadro não é uniforme. Caio Ferreira, em dissertação na USP, fez três experimentos com profissionais de finanças e encontrou mais excesso de confiança entre os mais experientes; acrescentar informação aumentou a confiança sem melhorar a precisão [@ferreira2001, p. 88]. Thais Crabbi, Clésia Pereira e César Tibúrcio Silva aplicaram questões de conhecimento geral a 270 estudantes e 154 profissionais. Encontraram o viés nos dois grupos, com médias diferentes conforme a área e a titulação, e avisam que algumas médias foram puxadas por uma única categoria [@crabbi2019, p. 183-186]. As duas amostras foram escolhidas por conveniência, e nenhuma trata de prazos. Servem para dizer que o fenômeno aparece aqui, e não para dizer quem o tem mais.

## Quem recebe a faixa também prevê mal
A cliente faz uma previsão própria: a de quanto vale a palavra da oficina. Teigen e Jørgensen fizeram cinco experimentos sobre isso. Diante de faixas de 90% dadas por outras pessoas, os participantes confiavam muito menos do que o número dizia, às vezes 50% ou menos [@teigen2005]. Dona Iolanda, ao responder "então eu conto com 15", está em boa companhia.

O desconto do ouvinte cria uma armadilha. Se todo mundo desconta, quem passa a dizer a verdade é descontada também. A oficina que corrige a faixa sem **mostrar o registro** perde duas vezes: assusta com o número maior e continua sem crédito. Por isso a frase da aula termina com "foi assim em 9 dos últimos 10 consertos". A contagem é o que dá à cliente um motivo para parar de descontar.

# rodar
## Quantos acertos bastam para suspeitar do "90%"
A cooperativa contou 5 em 10. Seria azar? Se cada faixa tivesse mesmo 90% de chance, sem que um conserto influenciasse o outro, o número de acertos seguiria a distribuição binomial. A chance de acertar 5 ou menos é:

$$ \Pr(K \le 5) = \sum_{k=0}^{5} \binom{10}{k}\, 0{,}9^{k}\, 0{,}1^{10-k} \approx 0{,}0016 $$

Uma em cerca de 600. Dez casos bastaram porque o erro era enorme. Erros menores se escondem melhor.

```python rodar
from math import comb


def ate(k, n, p):
    """chance de k acertos ou menos em n faixas"""
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k + 1))


print("5 ou menos em 10, se fosse 90%:", round(ate(5, 10, 0.9), 4))
print()
print("casos  alarme em  alarme falso  pega 80%  pega 50%")
for n in (10, 20, 30, 50):
    corte = max(k for k in range(n) if ate(k, n, 0.9) <= 0.05)
    print(
        f"{n:5}  {corte:5} ou -  "
        f"{ate(corte, n, 0.9):11.1%}  "
        f"{ate(corte, n, 0.8):8.0%}  "
        f"{ate(corte, n, 0.5):8.0%}"
    )
```

A tabela responde à pergunta de quem quer começar: "quantos casos preciso?". A coluna "alarme em" diz com quantos acertos a promessa de 90% fica difícil de sustentar, aceitando até 5% de alarme falso. Com 10 casos, só 6 acertos ou menos soam o alarme. Quem na verdade acerta metade das vezes é descoberta em 83% das conferências. Quem acerta 80% passa quase sempre: é pega em 12%. Mesmo com 50 casos, a diferença entre 90% e 80% aparece em pouco mais da metade das tentativas.

A leitura honesta tem duas pontas. **Um erro grosseiro aparece cedo**, e é o erro que a pesquisa costuma encontrar. **Uma diferença fina não se mede em uma equipe comum**, e quem afirma "nossa calibração subiu de 82% para 88% neste trimestre" está lendo ruído.

## Quanto a contagem de dez casos sabe
Existe outro jeito de dizer isso. Depois de contar os acertos, quais chances verdadeiras continuam plausíveis? A tabela usa o intervalo exato de Clopper e Pearson, com 95% de confiança, calculado nesta aula.

| Contagem | Fração | Chances ainda plausíveis |
|---|---|---|
| 5 em 10 | 50% | de 19% a 81% |
| 9 em 10 | 90% | de 56% a 99,7% |
| 18 em 20 | 90% | de 68% a 99% |
| 45 em 50 | 90% | de 78% a 97% |
| 90 em 100 | 90% | de 82% a 95% |

```svg alt="Cinco barras horizontais. A de 5 em 10 vai de 19 a 81; as de 90 por cento encolhem de 56-99,7 com dez casos para 82-95 com cem casos" legenda="O ponto é a fração contada; a barra é o que ainda pode ser verdade. Compare as quatro de baixo: a fração é a mesma, 90%, e só o número de casos encurta a barra."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><g stroke="#2b3746" stroke-width="1.5"><path d="M110 30V240M170 30V240M230 30V240M290 30V240M350 30V240"/></g><g stroke-width="10" stroke-linecap="round"><path d="M141 50H319" stroke="#fb8b8b"/><path d="M252 95H374" stroke="#6aaeff"/><path d="M290 140H371" stroke="#6aaeff"/><path d="M320 185H365" stroke="#6aaeff"/><path d="M332 230H360" stroke="#34d399"/></g><g fill="#e6edf3" stroke="#0f1419" stroke-width="2"><circle cx="230" cy="50" r="8"/><circle cx="350" cy="95" r="8"/><circle cx="350" cy="140" r="8"/><circle cx="350" cy="185" r="8"/><circle cx="350" cy="230" r="8"/></g><g font-size="15" fill="#e6edf3"><text x="12" y="55">5 em 10</text><text x="12" y="100">9 em 10</text><text x="12" y="145">18 em 20</text><text x="12" y="190">45 em 50</text><text x="12" y="235">90 em 100</text></g><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="110" y="264">10%</text><text x="230" y="264">50%</text><text x="350" y="264">90%</text></g><text x="200" y="290" font-size="15" text-anchor="middle" fill="#facc15">mais casos, barra mais curta</text></svg>
```

Repare em uma ironia. A frase "acertamos 9 em 10" também precisa de faixa, e com dez casos ela é larga. Por isso a contagem crua, com o número de casos à vista, é mais honesta que a porcentagem: "9 dos últimos 10" já mostra quanto se sabe.

## O fator 1,71 cobre o passado; o futuro pede um passo a mais
A cooperativa escolheu 1,71 porque esse era o oitavo menor estouro entre dez. No registro, 8 em 10 caberiam. E o **próximo** conserto? A intuição diz 80%. A resposta certa é um pouco menor.

::: teorema A chance de o próximo caber
Sejam $R_1, \dots, R_n$ as razões entre o que levou e o máximo prometido, em $n$ casos passados, e $R_{n+1}$ a do próximo. Suponha que os $n+1$ valores sejam permutáveis, isto é, que nenhuma ordem de chegada seja mais provável que outra, e que não haja empates. Se $R_{(k)}$ é o $k$-ésimo menor valor do passado, então $\Pr(R_{n+1} \le R_{(k)}) = \dfrac{k}{n+1}$.
:::

::: demonstracao
Ponha os $n+1$ valores em ordem, incluindo o futuro. Como nenhuma ordem é mais provável que outra, a posição de $R_{n+1}$ nessa fila tem a mesma chance, $1/(n+1)$, de ser qualquer uma de $1$ a $n+1$.

O próximo valor fica abaixo de $R_{(k)}$ exatamente quando sua posição na fila completa é $1, 2, \dots$ ou $k$. De fato, se ele está na posição $j \le k$, há $j-1 \le k-1$ valores do passado abaixo dele, e então o $k$-ésimo do passado está acima. Se está na posição $j > k$, já há pelo menos $k$ valores do passado abaixo dele. São $k$ posições favoráveis em $n+1$.
:::

Com $n=10$ e $k=8$, a chance é $8/11 \approx 73\%$. Para que o próximo caiba com pelo menos 80%, é preciso $k/11 \ge 0{,}8$, ou seja, $k=9$: o fator 1,75, do ferro de passar, com chance de 82%. Para 90%, é preciso o maior de todos, 1,80, e a chance é de 91%. Com menos de nove casos, nenhum valor do passado garante 90%.

No forno de Dona Iolanda, a troca de 1,71 por 1,75 leva o máximo de 17 para 17,5 dias. A diferença prática é meio dia. A diferença de sentido é maior: a frase da aula, "teria coberto 8 dos últimos 10", descreve o registro e está correta. "Cobrirá 8 dos próximos 10" seria outra afirmação, e pediria o fator seguinte.

Esse raciocínio tem nome na estatística atual. A **predição conforme** usa a mesma contagem de posições, com a mesma correção de $n$ para $n+1$, para dar faixas a modelos de aprendizado de máquina sem supor curva nenhuma [@angelopoulos2021, p. 4-5]. A oficina, com lápis e papel, faz a versão de 10 casos.

::: limite O que "permutável" exige
A garantia vale na média entre consertos parecidos. Ela não vale se a oficina trocou de fornecedor em agosto, se o próximo conserto é de um tipo que nunca apareceu ou se os casos difíceis passaram a ser recusados. Angelopoulos e Bates chamam essa garantia de **marginal**: vale no conjunto, e não para cada grupo [@angelopoulos2021, p. 4].
:::

## Oitenta por cento no total pode ser quarenta para alguém
A palavra "marginal" esconde uma injustiça possível. Suponha 100 consertos, com números inventados: 70 de aparelhos comuns, em que a faixa acerta 95%, e 30 de aparelhos antigos, em que acerta 45%.

$$ 0{,}70 \times 0{,}95 + 0{,}30 \times 0{,}45 = 0{,}665 + 0{,}135 = 0{,}80 $$

O quadro na parede diz "80%, como prometido". Quem tem geladeira antiga, em geral quem tem menos dinheiro para trocar, recebe uma promessa que falha mais da metade das vezes. A correção é barata: separar a contagem por tipo quando houver casos suficientes, e dizer no orçamento "para aparelhos deste tipo".

## A nota que recompensa a verdade
Falta juntar cobertura e largura em um número. A nota do intervalo, que Gneiting e Raftery atribuem a trabalhos de Dunsmore e de Winkler por volta de 1970, faz isso [@gneiting2007, p. 370]. Menor é melhor:

$$ S_\alpha(L,U;x) = (U-L) + \frac{2}{\alpha}\,\max(L-x,\,0) + \frac{2}{\alpha}\,\max(x-U,\,0) $$

A primeira parcela cobra a largura. As outras cobram o estouro, em dias, com um preço alto. Para 90% de confiança, $\alpha = 0{,}1$ e cada dia fora custa 20 pontos. Para 50%, custa 4. Quem declara mais confiança paga mais caro por errar.

::: teorema Mentir na faixa piora a nota esperada
Suponha que você acredite que $X$ tem distribuição $F$ contínua, com média finita. A nota esperada $E[S_\alpha(L,U;X)]$ é mínima quando $F(L)=\alpha/2$ e $F(U)=1-\alpha/2$.
:::

::: demonstracao
Escreva $g(U) = U + \frac{2}{\alpha} E[\max(X-U,0)]$. A função $\max(x-U,0)$ é convexa em $U$, a esperança preserva a convexidade e somar $U$ também, então $g$ é convexa. Sua derivada é $g'(U) = 1 - \frac{2}{\alpha}\Pr(X>U)$. Ela é zero quando $\Pr(X>U)=\alpha/2$, isto é, $F(U)=1-\alpha/2$. Por convexidade, esse ponto é mínimo.

Para $L$, a parcela é $h(L) = -L + \frac{2}{\alpha}E[\max(L-X,0)]$, também convexa, com derivada $-1+\frac{2}{\alpha}F(L)$, que se anula em $F(L)=\alpha/2$. As duas parcelas são separadas, e o ponto encontrado cumpre $L<U$ porque $\alpha/2 < 1-\alpha/2$. Logo minimiza a soma.
:::

Uma regra com essa propriedade é chamada de **própria**: a melhor estratégia é dizer o que se acredita [@gneiting2007, p. 359]. Compare com as regras que as empresas usam sem escrever. "Elogiar quem deu a menor faixa" tem como melhor estratégia mentir para baixo. "Punir todo estouro" tem como melhor estratégia dizer "de 0 a 1.000 dias". Só uma regra que cobre as duas coisas deixa espaço para a verdade.

Aplique aos dez consertos, com o máximo multiplicado por vários fatores. O 1,71 da primeira passada é 12 ÷ 7, o caso da televisão, arredondado; o programa usa a fração exata.

```python rodar
casos = [
    (5, 8, 7),
    (3, 5, 9),
    (10, 14, 13),
    (4, 6, 6),
    (2, 4, 7),
    (8, 12, 15),
    (6, 9, 8),
    (5, 7, 12),
    (3, 6, 5),
    (7, 10, 14),
]


def nota(l, u, x, alfa=0.1):
    fora = max(l - x, 0) + max(x - u, 0)
    return (u - l) + 2 / alfa * fora


print("fator  largura  acertos  nota (90%)")
for f in (1, 14 / 10, 12 / 7, 9 / 5, 2.5):
    faixas = [(l, u * f, x) for l, u, x in casos]
    larg = sum(u - l for l, u, x in faixas) / 10
    dentro = sum(l <= x <= u + 1e-9 for l, u, x in faixas)
    media = sum(nota(*c) for c in faixas) / 10
    print(f"{f:5.2f}  {larg:7.1f}  {dentro:7}  {media:10.1f}")
print('"de 0 a 40 dias" para todos: nota 40.0')
```

As faixas originais tiram 40,8, um pouco pior que dizer "de 0 a 40 dias" para todo mundo. É um resultado duro e informativo: a precisão que a oficina oferecia era tão falsa que valia menos que uma frase quase vazia. O fator 1,8 é o melhor da lista. Alargar até 2,5 volta a piorar, porque a largura extra não compra nenhum acerto novo.

::: experimento Faça com a sua equipe em um mês
Escolha tarefas que terminam em até duas semanas. Antes de começar cada uma, escreva mínimo, máximo e 80% de confiança. No fim, anote o resultado sem discutir culpa. Com dez casos, conte os acertos e calcule a nota com $\alpha=0{,}2$. Depois mude **uma** coisa, por exemplo perguntar pelas pontas antes do valor provável, e repita com outros dez. A comparação de 10 contra 10 só mostra diferenças grandes, como a tabela de alarme avisou. Use-a para decidir o que experimentar em seguida.
:::

# linhas
## A frase completa tem sete campos, e cada um fecha uma brecha
"Entre 6 e 17 dias, 80%" ainda deixa perguntas. Dias corridos ou úteis? Contados de quando? Pronto na oficina ou na casa da cliente? Uma faixa só pode ser conferida se duas pessoas, lendo a frase meses depois, marcam "dentro" ou "fora" do mesmo jeito. É o problema de [aula:operacional], aplicado ao futuro.

| Campo | Pergunta | No forno de Dona Iolanda |
|---|---|---|
| Acontecimento | O que conta como fim? | Forno testado e disponível no balcão |
| Início | Desde quando se conta? | Do dia em que ela aprovou o orçamento |
| Unidade | Que dia é um dia? | Dias corridos |
| Faixa | Entre quais valores? | De 6 a 17, com valor provável perto de 8 |
| Chance e base | Com que frequência, e contada onde? | Um máximo assim cobriu 8 dos últimos 10 consertos |
| Condição, com a chance dela | De que depende, e isso costuma acontecer? | Peça até terça; chegou no dia em 6 das últimas 10 compras |
| Aviso | Quando e como a outra pessoa fica sabendo? | Mensagem na quarta, mesmo se estiver tudo bem |

O sexto campo é o que mais falta, e o mais fácil de usar para esconder risco. Os números da compra são inventados. A próxima seção mostra o estrago.

## A chance da condição multiplica a sua
Suponha que a oficina acerte 90% dos prazos quando a peça chega, e 20% quando não chega. A frase "90% se a peça chegar até terça" é verdadeira. A cliente, porém, vive em um mundo em que a peça às vezes não chega. Pela regra da probabilidade total:

$$ \Pr(\text{no prazo}) = 0{,}9 \times 0{,}6 + 0{,}2 \times 0{,}4 = 0{,}54 + 0{,}08 = 0{,}62 $$

O 90% da frase virou 62% na vida dela. Se a peça chegasse em 95% das vezes, a conta daria 86,5% e a condição seria quase um detalhe. Então existe um critério para decidir o que escrever:

- Condição que **quase sempre** se cumpre: escreva em letra normal, no fim.
- Condição que falha **de vez em quando**: escreva com a frequência dela, e dê também a chance sem condição.
- Condição que falha **muito**: ela não é condição, é a parte principal do risco. Ponha dentro da faixa.

Uma lista de condições que nunca falha em proteger quem promete é um sinal de alerta. Cada item transfere um risco para quem recebe a frase. Isso pode ser justo, se a cliente controla o item (aprovar o orçamento, liberar o acesso). É injusto quando ela não controla nem fica sabendo.

## "Me dê um número só" é um pedido legítimo, e a resposta depende do custo
Muita gente boa trata o pedido de um número como ignorância. Ele costuma ser necessário: o ônibus sai em um horário, o contrato traz uma data. A pergunta útil é **qual** ponto da faixa entregar. A resposta não está na faixa. Está no que acontece quando se erra para cada lado.

::: teorema O número certo é um quantil
Suponha que cada dia de sobra custe $c_s$ e cada dia de atraso custe $c_a$, ambos positivos, e que $X$ tenha distribuição $F$ contínua. O prazo $q$ que torna mínimo o custo esperado cumpre
$$ F(q) = \frac{c_a}{c_a + c_s} $$
:::

::: demonstracao
O custo esperado é $C(q) = c_s E[\max(q-X,0)] + c_a E[\max(X-q,0)]$. As duas parcelas são convexas em $q$, então $C$ é convexa. A derivada da primeira é $c_s F(q)$ e a da segunda é $-c_a(1-F(q))$. Igualando a soma a zero, $c_s F(q) = c_a - c_a F(q)$, e daí $F(q)=c_a/(c_a+c_s)$.
:::

Use as dez durações que apareceram na parte sobre o erro das duas contagens: 6, 7, 8, 9, 10, 11, 12, 14, 18 e 25 dias. Com dez valores soltos em vez de uma curva, o mínimo pode ser um trecho inteiro.

| Situação | Custo da sobra | Custo do atraso | Fração a cobrir | Prazo de menor custo |
|---|---|---|---|---|
| Somar em um orçamento interno | 1 | 1 | 50% | de 10 a 11 dias |
| Restaurante sem forno reserva | 1 | 4 | 80% | de 14 a 18 dias |
| Festa com data marcada | 1 | 9 | 90% | de 18 a 25 dias |
| Oficina paga guarda cara do aparelho pronto | 3 | 1 | 25% | cerca de 8 dias |

A mesma oficina, com a mesma informação, dá quatro números honestos. O conflito entre "vocês enrolam" e "vocês são otimistas" muitas vezes é uma discussão sobre custos que ninguém disse em voz alta. Pergunte antes: **o que acontece se ficar pronto três dias antes? E três dias depois?**

```svg alt="Dois gráficos de custo em V assimétrico. Quando o atraso custa quatro vezes mais, o ponto mais baixo anda para a direita, de perto de 10 para perto de 14 dias" legenda="Cada linha é o custo médio de prometer aquele prazo, com as dez durações da aula. Ache o ponto mais baixo de cada uma. A informação sobre os consertos é a mesma; mudou só o preço do atraso."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><path d="M50 20V240H390" fill="none" stroke="#64748b" stroke-width="2"/><path d="M90 65L107 90L124 110L141 125L158 135L192 145L260 145L294 135L379 110" fill="none" stroke="#fb8b8b" stroke-width="4"/><path d="M90 194L107 198L124 200L141 200L158 198L192 190L260 166L294 150L379 110" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="132" cy="200" r="8" fill="#6aaeff" stroke="#e6edf3" stroke-width="2"/><circle cx="192" cy="145" r="8" fill="#fb8b8b" stroke="#e6edf3" stroke-width="2"/><path d="M132 208V240M192 153V240" stroke="#facc15" stroke-width="2" stroke-dasharray="4 5"/><g font-size="15" fill="#e6edf3"><text x="112" y="50" fill="#fb8b8b" font-weight="700">atraso custa 4, sobra custa 1</text><text x="208" y="214" fill="#6aaeff" font-weight="700">os dois custam 1</text></g><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="90" y="262">8</text><text x="132" y="262" fill="#facc15">10,5</text><text x="192" y="262" fill="#facc15">14</text><text x="260" y="262">18</text><text x="379" y="262">25</text><text x="220" y="286">prazo prometido, em dias</text></g><text x="44" y="16" font-size="15" fill="#a9b7c6">custo médio</text></svg>
```

Há um aviso ético dentro da fórmula. Os custos são de **quem**? Uma oficina que só conta o próprio custo tende a prometer cedo, porque o atraso dói na cliente. O teorema não corrige isso. Ele obriga a escrever $c_a$ e, ao escrever, alguém pergunta quem o paga.

## Como perguntar muda a faixa que se ouve
A pergunta comum é "qual o mínimo e o máximo, com 90% de certeza?". É também a que dá as piores faixas. Há alternativas testadas.

**Distribuir a chance por todas as possibilidades.** Uriel Haran, Don Moore e Carey Morewedge mostravam a escala inteira, dividida em pedaços, e pediam a chance de cada pedaço, somando 100%. Depois calculavam a faixa de 90%. No primeiro experimento, com 103 pessoas prevendo a temperatura de Pittsburgh um mês à frente, a faixa pedida diretamente acertou 74% e a construída acertou 88%. No segundo, com 116 pessoas, a diferença foi de 29% para 74% [@haran2010, p. 470-471]. O ganho veio de faixas mais inclusivas, e não de um centro melhor.

**Perguntar cada ponta em separado.** Em vez de um par, duas perguntas: "que prazo tem só 5% de chance de ser batido para menos?" e "que prazo tem só 5% de chance de ser estourado?". O ganho relatado por Soll e Klayman foi modesto, segundo Haran e colegas, e no experimento deles as duas pontas acertaram os mesmos 74% da faixa direta [@haran2010, p. 468-470].

**Fixar a faixa e perguntar a chance.** O grupo da Simula relata um experimento próprio em que trocar "dê a faixa de 90%" por "qual a chance de ficar entre metade e o dobro?" removeu o excesso de confiança [@jorgensen2004, p. 17]. O artigo apresenta isso como caminho a testar em situação real, e não como receita pronta.

Um roteiro de quinze minutos, montado pela aula com essas peças:

1. Comece pela pior ponta. "Conte como este conserto levaria 20 dias." Escreva as histórias antes de falar em número.
2. Desenhe a escala inteira em pedaços: até 5, de 6 a 8, de 9 a 12, de 13 a 17, de 18 a 25, mais de 25.
3. Cada pessoa distribui 20 feijões pelos pedaços, em silêncio. Cada feijão vale 5%.
4. Mostrem juntas. Pergunte a quem deixou zero no último pedaço: "nunca aconteceu, nem uma vez?".
5. Só então leia a faixa: tire os feijões das pontas até sobrar a chance que vocês querem declarar.
6. Compare com o registro. Se o registro discorda, quem quiser ficar com a faixa mais estreita escreve o motivo.

O passo 6 inverte o ônus. A história vence por padrão, e a exceção precisa de argumento.

::: limite Onde o método dos pedaços tem fronteira
Os experimentos de Haran e colegas usaram temperatura, uma grandeza que todo mundo conhece e que não reage à previsão. Prazo reage: a data prometida muda o trabalho. O desenho dos pedaços também influencia. Com o dobro de pedaços, a taxa de acerto observada foi menor, embora a diferença não tenha passado no critério estatístico do estudo ($p = 0{,}08$) [@haran2010, p. 471]. Não encontramos nesta busca um teste do método com prazos de software em projetos reais.
:::

## Nem toda chance tem a mesma base
Duas pessoas dizem "80%". Uma contou vinte casos. A outra sentiu. A porcentagem é idêntica e o valor dela, não. O guia do painel do clima usa **duas** escalas por causa disso: uma para a chance do acontecimento e outra para a confiança na própria afirmação, que depende da quantidade e da qualidade da evidência e de quanto as fontes concordam [@ipcc2010, p. 1-3]. Um plano pode fazer igual, com uma etiqueta curta.

| De onde veio a chance | Como dizer | O que fazer em seguida |
|---|---|---|
| Registro próprio, trabalho parecido | "9 dos últimos 10 consertos deste tipo" | Conferir o próximo |
| Registro de outra organização | "Em oficinas parecidas, 9 em 10; ainda não na nossa" | Começar o registro próprio |
| Várias pessoas, em separado | "Três de nós distribuímos os feijões; deu perto de 80%" | Guardar as faixas para contar depois |
| Uma pessoa, de cabeça | "Palpite da Zuleide, sem contagem" | Não assinar contrato com ele |
| Ninguém sabe | "Sem base para uma chance" | Gastar dois dias investigando |

A última linha é a mais difícil de escrever e a mais barata de todas. Um número inventado para preencher o campo entra na planilha, perde a etiqueta e, três reuniões depois, é citado como dado. A etiqueta precisa ficar **colada** ao número, na mesma célula. É a versão, para prazos, do cuidado que [aula:risco] pede com probabilidades.

A tabela também resolve uma briga frequente. Quem desconfia de faixas diz que "a porcentagem dá ar de ciência a um chute". Tem razão na quarta linha e não tem na primeira. O remédio é mostrar em qual linha se está, em vez de proibir o número ou fingir que ele veio de cima.

## Juntar as faixas de várias pessoas exige jogar as pontas para fora
Quatro pessoas dão quatro faixas. Tirar a média das pontas parece justo. Saemi Park e David Budescu reanalisaram dois conjuntos de dados e testaram várias receitas. A média quase não melhora a taxa de acerto. Quando todas as faixas são estreitas e giram em torno do lugar errado, a média é estreita e gira em torno do lugar errado.

A receita que melhor equilibrou acerto e largura foi a dos **quartis**: o primeiro quartil dos mínimos e o terceiro quartil dos máximos [@park2015, p. 130 e 134]. Em português de balcão: ponha os máximos em ordem e escolha um valor alto, sem ser o mais alto. Usar o menor mínimo e o maior máximo passa do ponto e gera faixas largas demais.

Os autores fazem a ressalva que evita o uso mecânico: a vantagem apareceu em dados com muito excesso de confiança. Com pessoas já quase calibradas, o quadro muda [@park2015, p. 140]. A ordem correta, portanto, é contar primeiro e escolher a receita depois.

E existe um custo social. Se a equipe conversa antes de escrever, as faixas ficam parecidas, e juntar quatro cópias não acrescenta informação. No estudo B da Simula, as equipes que discutiram acertaram 40%, contra 10% das pessoas sozinhas, porque a discussão subiu o valor provável, e não porque alargou a faixa [@jorgensen2004, p. 11]. Escrever sozinha e conversar depois aproveita as duas coisas.

## Dez faixas de 90% não somam uma faixa de 90%
Falta um cuidado para quem tem várias tarefas. O plano traz dez tarefas, cada uma com o seu máximo de 90%. Somar os dez máximos dá o máximo de 90% do conjunto?

Depende do que liga as tarefas. Se elas não se influenciam, é raro que todas vão mal juntas, e a soma dos máximos exagera. Se uma causa comum atinge todas, como a falta da mesma pessoa, elas vão mal ao mesmo tempo, e a soma dos máximos fica perto da verdade. A conta para tarefas em sequência está em [aula:pert], e o lugar de guardar a diferença, em [aula:buffer].

Para a **conferência**, a ligação entre tarefas engana de outro jeito. Se as dez faixas vieram da mesma semana, do mesmo projeto e da mesma pessoa doente, você não tem dez casos. Tem um caso contado dez vezes. A chance de 0,0016 da parte anterior supõe consertos que não se influenciam. Com uma causa comum, cinco estouros em dez são bem menos surpreendentes. Por isso a folha de conferência deve juntar trabalhos de meses e clientes diferentes, e a causa que se repete vai para uma coluna própria.

## A faixa tem prazo de validade
Uma faixa descreve o que se sabia no dia em que foi dita. O conserto de 6 a 17 dias, no décimo dia, sem a peça, já não é uma faixa de 6 a 17. Pense no que o registro diz agora: entre os consertos que chegaram ao décimo dia sem terminar, quantos acabaram até o dia 17?

Use as dez durações da aula. No começo, 9 de 10 terminam até o dia 18. Passados dez dias sem terminar, sobram as durações 11, 12, 14, 18 e 25. Dessas cinco, quatro terminam até o dia 18: a chance caiu de 90% para 80%. Passados catorze dias, sobram 18 e 25: caiu para 50%. Ninguém trabalhou mal nesse intervalo. **O tempo que passou sem o fim já é informação**, e ela quase sempre vai na mesma direção.

Daí sai o campo "aviso" da frase. Marque a data de rever a faixa **antes** de precisar dela, em algum ponto entre o valor provável e o máximo. A conversa do décimo dia, com opções na mão, é outra conversa que a do dia 17. Como conduzi-la é o assunto de [aula:renegociar].

## O que a lei brasileira pede do orçamento
O caso da cooperativa é uma relação de consumo, e aí a faixa encontra a lei. O Código de Defesa do Consumidor obriga quem presta serviço a entregar orçamento prévio com o valor da mão de obra e dos materiais, as condições de pagamento e **as datas de início e término** (art. 40). O valor orçado vale por dez dias, salvo acordo diferente (§ 1º), e o orçamento aprovado obriga as duas partes e só muda por negociação (§ 2º). Entre as práticas abusivas está deixar de estipular prazo para cumprir a obrigação (art. 39, XII, incluído pela Lei 9.008/1995) [@cdc1990].

A leitura prudente, que é da aula e não de um tribunal: a faixa informa, e a lei quer também um término. As duas cabem na mesma folha. "Término até o dia 17; costuma ficar pronto perto do dia 8" dá a data que obriga e a informação que ajuda. Uma faixa usada para fugir da data de término caminha na direção contrária da lei. Para contratos de verdade, consulte uma advogada; regras de setor e decisões de tribunal mudam o caso.

## Denver: como é uma faixa que merece o nome
Vale ver a coisa funcionando. No experimento de Murphy e Winkler, dois previsores do serviço meteorológico deram, de cada vez, uma faixa de 50% e uma de 75%. Não diziam "50%" de cabeça. Respondiam a cinco perguntas de aposta equilibrada: primeiro a temperatura em que apostariam igual para cima e para baixo, depois o meio de cada metade, e assim por diante [@murphy1974, p. 12-13].

Foram 132 previsões. As faixas de 50% contiveram a temperatura em 45,5% das vezes, e as de 75%, em 73,5%. E eram úteis: a faixa média de 50% tinha 6,2 graus Fahrenheit, contra 14,8 da faixa tirada só do histórico do mês [@murphy1974, p. 23 e 26]. Saber o que está no céu hoje cortou a largura para menos da metade, sem quebrar a promessa.

| Ingrediente em Denver | Existe na sua equipe? |
|---|---|
| Pergunta sempre igual | Raramente; cada projeto é medido de um jeito |
| Resposta em um dia | Meses depois, quando a premissa já foi esquecida |
| Resultado que ninguém discute | "Pronto" costuma ser negociado |
| Previsão que não muda o tempo | A data prometida muda o trabalho |
| Nenhum prêmio por parecer segura | Existe, e é grande |

São dois previsores, em uma cidade, no começo dos anos 1970: não é um retrato da profissão. O valor do caso está em provar que a calibração é possível para gente comum com preparo, e em mostrar de que ela se alimenta. A equipe não consegue os cinco ingredientes para um projeto de um ano. Consegue para as tarefas de duas semanas dentro dele.

## A folha que sustenta a palavra
Este é o modelo preenchido que a cooperativa poderia pregar na parede. Os dados são os da aula, mais duas linhas novas inventadas.

| Nº | Item | Dito em | Mín. | Máx. | Chance | Levou | Dentro? | Levou ÷ máx. |
|---|---|---|---|---|---|---|---|---|
| 8 | Televisão | 03/11 | 5 | 7 | 90% | 12 | não | 1,71 |
| 9 | Liquidificador | 05/11 | 3 | 6 | 90% | 5 | sim | 0,83 |
| 10 | Máquina de costura | 09/11 | 7 | 10 | 90% | 14 | não | 1,40 |
| 11 | Forno | 24/11 | 6 | 17 | 80% | 10 | sim | 0,59 |
| 12 | Batedeira | 27/11 | 3 | 9 | 80% | 9 | sim | 1,00 |

Quatro regras mantêm a folha viva. A linha é escrita **antes** e nunca apagada. Ninguém tem o nome ao lado do erro; o que se julga é a regra da casa. Entram também os cancelados e os desistentes, marcados, porque sumir com eles melhora a conta sem melhorar o trabalho. E há uma data para reler: a cada dez linhas novas, recalcular o fator com as vinte mais recentes.

# quebre
## O achado mais incômodo é que quase ninguém tem o registro
A troca de contagens da primeira passada supõe que existam dez durações anotadas. O grupo da Simula foi atrás de projetos em que as faixas pudessem ser conferidas. Examinou mais de 100 projetos de 6 organizações. Cerca de 30% usavam faixas por atividade. Só **3** tinham registrado o esforço real com a mesma divisão de tarefas da estimativa, e mesmo nesses foi preciso juntar e separar dados [@jorgensen2004, p. 7].

Nos três, a faixa queria dizer "muito improvável ficar fora". Os acertos foram 33%, 44% e 21%, em 49 atividades. Para incluir cerca de 90% dos resultados, um dos projetos precisaria de faixas com largura média de 3,0 vezes o valor provável; as que deu tinham 0,35 [@jorgensen2004, p. 7-8].

Três projetos são pouco para dizer "a indústria acerta um terço". O que se sustenta é a ligação entre os dois números. Quem não registra não descobre, e quem não descobre não muda. A paz de quem nunca foi conferida é parecida, por fora, com a de quem acerta.

Fora do software o padrão se repete com amostra muito maior. Itzhak Ben-David, John Graham e Campbell Harvey pediram a diretores financeiros faixas de 80% para o retorno do mercado de ações, durante dez anos. São mais de 13.300 distribuições. O resultado caiu dentro em 36% das vezes [@bendavid2010].

## A medicina encontrou o mesmo erro onde ele mais dói
Nicholas Christakis e Elizabeth Lamont acompanharam 468 pacientes em fim de vida, em cinco serviços de Chicago. No encaminhamento, 343 médicos disseram quanto tempo cada pessoa ainda viveria. A mediana real foi de 24 dias. Só 20% das previsões ficaram a até um terço do tempo real; 63% foram otimistas e 17%, pessimistas. Na média das razões, o previsto foi 5,3 vezes o vivido [@christakis2000].

Três detalhes servem a quem estima prazos. O erro tinha **lado**. Quem estava no quarto mais experiente errou menos, o que contraria a leitura de que experiência nunca ajuda. E quanto mais longa a relação entre médico e paciente, **maior** a chance de errar [@christakis2000]. Gostar de alguém, ou de um projeto, parece atrapalhar a conta. Esta última frase é leitura da aula; o estudo mostra a associação, e não a causa.

Os autores tratam a consequência com seriedade: a previsão otimista demais pode atrasar o cuidado de que a pessoa precisava [@christakis2000]. Troque de escala e a lição continua. A faixa errada não é um deslize de planilha para quem marcou a festa, a cirurgia ou a mudança em cima dela. O estudo mediu valores únicos, e não faixas, em um país e nos anos 1990.

## Pôr o histórico na mesa mudou a ponta errada
A cooperativa resolveu tudo multiplicando pelo registro. Um experimento mostra por que ela fez bem em **multiplicar**, em vez de só "lembrar do passado na hora de estimar".

Jørgensen e Moløkken dividiram ao acaso 19 equipes de uma empresa norueguesa. Todas estimaram o mesmo sistema web. Nove delas, antes de dar o mínimo e o máximo, preencheram uma tabela com os erros de projetos parecidos da própria empresa. O mínimo mudou: subiu, em média, de 71% para 88% do valor provável. O máximo **não** mudou: 150% nas equipes sem histórico, 146% nas que tinham acabado de escrevê-lo. Seis das nove ficaram longe do máximo que o próprio histórico pedia [@jorgensenmolokken2004, p. 6-8].

Leia de novo, porque é estranho. As pessoas escreveram com a própria mão que muitos projetos passavam do dobro. Em seguida, declararam máximo de 125%. Os autores sugerem três motivos: medo de parecer incompetente, a crença de que "nós somos melhores que a média" e dificuldade em transformar uma tabela em limite [@jorgensenmolokken2004, p. 9].

A amostra é pequena, a estimativa levou pouco mais de uma hora e ninguém executou o projeto. O achado, mesmo assim, orienta o desenho do processo: a passagem do histórico para o máximo deve ser **uma conta feita por regra**, com alguém encarregado de pedir a justificativa de cada desvio. É o passo 6 do roteiro.

## Resposta rápida, sozinha, também não ensinou
O remédio que todo mundo receita é retorno: estime, veja o resultado, melhore. Tanja Gruschke e Magne Jørgensen testaram. Cinco estudantes fizeram de 14 a 18 tarefas cada, e dez profissionais fizeram 5, com o resultado mostrado após cada uma. A maioria começou confiante demais e assim continuou [@gruschke2007, p. 1].

Entre os estudantes, nas cinco primeiras tarefas, a faixa mais estreita acertou 16% com 50% de confiança; nas cinco últimas, 8% com 43% [@gruschke2007, p. 9]. As entrevistas contam o resto. Um estouro de cinco minutos era contado como acerto. Um estouro enorme era "caso à parte" [@gruschke2007, p. 14]. É o mesmo gesto de tirar os casos ruins do histórico, feito em silêncio e em tempo real.

Quem melhorou tinha uma estratégia explícita: comparar a taxa de acerto acumulada com a confiança declarada e ajustar. Os autores tratam isso como condição importante, e não suficiente [@gruschke2007, p. 1]. São quinze pessoas. A direção combina com um estudo muito maior de outro campo: em um torneio de previsões geopolíticas com milhares de respostas, um treino de menos de uma hora em raciocínio probabilístico melhorou a precisão de 6% a 11% em relação ao grupo sem treino, durante quatro anos [@chang2016]. Regra ensinada mais prática conferida funcionou. Prática sem regra, não.

## O mercado compra a faixa errada, com os olhos abertos
Se faixas estreitas demais dão tanto prejuízo, por que sobrevivem? Porque são premiadas.

No estudo D, 37 profissionais de uma organização norueguesa, todos com alguma experiência de gestão, compararam duas pessoas fictícias. As duas declaravam 90% e davam o mesmo valor provável. Uma dava faixas estreitas e acertava 3 em 5. A outra dava faixas largas e acertava 4 em 5. Os resultados estavam na tabela, à vista. **Trinta e cinco dos 37** preferiram a primeira [@jorgensen2004, p. 14-16]. Uma pessoa entrevistada explicou o próprio comportamento: uma faixa muito larga seria lida como falta total de competência.

Anos depois, 236 profissionais da Polônia, da Romênia e da Ucrânia viram quatro estimativas do mesmo projeto. A tabela resume as respostas [@jorgensen2015, p. 7-9].

| Quem disse | Mais competente | Menos competente |
|---|---|---|
| "1.020 horas" | 6% | 31% |
| "1.000 horas" | 11% | 13% |
| "entre 900 e 1.100" | 74% | 1% |
| "entre 500 e 1.500" | 9% | 55% |

Metade foi informada de que o projeto levou 800 horas; a outra metade, 1.200. Os dois valores ficam **fora** da faixa estreita e dentro da larga. Mesmo assim, 69% e 55% apontaram a estreita como a mais precisa [@jorgensen2015, p. 9].

Há uma boa notícia escondida ali. A faixa moderada venceu o número redondo e venceu o número com falsa precisão. As pessoas querem faixa. Rejeitam a que parece desistência. Isso combina com a experiência de Yaniv e Foster sobre o número de países da ONU: a resposta certa era 159, e 90% preferiram "de 140 a 150", que erra, a "de 50 a 300", que acerta [@yaniv1997, p. 22].

## Quatro explicações para o mesmo erro, e o que cada uma manda fazer
O fato, faixas estreitas demais, é bem estabelecido. A causa não é. As quatro candidatas abaixo não se excluem, mas pedem remédios diferentes.

| Explicação | Quem defende | O que ela prevê | Remédio |
|---|---|---|---|
| Amostra ingênua | Juslin, Winman e Hansson | A pessoa descreve bem os poucos casos que lembrou e os toma como o mundo inteiro [@juslin2007] | Trazer mais casos, de fora da memória |
| Conversa | Yaniv e Foster | Larguras parecidas, seja qual for a confiança pedida, porque o objetivo é informar [@yaniv1997, p. 30-31] | Separar a faixa para decidir da faixa para conversar |
| Incentivo | Jørgensen, Teigen e Moløkken | Faixas piores onde há plateia e prêmio por parecer capaz [@jorgensen2004, p. 18-19] | Premiar a coleção conferida |
| Medida | Langnickel e Zeisberger | Parte do "excesso" vem da tarefa: a pessoa não acredita no 90% que lhe pediram para escrever [@langnickel2016] | Perguntar quanta confiança ela tem na faixa que deu |

A quarta merece atenção de quem gosta de apontar o defeito alheio. Se peço uma faixa de 90% e você me dá a que lhe parece natural, eu anoto "90%" e conto 45%. Se eu perguntasse, talvez você dissesse "uns 60%". O erro continua existindo e encolhe. Os autores encontraram, com a medida alternativa, excesso de confiança moderado e coerente, pouco ligado à medida tradicional [@langnickel2016]. Desse artigo lemos o resumo.

Um teste barato para a sua equipe: na próxima estimativa, peça a faixa sem falar em porcentagem. Depois pergunte "de dez trabalhos como este, quantos cairiam aí dentro?". Se a resposta for 6, a equipe sabia. O problema estava no formulário.

## A Nasa escreveu "70%" em norma, e ainda é difícil dizer se funcionou
Desde 2009, a Nasa exige que os grandes projetos sejam orçados com **70% de confiança conjunta** em custo e cronograma: a chance de cumprir os dois ao mesmo tempo, calculada por simulação. O projeto recebe dinheiro para o nível de 50%, e a diferença fica guardada na diretoria da missão [@nasaoig2015, p. 4-6]. É a versão mais séria que encontramos da frase da padeira, com bilhões de dólares ao lado.

**O resultado contado pela auditoria.** Em 2015, o inspetor-geral da agência examinou os 22 projetos com a análise feita. Dez tinham sido lançados. Quatro custaram menos que o previsto, um ficou no valor e cinco passaram; dois desses passaram de 10%. Na década anterior à regra, 85% dos projetos tinham estourado, em média 53% [@nasaoig2015, p. 9-10].

**O que a conta permite.** Cinco em dez dentro do custo, para uma promessa de pelo menos 70%. Se a promessa fosse exata, cinco acertos ou menos apareceriam em 15% das vezes. Não dá para acusar a regra nem para absolvê-la. A própria auditoria pede cautela: a amostra é pequena, os primeiros projetos eram em geral menores, e três das previsões foram feitas já no recomeço de projetos que tinham estourado o plano original [@nasaoig2015, p. 9 e 11].

**O que veio depois.** Em 2020, o escritório de contas do Congresso relatou crescimento de custo de cerca de 31% na carteira e atraso médio de 12 meses nos lançamentos, no terceiro ano seguido de piora do custo [@gao2020, p. ii]. Em 2026, o mesmo escritório informou que uma única nave, a Orion, respondia por quase 75% do estouro acumulado da carteira atual [@gao2026]. Um número de carteira pode ser dominado por um só caso, e a contagem de acertos não enxerga o tamanho do erro. É mais um motivo para usar a nota, que cobra os dias fora, junto com a contagem.

**O que a auditoria viu por dentro** interessa mais que o placar:

- Alguns projetos escolhiam primeiro o valor desejado e ajustavam a confiança para caber nele [@nasaoig2015, p. 13]. A conta virou carimbo.
- Riscos de fora ficavam de fora. Um satélite, o OCO-2, dependia de um foguete que já tinha falhado com o antecessor. O risco não entrou no modelo, o foguete falhou em outra missão, e o custo subiu de US\$ 350 milhões para US\$ 468 milhões, com dois anos de atraso previsto [@nasaoig2015, p. 17].
- Equipes subestimavam a própria chance de erro e relatavam menos riscos do que havia [@nasaoig2015, p. 16].

**E um caso em que o método aprendeu.** O satélite ICESat-2 estimou em 2012 um lançamento em fevereiro de 2017 com 70% de confiança. Um ano depois, já planejava julho de 2017. A equipe trocou as incertezas opinadas por outras baseadas no desempenho passado do próprio projeto. A nova conta, de 2014, deu agosto de 2018; quando o artigo foi escrito, o lançamento estava marcado para 15 de setembro de 2018 [@krygiel2018, p. 1]. Quem conta a história é funcionário do projeto, e um acerto não prova o método. A ordem dos fatos é a mesma da oficina: conferir, corrigir com o registro, prometer de novo.

## O leque da inflação brasileira passou por essa conferência
O Banco Central do Brasil publica há mais de vinte anos um leque: a projeção de inflação com faixas de probabilidade em volta. É uma instituição que assina faixas em público, e isso permite que qualquer pessoa as confira. Duas pesquisas fizeram isso.

Malte Knüppel e Guido Schultefrankenfeld, do banco central alemão, compararam quatro bancos centrais. Para o brasileiro, encontraram faixas confiantes demais em todos os horizontes, menos no de um trimestre, em que eram largas demais. Só esse desvio, o de um trimestre, foi estatisticamente significativo [@knuppel2018, p. 17]. E as faixas do banco foram mais precisas que as de um modelo simples de comparação em todos os horizontes [@knuppel2018, p. 22].

Felipe Musa, em dissertação na PUC-Rio, usou os dados de 1999 a 2024. Encontrou deterioração conforme o horizonte cresce, com a calibração rejeitada nos horizontes de seis e de oito trimestres [@musa2025, p. 24-25].

As duas conclusões parecem dizer a mesma coisa, e há uma diferença que a oficina reconhece. No trabalho de Musa, a inflação real cai com frequência na parte de **cima** do leque. Isso é um erro de centro: a faixa está no lugar errado. Alargar resolveria a contagem e deixaria o erro. Na cooperativa também: cinco estouros, todos para cima. Se a faixa fosse só estreita, os erros se dividiriam entre os dois lados; cinco em cinco do mesmo lado aconteceria por acaso em 3% das vezes. **Antes de alargar, olhe para que lado se erra.** Erro para os dois lados pede largura. Erro para um lado só pede mudar o centro, e a causa costuma ser algo que o plano esquece sempre.

Conferir um banco central não é acusá-lo. A instituição que publica a faixa e o resultado aceita ser corrigida. A maioria dos planos que circulam em empresas não corre esse risco.

## "Se eu mostrar dúvida, perco a confiança": o que foi medido
Este é o argumento mais ouvido contra a faixa. Anne Marthe van der Bles e colegas, de Cambridge, fizeram cinco experimentos, um deles na página de notícias da BBC, com 5.780 pessoas ao todo. Mostraram fatos com e sem incerteza, em números ou em palavras. As pessoas perceberam a dúvida. A confiança no número caiu pouco, e a queda veio principalmente da forma verbal, como "pode ser um pouco mais ou menos" [@vanderbles2020].

No primeiro experimento, com 1.122 pessoas, a versão em palavras derrubou a confiança em cerca de um ponto em uma escala de sete; a versão em faixa numérica não teve diferença significativa em relação ao número sozinho [@vanderbles2020]. O remédio para o medo de parecer insegura é ser **mais** precisa sobre a dúvida, e não menos.

Duas ressalvas. O estudo trata de fatos atuais, como o número de desempregados, e não de promessas. E ninguém ali tinha dinheiro no resultado. Compare com o estudo D, em que gestores puniram a faixa larga. O que muda entre os dois é o papel de quem ouve: um leitor de notícia quer saber; quem contrata quer também escolher quem parece capaz.

## A chefe que apagou a faixa por carinho
Marilda coordena o restauro de filmes no arquivo de uma televisão pública, fictício. Amanhã ela pede ao comitê o lugar de julho na fila do laboratório. O slide diz: "de 9 a 15 semanas; foi assim em 16 dos últimos 20 restauros". Às sete da noite, a chefe dela, Tarsila, devolve o arquivo com uma mudança. Agora se lê: "12 semanas".

O recado que veio junto é afetuoso: "Tirei a faixa. Não quero que te vejam insegura. Eles gostam de quem sabe".

Tarsila não está escondendo nada por mal. Há três anos ela viu uma colega ser interrompida por dizer "depende", e nunca mais lhe deram um projeto grande. Está protegendo alguém de quem gosta. O comitê também tem a sua razão: precisa encaixar cinco pedidos em um laboratório só, e uma data cabe melhor em um calendário do que uma faixa.

Marilda volta à lista dos 20 restauros. Em 12 semanas ou menos, terminaram 9. O slide protegido falharia em 11 de cada 20 casos, com o nome dela embaixo. **A proteção tirou a dúvida do slide e a deixou com Marilda.**

### Antes de responder, o que se sabe
O medo de Tarsila tem uma parte verdadeira. Celia Gaertig e Joseph Simmons fizeram onze estudos com 4.806 participantes. Conselheiros confiantes foram mais bem avaliados do que os que diziam não ter certeza. Só que a dúvida em forma de faixa, de chance em número ou de "mais provável que" **não** foi rejeitada, e, na escolha direta entre dois conselheiros, as pessoas preferiram o que trazia o conselho incerto [@gaertig2018]. Mais tarde, em doze estudos com 17.615 pessoas, acrescentar uma faixa ao palpite deixou o conselho igual ou mais seguido em quase todos [@gaertig2023].

Dá para usar isso com um limite. Lemos os dois resumos. Os palpites eram sobre jogos, preferências e números públicos, e ninguém ali disputava o laboratório com um colega. O estudo D, em que gestores puniram a faixa larga, continua de pé. O que os trabalhos separam é útil assim mesmo: hesitar com a voz derruba quem fala; dizer a faixa com firmeza, em geral, não.

### Três respostas possíveis a um favor
Aceitar as 12 semanas mantém a paz com Tarsila e passa uma promessa ruim adiante. Recolocar a faixa sem avisar, na hora, humilha quem quis ajudar. A terceira exige um telefonema às oito da noite.

"Tarsila, obrigada por pensar em mim. Se eu disser 12, erro em 11 de cada 20 vezes, e aí vão me achar insegura com razão. Posso ficar com a faixa e mudar o jeito de dizer? A primeira frase seria: 'Peço julho. O filme sai entre 9 e 15 semanas, e no fim da quarta eu digo em que metade estamos'."

Tarsila pensa e acrescenta algo bom: "Diga também o que o laboratório faz se você acabar em 9". As duas ensaiam em voz alta. A palavra "acho" sai. O 15 fica. A ordem de uma resposta curta, com a data na frente, está em [aula:piramide].

**O preço da escolha.** Um membro do comitê anotou o 15 e deu julho a um restauro menor. O de Marilda ficou para agosto. Ela não sabe se o 12 teria ganhado a vaga; é provável que sim. Tarsila precisou explicar, na reunião de chefias, por que a área dela agora "fala em faixa".

::: exercicio Uma edição bem-intencionada
Alguém que gosta de você tirou a incerteza do seu texto antes de uma apresentação. Escreva a mensagem que manda a essa pessoa, em até quatro frases, e a abertura da sua fala, com pedido, faixa e a data em que a faixa vai encolher.
:::
::: solucao
Mensagem: "Obrigada por cuidar disso. O número único acerta em 9 de cada 20 casos, e quem vai responder por ele sou eu. Proponho manter a faixa e tirar as palavras de hesitação. Você ouve a abertura comigo por cinco minutos?". Abertura: "Peço duas pessoas em março. O trabalho leva de 6 a 10 semanas, como em 8 dos 10 últimos. No dia 20, volto com a faixa pela metade".

**Correção, de 0 a 5.** Reconhece a intenção sem ironia (1). Mostra, com contagem, o que a edição causaria (1). Oferece uma saída que atende ao medo dela (1). O pedido vem antes da faixa (1). Há um dia para a faixa mudar, ligado a algo que se vai descobrir (1).
:::

**Um degrau acima.** Quem é principal combina a forma com o comitê antes que alguém precise de coragem: todo pedido traz faixa, contagem e data de revisão, e assim ninguém parece o único com dúvida. Uma diretora pergunta de onde Tarsila tirou o medo. A interrupção de três anos atrás aconteceu em uma reunião dela, e ninguém a corrigiu. Um gesto de dez segundos continua editando slides à noite, em áreas que ela não conhece.

## Depois do fato, a borda manda mais que a chance
Teigen, Erik Løhre e Sigrid Hohle mostraram outra peculiaridade de quem julga. Uma previsão em faixa é tratada como caixa. Tudo o que cai dentro, até na borda, é visto como acerto parecido. O que cai um pouco fora é erro, mesmo quando se explicou que a borda era arbitrária e correspondia, por exemplo, a 50% dos casos [@teigen2018, p. 318-319].

Para quem promete, a consequência é direta: a cliente vai guardar o 17 e esquecer o 80%. Escolha o máximo sabendo que ele será lido como promessa. E diga em voz alta, no dia, a frase que quase ninguém diz: "em dois de cada dez casos passa disso, e nesse caso eu aviso na quarta".

## Quando a faixa vira escudo
Toda boa ferramenta de honestidade pode ser usada para o contrário.

**A faixa que transfere risco.** "De 2 a 14 meses, sujeito a premissas" protege quem escreve. Quem recebe não consegue contratar, mudar de casa ou planejar um tratamento. O teste: quem recebeu a frase consegue decidir algo que não decidia antes?

**A calibração que vira nota de gente.** Assim que a taxa de acerto entra na avaliação individual, a melhor jogada é escolher tarefas previsíveis, empurrar o mínimo para baixo e o máximo para cima, ou esticar o trabalho até caber na faixa. O registro deixa de medir o mundo. Trabalho novo e difícil passa a ser recusado por quem mais precisava aprender com ele.

**A faixa que só desce.** A gerente recebe "de 10 a 18 semanas" e leva "10 semanas" para a diretoria. Isso não é erro de calibração. É a troca de estimativa por meta, assunto de [aula:estimativa]. A defesa é entregar a faixa por escrito, com as duas pontas na mesma linha, e pedir que a linha viaje inteira.

**A pessoa que paga pela franqueza.** Em uma equipe, quem primeiro disser "minha faixa é larga" pode perder a tarefa interessante. Se os estudos sobre preferência estiverem certos, o prejuízo é real. Pedir coragem individual é injusto. A mudança precisa vir de quem escolhe: pedir a coleção antes de comparar pessoas, e não premiar a menor faixa.

# agora
## Exercícios com solução
::: exercicio 1. Conferir uma promessa
Uma equipe declarou 80% de confiança em 20 faixas e acertou 14. Outra declarou 90% nas mesmas 20 e também acertou 14. Qual das promessas ficou difícil de sustentar?
:::
::: solucao
Se a chance fosse 80%, 14 acertos ou menos em 20 apareceriam em cerca de 20% das vezes. É compatível com a promessa. Se fosse 90%, apareceriam em 1,1% das vezes. A segunda ficou difícil de sustentar. As duas equipes trabalharam igual. A diferença está na palavra que cada uma usou. Note também o que **não** se pode concluir: que a primeira esteja calibrada. Com 14 em 20, chances verdadeiras de 50% a 85% continuam plausíveis.
:::

::: exercicio 2. Desmontar uma condição
"Entregamos em 30 dias, com 95% de certeza, se o cliente responder às dúvidas em dois dias." No último ano, o cliente respondeu em dois dias em 40% dos pedidos. Quando atrasou, a entrega em 30 dias aconteceu em 25% dos casos. Qual a chance que o cliente vai viver? O que você escreveria?
:::
::: solucao
$0{,}95 \times 0{,}40 + 0{,}25 \times 0{,}60 = 0{,}38 + 0{,}15 = 0{,}53$. Pouco mais da metade.

Uma frase melhor: "No ritmo do ano passado, cerca de metade dos pedidos sai em 30 dias. Quando as respostas chegam em dois dias, quase todos saem. Podemos marcar uma pessoa de cada lado para isso?". A condição deixou de ser uma cláusula e virou uma conversa sobre o que mais muda o resultado.
:::

::: exercicio 3. Escolher o ponto da faixa
Uma clínica vai trocar o sistema de agendamento. Cada dia de sobra custa R\$ 200 de aluguel do sistema antigo. Cada dia de atraso custa R\$ 1.800 em consultas remarcadas. A equipe tem uma distribuição confiável dos prazos. Que quantil ela deve prometer? O que muda se o custo do atraso cair sobre os pacientes e a clínica não o contar?
:::
::: solucao
$1.800/(1.800+200) = 0{,}90$. Prometa a data que cobre 90% dos casos.

Se a clínica só contar o que sai do próprio caixa, digamos R\$ 200 por dia de atraso, a fórmula devolve 50%. O cálculo continua correto e a decisão piora para quem depende da consulta. A solução precisa dizer de quem são os custos que entraram, e quem não estava na sala.
:::

::: exercicio 4. Provar que a contagem sozinha pode ser enganada
Mostre que, para qualquer confiança $1-\alpha$ com $\alpha$ racional, existe uma estratégia que não olha para o trabalho e atinge exatamente a cobertura prometida. Depois explique por que a nota do intervalo não é enganada por ela.
:::
::: solucao
Escreva $\alpha = a/b$ com inteiros $0<a<b$. Em cada bloco de $b$ previsões, dê em $b-a$ delas a faixa $[0, M]$, com $M$ maior que qualquer duração possível, e em $a$ delas uma faixa que não pode acertar, como $[-2,-1]$. A cobertura é $(b-a)/b = 1-\alpha$ em cada bloco, seja qual for o trabalho.

A nota média cobra $M$ de largura em $b-a$ casos. Nos outros $a$, cobra a largura 1 mais $\frac{2}{\alpha}(x+1)$. A média é $(1-\alpha)M + \alpha + 2(\bar x+1)$, em que $\bar x$ é a duração média desses casos. Ela cresce sem limite com $M$. A faixa que minimiza a nota esperada usa os quantis da distribuição, pelo teorema da parte anterior, e tem nota finita que não depende de $M$. A cobertura é uma restrição. Sem uma medida de largura, ela não distingue saber de fingir.
:::

::: exercicio 5. Achar a causa pelo lado do erro
Uma equipe tem 12 faixas. Oito acertaram, duas ficaram abaixo do mínimo e duas acima do máximo. Outra tem 12 faixas, oito acertos e quatro estouros acima do máximo. Que ajuste você proporia a cada uma?
:::
::: solucao
A primeira erra para os dois lados: a faixa é estreita, e o centro parece razoável. Multiplique a distância entre o valor provável e cada ponta por um fator tirado do registro. A segunda erra só para cima. Se os lados fossem iguais, quatro em quatro do mesmo lado aconteceria em 6% das vezes, somando cima só. É indício, e não prova. Investigue o que falta sempre no plano antes de alargar, e ajuste primeiro o máximo e o valor provável. Baixar o mínimo não ajudaria em nada: nenhum caso ficou perto dele.
:::

::: exercicio 6. Refazer a faixa no meio do caminho
Os últimos vinte cadastros de fornecedor levaram, em dias: 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 6, 6, 7, 8, 9, 12, 15, 20, 28 e 40. A equipe prometeu "até 12 dias, 8 em 10". O cadastro da Horta do Vale está no nono dia. O que ela diz hoje à fornecedora? E no décimo terceiro?
:::
::: solucao
No início, 16 dos 20 terminaram em até 12 dias: 80%, como prometido. No nono dia sem terminar, restam as durações acima de 9: 12, 15, 20, 28 e 40. Só uma em cinco acaba até o dia 12. A frase honesta mudou: "o mais provável é passar do dia 12; metade dos casos que chegaram até aqui acabou até o dia 20". O valor do meio entre os cinco é 20.

No décimo terceiro dia, restam 15, 20, 28 e 40. Com quatro casos, qualquer porcentagem é frágil, e o melhor é dizer a lista. O exercício mostra um padrão comum em durações com cauda longa: quanto mais se esperou, mais ainda falta. Ele também mostra por que o aviso deve sair no nono dia, e não no décimo segundo.
:::

## Um caso de qualificação: duas equipes e um edital
::: exercicio O caso
A Secretaria de Cultura da cidade fictícia de Boa Vereda vai contratar dez reformas de bibliotecas em sequência. Duas equipes entregaram o histórico de dez trabalhos parecidos, com faixas de 90% ditas antes. Todos os números são inventados.

| Equipe Azul: faixa e resultado | Equipe Verde: faixa e resultado |
|---|---|
| 8 a 12, levou 11 | 4 a 24, levou 11 |
| 5 a 7, levou 7 | 2 a 16, levou 7 |
| 10 a 14, levou 19 | 5 a 30, levou 19 |
| 3 a 5, levou 4 | 1 a 12, levou 4 |
| 12 a 16, levou 16 | 6 a 34, levou 16 |
| 6 a 9, levou 14 | 3 a 20, levou 14 |
| 4 a 6, levou 6 | 2 a 14, levou 6 |
| 9 a 12, levou 12 | 4 a 26, levou 12 |
| 7 a 10, levou 17 | 3 a 22, levou 17 |
| 5 a 8, levou 8 | 2 a 18, levou 8 |

As semanas reais são as mesmas, trabalho por trabalho. A secretária diz: "a Verde acertou tudo, contratem". O diretor financeiro diz: "a Azul trabalha com metade da folga, contratem". A coordenadora das bibliotecas lembra que cada semana de portas fechadas deixa duzentas crianças sem o lugar onde passam a tarde.

Recomende, em até duas páginas. Diga que conta fez, o que ela não responde, o que perguntaria às equipes e que cláusula poria no contrato.
:::

::: solucao Uma resposta defensável, comentada
**As contas.** A Azul acertou 7 em 10, com largura média de 3 semanas. A Verde acertou 10 em 10, com largura média de 18,4. Com $\alpha = 0{,}1$, a nota média da Azul é 37,0 e a da Verde, 18,4: a Verde ganha. Com $\alpha=0{,}5$, a Azul faz 9,8 e a Verde, 18,4: a Azul ganha. **O vencedor muda com o preço do estouro**, e esse preço é uma decisão da secretaria, e não um fato das equipes.

**O que está escondido.** Os trabalhos levaram o mesmo tempo. Nada nesses dados diz que uma equipe reforma mais depressa. Só se compara a forma de prometer. Um candidato que recomenda a Azul "por ser mais rápida" errou a leitura.

**O sinal mais interessante** está nos resultados da Azul: cinco dos dez terminaram exatamente no máximo. Duas histórias cabem. O máximo virou meta e o trabalho se esticou até ele, ou houve corte de qualidade na última semana para caber. As duas mandam perguntar, e nenhuma sai da tabela.

**Uma saída.** Corrigir a Azul com o registro dela. O nono menor valor de "levou ÷ máximo" é 1,56. Com o máximo multiplicado por ele, 9 em 10 caberiam, a largura média iria a 8,5 semanas e a nota com $\alpha=0{,}1$ cairia para 9,9, melhor que as duas originais. Esse número é otimista, porque o fator foi escolhido olhando os mesmos dez casos. Refazendo a conta com cada caso de fora do cálculo do próprio fator, com o oitavo de nove valores, a nota sobe para 18,6 e os acertos ficam em 8: empate com a Verde. Dez casos não sustentam mais que isso.

**A cláusula.** Data de término por biblioteca no quantil escolhido pela secretaria, aviso obrigatório quando metade do prazo passar, local provisório para as crianças pago por quem atrasar, e o registro aberto das dez obras para recalcular o fator depois da terceira.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Uso das medidas | Só conta acertos | Conta acertos e largura | Mostra que a escolha de $\alpha$ muda o vencedor |
| Leitura dos dados | Confunde faixa com velocidade | Nota que as durações são iguais | Vê os cinco casos no máximo e formula hipóteses rivais |
| Incerteza | Trata dez casos como prova | Diz que são poucos | Mede o otimismo do ajuste com casos deixados de fora |
| Quem paga | Só custo da obra | Cita as crianças | Põe o custo delas na conta ou no contrato |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Perguntar a chance por pedaços da escala melhora a cobertura das faixas de prazo em tarefas reais de software, em comparação com pedir mínimo e máximo?

**Método.** Duas ou três equipes. Para cada tarefa de até duas semanas, um sorteio decide qual formulário a pessoa usa. O sorteio é por tarefa, dentro de cada pessoa, para que cada uma seja comparada consigo. A análise e o critério de "pronto" são registrados antes.

**Dado.** Faixa de 80%, resultado, tamanho e tipo da tarefa, pessoa (em código). Medidas: acerto e nota do intervalo dividida pelo valor provável, para que tarefas grandes não dominem. Com 200 tarefas divididas ao meio, uma diferença de 50% para 70% de acerto tem boa chance de aparecer; uma de 5 pontos, não.

**Ameaças à validade.** Quem usa os dois formulários aprende com um e leva para o outro; Haran e colegas viram esse efeito passar do método de pedaços para a faixa comum [@haran2010, p. 467]. A pessoa pode esticar a tarefa até caber. Tarefas canceladas precisam ser contadas. E a presença da pesquisa já muda o comportamento.

**Ética.** Participação voluntária, resultado individual visto só pela própria pessoa, nada usado em avaliação de desempenho. Sem essas garantias, o dado também não presta.

# lembrar
## O que está em disputa
**A calibração se treina?** O experimento da Simula com profissionais diz que retorno sozinho não resolve [@gruschke2007]. O torneio de previsões diz que uma hora de treino ajudou durante anos [@chang2016]. As duas coisas podem ser verdade, porque diferem na regra ensinada, no número de previsões e no assunto. Falta o estudo que cruze os dois: treino curto, em equipes de software, com resultado acompanhado por um ano.

**É defeito da pessoa ou da pergunta?** Quem mede pela faixa de 90% encontra muito excesso. Quem pergunta a confiança depois encontra um excesso moderado [@langnickel2016]. A disputa importa porque a primeira leitura pede treinamento, e a segunda, um formulário novo.

**Faixa estreita é falha ou cortesia?** Para a psicologia clássica, é erro. Para Yaniv e Foster, é uma resposta sensata a um ouvinte que quer informação [@yaniv1997, p. 30]. Uma síntese possível, que é desta aula: a faixa estreita é razoável em conversa e perigosa em contrato. O erro está em levar a primeira para o segundo sem conferir.

## Perguntas ainda sem boa resposta
::: aberto Como avaliar poucas previsões de coisas diferentes?
Uma arquiteta dá quatro faixas grandes por ano, e nenhuma se parece com a outra. A contagem precisa de dezenas de casos. **Como investigar:** juntar faixas de muitas pessoas em um registro comum e modelar cada pessoa como desvio do grupo. **Dado:** previsões registradas antes, de várias organizações. **Ameaça:** quem aceita registrar é diferente de quem recusa.
:::

::: aberto Faixas dadas por máquina ajudam ou atrapalham quem decide?
Modelos de linguagem também dão faixas estreitas demais; [aula:ordemgrandeza] traz os números. Uma correção por predição conforme recuperou a cobertura em teste [@epstein2025, p. 1]. Do lado de quem decide, um ensaio aleatório encontrou mais acerto quando as pessoas recebiam conjuntos de respostas com garantia de cobertura do que com conjuntos de tamanho fixo [@cresswell2024, p. 1]. Eram tarefas de classificação, e não prazos. **Como investigar:** repetir com prazos, medindo também se a pessoa continua estimando por conta própria.
:::

::: aberto A faixa conferida muda quem é escolhido?
Os estudos de preferência mostram uma só tela, com pessoas fictícias. Jørgensen avisa que o efeito pode mudar quando quem escolhe conhece o contexto e a pessoa [@jorgensen2015, p. 8]. **Como investigar:** em contratações reais, sortear se a comissão vê o histórico de acertos ao lado da proposta. **Ameaça:** fornecedores passam a escolher o que registram.
:::

## O que faria a aula mudar de conclusão
Três achados pesariam. Um estudo grande, em projetos reais, em que faixas declaradas de 90% contivessem perto de 90% dos resultados: a correção pelo registro viraria exagero. Um experimento de campo em que mostrar a contagem de acertos reduzisse a confiança da cliente: a frase recomendada teria de mudar. E a prova de que equipes que registram faixas passam a esticar o trabalho até o máximo: o registro teria um custo que esta aula não contou.

## Para a segunda-feira
1. Pegue as dez últimas promessas com data. Conte quantas couberam. Não explique nenhuma ainda.
2. Olhe para que lado foram os erros. Um lado só pede investigar o que o plano esquece.
3. Escreva a próxima frase com os sete campos, incluindo a chance da condição.
4. Pergunte a quem vai receber: "o que custa mais, sobrar três dias ou faltar três?".
5. Diga a contagem crua, com o número de casos, no lugar da porcentagem.
6. Marque no calendário o dia de conferir. Sem essa data, os cinco passos anteriores duram uma semana.

## Quando não usar faixa
Há momentos em que a faixa atrapalha. Se a decisão é a mesma para qualquer valor plausível, um número redondo resolve. Se o trabalho cabe em um dia, faça-o. Se a data é fixa, como uma eleição, a pergunta útil é o que cabe até lá, e a incerteza passa para o escopo. E se ninguém tem base alguma, nem parecida, a resposta honesta é "ainda não sei; em duas semanas de investigação eu lhe dou uma faixa", que é o assunto de [aula:cone].
