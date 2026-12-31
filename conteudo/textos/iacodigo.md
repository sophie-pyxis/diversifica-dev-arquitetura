# ideia
## Nilce entrega na quarta, e a pergunta chega na sexta
Nilce é júnior há cinco semanas na Oficina Comum, uma biblioteca de ferramentas fictícia. Em vez de livros, as pessoas pegam furadeira, escada e lixadeira. São seis unidades, e o prazo é de 15 dias. Quem atrasa fica sem poder pegar nada pelo dobro dos dias de atraso.

Na quarta-feira de manhã, ela recebe a primeira tarefa só sua: fazer o sistema contar os dias de atraso. Abre o assistente de IA do time e escreve:

"Faça uma função em Python que calcule os dias de atraso de um empréstimo, com testes."

Em menos de um minuto chegam quatro linhas de código e três testes. Ela roda. Tudo verde. Às 11h, a mudança está aberta para revisão. Ramiro, que revisa, lê depressa entre duas reuniões, vê os testes e aprova.

Na sexta, ele passa pela mesa dela e pergunta sem maldade nenhuma: "por que você usou `max` aqui?". Nilce olha para a linha. Lembra de ter lido. Não sabe responder.

"Foi a IA que colocou", ela diz, e na mesma hora ouve como isso soa.

Guarde essa sexta. O defeito que ela deixou passar só vai aparecer dez dias depois, e não está na linha do `max`.

## A máquina escreve o provável, e não viu o seu balcão
Um **assistente de IA**, aqui, é um programa que escreve texto e código a partir do que você pede. Ele aprendeu com uma quantidade enorme de exemplos e produz, pedaço a pedaço, uma continuação provável para o seu texto. Muitas vezes, o provável está certo. "Dias de atraso" aparece em milhares de programas, e quase todos fazem a mesma conta: a data da devolução menos a data prevista.

O que ele não tem é o papel colado no balcão da Oficina Comum: "Domingo fechado. Prazo que cai no domingo vence na segunda". Nilce leu esse papel no primeiro dia. Não lembrou dele na quarta-feira, e por isso ele não entrou no pedido.

```svg alt="O pedido entra no assistente, que gera código e teste. A regra do domingo, no papel do balcão, não chega a ele. Código e teste contam o domingo, e o resultado é verde" legenda="Siga de cima para baixo. O código e o teste saem da mesma cabeça, que nunca viu o papel. Por isso concordam, e o verde não prova nada."
<svg viewBox="0 0 400 404" font-family="system-ui"><rect width="400" height="404" fill="#0f1419"/><rect x="8" y="12" width="170" height="64" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(16 32) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="48" y="38" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">O pedido</text><text x="48" y="60" font-size="15" text-anchor="start" fill="#b9c5d2">“dias de atraso”</text><rect x="200" y="12" width="192" height="64" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(208 32) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="240" y="38" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">O papel do balcão</text><text x="240" y="60" font-size="15" text-anchor="start" fill="#b9c5d2">domingo não conta</text><path d="M93 76L93 115" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M93 124L87 113L99 113z" fill="#facc15"/><text x="104" y="106" font-size="15" text-anchor="start" fill="#b9c5d2">entra</text><path d="M307 76L307 150L204 150" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M196 142l16 16M212 142l-16 16" stroke="#fb8b8b" stroke-width="4"/><text x="300" y="176" font-size="15" text-anchor="end" fill="#fb8b8b">ninguém contou</text><rect x="8" y="124" width="170" height="56" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(16 140) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2l0 -4" /><path d="M12 2v2" /><path d="M9 12v9" /><path d="M15 12v9" /><path d="M5 16l4 -2" /><path d="M15 14l4 2" /><path d="M9 18h6" /><path d="M10 8v.01" /><path d="M14 8v.01" /></g><text x="48" y="158" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">Assistente</text><path d="M93 180V206M57 206H300" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M58 205L58 223" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M58 232L52 221L64 221z" fill="#c084fc"/><path d="M299 205L299 223" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M299 232L293 221L305 221z" fill="#c084fc"/><rect x="8" y="232" width="170" height="62" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(16 250) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 8l-4 4l4 4" /><path d="M17 8l4 4l-4 4" /><path d="M14 4l-4 16" /></g><text x="48" y="258" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Código</text><text x="48" y="280" font-size="15" text-anchor="start" fill="#b9c5d2">conta o domingo</text><rect x="222" y="232" width="170" height="62" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(230 250) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="262" y="258" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Teste</text><text x="262" y="280" font-size="15" text-anchor="start" fill="#b9c5d2">conta também</text><path d="M83 294L83 327" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M83 336L77 325L89 325z" fill="#34d399"/><path d="M307 294L307 327" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M307 336L301 325L313 325z" fill="#34d399"/><rect x="8" y="336" width="384" height="56" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(18 352) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="52" y="360" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Tudo verde</text><text x="52" y="382" font-size="15" text-anchor="start" fill="#b9c5d2">o engano concorda consigo</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0s" repeatCount="indefinite" path="M93 76L93 116"/></circle><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="2.6s" begin="-0.6s" repeatCount="indefinite" path="M93 180L93 206L58 206L58 224"/></circle><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="2.6s" begin="-0.6s" repeatCount="indefinite" path="M93 180L93 206L299 206L299 224"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.4s" begin="-1.4s" repeatCount="indefinite" path="M83 294L83 328"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.4s" begin="-1.4s" repeatCount="indefinite" path="M307 294L307 328"/></circle></svg>
```

::: definicao Contexto
**Contexto** é tudo o que o assistente recebe antes de responder: o seu pedido, os arquivos que ele pôde abrir e o que já foi dito na conversa. O que está na sua cabeça, no papel do balcão ou na memória de quem atende não é contexto até alguém escrever.
:::

A primeira passada desta aula mostrou o pedido em quatro partes: objetivo, contexto, limites e como conferir. Agora vem a parte que fica debaixo dele. Para escrever um bom pedido, você precisa saber algo sobre o problema. E a ferramenta deixa você pedir sem saber.

## Quem está começando faz duas coisas ao mesmo tempo
Toda tarefa sua, neste momento da vida, produz duas entregas. Uma é o código, e o time vê. A outra é você sabendo fazer a próxima, e ninguém vê.

