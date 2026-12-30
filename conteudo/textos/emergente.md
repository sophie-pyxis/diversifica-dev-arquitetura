# ideia
## A palavra "emergente" foi emprestada, e uma parte ficou para trás
O Manifesto Ágil diz que as melhores arquiteturas emergem de times que se organizam sozinhos. A frase junta duas ideias que a ciência aprendeu a separar com cuidado.

A primeira é **emergência**. O filósofo George Henry Lewes usou o termo em 1875 para certos produtos de uma reação química em que não se consegue ver, no resultado, a ação de cada parte [@dewolf2005, p. 2]. Mais de um século depois, Tom De Wolf e Tom Holvoet, da Universidade de Leuven, reuniram o que várias áreas entendem pela palavra. Um sistema mostra emergência quando algo **coerente** aparece no todo, vindo das interações entre as partes, e esse algo é novo em relação a cada parte [@dewolf2005, p. 3]. Um bando de pássaros é o exemplo comum.

A segunda é **auto-organização**: um processo em que o sistema ganha e mantém estrutura sem controle de fora [@dewolf2005, p. 7]. Os autores insistem que uma pode existir sem a outra.

Volte à frase do Manifesto com essa separação na mão. "Times que se organizam" é auto-organização. "Arquiteturas que emergem" é emergência. A segunda não vem de brinde com a primeira. Um time pode se organizar muito bem e produzir, junto com outros nove igualmente bem organizados, um conjunto sem coerência nenhuma. Para haver bando, os pássaros precisam **interagir**: cada um ajusta o voo ao dos vizinhos. De Wolf e Holvoet são diretos nesse ponto: partes que só trabalham em paralelo não bastam [@dewolf2005, p. 4].

::: definicao Três destinos de uma decisão, nesta aula
**Intencional:** alguém escolhe antes do uso, ouvindo quem será afetado, e registra.

**Emergente:** a escolha espera de propósito. Há um sinal combinado que a dispara e gente que troca informação enquanto ela não vem.

**Abandonada:** ninguém escolheu, e ninguém sabe que não escolheu. O resultado aparece do mesmo jeito, só que sem coerência e sem dono.
:::

A maior parte das brigas sobre "emergente ou intencional" confunde a segunda com a terceira. Quem defende a emergência descreve a segunda. Quem a ataca costuma ter vivido a terceira.

## Intenção e resultado são duas perguntas diferentes
A administração teve a mesma discussão nos anos 1980, sobre estratégia. Henry Mintzberg e James Waters propuseram tratar a estratégia **deliberada** e a **emergente** como as duas pontas de uma linha contínua. As estratégias reais ficam no meio, e eles deram nome a oito tipos encontrados em pesquisa. Um deles é a estratégia guarda-chuva; outro, a de processo; outro, a imposta [@mintzberg1985].

A utilidade para quem desenha sistemas está em separar dois momentos. O que se **quis** é uma coisa. O que **aconteceu** é outra. Cruzando as duas perguntas, aparecem quatro casos. O quadro é desta aula e se inspira nesse vocabulário.

```svg alt="Quadro de duas colunas e duas linhas. Quis e aconteceu: intenção realizada. Quis e não aconteceu: intenção perdida. Não quis e aconteceu: padrão que emergiu. Não quis e não aconteceu: ainda em aberto" legenda="Leia primeiro a linha e depois a coluna. A conversa comum só enxerga o verde e o amarelo. As outras duas casas explicam a maioria dos sustos."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="152" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">aconteceu</text><text x="312" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">não aconteceu</text><text x="24" y="98" font-size="15" text-anchor="middle" fill="#a9b7c6" transform="rotate(-90 24 98)">quis</text><text x="24" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6" transform="rotate(-90 24 218)">não quis</text><rect x="76" y="42" width="152" height="108" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="152" y="76" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">intenção</text><text x="152" y="97" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">realizada</text><text x="152" y="128" font-size="15" text-anchor="middle" fill="#e6edf3">igual ao combinado</text><rect x="236" y="42" width="152" height="108" rx="9" fill="#3a1a20" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="312" y="76" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">intenção</text><text x="312" y="97" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">perdida</text><text x="312" y="128" font-size="15" text-anchor="middle" fill="#e6edf3">está só no papel</text><rect x="76" y="162" width="152" height="108" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="152" y="196" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">padrão que</text><text x="152" y="217" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">emergiu</text><text x="152" y="248" font-size="15" text-anchor="middle" fill="#e6edf3">ninguém escolheu</text><rect x="236" y="162" width="152" height="108" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="3 5"/><text x="312" y="196" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">ainda</text><text x="312" y="217" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">em aberto</text><text x="312" y="248" font-size="15" text-anchor="middle" fill="#e6edf3">falta uma data</text></svg>
```

O canto que mais surpreende é o de cima, à direita: a **intenção perdida**. A rede de bibliotecas decidiu o formato do número do exemplar, escreveu uma página, e um ano depois três unidades usam outro. A decisão foi intencional no papel. O que existe é outra coisa. Mais adiante, um caso brasileiro de um quarto de século mostra esse canto em escala nacional.

Por isso, "decidimos cedo" descreve só metade do trabalho. A outra metade é o que faz a decisão continuar valendo.

## A briga nasceu de uma curva que se quis achatar
Em 1992, Ward Cunningham contou como sua equipe construía um sistema para gerir carteiras de títulos. O produto crescia aos poucos, a partir de um protótipo que funcionava, e partes maduras eram reescritas muitas vezes. Ele comparou o desenho completo feito antes a um pagamento à vista e integral. O crescimento aos poucos seria comprar a prazo: ajuda, desde que a dívida seja paga logo com uma reescrita [@cunningham1992]. O texto costuma ser lembrado só pela dívida, assunto de [aula:divida]. Ele é também uma defesa inicial de deixar o desenho crescer.

A Programação Extrema levou a ideia ao limite. Martin Fowler, que simpatizava com ela, escreveu em 2000, e revisou em 2004, um texto que os dois lados deveriam ler inteiro. Ele começa admitindo que o desenho evolutivo, do modo como a maioria pratica, é um desastre: uma pilha de decisões de ocasião, cada uma deixando o sistema mais duro [@fowler2004]. O argumento contra a evolução era uma curva: quanto mais tarde a mudança, mais cara. Se a curva for íngreme, evoluir é impossível.

A aposta da Programação Extrema foi **achatar a curva**. Teste automático, integração contínua e refatoração barateiam a mudança tardia. Com a mudança barata, decidir depois passa a ser sensato. Fowler repete o que quase ninguém repetiu depois: quem aproveita a curva achatada sem as práticas que a achatam se queima [@fowler2004]. A regra de não construir o que ainda não faz falta só é boa **nessa condição**.

No mesmo texto ele deixa uma dúvida que continua viva: será que tudo pode ser acrescentado depois? Cita a tradução para outros idiomas como candidata a exceção, e reconhece que havia pouquíssimo dado sobre o assunto [@fowler2004].

Quando o dado apareceu, contrariou a própria curva. Tim Menzies e colegas examinaram 171 projetos de 2006 a 2014 e não acharam sinal de que resolver um problema em fase posterior custasse, de modo consistente ou substancial, mais esforço do que resolvê-lo logo [@menzies2016, p. 1]. Todos os projetos seguiam o mesmo processo disciplinado, criado pela instituição de dois dos autores [@menzies2016, p. 3], e o que se mediu foi o conserto de defeitos, assunto que [aula:decisao] examina. O estudo derruba "todo atraso encarece". Ele não mede a troca de uma escolha que outras áreas copiaram. Falta, então, explicar por que umas escolhas encarecem e outras não.

## O que endurece uma escolha é quem se apoiou nela
Por que o número do exemplar passa de 2 para 40 dias e a cor dos botões não sai do lugar? O relógio é o mesmo para os dois.

A resposta mais geral que conhecemos vem da biologia do desenvolvimento. William Wimsatt e Jeffrey Schank estudam estruturas que crescem umas sobre as outras, como um embrião. Imagine um mapa de setas: cada parte aponta para as que dependem dela. O **entrincheiramento gerativo** de uma parte é o tamanho de tudo o que está rio abaixo, direta ou indiretamente [@wimsatt2004, p. 2]. Quanto maior esse número, maior a chance de algo quebrar se a parte mudar, e mais ela tende a ser conservada ao longo da evolução [@wimsatt2004, p. 3].

Três consequências servem para um projeto.

1. **O tempo não é a causa.** Uma escolha antiga da qual nada depende continua mole. Uma escolha de ontem, copiada hoje por cinco sistemas, já endureceu.
2. **O que vem primeiro tende a endurecer mais**, porque há mais tempo para outras coisas se apoiarem. Os autores tratam isso como tendência, e citam exceções estudadas em anfíbios e ouriços [@wimsatt2004, p. 4].
3. **Dá para agir na estrutura.** Separar em módulos, duplicar ou criar redundância diminui a dependência e, com ela, o entrincheiramento [@wimsatt2004, p. 4].

A passagem de embriões para sistemas é uma analogia desta aula. Ela ajuda porque troca uma pergunta que ninguém sabe responder ("quanto vai custar daqui a seis meses?") por outra que se responde olhando ("quem depende disto, e quem depende de quem depende?").

## Quatro confusões que custam reuniões
**Emergente e evolutiva.** Um relato da Universidade de São Paulo sobre uma empresa de hospedagem de sites registra a diferença, atribuída a Neal Ford. Contar com a emergência para o que será difícil de mudar é arriscado. Isso não obriga a construir tudo no começo: dá para decidir cedo e **implementar aos poucos** [@dediana2010, p. 4]. Decidir e construir são atos separados.

**Adiar e omitir.** Quem adia sabe o que está esperando. Quem omite descobre depois. O teste é pedir a lista de decisões em aberto. Se ela não existe, ninguém está adiando nada.

**Emergente e reversível.** Uma decisão tomada hoje pode ser fácil de desfazer. Uma adiada por meses pode nascer irreversível. São perguntas diferentes; a segunda é de [aula:reversivel].

**Emergente e sem documento.** Uma decisão que esperou merece o mesmo registro que uma que não esperou, e ainda uma linha a mais: o que se aprendeu na espera.

Quanto desenho fazer no total antes de começar é a pergunta de [aula:arqagil]. O que conta como decisão de arquitetura está em [aula:decisao]. Esta aula cuida de **quando** cada escolha deve ser feita, uma por uma, e do que acontece com as que ninguém fez.

# imagine
## O cano, o gancho e o tubo vazio que a história esqueceu
**Onde acerta.** O cano ficou caro porque o azulejo se apoiou nele. O gancho continuou barato porque nada se apoia em um gancho. A imagem mostra a causa certa.

**Onde engana.** Ela oferece duas opções, agora ou depois. Quem faz obra conhece uma terceira: passar um **tubo vazio** dentro da parede antes do azulejo. Ninguém sabe ainda que fio vai ali. O tubo custa quase nada hoje e poupa uma quebradeira. Um mestrado do MIT mediu esse tipo de solução em prédios, e os números estão na parte "Linha a linha".

**O que esconde.** A cozinha tem uma dona. Ela sente o preço de cada escolha, e ninguém no apartamento vizinho sofre se a pia mudar. Em uma organização, quem escolhe raramente é quem quebra a parede depois. Quando alguém disser "isso a gente vê mais para a frente", pergunte: mais para a frente, **quem** vai ver?

