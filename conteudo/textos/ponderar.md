# ideia
## Um peso é uma taxa de troca
Na primeira passada, o peso foi chamado de opinião. A palavra está certa e deixa uma pergunta aberta: opinião sobre o quê? Quase todo mundo responde "sobre a importância do critério". Essa resposta produz a maior parte dos erros desta aula.

Escreva a conta da escola de música com letras. A sala $a$ tem nota $v_i(a)$ no critério $i$, e $w_i$ é o peso daquele critério:

$$ V(a) = \sum_{i=1}^{n} w_i\, v_i(a), \qquad w_i \ge 0, \quad \sum_{i=1}^{n} w_i = 1 $$

Pergunte agora quanto a escola aceita perder em um critério para ganhar em outro sem mudar a nota final. Se a nota de acesso sobe 1 ponto e a de preço cai $x$ pontos, o total fica igual quando $w_{\text{acesso}} = w_{\text{preço}}\, x$. Logo, $x = w_{\text{acesso}} / w_{\text{preço}}$. **A razão entre dois pesos é um preço**: diz quantos pontos de um critério compram um ponto do outro.

Com os pesos do grupo, 30, 35 e 35, um ponto de acesso vale $35/30 \approx 1{,}17$ ponto de preço. Essa frase pode ser discutida. "Acesso é 35% importante" não pode, porque ninguém sabe o que ela obriga a fazer.

::: definicao Peso, nesta aula
O número que diz quanto **uma unidade da escala** de um critério vale diante de uma unidade da escala de outro. Ele depende da régua usada em cada critério. Se a régua muda, o peso precisa mudar junto para dizer a mesma coisa.
:::

A definição segue a teoria do valor com vários atributos, em que o peso funciona como fator de escala. O manual de análise multicritério do governo britânico coloca o mesmo cuidado em linguagem comum: o peso reflete a distância entre a pior e a melhor opção e o quanto essa distância importa. Por isso, um critério que todos chamam de muito importante, como segurança, pode receber peso baixo quando todas as opções são igualmente seguras [@dodgson2009, p. 63].

## Duas famílias usam a palavra peso e querem dizer coisas diferentes
O manual britânico atribui a virada prática do assunto ao livro de Ralph Keeney e Howard Raiffa, de 1976. Eles deram três peças a quem decide: uma tabela de desempenho, um modo de verificar se os critérios são independentes e um modo de estimar os parâmetros da conta [@dodgson2009, p. 25]. É a família da **soma compensatória**, a desta aula. Nela, ponto ganho de um lado paga ponto perdido do outro.

Existe uma segunda família, nascida em boa parte na França, com métodos como o ELECTRE. Em vez de somar, ela compara opções duas a duas e pergunta se há critérios suficientes a favor de dizer que uma é pelo menos tão boa quanto a outra. Vincent Mousseau, da Universidade Paris-Dauphine, resume a consequência: um valor de peso não tem sentido enquanto a regra que vai usá-lo não for dita [@mousseau1995, p. 4]. Na soma, o peso é fator de escala. No ELECTRE, ele se parece com um número de votos e pode vir acompanhado de um **veto**, que nenhuma maioria derruba [@mousseau1995, p. 2].

| Pergunta | Soma ponderada | Comparação com votos e veto |
|---|---|---|
| O que é o peso? | Taxa de troca entre escalas | Força do critério na votação |
| Mudar a régua muda o peso? | Sim, precisa mudar | Em princípio, não |
| Nota muito alta compensa nota muito baixa? | Sim, sempre | Pode ser barrada por veto |
| Sempre sai uma ordem completa? | Sim | Não; duas opções podem ficar incomparáveis |
| Quando combina com o caso | Perdas pequenas que se pagam | Perdas que o grupo não aceita vender |

As duas famílias não brigam pelo mesmo terreno. A soma serve quando a troca é aceitável. O filtro da primeira passada, "sala sem acesso não concorre", é um jeito de trazer para a soma a parte boa do veto.

Mousseau separa ainda duas posições sobre o que o grupo faz quando dá um peso. Para a **descritiva**, o peso verdadeiro já existe na cabeça da pessoa e o método o descobre. Para a **construtiva**, as preferências não estão prontas, e o trabalho de pesar ajuda a formá-las; o número é uma hipótese de trabalho aceita pelo grupo [@mousseau1995, p. 4-5]. A diferença aparece quando alguém muda de ideia no meio da reunião. Na primeira leitura, houve erro de medida. Na segunda, a reunião funcionou. Na escola de música, Sílvia desceu de 50% para uma faixa de 25% a 35% depois de conferir o orçamento. Esta aula lê a mudança dela pela segunda posição.

::: exemplo As três salas pela regra do voto
Use os mesmos pesos, 30, 35 e 35, como votos. Centro contra Estação: o Centro ganha no preço, com 30 votos; a Estação ganha no som e no acesso, com 70. A regra diz: uma sala é pelo menos tão boa quanto a outra se reunir 60 votos ou mais e se não houver veto. O veto, combinado pelo grupo, é "4 pontos a menos em acesso". A Estação passa pelo teste contra o Centro. O Centro não passa contra a Estação.

Agora a Galeria, com 10, 10 e 0. Contra a Estação, ela ganha no preço e no som, com 65 votos. Passaria. O veto a barra, porque ela perde 8 pontos em acesso. E a Estação só tem 35 votos contra ela. As duas ficam **incomparáveis**. A resposta parece uma fuga e é uma informação: estes critérios não dizem qual é melhor, e o conflito precisa ser decidido por alguém, e não pela conta.

A soma deu 6,8 a 6,5 para o mesmo par e escondeu o conflito em três décimos.
:::

## A soma só vale quando um gosto não depende do outro
Antes dos pesos, há uma condição que quase nenhuma planilha verifica. O manual britânico a formula como pergunta: dá para dar nota a todas as opções em um critério **sem saber** as notas nos outros? Se a resposta for sim para cada critério, a soma é apropriada. Se for não, ela pode ordenar errado [@dodgson2009, p. 36]. O nome técnico é **independência preferencial mútua**.

Repare no que a condição não pede. Dois critérios podem andar juntos no mundo e ser independentes na preferência. Carro com interior caprichado costuma custar mais, e mesmo assim quase todo mundo prefere interior melhor e preço menor, cada coisa avaliada em separado [@dodgson2009, p. 65].

::: exemplo Onde a soma quebra na escola de música
Suponha um critério novo, "piano no local", e outro, "sala isolada para tocar à noite". Com piano, a sala isolada vale muito, porque o coral pode ensaiar às 21h. Sem piano, vale pouco. A nota da sala isolada depende de saber se há piano. O gosto por um critério muda com o outro, e nenhum par de pesos fixos reproduz isso.

Duas saídas, as mesmas que o manual sugere: juntar os dois em um critério só, "ensaiar à noite", ou pôr um mínimo para um deles e deixar o outro na soma.
:::

::: demonstracao Nenhum peso reproduz a preferência do exemplo
Dê nota 1 a "tem" e 0 a "não tem". Chame de $p$ e $s$ os pesos de piano e de sala isolada, e deixe um terceiro critério, preço, com peso $q$. Suponha que, com piano, o grupo aceite perder 3 pontos de preço para ter a sala isolada, e que, sem piano, não aceite perder nem 1.

Com piano: $p + s - 3q > p$, logo $s > 3q$. Sem piano: $s - q < 0$, logo $s < q$. Como $q \ge 0$, as duas desigualdades não podem valer juntas. Nenhuma escolha de pesos serve.
:::

A condição também denuncia a contagem dupla. Se, para dar nota em "conforto", você sente vontade de olhar a nota de "acesso", os dois critérios medem em parte a mesma coisa. O manual britânico usa esse mesmo sinal [@dodgson2009, p. 38].

## Peso, nota, mínimo e desempate são quatro decisões
As planilhas põem tudo na mesma tabela, e as conversas se embaralham. Cada peça tem outro dono e outra prova.

| Peça | Pergunta | Quem responde bem | Como se contesta |
|---|---|---|---|
| Nota | Como esta sala se sai neste critério? | Quem visitou, mediu ou usa | Visitando ou medindo de novo |
| Peso | Quanto vale trocar um critério por outro? | Quem responde pela decisão e quem vive com ela | Mostrando a troca que o número obriga |
| Mínimo | O que não se vende por preço nenhum? | Lei, segurança, quem usa | Mostrando a norma ou a pessoa que fica de fora |
| Desempate | O que fazemos quando a conta não decide? | O grupo, antes de ver as notas | Combinando a regra cedo |

Métodos prontos, como WSJF, RICE e a matriz de impacto e esforço, também embutem pesos, só que fixos e escondidos na fórmula. Eles têm aulas próprias: [aula:wsjf], [aula:rice] e [aula:impactoesforco]. A escolha entre métodos é assunto de [aula:metodosprio]. Aqui o caso é o mais aberto: o grupo escolhe os critérios e os pesos.

## Pôr na mesma régua já é um ato
Há uma leitura que vem da sociologia. Wendy Espeland e Mitchell Stevens chamam de **comensuração** a comparação de coisas diferentes por uma medida comum, e a tratam como processo social e como forma de poder [@espeland1998]. Aluguel, eco e rampa não nascem comparáveis. Alguém os tornou comparáveis quando abriu a planilha.

Isso não condena a planilha. Decidir sem ela também compara, só que em silêncio. A diferença é que a planilha deixa a comparação à vista e, por isso, deixa que alguém a recuse. A inferência é desta aula: o direito de dizer "isto não entra na soma" faz parte do método, e não é um defeito de quem participa.

# imagine
## O que as três visitas mostram e o que elas escondem
**Onde a história acerta.** As três pessoas viram as mesmas salas e trouxeram verdades diferentes. O desacordo mora na troca, e não no fato. É por isso que a reunião da primeira passada separa as notas, que ninguém discute, dos pesos, que todos discutem.

**Onde ela engana.** A cena sugere que cada pessoa carrega um critério: Sílvia é o preço, Murilo é o som, Davi é o acesso. Gente não funciona assim. Davi também paga mensalidade, e Sílvia também ouve o eco. Quando a reunião transforma cada um em advogado de um critério, o peso vira o tamanho da vitória de cada advogado. O jeito de desfazer isso é pedir a **cada pessoa** o conjunto completo de pesos.

