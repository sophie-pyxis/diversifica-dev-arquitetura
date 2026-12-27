# ideia
## A pergunta útil é quanto custa mais uma semana, a partir de hoje
A conta curta multiplica uma perda por semanas. Ela funciona enquanto todas as semanas são iguais. Para o caso geral, vale separar duas coisas que costumam dividir o mesmo nome.

::: definicao Custo do atraso e custo de atraso
Seja $V(d)$ o valor do projeto quando a entrega acontece com $d$ semanas de atraso em relação à melhor data possível. O **custo acumulado do atraso** é o que já se perdeu:
$$ D(d) = V(0) - V(d) $$
O **custo de atraso** é a velocidade com que essa perda cresce, ou seja, o preço de mais uma semana a partir de onde você está:
$$ c(d) = D'(d) = -V'(d) $$
:::

O primeiro é um valor em reais. O segundo é um valor em reais **por semana**. A confusão entre os dois aparece em frases como "o custo de atraso é de 300 mil", que não dizem se a perda é total ou se repete todo mês. Joshua Arnold e Özlem Yüce, que levaram a ideia para uma empresa de transporte marítimo, também usam dois termos: a taxa por semana e o que se acumula enquanto o pedido espera [@arnoldyuce2013].

A definição tem três consequências.

**O passado não entra.** Se o projeto já perdeu doze semanas, $D(12)$ é história. A decisão de hoje usa $c(12)$, o preço da semana treze.

**O número depende de quando você pergunta.** Um sistema para a declaração de imposto de renda tem custo de atraso quase nulo em agosto e altíssimo em março.

**A data de comparação precisa ser possível.** $V(0)$ é o valor na melhor data que a equipe conseguiria cumprir, e não na data que alguém desejou. Comparar com uma data impossível fabrica um prejuízo que ninguém poderia evitar.

## Comprar algum dia e comprar hoje são duas decisões
O texto curto compara a perda de 12 semanas, 96, com o preço do alarme, 90. Essa conta responde a uma pergunta: **vale a pena ter o alarme?** Se ele fica em uso por mais de 11 semanas, a perda evitada cobre o preço.

A pergunta "compro hoje ou daqui a 12 semanas?" é outra, e nela o preço do alarme quase desaparece. Quem espera também paga os 90, só que depois. O que muda entre as duas datas é isto:

| O que a espera traz | No caso da câmara fria | Sinal |
|---|---|---|
| perda que continua | 12 semanas de 8, medidos: 96 | contra esperar |
| dinheiro parado por mais tempo | 90 a 12% ao ano, por 12 semanas: 2,3 | a favor |
| preço que pode cair | nada foi informado | a favor, se existir |
| informação que pode mudar a escolha | vale zero se ninguém disse qual é | a favor, se existir |
| equipe liberada para algo melhor | depende da fila de trabalho | a favor, se existir |

Chame essa tabela de **balança da espera**. Adiar custa 96 e devolve 2,3 em juros. As três últimas linhas são o único lugar onde pode morar um bom motivo para esperar. Quando alguém propõe adiar e não consegue preencher nenhuma delas, a proposta não é prudência. É uma despesa sem justificativa.

A separação também protege do erro oposto. Um projeto pode ter custo de atraso alto e ainda assim não valer a pena, quando o preço é maior do que tudo o que ele evita. Urgência não é valor.

## Seis parentes que moram na mesma planilha
| Nome | Pergunta que responde | Unidade |
|---|---|---|
| custo de atraso | quanto custa mais uma semana sem a entrega? | reais por semana |
| custo de não fazer | quanto custa ficar como está durante um período? | reais por período |
| custo de prolongar | quanto custa manter equipe, canteiro e contrato por mais tempo? | reais por semana |
| multa por atraso | quanto o contrato manda pagar? | reais, por regra |
| desconto | quanto vale hoje um dinheiro que chega depois? | percentual por período |
| custo de oportunidade | o que deixo de fazer ao escolher isto? | reais |

A terceira linha merece atenção, porque muita estatística famosa sobre atraso fala dela e não da primeira. Prolongar uma obra encarece a obra. Entregar tarde tira das pessoas o que a obra faria. São contas diferentes, e somam. Um relatório que mostra só o aumento do custo de construção esconde a parte maior.

A quarta engana de outro jeito. A multa é o que alguém combinou pagar, e raramente coincide com a perda. Uma equipe que só acompanha multas corre para o cliente que escreveu o melhor contrato, e não para o que mais sofre.

O desconto está em [aula:vpl]. O que fazer quando duas entregas disputam a mesma equipe está em [aula:wsjf].

## O direito chegou antes da gestão de produtos
Perguntar quanto vale o tempo perdido é um problema antigo dos tribunais. Quem deixou de receber algo na data certa precisa provar quanto isso valia. O nosso Código Civil divide a resposta em duas partes: o que a pessoa **efetivamente perdeu** e o que **razoavelmente deixou de lucrar** [@cc2002, art. 402]. O artigo seguinte põe um limite: só entram os prejuízos que são efeito direto e imediato do descumprimento [@cc2002, art. 403].

Leia de novo com a planilha na mão. A primeira parte é a perda medida em fatura. A segunda é a estimada, com um adjetivo que pesa: razoavelmente. E o limite do artigo 403 é a regra de contar só o que a solução evitaria. Os três cuidados da aula estão em dois artigos de lei.

O caso mais claro é o do apartamento que atrasa. O Superior Tribunal de Justiça decidiu, em um julgamento que orienta os demais, que passado o prazo do contrato, já com a tolerância, o prejuízo de quem comprou se presume. A pessoa não precisa provar que alugaria o imóvel. A indenização é mensal e usa como referência o aluguel de um imóvel parecido, até a entrega da posse [@stj996].

O tribunal construiu um custo de atraso completo:

| Peça | No julgamento | Em um projeto de tecnologia |
|---|---|---|
| unidade de tempo | mês | semana ou mês |
| preço de referência | aluguel de imóvel semelhante | quanto custaria alugar uma solução parecida |
| começo da contagem | fim do prazo, com a tolerância | primeira data realmente possível |
| fim da contagem | posse do imóvel | uso, e não a implantação |
| dúvida sobre o prejuízo | presumido | faixa, com a origem declarada |

A segunda linha é uma técnica que quase nenhuma equipe usa. Quando ninguém sabe quanto vale ter o sistema, pergunte **quanto custaria alugar algo equivalente por um mês**. Se existe um serviço de mercado, ele dá uma ordem de grandeza. A técnica tem um limite: o aluguel mede quanto o mercado cobra, e a pessoa pode ganhar mais ou menos do que isso.

A tese foi fixada em contratos de um programa habitacional público, e um caso concreto pede advocacia especializada. O que interessa aqui é a forma do raciocínio.

## Adiar, atrasar, parar e não fazer
Quatro verbos parecidos descrevem situações com responsáveis diferentes.

**Adiar** é uma escolha com data. Alguém decidiu começar depois.

**Atrasar** é o resultado de uma execução que não cumpriu a data.

**Parar** é começar e interromper. É o pior dos quatro para o caixa: o dinheiro já saiu, o benefício não veio e o que foi feito se estraga.

**Não fazer** é uma escolha sem data. Costuma se disfarçar de adiamento, renovado a cada orçamento.

O custo por semana pode ser igual nos quatro. O remédio muda. Quem adiou precisa de uma data para reabrir a decisão. Quem atrasou precisa rever estimativa e capacidade. Quem parou precisa decidir entre terminar e encerrar. E quem não vai fazer deveria dizer isso, porque a espera de uma resposta também cobra das pessoas que contavam com ela.

# imagine
A torneira acerta em três pontos. A perda é pequena a cada dia, ninguém recebe uma cobrança chamada "espera", e o total só aparece para quem soma.

Ela engana em dois. O primeiro é o ritmo. A água pinga sempre igual, e o armário não: ele incha devagar, depois mofa, depois cai. Uma perda pode correr em linha reta enquanto outra acelera ao lado dela, na mesma pia. Se você mede só a conta de água, vai achar que tem tempo.

O segundo é quem paga. Na sua casa, a pessoa que decide esperar é a mesma que paga a água. Em um prédio alugado, a dona adia o conserto e a inquilina paga a conta. É assim na maioria das organizações. A área que segura a aprovação não sente a perda, e a que sente não aprova. O custo de atraso não some nesse arranjo. Ele muda de bolso, e por isso some do relatório.

A imagem também esconde que às vezes o encanador bom só tem vaga na semana que vem. Esperar por ele pode ser melhor do que chamar o primeiro que atender. Isso é uma informação que chega com data marcada, e é diferente de "vamos ver".

# preveja
## Risco somado semana a semana passa do limite
A aula conta o risco da câmara como 2% por semana vezes 100 de prejuízo, ou 2 por semana. Em doze semanas, 24. É uma boa aproximação, e vale saber quando ela deixa de ser.

Se a câmara quebra, é consertada e pode quebrar de novo, a soma está certa em média. Se o desastre só acontece uma vez, como perder uma licença ou um cliente que não volta, cada semana só conta se as anteriores passaram sem problema.

::: teorema Risco que acontece no máximo uma vez
Se a chance por semana é $p$, sempre igual e independente das outras, a chance de o evento ocorrer em $n$ semanas é $1-(1-p)^n$, e é menor do que $np$ para $n \ge 2$.
:::

::: demonstracao
Escapar de todas as semanas tem chance $(1-p)^n$, e o evento é o complemento. Para a desigualdade, use indução. Com $n=2$, $(1-p)^2 = 1-2p+p^2 > 1-2p$. Se $(1-p)^n > 1-np$ e $np<1$, multiplique por $1-p>0$: $(1-p)^{n+1} > (1-np)(1-p) = 1-(n+1)p+np^2 > 1-(n+1)p$. Se $np \ge 1$, a afirmação é imediata, porque uma chance menor do que 1 não alcança $np$.
:::

| Semanas | Soma direta | Chance de verdade |
|---|---|---|
| 4 | 8% | 7,8% |
| 12 | 24% | 21,5% |
| 26 | 52% | 40,9% |
| 52 | 104% | 65,0% |

Até umas doze semanas, a soma direta serve. Em um ano, ela dá uma chance maior do que 100%. Quem apresenta esse número perde a sala, e com razão.

## A mente trata a espera como se fosse gratuita
Christopher Anderson reuniu pesquisas de várias áreas sobre por que as pessoas evitam decidir. Encontrou quatro efeitos aparentados: deixar a escolha para depois, preferir o que já existe, preferir o dano por omissão ao dano por ação, e deixar passar uma chance porque uma melhor já passou. O modelo dele junta contas de custo e benefício com arrependimento antecipado e dificuldade de escolher [@anderson2003].