# preveja
## A gente conta meses, e deveria contar dependentes
Diante das quatro escolhas da biblioteca, é comum prever pela aparência técnica. O lugar dos dados parece assunto sério; o número colado na etiqueta parece burocracia. Pois o número é o mais caro dos quatro.

O erro tem uma forma repetida. Olhamos para o **tamanho** da escolha, que se vê, e não para o que está rio abaixo, que não se vê. O número do exemplar é uma linha de texto. Rio abaixo dele estão a etiqueta, o totem, a cobrança, a carta e o relatório do ano.

Uma pergunta corrige boa parte disso: "se eu mudar isto na sexta-feira, quem me liga na segunda?". Conte as ligações, inclusive as de pessoas que você não conhece.

## Ignorar a dificuldade ajuda ou atrapalha? A disputa tem dados
Existe uma defesa inteligente de não pensar demais antes. O economista Albert Hirschman acompanhou onze projetos de desenvolvimento e descreveu a **mão que esconde**: se os planejadores soubessem das dificuldades, não começariam; como não sabem, começam, e a criatividade aparece para resolver o que surge. A ignorância faria bem.

Bent Flyvbjerg e Cass Sunstein puseram a ideia à prova com 2.062 grandes projetos de 104 países, quase todos de infraestrutura [@flyvbjerg2016, p. 6]. Se Hirschman estivesse certo em geral, o benefício deveria passar do previsto mais do que o custo passou. Aconteceu o oposto. No subconjunto de 327 projetos com os dois dados, o custo real foi em média 1,53 vez o previsto, e o benefício, 0,89 [@flyvbjerg2016, p. 7]. A versão ruim da mão que esconde apareceu cerca de 3,5 vezes mais que a boa [@flyvbjerg2016, p. 8].

::: limite O que esse teste mede e o que ele não mede
O benefício foi aproximado pelo do primeiro ano de uso, e o custo, pela construção. São pontes, ferrovias e barragens, em que quase nada volta atrás. Um aplicativo que se corrige toda semana vive em outro mundo. O estudo derruba "não planejar costuma dar certo" para obras grandes e irreversíveis, que é a parte da nossa lista que se decide cedo. Sobre a cor dos botões, ele não diz nada.
:::

## O medo de ficar preso também erra
O engano contrário existe: tratar qualquer escolha como um cano na parede. A história mais repetida é a do teclado QWERTY, que teria vencido por chegar primeiro, mesmo sendo pior.

Tanjim Hossain e John Morgan levaram a história ao laboratório. Oitenta estudantes escolheram, em rodadas repetidas, entre duas plataformas. Em boa parte das partidas, a pior começava sozinha no mercado. Em sessenta partidas, nenhuma terminou presa à pior [@hossain2009, p. 2, 11]. Eles lembram ainda que a própria inferioridade do QWERTY é contestada [@hossain2009, p. 2].

Isso quer dizer que ninguém fica preso? Repare no que o laboratório tirou de cena. As pessoas trocavam de plataforma sem custo, em grupos de quatro, vendo o resultado de cada rodada. Nenhuma etiqueta precisava ser recolada. A leitura desta aula é que o estudo separa duas causas que se misturam: **o hábito coletivo, sozinho, prende pouco; o que prende é o que foi gravado, copiado e colado.** É mais um motivo para contar dependentes.

## Não decidir parece mais inocente do que é
Por que a decisão abandonada incomoda tão pouco enquanto acontece? A psicologia tem um candidato: o **viés de omissão**, a tendência de julgar menos grave o dano que veio de não agir do que o mesmo dano vindo de uma ação.

Siu Kit Yeung, Tijen Yay e Gilad Feldman reuniram 21 amostras em uma metanálise registrada antes da coleta. O efeito médio foi moderado, de 0,45 desvio, com um intervalo de 95% largo, entre 0,14 e 0,77. Foi mais forte quando as pessoas julgavam moral e culpa do que quando escolhiam. Os testes de viés de publicação deram respostas misturadas, e havia sinal de que o papel de quem age importa [@yeung2022].

Traga isso para a reunião. Se Jandira escolhe o formato do número e erra, o erro tem o nome dela. Se ninguém escolhe e as unidades divergem, foi "a situação". Quem pensa na própria carreira tem um motivo para a segunda saída, mesmo quando a primeira seria melhor para as bibliotecas. A aplicação a decisões de arquitetura é desta aula; os estudos usam outras histórias.

O antídoto é dar nome também à omissão. "Hoje decidimos **não** combinar o formato. Quem assina?" A frase costuma produzir uma decisão em dez minutos.

## "Vamos precisar disso" é uma previsão, e costuma falhar
Fowler faz uma conta que vale guardar. Construir agora algo para um uso futuro tem quatro preços: o de fazer, se o uso nunca vier; o de atrasar outra coisa mais útil; o de carregar o peso extra todos os dias; e o de consertar, se o uso vier diferente [@fowleryagni]. Ele cita um levantamento feito na Microsoft em que só um terço das funções melhorou a medida que pretendia melhorar [@fowleryagni]. Lemos esse número no texto dele, e não no estudo original.

Um cuidado: o argumento trata de **construir** cedo. Decidir cedo o formato de um número custa uma conversa. A frase "não vamos precisar" é ótima contra um módulo de reservas que ninguém pediu e péssima contra a pergunta "como vamos identificar cada livro?", porque essa necessidade já chegou.

# rodar
## Esperar só vale enquanto se aprende
A regra curta diz para esperar quando a escolha não encarece. Falta dizer **até quando**. Um modelo pequeno responde, e o resultado surpreende quem associa espera a prudência.

Chame de $p$ a chance de errar se a decisão for hoje, e de $R$ os dias para refazer se der errado. Enquanto se espera, alguém fica parado: $w$ dias de trabalho perdidos por dia de espera. E se aprende: a chance de errar cai com o tempo, no ritmo $\lambda$. Decidindo no dia $t$, a conta total é

$$ C(t) = p\,R\,e^{-\lambda t} + w\,t $$

A primeira parcela é o erro esperado, que diminui. A segunda é a espera, que cresce.

::: teorema O melhor dia para decidir
Se $\lambda p R \le w$, o melhor dia é hoje. Se $\lambda p R > w$, o melhor dia é
$$ t^{*} = \frac{1}{\lambda}\,\ln\frac{\lambda p R}{w}. $$
:::

::: demonstracao
A derivada é $C'(t) = -\lambda p R\, e^{-\lambda t} + w$. A segunda derivada, $\lambda^2 p R\, e^{-\lambda t}$, é positiva; logo $C'$ só cresce. Se $C'(0) = w - \lambda p R \ge 0$, a conta sobe desde o começo, e o mínimo está em $t = 0$. Se $C'(0) < 0$, a conta desce, para e depois sobe. O ponto em que para resolve $e^{-\lambda t} = w/(\lambda p R)$, o que dá a fórmula.
:::

Olhe a condição. O que decide se vale esperar não é $pR$, o tamanho do erro possível. É $\lambda p R$, o erro **vezes a velocidade com que se aprende**. Com $\lambda = 0$, ninguém está descobrindo nada, e o melhor dia é hoje, por maior que seja a dúvida. **Incerteza não justifica espera. Aprendizado justifica.**

```svg alt="Gráfico do custo por dia de espera para o mapa das estantes. O erro esperado cai, a espera sobe, e a soma tem o ponto mais baixo por volta do dia 22" legenda="A linha azul cai porque o time aprende. A vermelha sobe porque há gente parada. A amarela é a soma: o fundo é largo, e errar a data por uma semana custa pouco."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><path d="M44 26V206H392" fill="none" stroke="#64748b" stroke-width="2"/><path d="M44.0 44.0L58.4 73.1L72.8 97.0L87.2 116.6L101.6 132.6L116.0 145.8L130.4 156.6L144.8 165.5L159.2 172.8L173.6 178.7L188.0 183.6L202.4 187.7L216.8 191.0L231.2 193.7L245.6 195.9L260.0 197.7L274.4 199.2L288.8 200.4L303.2 201.4L317.6 202.2L332.0 202.9L346.4 203.5L360.8 203.9L375.2 204.3L389.6 204.6" fill="none" stroke="#6aaeff" stroke-width="3" stroke-dasharray="8 5"/><path d="M44.0 206.0L58.4 202.2L72.8 198.4L87.2 194.7L101.6 190.9L116.0 187.1L130.4 183.3L144.8 179.5L159.2 175.8L173.6 172.0L188.0 168.2L202.4 164.4L216.8 160.6L231.2 156.9L245.6 153.1L260.0 149.3L274.4 145.5L288.8 141.7L303.2 138.0L317.6 134.2L332.0 130.4L346.4 126.6L360.8 122.8L375.2 119.1L389.6 115.3" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="2 5"/><path d="M44.0 44.0L58.4 69.3L72.8 89.4L87.2 105.2L101.6 117.5L116.0 126.9L130.4 133.9L144.8 139.0L159.2 142.5L173.6 144.7L188.0 145.8L202.4 146.1L216.8 145.6L231.2 144.5L245.6 143.0L260.0 141.0L274.4 138.7L288.8 136.2L303.2 133.4L317.6 130.4L332.0 127.3L346.4 124.1L360.8 120.8L375.2 117.4L389.6 113.9" fill="none" stroke="#facc15" stroke-width="4"/><path d="M202.4 146.1V206" stroke="#34d399" stroke-width="2"/><circle cx="202.4" cy="146.1" r="6" fill="#34d399"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M44.0 44.0L58.4 69.3L72.8 89.4L87.2 105.2L101.6 117.5L116.0 126.9L130.4 133.9L144.8 139.0L159.2 142.5L173.6 144.7L188.0 145.8L202.4 146.1L216.8 145.6L231.2 144.5L245.6 143.0L260.0 141.0L274.4 138.7L288.8 136.2L303.2 133.4L317.6 130.4L332.0 127.3L346.4 124.1L360.8 120.8L375.2 117.4L389.6 113.9"/></circle><text x="54" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">dias de trabalho</text><text x="390" y="106" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">soma</text><text x="100" y="94" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">erro esperado</text><text x="390" y="164" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">espera</text><text x="202.4" y="226" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">dia 22</text><text x="390" y="226" font-size="15" text-anchor="end" fill="#a9b7c6">dia da decisão</text><text x="44.0" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text></svg>
```

Aplique a fórmula ao mapa das estantes e ao número do exemplar, os dois do desafio desta aula. Falta um dado: em quantos dias a chance de errar cai pela metade. Chame isso de **meia-vida** do erro. O ritmo sai dela: $\lambda = \ln 2 / \text{meia-vida}$, e $\ln 2$ vale cerca de 0,693.

Uma conta inteira, para o mapa das estantes:

1. **O ritmo.** Com meia-vida de 7 dias, $\lambda = 0{,}693 \div 7 = 0{,}099$ por dia.
2. **O que se ganha ao esperar o primeiro dia.** O erro esperado é 0,5 × 12 = 6 dias, e 0,099 × 6 = 0,594 dia.
3. **O que se perde.** Dois dias de gente parada em um mês dão cerca de 0,07 por dia. Como 0,594 é maior que 0,07, vale esperar.
4. **Até quando.** 0,594 ÷ 0,07 = 8,49. O logaritmo natural de 8,49 é 2,14, e 2,14 ÷ 0,099 = 21,6. O melhor dia é o 22.