**O que ela esconde.** A cadeira de rodas aparece como um dos três olhares, no mesmo nível do aluguel. Para Davi, a porta decide se ele entra. Para os outros dois, ela é uma nota. A planilha dá a mesma forma às duas coisas, e a diferença só volta quando alguém a põe de volta, com um mínimo. A parte sobre a soma que perdoa mostra o que acontece quando ninguém põe.

# preveja
## A faixa encolhe e o peso continua parado
A teoria faz uma previsão exata. Se todas as salas que sobraram custam quase o mesmo, o peso do preço deveria cair, porque a diferença em jogo ficou pequena. As pessoas quase não fazem esse ajuste.

Rüdiger von Nitzsch e Martin Weber testaram isso em 1993. Os participantes não corrigiram os pesos o bastante quando a faixa de valores mudou, e o erro foi maior no método que pergunta a importância diretamente [@vonnitzsch1993]. Para medir o tamanho da falha, a literatura usa um índice de sensibilidade à faixa: 1 significa correção perfeita e 0, nenhuma correção. Na revisão de Jamie Monat, os índices de um estudo de Gregory Fischer, de 1995, ficaram assim: 0,12 quando se pergunta "qual a importância?"; 0,62 no método do salto, que você verá adiante; e entre 0,63 e 0,78 quando se pede uma troca explícita [@monat2009].

| Como se pergunta | Índice (ideal: 1) | O que a pessoa parece responder |
|---|---|---|
| Que importância tem este critério? | 0,12 | Um valor geral, que vale para qualquer lista |
| Que salto você faria primeiro, do pior ao melhor? | 0,62 | Um valor desta lista, corrigido em parte |
| Quanto de um você daria por tanto do outro? | 0,63 a 0,78 | Uma troca concreta |

Monat tira daí uma recomendação que contraria a maioria dos manuais. Já que as pessoas pensam em importância e resistem a corrigi-la, mude a régua: use uma escala **global**, com um ótimo e um péssimo definidos pela experiência de quem decide, e não pela lista do dia [@monat2009]. Com 42 estudantes e funcionários de uma universidade americana, em uma escolha de carro, 6 pessoas puseram um carro pior à frente de um melhor usando saltos e régua local, e nenhuma o fez com importância e régua global. O caso foi montado de propósito para expor a régua local, e o autor diz isso. É uma prova de que o erro pode acontecer, e não de quantas vezes acontece.

A escola de música usa régua global: a nota 0 e a nota 10 de preço foram combinadas pelo grupo e não dependem das três salas. Guarde essa informação, porque ela muda o ponto de virada.

## Dividir um critério em dois aumenta o peso dele
Martin Weber, Franz Eisenführ e Detlof von Winterfeldt pediram pesos para objetivos descritos com mais ou com menos detalhe. As partes mais detalhadas receberam pesos significativamente maiores, com várias técnicas [@weber1988]. O nome é **viés de divisão**.

A revisão de Mika Marttunen, Valerie Belton e Judit Lienert registra que os cinco experimentos sobre divisão que ela encontrou acharam o efeito, e que ele apareceu até quando os participantes foram avisados para evitá-lo [@marttunen2018, p. 7].

Veja o que isso faz com a frase tranquila "vamos usar pesos iguais e pronto".

::: exemplo Pesos iguais, dois formulários, dois vencedores
Com preço, som e acesso, e um terço para cada, a Estação vence o Centro por 6,67 a 6,00. Alguém propõe separar o preço em "aluguel" e "condomínio". Suponha que as notas das duas linhas sejam iguais às do preço. Agora são quatro critérios, com 25% cada:

Centro: $(9 + 9 + 5 + 4)/4 = 6{,}75$. Estação: $(4 + 4 + 8 + 8)/4 = 6{,}00$.

O Centro passou à frente. Ninguém mexeu em nota nenhuma, e todos continuam dizendo que os pesos são iguais. Quem montou o formulário decidiu.
:::

A primeira passada recomenda comparar com pesos iguais, e a recomendação continua boa. Falta o complemento: **iguais entre quais linhas?** Compare com pesos iguais entre os grandes objetivos e confira se nenhum deles foi fatiado mais que os outros.

## O laboratório acha um viés que o campo não achou
Outra previsão comum diz que as pessoas, com preguiça ou insegurança, distribuem pesos parecidos. É o **viés de igualação**. As evidências discordam, e a discordância ensina.

| Estudo | Quem | O que achou |
|---|---|---|
| Rezaei, Arab e Mehregan | 146 estudantes, escolha de transporte | O viés aparece, com força diferente em cinco métodos, e diminui quando os critérios são organizados em níveis [@rezaei2021] |
| Marttunen, Belton e Lienert | 61 aplicações reais em ambiente e energia | Nenhuma evidência do viés [@marttunen2018, p. 34-35] |

Marttunen e colegas foram procurar nos casos que mais convidavam à igualdade, os que põem economia, sociedade e ambiente no topo. Em 12 casos, só 5 dos 55 conjuntos de pesos tinham o menor peso acima de três quartos do maior [@marttunen2018, p. 30]. A explicação que oferecem é plausível: quem não tem interesse na decisão distribui por igual, e estudantes respondendo a um exercício costumam ter pouco interesse. Também avisam que aplicações publicadas são uma amostra pequena e escolhida pela qualidade do registro.

As duas descobertas podem ser verdadeiras. O aviso prático é para a reunião em que as pessoas foram convocadas e não sabem por quê. Pesos quase iguais ali podem ser cansaço, e não equilíbrio.

## A palavra vira número, e o número muda o vencedor
Muitas planilhas pedem "ruim, médio, bom, ótimo" e guardam 1, 2, 3 e 4. A escolha desses números parece inocente. Os rótulos dizem a **ordem**: ótimo é melhor que bom. Não dizem que a distância entre bom e ótimo é igual à distância entre ruim e médio, e a soma supõe exatamente isso.

::: exemplo Dois códigos, dois vencedores
A proposta X é boa nos dois critérios. A proposta Y é ótima em um e ruim no outro. Pesos iguais.

Com 1, 2, 3 e 4: X soma $3 + 3 = 6$, e Y soma $4 + 1 = 5$. Vence X.

Com 1, 2, 4 e 8, um código que respeita a mesma ordem: X soma $4 + 4 = 8$, e Y soma $8 + 1 = 9$. Vence Y.
:::

Nenhum dos dois códigos está errado, porque o rótulo não informa a distância. A saída é a mesma da seção anterior sobre a régua: ancorar cada nível em algo que se vê. "Ótimo: usa tudo sem ajuda. Bom: usa tudo, com ajuda na porta. Médio: usa a sala e não usa o banheiro." Com a descrição na frente, o grupo consegue responder se o passo de médio para bom vale o mesmo que o de bom para ótimo. Se não vale, os números mudam.

## Trocar de método muda o peso e nem sempre muda a escolha
Mari Pöyhönen e Raimo Hämäläinen, de Helsinque, fizeram 407 pessoas pesarem os próprios critérios para três empregos reais ou possíveis, cada uma com cinco métodos. Os pesos variaram com o método. Mesmo assim, a opção em primeiro lugar foi a mesma nos cinco para 281 pessoas, 69% [@poyhonen1997, p. 8].

Leia o número dos dois lados. Em sete de cada dez casos, a briga sobre o método era dispensável. Em três de cada dez, o nome do método decidiu o emprego. A amostra é de voluntários da internet dos anos 1990, na maioria estudantes homens, e com só três opções. O que se leva para a reunião é um teste, e não uma porcentagem: pese de dois jeitos e veja se o primeiro lugar fica.

# rodar
## Cada sala é uma reta, e o vencedor é a borda de cima
O que Davi fez tentando pesos um a um tem uma forma geral. Chame de $w$ o peso do preço. O resto, $1-w$, é dividido por igual entre som e acesso. A nota final de cada sala vira uma reta em $w$:

$$ \begin{aligned} \text{Centro}(w) &= 9w + 4{,}5(1-w) = 4{,}5 + 4{,}5w \\ \text{Estação}(w) &= 4w + 8(1-w) = 8 - 4w \\ \text{Mercado}(w) &= 6w + 5{,}5(1-w) = 5{,}5 + 0{,}5w \end{aligned} $$

```svg alt="Três retas em função do peso do preço. A da Estação desce, a do Centro sobe e as duas se cruzam em 41%. A do Mercado fica sempre abaixo de uma das outras" legenda="Cada reta é uma sala. Para um peso, olhe a reta mais alta: é a vencedora. O traço amarelo segue a borda de cima, que troca de dona uma vez só. O Mercado nunca chega à borda."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><path d="M50 40V250H372" fill="none" stroke="#64748b" stroke-width="2"/><path d="M50 88L178 147L360 52" fill="none" stroke="#facc15" stroke-width="11" stroke-opacity=".35" stroke-linejoin="round"/><path d="M50 88L360 232" stroke="#34d399" stroke-width="3.5"/><path d="M50 214L360 52" stroke="#6aaeff" stroke-width="3.5"/><path d="M50 178L360 160" stroke="#c084fc" stroke-width="3" stroke-dasharray="8 5"/><path d="M178 147V250" stroke="#facc15" stroke-width="2" stroke-dasharray="4 5"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M50 88L178 147L360 52"/></circle><text x="62" y="76" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Estação</text><text x="296" y="62" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">Centro</text><text x="366" y="146" font-size="15" fill="#c084fc" text-anchor="end" font-weight="700">Mercado</text><text x="177.647" y="290" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">virada: 41%</text><text x="50" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="360" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="200" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">peso do preço</text><text x="50" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">nota</text></svg>
```

O vencedor, para cada peso, é a reta mais alta. O ponto de virada é onde duas retas se cruzam na borda de cima: $4{,}5 + 4{,}5w = 8 - 4w$, que dá $w = 3{,}5/8{,}5 = 7/17 \approx 0{,}412$. É o "perto de 41%" da primeira passada, agora com endereço exato.

::: teorema Quem perde o primeiro lugar não volta
Ao mover um peso em linha reta, mantendo as notas e a proporção entre os demais, o conjunto de pesos em que uma opção vence é um intervalo.
:::

