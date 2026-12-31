# ideia
## Ler um desenho é fazer perguntas a ele
Marivalda dirige as operações da Nascente, uma lavanderia industrial que cuida dos lençóis e das toalhas de 64 hotéis. Passou vinte anos na hotelaria e nunca escreveu uma linha de código. Em uma segunda-feira de março, a equipe de sistemas pôs um desenho na parede: oito caixas, dez setas, tudo muito limpo.

"É lindo", ela disse. E era. Na mesma semana, contou a doze hotéis que, a partir de maio, cada um veria no celular onde estava o próprio enxoval.

Em 4 de maio, sete dos doze telefonaram. Não havia nada no celular. A caixa "Tela do hotel" estava no desenho, com o mesmo traço das outras. Ela só não existia ainda.

Ninguém tinha mentido. A equipe desenhou o que pretendia fazer. Marivalda leu o que já havia. As duas coisas couberam na mesma folha, porque **o papel não avisa quando está falando do futuro**.

A caixa e a empresa são inventadas, e os números também. O erro é comum, e tem conserto. Esta aula ensina o que Marivalda aprendeu depois: não é preciso saber construir um sistema para ler o desenho dele. É preciso saber que pergunta cada tipo de desenho responde, e qual ele deixa calada.

## Três marcas a lápis: existe, promessa, sem volta
Quem dirige não vai conferir se a tecnologia é boa. Há gente melhor para isso na sala. O trabalho de quem dirige é outro: saber **o que está comprando, o que pode prometer lá fora e o que não vai conseguir desfazer**.

Para isso, três marcas são suficientes.

::: definicao As três marcas, nesta aula
**Existe:** funciona hoje, e alguém consegue mostrar agora. **Promessa:** alguém pretende fazer, e ainda não funciona fora da mesa de quem faz. **Sem volta:** depois deste ponto, desfazer custa mais do que a empresa aceitaria pagar, em dinheiro, em confiança ou em dado que já saiu.
:::

As duas primeiras são opostas. A terceira corre por fora: uma coisa que existe pode ser sem volta, e uma promessa também. A promessa que Marivalda fez aos doze hotéis não existia no sistema e já era sem volta na boca dela.

O custo de voltar atrás em uma decisão técnica tem aula própria, [aula:reversivel]. Aqui interessa **achar** esses pontos em uma folha feita por outra pessoa.

## Cinco desenhos, cinco perguntas
Há dezenas de tipos de diagrama. Na prática da autora, cinco cobrem quase tudo o que chega à mesa de uma diretoria. Cada um responde a uma pergunta e fica mudo sobre as outras quatro.

```svg alt="Cinco faixas, uma por tipo de desenho, cada uma com a sua pergunta: mapa, peças, conversa, vida de uma coisa e calendário" legenda="Os cinco desenhos desta aula e a pergunta que cada um responde. Leia de cima para baixo: do mais aberto ao que tem data."
<svg viewBox="0 0 400 352" font-family="system-ui"><rect width="400" height="352" fill="#0f1419"/><rect x="8" y="10" width="384" height="58" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(20 24) scale(1.2)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M3.6 9h16.8" /><path d="M3.6 15h16.8" /><path d="M11.5 3a17 17 0 0 0 0 18" /><path d="M12.5 3a17 17 0 0 1 0 18" /></g><text x="64" y="35" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">1. O mapa</text><text x="64" y="56" font-size="15" text-anchor="start" fill="#e6edf3">Onde termina o que é nosso?</text><path d="M34 68V78" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="8" y="78" width="384" height="58" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(20 92) scale(1.2)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /></g><text x="64" y="103" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">2. As peças</text><text x="64" y="124" font-size="15" text-anchor="start" fill="#e6edf3">O que existe hoje, e o que é promessa?</text><path d="M34 136V146" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="8" y="146" width="384" height="58" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><g transform="translate(20 160) scale(1.2)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="64" y="171" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">3. A conversa</text><text x="64" y="192" font-size="15" text-anchor="start" fill="#e6edf3">E se ninguém responder?</text><path d="M34 204V214" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="8" y="214" width="384" height="58" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(20 228) scale(1.2)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="64" y="239" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">4. A vida de uma coisa</text><text x="64" y="260" font-size="15" text-anchor="start" fill="#e6edf3">De que quadro não se volta?</text><path d="M34 272V282" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="8" y="282" width="384" height="58" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(20 296) scale(1.2)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2v-12" /><path d="M16 3v4" /><path d="M8 3v4" /><path d="M4 11h16" /></g><text x="64" y="307" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">5. O calendário</text><text x="64" y="328" font-size="15" text-anchor="start" fill="#e6edf3">Que porta se fecha, e em que dia?</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="7s" begin="0s" repeatCount="indefinite" path="M34 10V340"/></circle></svg>
```

O nome técnico ajuda quando você precisa pedir. "Mapa" é o diagrama de contexto. "Peças" é o de contêineres. "Conversa" é o de sequência. "Vida de uma coisa" é o de estados. "Calendário" é o plano em barras. Ninguém vai corrigir você por dizer "me mostre a conversa".

O erro mais caro é levar uma pergunta ao desenho errado. Marivalda perguntou "quando?" a um desenho de peças. Ele não sabia responder, e não disse que não sabia.

**Em uma frase:** antes de olhar as caixas, descubra que pergunta a folha responde.

## O que fica com as aulas vizinhas
Como **fazer** um desenho que não engane está em [aula:diagramaruim] e em [aula:notacao]. Por que a diretoria e a equipe recebem folhas diferentes, em [aula:doisdesenhos]. Que perguntas fazer para achar **riscos** em um desenho, em [aula:riscoarq]. Esta aula fica do seu lado da mesa: você recebeu a folha pronta, tem vinte minutos e não pode redesenhar nada.

# imagine
## O cardápio acerta na mesma letra e engana na cozinha
Em um cardápio, todos os pratos têm a mesma letra. Alguns estão prontos. Um precisa ser pedido na véspera. Outro acabou ontem, e ninguém trocou a folha. Quem escolhe pela letra se decepciona com a mesma facilidade com que Marivalda se decepcionou.

**Onde acerta.** A pergunta útil ao garçom não é "como se faz?". É "tem hoje?". Você pode dirigir um restaurante sem saber cozinhar, e não pode dirigi-lo sem saber fazer essa pergunta.

**Onde engana.** O garçom sabe a resposta e a dá na hora. Em um sistema, quem apresenta o desenho às vezes não sabe em que estado está a caixa do colega. "Está quase" pode ser o que ouviu no corredor.

**O que esconde.** No restaurante, o prato errado volta para a cozinha. Um bolo de casamento cortado não volta. Alguns quadros do desenho são bolo cortado, e o cardápio não tem símbolo para isso.

# preveja
## Prevemos que a folha mostra o sistema de hoje
É a previsão que derrubou Marivalda, e ela tem boa companhia. Sebastian Baltes e Stephan Diehl perguntaram a 394 pessoas que trabalham com software sobre o último desenho que tinham feito. A maior parte era informal: 68% das próprias autoras e autores a classificaram assim [@baltes2014, p. 7]. Entre os desenhos que ninguém revisou, a vida útil mediana era de algumas **horas**. Entre os revisados, de várias semanas [@baltes2014, p. 5].

Pense no que isso quer dizer para a folha que chega a você. Ela pode ter nascido em uma conversa de dez minutos, para pensar, e ter sido passada a limpo para a sua reunião. O capricho veio depois. A idade e o estado das caixas não vieram junto.

Por isso a primeira pergunta não é sobre tecnologia: **"de que dia é este desenho, e que dia ele mostra?"**. São duas datas. A folha de Marivalda era de março e mostrava dezembro.

## Prevemos que traço caprichado quer dizer coisa pronta
Em 1996, Jutta Schumann e três colegas mostraram a mesma casa a 54 arquitetos e arquitetas em três versões: planta exata de computador, imagem sombreada e esboço com cara de lápis. Perguntaram qual usariam para apresentar uma primeira ideia a um cliente. Entre quem usava computador no trabalho, 53% escolheram o esboço. Para apresentar o resultado final, só 8% [@schumann1996].

Quem projeta casas sabe, então, que **o acabamento do desenho fala**. O esboço diz "ainda dá para mexer". E as pessoas mexem: 69% disseram que desenhariam direto sobre o esboço, contra 33% sobre a imagem sombreada [@schumann1996].

Na sua reunião, isso vira um aviso. O programa que faz diagramas entrega tudo com acabamento de obra pronta, até a ideia de ontem à noite. Se ninguém na sala põe a mão na folha, pode ser respeito pelo acabamento, e não concordância.

Há o outro lado. No mesmo estudo, a planta exata ganhou do esboço em ser entendida e reconhecida [@schumann1996]. Jo Wood e colegas viram que o traço de esboço atrapalha a comparação de tamanhos, e que o efeito dele sobre a participação das pessoas varia conforme a tarefa [@wood2012, p. 1, 10]. Não peça rabiscos. Peça **traço limpo com marca de estado**.