| Caso | $pR$, em dias | Meia-vida, em dias | $\lambda p R$ | $w$ | Quando decidir |
|---|---|---|---|---|---|
| Número do exemplar | 4 | 7 | 0,396 | 0,50 | Hoje |
| Mapa das estantes | 6 | 7 | 0,594 | 0,07 | Dia 22 |
| Mapa, aprendendo devagar | 6 | 90 | 0,046 | 0,07 | Hoje |
| Mapa, com o dobro parado | 6 | 7 | 0,594 | 0,14 | Dia 15 |

Leia cada linha comparando a quarta coluna com a quinta. Se o que se ganha no primeiro dia não passa do que se perde, a resposta é hoje. Refaça a última linha em uma planilha ou calculadora: muda só a divisão, 0,594 ÷ 0,14.

O primeiro mapa espera cerca de três semanas. Com o aprendizado lento, a resposta muda para "hoje": a dúvida continua igual, mas esperar deixou de comprar informação. Dobrar o número de pessoas paradas antecipa a decisão em uma semana.

::: limite O que o modelo supõe
Ele supõe que o erro é descoberto e refeito uma vez, que se aprende em ritmo constante e que refazer custa o mesmo em qualquer dia. Se durante a espera outras coisas forem se apoiando em um arranjo provisório, $R$ cresce, e a data anda para trás. Quando há dinheiro investido e preços que oscilam, o raciocínio tem uma versão mais completa, a das opções reais, em [aula:opcoes]. Os números são inventados. A lição que resiste à troca de números é a condição $\lambda p R > w$, e não a data.
:::

## Três perguntas que a fórmula põe na mesa
A reunião não precisa da fórmula. Precisa das três perguntas que ela obriga a fazer.

1. **O que vamos saber em um mês que não sabemos hoje?** Se a resposta for vaga, $\lambda$ é zero. Decidam.
2. **Quem faz essa descoberta, e fazendo o quê?** Aprendizado não acontece por decurso de prazo. Uma visita ao balcão, um teste com vinte livros, uma conversa com a biblioteca mais distante: a espera precisa ter trabalho dentro.
3. **Quem está parado enquanto isso?** Pergunte às pessoas, e não ao cronograma. Quem está parado muitas vezes já inventou uma saída sem contar a ninguém.

Existe um jeito de fugir da troca entre errar e esperar: aumentar $\lambda$. Um teste de dois dias que traz o que um mês de espera traria muda a conta inteira. Por isso a melhor resposta para "decidimos ou esperamos?" costuma ser "o que podemos testar até quinta?".

## A medicina testou uma espera com receita
Há uma área em que "decidir já", "esperar com um sinal" e "não fazer" foram comparados em ensaios com sorteio. Diante de uma dor de garganta ou de uma tosse, a médica pode receitar o antibiótico para uso imediato, pode não receitar, ou pode entregar a receita com uma instrução: só compre se não melhorar em pelo menos 48 horas.

A revisão Cochrane de 2023 juntou 12 estudos, com 3.968 pessoas. Entre quem recebeu para uso imediato, 93% usaram o remédio; entre quem recebeu a receita com espera, 30%. As complicações não diferiram, e a satisfação foi parecida: 91% e 86%. Houve um preço: dor de garganta e de ouvido melhoraram um pouco mais com o uso imediato [@spurling2023].

A conduta do meio tem a forma do cartão que esta aula propõe para uma decisão que espera: a alternativa pronta na mão, um prazo, um sinal que a própria pessoa reconhece e alguém autorizado a agir quando ele aparece.

E há uma surpresa. A revisão conclui que não receitar, com a orientação de voltar se os sintomas não passarem, usa ainda menos antibiótico, 13% contra 27%, com resultado clínico semelhante. A satisfação foi um pouco menor, 82% contra 87%, diferença que os autores tratam como pequena [@spurling2023]. Nos dois casos havia uma orientação sobre quando agir; o que mudou foi ter ou não a alternativa pronta na mão. **Ter tudo preparado deixou as pessoas um pouco mais satisfeitas e fez mais gente usar o que não precisava.** Vale lembrar disso antes de gastar semanas preparando a alternativa que talvez ninguém use. Os ensaios não testaram a falta do sinal; que ele seja indispensável é argumento desta aula.

A leitura para decisões de projeto é desta aula. Ela não diz que esperar é melhor em arquitetura, e nada aqui é orientação de saúde: isso é conversa com quem cuida de você.

## Se cada unidade decidir sozinha, a coincidência é rara
A terceira opção da rede era deixar tudo emergir. Dá para calcular o que isso produz quando ninguém conversa.

São seis bibliotecas e, digamos, três formatos razoáveis para o número do exemplar. Se cada uma escolher ao acaso, a chance de as seis coincidirem é

$$ 3 \times \left(\tfrac{1}{3}\right)^{6} = \tfrac{1}{243} \approx 0{,}4\% $$

e o número médio de formatos em uso é $3\,(1 - (2/3)^6) \approx 2{,}7$.

Alguém dirá que as bibliotecas não escolhem ao acaso, pois existe um formato óbvio. Suponha então que cada uma escolha o óbvio com 80% de chance. A probabilidade de todas acertarem juntas é $0{,}8^6 \approx 26\%$. Com 95% em cada unidade, sobe para 74%. Com treze equipes e os mesmos 95%, volta para 51%.

**Bom senso individual não produz acordo coletivo em grupos grandes.** Isso não é defeito das pessoas. É multiplicação. O que muda o resultado é a interação, a mesma que De Wolf e Holvoet pedem para falar em emergência: ver o que a vizinha escolheu antes de escolher.

Por isso a emergência funciona bem dentro de um time que conversa todo dia e falha entre times que se veem uma vez por mês. O caso das treze equipes está na parte sobre o que dá errado.

## Conte o que está rio abaixo
A tabela da primeira passada pediu ao time que estimasse dias daqui a seis meses. Estimativa assim erra muito. Contar dependentes erra menos, porque é uma lista que se confere.

A tabela lista o que se apoia em cada escolha da rede e segue as dependências até o fim, como na definição de entrincheiramento gerativo. Entre parênteses, o caminho.

| Escolha | Apoia-se direto nela | Chega por meio de outro | Diretos | No total |
|---|---|---|---|---|
| Número do exemplar | etiqueta, totem, cobrança | carta e relatório (pela cobrança) | 3 | 5 |
| Dados pessoais | cadastro, cobrança, relatório | aplicativo (pelo cadastro) e carta (pela cobrança) | 3 | 5 |
| Regra da multa | carta | nada | 1 | 1 |
| Cor dos botões | nada | nada | 0 | 0 |

O relatório aparece duas vezes no caminho dos dados pessoais: direto e pela cobrança. Conte uma vez só.

O número do exemplar tem três dependentes à vista e cinco no total. A diferença entre os dois números é a parte que as reuniões esquecem: a carta e o relatório dependem do número do exemplar **por meio** da cobrança.

```svg alt="Mapa de setas: o número do exemplar aponta para etiqueta, totem e cobrança; cobrança aponta para carta e relatório; cor dos botões não aponta para nada" legenda="Siga as setas a partir de cada caixa do alto. Rio abaixo do número do exemplar há cinco itens. Da cor dos botões não sai seta nenhuma."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><path d="M120 58L54 104" stroke="#a9b7c6" stroke-width="2.5"/><path d="M54 112l-6 -10h12z" fill="#a9b7c6"/><path d="M130 58L150 104" stroke="#a9b7c6" stroke-width="2.5"/><path d="M150 112l-6 -10h12z" fill="#a9b7c6"/><path d="M140 58L246 104" stroke="#a9b7c6" stroke-width="2.5"/><path d="M246 112l-6 -10h12z" fill="#a9b7c6"/><path d="M236 148L196 194" stroke="#a9b7c6" stroke-width="2.5"/><path d="M196 202l-6 -10h12z" fill="#a9b7c6"/><path d="M256 148L302 194" stroke="#a9b7c6" stroke-width="2.5"/><path d="M302 202l-6 -10h12z" fill="#a9b7c6"/><rect x="54" y="22" width="152" height="36" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="130.0" y="45" font-size="15" text-anchor="middle" fill="#e6edf3">nº do exemplar</text><rect x="244" y="22" width="144" height="36" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><text x="316.0" y="45" font-size="15" text-anchor="middle" fill="#e6edf3">cor dos botões</text><rect x="10" y="112" width="88" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="54.0" y="135" font-size="15" text-anchor="middle" fill="#e6edf3">etiqueta</text><rect x="110" y="112" width="80" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="150.0" y="135" font-size="15" text-anchor="middle" fill="#e6edf3">totem</text><rect x="202" y="112" width="92" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="248.0" y="135" font-size="15" text-anchor="middle" fill="#e6edf3">cobrança</text><rect x="150" y="202" width="88" height="36" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="194.0" y="225" font-size="15" text-anchor="middle" fill="#e6edf3">carta</text><rect x="256" y="202" width="92" height="36" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="302.0" y="225" font-size="15" text-anchor="middle" fill="#e6edf3">relatório</text><text x="316" y="80" font-size="15" text-anchor="middle" fill="#a9b7c6">nada rio abaixo</text><text x="12" y="226" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">5 rio abaixo</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M140 58L246 112L302 202"/></circle></svg>
```

Faça com papel. Escreva a escolha no centro, desenhe uma seta para cada coisa que a guarda ou copia, e repita a partir de cada uma. Quinze minutos. Duas marcas merecem outra cor: o que sai da organização (uma carta impressa, um arquivo enviado à prefeitura) e o que envolve dado de pessoas. São os dependentes que você não consegue mudar por conta própria.

::: experimento Meça a sua previsão
Escolha cinco decisões do seu sistema. Antes de desenhar, anote quantos dependentes você imagina para cada uma. Desenhe com duas pessoas de áreas diferentes. Compare. Guarde a folha e repita em seis meses. Com cinco decisões o resultado não prova nada sobre equipes em geral; ele mostra quais tipos de dependente **você** costuma esquecer.
:::

# linhas
## O último momento responsável tem uma definição, e quase ninguém a usa
Quem defende a emergência gosta da frase "decida no último momento responsável". Ela virou licença para adiar. O texto mais antigo que encontramos com a definição é de Glenn Ballard, pesquisador da construção enxuta, em 2000. Ele diz que ouviu a expressão em uma oficina em Londres, em 1998, e que não conhece a origem [@ballard2000, p. 6].

A definição dele é precisa. O último momento responsável é o ponto em que **não decidir elimina uma alternativa**. E, para saber quando ele chega, é preciso conhecer quanto tempo cada alternativa leva para ser realizada. Ballard observa que esse conhecimento costuma ser parcial ou faltar [@ballard2000, p. 6]. Ele sugere ainda somar uma folga, por causa da variação dos prazos [@ballard2000, p. 7].

Ponha isso no caso. A rede inaugura no dia 120. Os números são inventados, e a folga é de 10 dias.

| Alternativa para marcar os livros | Dias para ficar pronta | Último dia para escolher |
|---|---|---|
| Etiqueta com rádio | 90 | 20 |
| Código de barras impresso | 45 | 65 |
| Número escrito à mão | 10 | 100 |