O terceiro efeito explica muita reunião. Aprovar um projeto que dá errado tem dono. Adiar um projeto que daria certo não tem. A perda pode ser igual, e só a primeira aparece em uma avaliação de desempenho. Calcular o custo de atraso é um modo de dar às duas o mesmo tamanho na mesa.

## Uma preferência pequena pelo hoje pode adiar para sempre
Ted O'Donoghue e Matthew Rabin estudaram pessoas que precisam fazer uma tarefa uma vez e escolhem quando. O modelo dá um peso extra ao presente. Quando o custo vem na hora e o benefício vem depois, quem não percebe a própria inclinação adia; e uma inclinação pequena pode causar um prejuízo grande [@odonoghue1999]. Dá para ver isso no caso do alarme com uma conta de uma linha. O exemplo é nosso, simplificado a partir da ideia deles.

::: teorema O adiamento que se renova sozinho
Uma tarefa custa $K$ no dia em que é feita. Enquanto ela não é feita, perde-se $c$ por semana. A pessoa multiplica tudo o que está no futuro por $\beta$, entre 0 e 1, e acredita que fará a tarefa na semana seguinte. Se
$$ \beta < \frac{K}{K+c} $$
ela adia em toda semana, e nunca faz.
:::

::: demonstracao
Fazer agora pesa $K$. Deixar para a semana que vem pesa $\beta(c+K)$: a perda de uma semana mais o custo da tarefa, ambos no futuro. Ela adia quando $K > \beta(K+c)$, que é a condição do enunciado. Na semana seguinte, a comparação é idêntica, com os mesmos números. Logo ela adia de novo, e assim por diante.
:::

Para o alarme, $K=90$ e $c=8$, e o limite é $90/98 = 0{,}918$. Uma inclinação de pouco mais de 8% a favor do presente é suficiente para adiar por um ano inteiro, perder 416 e ainda achar, a cada semana, que a decisão foi razoável. Cada adiamento é pequeno. O erro está na sequência.

Troque "pessoa" por "trimestre fiscal" e você tem um retrato conhecido. O orçamento deste trimestre sente os 90. A perda é do trimestre que vem. A saída também vem do teorema: aumentar $c$ por fora, com uma data que cobra. Uma decisão adiada só deveria sair da reunião com dia para voltar e com alguém encarregado de trazer o total perdido até lá.

## "Quem chega primeiro ganha" é uma previsão fraca
A frase é usada para inflar qualquer custo de atraso. Peter Golder e Gerard Tellis examinaram cerca de 500 marcas em 50 categorias de produto, com pesquisa histórica, para incluir as que morreram. Quase metade das pioneiras fracassou. As empresas que lideravam cedo entraram, em média, 13 anos depois das pioneiras [@golder1993].

O estudo olha categorias inteiras, por décadas, nos mercados que os autores conseguiram reconstruir. Não diz que a sua entrega pode esperar 13 anos. Diz que "perderemos o mercado" precisa de um mecanismo: que cliente, que contrato, que data. Sem isso, a janela que fecha é um sentimento.

# rodar
## O mesmo atraso custa 3, 40 ou 7, conforme o que acontece no fim
A conta da cooperativa supõe que toda semana vale o mesmo. Quase nenhuma entrega funciona assim. Um sistema novo rende pouco no começo, enquanto as pessoas aprendem, e depois se estabiliza. Quando ele atrasa, que semanas somem: as fracas do começo ou as fortes do fim?

A resposta depende de um detalhe que raramente aparece na proposta: **o que encerra a vida do sistema.** Há três relógios possíveis.

::: teorema Três relógios
Um sistema gera ganho por semana e é entregue com $d$ semanas de atraso.

**Relógio do calendário.** O ganho depende da data, e não da idade do sistema: $g(t)$ é a perda que ele evitaria na semana $t$. O atraso custa as primeiras semanas:
$$ \int_0^d g(t)\,dt $$

**Janela fixa.** O ganho depende da idade, $b(s)$, e tudo termina em uma data $H$ que não se move. O atraso custa as **últimas** semanas, as da idade madura:
$$ \int_{H-d}^{H} b(s)\,ds $$

**Vida deslocada.** O ganho depende da idade, e o sistema vive o mesmo tempo, começando depois. Com taxa $r$ por semana e valor presente $V$ na entrega, o atraso custa só o desconto:
$$ \left(1-e^{-rd}\right)V $$
:::

::: demonstracao
No primeiro caso, o sistema em dia evita $\int_0^T g$, e o atrasado evita $\int_d^T g$. A diferença é $\int_0^d g$.

No segundo, o sistema em dia chega a $H$ com idade $H$ e rende $\int_0^H b$. O atrasado chega a $H$ com idade $H-d$ e rende $\int_0^{H-d} b$. A diferença é $\int_{H-d}^{H} b$.

No terceiro, cada recebimento é o mesmo, $d$ semanas depois, e vale $e^{-rd}$ do que valia. O total passa de $V$ para $e^{-rd}V$.
:::

O resultado do meio contraria a intuição. "As primeiras semanas rendem pouco mesmo, então atrasar um mês não faz mal" é verdade no primeiro relógio e falso no segundo. Com data final marcada, quem atrasa um mês continua passando pelas semanas fracas do começo. O que ele perde é um mês da melhor fase.

Vamos comparar os três com a mesma curva de ganho: cresce por 26 semanas, fica em 10 por semana e dura dois anos. Os números são inventados.

Faça a linha de quatro semanas no papel:

- **Calendário.** Somem as quatro primeiras semanas, as fracas. O ganho sobe em linha reta até $10 \times 4/26 = 1{,}54$ por semana. A perda é a área do triângulo: $4 \times 1{,}54/2 = 3{,}1$.
- **Janela fixa.** Somem as quatro últimas, as cheias: $4 \times 10 = 40$.
- **Vida deslocada.** Nada some, tudo chega quatro semanas depois. A vida inteira do sistema vale hoje 802, com desconto de 0,22% por semana, cerca de 12% ao ano. Quatro semanas de desconto levam 0,876% disso: 7,0.

| Atraso, em semanas | Calendário | Janela fixa | Vida deslocada |
|---|---|---|---|
| 1 | 0,2 | 10,0 | 1,8 |
| 4 | 3,1 | 40,0 | 7,0 |
| 12 | 27,7 | 120,0 | 20,9 |
| 26 | 130,0 | 260,0 | 44,6 |

Leia a linha de quatro semanas: 3,1, 40,0 e 7,0. **O mesmo sistema, o mesmo atraso, e uma diferença de treze vezes.** Nenhuma das três contas está errada. Elas descrevem negócios diferentes.

```svg alt="Três cópias do mesmo gráfico de ganho semanal, que sobe por 26 semanas e fica estável. Na primeira, some um triângulo pequeno no começo, 3. Na segunda, some um bloco alto no fim, 40. Na terceira, a figura inteira desliza para a direita, e a perda é 7" legenda="O mesmo atraso de quatro semanas custa 3, 40 ou 7, conforme o que acontece no fim. A parte colorida é o que se perde. Na terceira figura nada some: tudo chega mais tarde, e só o desconto cobra. Valores da tabela acima, em milhares, inventados."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="20" y="28" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Perda que já corre no calendário</text><path d="M20 92L82 40H270V92Z" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><path d="M20 92L50 67V92Z" fill="#34d399"/><text x="388" y="66" font-size="22" fill="#34d399" text-anchor="end" font-weight="700">3</text><text x="388" y="86" font-size="15" fill="#a9b7c6" text-anchor="end">perdidos</text><text x="20" y="116" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">Fim com data marcada</text><path d="M20 180L82 128H270V180Z" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><rect x="240" y="128" width="30" height="52" fill="#fb8b8b"/><text x="388" y="154" font-size="22" fill="#fb8b8b" text-anchor="end" font-weight="700">40</text><text x="388" y="174" font-size="15" fill="#a9b7c6" text-anchor="end">perdidos</text><text x="20" y="204" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">A vida toda anda junto</text><path d="M20 268L82 216H270V268Z" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><path d="M50 268L112 216H300V268" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="7 5"/><text x="388" y="242" font-size="22" fill="#6aaeff" text-anchor="end" font-weight="700">7</text><text x="388" y="262" font-size="15" fill="#a9b7c6" text-anchor="end">perdidos</text><text x="20" y="296" font-size="15" fill="#a9b7c6" text-anchor="start">Cada figura: ganho por semana ao longo de dois anos.</text></svg>
```

Como saber qual relógio é o seu? Procure o que faria o sistema ser desligado.

| Se o fim vem de | Relógio | Exemplo |
|---|---|---|
| uma perda que já corre hoje, com ou sem projeto | calendário | peixe estragado, multa mensal, retrabalho |
| patente, concessão, contrato, safra, eleição, fim do ano letivo | janela fixa | remédio com patente, campanha, sistema de matrícula |
| desgaste próprio, troca de tecnologia pela idade | vida deslocada | ferramenta interna que dura cinco anos a partir da entrega |

Muitos projetos têm dois relógios. Um sistema de matrícula perde pelo calendário nos dias de fila e pela janela fixa quando o ano letivo acaba. Some as parcelas, sem contar a mesma semana duas vezes.

## A forma da perda vem antes do valor
Os relógios dizem quais semanas se perdem. Falta dizer como a perda se acumula, e cinco formas cobrem a maior parte dos casos. A equipe da empresa de transporte marítimo trabalhou com quatro parecidas: ciclo curto com pico afetado pelo atraso, ciclo longo com pico afetado, ciclo longo com pico intacto e prazo externo. A terceira era a mais comum lá, porque a maioria dos pedidos automatizava ou melhorava algo que continuaria existindo [@arnoldyuce2013].