## Prevemos que o tracejado explica sozinho
Que marca pedir? Nadia Boukhelifa e colegas compararam quatro jeitos de mostrar incerteza em uma linha: borrão, tracejado, tom de cinza e traço de esboço. O esboço foi tão intuitivo quanto o borrão. E o tracejado foi o preferido das pessoas [@boukhelifa2012].

Preferido não quer dizer entendido. Em um desenho, tracejado já significa "resposta", em outro, "opcional", em outro, "por dentro do prédio vizinho". Kate Wright e colegas contaram as setas de um livro didático de biologia: 632 das 1.214 figuras tinham setas, quase sem ligação entre o estilo e o sentido, e **menos de 1%** trazia uma legenda [@wright2018]. As pessoas entrevistadas, estudantes de graduação, se confundiram.

Se um livro revisado por muita gente é assim, a folha da terça-feira não será melhor. Faça a pergunta sem vergonha: "o que quer dizer a linha tracejada **aqui**?".

## Prevemos que entendemos, porque a figura é clara
Existe um jeito de testar, e ele dói. Leonid Rozenblit e Frank Keil mostraram que as pessoas acham que entendem como as coisas funcionam com muito mais precisão do que de fato entendem. A ilusão é mais forte quando há um mecanismo **à vista** [@rozenblit2002]. Lemos o resumo.

Um desenho é exatamente isso: um mecanismo à vista. Chanan Glezer e colegas deram diagramas a estudantes, mediram os acertos e perguntaram quão compreensível era a figura. Não acharam relação entre a sensação e o acerto [@glezer2005, p. 11].

Daí sai o gesto mais útil desta aula. Depois de ouvir a explicação, diga: **"deixa eu contar de volta"**. Conte a história de uma toalha, do hotel até o hotel, com o dedo na folha. Onde você travar, um de vocês dois não sabe. Os dois casos são boa notícia.

# rodar
## O que ela fez depois do telefonema
Marivalda ligou para os doze hotéis. Contou que tinha prometido o que não existia. Quatro deles tinham avisado os próprios hóspedes, e ela deu um mês de desconto a esses, 18 mil ao todo.

Depois foi à sala de sistemas. Clodoaldo, o gerente, esperava uma bronca. Isaltina, a arquiteta principal, já tinha o desenho aberto. Marivalda disse: "eu li errado, e a sua folha me deixou ler errado. Quero que você me ensine a ler. Cinco desenhos, vinte minutos cada um. Eu trago café".

Repare no que ela não pediu: um resumo. Quem só lê resumo depende de quem resume.

Cada leitura abaixo tem a figura, os comentários de Isaltina e **um erro que Marivalda cometeu**.

## Primeira leitura: o mapa diz onde termina o que é nosso
```svg alt="Mapa com o rastreio do enxoval no centro. Em volta, hotel, motorista, quem vende a etiqueta e cobrança, ligados por setas com verbo. Embaixo, tracejada e sem seta, a pousada sem internet" legenda="Desenho 1, o mapa, com três comentários. A caixa vermelha não estava no original: foi a leitura que a encontrou."
<svg viewBox="0 0 400 446" font-family="system-ui"><rect width="400" height="446" fill="#0f1419"/><rect x="120" y="122" width="160" height="62" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><g transform="translate(130 138) scale(1.2)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 5a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v14a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-14" /><path d="M3 10h18" /><path d="M10 3v18" /></g><text x="168" y="149" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Rastreio</text><text x="168" y="169" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">do enxoval</text><rect x="8" y="14" width="118" height="48" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(16 24) scale(1.2)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M9 8l1 0" /><path d="M9 12l1 0" /><path d="M9 16l1 0" /><path d="M14 8l1 0" /><path d="M14 12l1 0" /><path d="M14 16l1 0" /><path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16" /></g><text x="54" y="43" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Hotel</text><rect x="262" y="14" width="130" height="48" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(268 24) scale(1.2)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="302" y="43" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Motorista</text><path d="M66 62L66 153L111 153" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M120 153L109 147L109 159z" fill="#34d399"/><text x="76" y="100" font-size="15" text-anchor="start" fill="#e6edf3">pede</text><path d="M334 62L334 153L289 153" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M280 153L291 159L291 147z" fill="#34d399"/><text x="326" y="100" font-size="15" text-anchor="end" fill="#e6edf3">entrega</text><rect x="8" y="236" width="130" height="48" rx="9" fill="#1c2530" stroke="#a9b7c6" stroke-width="2"/><g transform="translate(14 246) scale(1.2)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><text x="48" y="257" font-size="15" text-anchor="start" fill="#e6edf3">Quem vende</text><text x="48" y="276" font-size="15" text-anchor="start" fill="#e6edf3">a etiqueta</text><rect x="262" y="236" width="130" height="48" rx="9" fill="#1c2530" stroke="#a9b7c6" stroke-width="2"/><g transform="translate(268 246) scale(1.2)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -8" /><path d="M3 10l18 0" /><path d="M7 15l.01 0" /><path d="M11 15l2 0" /></g><text x="302" y="265" font-size="15" text-anchor="start" fill="#e6edf3">Cobrança</text><path d="M160 184L160 260L147 260" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M138 260L149 266L149 254z" fill="#a9b7c6"/><text x="152" y="218" font-size="15" text-anchor="end" fill="#e6edf3">compra de</text><path d="M240 184L240 260L253 260" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M262 260L251 254L251 266z" fill="#a9b7c6"/><text x="250" y="218" font-size="15" text-anchor="start" fill="#e6edf3">avisa</text><rect x="90" y="306" width="220" height="48" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(98 316) scale(1.2)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="134" y="335" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Pousada sem internet</text><circle cx="280" cy="122" r="11" fill="#facc15"/><text x="280" y="127.5" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">1</text><circle cx="66" cy="126" r="11" fill="#facc15"/><text x="66" y="131.5" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">2</text><circle cx="310" cy="306" r="11" fill="#facc15"/><text x="310" y="311.5" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">3</text><text x="14" y="384" font-size="15" text-anchor="start" fill="#e6edf3">1  O que é nosso: só o centro</text><text x="14" y="408" font-size="15" text-anchor="start" fill="#e6edf3">2  Toda seta precisa de um verbo</text><text x="14" y="432" font-size="15" text-anchor="start" fill="#e6edf3">3  Quem falta também é notícia</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="0s" repeatCount="indefinite" path="M66 62L66 153L112 153"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="1s" repeatCount="indefinite" path="M334 62L334 153L288 153"/></circle></svg>
```

**Como se lê.** Comece pelo centro: é o sistema de que se está falando. Em volta ficam pessoas e outros sistemas. Cada seta tem um verbo, e se lê como frase: "o hotel pede", "o motorista entrega", "nós compramos de quem vende a etiqueta".

**O erro dela.** Marivalda leu "avisa", na seta para a cobrança, como "nós cobramos". Isaltina corrigiu: a cobrança é de outra equipe, com outro contrato. "Se a fatura sair errada, você vai ligar para nós, e nós não podemos mexer." Tudo o que fica fora do centro você não controla, mesmo quando paga.

**A pergunta que o mapa não responde.** Ele não diz quem **falta**. Foi ela que notou, por saber de hotel: "cadê a pousada da serra? Eles anotam em caderno. Não tem internet na rouparia". Onze dos 64 clientes eram assim. A caixa vermelha da figura nasceu ali.

**Leve daqui:** leia as setas em voz alta e pergunte quem usaria isto e não está na folha.