A conta é 120 menos o prazo menos 10. O resultado muda o modo de falar: **não existe um último momento da decisão; existe um para cada alternativa.** Quem chega ao dia 30 dizendo "ainda estamos avaliando as três" já perdeu a primeira e não percebeu. Esta leitura, alternativa por alternativa, é desta aula, tirada da definição dele.

```svg alt="Linha do tempo de 0 a 120 dias com três barras: etiqueta com rádio termina no dia 20, código de barras no dia 65 e número à mão no dia 100" legenda="Cada barra acaba no último dia em que ainda dá para escolher aquela alternativa. Quem espera até o dia 30 decide entre duas, e não entre três."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="16" y="56" font-size="15" text-anchor="start" fill="#e6edf3">etiqueta com rádio</text><rect x="16" y="62" width="61" height="16" rx="4" fill="#fb8b8b"/><text x="388" y="56" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">até o dia 20</text><text x="16" y="112" font-size="15" text-anchor="start" fill="#e6edf3">código de barras</text><rect x="16" y="118" width="198" height="16" rx="4" fill="#facc15"/><text x="388" y="112" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">até o dia 65</text><text x="16" y="168" font-size="15" text-anchor="start" fill="#e6edf3">número à mão</text><rect x="16" y="174" width="305" height="16" rx="4" fill="#34d399"/><text x="388" y="168" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">até o dia 100</text><path d="M107.5 32v9" stroke="#e6edf3" stroke-width="3"/><path d="M107.5 60v22" stroke="#e6edf3" stroke-width="3"/><path d="M107.5 116v22" stroke="#e6edf3" stroke-width="3"/><path d="M107.5 172v30" stroke="#e6edf3" stroke-width="3"/><path d="M16 202H388" stroke="#64748b" stroke-width="2"/><path d="M382 196V208" stroke="#e6edf3" stroke-width="3"/><text x="115.5" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">dia 30: restam duas</text><text x="16" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="388" y="224" font-size="15" text-anchor="end" fill="#a9b7c6">abre no 120</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="6s" repeatCount="indefinite" path="M16 202H382"/></circle></svg>
```

Daí sai um hábito barato. Toda decisão que espera leva ao lado as alternativas vivas e o dia em que cada uma morre. Se a equipe não consegue preencher a coluna do prazo, ela não está em condição de adiar com responsabilidade: a primeira tarefa é descobrir esses prazos.

## Entre decidir e esperar, dá para estreitar
A mesma literatura traz uma terceira conduta. Em vez de escolher um ponto, a equipe carrega um **conjunto** de soluções possíveis e o estreita conforme aprende. Pesquisadores que estudaram a Toyota deram nome a isso, projeto baseado em conjuntos, e Ballard resume o que defendem: mapear o espaço de alternativas, integrar pela interseção e provar que é viável antes de se comprometer [@ballard2000, p. 7-8].

Ele conta o contrário também. Em um caso de obra, arquitetura, estrutura, fabricação e climatização foram trocando valores para os furos de uma viga. Cada um mandava um número fechado, o seguinte o alterava, e o ciclo só terminou quando a montadora fabricou a viga por conta própria, e o grupo não aceitou. Ninguém tinha dito ao outro a **faixa** que aceitava [@ballard2000, p. 4-5].

O texto tem um capítulo paulista. Um grupo de escritórios de projeto de São Paulo ia experimentar, em supermercados, a troca de informação incompleta: cada etapa começaria assim que houvesse dado suficiente. Esperavam cair de mais de 90 para 46 dias de projeto e de 12 para 4 reuniões de coordenação [@ballard2000, p. 9]. São **expectativas**, escritas antes da aplicação. O texto não traz o resultado, e não encontramos nesta busca um relato posterior.

## Dizer "é provisório" não informa quase nada
Enquanto uma decisão espera, outras pessoas precisam trabalhar. O que você diz a elas?

Christian Terwiesch, Christoph Loch e Arnoud De Meyer estudaram a troca de informação preliminar em uma montadora alemã e propuseram separar duas qualidades [@terwiesch2002]. A **precisão** diz quão exata é a informação. A **estabilidade** diz quão provável é que ela mude. Segundo o resumo do artigo, o retrabalho causado por informação preliminar chegava a metade da capacidade de engenharia.

As duas são independentes, e por isso há quatro avisos diferentes possíveis:

| | Vai mudar pouco | Pode mudar bastante |
|---|---|---|
| **Exata** | "O número tem 8 dígitos." | "Hoje são 8 dígitos; a central ainda discute." |
| **Em faixa** | "Terá entre 6 e 10 dígitos, isso é firme." | "Algo entre 6 e 20, talvez com letras." |

Os autores recomendam trabalhar com faixas quando não há ambiguidade no trabalho seguinte e quando é barato esperar ou manter alternativas. Recomendam mandar um valor e refazer depois quando parar custa caro e refazer é barato [@terwiesch2002].

Na biblioteca, a equipe do totem consegue trabalhar com a faixa firme "entre 6 e 10 dígitos": ela reserva espaço para dez. Com o valor exato e instável, constrói para oito e refaz. **Uma faixa firme costuma valer mais para quem espera do que um número exato que vai mudar.** Dizer só "é provisório" deixa a pessoa sem saber em qual das quatro casas está.

## Traduzir o desencontro resolve hoje e pode gravar o defeito
O conserto da primeira passada foi ensinar o sistema a aceitar `BIB-7` e `7`. A internet viveu essa escolha em escala mundial, e o balanço está escrito.

Um conselho antigo dos protocolos mandava ser rigoroso no que se envia e tolerante no que se recebe. Em 2023, o conselho que supervisiona a arquitetura da internet publicou uma revisão, a RFC 9413. Ela reconhece que a tolerância ajudou no começo, quando era mais importante pôr a rede para funcionar do que aperfeiçoar o texto [@rfc9413, seção 2.1]. E descreve o preço. Quem recebe passa a aceitar a variação. Quem envia não é avisado de nada. O defeito se espalha, vira padrão de fato, e quem chega depois é obrigado a imitá-lo [@rfc9413, seção 4.1].

O documento observa que existem **dois pontos estáveis** [@rfc9413, seção 4.2]. Se quase todos exigem o formato certo, quem chega errado falha cedo e se corrige. Se quase todos toleram, quem chega precisa tolerar também. O meio não dura. Isso explica por que "emergir" pode terminar tão bem ou tão mal com as mesmas pessoas: depende de para qual dos lados o grupo escorregou primeiro.

A recomendação serve à biblioteca linha por linha. Avise quem mandou o formato estranho, em vez de consertar em silêncio. Se a tradução for inevitável, anote qual é a forma desejada e o plano para retirar o remendo [@rfc9413, seção 5]. Uma tradução com data de saída é uma decisão que espera. Uma tradução sem data é a decisão, tomada pelo totem.

## O tubo vazio: pagar pouco hoje para não quebrar depois
Michael Keymer, em um mestrado do MIT orientado por Sarah Slaughter, reuniu 37 soluções de projeto que deixam um prédio pronto para mudar e estimou custo e economia de cada uma [@keymer2000, p. 77-88]. É a versão medida do tubo dentro da parede.

O primeiro resultado contraria um medo comum. Preparar para a mudança encareceu a obra, na mediana, 0,2%. A média foi 1,6%, e houve um caso de 22,4% [@keymer2000, p. 82].

O segundo separa as soluções boas das caras. Para cada uma, ele dividiu o que se poupa em **uma** mudança pelo que se gasta a mais na construção. O conduíte extra vazio devolveu 48 vezes o que custou. O piso elevado, 1,2 vez. Cinco soluções ficaram abaixo de 1: só se pagam depois de várias mudanças, ou nunca [@keymer2000, p. 86-87].

Isso dá uma regra que o próprio número entrega. Se a solução devolve $B$ vezes o custo em uma mudança, e a chance de essa mudança acontecer é $q$, preparar compensa em média quando

$$ q \cdot B > 1, \quad \text{isto é,} \quad q > \frac{1}{B}. $$

| Solução | $B$ | Chance mínima de a mudança acontecer |
|---|---|---|
| Conduíte extra vazio | 48 | 2,1% |
| Fibras extras | 13 | 7,7% |
| Canaleta aparente | 2,9 | 34% |
| Piso elevado | 1,2 | 83% |

A coluna da direita é conta desta aula. Ela diz que quase nunca é erro passar o tubo vazio, e que o piso elevado só se justifica com quase certeza. Em sistemas, tubos vazios são coisas como: um campo de versão em um arquivo trocado, um identificador que não carrega significado, um ponto único por onde passa a leitura do número do exemplar. Custam horas. O piso elevado é o motor de regras configurável para multas que ninguém pediu.

::: limite De quem são esses números
As 37 soluções foram escolhidas por serem conhecidas e usadas, não por sorteio. Os custos são estimativas sobre um prédio de Cambridge, sem desconto do valor do dinheiro no tempo, e supõem que a mudança ocorra uma vez em todo o edifício [@keymer2000, p. 62, 85]. O autor nota que a estrutura, a parte mais lenta, é a que mais limita as outras [@keymer2000, p. 81]. A passagem para software é analogia.
:::

O cuidado que separa um tubo vazio de um exagero cabe em uma frase: o tubo **não faz nada** até ser usado. Se o que você deixou pronto já exige manutenção, teste e explicação, é piso elevado.

## Quando a lei escolhe a hora
Há decisões que ninguém pode deixar emergir, porque a norma fixa o momento. A Lei Geral de Proteção de Dados manda adotar medidas de segurança para proteger dados pessoais e acrescenta que elas devem ser observadas **desde a fase de concepção** do produto ou do serviço até a sua execução [@lgpd, art. 46, § 2º]. O lugar dos dados pessoais, na tabela da rede, não está na lista das decisões cedo só porque custa 30 dias depois. Está porque a lei põe a pergunta no começo. A conta de quanto custa mudar nem precisa ser feita.

Outra lei mostra o caso de uma decisão intencional tomada tarde, por um país inteiro. Desde janeiro de 2023, o número do CPF é o número único e suficiente para identificar uma pessoa nos bancos de dados de serviços públicos [@lei14534, art. 1º]. Antes de olhar as quatro escolhas, então, uma equipe que atende o poder público pergunta: alguma delas já foi decidida fora daqui? O que muda para o tratamento de dados está em [aula:lgpd]; a leitura jurídica do seu caso é de quem tem essa habilitação.

## Um veto de 1997 separou o que decidir do que deixar aberto
O melhor exemplo brasileiro desta aula está em uma mensagem de veto.

Em abril de 1997, o Congresso aprovou uma lei que criava um número único de identidade para cada pessoa. O projeto fixava também a **composição** do número: duas letras para o estado, três letras para o município e oito algarismos. O presidente sancionou a criação do número e vetou a composição [@veto9454]. As razões cabem em duas frases, e poderiam ter saído de uma reunião de arquitetura. A tecnologia e os processos mudam depressa, e o que fosse escrito em lei não poderia ser ajustado. E fixar os dígitos antes da hora impediria usar **outros identificadores que o governo já tinha** [@veto9454].

A decisão foi partida em duas. O princípio, um número para cada pessoa, ficou intencional. A forma ficou para emergir. Era um tubo vazio.

Vinte e seis anos depois, o tubo foi usado. A lei de 2023 acrescentou um parágrafo ao mesmo artigo de 1997: para o número único, adota-se o do CPF [@lei9454, art. 1º, § 2º]. O CPF tem onze algarismos e nenhuma letra [@pinto2019, p. 35]. Com a composição original em vigor, essa saída exigiria desfazer o que a lei tinha fixado.