```svg alt="Cinco curvas pequenas de perda acumulada: uma reta, um degrau, uma linha no zero que depois sobe, uma curva que sobe rápido e satura, e uma curva que acelera" legenda="Antes de estimar o valor, escolha a forma. A inclinação da curva no ponto em que você está é o custo de esperar mais uma semana. Na quarta forma, ela é alta no começo e quase zero depois."
<svg viewBox="0 0 400 328" font-family="system-ui"><rect width="400" height="328" fill="#0f1419"/><g transform="translate(14 16)"><path d="M0 0V50H100" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M0 50L96 6" fill="none" stroke="#6aaeff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" /></g><text x="130" y="36" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Constante</text><text x="130" y="57" font-size="15" fill="#e6edf3" text-anchor="start">a perda se repete toda semana</text><g transform="translate(14 74)"><path d="M0 0V50H100" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M0 50H48V22H96" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" /></g><text x="130" y="94" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">Degrau</text><text x="130" y="115" font-size="15" fill="#e6edf3" text-anchor="start">uma data cobra de uma vez</text><g transform="translate(14 132)"><path d="M0 0V50H100" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M0 50H56L96 10" fill="none" stroke="#facc15" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" /></g><text x="130" y="152" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">Zero e depois rampa</text><text x="130" y="173" font-size="15" fill="#e6edf3" text-anchor="start">há folga, e ela acaba</text><g transform="translate(14 190)"><path d="M0 0V50H100" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M0 50C10 20 30 8 50 6H96" fill="none" stroke="#c084fc" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" /></g><text x="130" y="210" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">Janela que fecha</text><text x="130" y="231" font-size="15" fill="#e6edf3" text-anchor="start">quase tudo se perde logo</text><g transform="translate(14 248)"><path d="M0 0V50H100" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M0 50C46 48 74 34 96 4" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" /></g><text x="130" y="268" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Acelera</text><text x="130" y="289" font-size="15" fill="#e6edf3" text-anchor="start">cada semana dói mais</text><text x="14" y="318" font-size="15" fill="#a9b7c6" text-anchor="start">Na horizontal, a espera; na vertical, a perda acumulada.</text></svg>
```

A forma decide o que vale a pena discutir.

- **Constante.** Discuta o valor por semana. É o caso da aula.
- **Degrau.** Discuta a data, e não o valor. Uma semana antes do vencimento e uma semana depois são mundos diferentes. Entre um degrau e outro, o custo de atraso é zero.
- **Zero e depois rampa.** Discuta quanta folga existe, e se alguém está gastando essa folga sem avisar.
- **Janela que fecha.** Discuta se ainda dá tempo. Depois que quase tudo se perdeu, a pressa não recupera nada, e o certo pode ser cancelar.
- **Acelera.** Discuta onde está o joelho da curva. Dívida com juros, fila de atendimento que cresce e falha que se espalha costumam ter essa forma.

Na quarta forma mora uma armadilha. O projeto que está mais atrasado é o que mais grita, e o custo de atraso dele pode já ser quase zero. Urgência percebida e custo de atraso se separam exatamente quando a janela termina.

## Com data marcada, começar no prazo mais comum é começar tarde
Volte à terceira forma. Uma regra nova passa a valer em uma data, e a entrega leva umas 13 semanas. A conta usual subtrai: comece 13 semanas antes. O artigo da empresa marítima faz isso e chama o resultado de último momento responsável. Até lá, o custo de atraso é zero; depois, sobe [@arnoldyuce2013].

O problema está em "leva umas 13 semanas". A duração é incerta. Se 13 é o valor mais comum, há uma boa chance de levar mais. O último momento responsável deixa de ser uma data e passa a ser um **nível de proteção**.

::: teorema Quando começar
Cada semana de entrega adiantada custa $h$, e cada semana de atraso custa $p$. A duração $L$ é aleatória. A antecedência $s$ que minimiza o custo médio é a menor em que a chance de terminar a tempo alcança
$$ \Pr[L \le s] \ge \frac{p}{p+h} $$
:::

::: demonstracao
Compare começar com $s+1$ e com $s$ semanas de antecedência. Se a entrega já terminaria a tempo, isto é, $L \le s$, a semana extra custa mais $h$. Se não terminaria, a semana extra economiza $p$. A diferença média é $h\Pr[L \le s] - p\,(1-\Pr[L \le s])$. Ela é negativa enquanto $\Pr[L \le s] < p/(p+h)$, e a partir daí deixa de ser. Portanto, compensa antecipar até a primeira $s$ que alcança essa proporção, e não além.
:::

É a mesma regra que orienta quanto estoque manter ou quanta capacidade contratar, como em [aula:capex]. Aqui o estoque é de tempo. Vamos usar durações inventadas, em que atrasar custa 8 por semana e chegar cedo custa 1:

| Duração do trabalho | 10 semanas | 13 | 16 | 20 | 26 |
|---|---|---|---|---|---|
| Chance | 20% | 40% | 20% | 15% | 5% |

A duração média é $2 + 5{,}2 + 3{,}2 + 3 + 1{,}3 = 14{,}7$ semanas. Agora escolha uma antecedência e calcule o custo médio. Com 20 semanas, chega-se cedo quase sempre: 10 semanas antes com chance de 20%, 7 com 40%, 4 com 20%. São $2 + 2{,}8 + 0{,}8 = 5{,}6$. No caso de 26 semanas, o atraso é de 6, a 8 cada, com chance de 5%: mais 2,4. Total, 8,0. As outras linhas saem do mesmo jeito:

| Começar antes, em semanas | Chance de atrasar | Custo médio |
|---|---|---|
| 13 | 40% | 19,0 |
| 15 | 40% | 13,8 |
| 16 | 20% | 11,2 |
| 20 | 5% | 8,0 |
| 26 | 0% | 11,3 |

O teorema chega ao mesmo lugar sem testar cada linha. A proporção é $8/(8+1) = 89\%$. As chances de terminar a tempo, somadas, são 20%, 60%, 80%, 95% e 100%. A primeira que alcança 89% é a de 20 semanas.

Começar 13 semanas antes custa 19 em média, com 40% de chance de atrasar. Começar 20 semanas antes custa 8. A duração média, 14,7, também é um mau ponto de partida.

```svg alt="Curva em forma de vale. Com 13 semanas de antecedência o custo médio é 19; com 20, chega ao mínimo de 8; com 26, volta a 11" legenda="Começar no prazo mais comum é caro, porque atrasar custa oito vezes mais do que chegar cedo. O vale fica bem à direita da duração média, que é de 14,7 semanas. Números inventados, da tabela acima."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><path d="M50 34V200H376" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><path d="M54.9 48.6L59.8 55.1L64.6 61.6L69.5 68.1L74.4 74.6L79.2 81.1L84.1 87.6L89.0 94.2L93.9 100.7L98.8 107.2L103.6 113.7L108.5 120.2L113.4 122.9L118.2 125.7L123.1 128.4L128.0 131.1L132.9 133.8L137.8 136.6L142.6 139.3L147.5 142.0L152.4 144.8L157.2 147.5L162.1 150.2L167.0 153.0L171.9 153.8L176.8 154.6L181.6 155.5L186.5 156.3L191.4 157.2L196.2 158.0L201.1 158.8L206.0 159.7L210.9 160.5L215.8 161.4L220.6 162.2L225.5 163.0L230.4 163.9L235.2 164.7L240.1 165.6L245.0 166.4L249.9 165.8L254.8 165.2L259.6 164.7L264.5 164.1L269.4 163.5L274.2 162.9L279.1 162.4L284.0 161.8L288.9 161.2L293.8 160.6L298.6 160.0L303.5 159.5L308.4 158.9L313.2 158.3L318.1 157.7L323.0 157.2L327.9 156.6L332.8 156.0L337.6 155.4L342.5 154.8L347.4 154.3L352.2 153.7L357.1 153.1L362.0 152.5L366.9 151.5L371.8 150.4" fill="none" stroke="#6aaeff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" /><text x="50.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="108.5" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">13</text><text x="167.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">16</text><text x="245.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><text x="362.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">26</text><text x="42" y="163.0" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><text x="42" y="121.0" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><text x="42" y="79.0" font-size="15" fill="#a9b7c6" text-anchor="end">30</text><circle cx="108.5" cy="120.2" r="7" fill="#fb8b8b"/><text x="120.5" y="112.2" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">o prazo mais comum</text><circle cx="245.0" cy="166.4" r="7" fill="#34d399"/><text x="245.0" y="132.4" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">melhor</text><text x="245.0" y="151.4" font-size="15" fill="#34d399" text-anchor="middle">20 semanas</text><text x="50" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">custo médio</text><text x="213" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">semanas de antecedência ao começar</text></svg>
```

Repare no que a fórmula pede: duas estimativas de custo e a distribuição das durações passadas. Quase toda equipe tem a terceira no histórico e não olha. E repare no que ela não pede: que a estimativa de prazo seja boa. Uma equipe com durações muito espalhadas pode cumprir datas, desde que comece cedo o bastante. O preço da imprevisibilidade é a antecedência.

## Folga: o atraso que não custa nada a ninguém
Nem todo atraso chega ao fim da linha. Se a tela fica pronta uma semana depois, mas o contrato do pagamento só sai em um mês, a semana da tela não custou nada ao cliente.

::: teorema Folga
Em um projeto com etapas dependentes, seja $S$ a folga de uma etapa: a diferença entre a duração do projeto e a do caminho mais longo que passa por ela. Se essa etapa atrasa $\delta$ e o resto não muda, a entrega final atrasa $\max(0,\ \delta - S)$.
:::

::: demonstracao
O projeto dura $T$, o comprimento do caminho mais longo. O caminho mais longo que passa pela etapa mede $T-S$. Com o atraso, passa a medir $T-S+\delta$, e os que não passam por ela continuam com no máximo $T$. A nova duração é $\max(T,\ T-S+\delta) = T + \max(0,\ \delta-S)$.
:::

Daí sai um uso pouco lembrado do custo de atraso: dizer a um time que **não** corra. Se a etapa tem três semanas de folga e a perda é de 10 por semana, pagar hora extra para ganhar uma semana compra zero. O mesmo dinheiro na etapa sem folga compra 10. Quando a chefia pede pressa igual para todas as equipes, paga por muita pressa que não chega a lugar nenhum.

A folga também some sem barulho. A primeira equipe que atrasa usa a folga de graça. A segunda, que depende dela, descobre que virou o caminho crítico. Por isso o custo de atraso de uma etapa muda ao longo do projeto, e um número calculado em janeiro não serve em maio.

## Quanto pagar para ganhar uma semana
O custo de atraso também põe preço na pressa. Se cada semana a mais perde $c$, compensa pagar para encurtar o prazo enquanto a próxima semana ganha custar menos do que $c$. A primeira costuma ser barata: contratar um serviço pronto, tirar um relatório do escopo. A seguinte custa mais.

| Semana ganha | Custa a mais | Evita | Saldo |
|---|---|---|---|
| primeira | 4 | 10 | +6 |
| segunda | 7 | 10 | +3 |
| terceira | 12 | 10 | −2 |
| quarta | 20 | 10 | −10 |

Com 10 por semana, o certo é comprar duas semanas e parar. Os valores são inventados. O erro frequente é olhar o total: as três primeiras somam 23 e evitam 30, o que parece bom, e esconde que a terceira deu prejuízo. Compare sempre a **próxima** semana.