## Segunda leitura: as peças dizem o que se comprou
```svg alt="Duas colunas com as mesmas oito peças. À esquerda, todas com o mesmo traço. À direita, três cheias existem, duas estão em ensaio e três tracejadas são promessa" legenda="Desenho 2, as peças. Nenhuma caixa mudou de nome. O que mudou foi o traço, a cor e o ícone, e com eles a promessa que se podia fazer."
<svg viewBox="0 0 400 446" font-family="system-ui"><rect width="400" height="446" fill="#0f1419"/><text x="100" y="24" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">Em março</text><text x="300" y="24" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">A mesma folha, lida</text><rect x="8" y="38" width="184" height="38" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="100" y="63" font-size="15" text-anchor="middle" fill="#e6edf3">Etiqueta</text><rect x="208" y="38" width="184" height="38" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(214 45) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="244" y="63" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Etiqueta</text><rect x="8" y="83" width="184" height="38" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="100" y="108" font-size="15" text-anchor="middle" fill="#e6edf3">Leitor do galpão</text><rect x="208" y="83" width="184" height="38" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(214 90) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="244" y="108" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Leitor do galpão</text><rect x="8" y="128" width="184" height="38" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="100" y="153" font-size="15" text-anchor="middle" fill="#e6edf3">Registro central</text><rect x="208" y="128" width="184" height="38" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(214 135) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="244" y="153" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Registro central</text><rect x="8" y="173" width="184" height="38" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="100" y="198" font-size="15" text-anchor="middle" fill="#e6edf3">Painel interno</text><rect x="208" y="173" width="184" height="38" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(214 180) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="244" y="198" font-size="15" text-anchor="start" fill="#e6edf3">Painel interno</text><rect x="8" y="218" width="184" height="38" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="100" y="243" font-size="15" text-anchor="middle" fill="#e6edf3">Aviso ao motorista</text><rect x="208" y="218" width="184" height="38" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(214 225) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="244" y="243" font-size="15" text-anchor="start" fill="#e6edf3">Aviso ao motorista</text><rect x="8" y="263" width="184" height="38" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="100" y="288" font-size="15" text-anchor="middle" fill="#e6edf3">Tela do hotel</text><rect x="208" y="263" width="184" height="38" rx="9" fill="#3a1f31" stroke="#f472b6" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(214 270) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="244" y="288" font-size="15" text-anchor="start" fill="#e6edf3">Tela do hotel</text><rect x="8" y="308" width="184" height="38" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="100" y="333" font-size="15" text-anchor="middle" fill="#e6edf3">Baixa automática</text><rect x="208" y="308" width="184" height="38" rx="9" fill="#3a1f31" stroke="#f472b6" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(214 315) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="244" y="333" font-size="15" text-anchor="start" fill="#e6edf3">Baixa automática</text><rect x="8" y="353" width="184" height="38" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="100" y="378" font-size="15" text-anchor="middle" fill="#e6edf3">Cobrança por peça</text><rect x="208" y="353" width="184" height="38" rx="9" fill="#3a1f31" stroke="#f472b6" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(214 360) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="244" y="378" font-size="15" text-anchor="start" fill="#e6edf3">Cobrança por peça</text><rect x="8" y="402" width="124" height="34" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="70" y="424" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">3 existem</text><rect x="138" y="402" width="124" height="34" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="200" y="424" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">2 em ensaio</text><rect x="268" y="402" width="124" height="34" rx="9" fill="#3a1f31" stroke="#f472b6" stroke-width="2" stroke-dasharray="7 5"/><text x="330" y="424" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">3 prometidas</text><rect class="move" x="206" y="38" width="188" height="42" rx="10" fill="none" stroke="#ffffff" stroke-width="2.5"><animate attributeName="y" dur="9s" repeatCount="indefinite" calcMode="discrete" values="36;81;126;171;216;261;306;351"/></rect></svg>
```

**Como se lê.** Cada caixa é algo que se instala, se conserta e pode parar. Ponha o dedo em uma e pergunte: "posso ver esta funcionando agora?". Isaltina respondeu oito vezes. Três sim. Duas "sim, na minha mesa". Três "ainda não".

**O erro dela.** Quando ouviu "o painel interno está pronto", marcou "existe". Estava pronto para a equipe que o fez. Nenhum supervisor de galpão o tinha aberto. "Pronto" é a palavra mais perigosa da folha, e a próxima parte traz uma escada para ela.

**O que ficou da leitura.** Três caixas existem, duas estão em ensaio e três são promessa. A mesma folha de março, agora com três traços. Se ela tivesse sido assim, os telefonemas não teriam acontecido.

**Leve daqui:** peça para ver. "Me mostra" custa dois minutos e vale mais que "está pronto?".

## Terceira leitura: a conversa mostra quem espera por quem
```svg alt="Conversa entre hotel, tela e galpão. O hotel avisa que faltam 12 peças, o galpão acha 9, a tela pergunta se faltam 3. Vêm 24 horas de silêncio, e a tela manda dar baixa em 3" legenda="Desenho 3, a conversa. Na faixa vermelha ninguém falou, e mesmo assim algo foi decidido."
<svg viewBox="0 0 400 464" font-family="system-ui"><rect width="400" height="464" fill="#0f1419"/><rect x="8" y="8" width="108" height="44" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(14 16) scale(1.2)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M9 8l1 0" /><path d="M9 12l1 0" /><path d="M9 16l1 0" /><path d="M14 8l1 0" /><path d="M14 12l1 0" /><path d="M14 16l1 0" /><path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16" /></g><text x="76" y="36" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Hotel</text><path d="M62 52V404" fill="none" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 5"/><rect x="146" y="8" width="108" height="44" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(152 16) scale(1.2)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-6a1 1 0 0 1 1 -1" /><path d="M5 16h4a1 1 0 0 1 1 1v2a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-2a1 1 0 0 1 1 -1" /><path d="M15 12h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-6a1 1 0 0 1 1 -1" /><path d="M15 4h4a1 1 0 0 1 1 1v2a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-2a1 1 0 0 1 1 -1" /></g><text x="214" y="36" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Tela</text><path d="M200 52V404" fill="none" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 5"/><rect x="284" y="8" width="108" height="44" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><g transform="translate(290 16) scale(1.2)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><text x="352" y="36" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Galpão</text><path d="M338 52V404" fill="none" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 5"/><path d="M65 90L188 90" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M197 90L186 84L186 96z" fill="#34d399"/><rect x="70.0" y="66" width="122" height="19" fill="#0f1419"/><text x="131.0" y="81" font-size="15" text-anchor="middle" fill="#e6edf3">faltam 12 peças</text><path d="M203 136L326 136" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M335 136L324 130L324 142z" fill="#6aaeff"/><rect x="208.0" y="112" width="122" height="19" fill="#0f1419"/><text x="269.0" y="127" font-size="15" text-anchor="middle" fill="#e6edf3">procure</text><path d="M335 182L212 182" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M203 182L214 188L214 176z" fill="#facc15"/><rect x="208.0" y="158" width="122" height="19" fill="#0f1419"/><text x="269.0" y="173" font-size="15" text-anchor="middle" fill="#e6edf3">achei 9</text><path d="M197 228L74 228" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M65 228L76 234L76 222z" fill="#6aaeff"/><rect x="70.0" y="204" width="122" height="19" fill="#0f1419"/><text x="131.0" y="219" font-size="15" text-anchor="middle" fill="#e6edf3">faltam 3. Certo?</text><rect x="8" y="252" width="240" height="62" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(16 268) scale(1.2)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="54" y="278" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">24 horas de silêncio</text><text x="54" y="299" font-size="15" text-anchor="start" fill="#e6edf3">e o desenho segue</text><circle cx="248" cy="252" r="11" fill="#fb8b8b"/><text x="248" y="257.5" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">?</text><path d="M203 360L326 360" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M335 360L324 354L324 366z" fill="#fb8b8b"/><rect x="205" y="336" width="128" height="19" fill="#0f1419"/><text x="269" y="351" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">dê baixa em 3</text><text x="14" y="432" font-size="15" text-anchor="start" fill="#a9b7c6">O tempo desce. Linha cheia pede; tracejada</text><text x="14" y="452" font-size="15" text-anchor="start" fill="#a9b7c6">responde. Procure a resposta que não veio.</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="7s" begin="0s" repeatCount="indefinite" path="M62 90L200 90L200 136L338 136L338 182L200 182L200 228L62 228"/></circle></svg>
```

**Como se lê.** Cada coluna é alguém. O tempo desce. Linha cheia pede, linha tracejada responde. Leia como um diálogo de teatro, uma fala por vez.

**O erro dela.** Marivalda leu as quatro primeiras falas e achou ótimo. Ia virar a folha. Isaltina pôs o dedo no espaço vazio: "e se o hotel não responder?". No desenho, 24 horas de silêncio valiam como um sim. As peças que faltavam eram dadas como perdidas, e o hotel pagava por elas.

"Sábado", disse Marivalda. "A governanta folga no fim de semana. Vocês vão cobrar todo mundo na segunda-feira."

Isaltina não sabia disso. Marivalda não sabia que havia uma regra ali. **O desenho juntou as duas metades.**

**A pergunta que a conversa não responde.** Quanto demora e quantas vezes acontece. Uma fala que ocupa um centímetro pode levar um segundo ou três dias. Pergunte.

**Leve daqui:** procure a resposta que não veio. Toda linha cheia pede uma tracejada, e o que acontece sem ela é uma decisão de alguém.