Seria um final feliz se não fosse a outra metade. A lei de 1997 dava 180 dias para a regulamentação e 360 para o início da implementação [@lei9454, art. 5º]. Entre o princípio e a forma passaram-se vinte e seis anos, e nesse intervalo a saúde criou o seu próprio número, com a história que a próxima parte conta.

O caso ensina os dois lados de uma vez. **Deixar a forma em aberto preservou a melhor alternativa. Deixá-la em aberto sem um sinal que funcionasse custou uma geração.** Um prazo escrito não foi suficiente. A leitura é desta aula: as duas normas mostram o que se decidiu e quando, e não por que demorou.

## O cartão da decisão que espera
A primeira passada pede uma lista com o sinal que faz a decisão acontecer. Este é um modelo preenchido. Cabe em meia página, e cada campo existe por um motivo visto acima.

| Campo | Exemplo preenchido |
|---|---|
| Pergunta em aberto | Como calcular a multa por atraso? |
| Quem está rio abaixo | A carta de aviso; ninguém mais, por enquanto |
| Alternativas vivas e último dia de cada uma | Valor fixo (dia 100); valor por dia (dia 100); sem multa (dia 110) |
| O que vamos aprender, com quem, até quando | Reunião das seis bibliotecas, dia 40; dados de atraso de duas unidades, dia 30 |
| Sinal que dispara | A ata da reunião, ou o dia 90, o que vier primeiro |
| O que vale enquanto isso | Sem cobrança. Isto é firme até o dia 90 |
| Tubo vazio deixado | O valor fica em uma configuração, lida em um só lugar |
| Quem cuida | Jandira, coordenação das unidades |

Dois campos fazem a diferença entre emergir e abandonar. **O que vale enquanto isso** evita que cada unidade invente a sua regra provisória. O **dia de guarda**, escondido dentro do sinal, garante que a decisão aconteça mesmo se a reunião for cancelada. Pessoas e números são fictícios.

## A lista inteira da rede, em uma página
Aplicadas às escolhas da rede, as perguntas desta parte dão uma tabela que cabe na parede. As duas últimas linhas apareceram durante a conversa, e isso é comum: contar dependentes faz surgir decisões que ninguém tinha listado.

| Escolha | Rio abaixo | Norma fixa a hora? | O que se aprende esperando | Conduta |
|---|---|---|---|---|
| Número do exemplar | 5, um deles em papel | não | quase nada | decidir hoje, com as seis unidades |
| Lugar dos dados pessoais | 5, dados de gente | sim, desde a concepção | nada que mude a obrigação | decidir hoje |
| Regra da multa | 1 | não | a posição das bibliotecas | esperar, com cartão |
| Cor dos botões | 0 | não | o gosto de quem usa | quem faz a tela escolhe |
| Marca do totem | 0 agora, muitos depois da compra | compra pública tem regras próprias | o desempenho em duas unidades | esperar, com último dia por fornecedor |
| O que fazer sem conexão | tudo o que é registrado no balcão | não | como cada unidade se vira hoje | testar nesta semana |

A linha do totem mostra uma situação frequente: hoje nada depende da marca, e no dia seguinte à compra tudo depende. O custo não cresce aos poucos; ele salta. Para escolhas assim, a pergunta "quanto vai custar em seis meses?" engana, e a pergunta "**que acontecimento muda o preço?**" acerta. Assinar, imprimir, publicar, migrar e ensinar são os saltos mais comuns.

A última linha é a que o caso do cartão do SUS ensina a não esquecer. Ela não é uma escolha entre alternativas bonitas. É a condição para as outras valerem no lugar mais difícil.

# quebre
## A arquitetura emerge mesmo? Depende, e a lista do "depende" é longa
Lianping Chen e Muhammad Ali Babar levaram a pergunta a 102 pessoas com experiência em ágil e em arquitetura. A tese em teste era a mais forte: refatorar aos poucos, sempre, faria surgir uma arquitetura satisfatória. O resultado, segundo o resumo, é que isso depende do contexto, e eles listam vinte fatores que ajudam ou atrapalham [@chenbabar2014]. É um estudo de percepção: mostra o que praticantes relatam, e não mede arquiteturas.

Quem acredita na emergência costuma apoiá-la no teste escrito antes do código, que "faria o bom desenho aparecer". Também aqui a evidência é menos generosa que a fama.

| Trabalho | O que reuniu | O que diz sobre o desenho |
|---|---|---|
| Mäkinen e Münch (2014) | 19 publicações com dados | Menos defeitos; coesão e acoplamento quase não mudam, e a complexidade talvez caia um pouco [@makinen2014, p. 13] |
| Ghafari e outros (2020) | revisões e estudos primários de uma década | Resultados contraditórios; cinco tipos de diferença entre os estudos explicam por quê [@ghafari2020, p. 1] |
| Aniche e Gerosa (2015) | 25 pessoas de 6 empresas brasileiras | A prática não conduz o desenho sozinha; dá espaço para pensar, ocasião de refatorar e retorno rápido [@aniche2015] |

O terceiro trabalho, feito no Brasil, é o que melhor explica os outros dois. O teste não desenha. Ele **avisa** quem desenha. Sem alguém prestando atenção ao aviso, nada emerge. Fowler dizia o mesmo de outro modo: o desenho evolutivo precisa de uma vontade que o faça convergir, e essa vontade mora em pessoas [@fowler2004].

## Os projetos que melhor evoluíram investiram mais em arquitetura
Se "emergir" e "planejar" fossem opostos, quem lança cedo deveria investir pouco em arquitetura. Alan MacCormack e colegas olharam 29 projetos de 17 empresas de software para a internet, no fim dos anos 1990. Um painel de 14 especialistas deu notas à qualidade dos produtos.

Duas coisas andaram com a qualidade alta. Uma foi pôr cedo, na mão de clientes, uma versão com poucas funções: esse único fator acompanhou mais de um terço da variação da qualidade. A outra foi um **alto investimento em arquitetura** [@maccormack2001]. As duas juntas, nos mesmos projetos bons.

A explicação dos autores desfaz o paradoxo. Para mudar tarde, o produto precisa ser modular e aceitar acréscimos, e isso exige escolhas explícitas no começo. **A arquitetura intencional é o que torna o resto emergente.** A equipe do navegador da Microsoft contou que o melhor da versão 3 foi ter dividido o produto em componentes logo no início; a partir daí, o desenho das partes de fora só foi congelado uma semana antes da entrega [@maccormack2001].

::: limite Vinte e nove projetos de um mundo que passou
É uma associação, em uma amostra pequena, de um setor e de uma época. Equipes melhores podem investir em arquitetura **e** lançar cedo por serem melhores. O investimento foi relatado pelas empresas. O estudo não diz quanto é o suficiente.
:::

## Treze times organizados e nenhum conjunto
Um relato publicado por pesquisadores da Universidade de São Paulo mostra a emergência parando na fronteira do time. A empresa era a Locaweb, de hospedagem de sites, com cerca de cem pessoas desenvolvendo. Depois de adotar o ágil, os times melhoraram muito por dentro. Cada um cuidava do seu sistema do começo ao fim.

O conjunto continuou sem dono. Os sistemas conversavam entre si, e não havia combinado sobre como. Um time adotava um padrão da web; outro criava o próprio protocolo. Quem precisava falar com os dois implementava os dois [@dediana2010, p. 3]. O texto resume com uma frase que vale para qualquer rede: a solução mais simples para um time muitas vezes impunha complexidade aos outros [@dediana2010, p. 3]. Com treze times, a conversa informal já não alcançava todo mundo.

A resposta não foi voltar ao plano completo. Um grupo com gente dos próprios times passou a combinar **só as fronteiras**: o que deve ser feito, sem dizer como. O que cada sistema era por dentro continuou com cada time [@dediana2010, p. 4, 6]. Como esse grupo se organizava é assunto da aula seguinte, [aula:arqpapeis].

Leia com o filtro certo. O primeiro autor liderava o grupo que descreve, o relato cobre menos de um ano, e não há medida de antes e depois [@dediana2010, p. 3, 10]. Ele documenta bem o problema. Sobre o tamanho do ganho, só temos a opinião de quem conduziu.

## Decidir cedo não segurou o número do cartão do SUS
O caso central desta aula tem um número, muitas unidades e uma decisão tomada na hora certa. Mesmo assim, deu errado durante anos.

O Cartão Nacional de Saúde estava previsto desde 1996 e começou como piloto em 1999, em 44 municípios [@cunha2002, p. 870-871]. Rosani Evangelista da Cunha, do Ministério da Saúde, listou em 2002 as perguntas que guiaram as principais decisões. A primeira era como identificar cada pessoa **de maneira única**. A resposta também estava escrita: um número nacional, ligado ao município de residência, impresso no cartão [@cunha2002, p. 871]. Foi arquitetura intencional de manual.

Dezessete anos depois, Eviston Borges Pinto examinou a base em uma monografia de especialização na Universidade Federal de Minas Gerais. Em fevereiro de 2019 havia 299,5 milhões de registros. Tirando os óbitos, sobravam 78,4 milhões a mais do que a população estimada do país, cerca de 26% da base [@pinto2019, p. 35-36].

O que aconteceu entre a decisão e a base? As primeiras versões do sistema de cadastro funcionavam de forma descentralizada e sem conexão. Uma pessoa atendida em outra cidade era cadastrada de novo, porque a unidade não tinha como saber que ela já existia [@pinto2019, p. 17]. O número único dependia de uma consulta que o sistema não conseguia fazer. **A decisão estava certa no papel, e o mecanismo que a faria valer não existia no balcão.** É o canto da intenção perdida.

```svg alt="Barras em milhões. População em 2018: 208. Registros de pessoas vivas em 2019: 287. Registros em julho de 2025: 340. Em setembro de 2025: 287. Meta para abril de 2026: 229" legenda="Compare cada barra com a linha azul, que é a população de 2018. As contagens vêm de fontes e critérios diferentes: leia a ordem de grandeza."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="388" y="22" font-size="15" text-anchor="end" fill="#a9b7c6">milhões</text><text x="12" y="40" font-size="15" text-anchor="start" fill="#e6edf3">população, 2018</text><rect x="12" y="48" width="204" height="16" rx="4" fill="#6aaeff"/><text x="223.84" y="62" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">208</text><text x="12" y="86" font-size="15" text-anchor="start" fill="#e6edf3">registros de vivos, 2019</text><rect x="12" y="94" width="281" height="16" rx="4" fill="#fb8b8b"/><text x="301.26" y="108" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">287</text><text x="12" y="132" font-size="15" text-anchor="start" fill="#e6edf3">registros, julho de 2025</text><rect x="12" y="140" width="333" height="16" rx="4" fill="#fb8b8b"/><text x="353.2" y="154" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">340</text><text x="12" y="178" font-size="15" text-anchor="start" fill="#e6edf3">registros, setembro de 2025</text><rect x="12" y="186" width="281" height="16" rx="4" fill="#facc15"/><text x="301.26" y="200" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">287</text><text x="12" y="224" font-size="15" text-anchor="start" fill="#e6edf3">meta, abril de 2026</text><rect x="12" y="232" width="224" height="16" rx="4" fill="#0f1419" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><text x="244.42" y="246" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">229</text><path d="M216 44V252" stroke="#6aaeff" stroke-width="1.5" stroke-dasharray="4 5"/></svg>
```