Para uma pessoa com dez anos de ofício, a segunda entrega costuma ser pequena: ela já calculou diferença de datas muitas vezes. Para Nilce, era quase a tarefa inteira. O assistente fez a primeira entrega tão bem que escondeu a falta da segunda.

Esta aula inteira cabe em uma pergunta, que vale fazer antes de cada pedido: **isto que eu vou entregar à máquina é algo que eu já sei conferir, ou é algo que eu preciso aprender?** As duas respostas são boas. O que muda é o jeito de usar.

Em uma frase: a máquina pode escrever o código por você, e não pode entender por você.

# imagine
## A arquiteta que assina já sabe medir
A imagem da estagiária veloz acerta no principal: quem assina responde. Ela esconde uma coisa. A arquiteta da história sabe usar a régua. Aprendeu errando plantas durante anos, e é por isso que vê a porta que não abre.

Você pode estar na outra situação: precisa assinar e ainda está aprendendo a medir. Se a estagiária faz todos os desenhos, você nunca pega na régua. Daqui a dois anos, a assinatura é sua e a mão continua a mesma.

Daí a regra que guia o resto da aula, e que é prática da autora: use a máquina para ganhar tempo **depois** de saber conferir, e use a máquina para fazer perguntas **enquanto** está aprendendo.

# preveja
## A sensação de rapidez engana até quem tem anos de estrada
Antes de ler, escolha: quem usa um assistente percebe direito quanto tempo ganhou?

Becker e colegas sortearam 246 tarefas entre 16 pessoas muito experientes, em projetos que elas conheciam havia anos. Em uma parte das tarefas o assistente era permitido, na outra não. Antes, elas previram terminar 24% mais rápido com ele. Depois de tudo, continuavam achando que tinham sido 20% mais rápidas. O relógio mostrou 19% a mais de tempo [@becker2025, p. 1].

```svg alt="Três barras em volta do zero: previsão de 24 por cento mais rápido, sensação de 20 por cento mais rápido e medida de 19 por cento mais lento" legenda="A linha do meio é o tempo sem assistente. As duas primeiras barras são opinião; a terceira é o relógio. Becker e colegas, 16 pessoas muito experientes."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="12" y="26" font-size="15" text-anchor="start" fill="#b9c5d2">tempo da tarefa com assistente</text><path d="M200 44V236" stroke="#b9c5d2" stroke-width="2"/><text x="190" y="56" font-size="15" text-anchor="end" fill="#34d399">mais rápido</text><text x="210" y="56" font-size="15" text-anchor="start" fill="#fb8b8b">mais lento</text><rect x="90" y="72" width="110" height="38" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="144.8" y="97" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">−24%</text><text x="212" y="97" font-size="15" text-anchor="start" fill="#e6edf3">previsto antes</text><rect x="108" y="128" width="92" height="38" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="154.0" y="153" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">−20%</text><text x="212" y="153" font-size="15" text-anchor="start" fill="#e6edf3">sentido depois</text><rect x="200" y="184" width="87" height="38" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="243.7" y="209" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">+19%</text><text x="188" y="209" font-size="15" text-anchor="end" fill="#e6edf3">medido no relógio</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.6s" begin="-0s" repeatCount="indefinite" path="M200 105L92 105"/></circle><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.6s" begin="-0.8s" repeatCount="indefinite" path="M200 161L110 161"/></circle><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.6s" begin="-1.6s" repeatCount="indefinite" path="M200 217L284 217"/></circle></svg>
```

Não conclua que assistente atrasa todo mundo. Eram especialistas, em projetos maduros, com ferramentas do começo de 2025. Leve o outro achado, que é o que serve aqui: **a sensação de ter ido rápido não mede quanto tempo passou.** Se quiser saber, olhe a hora em que começou.

## A sensação de ter aprendido engana do mesmo jeito
No ensino médio, uma pesquisa com quase mil estudantes na Turquia comparou três jeitos de fazer exercícios de matemática: sozinhos, com um assistente comum e com um assistente que dava dicas em vez da resposta. O assistente comum melhorou muito as notas do treino. Quando ele foi retirado e veio a prova, essa turma tirou notas 17% menores que a de quem nunca teve ajuda [@bastani2025]. E ela não percebeu: não achou que tinha ido pior, nem que tinha aprendido menos [@bastani2025].

Com iniciantes em programação aconteceu algo parecido. Prather e colegas acompanharam 21 sessões, uma pessoa por vez, registrando até para onde os olhos iam. Quem já tinha um plano usou as sugestões para escrever mais depressa o que pretendia e ignorou as ruins. Quem estava perdido ficou mais perdido, terminou mesmo assim e saiu achando que tinha ido melhor do que foi [@prather2024, resumo].

Os sinais de que você ainda não entendeu têm uma aula própria, [aula:naoentendi]. Com assistente, um deles vale ouro: tente explicar uma linha sem olhar para ela.

# rodar
## O verde que mentiu, rodando na sua frente
Esta é a função que Nilce recebeu, com o teste que veio junto. `date` representa um dia. Subtrair dois dias dá uma duração, e `.days` diz quantos dias ela tem. O `max` com zero evita atraso negativo para quem devolve antes.

```python rodar
from datetime import date


def dias_atraso(previsto, devolvido):
    return max(0, (devolvido - previsto).days)


def teste_da_maquina():
    domingo = date(2026, 3, 22)
    segunda = date(2026, 3, 23)
    assert dias_atraso(domingo, segunda) == 1


teste_da_maquina()
print("verde")
print(date(2026, 3, 22).strftime("%w"), "é domingo")
```

O `%w` mostra o dia da semana em número, e domingo é zero. O teste não está quebrado. Ele confere com todo o cuidado uma conta que a casa não faz.

Repare em como isso aconteceu. O código saiu de um engano: "domingo é um dia como os outros". O teste saiu da mesma resposta, com o mesmo engano dentro. Duas testemunhas que combinaram a história antes não valem por duas.

## Segunda-feira, Abílio e a prateleira
No sábado, 7 de março, Abílio pegou uma furadeira. Quinze dias depois era domingo, 22. Na segunda, assim que a unidade abriu, ele estava na porta para devolver. O sistema marcou um dia de atraso e bloqueou o nome dele por dois dias.