## Quarta leitura: a vida de uma peça mostra o beco
```svg alt="Estados de uma peça de enxoval: limpa, no hotel, na lavagem e de volta. Do hotel ela pode ficar sumida e, sem resposta em 24 horas, baixada, quando o hotel paga. Uma volta tracejada, de 30 dias, vai de baixada a sumida" legenda="Desenho 4, a vida de uma peça. Procure o quadro de onde nenhuma seta sai de volta. Ali mora quase toda reclamação futura."
<svg viewBox="0 0 400 364" font-family="system-ui"><rect width="400" height="364" fill="#0f1419"/><rect x="8" y="50" width="112" height="46" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="64" y="78" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Limpa</text><rect x="144" y="50" width="112" height="46" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="200" y="78" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">No hotel</text><rect x="280" y="50" width="112" height="46" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="336" y="78" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Na lavagem</text><path d="M120 73L135 73" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M144 73L133 67L133 79z" fill="#34d399"/><path d="M256 73L271 73" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M280 73L269 67L269 79z" fill="#34d399"/><path d="M336 50L336 22L64 22L64 41" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M64 50L58 39L70 39z" fill="#34d399"/><text x="200" y="40" font-size="15" text-anchor="middle" fill="#a9b7c6">volta</text><path d="M200 96L200 137" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M200 146L194 135L206 135z" fill="#facc15"/><text x="210" y="126" font-size="15" text-anchor="start" fill="#e6edf3">não voltou</text><rect x="144" y="146" width="112" height="46" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="200" y="174" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Sumida</text><path d="M200 192L200 237" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M200 246L194 235L206 235z" fill="#fb8b8b"/><text x="210" y="224" font-size="15" text-anchor="start" fill="#fb8b8b">24 h sem resposta</text><rect x="144" y="246" width="112" height="50" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="3"/><g transform="translate(150 256) scale(1.2)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 13a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v6a2 2 0 0 1 -2 2h-10a2 2 0 0 1 -2 -2v-6" /><path d="M11 16a1 1 0 1 0 2 0a1 1 0 0 0 -2 0" /><path d="M8 11v-4a4 4 0 1 1 8 0v4" /></g><text x="214" y="276" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Baixada</text><path d="M256 271L271 271" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M280 271L269 265L269 277z" fill="#fb8b8b"/><rect x="280" y="246" width="112" height="50" rx="9" fill="#1c2530" stroke="#a9b7c6" stroke-width="2"/><text x="336" y="267" font-size="15" text-anchor="middle" fill="#e6edf3">o hotel</text><text x="336" y="287" font-size="15" text-anchor="middle" fill="#e6edf3">paga</text><path d="M144 271L64 271L64 169L135 169" fill="none" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M144 169L133 163L133 175z" fill="#34d399"/><text x="74" y="214" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">achada</text><text x="74" y="234" font-size="15" text-anchor="start" fill="#34d399">30 dias</text><text x="14" y="328" font-size="15" text-anchor="start" fill="#a9b7c6">Vermelho: caminho sem volta, como veio.</text><text x="14" y="350" font-size="15" text-anchor="start" fill="#a9b7c6">Verde tracejado: a volta que a leitura pediu.</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="6s" begin="0s" repeatCount="indefinite" path="M120 73L280 73L336 73L336 22L64 22L64 50"/></circle><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="4s" begin="0s" repeatCount="indefinite" path="M200 96L200 238"/></circle></svg>
```

**Como se lê.** Escolha **uma** coisa: um lençol, um pedido, uma matrícula. Cada caixa é uma situação em que ela pode estar. Cada seta é o que a empurra. Passe o lençol 4.017 pela folha inteira.

**O erro dela.** Leu "Baixada" como "guardada". Na lavanderia, baixa é o contrário: a peça sai da conta, e alguém paga. A palavra tinha dois sentidos na mesma empresa, e nenhum estava escrito.

**O achado.** De "Baixada" não saía seta nenhuma. Se um lençol aparecesse no mês seguinte, atrás de uma máquina, o sistema não tinha como recebê-lo de volta. O hotel já teria pago por um lençol que existe. A volta verde, de trinta dias, foi acrescentada na reunião.

**Leve daqui:** ache a caixa de onde não se sai. Pergunte quem chega lá por engano.

## Quinta leitura: o calendário mostra que porta se fecha
```svg alt="Calendário de junho a setembro com três barras: etiquetas, tela do hotel em ensaio e planilha velha ligada. Cadeados marcam 12 de junho, dia da compra, e 31 de agosto, dia de desligar a planilha" legenda="Desenho 5, o calendário. As barras dizem quando se trabalha. Os cadeados, que não estavam lá, dizem quando se deixa de poder escolher."
<svg viewBox="0 0 400 346" font-family="system-ui"><rect width="400" height="346" fill="#0f1419"/><text x="124.0" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">jun</text><text x="193.0" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">jul</text><text x="264.29999999999995" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">ago</text><text x="335.6" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">set</text><path d="M118 32V262" fill="none" stroke="#334155" stroke-width="1.5"/><path d="M187 32V262" fill="none" stroke="#334155" stroke-width="1.5"/><path d="M258 32V262" fill="none" stroke="#334155" stroke-width="1.5"/><path d="M330 32V262" fill="none" stroke="#334155" stroke-width="1.5"/><text x="8" y="76" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Etiquetas</text><rect x="143" y="56" width="67" height="32" rx="6" fill="#1c2f45" stroke="#6aaeff" stroke-width="2"/><text x="176.65" y="78" font-size="15" text-anchor="middle" fill="#e6edf3">40 mil</text><text x="8" y="146" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Tela do hotel</text><rect x="182" y="126" width="108" height="32" rx="6" fill="#1c2f45" stroke="#facc15" stroke-width="2"/><text x="236.45" y="148" font-size="15" text-anchor="middle" fill="#e6edf3">ensaio</text><text x="8" y="216" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Planilha velha</text><rect x="118" y="196" width="209" height="32" rx="6" fill="#1c2f45" stroke="#a9b7c6" stroke-width="2"/><text x="222.64999999999998" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">ligada</text><path d="M136 32V262" fill="none" stroke="#ffffff" stroke-width="2.5"/><text x="138.4" y="282" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">hoje, 9 de junho</text><rect x="157" y="93" width="190" height="24" fill="#0f1419"/><rect x="137" y="233" width="174" height="24" fill="#0f1419"/><g transform="translate(131.3 92) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 13a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v6a2 2 0 0 1 -2 2h-10a2 2 0 0 1 -2 -2v-6" /><path d="M11 16a1 1 0 1 0 2 0a1 1 0 0 0 -2 0" /><path d="M8 11v-4a4 4 0 1 1 8 0v4" /></g><text x="161.3" y="110" font-size="15" text-anchor="start" fill="#fb8b8b">12 de junho: a compra</text><g transform="translate(315.29999999999995 232) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 13a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v6a2 2 0 0 1 -2 2h-10a2 2 0 0 1 -2 -2v-6" /><path d="M11 16a1 1 0 1 0 2 0a1 1 0 0 0 -2 0" /><path d="M8 11v-4a4 4 0 1 1 8 0v4" /></g><text x="309.29999999999995" y="250" font-size="15" text-anchor="end" fill="#fb8b8b">31 de agosto: desligar</text><text x="14" y="312" font-size="15" text-anchor="start" fill="#a9b7c6">Cadeado: dia em que uma escolha deixa de</text><text x="14" y="332" font-size="15" text-anchor="start" fill="#a9b7c6">poder voltar. O primeiro é em três dias.</text><circle class="move" r="6" fill="#facc15"><animateMotion dur="7s" repeatCount="indefinite" path="M136 262H327"/></circle></svg>
```

**Como se lê.** Cada barra é um trabalho, do começo ao fim. A linha branca é hoje. As barras dizem **quando se trabalha**. Quase nunca dizem quando se perde uma escolha.

**O erro dela.** Olhou para a ponta direita, como todo mundo, para saber quando acaba. Os cadeados estavam na esquerda e no meio. A compra de 40 mil etiquetas seria em 12 de junho, dali a três dias. A tela do hotel só começaria o ensaio no fim do mês. Iam comprar tudo antes de saber se funcionava.

O segundo cadeado parecia inocente: em 31 de agosto, desligar a planilha velha. Ela perguntou o que mais morava na planilha. Clodoaldo foi ver. Os preços combinados com nove hotéis estavam só lá.

**Leve daqui:** peça que marquem com um cadeado cada dia em que uma escolha deixa de poder voltar.

## Nove de junho: a reunião com as cinco folhas
Na terça-feira, 9 de junho, as cinco folhas foram para a mesa. Estavam Marivalda, Isaltina, Clodoaldo, Salustiano, que supervisiona o galpão 2, e, por telefone, Ernestina, governanta de um dos doze hotéis.

- Marivalda: "Vou contar de volta. Um lençol some no sábado. A tela pergunta. Ninguém responde. Na segunda, ele está pago. É isso?"
- Isaltina: "É isso. Escrito assim, é feio."
- Ernestina: "No sábado eu nem abro o telefone. Eu ia trocar de lavanderia."
- Clodoaldo: "Se a gente esperar a resposta, as pendências nunca fecham."
- Salustiano: "Metade do que some está no galpão. Aparece na faxina de quinta."
- Marivalda: "Então por que 24 horas?"

Silêncio. O número tinha vindo do sistema que serviu de modelo, e ninguém o escolhera.