A parte seguinte da história trata de consertar depois. Por volta de 2014, uma versão nova trouxe uma ferramenta especializada em juntar registros repetidos. A monografia conclui duas coisas ao mesmo tempo. O crescimento desordenado parou. E o estoque antigo ficou: a ferramenta, configurada como estava, não conseguiu tratar os registros criados pelas versões anteriores [@pinto2019, p. 38]. Os repetidos parecem se concentrar entre os que não têm CPF; o autor apresenta isso como inferência [@pinto2019, p. 37].

Em setembro de 2025, o Ministério da Saúde anunciou o CPF como identificador do usuário. A base tinha 340 milhões de registros em julho e caiu para 286,8 milhões; a previsão era inativar 111 milhões até abril de 2026 [@agenciagov2025], chegando perto dos 228,9 milhões de CPFs ativos [@conasems2025]. A adaptação dos sistemas tinha prazo até dezembro de 2026 [@agenciagov2025]. Não encontramos, nesta busca, um balanço publicado do resultado.

Quatro lições, e a última costuma ser esquecida.

1. **Uma decisão intencional tem duas partes**: a regra e o que a faz valer no lugar mais fraco da rede. Pergunte como ela funciona sem internet, numa sexta-feira, com fila.
2. **Consertar a entrada é diferente de consertar o estoque.** São dois projetos, com preços diferentes.
3. **O custo cai fora do sistema.** Registro repetido é histórico de vacina partido em dois. Quem descobre é a pessoa atendida.
4. **O identificador novo também exclui.** Estrangeiros, indígenas e ribeirinhos sem CPF continuam identificados pelo cadastro de saúde, e há um registro temporário para quem é atendido sem o número, como em emergências [@agenciagov2025]. Um identificador único que todos têm menos alguns precisa dizer, no mesmo dia, o que acontece com esses alguns.

::: limite O que as fontes não permitem afirmar
O texto de 2002 é de alguém do próprio Ministério, e os números de 2025 vêm de comunicação oficial. A diferença entre registros e população **estima** duplicados; não os conta um a um. E não sabemos quanto do problema viria mesmo com conexão perfeita, porque documento perdido e nome escrito de dois jeitos também duplicam.
:::

## Fazer antes ou consertar depois: um bairro responde
Quanto custa chegar tarde com a base? Em software, quase nunca existem dois sistemas iguais em que um recebeu a base antes e o outro depois. Em cidades, existiu algo próximo disso.

Nos anos 1970 e 1980, a Tanzânia e o Banco Mundial instalaram ruas e redes de água em 24 bairros. Em 12, a infraestrutura veio antes, em terreno vazio, e as pessoas construíram as próprias casas depois. Nos outros 12, veio depois, em bairros que já existiam. O custo direto por metro quadrado, na primeira rodada, foi quase igual: 2,20 e 2,37 dólares [@michaels2021, p. 6].

Guy Michaels e colegas foram ver o resultado mais de trinta anos depois. Os bairros que receberam a base **antes** tinham casas maiores, traçado mais regular e melhor acesso a rua e água que áreas vizinhas também vazias na origem. Os que receberam **depois** se pareciam com os vizinhos não atendidos, e às vezes estavam piores; a infraestrutura provavelmente se deteriorou [@michaels2021, p. 3-4]. No primeiro grupo, o ganho estimado no valor do terreno, em Dar es Salaam, foi de pelo menos 75 dólares por metro quadrado, contra um custo de no máximo 13 [@michaels2021, p. 4].

Em São Paulo, a pergunta foi feita pelo lado da conta. Alex Abiko e colegas, da Universidade de São Paulo, compararam o custo de urbanizar favelas já ocupadas, no programa Guarapiranga, com o de instalar redes em um loteamento formal. Levar a infraestrutura depois custou de **duas a três vezes** mais por família [@abiko2007, seção 5.2]. E variou muito: de cerca de 7 mil a 46 mil reais por família, conforme o lugar [@abiko2007, seção 5.2]. Quem chega depois paga mais e também sabe menos quanto vai pagar. Os autores avisam que as contas não cobrem exatamente as mesmas coisas, porque urbanizar uma favela inclui reassentar pessoas e conter encostas. A conclusão razoável não é que as famílias deveriam ter esperado a prefeitura: elas precisavam morar.

O detalhe mais útil está na divisão do trabalho. O governo não construiu as casas. Definiu ruas, lotes e água, e parou. **Pouca coisa intencional, no lugar certo, e muita coisa emergente em volta.** A explicação dos autores é que uma base boa anima cada família a investir, e esse investimento ajuda a conservar a base.

::: limite Três freios antes de levar isto a uma apresentação
**Causa.** A comparação dos bairros novos usa áreas vizinhas também vazias e é cuidadosa. A dos bairros já ocupados é descritiva, e os próprios autores pedem cautela [@michaels2021, p. 4].

**Quem ficou de fora.** O programa dava preferência a pessoas pobres, mas não às mais pobres, e com o tempo moradores com mais escolaridade foram chegando [@michaels2021, p. 4, 8]. Base boa também valoriza e expulsa.

**Distância.** Um bairro não é um sistema. O que se transfere é a pergunta sobre a ordem, e não o número.
:::

## A decisão de verdade às vezes acontece antes da reunião
Há um quinto caso que o quadro de intenção e resultado não mostra: a decisão que já foi tomada, com todos fingindo que ela está em aberto.

Chantal Cantarelli e colegas estudaram duas grandes ferrovias holandesas. Em uma delas, a linha de carga entre o porto de Roterdã e a Alemanha, o Parlamento aprovou o projeto em 1994 [@cantarelli2010, p. 10]. Só que a linha entrou nos planos em 1990 como **a** solução, foi objeto de acordo com o país vizinho e nunca foi comparada a sério com outras saídas, como ampliar o transporte por rio [@cantarelli2010, p. 10-11]. Os autores separam a decisão **formal** de construir da decisão **real**, tomada bem antes, com custos ainda mal conhecidos. Dão quatro sinais de que isso está acontecendo: apego ao que já se gastou, necessidade de se justificar, compromisso que só aumenta, e alternativas que se fecham [@cantarelli2010, p. 8]. São dois casos escolhidos por serem grandes e bem documentados; mostram como o travamento ocorre, e não com que frequência.

A versão miúda existe em todo projeto. A ata diz "avaliar fornecedor até o dia 60". No dia 12, alguém ligou o sistema ao fornecedor para uma demonstração; no dia 30, três telas dependiam dele. A decisão emergiu, e a reunião do dia 60 é teatro.

Duas defesas. Conte o que está rio abaixo **da opção provisória**, e não só da definitiva: ela endurece do mesmo jeito. E pergunte em voz alta, na primeira reunião, "se escolhêssemos a outra hoje, o que teríamos de desfazer?". Se a resposta já for longa, a hora de decidir era antes.

## O que cresce quando ninguém olha
A decisão abandonada não fica parada. Antonio Martini, Jan Bosch e Michel Chaudron acompanharam sete unidades de cinco grandes empresas para entender como a distância entre a arquitetura desejada e a real se acumula. Parte cresce o tempo todo, por motivos que ninguém controla por inteiro: o negócio muda, times trabalham em paralelo, a tecnologia envelhece [@martini2015, p. 245-246]. As empresas agiam quando a crise chegava, com tudo parado para uma reforma grande. O estudo sugere que reformas parciais e frequentes adiam a crise; eliminar tudo não é realista [@martini2015, p. 246-247]. As curvas do artigo são desenhos do que as pessoas relataram, e não medições, como os autores avisam.

João Arthur Brunet Monteiro mediu. Na tese de doutorado que defendeu na Universidade Federal de Campina Grande, ele tirou uma fotografia a cada duas semanas, por nove meses, de quatro projetos de código aberto, e contou violações das regras de arquitetura documentadas [@monteiro2014, p. 32-34]. Houve períodos de limpeza, quase sempre concentrados. Mesmo assim, o saldo tendia a crescer quando não era enfrentado [@monteiro2014, p. 36-38]. E o que foi consertado voltava: entre as violações corrigidas, de 11% a 23% reapareceram em três dos projetos. No quarto foram 94%, por causa de uma mudança desfeita no meio do período [@monteiro2014, p. 43].

Juntos, os dois trabalhos descrevem o que "deixar emergir" produz sem cuidado: nem caos imediato, nem boa forma. Um saldo pequeno, constante, que só aparece quando já é grande. A regra que se confere sozinha, a cada mudança, é o assunto de [aula:fitness].

## Agora a arquitetura pode emergir em quarenta segundos
Assistentes que escrevem código mudaram a velocidade do problema. Phongsakon Mark Konrad e colegas, da Universidade do Sul da Dinamarca, pediram a um agente três versões do mesmo atendimento por conversa, mudando só o texto do pedido. A primeira saiu com 141 linhas e 2 arquivos. A terceira, com 827 linhas, 6 arquivos e um banco de dados que ninguém pediu pelo nome [@konrad2026, p. 2-3].

Os autores apresentam o caso como ilustração, e não como experimento, e o trabalho é um artigo de posição. A observação importa mesmo assim: estrutura, banco e forma de integração foram escolhidos em um único gesto, em segundos, sem registro. É decisão abandonada em escala industrial.

O remédio usa o que esta aula já montou. Antes de pedir que a ferramenta construa, escreva no pedido as escolhas intencionais: o formato do identificador, o lugar dos dados pessoais, o que não pode ser criado sem perguntar. Depois, peça a lista do que o agente decidiu sozinho e conte o que está rio abaixo de cada item. O que tiver dependentes vai para a mesa. O resto pode emergir.

## Contar dependentes também engana, de quatro maneiras
O método desta aula tem os seus próprios buracos, e convém conhecê-los antes que alguém os use contra você.

**O dependente invisível.** Só se conta o que se vê. A planilha que alguém montou para o relatório do conselho não aparece em desenho nenhum. Procure por quem **reclamaria**, e não só pelo que está ligado.

**Todos valem um.** Na contagem, a carta de cobrança e o laudo de acessibilidade pesam igual. Um único dependente pode ser uma pessoa que perde o atendimento. Antes de comparar números, pergunte se algum dos itens muda a vida de alguém; esse não entra na soma, entra na frente.

**A contagem vira meta.** Se decisões com mais de cinco dependentes exigem uma reunião demorada, elas começarão a ter quatro. Use o número para começar a conversa, e não para dispensá-la.

**O desenho envelhece.** Uma escolha com zero dependentes em março pode ter doze em junho. A contagem vale na data em que foi feita. Refaça quando houver um dos saltos: assinar, imprimir, publicar, migrar, ensinar.

Existe ainda uma objeção mais funda. Entrincheiramento não é sempre ruim. O que muita gente usa costuma estar ali porque funciona, e a dificuldade de mudar protege as pessoas de reformas por capricho. Wimsatt e Schank descrevem o mecanismo sem chamá-lo de defeito: é por ele que a evolução conserva o que sustenta o resto [@wimsatt2004, p. 3]. Contar dependentes diz quanto custa mudar. Não diz que se deva evitar que as coisas criem raiz.

## "Emergente" também serve para não assumir nada
As duas palavras têm uso político, e quem coordena precisa ouvir os dois.