::: demonstracao
A opção $a$ vence em $w$ quando $V_a(w) \ge V_b(w)$ para toda outra opção $b$. Cada $V_a - V_b$ é uma função da forma $c + dw$. O conjunto em que $c + dw \ge 0$ é uma meia reta, a reta inteira ou o vazio. A opção vence na interseção desses conjuntos, um para cada $b$. Interseção de meias retas é um intervalo, talvez vazio.
:::

A consequência economiza trabalho. Se a Estação vence com 20% e com 35%, ela vence em tudo o que há no meio, e o grupo não precisa testar 27%. Se perde em 45%, não volta em 60%. **Teste as duas pontas da faixa que o grupo aceita: elas respondem pelo meio.**

## O ponto de virada tem fórmula
Para duas opções quaisquer, separe o critério que você quer mexer. Seja $p$ a nota nele e $r$ a média das outras notas, com os pesos que elas têm entre si. A nota final é $w\,p + (1-w)\,r$. Igualando as duas opções:

$$ w^{*} = \frac{r_b - r_a}{(p_a - p_b) + (r_b - r_a)} $$

Com $a$ = Centro e $b$ = Estação: $p_a - p_b = 9 - 4 = 5$ e $r_b - r_a = 8 - 4{,}5 = 3{,}5$. Dá $3{,}5/8{,}5$, o mesmo número.

A fórmula ensina onde mora a robustez. O ponto de virada fica longe quando a vantagem de um lado é grande diante da do outro. Se as duas vantagens forem iguais, a virada cai em 50%, qualquer que seja o tamanho delas. Então a **distância** até a virada mede a firmeza da escolha quanto ao peso, e não o placar: 6,40 contra 6,30 parece um empate técnico porque o peso 40% está a pouco mais de 1 ponto da virada.

Triantaphyllou e Sánchez, citados na aula, estudaram essa pergunta para vários métodos, com pesos e notas imprecisos. A ideia de procurar a **menor mudança que troca o vencedor** vem dessa linha.

## Todos os pesos de uma vez
Mexer só no preço deixa som e acesso presos um ao outro. Para olhar todos os pesos possíveis, desenhe um triângulo. Cada canto é um critério com 100%. Cada ponto de dentro é uma combinação que soma 100%.

```svg alt="Triângulo com um canto para cada critério. Um pedaço perto do canto do preço é do Centro; o resto é da Estação. Os pesos do grupo ficam dentro da área da Estação" legenda="Cada ponto é uma combinação de pesos; perto de um canto, aquele critério domina. A cor e o nome dizem quem vence. O Mercado não aparece, porque não tem área nenhuma."
<svg viewBox="0 0 400 340" font-family="system-ui"><rect width="400" height="340" fill="#0f1419"/><polygon points="106,200 50,290 350,290 283,183" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><polygon points="200,50 106,200 283,183" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="34" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">só preço</text><text x="56" y="316" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">só som</text><text x="344" y="316" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">só acesso</text><text x="200" y="130" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">Centro</text><text x="200" y="152" font-size="16" fill="#e6edf3" text-anchor="middle">34,7%</text><text x="200" y="254" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">Estação</text><text x="200" y="276" font-size="16" fill="#e6edf3" text-anchor="middle">65,3%</text><circle cx="200" cy="218" r="7" fill="#facc15" stroke="#0f1419" stroke-width="2"/><path d="M208 213L312 150" stroke="#facc15" stroke-width="1.5"/><text x="394" y="142" font-size="15" fill="#facc15" text-anchor="end">pesos do grupo</text></svg>
```

O Centro vence quando $9p + 5s + 4a > 4p + 8s + 8a$, isto é, quando $5p > 3s + 4a$. Na borda entre preço e som, a virada fica em $p = 3/8$. Na borda entre preço e acesso, em $p = 4/9$. A região do Centro é um triângulo pequeno no canto do preço, com lados de $5/8$ e $5/9$ dos lados do grande. A área é o produto: $25/72 \approx 34{,}7\%$. A Estação fica com os outros 65,3%.

O programa confere a conta de outro jeito: percorre todas as combinações de pesos inteiros, de 1 em 1 ponto.

```python rodar
from fractions import Fraction as F

salas = {"Centro": (9, 5, 4), "Estação": (4, 8, 8), "Mercado": (6, 6, 5)}


def nota(sala, pesos):
    return sum(p * n for p, n in zip(pesos, salas[sala]))


def percorrer(passo):
    vitorias = dict.fromkeys([*salas, "empate"], 0)
    for p in range(passo + 1):
        for s in range(passo + 1 - p):
            pesos = (p, s, passo - p - s)
            notas = {x: nota(x, pesos) for x in salas}
            topo = max(notas.values())
            quem = [x for x in salas if notas[x] == topo]
            vitorias[quem[0] if len(quem) == 1 else "empate"] += 1
    return vitorias


conta = percorrer(100)
total = sum(conta.values())
print("combinações de pesos:", total)
for quem, n in conta.items():
    print(f"{quem:8} {n:5}  {100 * n / total:5.1f}%")

virada = F(8 - F(9, 2), (9 - 4) + (8 - F(9, 2)))
print("virada com som = acesso:", virada, round(float(virada), 4))
```

O Mercado não ganha em nenhuma das 5.151 combinações. A primeira passada disse que ele não vence com os pesos testados. Agora dá para afirmar mais.

::: demonstracao O Mercado não vence com peso nenhum
Tome a média entre Centro e Estação: preço $(9+4)/2 = 6{,}5$; som $(5+8)/2 = 6{,}5$; acesso $(4+8)/2 = 6$. O Mercado tem 6, 6 e 5. Ele perde nos três. Para quaisquer pesos, então, a nota do Mercado fica abaixo da média das notas das outras duas. Se está abaixo da média, está abaixo de pelo menos uma delas. Logo, nunca é a primeira.
:::

O argumento serve para limpar listas longas sem discutir peso: uma opção batida em tudo por uma **mistura** de outras pode sair. Cuidado com o motivo da saída. Ela não pode ser a melhor **por esta soma**. Se o Centro e a Estação forem alugados amanhã, o Mercado volta a ser a escolha. Guarde a ficha.

A ideia de explorar o espaço de pesos em vez de fixar um ponto tem método e nome. Risto Lahdelma e Pekka Salminen propuseram uma análise para decisões em grupo em que ninguém precisa declarar pesos: o método descreve quais valorações tornam cada opção a preferida [@lahdelma2001]. Em vez de "a Estação venceu", o relatório passa a dizer "quem vê o mundo assim escolhe a Estação; quem vê assim escolhe o Centro".

::: limite 65% da área não é 65% de chance
A área do triângulo trata todos os pesos como igualmente plausíveis. Ninguém do grupo defende preço com 0% ou com 98%. O número diz quão larga é a região que apoia cada sala, e nada sobre a probabilidade de a escolha ser boa. Para usar a área como argumento, corte antes o triângulo na faixa que as pessoas aceitam. No caso da escola, com preço entre 20% e 35%, som e acesso iguais, a Estação fica com toda a faixa.
:::

## As notas também tremem
A primeira passada mexeu nos pesos e deixou as notas paradas. Quem visitou a sala às 15h ouviu um eco diferente do das 19h. Suponha que cada uma das nove notas possa estar errada em 1 ponto, para mais ou para menos, ou estar certa, com as três possibilidades tendo o mesmo peso. São $3^9 = 19.683$ cenários, e o computador passa por todos.

```python rodar
from itertools import product

salas = {"Centro": (9, 5, 4), "Estação": (4, 8, 8), "Mercado": (6, 6, 5)}


def primeiro_lugar(pesos):
    faixas = {}
    for sala, notas in salas.items():
        contas = {}
        for erro in product((-1, 0, 1), repeat=3):
            n = [a + b for a, b in zip(notas, erro)]
            t = sum(p * x for p, x in zip(pesos, n))
            contas[t] = contas.get(t, 0) + 1
        faixas[sala] = contas
    vence = dict.fromkeys(salas, 0)
    for (c, i), (e, j), (m, k) in product(*(f.items() for f in faixas.values())):
        if e > max(c, m):
            vence["Estação"] += i * j * k
        elif c > max(e, m):
            vence["Centro"] += i * j * k
        elif m > max(c, e):
            vence["Mercado"] += i * j * k
    return vence


for pesos in ((30, 35, 35), (40, 30, 30), (50, 25, 25)):
    v = primeiro_lugar(pesos)
    v["empate"] = 27**3 - sum(v.values())
    print(pesos, {s: f"{100 * n / 27**3:.1f}%" for s, n in v.items()})
```

Com os pesos do grupo, a Estação continua em primeiro em 87% dos cenários. Com 40% para o preço, em menos da metade. O peso de 40% parecia escolher a Estação, e o que ele fazia era deixar a escolha com o acaso de uma visita. Repare também no Mercado: com as notas exatas, nunca vence; com notas que tremem, vence em 3% a 6% dos casos. A demonstração anterior vale para as notas escritas, e não para o mundo.

O tremor de 1 ponto é uma suposição da aula. Meça o seu: peça a duas pessoas que deem notas em separado e use a diferença entre elas.

::: experimento Faça com uma decisão que já aconteceu
Pegue uma planilha de escolha de fornecedor, ferramenta ou candidato a projeto que a equipe já usou. (1) Ache o ponto de virada de cada critério, um por vez, com a fórmula. (2) Anote o critério cuja virada está mais perto do peso usado. (3) Pergunte a três pessoas, sem mostrar a conta, que faixa elas aceitariam para esse critério. Se a virada cair dentro da faixa, a decisão dependia de um número que ninguém discutiu.
:::

# linhas
## O salto: um jeito de tirar pesos sem perguntar o que é importante
O método do salto, ou *swing weighting*, corrige parte do erro da faixa porque põe a faixa dentro da pergunta. O manual britânico registra que a maioria dos defensores da análise multicritério o usa [@dodgson2009, p. 63]. Aqui está o roteiro, preenchido para a escola. Os aluguéis são inventados: Centro R\$ 1.500 por mês, Mercado R\$ 3.000, Estação R\$ 4.000. O grupo combinou que R\$ 1.000 vale nota 10 e que cada R\$ 500 a mais tira 1 ponto.