**As opções.** (a) Manter as 24 horas, que fecham a conta e cobram errado no fim de semana. (b) Só dar baixa com um "sim" do hotel, o que é justo e deixa pendência aberta para sempre. (c) Dois dias úteis, com aviso no primeiro, e trinta dias para desfazer.

**A decisão.** (c), por Marivalda, naquela mesa. E duas outras: comprar 10 mil etiquetas em vez de 40 mil, e não desligar a planilha enquanto os nove preços não tivessem outro lugar.

**Quem ganhou.** Os hotéis pequenos, que folgam no sábado. Salustiano, que pela primeira vez foi perguntado.

**Quem perdeu.** Clodoaldo, com duas semanas a mais de trabalho e uma data que já tinha dado ao presidente. A equipe de cobrança, que passou a ter estornos.

**O que ninguém previu.** Em julho, havia 310 peças em "Sumida", à espera. Um hotel nunca respondia a nada, nem sim, nem não, e sozinho tinha 190 delas. Foi preciso uma regra para ele, combinada por telefone. A volta que protege quem se engana também serve a quem empurra. Marivalda não tinha perguntado: "quem ganha com o silêncio?".

**O que ficou por escrito.** Três linhas: "silêncio não é sim"; "baixa tem volta por 30 dias"; "nada com cadeado sem o meu nome". E, no alto de cada folha nova, uma frase: *este desenho é do dia tal e mostra o dia tal*.

# linhas
## "Pronto" tem quatro degraus
```svg alt="Escada de quatro degraus: no papel, em ensaio, no ar e em uso. Um ponto sobe parando em cada um" legenda="Quatro degraus que a palavra “pronto” esconde. Só do terceiro em diante se pode prometer algo a um cliente."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><rect x="8" y="190" width="236" height="52" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2" stroke-dasharray="7 5"/><text x="22" y="212" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">No papel</text><text x="22" y="232" font-size="15" text-anchor="start" fill="#e6edf3">alguém desenhou</text><rect x="56" y="130" width="236" height="52" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="70" y="152" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Em ensaio</text><text x="70" y="172" font-size="15" text-anchor="start" fill="#e6edf3">funciona para quem fez</text><rect x="104" y="70" width="236" height="52" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="118" y="92" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">No ar</text><text x="118" y="112" font-size="15" text-anchor="start" fill="#e6edf3">funciona de verdade</text><rect x="152" y="10" width="236" height="52" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="166" y="32" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Em uso</text><text x="166" y="52" font-size="15" text-anchor="start" fill="#e6edf3">alguém de fora depende</text><g class="move"><circle r="8" fill="#facc15"/><animateMotion dur="8s" repeatCount="indefinite" calcMode="linear" keyTimes="0;.22;.25;.47;.5;.72;.75;1" keyPoints="0;0;.333;.333;.666;.666;1;1" path="M258 216L306 156L354 96L376 36"/></g><text x="14" y="270" font-size="15" text-anchor="start" fill="#a9b7c6">Peça para ver. Cada degrau tem uma prova</text><text x="14" y="290" font-size="15" text-anchor="start" fill="#a9b7c6">diferente, e “pronto” serve para os quatro.</text></svg>
```

Cada degrau tem uma prova que qualquer pessoa consegue pedir.

| Degrau | O que se pede para ver | Quem confirma | O que você pode dizer lá fora |
|---|---|---|---|
| No papel | O desenho | Quem desenhou | "Estamos estudando" |
| Em ensaio | A coisa funcionando com dado inventado | Quem construiu | "Estamos testando", sem data |
| No ar | A coisa funcionando no lugar verdadeiro | Quem opera | "Já existe, e começa com alguns" |
| Em uso | O nome de alguém de fora que usou ontem | Quem usou | "Funciona. Pergunte à Ernestina" |

A coluna da direita é a que protege a sua palavra. A promessa de março saltou do primeiro degrau para o quarto em uma frase.

A quarta linha merece teimosia. Existe diferença entre publicado e usado, e muita coisa no ar não foi aberta por ninguém. É prática da autora separar **escrito, no ar e em efeito**, e conferir cada um por um caminho diferente. Quem escreveu olha o registro do trabalho. Quem dirige liga para alguém do hotel.

## Duas setas que parecem a mesma
```svg alt="Dois pares iguais de caixas. No de cima, seta cheia com um ponto que corre: o dado viaja. No de baixo, seta pontilhada com uma chave: quem vende a etiqueta pode abrir o registro" legenda="Duas setas que se confundem. Pergunte de qual tipo é: a primeira pede saber o que vai dentro; a segunda, quem deu a chave e até quando."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><rect x="8" y="40" width="120" height="60" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="68" y="66" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Registro</text><text x="68" y="86" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">central</text><rect x="272" y="40" width="120" height="60" rx="9" fill="#1c2530" stroke="#a9b7c6" stroke-width="2"/><text x="332" y="66" font-size="15" text-anchor="middle" fill="#e6edf3">Quem vende</text><text x="332" y="86" font-size="15" text-anchor="middle" fill="#e6edf3">a etiqueta</text><path d="M128 70L263 70" fill="none" stroke="#facc15" stroke-width="4"/><path d="M272 70L261 64L261 76z" fill="#facc15"/><text x="200" y="58" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">viaja</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="2.4s" begin="0s" repeatCount="indefinite" path="M128 70L262 70"/></circle><text x="200" y="128" font-size="15" text-anchor="middle" fill="#a9b7c6">um dado sai daqui e chega lá</text><rect x="8" y="170" width="120" height="60" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="68" y="196" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Registro</text><text x="68" y="216" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">central</text><rect x="272" y="170" width="120" height="60" rx="9" fill="#1c2530" stroke="#a9b7c6" stroke-width="2"/><text x="332" y="196" font-size="15" text-anchor="middle" fill="#e6edf3">Quem vende</text><text x="332" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">a etiqueta</text><path d="M272 200L137 200" fill="none" stroke="#c084fc" stroke-width="3" stroke-dasharray="3 6"/><path d="M128 200L139 206L139 194z" fill="#c084fc"/><text x="200" y="186" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">pode abrir</text><g transform="translate(188 208) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16.555 3.843l3.602 3.602a2.877 2.877 0 0 1 0 4.069l-2.643 2.643a2.877 2.877 0 0 1 -4.069 0l-.301 -.301l-6.558 6.558a2 2 0 0 1 -1.239 .578l-.175 .008h-1.172a1 1 0 0 1 -.993 -.883l-.007 -.117v-1.172a2 2 0 0 1 .467 -1.284l.119 -.13l.414 -.414h2v-2h2v-2l2.144 -2.144l-.301 -.301a2.877 2.877 0 0 1 0 -4.069l2.643 -2.643a2.877 2.877 0 0 1 4.069 0" /><path d="M15 9h.01" /></g><text x="200" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">nada anda: alguém tem a chave</text></svg>
```

No desenho original, uma seta saía de quem vende a etiqueta e entrava no registro central. Marivalda viu e gelou: "eles levam a lista dos nossos hotéis?".

Não levavam. A seta dizia que a empresa **podia abrir** uma parte do registro para consertar leitores. Nada viajava. A pergunta não foi boba. O desenho usava o mesmo traço para "o dado passa por aqui" e "alguém tem a chave desta gaveta".

Cada seta pede uma conversa diferente.

- **Viaja:** o que vai dentro? O hotel sabe? Dá para mandar menos?
- **Pode abrir:** quem tem a chave? Até quando? Quando foi usada pela última vez?

A segunda resposta foi "ninguém lembra de ter combinado prazo". A permissão ganhou uma data. **Preço da separação:** a figura fica mais carregada. **Quando não usar:** se a folha só quer mostrar quem conversa com quem, um traço resolve, desde que alguém diga isso.

## A conta da porta: 40 mil de uma vez ou 10 mil primeiro
Uma leitura boa termina em conta, porque "sem volta" tem preço. Os números são inventados.

Comprar 40 mil etiquetas de uma vez custa 3,20 cada: 128 mil. Comprar 10 mil primeiro custa 3,60 cada: 36 mil. Se der certo, as outras 30 mil saem por 3,20, mais 96 mil. O total fica em 132 mil. **Ir em duas vezes custa 4 mil a mais, se tudo der certo.**

E se a etiqueta soltar na lavagem? Na compra única, perdem-se 128 mil. Na compra em duas vezes, 36 mil. Chame de $p$ a chance de soltar.

- Compra única: perda esperada de $128\,p$.
- Em duas vezes: $36\,p + 4\,(1-p) = 4 + 32\,p$.

As duas empatam quando $128\,p = 4 + 32\,p$, ou $p = 4/96 \approx 4{,}2\%$.