"Vai emergir" pode querer dizer "não quero pôr meu nome nisso". A decisão some da ata e reaparece como fato, tomada por quem tinha menos poder para recusá-la: a pessoa do plantão que precisou de um formato às três da manhã. Quando dá errado, a culpa é dela.

"Isto é intencional" pode querer dizer "já decidi por vocês". Ganha ar de técnica uma escolha que nem encarecia. As bibliotecas menores descobrem a regra da multa pronta, com o argumento de que a arquitetura precisa ser definida cedo.

Um estudo brasileiro sugere que o vazio entre os dois é comum. Pesquisadores da PUC do Paraná entrevistaram 14 profissionais de arquitetura de uma instituição financeira que trabalha com ágil em larga escala. Encontraram práticas muito diferentes entre si e nenhum processo formal para cuidar da dívida de arquitetura [@silveira2025]. Lemos o resumo. São percepções de uma única instituição, e de um único papel.

A pergunta que protege os dois lados é a mesma: "**quem perde se esta escolha estiver errada, e essa pessoa foi ouvida?**". Ela serve contra quem adia para não responder e contra quem decide para não perguntar.

::: debate Afinal, quem tem razão?
**A favor da emergência:** no começo se sabe pouco; previsões de uso falham; o que não foi construído não precisa ser mantido; e as práticas que barateiam a mudança existem.

**A favor da intenção:** grupos que não conversam não convergem; a base que chega tarde rende menos; o que foi copiado para fora não volta; e a lei às vezes fixa a hora.

**Onde cada um acerta:** dentro de um time que conversa todo dia, com poucos dependentes, a emergência ganha. Entre times, com dados gravados, gente de fora ou norma no meio, ganha a intenção. O engano dos dois lados é escolher **um** modo para o sistema inteiro. A unidade é a decisão, uma por uma.
:::

## Quatro datas de uma decisão que ninguém quis assinar
Uma empresa fictícia de armazéns refrigerados guarda peixe, sorvete e vacina de rebanho. Cada palete leva uma etiqueta com o código do lote. Siga a história pelo calendário.

**4 de maio.** Dois clientes grandes pedem formatos diferentes de código. Duílio, diretor comercial, já disse sim aos dois. Saulo, principal de arquitetura, percebe o choque e escreve na ata: "o formato do lote vai emergir do uso". Ele tem um argumento bonito sobre aprender antes de decidir. Tem também um motivo que não escreveu: escolher um formato é desmentir Duílio na frente da diretoria.

**19 de maio, 2h40.** Chegam 60 paletes sem código que o sistema aceite. Wanda, supervisora da noite, telefona para dois números e ninguém atende. O peixe não espera na doca. Ela põe um "-B" no fim do código e manda guardar. Funciona.

**30 de junho.** Há 4.100 paletes com "-B". O faturamento lê o hífen como erro, e três clientes recebem cobrança em dobro.

**2 de julho.** Na reunião, alguém pergunta quem autorizou o "-B". Olham para a escala da noite.

Wanda tomou a decisão que quatro pessoas mais bem pagas tinham evitado. Ela não podia adiar, e por isso é a única com o nome na história. É esse o detalhe a guardar: **a escolha que a ata chama de emergente desce até encontrar alguém que não pode esperar.**

Ninguém ali quis o mal de Wanda. Duílio lutava para não perder um contrato que paga dois armazéns, e nunca soube que "cada um com o seu código" tinha custo. A diretora de operação, Graça, leu "vai emergir" e supôs que havia um plano. Saulo pensou em falar com Duílio na semana seguinte, e a semana seguinte trouxe outro incêndio.

Mary Steffel, Elanor Williams e Jaclyn Perrmann-Graham estudaram o gesto de passar uma escolha adiante. Em uma série de experimentos, as pessoas delegavam mais quando a escolha afetava outra pessoa, e sobretudo quando todas as opções eram ruins. Evitar a culpa explicava uma parte. A outra parte era não querer sentir-se responsável pelo mau resultado de alguém, mesmo sem ninguém saber de quem foi a escolha [@steffel2016]. Uma opção ruim para um dos clientes é exatamente a mesa de Saulo.

O estudo também contraria a nossa história. As participantes evitavam passar a decisão a quem estava **abaixo** delas, porque a culpa voltaria. Saulo não delegou a Wanda, e juraria isso com sinceridade. Ele não delegou a ninguém, e o turno da noite fez o resto. Omitir alcança quem a delegação pouparia. Essa comparação é da aula. Do estudo, lemos o comunicado da universidade da primeira autora, e não o artigo, que não abriu; as situações eram imaginadas, como reservar um hotel.

**O que Saulo podia fazer em 4 de maio.** Decidir ele mesmo e comunicar: resolve em um dia, e ele descobre em seguida que não tinha mandato para contrariar o comercial. Levar o choque aos dois diretores, com data: expõe Duílio, custa uma relação que levou anos, e a decisão pode demorar. Declarar a espera, com uma regra para a madrugada: ninguém perde a face, e fica um provisório que cria raiz.

**O que ele fez em 2 de julho.** Falou antes que a pergunta chegasse a Wanda. "O '-B' foi a resposta certa a uma pergunta que eu deixei aberta em maio. Eu sabia do choque entre os dois formatos e escrevi 'vai emergir' para não levar o assunto a esta mesa. O erro é meu, e o conserto também." Depois pediu uma decisão a Graça e a Duílio, os dois juntos, até sexta: um código interno da empresa, com o código de cada cliente em um campo ao lado.

Custou. Duílio ouviu em público o que deveria ter ouvido em maio, em particular, e passou um mês respondendo a Saulo por e-mail e com cópia. Reetiquetar os 4.100 paletes levou nove noites. E um dos clientes, que tinha a promessa por escrito, ganhou um desconto.

**Um degrau acima.** Quem é principal tem um teste para o próprio "vamos esperar": se a conversa que falta fosse agradável, eu já a teria tido? Se a resposta é sim, não é arquitetura, é medo, e o medo pede ajuda, e não um princípio. Uma diretora no lugar de Graça vai mais fundo. Dois "sim" incompatíveis saíram da empresa porque a comissão de Duílio conta contratos assinados, e ninguém o obriga a perguntar à operação. Fui eu que aprovei essa conta? Então o "-B" também leva a minha assinatura.

::: exercicio Ache o sujeito da frase
Procure, nas atas do seu projeto, uma frase sem sujeito sobre uma escolha: "vai emergir", "será definido", "vemos depois". Reescreva-a com quem decide, até quando, o que vale enquanto isso e **quem vai esbarrar nela primeiro, a que horas do dia**. Acrescente uma linha que você não poria na ata: o motivo pelo qual ninguém a tinha escrito assim.
:::
::: solucao
Exemplo: "Graça e Duílio escolhem o formato do lote até 11 de maio. Até lá, vale o código do cliente A para todos, e o cliente B recebe um número provisório da lista na doca. Quem esbarra nisto primeiro é o turno da noite, às 2h; o telefone de plantão é o do Saulo." E a linha de fora da ata: "ninguém queria dizer ao comercial que os dois 'sim' não cabem juntos".

**Correção, de 0 a 5.** Põe um nome com autoridade, e não "o time" (1). Tem data (1). Tem uma regra provisória que a pessoa da ponta consiga aplicar sozinha (1). Nomeia quem esbarra primeiro, e lhe dá a quem telefonar (1). A linha privada é honesta e não vira acusação (1).
:::

# agora
## Exercícios, do reconhecimento à decisão

::: exercicio 1. Três destinos
Classifique cada situação como intencional, emergente ou abandonada, e diga o que faltaria para mudar de classe. (a) O coral combinou que a voz solista será escolhida depois do terceiro ensaio, por votação. (b) Cada posto de saúde guarda a data em um formato, e ninguém sabe desde quando. (c) A cooperativa definiu, com as cinco filiais, um código de produto antes de abrir a loja virtual.
:::

::: solucao
(a) Emergente: há um sinal (o terceiro ensaio), um modo de decidir e aprendizado no meio. (b) Abandonada: existe um resultado, sem escolha e sem dono. Para virar emergente, faltam a lista das alternativas, quem cuida, um sinal e uma regra que valha enquanto isso. (c) Intencional: escolha anterior ao uso, com quem será afetado. Falta conferir se ela **funciona** em todas as filiais, para não virar intenção perdida.
:::

::: exercicio 2. O dia em que cada alternativa morre
Uma feira de ciências abre no dia 60. O convite pode ser em braile e tinta (30 dias para ficar pronto), só impresso (12 dias) ou por mensagem (2 dias). A folga combinada é de 5 dias. No dia 28, a comissão diz que "ainda está vendo as três opções". O que ela perdeu, e desde quando?
:::

::: solucao
Últimos dias: 60 − 30 − 5 = 25; 60 − 12 − 5 = 43; 60 − 2 − 5 = 53. No dia 28, o convite em braile já caiu, há três dias. Ninguém decidiu excluir quem lê em braile, e o calendário decidiu. A alternativa que atende a menos gente costuma ser a de prazo mais longo. Por isso ela deve ser olhada primeiro.
:::

::: exercicio 3. Esperar ou decidir
Um time estima 40% de chance de errar a escolha do mapa, 20 dias para refazer e 0,5 dia de trabalho parado por dia de espera. Com as visitas já marcadas, a chance de errar cai pela metade a cada 10 dias. Qual é o melhor dia? O que muda se as visitas forem canceladas?
:::

::: solucao
$\lambda = \ln 2/10 \approx 0{,}0693$. Então $\lambda p R = 0{,}0693 \times 0{,}4 \times 20 \approx 0{,}555$, maior que 0,5. O melhor dia é $t^* = \ln(0{,}555/0{,}5)/0{,}0693 \approx 1{,}5$. Na prática, esperar só a primeira visita. Sem visitas, $\lambda = 0$ e o melhor dia é hoje.

Repare como a resposta é sensível: a espera se paga por muito pouco. Quando $\lambda p R$ e $w$ são parecidos, não brigue pela data. Decida e vigie o sinal de erro.
:::

::: exercicio 4. Tubo vazio ou piso elevado?
Uma escola faz um sistema de matrículas. Há duas propostas de preparo. A: guardar o idioma da mensagem em um campo, hoje sempre "português"; custa 2 horas e pouparia 60 se vier um segundo idioma. B: construir um editor de regras de desconto; custa 200 horas e pouparia 90 a cada mudança de regra. A direção acha que há 15% de chance de um segundo idioma, e as regras mudaram uma vez em seis anos. O que fazer?
:::

::: solucao
Em A, $B = 60/2 = 30$, e a chance mínima é 1/30, cerca de 3,3%. Com 15%, compensa. Em B, $B = 90/200 = 0{,}45$: seriam precisas pelo menos três mudanças para pagar, o que levaria perto de dezoito anos no ritmo passado, sem contar a manutenção do editor. Faça A, recuse B, e deixe a regra de desconto escrita em um só lugar do sistema. A palavra da direção sobre os 15% é palpite; a decisão aguenta até perto de 3%, e por isso o palpite pode ser grosseiro.
:::

::: exercicio 5. Uma prova curta
Mostre que, se duas alternativas têm o mesmo custo de erro e a mesma espera, a de aprendizado mais rápido nunca tem custo total maior, qualquer que seja o dia escolhido. Depois diga se ela sempre deve ser decidida mais cedo.
:::