A tabela só fica honesta com uma coluna que quase ninguém põe: o que a pressa estraga. A parte "Quebre de propósito" trata dela.

## Comprar pressa antes de saber se vai dar certo
Há um jeito mais ousado de ganhar tempo: começar a etapa seguinte antes de a anterior terminar, aceitando perder o trabalho se a primeira falhar.

::: teorema Sobreposição
A primeira etapa falha com chance $f$. Adiantar a segunda custa $K$, que se perde em caso de falha, e ganha $w$ semanas em caso de sucesso, a $c$ por semana. O gasto em si seria feito de qualquer modo se tudo desse certo. Adiantar compensa quando
$$ (1-f)\,w\,c > f\,K $$
:::

::: demonstracao
Se a primeira etapa dá certo, $K$ seria gasto nos dois planos, e quem adiantou ganha $wc$. Se falha, só quem adiantou gastou $K$. O ganho médio de adiantar é $(1-f)wc - fK$, e ele é positivo na condição do enunciado.
:::

A pandemia de covid-19 foi o maior exemplo recente. Uma fábrica de vacinas leva meses para ficar pronta, e a prática comum é construí-la depois da aprovação, o que cria uma espera de pelo menos seis meses. Um grupo de economistas usou uma perda mundial de 1 trilhão de dólares por mês e calculou o valor de ter capacidade cedo. Se toda a capacidade prevista estivesse pronta em janeiro de 2021, em vez de metade chegar em abril, o benefício seria 1,3 trilhão maior [@castillo2021, p. 1]. Diante de um $c$ desse tamanho, pagar por fábricas que talvez nunca produzissem era barato.

O mesmo trabalho traz uma lição de contrato. Quem compra "tantas doses" deixa a fornecedora livre para montar uma fábrica menor e entregar durante mais tempo. Quem compra **capacidade em uma data** paga pela velocidade [@castillo2021, p. 2]. Troque doses por funcionalidades: um contrato que paga por escopo entregue, sem data nem ritmo, diz à fornecedora que o tempo não vale nada.

Em software, a versão modesta é preparar o ambiente, o contrato de dados e o treinamento enquanto o piloto ainda roda. O que se perde, se o piloto falhar, costuma ser pouco. O que se ganha são as semanas de fila que viriam depois.

## A fila cobra aluguel de tudo que está dentro dela
Até aqui, um projeto por vez. Agora some a fila de aprovação, a de análise, a de desenvolvimento e a de implantação.

::: teorema A fila tem um preço por semana
Se cada item $i$ perde $c_i$ por semana de espera e aguarda $W_i$ semanas, o custo total é
$$ \sum_i c_i W_i = \int \Big(\sum_{i \text{ na fila em } t} c_i\Big)\,dt $$
:::

::: demonstracao
Escreva $W_i$ como a integral, no tempo, de uma função que vale 1 enquanto $i$ está na fila e 0 fora dela. Multiplique por $c_i$, some em $i$ e troque a ordem da soma e da integral.
:::

O lado direito é o que interessa a quem gerencia. Em qualquer dia, some os custos de atraso de tudo o que está parado: esse é o aluguel da fila naquela semana. Se há 40 pedidos esperando e cada um vale 2 por semana, a fila custa 80 por semana, mesmo que ninguém esteja trabalhando mal.

No relato da empresa marítima, um pedido com custo de atraso de cerca de 210 mil dólares por semana passou 38 semanas em filas. São quase 8 milhões de dólares, e nenhuma fatura registrou isso [@arnoldyuce2013]. O mesmo relato descreve um padrão que você talvez reconheça: antes da aprovação, a urgência é baixa mesmo para ideias valiosas; depois de aprovada, todos correm. O valor não mudou no dia da aprovação. O que mudou foi haver alguém com o nome no prazo.

O tamanho da fila e o tempo de espera estão ligados por uma lei exata, em [aula:little]. O que a atravessa primeiro é assunto de [aula:wsjf].

# linhas
## Sete perguntas que separam uma estimativa de um chute
A folha da aula tem três linhas de perda. Cada uma esconde escolhas. Esta é a lista que uma pessoa cuidadosa percorre antes de aceitar um "por semana".

| Pergunta | O erro que ela evita | Na câmara fria |
|---|---|---|
| O que acontece **sem** o projeto? | comparar com hoje, quando o futuro sem projeto é outro | o descarte pode subir no verão |
| Que parte a solução **evita**? | contar a perda inteira | o alarme avisa; alguém precisa chegar a tempo |
| Quando a perda **para**? | contar a partir da implantação | começa quando a equipe usa, e não na instalação |
| O que se **recupera** depois? | tratar venda adiada como venda perdida | peixe estragado não volta; pedido atrasado pode voltar |
| **De quem** é a perda? | somar o que é de outra pessoa como se fosse da empresa | o tempo de quem espera na fila não está na fatura |
| Já está em **outra linha**? | contar duas vezes | a hora extra pode ser a mesma que salvou o peixe |
| Quem **confere** daqui a seis meses? | estimativa que ninguém cobra | a nota de descarte do período |

A segunda linha costuma cortar o número pela metade. A quarta costuma cortar mais. Uma loja que fica um dia fora do ar perde vendas naquele dia, e parte delas acontece no dia seguinte. Só a diferença é perda.

## As sete perguntas aplicadas à câmara fria
A aula supõe que o alarme evita tudo. Tire essa suposição e veja o que acontece com o 10 por semana. Os ajustes são inventados, e cada um tem um motivo que alguém pode contestar.

| Linha | Perda por semana | Parte evitada | Por quê | Custo de atraso |
|---|---|---|---|---|
| peixe descartado | 6 | 80% | à noite, ninguém chega a tempo em um de cada cinco avisos | 4,8 |
| horas extras | 2 | 50% | metade vem do feriado, e não da câmara | 1,0 |
| parada da câmara | 2 | 60% | o alarme avisa, e o motor velho continua velho | 1,2 |
| **total** | **10** | | | **7,0** |

A decisão não muda: 7 por semana ainda é muito mais do que os 0,19 que a espera rende em juros. O que mudou foi a defesa do número. Quem apresenta 10 perde a discussão na primeira pergunta sobre a madrugada. Quem apresenta 7 já respondeu a ela.

Repare também no que a tabela sugere sem que ninguém perguntasse. Se um aviso em cada cinco chega sem ninguém para atender, uma escala de plantão pode valer 1,2 por semana. A conta do atraso achou uma segunda solução.

## O que é incremental fica, o que existiria de qualquer modo sai
A primeira e a sexta pergunta têm uma raiz comum. O custo de atraso é a diferença entre dois mundos: aquele em que a entrega acontece na data e aquele em que acontece depois. Tudo o que é igual nos dois se cancela.

O salário da diretoria existe nos dois. O aluguel da sede existe nos dois. O salário da equipe do projeto exige pensar: se essas pessoas fariam outra coisa útil, o custo de prendê-las por mais tempo é o valor dessa outra coisa. Se ficariam paradas, é zero, por mais que a folha continue chegando.

O teste é uma pergunta em voz alta: **se entregássemos hoje, que linha deste extrato deixaria de existir no mês que vem?** O que não deixaria de existir não é custo de atraso, mesmo que esteja alocado no projeto. Nos exercícios há uma dissertação brasileira em que essa pergunta muda um terço do resultado.

## Quatro origens para um número, da mais forte à mais fraca
A aula separa fatura de estimativa. Dá para ser mais fino.

1. **Registro de dinheiro.** Nota, folha, contrato. Prova que saiu. Não prova que deixaria de sair.
2. **Registro de operação.** Horas, chamados, itens descartados. Prova a quantidade. O preço por unidade é uma suposição.
3. **Comparação.** Duas unidades, uma com a solução e outra sem, ou um antes e depois com cuidado. É a única que mede a parte *evitada*.
4. **Julgamento.** Alguém com experiência deu um número.

A ordem não é de respeito, é de risco. A terceira responde à pergunta mais difícil, e um teste de quatro semanas em uma unidade pode valer mais do que um ano de faturas. A quarta é legítima quando é declarada e quando vem como faixa.

Peça a faixa antes do número central. "Entre quanto e quanto você ficaria surpresa se fosse fora?" traz mais informação do que "quanto você acha?". E registre quem respondeu e em que dia, porque daqui a seis meses isso é o que permite aprender.

## Quanta precisão a decisão pede
Uma equipe pode gastar um mês refinando uma estimativa que não muda nada. Há um atalho: calcule primeiro o valor em que a decisão vira.

Na cooperativa, a pergunta "esperar 12 semanas ou comprar agora" tem um ganho de 2,3 em juros a favor da espera. A virada está em $2{,}3/12 = 0{,}19$ por semana. Qualquer perda evitável maior do que 190 reais por semana já decide pela compra imediata. As faturas mostram 8 mil. Discutir se o risco de parada vale 2 mil ou 5 mil não muda a resposta, e a reunião pode acabar.

Se o projeto disputa a equipe com outro que perde 9 por semana, a situação se inverte. Agora 8, 10 e 12 levam a ordens diferentes, e a estimativa do risco merece uma semana de trabalho.

A regra: **a precisão necessária é a distância até o valor de virada.** Longe dele, uma ordem de grandeza resolve. Perto dele, ou você mede melhor, ou admite que é um empate e decide por outro critério.

Isso explica por que a precisão costuma ser gasta no lugar errado. É mais agradável refinar o número que já se conhece bem. O que está perto da virada é, em geral, o que ninguém quer estimar.

## O teste imperfeito vale menos do que parece
No desafio da aula, o teste de quatro semanas acerta sempre. Testes de verdade erram dos dois lados: aprovam o modelo ruim e reprovam o bom. A conta certa usa a chance de cada erro.

Suponha que existam dois modelos e que escolher o errado custe 100, qualquer que seja o erro. Sem teste, você fica com o favorito e perde $100 \times 30\% = 30$ em média. Um teste bom aponta o modelo errado em 90% das vezes em que ele é errado, e aprova o certo em 80% das vezes em que ele é certo.

Os resultados se repartem em quatro casos. Com 30% de dúvida e o teste bom, em cada 100 decisões:

- em 27, o favorito é o errado e o teste avisa;
- em 3, o favorito é o errado e o teste não percebe;
- em 14, o favorito é o certo e o teste o reprova por engano;
- em 56, o favorito é o certo e o teste o aprova.

Quando o teste reprova, você troca, e erra nos 14. Quando aprova, você fica, e erra nos 3. São 17 erros em 100, a 100 cada: prejuízo médio de 17. Sem teste, era 30. O teste vale 13. A espera de quatro semanas custa 40. Repita com outras dúvidas e outros testes. O fraco acerta 60% das vezes nos dois casos:

| Dúvida | Teste | Prejuízo sem teste | Prejuízo com teste | O teste vale | Compensa a espera de 40? |
|---|---|---|---|---|---|
| 30% | perfeito | 30 | 0 | 30 | não |
| 30% | bom | 30 | 17 | 13 | não |
| 30% | fraco | 30 | 30 | 0 | não |
| 50% | perfeito | 50 | 0 | 50 | sim |
| 50% | bom | 50 | 15 | 35 | não |
| 50% | fraco | 50 | 40 | 10 | não |

Com 30% de dúvida, o teste perfeito vale 30, o bom vale 13 e o fraco vale zero. O último caso merece uma pausa. Um teste que acerta 60% das vezes parece melhor do que nada, e é inútil aqui: mesmo quando ele reprova o favorito, a chance de o favorito ser o certo ainda é maior do que a metade, $0{,}28$ contra $0{,}18$. Você ouviria o resultado e faria a mesma escolha. **Informação que não muda a decisão em nenhum dos resultados vale zero, por mais interessante que seja.**

Com 50% de dúvida e teste bom, o valor é 35, e a espera custa 40. Quase. A equipe tem três saídas antes de desistir: encurtar o teste, testar enquanto usa ou melhorar a pergunta do teste. A de três semanas custa 30 e já compensaria, se a qualidade não caísse.

Esse é o ponto em que o custo de atraso encontra o valor de esperar. A teoria completa, com a opção de abandonar no meio, está em [aula:opcoes].

## Perda que acelera muda a ordem da fila com o tempo
Quando a perda é constante, a posição de um pedido na fila pode ser decidida uma vez. Quando ela acelera, não. Um pedido que hoje perde pouco pode, daqui a um mês, perder mais do que todos os outros.

Jan Van Mieghem estudou filas em que o custo cresce cada vez mais depressa com a espera. A regra que ele propõe usa o custo **marginal** de cada tipo de pedido na idade que ele tem agora, dividido pelo tempo de atendimento. Com custos convexos e o sistema quase cheio, essa regra se aproxima do melhor possível [@vanmieghem1995].

::: exemplo O pedido velho ultrapassa
O pedido A perde sempre 10 por semana. O pedido B perdeu pouco até agora, e a perda acumulada dele é $0{,}5\,t^2$, em que $t$ é a idade em semanas. O custo marginal de B é a derivada, $t$. Com a mesma duração para os dois, A vai na frente enquanto B tem menos de 10 semanas. Na décima primeira, B passa.
:::

Quem calcula a prioridade no dia em que o pedido chega e nunca mais, deixa B para trás para sempre. A consequência é um hábito, e não uma fórmula: **recalcule a lista pela idade**, pelo menos nos itens cuja perda acelera.

## Uma unidade, três moedas
Há perdas que cabem em reais, há as que cabem em tempo de outras pessoas e há as que cabem em segurança ou saúde. Somar tudo em reais dá um número único e uma briga sobre a taxa de conversão.

Uma saída honesta é apresentar três linhas, sem somar:

| Linha | Unidade | Quem confere |
|---|---|---|
| dinheiro da organização | reais por semana | finanças |
| tempo de quem é atendido | horas por semana, e de quantas pessoas | operação |
| risco para pessoas | casos por semana, com faixa | quem responde por segurança |

A pessoa que decide pesa as três, e o peso dela fica visível. Converter antes esconde a escolha dentro de uma multiplicação.

# quebre
## Um número famoso que passou trinta anos sem revisão
Quem trabalha com medicamentos aprende cedo que um dia de atraso custa 4 a 5 milhões de dólares em vendas perdidas. A cifra aparece em propostas, contratos e apresentações. O centro de estudos da Universidade Tufts foi atrás da origem. Ela vinha de estimativas de 1993, que pegavam a venda anual de um campeão de vendas da época e dividiam por 365 [@tufts2024, p. 2].

A equipe refez a conta com 645 medicamentos lançados desde 2000. Um dia de vendas valia, em média, cerca de 800 mil dólares. Um dia de estudo clínico das fases intermediária e final custava perto de 40 mil [@tufts2024, p. 2-5]. O número que guiou decisões por décadas era de cinco a seis vezes maior do que o produto médio justificava.

Três erros se somam aí, e nenhum é exclusivo da indústria farmacêutica.

**O caso extremo virou regra.** A conta usava um produto excepcional e era aplicada a qualquer um.

**Ninguém pôs data de validade.** Cada pessoa que citou a cifra citou quem a citou antes.

**Um total virou taxa por divisão.** Este erro continua na conta nova, e aqui a leitura é nossa. Dividir a venda total pelos dias dá o dia *médio*. Um medicamento com patente tem fim marcado, o segundo relógio desta aula. O que um dia de atraso tira é um dia da fase madura, e não um dia médio. Para cima ou para baixo, conforme a curva de cada produto e o desconto, o valor certo é outro.

O estudo tem limites próprios: mede vendas, e não lucro; exclui produtos sem venda em 2022; e o centro que o publicou vive perto do setor que estuda. Ainda assim, faz o que falta em quase toda empresa: volta à origem de um número repetido e mostra o método.

## A rede de emergência que ninguém conseguia desligar
Em 2015, o ministério do interior britânico aprovou a troca da rede de rádio da polícia, dos bombeiros e das ambulâncias por uma nova, sobre a rede comercial de celular. A antiga seria desligada em 2020. É um dos poucos casos em que o custo de atraso foi calculado, publicado e acompanhado por uma auditoria independente ao longo dos anos.

```svg alt="Quatro previsões em linha do tempo de 2015 a 2030. Em 2015, desligar em 2020. Em 2018, no fim de 2022. Em 2021, no fim de 2026. Em 2023, sem data" legenda="A data de desligar a rede antiga andou três vezes. O ponto azul é o ano em que a previsão foi feita; a seta, o ano prometido. Em 2023, o ministério só dizia que seria depois de 2026. Dados dos relatórios da auditoria britânica."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M34 200H364" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><path d="M34 196V204" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><text x="34" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">2015</text><path d="M144 196V204" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><text x="144" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">2020</text><path d="M254 196V204" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><text x="254" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">2025</text><path d="M364 196V204" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><text x="364" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">2030</text><path d="M34 50H138" fill="none" stroke="#facc15" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" /><circle cx="34" cy="50" r="5" fill="#6aaeff"/><path d="M130 43l9 7-9 7" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" /><text x="148" y="55" font-size="15" fill="#e6edf3" text-anchor="start">2020</text><path d="M100 86H202.900000000001" fill="none" stroke="#facc15" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" /><circle cx="100" cy="86" r="5" fill="#6aaeff"/><path d="M194.900000000001 79l9 7-9 7" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" /><text x="212.900000000001" y="91" font-size="15" fill="#e6edf3" text-anchor="start">fim de 2022</text><path d="M166 122H290.900000000001" fill="none" stroke="#facc15" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" /><circle cx="166" cy="122" r="5" fill="#6aaeff"/><path d="M282.900000000001 115l9 7-9 7" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" /><text x="300.900000000001" y="127" font-size="15" fill="#e6edf3" text-anchor="start">fim de 2026</text><path d="M210 158H349.199999999998" fill="none" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="7 7"/><circle cx="210" cy="158" r="5" fill="#6aaeff"/><path d="M341.199999999998 151l9 7-9 7" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" /><text x="200" y="163" font-size="15" fill="#fb8b8b" text-anchor="end">sem data</text><text x="40" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">Quando se previa desligar a rede antiga</text><text x="200" y="250" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">cada ano a mais: a rede antiga continua paga</text></svg>
```

Em 2016, a auditoria registrou a estimativa: um atraso de 12 meses custaria até 475 milhões de libras [@nao2016, p. 10]. Dá uns 9 milhões por semana. Em 2019, com o programa já reiniciado, a estimativa vinha em outra forma: a rede antiga custava 1,7 milhão de libras por dia, e a nova, completa, custaria 0,7 [@nao2019, p. 8]. Em 2023, manter a antiga custaria pelo menos 250 milhões por ano, a nova já tinha consumido 2 bilhões, e a data de desligar tinha deixado de existir [@nao2023, p. 6-7].

Leia como quem audita a própria planilha.

**O custo bruto não é o custo de atraso.** O número que chama atenção em 2019 é 1,7 milhão por dia. Esse é o preço da rede antiga. Com a nova pronta, 0,7 continuaria sendo pago. A diferença, 1,0 milhão por dia, é o que o atraso cobra. Quem usa o bruto infla a conta em 70%.

**Quem lucra com o atraso estava dentro do projeto.** Uma das principais fornecedoras da rede nova comprou, em 2016, a dona da antiga. A auditoria avisou que ela poderia se beneficiar da demora [@nao2019, p. 12]. Anos depois, a autoridade de concorrência, em conclusão provisória, disse que o papel duplo reduzia o incentivo para entregar, e que a falta de alternativa deixava o governo em posição fraca para negociar [@nao2023, p. 17]. O custo de atraso de um lado da mesa era receita do outro.

**Saber o número não apressou nada.** O programa usou a estimativa para desenhar incentivos e contratos. Os atrasos vieram de integração, de requisitos e de papéis mal definidos, que um valor por semana não resolve.

**A pressa também foi um problema.** A recomendação de 2023 é que o novo plano use prazos realistas, e não uma data arbitrária para desligar a rede antiga [@nao2023, p. 11]. Um custo de atraso alto, repetido por anos, empurra a organização a prometer datas que não cumpre. Cada promessa quebrada custa mais do que a semana que tentou economizar.

Nossa leitura para em março de 2023. O que aconteceu depois não foi conferido aqui.

A lição de contrato cabe em uma pergunta para fazer a todo fornecedor: **"quanto vocês faturam por mês enquanto isto não fica pronto?"** Se a resposta for maior do que zero, o incentivo precisa ser tratado por escrito.

## O caso mais citado do setor, lido com calma
O relato da empresa marítima Maersk Line é a principal vitrine do custo de atraso em software. Os números impressionam. O tempo entre a fila e a produção caiu de 208 para 108 dias em um sistema. O retorno médio por dólar investido ficou seis vezes acima da média da empresa em um sistema e onze vezes no outro. E o quarto superior dos pedidos valia mil vezes mais do que o quarto inferior [@arnoldyuce2013].

O que o relato permite concluir? Quem conta é parte interessada: um dos autores vende consultoria no método. Isso não invalida nada, e pede leitura dupla.