```svg alt="Gráfico com duas retas. A perda de comprar 40 mil de uma vez cresce depressa; a de comprar 10 mil primeiro começa em 4 e cresce devagar. Elas se cruzam em 4,2%" legenda="A partir de 4,2% de chance de a etiqueta falhar, comprar em duas vezes perde menos. Números inventados, conta da aula."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><path d="M60 230H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M60 230V30" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="60" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="165.0" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">10%</text><text x="270.0" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">20%</text><text x="375.0" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">30%</text><text x="52" y="235.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="52" y="143.0" font-size="15" text-anchor="end" fill="#a9b7c6">20</text><text x="52" y="51.0" font-size="15" text-anchor="end" fill="#a9b7c6">40</text><path d="M60 230.0L375 53.4" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><path d="M60 211.6L375 167.4" fill="none" stroke="#34d399" stroke-width="3.5" stroke-dasharray="9 5"/><text x="236" y="76" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">40 mil de uma vez</text><text x="384" y="200" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">10 mil primeiro</text><circle cx="104" cy="205" r="6" fill="#facc15"/><text x="109.785" y="190" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">4,2%</text><text x="60" y="20" font-size="15" text-anchor="start" fill="#a9b7c6">perda esperada, em milhares</text><text x="222" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">chance de a etiqueta soltar na lavagem</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="5s" begin="0s" repeatCount="indefinite" path="M60 230.0L375 53.4"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="5s" begin="0s" repeatCount="indefinite" path="M60 211.6L375 167.4"/></circle></svg>
```

Marivalda não precisava saber se a chance era 10% ou 25%. Precisava saber se era maior que 4%. Perguntou a Salustiano: "de cada cem coisas coladas em lençol que você já viu, quantas soltaram?". Ele riu. "Mais fácil contar as que ficaram."

O raciocínio completo sobre comprar em etapas está em [aula:opcoes]. Aqui, a lição é menor: quando achar um cadeado, pergunte **quanto custa passar por ele em duas vezes**.

## Sem volta tem três formas, e só uma aparece no orçamento
| Forma | Exemplo na Nascente | Quem percebe primeiro |
|---|---|---|
| Dinheiro | 128 mil em etiquetas | Finanças |
| Dado que saiu | A lista de hotéis com um fornecedor | Quem cuida dos contratos |
| Palavra dada | "Em maio vocês vão ver no celular" | O cliente, em maio |

A terceira quase nunca está no desenho, porque é a diretoria quem a cria. Isaltina propôs um símbolo para ela, uma boca pequena ao lado da caixa: "alguém já prometeu isto lá fora". Na segunda semana, havia três bocas na folha. Uma era do presidente.

## Quando duas folhas discordam, uma delas está atrasada
Cada desenho fica mudo sobre as perguntas dos outros. Postos lado a lado, eles se conferem. Foi assim que apareceu o maior achado de junho, e ninguém precisou saber tecnologia.

| Compare | A pergunta | O que apareceu na Nascente |
|---|---|---|
| Mapa e peças | Tudo o que entra pela borda tem uma caixa que recebe? | O motorista "entrega", e nenhuma caixa anotava a entrega |
| Peças e calendário | Toda promessa tem uma barra? | "Cobrança por peça" era promessa, e não havia barra para ela |
| Conversa e vida de uma peça | Toda fala que muda algo aparece como seta de estado? | "Dê baixa" mudava o estado, e nada mudava de volta |
| Peças e o que se disse lá fora | Alguém já vendeu uma caixa tracejada? | A tela do hotel, duas vezes |

A segunda linha é a mais rápida de conferir. **Promessa sem barra é desejo.** Clodoaldo olhou a cobrança por peça, coçou a cabeça e disse: "essa eu achei que era do pessoal da Isaltina". Ela achava que era dele.

A regra tem uma exceção honesta. Folhas de datas diferentes discordam por bom motivo: uma mostra hoje, e a outra, dezembro. Por isso as duas datas no alto vêm antes de qualquer comparação.

## Vinte minutos com a folha, sem redesenhar nada
Os tempos são da aula, e o roteiro serve para qualquer um dos cinco.

1. **Minuto 0 a 2. Que pergunta ela responde?** Se ninguém souber dizer, a reunião acabou de ficar útil: vocês acharam o problema.
2. **Minuto 2 a 4. As duas datas.** Quando foi feita, que dia mostra.
3. **Minuto 4 a 9. Quem fez conta, e você ouve.** Sem interromper. Anote as palavras que não conhece em vez de parar em cada uma. Metade se explica sozinha.
4. **Minuto 9 a 13. Você conta de volta,** com o dedo na folha e uma coisa só na mão: uma toalha, um pedido, uma criança.
5. **Minuto 13 a 17. As marcas.** Existe, promessa, sem volta. Quem fez a folha segura o lápis, e não você.
6. **Minuto 17 a 20. "O que eu deveria ter perguntado e não perguntei?"** Espere a resposta. Cinco segundos de silêncio parecem uma eternidade e costumam pagar os outros dezenove minutos.

O quinto passo tem um motivo para ser assim. A marca feita por quem desenhou é uma informação. A mesma marca feita pela diretora é uma nota de prova.

## Devolver a folha sem diminuir quem a fez
Às vezes a folha não serve, e é preciso dizer. Marivalda errou a mão na primeira vez. Disse, na frente de quatro pessoas: "não entendi nada". Era verdade, e soou como sentença. A analista que tinha feito o desenho passou uma semana calada.

Na segunda vez, tentou outra forma: "a sua folha responde muito bem **o que** temos. A decisão que preciso tomar hoje é **quando**. Você consegue me trazer o calendário amanhã, mesmo a lápis?".

O que mudou: ela disse o que a folha faz bem, que pergunta falta, por que falta hoje e que o acabamento não importa. Quem recebe isso sabe o que fazer às duas da tarde.

O preço é um dia. Se a decisão não aguenta um dia, faça o calendário ali, em voz alta, com três datas na lousa.

## Cinco práticas para quem recebe a folha
São experiência da autora, e não pesquisa. Cada uma tem preço.

**1. As duas datas no alto.** "Desenho do dia 2 de março; mostra dezembro." *Porque* a folha circula sem quem a explicou. *Preço:* alguém precisa trocar a data, ou ela mente. *Quando não usar:* em rabisco de conversa que morre no mesmo dia.

**2. O que não muda, dito primeiro.** Peça uma linha: "para o hotel, continua igual que...". *Porque* quase toda resistência é uma pergunta sobre essa linha. *Preço:* pode mostrar que muita coisa continua igual, e o projeto parece menor. *Quando não usar:* se tudo muda mesmo, diga isso.

**3. A quem nada se pede.** A folha diz de quem precisa de algo e quem pode só olhar. *Porque* você lê de outro jeito quando sabe que vai decidir. *Preço:* alguém descobre que não foi incluído. *Quando não usar:* em grupo de três pessoas.

**4. Medido, projetado, meta.** Todo número do desenho leva um dos três selos. *Porque* "15 minutos" projetado vira fato na segunda reunião. *Preço:* a folha fica menos bonita. *Quando não usar:* nunca é demais, e em conversa se diz em voz alta.

**5. O que é caro mudar depois do primeiro dia de uso.** Discuta isso antes de tudo. *Porque* antes do primeiro cliente, trocar um nome ou uma regra custa uma tarde. *Preço:* atrasa a parte divertida. *Quando não usar:* não vale para resolver tudo cedo. Vale só para o que prende.

## Três cadeiras diante da mesma folha
| | Isaltina, principal | Clodoaldo, gerente | Marivalda, diretora |
|---|---|---|---|
| Vê | Que regra ninguém escolheu | Quem vai trabalhar no sábado | O que já foi prometido lá fora |
| Faz | Marca o estado de cada caixa e o cadeado de cada dia | Diz o que cabe até a data e quem falta ouvir | Decide o que passa por cadeado, e assina |
| Pergunta | "Quem escolheu 24 horas?" | "Quem faz isto quando a Rosa está de férias?" | "Posso ver funcionando?" |
| **Não** faz pela outra | Não escolhe o que o cliente vai pagar | Não esconde que a caixa é promessa para salvar a data | Não muda a caixa de lugar nem escolhe a ferramenta |

A última célula é a mais difícil. Na segunda aula, Marivalda pegou a caneta e puxou uma seta direto do hotel para o galpão. Era razoável. Isaltina ia redesenhar tudo em volta daquela seta, porque veio dela. Marivalda devolveu a caneta: "risquei uma pergunta. Por que o hotel não fala direto com o galpão?". Havia um motivo, e era bom.

# quebre
## Provado na Espanha, e novo no Reino Unido
Em 2015, o banco espanhol Sabadell comprou o britânico TSB. Parte do plano era levar o TSB para a plataforma do comprador, a Proteo, que já tinha recebido sete bancos adquiridos [@tsbfca2022, p. 22].

Leia essa frase como Marivalda leria em março. "A plataforma existe e já fez isto sete vezes."

O regulador britânico, que investigou o caso, descreve outra coisa. O que existia era a versão espanhola. Para o Reino Unido seria preciso uma versão nova, feita em grande parte a partir da antiga, com muita adaptação e muitos fornecedores, e ela **ainda não estava provada** [@tsbfca2022, p. 2, 22]. Um nome só cobria uma caixa cheia e uma tracejada.