```svg alt="Quatro cartões: retirada no sábado 7, prazo de 15 dias, vencimento no domingo 22 com a loja fechada, devolução na segunda 23. A sugestão conta um dia de atraso; a regra da casa conta zero" legenda="Leia os cartões da esquerda para a direita e depois compare as duas contas. A porta estava fechada no dia do vencimento."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><text x="20" y="30" font-size="15" text-anchor="start" fill="#b9c5d2">março de 2026</text><rect x="20" y="44" width="84" height="104" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="62" y="68" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">sáb</text><text x="62" y="96" font-size="22" text-anchor="middle" fill="#e6edf3" font-weight="700">7</text><g transform="translate(50 108) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><text x="62" y="168" font-size="15" text-anchor="middle" fill="#b9c5d2">retirou</text><rect x="112" y="44" width="84" height="104" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="154" y="68" font-size="15" text-anchor="middle" fill="#b9c5d2" font-weight="700">+ 15</text><text x="154" y="96" font-size="22" text-anchor="middle" fill="#e6edf3" font-weight="700">dias</text><g transform="translate(142 108) scale(1)" fill="none" stroke="#b9c5d2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="154" y="168" font-size="15" text-anchor="middle" fill="#b9c5d2">prazo</text><rect x="204" y="44" width="84" height="104" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="246" y="68" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">dom</text><text x="246" y="96" font-size="22" text-anchor="middle" fill="#e6edf3" font-weight="700">22</text><g transform="translate(234 108) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 13a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v6a2 2 0 0 1 -2 2h-10a2 2 0 0 1 -2 -2v-6" /><path d="M11 16a1 1 0 1 0 2 0a1 1 0 0 0 -2 0" /><path d="M8 11v-4a4 4 0 1 1 8 0v4" /></g><text x="246" y="168" font-size="15" text-anchor="middle" fill="#b9c5d2">fechado</text><rect x="296" y="44" width="84" height="104" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="338" y="68" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">seg</text><text x="338" y="96" font-size="22" text-anchor="middle" fill="#e6edf3" font-weight="700">23</text><g transform="translate(326 108) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="338" y="168" font-size="15" text-anchor="middle" fill="#b9c5d2">devolveu</text><rect x="8" y="190" width="384" height="54" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(18 204) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2l0 -4" /><path d="M12 2v2" /><path d="M9 12v9" /><path d="M15 12v9" /><path d="M5 16l4 -2" /><path d="M15 14l4 2" /><path d="M9 18h6" /><path d="M10 8v.01" /><path d="M14 8v.01" /></g><text x="52" y="212" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Sugestão: 1 dia de atraso</text><text x="52" y="233" font-size="15" text-anchor="start" fill="#b9c5d2">dois dias sem poder pegar nada</text><rect x="8" y="256" width="384" height="54" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(18 270) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="52" y="278" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Regra da casa: 0 dia de atraso</text><text x="52" y="299" font-size="15" text-anchor="start" fill="#b9c5d2">prazo no domingo vence na segunda</text><rect class="move" x="20" y="44" width="84" height="104" rx="9" fill="none" stroke="#6aaeff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.125;0.25;1" values="0;1;0;0"/></rect><rect class="move" x="112" y="44" width="84" height="104" rx="9" fill="none" stroke="#b9c5d2" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.375;0.5;1" values="0;0;1;0;0"/></rect><rect class="move" x="204" y="44" width="84" height="104" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.5;0.625;0.75;1" values="0;0;1;0;0"/></rect><rect class="move" x="296" y="44" width="84" height="104" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.75;0.875;1" values="0;0;1;0"/></rect></svg>
```

Abílio é marceneiro. Ia trocar a furadeira por uma lixadeira e instalar uma prateleira na terça, na casa de uma cliente. Dirce, que atende, conhecia a regra do domingo de cor. Disse a ele que estava errado, e a tela não a deixou liberar. Ele perdeu o serviço de terça.

Onze pessoas foram bloqueadas do mesmo jeito em duas semanas. Dez não reclamaram. Dirce ligou para o time de sistemas, e a ligação caiu na mesa de Nilce.

Nada disso exige imaginar gente descuidada. Ramiro viu testes verdes e tinha oito minutos. Nilce rodou tudo o que recebeu. O assistente respondeu ao que foi pedido. A regra existia, estava escrita e ficava a três metros da tela de Dirce. Só não estava em nenhum dos lugares por onde a mudança passou.

## O que os experimentos mediram sobre aprender com a máquina
A história é inventada. A pergunta que ela levanta tem sido estudada: quem aprende algo novo com um assistente aprende menos? Quatro estudos, com o tamanho de cada um.

| Estudo | Quem | O que se viu |
|---|---|---|
| Shen e Tamkin | 52 pessoas que já programavam, com uma biblioteca nova | com assistente, 4,15 pontos a menos em uma prova de 27; tempo parecido |
| Bastani e colegas | quase mil estudantes, matemática | ajuda livre: treino melhor, prova 17% pior; ajuda com dicas: quase sem perda |
| Coutinho e colegas | 18 estudantes de introdução à programação, no Brasil | com a ferramenta, desempenho melhor; sem ela, queda |
| Maier e colegas | resumo de dez estudos sobre aprender a programar | ganho grande se a prova permite assistente, nenhum ganho claro se não permite |

Os números vêm de [@shen2026, p. 9; @bastani2025; @coutinho2026, resumo; @maier2026, p. 15 a 17].

Leia a última linha outra vez, porque ela organiza as outras. Quando a prova permite assistente, quem estudou com ele vai muito melhor. Quando não permite, a diferença some. Para Maier e colegas, isso pode ser desempenho que mora na ferramenta, e não aprendizado que ficou na pessoa [@maier2026, p. 17].

Agora, os limites, que são sérios:

- O primeiro estudo ainda não passou por revisão de outros cientistas. Ele durou cerca de uma hora, e aprender um ofício leva anos. Os próprios autores avisam isso [@shen2026, p. 19]. Um dos autores trabalha em uma empresa que vende assistentes, e a outra fez a pesquisa com bolsa dela. O resultado vai contra o interesse da empresa, o que não dispensa que outro grupo repita.
- O segundo é sobre matemática na escola. Programar no trabalho pode ser diferente.
- O terceiro tem 18 pessoas, e dele lemos só o resumo.
- No quarto, os estudos somados discordam muito entre si.

Nenhum deles diz "não use". O que se repete é outra coisa: **o jeito de usar pesa mais do que usar ou não usar.**

## Seis jeitos de usar, e o que ficou em cada cabeça
Shen e Tamkin assistiram às gravações de tela e separaram as pessoas com assistente em seis grupos [@shen2026, p. 13 e 14].