1. **Monte a pior sala possível com os piores valores da lista.** Aluguel de R\$ 4.000, som 5, acesso 4. Ela não existe; é um ponto de partida.
2. **Pergunte: se você pudesse melhorar uma coisa só, do pior ao melhor da lista, qual seria a primeira?** Baixar o aluguel de R\$ 4.000 para R\$ 1.500, levar o som de 5 para 8 ou levar o acesso de 4 para 8. O grupo escolhe o aluguel. Esse salto recebe 100.
3. **Compare os outros saltos com o primeiro.** Levar o acesso de 4 para 8 vale quanto, se o aluguel vale 100? O grupo diz 93. O som, de 5 para 8? 70.
4. **Escreva em silêncio antes de falar.** Cada pessoa anota o número. Depois todos mostram ao mesmo tempo, quem deu os extremos explica e o grupo conversa. O manual descreve esse procedimento e deixa a palavra final com quem responde pela decisão [@dodgson2009, p. 64].
5. **Traduza para a régua global.** Divida cada salto pela distância que ele cobriu: aluguel $100/5 = 20$; acesso $93/4 \approx 23{,}3$; som $70/3 \approx 23{,}3$. Normalizando, 30%, 35% e 35%.

São os pesos do grupo. Repare que o maior salto foi o do aluguel e que o aluguel terminou com o menor peso. As duas frases são verdadeiras: ele tem a maior distância em jogo e o menor valor por ponto.

```svg alt="Três réguas verticais de 0 a 10. No preço, a faixa marcada vai de 4 a 9; no som, de 5 a 8; no acesso, de 4 a 8" legenda="Cada coluna é a régua inteira, de 0 a 10. A parte colorida é a distância entre a pior e a melhor sala. O salto mede essa distância; o peso divide o salto pelos pontos percorridos."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">O maior salto não é o maior peso</text><rect x="48" y="66" width="44" height="160" rx="6" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="48" y="82" width="44" height="80" fill="#6aaeff" fill-opacity=".75"/><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="3s" repeatCount="indefinite" path="M70 162V82"/></circle><text x="70" y="54" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">preço</text><text x="97" y="88" font-size="15" fill="#a9b7c6" text-anchor="start">9</text><text x="97" y="167" font-size="15" fill="#a9b7c6" text-anchor="start">4</text><text x="70" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">5 pontos</text><text x="70" y="274" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">salto: 100</text><text x="70" y="298" font-size="15" fill="#6aaeff" text-anchor="middle">20 por ponto</text><rect x="178" y="66" width="44" height="160" rx="6" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="178" y="98" width="44" height="48" fill="#facc15" fill-opacity=".75"/><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="3s" repeatCount="indefinite" path="M200 146V98"/></circle><text x="200" y="54" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">som</text><text x="227" y="104" font-size="15" fill="#a9b7c6" text-anchor="start">8</text><text x="227" y="151" font-size="15" fill="#a9b7c6" text-anchor="start">5</text><text x="200" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">3 pontos</text><text x="200" y="274" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">salto: 70</text><text x="200" y="298" font-size="15" fill="#facc15" text-anchor="middle">23,3 por ponto</text><rect x="308" y="66" width="44" height="160" rx="6" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="308" y="98" width="44" height="64" fill="#34d399" fill-opacity=".75"/><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="3s" repeatCount="indefinite" path="M330 162V98"/></circle><text x="330" y="54" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">acesso</text><text x="357" y="104" font-size="15" fill="#a9b7c6" text-anchor="start">8</text><text x="357" y="167" font-size="15" fill="#a9b7c6" text-anchor="start">4</text><text x="330" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">4 pontos</text><text x="330" y="274" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">salto: 93</text><text x="330" y="298" font-size="15" fill="#34d399" text-anchor="middle">23,3 por ponto</text></svg>
```

## Leia a troca em dinheiro antes de assinar
Agora o peso pode ser posto à prova. Um ponto de preço vale R\$ 500 por mês. Um ponto de acesso vale $35/30$ de um ponto de preço, ou seja, cerca de R\$ 583 por mês. O mesmo vale para o som.

Da sala do Centro para a da Estação, a escola ganha 3 pontos de som e 4 de acesso: 7 pontos, que o grupo avalia em $7 \times 583 \approx$ R\$ 4.083 por mês. O aluguel sobe R\$ 2.500. Sobra folga de R\$ 1.583. Se a Estação custasse até R\$ 5.583, o grupo ainda diria que ela vale a pena.

| Peso do preço | Um ponto de acesso vale, por mês | Os 7 pontos valem | Aluguel a mais | Escolha |
|---|---|---|---|---|
| 30% | R\$ 583 | R\$ 4.083 | R\$ 2.500 | Estação |
| 40% | R\$ 375 | R\$ 2.625 | R\$ 2.500 | Estação, por R\$ 125 |
| 50% | R\$ 250 | R\$ 1.750 | R\$ 2.500 | Centro |

A tabela muda a conversa com Sílvia. "O preço tem de valer 50%" soa como prudência. "Passar de um acesso ruim para um bom não vale mais que R\$ 1.000 por mês", que é o que os 50% dizem ($4 \times 250$), é uma frase que ela pode aceitar ou recusar com clareza. **Nunca aprove um peso sem ler a troca que ele obriga.** Se a tradução parece absurda, o peso está errado, por mais razoável que o percentual pareça.

A tradução tem limite. Ela supõe que cada R\$ 500 doem igual, do primeiro ao último. Se a escola tem R\$ 4.200 de verba, passar de R\$ 4.000 para R\$ 4.500 não tira 1 ponto: acaba com a escola. O orçamento máximo é filtro, como a primeira passada fez ao conferir a verba antes da nota.

## A mesma frase, 50%, em duas réguas
Muita planilha faz a nota pela régua local: a melhor da lista recebe 10, a pior recebe 0, e o resto fica no meio. Veja o que acontece com o pedido de Sílvia.

| | Preço | Som | Acesso |
|---|---|---|---|
| Centro | 10 | 0 | 0 |
| Estação | 0 | 10 | 10 |
| Mercado | 4 | 3,3 | 2,5 |

Nessa régua, o Centro soma $10w$ e a Estação soma $10(1-w)$. A virada está em **50%**, e não em 41%. O pedido "o preço tem de valer 50%" escolhe o Centro em uma régua e dá empate na outra. As salas são as mesmas, as pessoas são as mesmas e a frase é a mesma.

Para passar de uma régua à outra sem mudar a preferência, multiplique cada peso pela faixa que a régua local esticou e normalize. As faixas são 5 pontos no preço, 3 no som e 4 no acesso. Os pesos 30, 35 e 35 viram 150, 105 e 140, isto é, 38,0%, 26,6% e 35,4%. É essa a conta que as pessoas dos experimentos da parte de previsão deixaram de fazer.

A regra para a ata cabe em uma linha: **escreva o que vale 0 e o que vale 10 ao lado do peso.** Peso sem régua não pode ser conferido por quem não estava na sala.

## Por que o grupo pode concordar na sala sem concordar no peso
A reunião da primeira passada terminou com uma frase rara: "não concordamos no peso, e concordamos na sala". O manual britânico recomenda exatamente esse caminho quando falta consenso: levar dois ou mais conjuntos de pesos em paralelo, porque muitas vezes se chega ao acordo sobre a opção sem acordo sobre os pesos [@dodgson2009, p. 65]. Há um resultado curto por trás.

::: teorema Se cada pessoa escolhe a mesma opção, qualquer média dos pesos também escolhe
Sejam $w^1, \dots, w^m$ os pesos de $m$ pessoas. Se a opção $a$ supera $b$ com cada um deles, ela supera $b$ com qualquer média ponderada $\bar{w} = \sum_k \lambda_k w^k$, em que $\lambda_k \ge 0$ e $\sum_k \lambda_k = 1$.
:::

::: demonstracao
A diferença $D(w) = \sum_i w_i\,(v_i(a) - v_i(b))$ é linear nos pesos. Então $D(\bar{w}) = \sum_k \lambda_k D(w^k)$. Cada $D(w^k)$ é positivo, e uma média de números positivos é positiva.
:::

O caminho contrário engana. Quando as pessoas **não** escolhem a mesma opção, a média dos pesos pode eleger uma que ninguém pôs em primeiro.

::: exemplo A média que ninguém pediu
Duas pessoas, dois critérios. X tem notas 10 e 0; Y tem 0 e 10; Z tem 6 e 6. Ana usa pesos 90 e 10: X faz 9, Z faz 6, Y faz 1. Beto usa 10 e 90, e escolhe Y. A média dos pesos é 50 e 50: X e Y fazem 5, e Z faz 6. Z vence.

Pode ser ótimo: Z é a segunda de ambos, e ninguém sai perdendo tudo. Pode ser péssimo: se o problema pedia escolher um rumo, a média escolheu não ter rumo. O erro é apresentar Z como "o que os pesos do grupo mostraram", sem dizer que ela não era a primeira de ninguém.
:::

Por isso, publique os vencedores **por pessoa** antes da média. São três linhas a mais na ata. Um grupo da Universidade Federal de Pernambuco, que trabalha com escolhas públicas e industriais, foi além: o método FITradeoff pergunta só o que falta para eliminar opções, aceita respostas parciais e para quando sobra uma [@almeida2023, p. 2-3]. Ninguém precisa declarar 35%. Precisa dizer entre quais valores está disposto a trocar, e muitas vezes isso já decide.

## Quando cada pessoa puxa o peso para o seu lado
A média tem outra fraqueza: ela premia o exagero. Suponha que Sílvia queira de verdade 35% para o preço e que Murilo e Davi digam 25%. A média é 28,3%, longe da virada. Se Sílvia prefere o Centro e conhece a conta, ela pode escrever um número maior. Para levar a média a 41,2%, precisaria declarar $3 \times 41{,}2 - 50 \approx 73{,}6$%. Com três pessoas parece absurdo e chamaria atenção. Se ela combinar com um colega, 57 e 42 já servem. Os números chamam menos atenção, e a ata registra "média dos pesos do grupo".

A **mediana**, o valor do meio, tira esse prêmio.