| O que está no texto | O que falta para virar evidência |
|---|---|
| os ganhos apareceram depois da mudança | oito práticas entraram juntas; os próprios autores dizem que o efeito não vem de uma só |
| retorno 6 e 11 vezes maior | é retorno *estimado*, com as estimativas criadas pelo método novo; antes não havia medida por pedido |
| dois sistemas melhoraram | foram escolhidos, e não sorteados; não há sistema de comparação |
| pedidos valem 1.000 vezes mais que outros | mede a dispersão das estimativas; se elas têm erro grande, a dispersão real é menor |

A última linha é sutil. Se todo valor verdadeiro fosse igual e as pessoas errassem muito, a lista também mostraria uns poucos pedidos enormes. Parte da distância entre o topo e a base é diferença de valor, e parte é diferença de otimismo. O relato não separa as duas. Em [aula:vpl] há uma conta de quanto o primeiro da lista costuma decepcionar.

E há um resultado que sobrevive à crítica, porque não depende de nenhuma estimativa estar certa. A pessoa mais experiente da sala insistia que um pedido era o mais urgente. Quando o grupo estimou todos com o mesmo método, oito passaram à frente dele [@arnoldyuce2013]. O valor do exercício estava em obrigar cada pedido a responder às mesmas perguntas, e deixar as premissas visíveis para quem quisesse contestar.

Os autores contam também que a diretoria quis cobrar das pessoas as estimativas erradas, e que eles resistiram: com punição, só apareceriam ideias seguras, como corte de pessoal. Guarde esse trecho para a parte de ética.

## "Cada ano de atraso custa 4,64%": o que essa frase mede
Bent Flyvbjerg, Mette Skamris Holm e Søren Buhl analisaram obras de transporte. Para cada ano a mais entre a decisão e a entrega, o estouro de custo sobe, em média, 4,64 pontos percentuais [@flyvbjerg2004, p. 10]. É uma das frases mais usadas para defender pressa em infraestrutura. Quatro detalhes estão no próprio artigo.

- **A faixa é larga.** O intervalo de 95% vai de 2,10 a 7,17 [@flyvbjerg2004, p. 10].
- **O prazo explica pouco da variação.** O $R^2$ é 0,117 [@flyvbjerg2004, p. 9]. Quase nove décimos da diferença entre as obras vêm de outra coisa.
- **São 111 projetos**, os que tinham a informação de prazo, de um total de 258 [@flyvbjerg2004, p. 12].
- **É custo de construção**, sem financiamento [@flyvbjerg2004, p. 10]. O benefício que não veio também está fora. No vocabulário desta aula, é custo de prolongar, e não custo de atraso.

E a direção da causa é incerta. Obra demorada pode ficar cara, e obra que encareceu pode demorar enquanto procura dinheiro. O dado mostra que as duas coisas andam juntas. Usá-lo para prometer que cortar um ano economiza 4,64% vai além do que ele sustenta.

## O mercado pune o atraso, ou a notícia ruim?
Kevin Hendricks e Vinod Singhal estudaram 101 empresas dos Estados Unidos que anunciaram atraso no lançamento de um produto. No anúncio, o valor de mercado caiu 5,25% em média [@hendricks1997]. Em outro trabalho, com 450 empresas, a rentabilidade ficou pior nos três anos ao redor do anúncio, e o efeito foi mais forte nas empresas menores [@hendricks2008].

São as melhores medidas em grande escala que encontramos, e têm um filtro. Só entram atrasos **anunciados**, em empresas com ações na bolsa. Quem anuncia costuma ter um atraso grande demais para esconder, e o anúncio revela mais do que a data: diz que o projeto tem problemas. A queda mede o preço da notícia inteira. Aplicar 5,25% a um sistema interno que escorregou duas semanas não tem sentido.

## Entregar rápido dá mais sucesso? Depende de como se mede "rápido"
Uma tese de doutorado da Universidade Erasmus de Roterdã juntou os estudos sobre velocidade de desenvolvimento e sucesso de produtos. À primeira vista, a resposta é clara: velocidade e sucesso andam juntos, em todas as medidas [@cankurtaran2014, p. 42].

Depois a autora separou os estudos pela qualidade do método. Nos que mediam a velocidade em termos absolutos, como meses, em vez de perguntar se a equipe foi "mais rápida do que a concorrência", a ligação com o sucesso financeiro deixou de ser significativa. Amostras sorteadas também enfraqueciam a relação. Ela mesma observa a ironia: as escolhas mais rigorosas tendem a apagar o efeito, e as menos rigorosas tendem a produzi-lo [@cankurtaran2014, p. 46-47].

Há uma explicação plausível, que é nossa. Quem lançou um produto de sucesso lembra do projeto como rápido. A pergunta "vocês foram ágeis?" mede em parte o resultado.

Para o seu relatório, a consequência é prática. "Empresas rápidas ganham mais" não sustenta um custo de atraso. O que sustenta é o mecanismo do seu caso: que perda corre, desde quando, e que parte a entrega evita.

## Correr também tem preço, e ele não aparece no mesmo relatório
Se atrasar custa 10 por semana, vale pagar até 10 para ganhar uma semana? Só se a pressa não estragar outra coisa.

::: debate O que a pressão de prazo faz com software
**Ela acelera e piora.** Uma revisão sistemática da Universidade de Oulu selecionou 102 trabalhos. A maioria dos estudos de melhor qualidade relata produtividade maior e qualidade menor sob pressão de tempo [@kuutila2020, p. 1].

**Ela pode ajudar, até um ponto.** A mesma revisão descreve um estudo com 66 projetos em que mais pressão de prazo reduziu tempo e esforço, e em que a pressão de *orçamento* teve forma de U: um pouco ajuda, demais atrapalha [@kuutila2020, p. 40].

**Ela pode até melhorar a qualidade, em condições estreitas.** Um experimento de laboratório com estudantes de uma universidade alemã testou um modelo em que as pessoas fazem atalhos para cumprir prazos impossíveis. Quando os prazos irreais eram percebidos como permanentes, e perder um deles deixava de ser vergonha, os atalhos diminuíam [@basten2021].

Os três cabem juntos. No curto prazo e em tarefa conhecida, pressão compra velocidade. A conta da qualidade chega depois, para outra equipe, e por isso raramente entra na planilha de quem pediu pressa.
:::

Kathleen Eisenhardt encontrou algo parecido na decisão, e não na execução. Em oito empresas de microcomputadores, os times de direção que decidiam depressa usavam **mais** informação e consideravam **mais** alternativas do que os lentos [@eisenhardt1989]. Eram oito empresas de um setor frenético, nos anos 1980. A pista ainda é boa: decidir rápido não é decidir com menos. É já estar olhando para os dados quando a pergunta chega.

## Três dissertações, o mesmo tipo de atraso, três bolsos
Um programa de engenharia civil da Universidade Federal do Pará produziu, entre 2016 e 2019, algo raro: três dissertações que calculam o custo de oportunidade de obras atrasadas, cada uma do ponto de vista de alguém diferente. Lidas juntas, elas mostram que "quanto custa o atraso" não tem uma resposta só.

| Quem perde | O que foi contado | Resultado |
|---|---|---|
| a construtora, com dados de 30 obras de uma empresa | canteiro, escritório central, reajuste de insumos, recebimento que atrasa, imagem | 946 mil reais por mês; quase 21 milhões no atraso mais frequente, de 22 meses [@tomas2016, p. 81] |
| quem comprou o apartamento, em um estudo de caso | aluguel pago durante a espera, custas e honorários, tratamento psicológico em dois dos três cenários | em média 164 mil reais no cenário sem tratamento, uns 20% do valor do imóvel [@franca2019, p. 79] |
| a sociedade, em uma obra da própria universidade | atendimentos a crianças que deixaram de acontecer | 41 crianças atendidas em cinco anos, contra 160 previstas [@estumano2019, p. 64] |

Os três bolsos são de pessoas diferentes, e o relatório interno de uma empresa costuma ter só o primeiro. O segundo entra quando vira processo. O terceiro quase nunca entra, porque não há quem mande a fatura.

Repare ainda na unidade do terceiro. A autora poderia ter parado no custo do prédio. Ela contou crianças, e depois procurou quanto custaria o mesmo atendimento em clínicas particulares. É a técnica do aluguel equivalente, a mesma do tribunal, aplicada a um serviço público.

São estudos de caso, com escolhas discutíveis: uma única empresa, uma única obra, preços de poucas clínicas. Dois exercícios adiante refazem parte das contas.

## Obras paradas: um custo de atraso que não tem linha no orçamento
Em 2018, o Tribunal de Contas da União reuniu 38.412 contratos de obras com dinheiro federal. Mais de 14 mil, ou 37,5%, estavam paralisados ou inacabados, com valor previsto de 144 bilhões de reais [@tcu1079, p. 8]. No levantamento de abril de 2025, eram 11.469 de 22.621, ou 50,7%, com educação e saúde concentrando 70% das paralisações [@tcu2025]. As duas listas não têm o mesmo tamanho nem a mesma composição, então a alta do percentual não prova piora.

O relatório de 2019 tenta o que quase ninguém faz: traduzir a parada em **serviço que não existiu**. Contou as creches de um programa federal com obra parada, multiplicou pela capacidade de cada modelo e chegou a quase 75 mil vagas [@tcu1079, p. 17]. O número tem dono, unidade e método. Por isso dá para conferir, e a conferência rende um dos exercícios desta aula.

Por que obras já pagas ficam pela metade? Um trabalho de pós-graduação da PUC-Rio usou uma base com mais de 75 mil projetos pequenos e estimou que mais de 40% dos iniciados nunca terminam. Depois comparou municípios em que a eleição foi decidida por margem mínima, um desenho que se aproxima de um sorteio. Onde o grupo no poder mudou, as obras herdadas em fase de construção tiveram menos entregas; os projetos mais recentes, mais. A leitura do autor é de incentivo eleitoral: concluir a obra do adversário dá crédito ao adversário [@anesi2020].

Isso é custo de atraso com teoria política dentro. A perda é de quem usaria a creche. O ganho de não terminar é de quem decide. Nenhuma planilha corrige um atraso que serve a quem o controla. Antes de apresentar o número, pergunte: **quem fica melhor se isto não sair?** Em empresas, a resposta aparece na troca de diretoria, quando os projetos da gestão anterior perdem prioridade sem que ninguém recalcule nada.