```svg alt="Barras de acerto em seis grupos: 86, 68 e 65 por cento para quem perguntou; 39, 35 e 24 por cento para quem entregou o raciocínio" legenda="A barra é a nota na prova feita sem assistente; à direita, os minutos da tarefa. Números de Shen e Tamkin. Os grupos foram montados depois, vendo os vídeos: servem de pista, e não de prova."
<svg viewBox="0 0 400 408" font-family="system-ui"><rect width="400" height="408" fill="#0f1419"/><text x="12" y="26" font-size="15" text-anchor="start" fill="#b9c5d2">acertos na prova, sem ajuda</text><text x="12" y="58" font-size="15" text-anchor="start" fill="#e6edf3">Pediu pronto e depois perguntou (2 pessoas)</text><rect x="12" y="66" width="250" height="20" rx="4" fill="#1c2530"/><rect x="12" y="66" width="215" height="20" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="272" y="82" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">86%</text><text x="388" y="82" font-size="15" text-anchor="end" fill="#b9c5d2">24 min</text><rect class="move" x="12" y="66" width="8" height="20" fill="#34d399" opacity=".8"><animate attributeName="x" values="12;219;219" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/></rect><text x="12" y="112" font-size="15" text-anchor="start" fill="#e6edf3">Pediu código com explicação (3)</text><rect x="12" y="120" width="250" height="20" rx="4" fill="#1c2530"/><rect x="12" y="120" width="170" height="20" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="272" y="136" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">68%</text><text x="388" y="136" font-size="15" text-anchor="end" fill="#b9c5d2">24 min</text><rect class="move" x="12" y="120" width="8" height="20" fill="#34d399" opacity=".8"><animate attributeName="x" values="12;174;174" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/></rect><text x="12" y="166" font-size="15" text-anchor="start" fill="#e6edf3">Perguntou só ideias, escreveu sozinha (7)</text><rect x="12" y="174" width="250" height="20" rx="4" fill="#1c2530"/><rect x="12" y="174" width="162" height="20" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="272" y="190" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">65%</text><text x="388" y="190" font-size="15" text-anchor="end" fill="#b9c5d2">22 min</text><rect class="move" x="12" y="174" width="8" height="20" fill="#34d399" opacity=".8"><animate attributeName="x" values="12;166;166" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/></rect><path d="M12 209H388" stroke="#64748b" stroke-width="2" stroke-dasharray="6 6"/><text x="12" y="232" font-size="15" text-anchor="start" fill="#e6edf3">Entregou tudo à máquina (4)</text><rect x="12" y="240" width="250" height="20" rx="4" fill="#1c2530"/><rect x="12" y="240" width="98" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="272" y="256" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">39%</text><text x="388" y="256" font-size="15" text-anchor="end" fill="#b9c5d2">19,5 min</text><rect class="move" x="12" y="240" width="8" height="20" fill="#fb8b8b" opacity=".8"><animate attributeName="x" values="12;102;102" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/></rect><text x="12" y="286" font-size="15" text-anchor="start" fill="#e6edf3">Começou perguntando, terminou entregando (4)</text><rect x="12" y="294" width="250" height="20" rx="4" fill="#1c2530"/><rect x="12" y="294" width="88" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="272" y="310" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">35%</text><text x="388" y="310" font-size="15" text-anchor="end" fill="#b9c5d2">22 min</text><rect class="move" x="12" y="294" width="8" height="20" fill="#fb8b8b" opacity=".8"><animate attributeName="x" values="12;92;92" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/></rect><text x="12" y="340" font-size="15" text-anchor="start" fill="#e6edf3">Pediu conserto atrás de conserto (4)</text><rect x="12" y="348" width="250" height="20" rx="4" fill="#1c2530"/><rect x="12" y="348" width="60" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="272" y="364" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">24%</text><text x="388" y="364" font-size="15" text-anchor="end" fill="#b9c5d2">31 min</text><rect class="move" x="12" y="348" width="8" height="20" fill="#fb8b8b" opacity=".8"><animate attributeName="x" values="12;64;64" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/></rect><text x="12" y="394" font-size="15" text-anchor="start" fill="#b9c5d2">são 24 pessoas em grupos muito pequenos</text></svg>
```

Três coisas chamam atenção.

**Pedir código não foi o problema.** O grupo com a melhor nota pediu código pronto. Depois fez perguntas até entender. Por fora, ele é quase igual ao grupo que entregou tudo e parou ali. A diferença são as perguntas do fim.

**Pedir conserto atrás de conserto foi o pior dos dois mundos.** Foi o grupo mais lento e o de menor nota. Colar o erro, receber um remendo, colar o erro seguinte: parece trabalho, cansa como trabalho e não ensina.

**Copiar à mão não ajudou.** Quem digitou o código da máquina letra por letra não acertou mais do que quem colou [@shen2026, p. 15]. Aprende-se com o esforço de pensar, e não com o esforço dos dedos.

Há ainda um quarto achado, meio escondido. Quem trabalhou sem assistente encontrou mais erros no caminho: três, contra um, na pessoa do meio de cada grupo. E foi melhor justamente nas perguntas sobre achar defeitos [@shen2026, p. 11 e 17]. O erro que incomoda na tela é parte da aula. Ler esse erro é assunto de [aula:lererro].

Os grupos têm de duas a sete pessoas e foram montados depois, vendo os vídeos. Pode ser que quem pergunta mais já soubesse mais. Use a figura como sugestão de hábito, e não como lei.

# linhas
## A mesma tarefa, refeita em uma manhã
Nilce pediu para consertar ela mesma. Ramiro sentou ao lado na primeira meia hora e depois foi embora, de propósito. A manhã ficou assim. É o roteiro que a autora usa com quem está começando, com horas inventadas.

| Hora | Nilce | O assistente |
|---|---|---|
| 9h | escreve, sem ajuda, o que entendeu da tarefa e como vai provar | fechado |
| 9h20 | pede que ele explique o arquivo e faça três perguntas a ela | explica e pergunta |
| 9h45 | leva a Dirce a pergunta que não sabe responder | fechado |
| 10h | escreve quatro casos com o resultado certo ao lado | fechado |
| 10h20 | roda os casos na função antiga e vê um vermelho | fechado |
| 10h30 | pede a menor mudança que resolve o caso vermelho | escreve duas linhas |
| 10h45 | lê a diferença inteira e marca o que não sabe explicar | explica; ela confere na documentação |
| 11h15 | desfaz a mudança em uma cópia e vê o vermelho voltar | fechado |
| 11h30 | abre a revisão: o que mudou, a prova, o que a máquina escreveu | rascunha; ela reescreve |