::: teorema Exagerar não puxa a mediana para o seu lado
Com um número ímpar de pessoas e um peso só em discussão, quem quer um valor acima da mediana não consegue aumentá-la declarando ainda mais.
:::

::: demonstracao
A mediana é o valor que tem metade das outras respostas de cada lado. Quem já está acima dela continua acima ao declarar um número maior. A ordem das respostas em volta do meio não muda, e a mediana fica igual. A única mudança que essa pessoa pode provocar é declarar um valor abaixo da mediana, o que a empurraria para o lado oposto ao que deseja. O mesmo vale, invertido, para quem está abaixo.
:::

O resultado tem limites claros. Ele cobre uma pessoa por vez e um peso por vez. Uma maioria combinada continua mandando, como manda em qualquer votação. E, com vários pesos, a mediana de cada um pode dar um conjunto que não soma 100% e que ninguém escolheu. Para grupos pequenos, a defesa mais barata continua sendo a do roteiro: escrever em silêncio, mostrar ao mesmo tempo e pedir a razão a quem ficou nos extremos.

## O que a lei brasileira faz com os pesos
No setor público, o peso é regra escrita. A Lei 14.133, de 2021, chama de **técnica e preço** o julgamento que pondera as duas notas. A redação usada aqui é a da página da Câmara dos Deputados, lida em 28/12/2026. Três dispositivos interessam a esta aula.

- O artigo 36 exige fatores objetivos previstos no edital, e que um estudo técnico preliminar demonstre que a qualidade acima do mínimo é relevante. O peso da proposta técnica tem teto de 70% [@lei14133, art. 36].
- O artigo 37, parágrafo 2º, trata de certos serviços intelectuais acima de um valor que é atualizado por decreto. Se o julgamento for por técnica e preço, a proporção é de 70% para a técnica [@lei14133, art. 37].
- As notas de quesitos qualitativos vêm de banca com pelo menos três membros [@lei14133, art. 37].

A nota técnica continua sendo a parte frágil. Ana Beatriz Franzero, em monografia de especialização na Universidade Federal de Minas Gerais, leu 33 decisões do Tribunal de Contas da União, de 1993 a 2024. Conclui que a lei lista o que pode receber ponto e quase não diz como pontuar, e que o Tribunal preencheu o vazio com diretrizes, caso a caso [@franzero2025, p. 5]. O problema jurídico é o desta aula: um peso conferido sobre uma nota sem régua não confere nada.

Traduza um 70/30 com o método desta aula antes de aceitá-lo. Suponha que a nota de preço caia 10 pontos a cada R\$ 100 mil. Cada ponto técnico vale $70/30 \approx 2{,}33$ pontos de preço, ou cerca de R\$ 23 mil. A comissão pagaria isso por um certificado a mais na equipe? A pergunta está no espírito do que o Tribunal de Contas da União cobra: os fatores de ponderação precisam ser fundamentados no processo, para mostrar que são razoáveis e que não encarecem a compra por diferenças técnicas sem substância [@tcu2026].

O texto da lei separa ainda o mínimo da nota. A qualidade técnica que entra na conta é a das propostas "que superarem os requisitos mínimos". É o filtro antes da soma, em lei. Para um edital de verdade, procure a área jurídica: esta seção explica a lógica, e não substitui parecer.

## O mesmo cuidado em uma escolha de arquitetura
As planilhas de tecnologia repetem os defeitos da escola de música com vocabulário mais sério. Veja um caso fictício. O Banco Alameda compara dois modos de avisar outros sistemas sobre um pagamento: chamada direta e fila de mensagens. A equipe lista seis critérios: custo mensal, tempo de resposta, disponibilidade, resiliência, tolerância a falhas e conhecimento da equipe. Pesos iguais, "para não favorecer ninguém".

Passe as perguntas desta aula, na ordem.

1. **Contagem dupla.** Disponibilidade, resiliência e tolerância a falhas sobem e descem juntas. São três linhas para uma preocupação, que ficou com metade do peso. Quem gosta da fila já ganhou, e ninguém percebeu.
2. **Mínimo.** O pagamento precisa ser avisado em até 2 segundos, por contrato. Isso é filtro. Acima do filtro, responder em 200 ou em 300 milissegundos talvez não valha nada para quem paga.
3. **Régua.** Uma nota 9 em disponibilidade quer dizer o quê? Troque por minutos parados por ano. Agora a diferença entre 7 e 9 tem tamanho, e alguém do negócio consegue dizer quanto ela vale.
4. **Independência.** O valor de conhecer mensageria depende de escolher a fila. "Conhecimento da equipe" precisa ser avaliado por opção: esta equipe consegue operar **esta** opção às três da manhã?
5. **Troca lida em voz alta.** "Estamos dizendo que 100 minutos a menos de parada por ano valem R\$ 8 mil por mês." O diretor de pagamentos pode responder a essa frase. À frase "resiliência tem peso 17%", ele só pode acenar com a cabeça.

Restam três ou quatro critérios que se distinguem, com unidades e com donos. A escolha ficou menor, e a conversa ficou melhor.

## A ata que outra pessoa consegue refazer
| Campo | Exemplo preenchido |
|---|---|
| Decisão | Alugar a sala da Estação por 12 meses |
| Mínimos | Aluguel até R\$ 4.200. Acesso 6 ou mais, com visita de quem usa cadeira de rodas |
| Critérios e réguas | Preço: 0 = R\$ 6.000, 10 = R\$ 1.000. Som: 0 = não se ouve a fala, 10 = estúdio. Acesso: 0 = não entra, 10 = usa tudo sem ajuda |
| Independência | "Dá para avaliar o som sem saber o aluguel?" Sim, nos três pares |
| Pesos por pessoa | Preço: Sílvia, 25% a 35%; Murilo e Davi, 20% a 30%. O resto por igual |
| Troca em dinheiro | Com 30%, um ponto de acesso vale R\$ 583 por mês. Lido em voz alta e aceito |
| Quem deu as notas | Duas pessoas por sala, em separado; maior diferença: 1 ponto |
| Virada mais próxima | Preço em 41%. Fora da faixa de todos |
| Se as notas errarem em 1 ponto | A Estação segue em primeiro em 87% dos cenários |
| O que não coube na conta | Vizinhança à noite; relação com o dono |
| Refazer se | O aluguel subir, a turma crescer ou aparecer outra sala |

O caso é fictício, e o Centro e o Mercado aparecem na conta porque o mínimo de acesso foi posto só na segunda parte da história. Em uma decisão real, o filtro vem antes, e os dois teriam saído.

# quebre
## O zero de Davi mostra o que a soma não sabe dizer
A Galeria quase empatou porque a soma trata toda perda como paga. A teoria não esconde isso: compensar é a definição do método. O manual britânico descreve a saída usada na primeira passada, o nível mínimo, e acrescenta um ganho que passa despercebido. Quando todas as opções estão acima do mínimo, a condição de independência também fica mais fácil de cumprir [@dodgson2009, p. 36].

No caso da sala, há ainda uma lei. A Lei Brasileira de Inclusão determina que edificações de uso coletivo já existentes garantam acessibilidade em suas dependências e serviços, segundo as normas vigentes [@lei13146, art. 57]. Dar peso a um dever legal é comprar o descumprimento com um aluguel menor. Se um critério tem a forma "a lei obriga", ele não entra na soma. Como a regra se aplica a cada prédio é pergunta para quem é da área jurídica e para quem faz laudo de acessibilidade.

Há um sinal de que um critério está no lugar errado. Pergunte: **existe algum desconto que faria este zero ser aceitável?** Se a resposta honesta é não, é mínimo. Se é sim, é peso, e a pessoa que vai conviver com o zero precisa estar na sala quando o desconto for dito.

## Peso declarado e influência real podem não ter relação
Paolo Paruolo, Michaela Saisana e Andrea Saltelli abriram seis índices famosos e perguntaram: o que cada critério pesa **de fato** no resultado? Usaram uma medida de influência, a fração da variação do índice que sumiria se aquele critério ficasse fixo. Os pesos declarados quase nunca coincidiram com ela [@paruolo2013, p. 2-3].

O exemplo que eles inventam mostra o mecanismo. Uma diretora dá peso igual a pesquisa, ensino e administração, já na mesma régua. Ensino e administração andam juntos, com correlação de 0,7. A influência da pesquisa fica em 0,227, e a de cada um dos outros, em 0,657. A fórmula diz "iguais", e o resultado diz "ensino vale quase o triplo" [@paruolo2013, p. 4]. Refizemos a conta para esta aula, e ela fecha.

No ranking universitário do Times de 2008, a razão entre docentes e estudantes, que devia representar o ensino, tinha peso declarado de 20%. A influência, posta na mesma soma de 100%, ficou em 9% [@paruolo2013, p. 17]. No índice de desenvolvimento humano de 2009, pesos de 11% a 33% produziram quatro influências quase iguais [@paruolo2013, p. 18-19].

```svg alt="Barras em pares. Pesquisa, ensino e administração têm peso de 33%. A influência é 0,23 para pesquisa e 0,66 para cada um dos outros dois" legenda="Exemplo inventado por Paruolo, Saisana e Saltelli. O contorno tracejado é o peso escrito; a barra cheia é a parte da variação que sumiria se o critério ficasse fixo. As influências não precisam somar 1."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">A fórmula diz igual; o resultado, não</text><text x="20" y="62" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">pesquisa</text><rect x="20" y="70" width="143" height="14" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 4"/><text x="171.19" y="83" font-size="15" fill="#6aaeff" text-anchor="start">0,33</text><rect x="20" y="88" width="98" height="14" fill="#facc15"/><text x="125.61" y="101" font-size="15" fill="#facc15" text-anchor="start">0,23</text><text x="20" y="128" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">ensino</text><rect x="20" y="136" width="143" height="14" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 4"/><text x="171.19" y="149" font-size="15" fill="#6aaeff" text-anchor="start">0,33</text><rect x="20" y="154" width="283" height="14" fill="#facc15"/><text x="310.51" y="167" font-size="15" fill="#facc15" text-anchor="start">0,66</text><text x="20" y="194" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">administração</text><rect x="20" y="202" width="143" height="14" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 4"/><text x="171.19" y="215" font-size="15" fill="#6aaeff" text-anchor="start">0,33</text><rect x="20" y="220" width="283" height="14" fill="#facc15"/><text x="310.51" y="233" font-size="15" fill="#facc15" text-anchor="start">0,66</text><rect x="60" y="260" width="24" height="12" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 4"/><text x="92" y="272" font-size="15" fill="#a9b7c6" text-anchor="start">peso dito</text><rect x="230" y="260" width="24" height="12" fill="#facc15"/><text x="262" y="272" font-size="15" fill="#a9b7c6" text-anchor="start">influência</text></svg>
```