Alguém avisou. Em uma das três sessões de estudo com o conselho, no fim de 2015, foi dito que as migrações anteriores tinham usado plataformas já em operação ou sem mudança grande, e que esta era diferente [@tsbfca2022, p. 23-24].

O calendário também falou. O plano foi montado de trás para a frente, a partir do prazo de dezembro de 2017, e a própria apresentação o chamava de aspiracional [@tsbfca2022, p. 24]. Na reunião de dezembro de 2015, o conselho não discutiu **como** seria avaliada a capacidade do grupo de construir e operar a plataforma [@tsbfca2022, p. 24].

Em abril de 2018, a mudança foi feita, e clientes ficaram sem acesso às próprias contas. O caso inteiro, com o que veio depois, aparece em [aula:gateonda]. Aqui, guarde a pergunta que a palavra "existente" pedia: **existe onde, para quem, e com quais mudanças para servir a nós?**

::: limite O que este caso não prova
É a leitura do regulador, escrita depois do fim, em um acordo com o banco. Quem lê já sabe como acabou. E o conselho recebeu a ressalva por escrito: não faltou o dado, faltou a conversa sobre ele. Uma marca na caixa não garante a conversa. Só a torna mais provável, e isso é aposta desta aula.
:::

## A construção civil deu nome à maturidade do desenho
Quem faz prédios sabe há muito tempo que há desenho e desenho. A lei brasileira de licitações separa três: o **anteprojeto**, com o que se precisa para começar a projetar; o **projeto básico**, preciso o bastante para dimensionar a obra e estimar o custo; e o **projeto executivo**, com o detalhe para construir por inteiro [@lei14133, art. 6º, XXIV a XXVI]. Quem assina sabe qual deles está assinando.

Em software, os três costumam chegar com o mesmo nome: "o desenho". Pergunte em qual dos três você está. Se a resposta demorar, você está no primeiro.

E há um quarto que a construção conhece bem: o prédio como ficou. Rangel Silva, na Universidade Federal de Goiás, refez no computador um edifício dos anos 1970 a partir dos projetos originais e comparou o modelo com as soluções do projeto, com o relato de quem o coordenou e com o prédio de pé. Encontrou interferências e divergências para discutir [@silva2019bim]. Lemos o resumo. Se um prédio parado, que se visita, se afasta do papel, um sistema que muda toda semana se afasta mais. Isso é inferência da aula.

## Quando a leitura vira poder
Marivalda aprendeu a ler e gostou. Na terceira semana, pedia três marcas em tudo, inclusive no rabisco do quadro branco. A equipe parou de rabiscar na frente dela.

Três sinais de que a leitura passou do ponto:

- **Chegam desenhos perfeitos e tarde.** Alguém está escondendo os rascunhos de você.
- **Ninguém marca "promessa".** Contar que não existe ficou caro. Olhe o que aconteceu com a última pessoa que marcou.
- **A sua pergunta virou tarefa.** Você disse "por que não direto?", e três pessoas passaram o dia nisso.

O conserto dela foi uma frase, dita a cada folha: "isto é para pensar ou para decidir?". No primeiro caso, sem marca nenhuma. No segundo, as três.

E há quem perca com a clareza. Quem vivia de "está quase" perdeu o abrigo. Quase sempre era gente sobrecarregada, que usava a palavra para ganhar uma semana. Marivalda trocou "por que não está pronto?" por "o que você precisava ter dito em março?". A resposta de Clodoaldo: "que eu estava com duas pessoas a menos".

## A máquina lê bem e muda o tempo do verbo
Marivalda passou a usar um assistente de IA para se preparar. Funciona, com um defeito que vale conhecer.

Ela lhe deu a folha das peças, sem nome de hotel nem preço, e pediu: "escreva em um parágrafo o que este sistema faz". Veio um texto ótimo: "o hotel acompanha cada peça pelo celular e recebe a cobrança por item". Tudo no presente. **As três caixas tracejadas tinham virado fato.** Era o erro de março, agora com boa gramática.

| A máquina faz bem | A pessoa faz |
|---|---|
| Contar a história de uma toalha pela folha | Conferir com Isaltina cada verbo no presente |
| Listar setas sem verbo e caixas sem estado | Perguntar o que falta, porque a máquina só vê o que está lá |
| Traduzir "fila", "réplica", "chave" em uma frase | Decidir se importa |
| Fazer dez perguntas sobre a folha | Escolher as três que cabem em vinte minutos |

**Como ela confere.** Pede o parágrafo e entrega a Isaltina com um lápis: "risque o que ainda não é verdade". Leva três minutos. Um teste de estragar o desenho de propósito, para ver se a máquina percebe, está em [aula:riscoarq].

**O que não faz.** Não põe na ferramenta uma folha que a empresa não autorizou, e não manda à equipe uma pergunta que não entendeu. "A máquina sugeriu perguntar" gasta a tarde de alguém e ensina que você não leu.

## Quando não ler
**A decisão é da equipe e se desfaz em um dia.** Deixe. Pedir para ver é também um jeito de tirar a decisão de alguém.

**Você já decidiu.** Ler para achar defeito em uma folha que vai recusar é teatro. Diga o não.

**O assunto é segurança, saúde ou obra com risco a pessoas.** Você lê para entender, e quem confere é a pessoa habilitada.

**Não há desenho.** Não peça um só para ter o que ler. Um parágrafo e uma lista podem servir melhor.

## Até onde lemos
Das dez obras desta aula, três foram lidas só no resumo: as de Boukhelifa, de Rozenblit e de Silva. Os estudos de desenho usaram arquitetura de casas, biologia, linhas em gráficos e estudantes de engenharia. **Não encontramos, nesta busca, um estudo com pessoas de diretoria lendo diagramas de sistemas**, com ou sem marca de promessa. As três marcas e as cinco leituras são prática da autora. A pesquisa apoia as peças, e não o conjunto.

# agora
## A ficha de leitura, preenchida
Uma por folha. Marivalda leva dez minutos em cada.

| Campo | Preenchida, caso fictício |
|---|---|
| Que tipo de desenho é, e que pergunta responde | Conversa. O que acontece quando some uma peça |
| De que dia é, e que dia mostra | 8 de junho; mostra setembro |
| Existe | Registro central, leitor, etiqueta |
| Em ensaio | Painel interno |
| Promessa | Tela do hotel, baixa automática |
| Já prometido lá fora, por quem | Tela do hotel, por mim, a doze hotéis |
| Cadeados, com o dia | Compra de etiquetas, 12 de junho |
| Quem não está na folha | Pousadas sem internet; a governanta no sábado |
| Contei de volta e travei em | "E se ninguém responder?" |
| O que decido hoje | Prazo de dois dias úteis; volta de 30 dias |
| O que não é meu | Como a tela avisa |

## A ficha em branco
| Campo | Escreva |
|---|---|
| Que tipo de desenho é, e que pergunta responde | |
| De que dia é, e que dia mostra | |
| Existe | |
| Em ensaio | |
| Promessa | |
| Já prometido lá fora, por quem | |
| Cadeados, com o dia | |
| Quem não está na folha | |
| Contei de volta e travei em | |
| O que decido hoje | |
| O que não é meu | |

Se "contei de volta e travei em" ficar vazio, você não contou de volta.

## O que dizer, palavra por palavra
| Situação | Diga | Evite |
|---|---|---|
| A folha acabou de aparecer | "Que pergunta ela responde?" | "Me explica tudo" |
| Você não conhece uma palavra | "O que acontece se isso parar?" | Fingir, e procurar depois |
| Alguém diz "está pronto" | "Pronto para quem? Posso ver?" | "Que ótimo!" |
| Alguém diz "dá para mudar depois" | "Até que dia, e por quanto?" | "Então tanto faz" |
| Você achou um erro | "Isto está assim de propósito?" | "Como ninguém viu isso?" |
| Acabou o tempo | "O que eu deveria ter perguntado?" | "Alguma dúvida?" |

## Exercícios
::: exercicio 1. Que desenho você pede?
Diga qual dos cinco desenhos responde a cada pergunta. (a) Se o hotel cancelar a conta, o que acontece com as peças dele? (b) Quem mais, fora da empresa, participa disto? (c) Quando acaba o contrato do sistema velho? (d) O que compramos, afinal? (e) Quem avisa o motorista, antes ou depois do hotel?
:::
::: solucao
(a) A vida de uma coisa, seguindo uma peça até "conta cancelada", que provavelmente não está lá. (b) O mapa. (c) O calendário, com um cadeado. (d) As peças. (e) A conversa.

**Correção, de 0 a 5.** Um ponto por acerto. Em (a), vale também "a conversa", se você disse que procuraria a fala do cancelamento. Não vale "as peças": elas mostram onde o dado mora, e não o que acontece com ele.
:::