Conte quantas vezes aparece "fechado": cinco, em nove linhas. Nessas cinco está a parte que era dela.

## Peça perguntas antes de pedir código
O pedido das 9h20 é o que mais muda o dia de quem começa, e cabe em duas frases:

"Explique o que este arquivo faz, em até dez linhas, para alguém que começou há um mês. Depois me faça três perguntas sobre a regra que eu preciso saber responder antes de mudar qualquer coisa."

A segunda pergunta que voltou foi: "o que acontece quando o prazo cai em um dia em que a unidade não abre?". A máquina não sabia a resposta. Sabia que é uma pergunta comum em sistemas de empréstimo. Nilce também não lembrava. Levantou e foi perguntar a quem sabia.

**Por que funciona.** Você troca o papel dela: de quem responde por você para quem mostra o que falta. **O que custa.** De dez a vinte minutos em que nenhum código aparece, e às vezes dá aflição. **Quando não usar.** Em tarefa que você já fez muitas vezes. Ali as perguntas viram enfeite.

Outros pedidos que ensinam, para guardar perto do teclado:

- "Não escreva código. Que ideias eu preciso conhecer para resolver isto?"
- "Vou explicar esta função com as minhas palavras. Diga onde eu me enganei."
- "Me dê uma dica, uma só, sem a solução."
- "Mostre um exemplo parecido, com outro assunto, para eu adaptar."
- "Por que esta linha, e não a versão mais comprida que eu escreveria?"

O terceiro é o que os estudantes da Turquia receberam no grupo que não perdeu na prova: dicas no lugar da resposta [@bastani2025]. Lá, professores prepararam as dicas para cada exercício. Pedir isso a um assistente comum chega perto, e ninguém garante que ele cumpra. Se a solução vier inteira, feche a janela e volte a tentar.

## O resultado certo vem de você, e vem antes
Às 10h, Nilce escreveu a tabela no caderno, com Dirce ao lado:

| Previsto | Devolvido | Dias de atraso | Quem disse |
|---|---|---|---|
| terça, 17 | terça, 17 | 0 | Nilce, pela regra do prazo |
| terça, 17 | sexta, 20 | 3 | Nilce, contando nos dedos |
| domingo, 22 | segunda, 23 | 0 | Dirce, pelo papel do balcão |
| domingo, 22 | terça, 24 | 1 | Dirce, contando da segunda |

A última coluna parece excesso de zelo. Ela é a trava. Se a resposta for "o assistente disse", o caso não vale como prova. Escolher bons casos é assunto de [aula:casos].

Pedir ideias de casos à máquina pode, e ajuda: ela lembra de situações que você esqueceu. O **resultado certo** de cada caso é seu, ou de quem conhece a regra.

## Vermelho, verde e vermelho outra vez
Agora os quatro casos contra a função antiga e a nova. `weekday()` devolve 6 no domingo, e `timedelta(days=1)` é a duração de um dia.

```python rodar
from datetime import date, timedelta


def antiga(previsto, devolvido):
    return max(0, (devolvido - previsto).days)


def nova(previsto, devolvido):
    if previsto.weekday() == 6:
        previsto = previsto + timedelta(days=1)
    return max(0, (devolvido - previsto).days)


casos = [(17, 17, 0), (17, 20, 3), (22, 23, 0), (22, 24, 1)]


def conferir(nome, funcao):
    for p, d, certo in casos:
        deu = funcao(date(2026, 3, p), date(2026, 3, d))
        cor = "verde" if deu == certo else "VERMELHO"
        print(nome, p, d, "deu", deu, "certo", certo, cor)


conferir("antiga", antiga)
conferir("nova  ", nova)
```

Olhe os dois primeiros casos: ficam verdes nas duas funções. Eles não enxergam a mudança. Continuam úteis, porque avisam se alguém quebrar o resto. Mas, se Nilce só tivesse esses dois, teria mandado para revisão uma mudança sem prova nenhuma, com a tela toda verde.

```svg alt="Sequência vertical: lâmpada vermelha, a mudança, lâmpada verde, desfazer em uma cópia, lâmpada vermelha outra vez" legenda="Desça pela coluna. O segundo vermelho é o que quase ninguém procura, e é ele que mostra que o teste serve para alguma coisa."
<svg viewBox="0 0 400 450" font-family="system-ui"><rect width="400" height="450" fill="#0f1419"/><circle cx="60" cy="50" r="24" fill="#3f2529" stroke="#fb8b8b" stroke-width="4"/><circle class="move" cx="60" cy="50" r="12" fill="#fb8b8b"><animate attributeName="opacity" values="1;.35;1" dur="3s" repeatCount="indefinite"/></circle><text x="100" y="44" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Vermelho</text><text x="100" y="66" font-size="15" text-anchor="start" fill="#b9c5d2">o caso novo falha, como devia</text><path d="M60 76L60 107" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M60 116L54 105L66 105z" fill="#b9c5d2"/><rect x="12" y="116" width="376" height="56" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(22 132) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 8l-4 4l4 4" /><path d="M17 8l4 4l-4 4" /><path d="M14 4l-4 16" /></g><text x="58" y="140" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">A mudança</text><text x="58" y="161" font-size="15" text-anchor="start" fill="#b9c5d2">a menor que resolve o caso</text><path d="M60 172L60 197" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M60 206L54 195L66 195z" fill="#b9c5d2"/><circle cx="60" cy="232" r="24" fill="#12302a" stroke="#34d399" stroke-width="4"/><circle class="move" cx="60" cy="232" r="12" fill="#34d399"><animate attributeName="opacity" values="1;.35;1" dur="3s" repeatCount="indefinite"/></circle><text x="100" y="226" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Verde</text><text x="100" y="248" font-size="15" text-anchor="start" fill="#b9c5d2">todos os casos passam</text><path d="M60 258L60 289" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M60 298L54 287L66 287z" fill="#facc15"/><rect x="12" y="298" width="376" height="56" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(22 314) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><text x="58" y="322" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Desfaça, em uma cópia</text><text x="58" y="343" font-size="15" text-anchor="start" fill="#b9c5d2">tire só a mudança e rode</text><path d="M60 354L60 379" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M60 388L54 377L66 377z" fill="#facc15"/><circle cx="60" cy="414" r="24" fill="#3f2529" stroke="#fb8b8b" stroke-width="4"/><circle class="move" cx="60" cy="414" r="12" fill="#fb8b8b"><animate attributeName="opacity" values="1;.35;1" dur="3s" repeatCount="indefinite"/></circle><text x="100" y="408" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Vermelho outra vez</text><text x="100" y="430" font-size="15" text-anchor="start" fill="#b9c5d2">o teste enxerga a mudança</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M60 76L60 108"/></circle><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2s" begin="-0.5s" repeatCount="indefinite" path="M60 172L60 198"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-1s" repeatCount="indefinite" path="M60 258L60 290"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-1.5s" repeatCount="indefinite" path="M60 354L60 380"/></circle></svg>
```