São duas causas, e as duas aparecem em planilha de escritório.

- **Pouca variação.** Se todas as propostas têm nota entre 7 e 8 em segurança, o peso de 40% dado a ela quase não move o resultado. O critério está lá para tranquilizar.
- **Critérios que andam juntos.** Se "experiência", "porte" e "número de clientes" sobem e descem juntos, a empresa grande recebe três vezes pelo mesmo tamanho.

O teste cabe em cinco minutos: retire o critério e veja se a ordem muda. Se tirar "segurança", que pesa 40%, não troca posição nenhuma, a reunião precisa saber.

## Uma proposta que não ganha pode decidir quem ganha
Muitos editais pontuam o preço em relação ao **menor preço recebido**. Parece justo. O programa abaixo tem duas propostas, metade do peso em preço e metade em qualidade. Depois chega uma terceira, barata e ruim, sem nenhuma chance.

```python rodar
propostas = {"Norte": (100, 6), "Sul": (130, 8)}


def placar(lista):
    menor = min(preco for preco, _ in lista.values())
    return {
        nome: round(50 * menor / preco + 50 * qualidade / 10, 1)
        for nome, (preco, qualidade) in lista.items()
    }


print("só as duas:", placar(propostas))
for preco in (90, 80, 70):
    com_leste = {**propostas, "Leste": (preco, 1)}
    notas = placar(com_leste)
    vence = max(notas, key=notas.get)
    print(f"Leste a {preco}: {notas} vence {vence}")
```

Sozinhas, Norte vence por 80 a 78,5. Com a proposta de Leste a 80, vence Sul. Leste fica em último e trocou o vencedor. O nome técnico é **reversão de ordem**: a comparação entre duas opções muda por causa de uma terceira que não interessa a ninguém.

O mecanismo é o peso que se mexe. Na régua relativa, cada real vale mais ou menos ponto conforme o menor preço que aparecer. O peso anunciado no edital deixa de ser o peso usado, porque o menor preço, desconhecido até a abertura, define a troca. Telgen e Schotanus resumem com uma palavra dura: a régua relativa põe uma loteria no lugar das preferências de quem compra [@telgen2010, p. 5].

Com que frequência acontece? Duas medições, com duas respostas.

| Estudo | O que fez | Resultado |
|---|---|---|
| Schotanus e colegas, Holanda, 2022 | 303 licitações; propostas fictícias incluídas ou retiradas | Troca em 1 de cada 5 ao incluir, sem mínimo de qualidade; em 1 de cada 40 ao retirar [@schotanus2022] |
| Aires, Rio Grande do Norte, 2017 | 4.800 problemas sorteados, com o método TOPSIS | De 1,25% a 9,48% dos casos, conforme a normalização e o tipo de mudança [@aires2017, p. 80-83] |

As respostas não se contradizem. A pergunta é que muda: um estudo mexe em licitações reais, e o outro sorteia problemas. Nas duas, a maioria dos resultados não troca. Isso não absolve a régua relativa. Um defeito raro que alguém pode provocar de propósito é diferente de um defeito raro que cai do céu, e um concorrente pode combinar com outro a proposta barata e ruim. Telgen e Schotanus fazem esse alerta [@telgen2010, p. 5].

A tese de Renan Aires, na Universidade Federal do Rio Grande do Norte, traz a correção mais útil para levar embora: fixe os limites de cada critério **antes** de ver as opções. Com um domínio fixo, a reversão não ocorreu em nenhuma das simulações dele [@aires2017, p. 114]. É a régua global de novo, por outro caminho. O autor avisa que testou até 20 critérios e 11 alternativas, com notas de 0 a 10 [@aires2017, p. 115].

## Quem escreve a régua depois escolhe o vencedor
Jan Telgen e Fredo Schotanus provaram um resultado incômodo. Se nenhuma proposta é batida por uma mistura das outras, e se a regra de pontuação puder ser escolhida depois de abertas as propostas, quem compra consegue fazer **qualquer** uma vencer, mesmo com os pesos já publicados [@telgen2010, p. 4]. Publicar "preço 40%, qualidade 60%" não protege ninguém se falta dizer quantos reais valem um ponto.

Qianmiao Chen, do Banco Mundial, foi procurar isso em dados. Reuniu mais de 300 mil projetos de compra pública chineses, de 2006 a 2021, e construiu um teste estatístico: em um leilão disputado, a nota de quem ganha deveria ficar perto da nota do rival mais forte. Em mais de 65% dos leilões por pontos, o teste rejeitou a hipótese de que não houve regra sob medida [@chen2024, p. 1-2]. Cinco especialistas leram uma amostra de 500 editais sem saber quem ganhou. Quando o modelo apontava suspeita, havia 91% de chance de eles também verem sinais de regra feita para alguém [@chen2024, p. 2-3].

::: limite O que os 65% não dizem
É um texto para discussão, de um país, e o número sai de um modelo que supõe como empresas honestas fariam propostas. Rejeitar "não houve manipulação" não identifica culpado em nenhum edital. Não transporte a porcentagem para o Brasil, nem para a planilha da sua empresa. O que se transporta é o mecanismo: um critério muito específico e uma nota vencedora isolada pedem uma segunda leitura.
:::

## Um peso obrigatório que servia a outro propósito
O Brasil tem um caso quase esquecido. Por anos, comprar informática no setor público exigia o tipo "técnica e preço". Muita gente que comprava e muita gente que vendia acreditava que a regra existia porque tecnologia é complexa e a qualidade precisa de nota.

Cláudio Silva da Cruz e Carlos Alberto Mamede Hernandes, servidores do Tribunal de Contas da União, foram à origem. A obrigação nasceu entre o fim de 1993 e 1994 para cumprir uma preferência legal por tecnologia nacional: era preciso comparar propostas em vários fatores para saber se eram equivalentes e, então, preferir a produzida no país. Os autores são diretos: nada a ver com complexidade ou qualidade [@cruz2010, p. 42]. Em 2008, o Tribunal concluiu que bens e serviços de tecnologia **comuns**, os que o mercado descreve com padrões conhecidos, devem ser comprados por pregão, em que se fixa o mínimo e se disputa o preço [@cruz2010, p. 43].

Traduza para esta aula. Durante anos, comissões pelo país discutiram pesos cujo motivo não era o que elas pensavam. E a correção foi trocar nota por **mínimo**: descreva bem o que serve, elimine o que não serve e compare o resto pelo preço. Os autores lembram que menor preço não quer dizer a coisa mais barata que existe. Quer dizer a mais barata entre as que atendem à necessidade [@cruz2010, p. 44].

O texto defende a posição do órgão em que os autores trabalham, e a lei de licitações mudou depois. A pergunta que ele deixa continua útil para qualquer formulário herdado: **que problema este peso resolvia quando foi criado?**

## Critério escolhido depois do candidato
A versão doméstica do mesmo problema aparece em seleção de gente. Eric Uhlmann e Geoffrey Cohen pediram a 73 estudantes que avaliassem uma pessoa para chefe de polícia, com nome de homem ou de mulher e com um de dois perfis: vivida nas ruas ou bem formada. As credenciais não mudaram com o nome. O que mudou foi o **peso** delas. Ter estudo foi considerado mais importante quando o homem tinha estudo do que quando não tinha. Para a mulher, esse favor não apareceu [@uhlmann2005, p. 475-476].

No terceiro experimento, com 117 pessoas abordadas em uma praia e uma feira, metade disse o que importava antes de ver a candidatura. Entre os homens, a preferência pelo candidato homem desapareceu nesse grupo; nas mulheres, ela já não era significativa [@uhlmann2005, p. 478]. E no primeiro experimento quem se achava mais objetivo foi quem mais distorceu o critério [@uhlmann2005, p. 476].

Leia com o cuidado que a psicologia aprendeu desde então. São amostras pequenas, algumas interações passam por pouco do limite usual, e os participantes não contratavam ninguém. Não encontramos, nesta busca, uma repetição independente do experimento do compromisso prévio. A recomendação de combinar critérios antes se sustenta também sem ele, pela razão lógica do teorema de Telgen e Schotanus: tirar a liberdade de escolher depois fecha uma porta que se sabe existir.

::: exemplo Fato novo ou desejo antigo
Compromisso prévio não quer dizer peso eterno. A situação do conselho, na primeira passada, mostra o caso legítimo: a verba caiu. Uma regra cabe em três perguntas. **O que mudou fora desta sala?** **A mudança valeria se o vencedor fosse outro?** **Quem perde com ela foi avisado?** Três respostas boas, muda-se o peso, com data. Uma resposta ruim, mantém-se.
:::

## O ranking que perdeu para a carteira
Nos anos 1980, o governo dos Estados Unidos precisava escolher três lugares para estudar a fundo como depósito de resíduo nuclear. O estudo de cada um podia custar perto de 1 bilhão de dólares [@merkhofer1987]. Uma análise formal, com objetivos, pesos e notas, ordenou cinco candidatos. O Departamento de Energia escolheu o primeiro, o terceiro e o **quinto** [@costin1997, p. 9].

Visto de longe, parece desprezo pela conta. O motivo registrado é outro. Um relatório técnico posterior explica que a ideia de reduzir o risco do programa com uma **carteira** de lugares, de preferência em rochas diferentes, vinha dos anos 1970 e tinha entrado na lei e nas diretrizes. O quinto colocado, em basalto, trazia variedade a uma lista que já tinha tufo vulcânico e sal [@rechard2014, p. 4].