## Quem espera e quem faz esperar
O sociólogo Javier Auyero passou seis meses observando a sala de espera do principal escritório de assistência social de Buenos Aires. Ele retoma uma ideia de Barry Schwartz: o tempo de espera se distribui na sociedade mais ou menos como o poder [@auyero2011, p. 7]. E acrescenta o que a espera faz com as pessoas. Sem prazo, com informação trocada e ordens de voltar na semana seguinte, elas aprendem que precisam ter paciência. Tornam-se, nas palavras dele, pacientes do Estado, e não cidadãs [@auyero2011, p. 5].

Traga isso para a fila de demandas. Os pedidos da diretoria têm número de atraso calculado por uma analista. Os da central de atendimento têm um chamado aberto. Quando a priorização usa custo de atraso, quem sabe fazer a conta ganha prioridade sobre quem só sabe do problema. O método que prometia acabar com o grito mais alto pode premiar a planilha mais bem feita.

Há também a perda que ninguém registra porque recai sobre quem está fora. Uma fila de duas horas para retirar um exame custa zero à clínica. Se a planilha só tem a linha da organização, o sistema que resolveria a fila aparece com custo de atraso nulo, e perde para um painel interno.

Três práticas reduzem o estrago:

- **A mesma ficha e a mesma ajuda para todos.** Quem não tem analista recebe uma.
- **Uma linha obrigatória para o tempo de quem é atendido**, ainda que o valor em reais fique em branco.
- **Estimativa errada não vira avaliação de pessoa.** Se vira, as estimativas passam a proteger quem estima, como o relato da Maersk descreve.

## Quando a unidade não é dinheiro
Timothy Hanna e colegas reuniram 34 estudos, com mais de 1,2 milhão de pacientes, sobre o atraso no tratamento de câncer. Para as cirurgias, cada quatro semanas a mais se associaram a um risco de morte de 6% a 8% maior [@hanna2020]. No início da pandemia, um guia do sistema público de saúde do Reino Unido considerava que várias cirurgias, entre elas todas as colorretais, podiam esperar de 10 a 12 semanas sem efeito previsto no resultado. Os autores calcularam que passar de 6 para 12 semanas, nesse caso, elevaria o risco em cerca de 9% [@hanna2020].

O caso ensina método, e não medicina.

**A taxa por período permite responder a qualquer prazo.** Os autores supõem que o risco se multiplica a cada quatro semanas. Para a cirurgia de mama, 1,08 por período vira $1{,}08^2 = 1{,}17$ em oito semanas e $1{,}08^3 = 1{,}26$ em doze. É uma curva que acelera, a quinta forma.

**A evidência é de observação.** Não se sorteia quem espera. Quem esperou mais pode já estar em pior estado, e os autores apontam esse como o limite principal [@hanna2020].

**Um limite de tempo pode ser uma regra, e não uma conta.** A lei brasileira dá a quem recebe um diagnóstico de câncer o direito de começar o tratamento no SUS em até 60 dias, ou antes, se o caso pedir [@lei12732, art. 2º]. A lei não calcula. Fixa um teto, porque algumas esperas não devem ser negociadas caso a caso com quem tem menos força para negociar.

Se o seu sistema participa de uma cadeia dessas, como agenda, laudo ou regulação de vagas, não o ponha em uma fila ordenada por reais. Trate o prazo como restrição e otimize o resto. Decisões clínicas são de profissionais de saúde.

## Quando não calcular
- **A decisão é pequena e reversível.** Se discutir custa mais do que errar, decida.
- **Há obrigação legal ou risco para pessoas.** Cumpra. O cálculo serve para escolher *como*, e não *se*.
- **A organização não vai mudar a ordem de nada.** Um número que não move decisão é trabalho perdido, e ainda ensina que estimar não adianta.
- **O valor seria usado para apertar pessoas.** "Cada dia seu de férias custa 30 mil" é um uso indecente de uma conta correta. O custo de atraso mede o projeto. A causa do atraso está quase sempre na fila, na dependência ou na decisão que demorou, e não em quem está na ponta.

# agora
## Exercícios, do aquecimento à qualificação

::: exercicio 1. A mudança da biblioteca
Uma biblioteca vai trocar de prédio, e a entrega do novo atrasou seis semanas. Por semana, em milhares: aluguel do prédio antigo, 9, com recibo; transportadora em espera, 4, com contrato; cinco pessoas da equipe paradas na arrumação, que estariam catalogando o acervo, 6. Quanto custa o atraso?
:::

::: solucao
Saem do caixa 13 por semana, ou 78 em seis semanas. Os 6 da equipe não saem do caixa: a folha seria paga do mesmo jeito. São o valor do trabalho que deixou de ser feito. Com eles, o total é 19 por semana e 114 em seis.

Mostre as duas linhas. Se alguém perguntar "quanto economizamos se o prédio sair amanhã?", a resposta em dinheiro é 13 por semana. E procure o que falta: quantas pessoas deixaram de usar a biblioteca. Isso não cabe em nenhuma das três linhas.
:::

::: exercicio 2. Qual é o relógio?
Um sistema de matrícula cresce de 0 a 12 de ganho por semana em oito semanas, e depois fica em 12. O ano letivo termina 40 semanas depois da data planejada, e o sistema será refeito. A entrega vai atrasar cinco semanas. Calcule a perda se o fim é fixo. Depois, calcule supondo que o ganho dependesse do calendário.
:::

::: solucao
**Fim fixo.** Perdem-se as cinco últimas semanas, todas na fase madura: $5 \times 12 = 60$.

**Calendário.** Perdem-se as cinco primeiras, durante a subida. O ganho na semana $t$ é $12t/8$, e a área é $\tfrac{12}{8}\cdot\tfrac{5^2}{2} = 18{,}75$.

A diferença é de mais de três vezes. Quem disser "são as semanas fracas" está usando o relógio errado para um sistema com data para acabar.
:::

::: exercicio 3. Que antecedência?
Use as durações da tabela: 10 semanas com chance de 20%, 13 com 40%, 16 com 20%, 20 com 15% e 26 com 5%. Uma multa cobra 30 por semana de atraso, e chegar cedo custa 2 por semana. Quando começar? E se a multa for de 60?
:::

::: solucao
O nível de proteção é $30/32 = 93{,}75\%$. As chances acumuladas são 20%, 60%, 80%, 95% e 100%. A primeira que alcança 93,75% é a de 20 semanas.

Com multa de 60, o nível é $60/62 = 96{,}8\%$, e só 26 semanas alcançam. **Dobrar a multa antecipou o começo em seis semanas**, porque a cauda da distribuição é longa. Reduzir a chance do caso de 26 semanas, por exemplo com um protótipo da integração mais incerta, pode sair mais barato do que comprar essa antecedência.
:::

::: exercicio 4. A data que faz decidir
Uma tarefa custa 50 e deixa de perder 4 por semana. A diretoria pesa o trimestre que vem com $\beta = 0{,}8$. Mostre que ela adia. Que multa por semana, criada por fora, a faria agir?
:::

::: solucao
O limite do teorema é $50/54 = 0{,}926$. Como $0{,}8 < 0{,}926$, ela adia, toda semana.

Para agir, é preciso $K \le \beta(K+c+m)$, ou $c + m \ge K(1-\beta)/\beta = 50 \times 0{,}25 = 12{,}5$. Como $c=4$, a cobrança extra precisa ser de 8,5 por semana.

"Cobrança" pode ser simbólica: a obrigação de abrir a reunião seguinte lendo o total perdido desde a última. O teorema diz que ela precisa pesar mais do que o dobro da perda real, o que ajuda a entender por que lembretes gentis não funcionam.
:::

::: exercicio 5. Confira o tribunal
O relatório de 2019 informa que as creches do tipo 1 atendem 188 crianças e as do tipo 2, 376. A tabela logo abaixo usa 376 para o projeto 1, com 79 obras paradas, e 188 para o projeto 2, com 60 obras [@tcu1079, p. 17]. O total da tabela é 74.392 vagas. Quanto muda se o texto estiver certo e a tabela, trocada?
:::

::: solucao
Na tabela, os dois projetos somam $79 \times 376 + 60 \times 188 = 29.704 + 11.280 = 40.984$. Com os valores do texto, $79 \times 188 + 60 \times 376 = 14.852 + 22.560 = 37.412$. O total cai 3.572 e vai a 70.820.

A manchete "75 mil crianças" viraria "71 mil". A conclusão do relatório não muda, e nenhuma das duas versões pode ser escolhida sem ver o projeto das creches. O exercício mostra outra coisa: um número só pode ser corrigido por quem está de fora quando vem com a unidade, a quantidade e o método. Foi o que o tribunal publicou.

Um segundo cuidado: vaga não é criança fora da escola. Parte das crianças pode ter vaga em outro lugar. "Vagas que não existem" é o que a conta sustenta.
:::

::: exercicio 6. Duas dissertações, com lápis na mão
**(a)** Na construtora, o custo mensal de 945.991 reais inclui 316.334 de manutenção do escritório central [@tomas2016, p. 81]. Esse valor deixaria de existir se as obras saíssem na data? Refaça o total para 21,92 meses sem ele.

**(b)** Na obra da universidade, a autora usa 34.056 reais por criança e por ano, o preço médio em clínicas particulares, e calcula o valor dos atendimentos que *aconteceram* [@estumano2019, p. 63-65]. Calcule o valor dos que não aconteceram e compare com o orçamento da obra, de 2.224.814 reais.
:::

::: solucao
**(a)** O escritório central existe para a empresa inteira. Sem atraso, ele continuaria aberto, cuidando de outras obras. A menos que o atraso tenha obrigado a contratar gente ou alugar espaço, não é incremental. Sem ele, são 629.656 por mês e cerca de 13,8 milhões no total, em vez de 20,7. Um terço do resultado estava nessa linha.

Há uma defesa: se o atraso impediu a empresa de começar novas obras, o escritório ficou preso a obras velhas, e o custo verdadeiro é o lucro das obras que não começaram. Pode até ser maior do que 316 mil. Mas é outro número, com outra prova.

**(b)** Previstas 160, atendidas 41, faltaram 119 atendimentos anuais. A 34.056 cada um, são 4.052.664 reais, ou 1,8 vez o orçamento da obra. A perda está nos que faltaram; os 41 foram atendidos.

O resultado tem três fragilidades. Supõe que as 160 crianças apareceriam. Usa o preço de duas clínicas com valores muito diferentes por hora. E não desconta o que a universidade gastaria para atender mais gente. A terceira é a mais importante: o ganho de uma entrega é o benefício *menos* o custo de operar.
:::

::: exercicio 7. Prove que esperar pode valer
Um projeto rende 10 por semana, para sempre, e custa $K$. O preço $K$ cai a uma taxa de $q$ por semana, ou seja, $K(t) = K_0(1-q)^t$. Ignore juros. Mostre que existe uma data em que convém comprar e que, antes dela, esperar é melhor.
:::