::: exercicio 2. Marque a folha
Uma rede de cinemas lhe mostra seis caixas. A equipe diz: "Bilheteria, essa é a que está lá hoje. Escolha de lugar, já rodou na nossa sala. Pagamento por aproximação, o contrato sai na sexta. Programa de pontos, é para o ano que vem. Leitor da porta, está nas duas salas do shopping desde abril. Painel do gerente, está pronto, falta o pessoal começar a usar". Ponha cada caixa em um degrau da escada. O que você pode anunciar na segunda-feira? Onde pode haver um cadeado?
:::
::: solucao
Bilheteria: em uso. Leitor da porta: em uso, em duas salas, e a frase precisa dizer "em duas salas". Painel do gerente: no ar, sem ninguém usando. Escolha de lugar: em ensaio. Pagamento por aproximação e programa de pontos: no papel.

Pode anunciar o leitor, com as duas salas. O cadeado provável é o contrato de sexta: pergunte por quanto tempo prende e o que custa sair.

**Correção, de 0 a 5.** Separa "no ar" de "em uso" no painel (1). Limita o leitor às duas salas (1). Deixa a escolha de lugar em ensaio, apesar do "já rodou" (1). Acha o contrato de sexta (1). Escreve o anúncio sem prometer nada tracejado (1).
:::

::: exercicio 3. A conta do cadeado
Um clube quer trocar 6 mil carteirinhas. De uma vez, custam 5 cada. Em dois lotes, 1.000 a 7 e o resto a 5. Se o leitor da catraca não ler o modelo novo, o que foi comprado se perde. (i) Quanto custa a mais ir em dois lotes, se der certo? (ii) A partir de que chance de falha os dois lotes perdem menos?
:::
::: solucao
(i) De uma vez: 30 mil. Em dois lotes: $7 + 25 = 32$ mil. São 2 mil a mais.

(ii) De uma vez, perda esperada de $30\,p$. Em dois lotes, $7\,p + 2\,(1-p) = 2 + 5\,p$. Empate em $25\,p = 2$, ou $p = 8\%$.

**Correção, de 0 a 5.** Acerta os dois totais (1). Acha a diferença de 2 mil (1). Escreve a perda do primeiro lote como 7, e não 5 (1). Chega a 8% (1). Diz a quem perguntaria se a chance é maior que 8%, com nome de função (1).
:::

::: exercicio 4. Qualificação: a folha de sexta-feira
Você dirige uma rede fictícia de bibliotecas de brinquedos. Na sexta, às 16h, recebe um desenho de peças para "um ok rápido". Sete caixas, todas com o mesmo traço, sem data. Fatos que você sabe:

- A caixa "Cadastro das famílias" tem uma seta para "Empresa de mensagens".
- O gerente escreveu: "está tudo pronto, falta só o seu sim para virar na segunda".
- Uma coordenadora de unidade comentou ontem que ninguém a treinou.
- O presidente já falou do projeto em uma entrevista.
- O contrato do sistema atual vence em 40 dias.

Você tem uma hora e pode falar com duas pessoas. Escreva: com quem fala, o que pergunta, que marcas põe na folha e o que responde às 17h.
:::
::: solucao Uma resposta defensável, comentada
**Com quem.** Com quem desenhou e com a coordenadora. O gerente já disse o que pensa. A coordenadora é a única que vai estar lá na segunda.

**A quem desenhou.** "De que dia é esta folha? Quais destas sete eu posso ver funcionando agora? Nesta seta, o cadastro viaja ou alguém pode abri-lo?" Se viaja, há dado de criança indo para fora, e a resposta sobre o que vai dentro precisa vir antes de qualquer sim.

**À coordenadora.** "Na segunda, às 9h, chega a primeira família. O que você faz?" Se ela não souber, "pronto" parou no terceiro degrau.

**As marcas.** Data no alto. Estado em cada caixa. Cadeado no cadastro, porque dado que saiu não volta. Cadeado no contrato, com 40 dias, que é prazo de verdade e não é segunda-feira. Uma boca ao lado do projeto: o presidente já prometeu.

**Às 17h.** "Segunda não. A direção está certa. Preciso de duas respostas: o que vai para a empresa de mensagens, e uma unidade que tenha ensaiado. Faltam 40 dias para o contrato. Digam se cabem em 15. Eu falo com o presidente hoje sobre a entrevista."

**Também se sustenta** um sim para uma unidade só, se a coordenadora dela disser que está pronta e a seta não levar dado de criança. **Não se sustenta** o "ok, com ressalvas" às 16h10.

**Critérios de correção (0 a 5).** Ouve quem vai usar (1). Distingue os dois tipos de seta e trata o dado das crianças antes da data (1). Põe estado e data na folha (1). Usa os 40 dias como prazo verdadeiro, em vez da segunda-feira (1). Responde com o que falta e assume a conversa com o presidente (1).
:::

## A semana seguinte, em minutos
São 150 minutos. Os tempos são sugestão da aula.

| Dia | O quê | Minutos |
|---|---|---|
| Segunda | Escolher um desenho que você já aprovou e pôr as duas datas nele | 10 |
| Terça | Sentar com quem desenhou: "me mostra", caixa por caixa | 40 |
| Quarta | Contar de volta a história de uma coisa só, com o dedo na folha | 20 |
| Quinta | Ligar para uma pessoa que devia estar no mapa e não está | 20 |
| Quinta | Pedir os cadeados no calendário, cada um com o dia | 20 |
| Sexta | Fazer a lista do que você já prometeu lá fora, e o degrau de cada promessa | 30 |
| Sexta | Corrigir uma dessas promessas por telefone, antes que cobrem | 10 |

Se só houver tempo para uma linha, faça a penúltima. Ela não depende de ninguém, e é a que mais assusta.

## Uma pesquisa que cabe em um semestre
**Pergunta.** A marca de estado muda o que uma pessoa sem formação técnica promete depois de ver um desenho?

**Método.** Sessenta pessoas em cargo de gestão, fora da tecnologia. Sorteio em três grupos: folha sem marca; folha com tracejado e sem legenda; folha com a palavra "previsto" e a data. Todas leem por cinco minutos e escrevem um e-mail a um cliente.

**Medida.** Duas pessoas, sem saber o grupo, contam no e-mail quantas promessas sobre coisa inexistente aparecem.

**Ameaças.** Quem sabe que está em um estudo sobre desenhos presta mais atenção. Um e-mail de mentira custa pouco. O segundo grupo pode empatar com o primeiro, e esse seria o achado mais útil: tracejar sem dizer o que significa não adiantaria.

# lembrar
## Um degrau acima: quem fez a caixa parecer pronta
Quem preside o conselho da Nascente ouviu a história dos doze hotéis e não perguntou sobre desenhos. Perguntou: "em março, o que aconteceria com Isaltina se ela dissesse, na sua frente, que três daquelas caixas não existiam?".

Marivalda pensou. Em fevereiro, alguém tinha apresentado um plano com as palavras "ainda não sabemos". O presidente comentara, na frente de todos, que esperava mais. A equipe aprendeu. A folha de março não tinha marca porque **a sala tinha ensinado que marca custa caro**.

Uma diretora que lê bem acha a promessa escondida. Uma diretoria que recebe bem a palavra "promessa" não precisa procurá-la. A pergunta para levar à próxima reunião é sobre você, e não sobre a folha: quando foi a última vez que alguém lhe disse "isto ainda não existe", e o que você fez com o rosto?

## O que está firme e o que é aposta
**Medido, em outros assuntos.** O acabamento muda o que as pessoas fazem com um desenho. Setas sem legenda confundem quem está aprendendo. Achar que entendeu e ter entendido andam separados.

**Documentado em um caso.** Um nome só cobriu uma plataforma provada e outra por provar, e a diferença foi dita e não foi discutida.

**Aposta desta aula.** Que três marcas ajudam mais do que um curso de tecnologia. Que "contar de volta" acha mais erro do que "alguma dúvida?". Que cinco tipos cobrem quase tudo.

## Perguntas em aberto
- **Marcar a promessa faz a equipe prometer menos, ou só avisar mais?** Comparar equipes antes e depois, contando o que foi entregue de cada caixa tracejada.
- **Quem dirige muda de decisão quando lê a folha, ou só fica mais tranquilo?** Um estudo teria de registrar a decisão antes e depois da leitura.
- **Desenho gerado por máquina, sempre com acabamento, piora a leitura?** Os estudos de esboço são de antes dessas ferramentas.

## Para a segunda-feira
1. Pegue o desenho mais bonito que você aprovou neste ano. Quantas caixas você viu funcionando?
2. Escreva o que você prometeu a alguém de fora com base nele.
3. Pergunte à pessoa que o desenhou: "o que você queria ter me dito naquele dia?".

O passo seguinte, decidir o que exatamente você aprova quando diz sim, está em [aula:aprovardinheiro].