A crítica veio na mesma época, e foi dividida. Robin Gregory e Sarah Lichtenstein acharam a análise multicritério bem feita, com ressalvas às probabilidades, a duas escalas e a algumas trocas de valor. Já a lógica do documento que recomendou os três lugares lhes pareceu fraca e pouco convincente [@gregory1987]. Em 1987 o Congresso encerrou a comparação por lei e mandou estudar um só, Yucca Mountain [@costin1997, p. 9].

Três lições, todas leitura desta aula:

1. **A soma ordena itens. Ela não escolhe conjuntos.** Os três melhores, um a um, podem ser o pior trio, se falham todos pelo mesmo motivo. Esse é o assunto de [aula:portfolio].
2. **Se a variedade importa, ela é critério do conjunto e precisa ser escrita antes.** Dita depois, soa como desculpa, mesmo quando é verdadeira.
3. **A conta não decide.** Quem decidiu, no fim, foi o Congresso, com outra pergunta. O valor da análise foi deixar visível a distância entre a ordem e a escolha.

O caso é contado aqui por documentos técnicos ligados ao próprio programa e por um resumo de crítica independente. A disputa política dos estados envolvidos tem história própria, que estas fontes não cobrem.

## Pesos iguais vão bem quando existe um resultado para acertar
A primeira passada usa Robyn Dawes para defender pesos iguais. Vale ver o que ele mostrou. Em cinco conjuntos de dados, como prever a nota futura de estudantes, ele comparou o julgamento de pessoas, um modelo com pesos sorteados e um modelo com pesos iguais. Os pesos iguais venceram o julgamento humano nos cinco [@dawes1979, p. 576].

| Previsão de | Pessoas | Pesos sorteados | Pesos iguais |
|---|---|---|---|
| Neurose ou psicose | 0,28 | 0,30 | 0,34 |
| Média de notas, Illinois | 0,33 | 0,51 | 0,60 |
| Média de notas, Oregon | 0,37 | 0,51 | 0,60 |
| Avaliação posterior por docentes | 0,19 | 0,39 | 0,48 |
| Valor de figuras | 0,84 | 0,84 | 0,97 |

Os números são correlações com o que aconteceu. Duas condições sustentam o resultado. As variáveis foram **padronizadas** antes, porque somar grandezas de escalas diferentes não faria sentido, escreve ele. E a **direção** de cada uma já era conhecida [@dawes1979, p. 576]. A intuição é que, com critérios que andam na mesma direção, pesos diferentes produzem ordens parecidas.

Na escolha da sala falta a condição principal: não há um resultado futuro para acertar. E preço e acesso andam em **direções opostas** entre as três salas, que é justamente quando os pesos fazem diferença. Pesos iguais, ali, são um bom teste de sanidade e uma má justificativa.

Dawes relata também uma decisão pública. Em Denver, a polícia queria trocar a munição, e grupos de direitos civis se opunham. Hammond e Adelman separaram as perguntas: quem respondia pela cidade disse o que importava, e quem entendia de balística deu notas às munições sem opinar sobre o resto. Como não havia acordo sobre os pesos, usaram pesos iguais. Apareceu uma opção que feria menos e atendia melhor ao que a polícia pedia do que a munição em uso, e ela foi aceita [@dawes1979, p. 577-578]. A separação entre fato e valor fez o trabalho. Uma nota de rodapé conta o resto: só oito munições não eram batidas por outra em tudo, e qualquer peso escolheria uma delas.

O caso é relatado por quem defende o método, e a escolha entre munições já dava por resolvida uma pergunta anterior, sobre o uso da força. Nenhuma planilha avisa quando a pergunta de fora da tabela é a que mais importa.

::: debate Pesar ou não pesar
**A favor:** a troca fica escrita, pode ser contestada e repetida, e quem não estava na sala consegue entender.

**Contra:** o número dá aparência de medida a uma vontade, e quem domina a planilha ganha poder sobre quem não domina.

**Onde cada lado tem razão:** com opções comparáveis, perdas que se pagam e gente afetada presente, a planilha com sensibilidade é melhor que a conversa solta. Quando um critério é direito de alguém, quando a lista de opções foi montada por uma parte interessada ou quando a decisão já está tomada, a planilha decora. Nesses casos, dizer a verdade sobre a decisão ajuda mais que pesar melhor.
:::

# agora
## Exercícios, da troca em uma linha ao caso de banca

::: exercicio 1. Leia o peso em voz alta
Uma cooperativa compara duas rotas de entrega com três critérios, em réguas de 0 a 10: custo, prazo e segurança de quem dirige. Os pesos são 50, 30 e 20. Um ponto de custo vale R\$ 2 mil por mês. Quanto a cooperativa está dizendo que vale um ponto de segurança? Escreva a frase que você leria na reunião.
:::

::: solucao
$20/50 = 0{,}4$ ponto de custo, ou R\$ 800 por mês. A frase: "com estes pesos, aceitamos perder um ponto de segurança de quem dirige em troca de R\$ 800 por mês. É isso?".

A resposta provável é não, e então há duas saídas. Se existe um nível de risco inaceitável, segurança vira mínimo. Acima do mínimo, se ainda houver diferença entre as rotas, ela continua na soma com um peso maior. Pôr só o peso maior, sem o mínimo, deixa a porta aberta: algum desconto ainda compra o risco.
:::

::: exercicio 2. A pergunta da independência
Uma escola avalia lanches com os critérios "sabor", "custo" e "tempo de preparo". Outra avalia apresentações de fim de ano com "número de turmas no palco" e "duração". Em qual delas a soma é mais suspeita? Mostre com a pergunta do manual britânico.
:::

::: solucao
Na segunda. Dá para avaliar o sabor sem saber o custo. Mas pergunte se uma apresentação de duas horas é melhor ou pior que uma de quarenta minutos: depende de quantas turmas vão se apresentar. Com doze turmas, quarenta minutos é um atropelo; com duas, duas horas é um castigo. A preferência por duração muda com o outro critério.

O conserto é um critério que já junta os dois, como "minutos por turma", ou escolher antes o número de turmas e só então avaliar a duração.
:::

::: exercicio 3. A virada está dentro da faixa
Uma biblioteca compara dois sistemas de catálogo. Acervo: custo 8, busca 5, suporte 6. Folha: custo 5, busca 9, suporte 6. O que não for peso do custo se divide por igual. O grupo aceita dar ao custo entre 30% e 45%. (a) Ache o ponto de virada. (b) A escolha é firme? (c) A nota 9 de busca veio da demonstração do fornecedor. Se ela for 8, para onde vai a virada?
:::

::: solucao
(a) As médias do resto são $r_A = 5{,}5$ e $r_F = 7{,}5$. Então $w^{*} = 2/(3 + 2) = 40\%$. Abaixo disso vence a Folha; acima, o Acervo.

(b) Não. A virada cai dentro da faixa aceita. O grupo concorda na faixa e não tem uma escolha.

(c) Com 8, $r_F = 7$ e $w^{*} = 1{,}5/(3 + 1{,}5) \approx 33\%$. Um ponto em uma nota mexeu 7 pontos percentuais na virada.

A conclusão prática: parar de discutir o peso do custo e testar a busca com os próprios livros e as próprias leitoras. A informação que falta é barata, e a briga pelo peso, não. Repare que suporte tem a mesma nota nos dois e não participa da escolha, seja qual for o peso.
:::

::: exercicio 4. O preço que troca o vencedor
Duas propostas têm preços $P_1 < P_2$ e qualidades $Q_1 < Q_2$, de 0 a 10. A nota é $50\,m/P + 50\,Q/10$, em que $m$ é o menor preço recebido. (a) Deduza o valor de $m$ que empata as duas. (b) Calcule para 100 e 6 contra 130 e 8. (c) Explique por que um $m$ menor ajuda a proposta cara.
:::

::: solucao
(a) Empate: $50m/P_1 + 5Q_1 = 50m/P_2 + 5Q_2$. Isolando, $m^{*} = \dfrac{Q_2 - Q_1}{10\,(1/P_1 - 1/P_2)}$.

(b) $1/100 - 1/130 = 0{,}0023077$. Então $m^{*} = 2/0{,}023077 \approx 86{,}7$. O programa da parte anterior confirma: com 90 ainda vence a barata; com 80, a cara.

(c) A diferença de nota de preço entre as duas é $50m\,(1/P_1 - 1/P_2)$. Ela é proporcional a $m$. Quando o menor preço cai, a diferença de preço encolhe em pontos, e a de qualidade fica igual. Baixar $m$ equivale a reduzir o peso do preço. Uma proposta barata de fora beneficia a cara de dentro.
:::

::: exercicio 5. O limite do acordo
O teorema da parte sobre pesos por dentro diz que, se todas as pessoas põem $a$ acima de $b$, a média dos pesos também põe. (a) Mostre que ele falha se cada pessoa também der as próprias **notas** e o grupo tirar a média das notas e a dos pesos em separado. (b) O que isso recomenda sobre a ordem dos trabalhos?
:::

::: solucao
(a) Dois critérios. Ana usa pesos 100 e 0 e dá a $a$ as notas 6 e 0, e a $b$, 5 e 10. Para ela, $a$ vence por 6 a 5. Beto usa pesos 0 e 100 e dá a $a$ as notas 0 e 6, e a $b$, 10 e 5. Para ele, $a$ também vence por 6 a 5. As médias são: pesos 50 e 50; notas de $a$, 3 e 3; notas de $b$, 7,5 e 7,5. O grupo escolhe $b$, por 7,5 a 3, contra a vontade dos dois.

A razão: a nota final é um produto de peso por nota. Ela é linear em cada um, com o outro parado, e não é linear nos dois ao mesmo tempo. A demonstração do teorema precisa que as notas sejam as mesmas.

(b) Primeiro o grupo fecha as notas, que tratam de fatos e podem ser conferidas. Só depois recolhe os pesos. Foi a ordem da escola de música: ninguém brigou pelas notas.
:::

## Caso de qualificação: o sistema da Rede Ipê
A Rede Ipê é fictícia, e os números são inventados. Ela tem nove postos de saúde e vai contratar um sistema de agendamento por três anos. As réguas foram combinadas antes. Em custo, cada ponto vale R\$ 40 mil por ano.