::: solucao
Sejam $\lambda_1 < \lambda_2$. Para todo $t \ge 0$, $e^{-\lambda_2 t} \le e^{-\lambda_1 t}$, e portanto $C_2(t) \le C_1(t)$. Em particular, o mínimo de $C_2$ não passa do mínimo de $C_1$.

O melhor dia, porém, não anda sempre na mesma direção. Com $pR = 6$ e $w = 0{,}07$: para uma meia-vida de 90 dias, a melhor data é hoje; para 7 dias, é o dia 22; para 1 dia, $\lambda = 0{,}693$ e $t^* = \ln(59{,}4)/0{,}693 \approx 5{,}9$. Aprender devagar demais manda decidir já. Aprender em ritmo médio manda esperar. Aprender muito depressa manda esperar pouco.
:::

## Uma questão de qualificação: nove creches e uma matrícula
::: exercicio 6. A central única
Uma associação fictícia reúne nove creches comunitárias. Hoje cada uma tem a sua lista de espera, em papel ou planilha. A prefeitura vai pagar por uma central única e exige que ela abra em 150 dias. Os fatos:

- Um fornecedor garante que o identificador da criança "pode ficar para depois, o sistema gera um código". Estima 5 dias para mudar isso em seis meses.
- A coordenadora da creche mais afastada diz que, na dela, 12 de cada 100 crianças ainda não têm CPF, muitas de famílias recém-chegadas de outros países. A média das nove é 3 em 100.
- O registro de alergias existe em três formatos. Uma cozinheira conta que já ligou para outra creche para entender uma ficha.
- A regra da fila é disputada. Três creches priorizam quem mora perto; quatro, famílias em que todos os adultos trabalham; duas não souberam explicar. A prefeitura diz que "a regra pode emergir do uso".
- O aplicativo de mensagens que o fornecedor prefere leva 100 dias para ser contratado. A alternativa, ligação e papel, leva 10.

Escreva, em até duas páginas: (1) o que decidir já, o que esperar e com que sinal; (2) o que fazer com a estimativa de 5 dias; (3) a resposta à frase da prefeitura; (4) o que pode dar errado mesmo que tudo seja decidido na hora certa.
:::

::: solucao Uma resposta defensável, comentada
**(1) Já, já, com prazo e com prazo.** *Identificador:* decidir agora. Um código próprio da central, sem significado, com o CPF como dado que pode faltar. O CPF como única chave deixaria de fora 12 em cada 100 crianças de uma creche. *Alergias:* decidir agora o conjunto mínimo de campos, com as cozinheiras e uma profissional de saúde; o risco aqui é a segurança de uma criança, e nenhuma conta de dias o representa. *Fila:* esperar com data. As nove creches simulam as três regras com as listas atuais e decidem até o dia 60, em ata. *Mensagens:* com folga de 10 dias, o último dia do aplicativo é 150 − 100 − 10 = 40. Até lá, um teste com uma creche. Se não houver resposta no dia 40, abre com ligação e papel, e o aplicativo entra depois.

**(2) A estimativa.** Cinco dias é o custo de mudar **o programa**. Peça a lista do que estará rio abaixo em seis meses: fichas impressas, arquivos na prefeitura, cadernos das creches. O fornecedor não mentiu; ele contou só o que é dele. Vale pedir por escrito quem paga o resto.

**(3) A prefeitura.** Uma regra de fila decide quem fica sem vaga. Se ela "emergir do uso", quem a criará é a pessoa que atende o telefone, sem mandato e com a família na linha. A fila pode ser decidida **depois de aprender**, e não pode ser decidida por omissão. Convém também perguntar à área jurídica do município que critérios a norma já fixa.

**(4) O que ainda pode falhar.** A creche mais afastada pode ficar sem conexão e cadastrar de novo, como no cartão do SUS. O teste é funcionar um dia inteiro sem rede e juntar depois. E a regra escolhida pode ser boa na média e ruim para as recém-chegadas; peça o resultado da simulação separado por creche.

**Outra resposta que se sustenta:** abrir a central só com o cadastro e as alergias, mantendo as nove filas por mais um semestre. Custa uma promessa menor à prefeitura e compra aprendizado sobre a regra mais disputada. É preferível se a simulação até o dia 60 não couber na rotina das creches.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Hora de decidir | "Tudo já" ou "tudo depois" | Separa as cinco escolhas | Calcula o dia 40 e diz o que vale se ninguém decidir |
| Estimativa | Aceita ou desconta os 5 dias | Pergunta o que ficou de fora | Lista os dependentes e quem paga cada um |
| Pessoas | Usa a média de 3% | Cita a creche com 12% | Desenha o caminho de quem não tem CPF desde o primeiro dia |
| Execução | Termina na decisão | Prevê um teste | Verifica o mecanismo no lugar mais fraco |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em projetos de código aberto, o número de dependentes de uma decisão no dia em que é tomada prevê melhor o esforço de mudá-la do que a idade da decisão?

**Método.** Estudo retrospectivo. Escolha 10 projetos que mantêm registros de decisão em arquivo. Selecione decisões depois substituídas. Para cada uma, conte os arquivos e pacotes que dependiam dela na data da decisão e na véspera da troca, e meça o tamanho da mudança que a substituiu.

**Análise.** Compare duas previsões, por idade e por dependentes, em decisões que não foram usadas para ajustar o modelo. Registre o plano antes de olhar os dados.

**Ameaças à validade.** Só entram decisões que mudaram: as caras demais nunca aparecem na amostra, e isso **esconde** o efeito que se procura. Compare com uma amostra das que não mudaram. Dependentes fora do repositório ficam invisíveis. E tamanho de mudança em linhas é uma aproximação pobre de esforço.

**O que derrubaria esta aula.** Se a idade previr tão bem quanto os dependentes, a parte sobre o rio abaixo perde força, e contar meses volta a ser suficiente.

# lembrar
## O que está firme, o que é medido e o que é opinião
**É conta.** Esperar só compensa quando se aprende mais depressa do que se perde. Grupos que escolhem sem se ver raramente coincidem. As duas afirmações seguem das premissas escritas, e caem se as premissas caírem.

**É medido, com limites.** Bairros com base anterior às casas ficaram melhores que vizinhos sem ela [@michaels2021]. Preparar prédios para mudar custou pouco, na mediana das soluções estudadas [@keymer2000]. Obras grandes que subestimam a dificuldade costumam terminar mal [@flyvbjerg2016]. Violações de arquitetura voltam depois de corrigidas [@monteiro2014].

**É relato de quem pratica.** A emergência depende do contexto [@chenbabar2014]. Entre muitos times, combinar as fronteiras ajudou [@dediana2010].

**É leitura desta aula.** A transferência de embriões, prédios e bairros para sistemas; o quadro de intenção e resultado; o último dia por alternativa.

## O debate que mudou de lugar
Durante vinte anos, a pergunta foi se o desenho pode nascer da refatoração. Fowler já achava, em 2004, que o ponto de equilíbrio entre planejar e refatorar ainda não era conhecido [@fowler2004]. Continua assim: não encontramos, nesta busca, um estudo que diga em que ponto ele fica.

A discussão atual tem outro centro. Ferramentas geram estrutura inteira em segundos, e o texto de Konrad e colegas aponta a distância entre a velocidade de criar e a de revisar [@konrad2026, p. 4]. Se mudar o que está dentro do sistema fica muito barato, a curva se achata outra vez, e mais coisas poderiam emergir. Só que o preço do que está **fora** dele não caiu: a etiqueta colada, a carta enviada, o hábito de quem atende. A aposta desta aula é que a fronteira entre cedo e tarde vai se afastar da linguagem e do arcabouço e se concentrar em identificadores, dados de pessoas e contratos. É uma previsão, e pode estar errada.

## Três perguntas abertas, e como investigar cada uma
::: aberto Quanto a prática da equipe achata a curva?
**Por que está aberta:** a defesa da emergência depende de baratear a mudança tardia, e a pesquisa sobre a principal dessas práticas continua contraditória [@ghafari2020].

**Método:** acompanhar por dois anos equipes que adotam teste e integração contínua em momentos diferentes, comparando cada uma com ela mesma.

**Dado:** esforço de mudanças do mesmo tipo, classificadas às cegas pelo número de dependentes.

**Ameaça:** quem adota costuma ser quem já ia melhorar.

**O que mudaria a conclusão:** se o esforço cair só nas mudanças sem dependentes externos, a emergência ganha território limitado, e não geral.
:::

::: aberto Uma faixa firme ajuda mais que um valor provisório?
**Por que está aberta:** o quadro de precisão e estabilidade veio de uma montadora [@terwiesch2002], e não encontramos aplicação medida em software.

**Método:** experimento com duplas que constroem a partir de uma especificação que muda no meio. Metade recebe valor exato marcado como provisório; metade, faixa marcada como firme.

**Dado:** retrabalho, tempo total e o que cada dupla acreditou que podia mudar.

**Ameaça:** tarefas curtas não reproduzem a pressão de um prazo de verdade.

**O que mudaria a conclusão:** se as duplas tratarem a faixa como exata, o problema é de comunicação, e não de forma.
:::

::: aberto Quem decide quando ninguém decide?
**Por que está aberta:** os estudos lidos descrevem acúmulo e violações, e pouco sobre **quem** faz a escolha de fato quando ela é omitida.

**Método:** entrevistas e diários em três organizações, partindo de decisões sem dono e voltando até a pessoa que as tomou na prática.

**Dado:** cargo, turno, vínculo e consequência sofrida por essa pessoa.

**Ameaça:** participantes podem temer represália; proteja a identidade e devolva o resultado primeiro a eles.

**O que mudaria a conclusão:** se a omissão recair igualmente sobre todos os cargos, a crítica de poder desta aula está exagerada.
:::

## Leve isto para a segunda-feira
Pegue a próxima decisão que alguém chamou de "a gente vê depois". Vinte minutos, com quem está rio abaixo na sala.

1. **Quem guarda ou copia isto?** Siga as setas até o fim. Pinte o que sai da organização.
2. **Alguma norma já escolheu a hora?**
3. **O que vamos saber em um mês, e quem está descobrindo?** Sem nome e sem tarefa, decidam hoje.
4. **Que alternativas estão vivas, e em que dia cada uma morre?**
5. **O que vale enquanto isso, e isso é firme até quando?**
6. **Existe um tubo vazio barato?** Se der trabalho manter, não é tubo vazio.
7. **Como a decisão funciona no lugar mais fraco da rede?** Teste ali primeiro.

**Quando não usar.** Em um protótipo que será jogado fora, a lista atrapalha: deixe emergir e jogue fora de verdade. Em um time pequeno, com um sistema e nenhum dependente externo, a conversa diária resolve quase tudo. E quando a escolha já foi feita por alguém com poder para isso, não encene uma espera: diga que está decidido, registre o motivo e o que faria rever.

## O que faria esta aula mudar de conselho
Se estudos comparáveis mostrarem que grupos de muitos times convergem sozinhos com a mesma frequência que grupos que combinam fronteiras, a defesa da intenção perde a sua melhor razão. Se o custo de mudar identificadores e dados gravados cair como caiu o de mudar código, a lista do que se decide cedo encolhe. Até lá, a regra curta continua de pé com um acréscimo: **decida cedo o que muita gente vai guardar, garanta que a decisão funciona no balcão, e deixe o resto esperar com data, dono e trabalho.**