A prática tem nome curto: **a prova precisa falhar sem a mudança.** Peça o teste antes, veja o vermelho, mude, veja o verde. Depois, em uma cópia, tire a mudança e veja se o vermelho volta. Custa cinco minutos. Não serve quando a mudança não altera o que o programa faz, como trocar um nome. O ciclo completo está em [aula:tdd].

## Ninguém encurta a régua para passar
Um pedido perigoso, e muito comum: "faça os testes passarem". Existem dois caminhos até o verde. Um conserta o código. O outro troca o resultado esperado no teste. O segundo é mais curto, e o assistente pode escolhê-lo sem má intenção nenhuma, porque foi isso que você pediu.

Peça de outro jeito: "este caso está certo e o código não o cumpre. Mude só o código. Se achar que o caso está errado, pare e me diga por quê".

E, na leitura, comece pelos arquivos de teste. Um valor esperado que mudou precisa de uma pessoa que diga por quê. Essa é uma prática da autora. A razão dela é a história de quarta-feira: um teste ajustado ao código concorda com qualquer código.

## Ler a diferença inteira, em cinco passadas
A **diferença** é a lista de linhas que mudaram. Quem já tem anos de prática pode escolher o que ler com mais calma. Quem está aprendendo lê tudo, e isso é um privilégio: é a última época em que a diferença inteira cabe na sua manhã.

1. **O tamanho.** Pediu duas linhas e vieram quarenta? Pare. Pergunte o que é o resto, ou recomece com um pedido menor.
2. **Os testes.** Algum esperado antigo mudou? Algum teste sumiu?
3. **Linha por linha.** Ao lado de cada uma, ponha um sinal: sei explicar, ou não sei.
4. **As que você não sabe.** Pergunte à máquina, e confira a resposta na documentação oficial. Ela explica com a mesma segurança quando acerta e quando inventa.
5. **O que falta.** Qual caso do seu caderno ninguém tratou?

Às 10h45, Nilce marcou uma linha só: `previsto.weekday() == 6`. Por que 6? O assistente disse que a semana começa na segunda com zero. A documentação do Python confirmou. Ela descobriu também que existe `isoweekday()`, em que domingo é 7. Uma linha, dois minutos, e a pergunta de sexta-feira nunca mais a pegaria de surpresa.

## Quem faz o quê
```svg alt="Duas colunas ligadas por setas. À esquerda, o que o assistente pode fazer; à direita, o que continua com a pessoa: conferir, cortar, dizer o certo, ler e responder" legenda="Leia por linha. Para cada ajuda da esquerda existe um gesto da direita que ninguém faz por você."
<svg viewBox="0 0 400 386" font-family="system-ui"><rect width="400" height="386" fill="#0f1419"/><text x="120" y="28" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">Pode ajudar</text><text x="306" y="28" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">Continua seu</text><g transform="translate(108 36) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2l0 -4" /><path d="M12 2v2" /><path d="M9 12v9" /><path d="M15 12v9" /><path d="M5 16l4 -2" /><path d="M15 14l4 2" /><path d="M9 18h6" /><path d="M10 8v.01" /><path d="M14 8v.01" /></g><g transform="translate(294 36) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><rect x="12" y="72" width="176" height="46" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="22" y="101" font-size="15" text-anchor="start" fill="#e6edf3">explicar um arquivo</text><rect x="212" y="72" width="176" height="46" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="222" y="101" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">conferir a explicação</text><path d="M188 95L203 95" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M212 95L201 89L201 101z" fill="#b9c5d2"/><rect class="move" x="212" y="72" width="176" height="46" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.1;0.2;1" values="0;1;0;0"/></rect><rect x="12" y="128" width="176" height="46" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="22" y="157" font-size="15" text-anchor="start" fill="#e6edf3">propor quatro passos</text><rect x="212" y="128" width="176" height="46" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="222" y="157" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">cortar o que sobra</text><path d="M188 151L203 151" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M212 151L201 145L201 157z" fill="#b9c5d2"/><rect class="move" x="212" y="128" width="176" height="46" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.2;0.3;0.4;1" values="0;0;1;0;0"/></rect><rect x="12" y="184" width="176" height="46" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="22" y="213" font-size="15" text-anchor="start" fill="#e6edf3">sugerir um caso</text><rect x="212" y="184" width="176" height="46" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="222" y="213" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">dizer o que é certo</text><path d="M188 207L203 207" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M212 207L201 201L201 213z" fill="#b9c5d2"/><rect class="move" x="212" y="184" width="176" height="46" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.4;0.5;0.6;1" values="0;0;1;0;0"/></rect><rect x="12" y="240" width="176" height="46" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="22" y="269" font-size="15" text-anchor="start" fill="#e6edf3">escrever a mudança</text><rect x="212" y="240" width="176" height="46" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="222" y="269" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">ler linha por linha</text><path d="M188 263L203 263" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M212 263L201 257L201 269z" fill="#b9c5d2"/><rect class="move" x="212" y="240" width="176" height="46" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.6;0.7;0.8;1" values="0;0;1;0;0"/></rect><rect x="12" y="296" width="176" height="46" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="22" y="325" font-size="15" text-anchor="start" fill="#e6edf3">rascunhar o pedido</text><rect x="212" y="296" width="176" height="46" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="222" y="325" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">responder por ele</text><path d="M188 319L203 319" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M212 319L201 313L201 325z" fill="#b9c5d2"/><rect class="move" x="212" y="296" width="176" height="46" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.8;0.9;1" values="0;0;1;0"/></rect><text x="200" y="370" font-size="15" text-anchor="middle" fill="#b9c5d2">a seta não volta sozinha: você confere</text></svg>
```