| | Custo | Funciona sem internet | Uso com leitor de tela | Migração dos dados |
|---|---|---|---|---|
| Aurora | 9 | 3 | 7 | 6 |
| Brisa | 5 | 9 | 8 | 7 |
| Cais | 7 | 8 | 2 | 8 |

Os fatos conflitam:

1. A diretoria financeira mandou pesos 50, 20, 10 e 20 por mensagem, **depois** que a tabela de notas circulou. A coordenação clínica tinha entregado 20, 45, 15 e 20 uma semana antes.
2. O 9 da Brisa sem internet veio da demonstração. Em um teste de duas horas, em dois postos, uma enfermeira daria 6. O posto rural, onde a internet mais cai, não foi testado.
3. Duas pessoas da recepção usam leitor de tela. O edital interno diz "desejável", e não "obrigatório".
4. A Cais tem a menor diferença entre as notas das duas avaliadoras. A Brisa tem a maior.
5. O contrato atual vence em 60 dias, e a renovação por 6 meses custa R\$ 45 mil.

::: exercicio 6. Recomende e defenda
Escreva a recomendação em até uma página. Diga o que a conta mostra, o que ela não pode mostrar, o que você faria nos próximos 30 dias e que resultado mudaria a sua posição.
:::

::: solucao Solução comentada
**O que a conta mostra.** Com os pesos da diretoria: Aurora 7,0; Cais 6,9; Brisa 6,5. Com os da coordenação: Brisa 7,65; Cais 6,9; Aurora 5,4. Com a média dos dois: Brisa 7,08; Cais 6,9; Aurora 6,2. Se a nota da Brisa sem internet for 6, a média dá Cais 6,9; Aurora 6,2; Brisa 6,1. Há um vencedor para cada gosto, e a nota mais incerta decide.

**O mínimo que faltou.** A Cais tem 2 em leitor de tela. Duas pessoas não conseguiriam trabalhar. "Desejável" foi um erro de quem escreveu o edital, e a obrigação de acessibilidade precisa ser conferida com a área jurídica. Tratado como mínimo, a Cais sai. Sem esse passo, ela seria a resposta "de consenso": segunda em quase tudo e inviável para quem está na recepção.

**O que sobra.** Aurora ou Brisa. A Brisa custa R\$ 160 mil a mais por ano. Com a nota 9, ela vence na média por 7,08 a 6,2. Com a nota 6, perde por 6,1 a 6,2, um empate prático. A dúvida que vale dinheiro é uma só: a Brisa aguenta o posto rural sem internet?

**Os 30 dias.** Testar Aurora e Brisa por uma semana inteira no posto rural e em um urbano, com a mesma lista de tarefas e as duas pessoas da recepção. Enquanto isso, negociar com a Aurora o que seria preciso para subir o 3. Deixar a renovação de 6 meses pronta. Ela custa R\$ 45 mil, menos que quatro meses da diferença entre as duas propostas.

**Os pesos da diretoria.** Chegaram depois das notas. Não é prova de má-fé: talvez ninguém os tenha pedido antes. Leia para a diretoria o que eles dizem: com 50 e 20, um ponto sem internet vale $20/50$ de R\$ 40 mil, ou R\$ 16 mil por ano para nove postos. Se ela confirmar com a troca em voz alta, o peso é legítimo e entra na ata com a data.

**Outra resposta defensável.** Escolher a Brisa já, porque vence com os pesos entregues no prazo, e pôr no contrato uma multa e uma saída se o teste sem internet falhar em 60 dias. É mais rápida e transfere parte do risco. Depende de o contrato aceitar a cláusula e de haver plano para voltar atrás.

**Resposta fraca.** "Cais, porque é a mais equilibrada." Ou "Brisa, porque tem a maior média", sem tocar na nota 9.

**Critérios de correção (10 pontos).** Acesso tratado antes da soma, com a razão (2). Resultado por conjunto de pesos, e não só pela média (2). Nota incerta identificada como a que decide, com a conta (2). Troca em dinheiro lida para os pesos tardios, sem acusar ninguém (1,5). Teste desenhado com quem usa e no lugar que falha (1,5). Condição que mudaria a recomendação (1).
:::

## Um projeto de pesquisa que cabe em seis meses
**Pergunta.** Ler em voz alta a troca em dinheiro muda os pesos que as pessoas dão, e aproxima esses pesos das escolhas que elas fazem depois?

**Método.** Experimento com três grupos sorteados. O primeiro distribui 100 pontos. O segundo usa o salto. O terceiro distribui 100 pontos e recebe, para cada peso, a frase da troca, com a chance de corrigir. Todos avaliam três opções reais de um mesmo serviço, com duas faixas de preço, uma larga e uma estreita. Registre a hipótese e o plano de análise antes de coletar.

**Medidas.** O índice de sensibilidade à faixa e a concordância entre o vencedor da conta e uma escolha direta feita uma semana depois. O tamanho da amostra sai de uma estimativa de poder com o menor efeito que mudaria a prática.

**Dado.** Pessoas que já compram esse serviço no trabalho, e não estudantes, porque a revisão de campo citada nesta aula sugere que o interesse na decisão muda o comportamento.

**Ameaças à validade.** A frase em dinheiro pode ancorar em preço e reduzir o peso de critérios sociais: compare o peso médio de acesso entre os grupos. A escolha direta não é uma verdade; é outra medida da mesma pessoa. E quem aceita participar gosta de planilha mais que a média.

**Cuidados.** Consentimento, dados anônimos e aprovação ética quando a instituição exigir. Nenhum resultado individual vai para a chefia.

# lembrar
## O que está em disputa
**O peso existe antes da pergunta?** A resposta decide o que é um viés. Se o peso verdadeiro está pronto, todo método que diverge erra. Se ele é construído, métodos diferentes ajudam a formar pesos diferentes, e o critério de qualidade passa a ser outro: a pessoa, ao ver a consequência, mantém o que disse? Mousseau descreve as duas posições e trabalha na segunda [@mousseau1995, p. 4-5]. Os experimentos de viés citados aqui medem distância até uma norma, o que é mais próximo da primeira.

**Qual método distorce menos?** Rezaei, Arab e Mehregan compararam métodos com uma âncora baixa e com uma âncora alta e viram pesos diferentes nas pontas. Defendem um terceiro, que usa as duas âncoras. Os próprios autores reconhecem que não sabem se ele corrige o erro ou se erra para o outro lado, e pedem mais pesquisa [@rezaei2022, p. 24]. Falta uma medida externa do peso certo, e talvez ela não exista.

**Quem está na mesa?** Jaqueline Vancim, na USP de Ribeirão Preto, revisou o uso desses métodos em oncologia. De 533 artigos, 15 entraram. O perfil clínico foi o mais comum entre quem pesava, seguido por pacientes [@vancim2023, p. 7]. É uma medida rara e valiosa. Antes de perguntar se os pesos estão bem calculados, a revisão pergunta de quem eles são.

## Uma fronteira nova: quando a máquina dá o peso
Sistemas de avaliação de textos por inteligência artificial usam listas de critérios somadas, a mesma conta da escola de música. Um grupo liderado por pesquisadores de Singapura e da China publicou em outubro de 2026 uma versão preliminar sobre isso. O hábito é dar peso igual a tudo, e critérios menores ou repetidos acabam somando mais que o essencial. Pedir ao modelo que diga os pesos diretamente também não resolve bem, segundo os autores. Eles propõem comparações aos pares, com revisão das que se contradizem, e relatam resultado melhor em seis conjuntos de teste [@yang2026, p. 1-2].

Leia com dois cuidados. O texto ainda não passou por revisão de pares, e "melhor" quer dizer mais parecido com a preferência de quem avaliou os textos. O velho problema volta inteiro: **preferência de quem?** Se uma ferramenta propuser os pesos da sua próxima decisão, peça a troca em voz alta do mesmo jeito.

## Problemas em aberto e como atacar cada um
| Pergunta | Como investigar | Ameaça principal |
|---|---|---|
| O viés de igualação existe fora do laboratório? | Repetir a análise de Marttunen e colegas com registros completos de pesos por pessoa; eles pedem que os casos passem a publicá-los [@marttunen2018, p. 34] | Só quem documenta bem entra na amostra |
| Régua global com importância direta vence o salto quando as opções não são montadas para isso? | Experimento com listas reais, sorteando o método | Definir o que é a decisão correta |
| Quanto a régua relativa muda compras públicas no Brasil? | Recalcular licitações de técnica e preço com cada proposta retirada | Atas sem todas as notas; empresas que mudariam o preço se a regra fosse outra |
| Combinar critérios antes reduz favorecimento em decisões reais? | Sortear a ordem, critérios antes ou depois, em seleções internas | Amostra pequena; pessoas que adivinham a hipótese |

As perguntas da segunda e da terceira linhas são desta aula. Não encontramos, nesta busca, um estudo brasileiro que tenha recalculado editais como o holandês fez.

## O que mudaria esta aula
- Uma repetição grande do experimento do compromisso prévio, sem efeito, tiraria um dos apoios da recomendação. O argumento da régua escolhida depois continuaria.
- Se estudos de campo mostrassem que ler a troca em dinheiro afasta critérios sociais da mesa, a tabela em reais passaria a vir depois dos mínimos e dos pesos, e não antes da assinatura.
- Se o seu caso tiver um resultado futuro que se possa medir, como atraso ou defeito, a pergunta muda: dá para **aprender** os pesos com os dados, e a comparação com pesos iguais vira o adversário a bater.

## Perguntas para a segunda-feira
1. O que vale 0 e o que vale 10 em cada critério desta planilha? Está escrito?
2. Que critério é lei, segurança ou direito de alguém, e está na soma?
3. Quanto dinheiro, ou tempo, estamos dizendo que vale um ponto de cada critério?
4. Em que peso o vencedor troca? Está dentro do que alguém aqui defenderia?
5. Os pesos chegaram antes ou depois das notas?
6. Se eu tirar o critério mais pesado, muda alguma coisa? E se eu dividir um deles em dois?
7. Quem vai viver com o resultado deu nota, deu peso ou só recebeu a decisão?

**Quando não usar.** Com duas opções e um critério que decide, converse. Com um direito em jogo, filtre. Com a decisão já tomada, não faça planilha para enfeitá-la: diga quem decidiu e por quê.