::: solucao
Esperar da semana $t$ para a $t+1$ perde 10 e economiza $K(t)-K(t+1) = qK(t)$. Convém esperar enquanto $qK(t) > 10$, isto é, enquanto $K(t) > 10/q$.

Como $K(t)$ diminui sempre, e tende a zero, existe uma primeira semana em que $K(t) \le 10/q$. Dali em diante a desigualdade não volta a valer, porque $K$ continua caindo. Logo, compra-se nessa semana, e nem antes nem depois.

Com $K_0 = 2.000$ e $q = 1\%$, a fronteira é $K = 1.000$, e a compra acontece na semana 69. Se $K_0 \le 10/q$, compra-se já. O exercício é um retrato de armazenamento, painéis solares e modelos de IA: "vai ficar mais barato" é um bom motivo para esperar quando a queda por semana é maior do que a perda por semana, e não por princípio.
:::

## Um caso com mais de uma resposta defensável

::: exercicio 8. O portal do Laboratório Nascente
O laboratório é fictício e os números, em milhares de reais, foram inventados. Um portal para entregar resultados de exames custa 600 e leva 14 semanas, com 30% de chance de levar 20. A mesma equipe tem outro projeto, de 10 semanas, com custo de atraso de 18 por semana, aceito por todos. O que está na mesa:

- **Operação:** a central telefônica gasta 14 por semana só para informar resultados. Há faturas.
- **Comercial:** "perdemos 40 por semana em clientes". Sem fonte. Um teste em duas unidades, por seis semanas, sugeriu 10 por semana, com faixa de 4 a 16.
- **Contratos:** o sistema antigo vence na semana 26. A renovação cobra 180 pelo ano inteiro.
- **Finanças:** prefere esperar o próximo orçamento, em 20 semanas. O dinheiro rende 12% ao ano.
- **Segurança:** quer três semanas de testes antes da publicação. Há 25% de chance de achar uma falha que custaria 100 a mais se aparecesse depois.
- **Direção clínica:** 35 pacientes por semana recebem o resultado dois dias mais tarde. Não quer pôr preço nisso.
- **Engenharia:** dá para entregar em 5 semanas a parte que elimina as ligações.

Recomende uma ordem e diga o que a mudaria.
:::

::: solucao Uma resposta defensável, comentada
**O custo de atraso do portal.** 14 medidos, mais 10 do teste, com faixa: 24 por semana, entre 18 e 30. Os 40 do comercial ficam de fora até terem fonte, com a pergunta de onde vieram.

**Esperar o orçamento.** Vinte semanas a 24 são 480. O contrato vence antes da entrega, com certeza: mais 180. Os juros devolvem 26. Mesmo usando só o que tem fatura, a espera custa 434. Está descartada em qualquer cenário, e é a única conclusão que não depende de nenhuma estimativa disputada.

**Qual projeto primeiro.** Com o portal na frente, o outro atrasa 15,8 semanas em média e perde 284. Com o outro na frente, o portal atrasa 10 semanas e perde 240, e em 30% dos casos passa da semana 26: mais 54. Total, 294. É um empate.

A virada está em 23 por semana. Com 14, o outro vai primeiro. Com 54, o número do comercial, o portal vence com folga. **A ordem depende exatamente do valor que ninguém confirmou.** Quem apresentar 284 contra 294 como resposta não entendeu o próprio cálculo.

**Quebrar o empate cortando o portal.** Primeiro as 5 semanas que eliminam as ligações, depois o outro projeto, depois o resto. Em relação a fazer o portal inteiro primeiro, o outro perde 90, a parte comercial perde 100 e o risco do contrato custa 54. Em compensação, a central para de gastar quase 11 semanas antes, em média, e isso devolve 151. O saldo é 93, contra 284 e 294. A melhor opção não estava na lista de ninguém.

**Segurança.** Os testes evitam 25 em média. Se atrasarem a entrega em três semanas, custam 72. A resposta não é cortar o teste. É fazê-lo durante a construção, e a primeira fatia permite começar cedo. Se a falha puder expor dados de saúde, os 100 estão errados, e a conta deixa de ser o critério.

**Os pacientes.** São 35 pessoas por semana. A linha vai na recomendação, sem conversão. Ela pesa a favor de incluir a entrega de resultados na primeira fatia, se couber.

**O que mudaria a recomendação:** a fatia não ficar pronta em 5 semanas; o contrato aceitar renovação mensal, o que tiraria o degrau; ou o comercial mostrar de onde vêm os 40.

**Como corrigir.** Dois pontos para cada item: separa medido de estimado e trata os 40; vê o degrau da semana 26 e a chance de cruzá-lo; calcula a virada e reconhece o empate; propõe dividir a entrega; mantém os pacientes visíveis sem inventar preço. Perde dois pontos quem entrega uma ordem sem dizer o que a inverteria.
:::

## Para usar na segunda-feira: uma página que cabe em qualquer proposta
Preencha antes da próxima reunião em que alguém disser "vamos ver isso depois". O exemplo é o da câmara fria.

| Campo | Exemplo preenchido (fictício) | O que ele evita |
|---|---|---|
| O que para de acontecer com a entrega | descarte de peixe por temperatura | benefício vago |
| Perda por semana, medida | 4,8 de descarte, mais 1,0 de hora extra | número sem origem |
| Perda por semana, estimada | 1,2; faixa de 0,5 a 3; por quem, em que dia | palpite com cara de fatura |
| O que termina o projeto | nada marcado; perda de calendário | relógio errado |
| Datas em que o preço salta | troca da câmara, prevista para outubro | linha reta |
| O que a espera traria | nada foi apontado | adiamento sem motivo |
| Quem paga a espera | a cooperativa e quem perde o dia de pesca | custo que muda de bolso |
| Valor de virada | 0,19 por semana, contra os juros | precisão gasta no lugar errado |
| Se for "não agora", quando volta e com quem | 15 de março, com a nota de descarte | não fazer disfarçado |

A última linha é a que mais muda reuniões. Aceite o adiamento, e peça a data. Um "não" com data é uma decisão. Um "depois" sem data é um custo sem autor.

Para a conversa, três frases que costumam funcionar melhor do que o número sozinho:

- "Medimos 5,8 por semana. O resto é estimativa minha, e mostro de onde veio."
- "O que você precisaria ver para decidir hoje? Consigo trazer em uma semana?"
- "Se esperarmos até março, terão sido 70, e nada do que sabemos vai ter mudado. É isso que queremos?"

## Um estudo pequeno que dá para fazer
**Pergunta.** Em uma organização, quanto do tempo entre o pedido e o uso é decisão, e quanto é trabalho?

**Método.** Escolha 30 entregas do último ano, sorteadas da lista completa, com as canceladas. Para cada uma, marque cinco datas: pedido, aprovação, início, entrega e primeiro uso de verdade. Peça a duas pessoas que marquem dez delas em separado, para ver se concordam sobre o que conta como "uso".

**Análise.** Compare a mediana de cada trecho, e não a média, porque poucas entregas muito longas a distorcem. Multiplique os trechos de espera por um custo de atraso em faixa. Mostre os pontos, um a um.

**Ameaças à validade.** Pedidos informais não têm data. Entregas canceladas somem dos sistemas. E quem sabe que a fila está sendo medida pode aprovar mais depressa só durante o estudo.

**Cuidado.** O estudo é sobre a fila. Combine por escrito que nenhum nome aparece no resultado. Um relatório que vira ranking de quem demora acaba com a honestidade do próximo.

# lembrar
## O que ainda se discute

::: aberto As estimativas de custo de atraso acertam?
Os relatos mostram que estimar muda a ordem da fila. Não encontramos, nesta busca, um estudo que comparasse o custo de atraso previsto com o medido depois da entrega, em software. O relato mais citado descreve a pressão para cobrar as estimativas e não apresenta essa conferência [@arnoldyuce2013]. **Como investigar:** escolher entregas dos últimos dois anos com estimativa registrada e medir, com a origem de dados que a própria estimativa citou, quanto da perda parou. **Ameaça:** só ficam registradas as estimativas de projetos aprovados. **O que mudaria a prática:** se a ordem se mantém mesmo com valores errados, estimativas grosseiras são suficientes.
:::

::: aberto Velocidade causa sucesso financeiro?
A melhor síntese que lemos mostra que a ligação some quando a velocidade é medida em termos absolutos, e pede que os próximos estudos informem melhor o contexto [@cankurtaran2014, p. 46-47]. **Como investigar:** usar atrasos provocados por algo de fora, como a falência de um fornecedor comum a várias empresas, para comparar produtos parecidos. **Ameaça:** o choque que atrasa também pode mudar o mercado.
:::

::: aberto Quanto da pressa volta como defeito?
A revisão de Oulu encontrou resultados que se contradizem sobre pressão de prazo, e pede estudos com o contexto mais bem descrito [@kuutila2020, p. 2]. **Como investigar:** cruzar, na mesma base de código, as semanas antes de uma data externa com os defeitos encontrados nos seis meses seguintes. **Ameaça:** perto do prazo também se entrega o que é mais difícil. **O que mudaria a conclusão:** defeitos iguais nos dois períodos, em tarefas do mesmo tipo.
:::

## O que faria esta aula mudar de ideia
**"Separe medido de estimado."** A regra supõe que fatura é mais confiável do que julgamento. Isso é verdade para o que foi gasto, e pode ser falso para o que seria evitado. Se testes mostrassem que as faturas da sua área preveem mal a economia real, a coluna da comparação deveria vir primeiro.

**"O adiamento sem motivo é uma despesa."** Supõe que alguém pensou nos motivos e não achou nenhum. Pessoas experientes às vezes sentem que é cedo e não sabem dizer por quê. Dê a elas uma semana e uma pergunta, "o que você precisaria ver?", antes de tratar o silêncio como resposta.

**"Calcular ajuda."** A rede de emergência britânica teve o número desde o começo e atrasou assim mesmo. O número é útil quando existe alguém com poder de mudar a ordem, o contrato ou o escopo. Sem essa pessoa na sala, ele vira decoração.

## Se você guardar quatro perguntas
1. **O que termina este projeto?** Uma perda que já corre, uma data que não se move ou o desgaste dele mesmo. A resposta muda a conta em dez vezes.
2. **Se entregássemos hoje, que linha deixaria de existir no mês que vem?** O resto não é custo de atraso.
3. **O que a espera vai trazer, e em que dia?** Sem resposta, é despesa.
4. **Quem espera, e quem ganha com a espera?** Se são pessoas diferentes, o número sozinho não vai convencer ninguém.