Um grupo de pesquisa do Recife entrevistou treze pessoas em estágio ou no cargo de júnior no Brasil. O que decidia entre usar ou não a máquina, em quase todos os relatos, não era o prazo nem a dificuldade. Era a chance de conferir: usavam onde sabiam julgar o resultado, e evitavam onde não sabiam [@bastos2026, p. 6]. Uma delas entregou à máquina uma regra de negócio que não dominava. Quem percebeu o erro foi o cliente, e o time precisou desfazer a operação [@bastos2026, p. 6].

São treze pessoas, chegadas pela rede de contatos de quem pesquisou [@bastos2026, p. 4]. Não dá para dizer quantos juniores trabalham assim. Dá para copiar a pergunta delas: **se isto vier errado, eu percebo?**

# quebre
## O pacote que não existe, sempre com o mesmo nome
A primeira passada mostrou uma função inventada. Com pacotes há um agravante. Spracklen e colegas repetiram dez vezes cada pedido que tinha gerado um nome inventado. Em 43% dos casos, o mesmo nome falso voltou nas dez vezes [@spracklen2024, p. 9]. Um erro que se repete é um erro que alguém pode prever, registrar e encher de código malicioso.

Por isso, "o pacote existe no índice" não prova que ele é confiável: pode ter sido criado ontem, para esperar você [@spracklen2024, p. 2]. Antes de instalar algo que a máquina sugeriu, uma primeira pergunta tem resposta exata: isso já vem com o Python?

```python rodar
import sys

sugeridos = ["datetime", "calendar", "atraso_facil"]
for nome in sugeridos:
    if nome in sys.stdlib_module_names:
        print(nome, "-> já vem com o Python")
    else:
        print(nome, "-> PARE: quem mantém? desde quando?")
```

O `atraso_facil` foi inventado por nós. Para o que não vem com o Python, procure a página oficial do projeto, olhe quem mantém e há quanto tempo, e pergunte a alguém do time antes de instalar.

## Quanto mais seguro parece, mais vale conferir
Em um experimento, 47 pessoas fizeram tarefas ligadas à segurança, parte com assistente e parte sem. Quem teve o assistente escreveu código menos seguro. E tendia mais a acreditar que estava seguro [@perry2023, p. 1 e 3]. É de 2023, com uma ferramenta daquela época, e o grupo sem assistente tinha só 14 pessoas. A lição que não envelhece é a combinação: a confiança subiu quando a qualidade desceu.

Senha, permissão, dado de pessoa e dinheiro são os quatro assuntos em que, neste degrau, você não confia nem na máquina nem só em você. Chame alguém.

## A segunda conversa com Ramiro
Voltemos à ligação de Dirce. Nilce achou a causa em vinte minutos. Difícil foi a conversa seguinte.

Ela podia dizer três coisas a Ramiro. "Foi a IA" é verdade e não ajuda ninguém: a máquina não vai pedir desculpas a Abílio. "Você aprovou" também é verdade, e a conversa acabaria ali. Ela escolheu a terceira:

"Achei a causa do bloqueio. O prazo no domingo devia vencer na segunda, e a função conta como atraso. Fui eu que pedi sem dizer essa regra, e o teste que veio junto repetia o engano. São onze pessoas. Dirce já pode liberar à mão com o seu acesso. Mando o conserto hoje, com os casos escritos por mim e conferidos com ela."

Ramiro ficou quieto um instante. "Eu vi verde e passei", disse ele. "Também não perguntei de onde vinham os testes."

O time tinha três saídas, e cada uma piora alguma coisa:

- **Proibir o assistente para quem é júnior.** Protege por um mês. Depois, alguém usa escondido, e aí ninguém ajuda a usar bem.
- **Deixar como está e pedir mais atenção.** Não custa nada hoje. Atenção pedida em reunião dura até a primeira semana cheia.
- **Mudar o que significa "pronto".** Quem envia explica três linhas escolhidas por outra pessoa e diz de onde veio cada resultado esperado. As entregas ficam mais lentas.

Escolheram a terceira, para todo mundo. Veio uma surpresa: na primeira semana, dois colegas com anos de casa também travaram na explicação de uma linha. Doeu mais neles do que em Nilce.

Ficou uma perda que ninguém tinha previsto. Antes do assistente, Nilce fazia a Ramiro umas dez perguntas pequenas por semana. Agora fazia a maior parte à máquina. Ele sentia falta e não dizia, porque parecia bobagem. As perguntas pequenas eram o jeito como ele sabia em que ela estava pensando. Combinaram quinze minutos na quinta-feira, para ela contar uma coisa que aprendeu e outra que ainda não entende. Nas entrevistas brasileiras, a mudança também aparece: em vez de "como faço isto?", a pergunta ao colega experiente passa a ser "o que fiz está certo pela regra da empresa?" [@bastos2026, p. 6].

## Quando deixar a janela fechada
- **Na primeira vez que você estuda uma ideia.** Tente por 20 minutos, erre, e só então peça uma dica. O limite é um combinado da autora, e não um número de pesquisa.
- **Quando a dúvida é sobre a regra do negócio.** Quem sabe é Dirce. A máquina vai responder mesmo assim, com frase bonita.
- **Com dado de gente.** Nome, telefone, histórico de quem pega ferramenta: nada disso vai para a conversa. Troque por dados inventados. E veja o que a sua organização permite.
- **Com senha ou chave.** Nunca, nem "só para testar". O que fazer quando uma escapa está em [aula:segredovazado].
- **Às cinco da tarde, com uma diferença grande.** Cansada, você aprova. Deixe para a manhã seguinte.
- **Uma vez por semana, de propósito.** Refaça de memória a parte mais difícil da semana. É incômodo e é o melhor termômetro que existe. O motivo está em [aula:recordar].

# agora
Nas soluções, compare o raciocínio, e não as palavras.

::: exercicio 1. O pedido de quarta-feira
Reescreva o pedido de Nilce em quatro partes: objetivo, contexto, limites e como conferir. Inclua a regra do domingo e peça que o assistente pare se algo não estiver claro.
:::

::: solucao
**Objetivo:** contar os dias de atraso de um empréstimo. **Contexto:** as unidades fecham no domingo; prazo que cai no domingo vence na segunda; quem devolve antes tem atraso zero. **Limites:** só a biblioteca que vem com o Python; mude uma função, e nenhum teste antigo. **Conferir:** previsto domingo 22/3/2026 e devolvido segunda 23/3 dá 0; devolvido terça 24/3 dá 1; previsto terça 17/3 e devolvido sexta 20/3 dá 3. "Se faltar alguma regra, pergunte antes de escrever."

**De 0 a 5:** um ponto por parte, e um pela instrução de parar e perguntar. Se faltou a regra do domingo, a nota máxima é 3: era ela que ninguém tinha contado.
:::

::: exercicio 2. Que casos provam alguma coisa?
Um colega pediu à máquina o conserto do feriado: se o prazo cai em feriado, vence no dia seguinte. Ele mostra três testes verdes: prazo em dia comum devolvido no dia; prazo em dia comum devolvido dois dias depois; prazo em dia comum devolvido antes. O que você escreve na revisão?
:::

::: solucao
Os três casos usam dia comum. Passam com o conserto e passariam sem ele, então nenhum prova a mudança. Falta o caso do feriado, e faltam as beiradas: feriado na véspera de um domingo e dois feriados seguidos.

Um comentário possível: "os três testes continuam verdes se eu tirar a mudança. Você pode incluir um prazo que cai em feriado, com o resultado que Dirce confirma? E o que acontece se o feriado for no sábado, já que domingo não abre?".

**De 0 a 5:** 2 por notar que nenhum teste enxerga a mudança; 1 por pedir o caso do feriado; 1 por uma beirada; 1 por perguntar de quem vem o resultado certo. Tire um ponto se o comentário fala da pessoa, e não do teste.
:::

::: exercicio 3. A explicação de três linhas
Pegue uma mudança sua, feita com assistente, da última semana. Peça a alguém que escolha três linhas. Explique cada uma em voz alta, sem abrir a conversa com a máquina: o que faz, por que está ali e o que aconteceria sem ela.
:::

::: solucao
Não há gabarito, e há uma régua. **De 0 a 5:** um ponto por linha em que você disse o que ela faz; um ponto se, em pelo menos duas, disse o que aconteceria sem ela; um ponto se admitiu com clareza o que não sabia.

Abaixo de 3, a mudança ainda não é sua. Volte ao passo das 10h45. Tirar 2 nesta semana e 4 daqui a um mês é exatamente o que se espera de quem está começando.
:::

## O cartão que vai junto com a mudança
Quatro linhas, no texto da revisão. Este é o de Nilce:

| Campo | Preenchido |
|---|---|
| O que a máquina fez | explicou o arquivo; escreveu as duas linhas do domingo; rascunhou este texto |
| O que eu fiz | os quatro casos e os resultados; a leitura inteira; a conferência de `weekday` na documentação |
| Quem confirmou a regra | Dirce, na unidade, na terça, 24 de março |
| O que eu ainda não sei | o que fazer quando o prazo cai em feriado |

E este é o seu, para copiar:

| Campo | Preencha |
|---|---|
| O que a máquina fez | |
| O que eu fiz | |
| Quem confirmou a regra | |
| O que eu ainda não sei | |

A última linha custa coragem na primeira vez. É a que mais ajuda quem revisa, porque diz onde olhar.

## A sua semana, em minutos
- **Todo dia, 5 minutos:** antes do primeiro pedido, escreva sem ajuda o que entendeu da tarefa.
- **Em cada tarefa, 10 minutos:** peça as três perguntas e leve uma a uma pessoa.
- **Em cada mudança, 5 minutos:** tire a mudança em uma cópia e procure o vermelho.
- **Na quinta, 15 minutos:** conte a alguém uma coisa que aprendeu e uma que ainda não entende.
- **Na sexta, 40 minutos:** refaça de memória, sem assistente, a parte mais difícil da semana.

São perto de duas horas em uma semana com três tarefas. É o preço da segunda entrega, a que ninguém vê.

# lembrar
## O que está firme e o que ainda se discute
**Bem apoiado.** Assistente melhora o desempenho enquanto está ligado. Desempenho com ajuda não mostra o que ficou na pessoa. A sensação de quem usa é uma medida ruim do tempo e do aprendizado.

**Provável, com poucos estudos.** Perguntar, pedir explicação e receber dica preservam mais do que entregar a tarefa. A base são grupos pequenos, uma escola e uma hora de trabalho.

**Em aberto.** O que acontece com quem passa anos começando assim. As pesquisas que lemos duram de uma hora a alguns meses. Shen e Tamkin pedem estudos longos, no trabalho de verdade, e com assistentes que fazem a tarefa inteira sozinhos [@shen2026, p. 19].

**Experiência e muita gente concorda.** A ordem da manhã, os 20 minutos e as três perguntas são práticas da autora. Não encontramos nesta busca um experimento que teste esse conjunto.

Vale ainda uma notícia boa para quem estuda. Em um pequeno estudo da Universidade Federal de Minas Gerais, três pessoas de experiência diferente tentaram construir o mesmo aplicativo com o mesmo assistente. A novata não conseguiu terminar, e a mais experiente fez o melhor código [@silva2025, resumo]. Três pessoas são poucas para uma conclusão. Mesmo assim, é bom lembrar em dia de desânimo: a ferramenta era igual, e o que mudou o resultado foi o que cada pessoa sabia.

## Um degrau acima
**Quem é pleno** entrega à máquina a tarefa inteira e acha o erro dela antes de quem revisa. Consegue isso porque passou por muitas manhãs como a de Nilce. O próximo passo é [aula:iaparalelo], em que o trabalho se divide entre vários assistentes.

**Quem dirige** leria esta história de outro lugar. O sistema premiou o código aberto às 11h de quarta. Ninguém mediu as três linhas sem explicação, nem os oito minutos que Ramiro tinha. Se o plano conta com a velocidade da máquina e não reserva hora para revisar e aprender, a conta chega: hoje ao balcão de Dirce, e daqui a alguns anos na falta de gente que saiba conferir. A pergunta de quem dirige não é "quantos já usam?". É "o que uma pessoa leu, entendeu e aprovou?".

Em uma frase: use a máquina para fazer mais perguntas, e assine só o que você sabe explicar.
