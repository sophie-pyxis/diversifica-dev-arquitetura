# ideia
## Uma seta responde a quatro perguntas, mesmo quando não quer
Duas caixas ligadas por um traço parecem dizer pouco. Quem lê, porém, completa o que falta. Decide sozinho quem começou a conversa, se alguém ficou parado, o que acontece se o outro lado cair e de quando é o dado que chegou. Se o desenho não responde, a pessoa responde por ele.

::: definicao Chamada, evento e carga, nesta aula
Uma peça $A$ se liga a uma peça $B$.

1. **Chamada.** $A$ precisa da resposta de $B$ para terminar o próprio trabalho. Enquanto ela não vem, o trabalho de $A$ fica aberto.
2. **Evento.** $A$ registra que algo aconteceu em um lugar que guarda o aviso, e termina. $B$ lê depois, no próprio ritmo.
3. **Carga.** Um conjunto de dados vai de $A$ para $B$ em uma hora marcada ou a cada intervalo. Ninguém pediu aquele conjunto naquele momento.

A divisão em três é um recurso de desenho desta aula. O C4 não traz essa lista.
:::

| | Quem espera | Se o destino estiver fora | Idade do dado |
|---|---|---|---|
| Chamada | Quem chamou | Quem chamou precisa decidir: tentar de novo, desistir ou mostrar menos | De agora |
| Evento | Ninguém, enquanto houver lugar para guardar | Os avisos se acumulam | O tempo na fila e o de tratar |
| Carga | Ninguém, até a hora em que alguém abre o relatório | O dado de ontem continua na tela | Até um ciclo inteiro |

A frase "enquanto houver lugar para guardar" parece um detalhe. Em "Quebre de propósito", ela derruba o login de muita gente.

## "Assíncrono" quer dizer duas coisas, e só uma importa no desenho
Quem programa usa a palavra para o código: o programa pede algo, faz outra coisa enquanto isso e volta quando a resposta chega. Quem desenha arquitetura precisa do outro sentido: **o trabalho termina sem a resposta?**

Os dois se separam em um exemplo. O site da floricultura pede a autorização do cartão com código assíncrono, e o servidor atende outras pessoas nesse intervalo. O código não travou. Clarice travou. Para ela, a venda não termina antes da resposta. No desenho, é uma chamada.

O contrário também acontece. Um programa grava um aviso na fila e espera a confirmação de que o aviso foi guardado. São alguns milissegundos de espera de verdade. No desenho, continua sendo um evento, porque a espera é pela fila, e não por Entregas.

A regra que sai daí: **classifique a seta pelo que falta para o trabalho terminar, e não pela biblioteca usada.** O que muda no código quando se espera sem travar está em [aula:async]. O que uma chamada pela rede deixa em dúvida quando o silêncio chega está em [aula:falhaparcial]. Escolher entre chamar e avisar, que é a decisão por trás da seta, está em [aula:sincassinc]. Esta aula cuida do desenho.

## Evento e comando podem usar a mesma fila
A documentação de arquitetura da Microsoft separa duas mensagens. O **comando** pede uma ação a quem recebe. O **evento** informa que algo aconteceu [@microsoft2026]. "Monte a rota do pedido 81" é um comando. "O pedido 81 foi pago" é um evento.

As duas podem passar pela mesma fila, com o mesmo traço. A diferença aparece em quem se importa com o resultado. Quem manda um comando costuma querer saber se foi cumprido. Quem anuncia um fato, em geral, não. Por isso o verbo na seta importa mais que o traço: "pede a rota" e "avisa que foi pago" levam a perguntas de plantão diferentes.

As outras divisões do assunto têm aula própria: [aula:eventos] separa notificação, transferência de estado e comando; [aula:eventodominio] trata do fato registrado dentro do domínio; [aula:mensagens] traz o vocabulário de canal, roteador e agregador.

## A linha merece tanto cuidado quanto a caixa
A ideia não é nova. Em 1994, David Garlan e Mary Shaw descreveram uma arquitetura como um grafo em que as linhas são **conectores**, e lembraram que um conector pode ser coisas tão diferentes quanto uma chamada de procedimento, um aviso transmitido a muitos, uma consulta ao banco ou um duto de dados [@garlan1994, p. 6]. Kruchten, um ano depois, já listava mensagens síncronas, mensagens assíncronas, chamadas remotas e eventos transmitidos como meios de comunicação entre tarefas [@kruchten1995, p. 5].

Robert Allen e David Garlan foram além e trataram o conector como algo com significado próprio: um conjunto de protocolos que descreve o papel de cada lado e a interação entre eles. Com isso, dá para conferir se duas peças combinam, de modo parecido com a conferência de tipos em uma linguagem de programação [@allen1997]. Nikunj Mehta, Nenad Medvidović e Sandeep Phadke propuseram uma classificação ampla de conectores e observaram que, até ali, eles recebiam tratamento desigual [@mehta2000]. Das duas obras lemos o resumo.

Trinta anos depois, o quadro da reunião continua com caixas coloridas e um traço só para tudo. A boa notícia é que o conserto cabe em uma legenda.

## O mesmo tracejado diz coisas opostas em linguagens vizinhas
Muita gente jura que "tracejado é assíncrono" é regra. É um costume, e convive com outros.

| Onde | O que o traço ou a ponta quer dizer |
|---|---|
| Diagrama de sequência da UML | Ponta **aberta**: mensagem assíncrona. Ponta **cheia**: síncrona. Linha **tracejada**: resposta [@uml251, p. 577] |
| BPMN | Linha tracejada com ponta aberta: mensagem entre dois participantes, sem falar de espera [@bpmn202, p. 119] |
| Structurizr, do autor do C4 | Por padrão, **toda** relação sai tracejada e cinza [@structurizr2026] |
| C4 | Nada. O modelo não prescreve notação e pede legenda para tipos de linha [@c4notacao] |

Leia a primeira linha com calma. Na UML, quem distingue é a **ponta**. O tracejado marca a resposta, que existe justamente quando houve uma chamada síncrona. Alguém treinado em UML olha a seta tracejada da floricultura e pode entender "resposta", o oposto do que Jorge quis dizer.

A terceira linha é a mais traiçoeira. Na ferramenta feita pelo próprio autor do C4, quem não configura nada recebe um desenho inteiro tracejado. O traço ali não quer dizer coisa alguma. Uma pessoa que aprendeu "tracejado é evento" lê um sistema em que nada espera por nada.

```svg alt="Quatro setas tracejadas iguais. Na UML é a resposta de uma chamada; no BPMN, mensagem entre participantes; no Structurizr, o padrão sem significado; na legenda do Jorge, um evento" legenda="O traço não muda de uma linha para outra; a promessa muda. Só a última diz alguma coisa sobre espera, e só porque alguém escreveu a legenda."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="20" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">a mesma linha tracejada</text><path d="M20 66L110.0 66.0" stroke="#6aaeff" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M120 66L110.0 72.0L110.0 60.0z" fill="#6aaeff"/><text x="134" y="63" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">na UML</text><text x="134" y="84" font-size="15" text-anchor="start" fill="#e6edf3">é a resposta de uma chamada</text><path d="M20 124L110.0 124.0" stroke="#c084fc" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M120 124L110.0 130.0L110.0 118.0z" fill="#c084fc"/><text x="134" y="121" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">no BPMN</text><text x="134" y="142" font-size="15" text-anchor="start" fill="#e6edf3">é mensagem entre participantes</text><path d="M20 182L110.0 182.0" stroke="#a9b7c6" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M120 182L110.0 188.0L110.0 176.0z" fill="#a9b7c6"/><text x="134" y="179" font-size="16" text-anchor="start" fill="#a9b7c6" font-weight="700">no Structurizr</text><text x="134" y="200" font-size="15" text-anchor="start" fill="#e6edf3">é o padrão: não diz nada</text><path d="M20 240L110.0 240.0" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M120 240L110.0 246.0L110.0 234.0z" fill="#2dd4bf"/><text x="134" y="237" font-size="16" text-anchor="start" fill="#2dd4bf" font-weight="700">na legenda do Jorge</text><text x="134" y="258" font-size="15" text-anchor="start" fill="#e6edf3">é evento: ninguém espera</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M20 240H112"/></circle></svg>
```

Há um precedente bonito dessa confusão na área de telecomunicações. Nos anos 1990, duas linguagens de desenho pareciam gêmeas: linhas verticais para as partes e setas para as mensagens. Na tese de doutorado em que definiu o significado formal de uma delas, Michel Reniers conta que, na linguagem *Interworking*, a seta horizontal indicava comunicação **síncrona** [@reniers1999, p. 5-6]. Na *Message Sequence Chart*, a comunicação é **assíncrona**: a única regra é que a mensagem saia antes de ser consumida, e uma pode ultrapassar a outra [@reniers1999, p. 22]. Setas parecidas, promessas contrárias. A saída foi escrever a regra.

::: debate Vale adotar a convenção da UML?
A favor: ela é pública, tem décadas e distingue pela ponta, o que deixa o traço livre. Contra: ponta aberta e ponta cheia ficam quase iguais em tela pequena, e pouca gente fora da área lembra qual é qual. O guia do C4 recomenda legenda até em desenhos feitos com UML, porque nem todo mundo conhece a notação [@c4notacao].

A posição desta aula: escolha um traço por tipo, escreva a **palavra** do tipo na seta e ponha legenda. A palavra sobrevive à impressão em preto e branco, à tela pequena e a quem nunca ouviu falar de UML. Como forma e cor ajudam ou atrapalham a leitura é assunto de [aula:notacao].
:::

# imagine
## Telefone, bilhete e malote: onde a comparação ajuda e onde falha
A comparação acerta no corpo. Quem está ao telefone não sai do lugar. Quem deixou o bilhete já foi embora. É a mesma pergunta que a seta precisa responder.

Ela esconde três coisas.

**A portaria também fecha.** O bilhete só libera quem escreve porque existe um lugar que o guarda. Se a caixa de bilhetes está cheia, ou a portaria está fechada, você fica parado com o papel na mão. O evento virou espera.

**O bilhete pode chegar duas vezes.** Quem não tem certeza de que o recado foi guardado escreve outro. A farmácia que recebe dois bilhetes iguais pode separar dois remédios. O telefonema também tem esse risco, quando a ligação cai no meio. Como fazer duas vezes e ter um só efeito está em [aula:idem].

**O malote não avisa que não saiu.** Ninguém nota a falta do malote de sexta até precisar de um papel que estaria nele. Uma chamada que falha grita na hora. Uma carga que falha fica quieta, e isso muda o que você precisa escrever ao lado da seta.

# preveja
## Nina leu direito: um desenho, um sentido
Nina concluiu que a compra levava quatro segundos e meio. O impulso é dizer que ela não entende de sistemas. A pesquisa sobre setas sugere outra leitura.

Malihe Alikhani e Matthew Stone, da Universidade Rutgers, estudaram setas em desenhos de ciências para escolas. Propuseram que a seta funciona como um **verbo**: tem um lado que age, um lado que recebe, e um sentido que o contexto completa. Depois pediram a centenas de pessoas que classificassem as setas de 1.634 desenhos. Em 1.571 deles, todas as setas tinham **um só** tipo de sentido [@alikhani2018, p. 3557-3558].

E quando o desenho usava setas com sentidos diferentes? Quase sempre elas tinham formas ou cores diferentes. Em um teste com 23 desenhos desse grupo, 21 foram vistos como tendo mais de um tipo de seta na aparência [@alikhani2018, p. 3558].

Ponha Nina nesse quadro. Ela viu quatro setas iguais e supôs um sentido só. É o que os desenhos à volta dela ensinaram. **O erro estava em desenhar três promessas com a mesma aparência.**

::: limite O que esse estudo não cobre
São desenhos escolares sobre cadeias alimentares, partes do corpo e fases da lua, em inglês, avaliados por pessoas dos Estados Unidos. Não há arquitetura de software entre eles. A ligação com o caso de Nina é inferência desta aula. Ela é plausível porque o mecanismo proposto, completar o sentido pelo contexto, não depende do assunto.
:::

Um estudo anterior aponta na mesma direção. Julie Heiser e Barbara Tversky mostraram desenhos de máquinas com e sem setas. Sem setas, as pessoas descreviam a estrutura: que peça fica onde. Com setas, descreviam o funcionamento: o que acontece e o que causa o quê [@heiser2006]. A simples presença da seta convida a ler **tempo e causa**. Quem desenha uma seta "só para ligar as caixas" já disse mais do que pretendia. Deste estudo, lemos o resumo.

## Quem desenha é a pior pessoa para testar o desenho
Jorge "achava que dava para perceber". Dava, para ele. Ele sabia que Entregas é avisada, e por isso via o aviso em uma linha igual às outras. O desenho confirmava o que já estava na cabeça dele.

É um engano honesto e difícil de notar por dentro, porque nada parece faltar. A lacuna só existe para quem não sabe. Reler a folha mais uma vez não ajuda; a segunda leitura tem o mesmo leitor.

O teste barato é o que aconteceu por acaso na sala. Entregue a folha a uma pessoa que não participou, sem explicar nada, e peça três respostas por escrito: quanto tempo quem usa espera, o que para se tal peça cair, de quando é o dado do relatório. Não corrija enquanto ela responde. Cada resposta errada aponta uma palavra que falta.

Uma pessoa já mostra os maiores buracos. Ela não mede com que frequência outros errariam, e uma resposta certa pode ser sorte. Para a folha que vai para a parede do plantão, peça a três.

## O tracejado pode ser lido como "talvez"
Há uma segunda leitura espontânea do traço interrompido. Anna Sterzik e colegas pediram a 18 pessoas que desenhassem linhas para mostrar informação incerta, em oito situações, sem usar cor. Das 145 imagens entregues, o recurso mais usado foi o tracejado, com 113 usos. A espessura veio em segundo, com 77 [@sterzik2023, p. 3-4].

O pedido já falava de incerteza, então o estudo não prova que todo tracejado é lido assim. Mostra que a associação está à mão. Em um diagrama de arquitetura, ela cria um risco concreto: a gerente olha a seta tracejada para Entregas e entende "isso ainda não está pronto" ou "isso às vezes acontece".

Muitas equipes usam mesmo o tracejado para o que está planejado. Se é o seu caso, escolha outro sinal para o evento. E nunca use o mesmo traço para "assíncrono" e para "futuro" na mesma folha.

## Três previsões que o traço único produz
Quando tudo parece igual, quem lê preenche com o que conhece melhor. As três leituras abaixo são desta aula, tiradas do caso.

| Quem lê | O que supõe | O estrago |
|---|---|---|
| Gerência | Tudo acontece em fila, e a pessoa espera por tudo | Pede para "acelerar Entregas", que não atrasa ninguém |
| Quem programa | Tudo é chamada, porque é o que se faz em um dia comum | Constrói Entregas como chamada, e a venda cai com ela |
| Plantão | Se Entregas parou, a venda parou | Acorda gente às três da manhã sem precisar |

Repare que as três supõem **chamada**. É o tipo mais familiar, e o mais caro de supor por engano.

# rodar
## A espera é uma conta sobre as setas do tipo chamada
Os 500 milissegundos de Clarice saem de uma regra que serve para qualquer desenho. Percorra as setas a partir de quem espera. Só entram as chamadas. Chamadas feitas uma depois da outra se somam. Chamadas feitas ao mesmo tempo contam pela mais longa.

$$ E(A) = \begin{cases} \sum_i \big(t_i + E(B_i)\big) & \text{uma depois da outra} \\ \max_i \big(t_i + E(B_i)\big) & \text{ao mesmo tempo} \end{cases} $$

Aqui $E(A)$ é a espera de quem está em $A$, $B_i$ são os destinos que $A$ chama e $t_i$ é o tempo de cada um. O programa aplica a regra ao caso e a três variações.

```python rodar
setas = {
    "Site": [("chamada", 200, "Loja")],
    "Loja": [
        ("chamada", 300, "Pagamentos"),
        ("evento", 4000, "Entregas"),
        ("carga", 900_000, "Relatórios"),
    ],
}


def espera(peca, tipos=("chamada",), junto=False):
    partes = [
        ms + espera(alvo, tipos, junto) for tipo, ms, alvo in setas.get(peca, []) if tipo in tipos
    ]
    return max(partes, default=0) if junto else sum(partes)


print("como está:", espera("Site"), "ms")
todas = ("chamada", "evento", "carga")
print("lendo tudo como chamada:", espera("Site", todas), "ms")
setas["Loja"][1] = ("chamada", 4000, "Entregas")
print("Entregas como chamada:", espera("Site"), "ms")
print("chamadas ao mesmo tempo:", espera("Site", junto=True), "ms")
```

A segunda linha é o que Nina teria concluído se levasse o relatório a sério: mais de 15 minutos para comprar flores. A terceira é o erro de construção da primeira passada. A quarta mostra um conserto parcial. Fazer as duas chamadas ao mesmo tempo poupa só 300 ms, porque Entregas domina a conta. E cria outro problema: Entregas começa a montar a rota antes de se saber se o cartão passou.

::: teorema Trocar uma chamada por um evento nunca aumenta a espera
Se em um desenho sem ciclos uma chamada de $A$ para $B$ passa a ser evento, e o tempo de guardar o aviso é zero, a espera de qualquer peça fica igual ou menor.
:::
::: demonstracao
A troca retira uma parcela, que é maior ou igual a zero, da soma ou do máximo que define $E(A)$. Retirar uma parcela não negativa não aumenta uma soma nem um máximo. Então $E(A)$ não cresce. A espera de quem chama $A$ é uma soma ou um máximo em que $E(A)$ aparece somado, e somas e máximos não crescem quando uma entrada diminui. Repita o argumento seta por seta, subindo até quem iniciou. Sem ciclos, a subida termina. $\blacksquare$
:::

O teorema tem um avesso útil: **a espera pode não mudar nada**. Se as chamadas são simultâneas, tirar a mais curta não ajuda ninguém. Só vale mexer no caminho que manda no tempo.

## Quem manda no tempo é o caminho crítico
Esse caminho tem nome. Na Uber, um grupo construiu uma ferramenta para achá-lo em registros reais. A empresa tinha cerca de 4 mil microsserviços e 40 mil pontos de entrada, e a pergunta era qual deles atrasava a pessoa que pediu a viagem. O caminho crítico é a cadeia mais longa de tarefas que dependem uma da outra; encurtá-lo é necessário para encurtar a espera [@zhang2022, p. 655-656].

Em um dos casos, a criação de um pedido, a avaliação de risco respondia por cerca de 68% do tempo mediano. Entre as saídas que o time previu para o longo prazo estava deixar de esperar pela reserva do valor no cartão e avisar a pessoa quando houvesse alguém para atendê-la [@zhang2022, p. 657]. É a mesma decisão de Jorge: mudar o tipo de uma seta.

O estudo traz um cuidado para quem quer ler tipos em registros. Na ferramenta usada, o vínculo entre um trabalho e o trabalho-filho indica que o primeiro espera pelo segundo [@zhang2022, p. 657]. O registro guarda a espera. Um desenho com traço único joga essa informação fora.

## Cada chamada multiplica a chance de falhar, e a fila também entra na conta
A primeira passada fez a conta de 97,0% contra 98,0% e avisou que a fila tinha ficado de fora. Vamos pô-la.

Suponha que Loja, Pagamentos e Entregas funcionem em frações $a_L$, $a_P$ e $a_E$ do tempo, que a fila aceite avisos em uma fração $q$, e que as falhas sejam independentes.

::: teorema O evento só ajuda se a fila for mais firme que o destino
Com Entregas por chamada, a venda dá certo em $a_L\,a_P\,a_E$ das vezes. Com Entregas por evento, em $a_L\,a_P\,q$. O evento é melhor exatamente quando $q > a_E$.
:::
::: demonstracao
Na chamada, a venda precisa das três peças; no evento, precisa das duas primeiras e de a fila aceitar o aviso. Com independência, as probabilidades se multiplicam. Divida uma expressão pela outra: a razão é $q / a_E$, que passa de 1 exatamente quando $q > a_E$. $\blacksquare$
:::

| Fila aceita em | A venda dá certo em |
|---|---|
| 99,99% | 98,00% |
| 99,9% | 97,91% |
| 99% | 97,03%, igual à chamada |

A última linha é a que interessa. Uma fila montada às pressas, em uma máquina só, que ninguém vigia, devolve tudo o que o evento tinha dado. No desenho, isso pede uma coisa: **a fila precisa aparecer em algum lugar**, com nome, para que alguém pergunte quem cuida dela.

E se as falhas não forem independentes? As três peças podem dividir a mesma rede. A chance de tudo estar de pé fica entre dois limites que valem sempre: no máximo a menor das frações, e no mínimo 1 menos a soma das partes que faltam. Com três peças em 99%, isso dá algo entre 97% e 99%. A conta com independência, 97,03%, fica perto do pior caso. O que se perde nela é pouco; o que se perde esquecendo uma peça é muito.

## O preço do evento aparece em quem volta cedo demais
Quando uma seta vira evento, a espera some da tela. Ela não some do mundo. Vira um intervalo em que uma parte do sistema já sabe do fato e a outra ainda não.

Entregas leva 4 segundos para tratar o aviso. Suponha que uma pessoa abra "meus pedidos" em algum momento do primeiro minuto depois da compra, com igual chance em qualquer instante. A chance de ela chegar antes de a rota existir é de 4 em 60, perto de 7%. Em mil compras, seriam umas 67 pessoas olhando uma tela sem horário. O minuto e a chance igual são suposições para a conta. Meça os seus.

A pergunta para o desenho é o que essas pessoas veem. "Horário ainda não definido" é uma resposta honesta. "Pedido não encontrado" gera uma ligação para o atendimento. Escreva o atraso aceito na seta, e a tela ganha quem se lembre dela.

O caso mais delicado é o de quem **acabou de fazer** a ação. Quem devolve um livro e pede outro em seguida, quem muda o endereço e abre o cadastro. Essa pessoa sabe que o fato aconteceu, porque foi ela. Um sistema que nega o que ela viu parece quebrado, mesmo funcionando como foi desenhado.

## Três avisos no ar chegam em seis ordens
Chamadas feitas uma depois da outra têm uma ordem só. Avisos, não. Se a Loja dispara três avisos por filas diferentes, eles podem ser tratados em qualquer ordem: $3! = 6$ possibilidades. Com cinco, 120.

| Avisos independentes no ar | Ordens possíveis |
|---|---|
| 2 | 2 |
| 3 | 6 |
| 4 | 24 |
| 5 | 120 |

Uma dependência corta esse número. Se o aviso B só pode ser enviado depois que A foi **tratado**, a ordem entre os dois está fixa, e metade das possibilidades cai. Uma fila única, lida por um só leitor, fixa todas. Cada garantia de ordem tem custo, que é assunto de [aula:chave] e de [aula:canal].

Na linguagem estudada por Reniers, esse é exatamente o significado do desenho: uma figura representa o **conjunto** das ordens que respeitam duas regras, a sequência dentro de cada parte e a saída antes da chegada [@reniers1999, p. 22]. O diagrama de contêineres não chega lá, porque não mostra sequência. Mas ele avisa onde procurar. Conte as setas tracejadas que saem de uma mesma peça. Se são três, alguém precisa ter pensado em seis ordens, ou em por que a ordem não importa.

## A idade do dado sobe como um dente de serra
Para a carga, a pergunta muda de "quanto espero?" para "de quando é isto?". A teoria das redes chama essa medida de **idade da informação**: o tempo passado desde que o dado mais novo que chegou foi gerado. Entre uma chegada e outra, a idade cresce um segundo por segundo. Na chegada, cai. O desenho no tempo é um dente de serra [@yates2021, p. 2].

```svg alt="Gráfico em dente de serra: a idade sobe até 24 horas e 15 minutos e cai a 15 minutos a cada carga. A média é 12 horas e 15 minutos. Nina abre às 17h e vê um dado de 15 horas" legenda="A linha amarela sobe uma hora por hora e cai quando a carga chega. Encurtar o processamento baixa pouco a serra. Rodar mais vezes corta os dentes pela metade."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="20" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">idade do dado, em horas</text><path d="M56 44V212H384" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M56.0 80.0L68.0 66.5L68.0 210.5L196.0 66.5L196.0 210.5L324.0 66.5L324.0 210.5L376.0 152.0" stroke="#facc15" stroke-width="3" fill="none"/><path d="M56 138.5H384" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="20" y="288" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">tracejado: média, 12h15</text><circle cx="146.7" cy="122.0" r="6" fill="#fb8b8b"/><text x="380" y="288" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">ponto: Nina, 15 h</text><text x="48" y="217.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="48" y="145.0" font-size="15" text-anchor="end" fill="#a9b7c6">12</text><text x="48" y="73.0" font-size="15" text-anchor="end" fill="#a9b7c6">24</text><text x="76.0" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">2h15</text><text x="196.0" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">2h15</text><text x="324.0" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">2h15</text><text x="220" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">três noites de carga</text></svg>
```

Seja $T$ o intervalo entre cargas e $d$ o tempo entre a fotografia dos dados e o momento em que aparecem para quem lê. Logo depois da chegada, a idade é $d$. Logo antes da próxima, é $T + d$. Como ela sobe em linha reta, a média para quem abre o relatório em um momento qualquer é

$$ \bar{\Delta} = \frac{d + (T + d)}{2} = \frac{T}{2} + d $$

No relatório da floricultura, $T$ é 24 horas e $d$ são os 15 minutos do processamento. A idade vai de 15 minutos a 24 horas e 15 minutos, com média de 12 horas e 15 minutos. Às 17h, são 15 horas, como na primeira passada.

A fórmula mostra dois botões, e o desempate entre eles. Reduzir o processamento de 15 para 5 minutos tira 10 minutos da média. Rodar duas vezes por dia tira 6 horas. Quem quer dado mais novo mexe primeiro no **intervalo**. Quando o intervalo fica tão curto que as cargas quase se encostam, a conversa passa a ser sobre lote ou fluxo, e está em [aula:lote].

Para o evento, a idade é o tempo na fila mais o de tratar. Em um dia comum, são segundos. Em um dia de fila cheia, pode ser uma hora, e nenhum traço mostra isso. A relação entre fila, chegada e espera está em [aula:little].

# linhas
## O que escrever em cada tipo de seta
Um traço diferente separa os tipos. Ele não diz o resto. Cada tipo tem uma pergunta que só o texto responde.

| Tipo | Na seta, sempre | Quando a decisão depende disso |
|---|---|---|
| Chamada | Verbo e protocolo: "autoriza cartão [HTTPS]" | Limite de tempo e o que acontece quando ele estoura |
| Evento | O fato, no passado, e por onde passa: "PedidoPago [fila de entregas]" | Atraso aceito, e por quanto tempo o aviso fica guardado |
| Carga | O conjunto e o ritmo: "vendas do dia, toda noite às 2h" | Até que horas precisa terminar, e o que o leitor vê se falhar |

A coluna da direita não cabe em todas as setas, e nem deve. Ponha-a só nas duas ou três que alguém vai discutir. O resto mora na descrição da peça ou no contrato dela.

O guia do C4 pede três coisas que já resolvem metade: toda linha com rótulo, em um só sentido, e protocolo entre contêineres [@c4notacao]. O ritmo da carga e o limite da chamada são acréscimo desta aula.

**Resposta não ganha seta.** Uma chamada já promete resposta. Desenhar a volta dobra o número de linhas e sugere que Pagamentos procura a Loja por conta própria. Se a volta acontece mais tarde, por outro caminho, aí sim ela é outra seta, com outro tipo.

## A floricultura em uma tabela, pronta para virar desenho
A folha de Jorge, refeita, cabe em seis linhas. É esta lista que se revisa. O desenho sai dela.

| De | Para | Tipo | O que se escreve na seta | Nota ao lado |
|---|---|---|---|---|
| Site | Loja | Chamada | envia pedido [HTTPS] | A pessoa espera |
| Loja | Pagamentos | Chamada | autoriza cartão [HTTPS] | Limite de 2 s; se estourar, "tente de novo" |
| Loja | Fila de entregas | Evento | PedidoPago | Cabe um dia inteiro de avisos |
| Entregas | Fila de entregas | Evento | consome PedidoPago | Atraso aceito: 1 minuto |
| Relatórios | Banco da Loja | Carga | lê as vendas do dia, às 2h | Pronta até 3h |
| Nina | Relatórios | Chamada | consulta vendas [HTTPS] | A tela mostra "dados até 2h" |

Os limites da última coluna são inventados para o caso. Três escolhas pedem explicação.

**A quinta linha mudou de sentido.** Na primeira passada, a seta ia da Loja para Relatórios. Aqui, Relatórios busca. As duas formas existem no mundo, e a diferença importa: quem inicia é quem precisa da credencial e quem percebe a falha. Descubra qual é a sua antes de desenhar.

**A quarta linha sai de Entregas.** Ela é quem procura a fila. Pela regra de que a seta sai de quem inicia, a ponta fica na fila. Se a sua equipe prefere mostrar o caminho do dado, inverta, e diga isso na legenda. As duas convenções são aceitas pelo guia, desde que o texto combine com a ponta [@c4faqdiag].

**Nina entrou.** Uma pessoa que consulta um relatório faz uma chamada como qualquer outra. Sem ela, a carga parece não ter leitor, e ninguém pergunta se o dado de ontem serve.

## A fila no meio esconde quem fala com quem
Chegou a hora de pôr a fila no desenho, e a primeira ideia costuma ser ruim. A equipe desenha uma caixa grande no centro, "Mensageria", e liga todo mundo a ela.

O autor do C4 examina esse desenho e o considera incorreto como modelo. Ele até descreve algo verdadeiro: as mensagens passam mesmo por ali. Mas, com todas as setas chegando ao centro, some o que mais importa, que é o acoplamento entre quem produz e quem consome. A sugestão dele é pensar em **cada fila e cada tópico** como um lugar que guarda dados. Cada um vira um contêiner, e o servidor de mensagens fica para o desenho de implantação [@c4filas].

```svg alt="Em cima, Loja e Site ligados a uma caixa Mensageria, ligada a Entregas e Avisos. Embaixo, Loja liga-se a Entregas pela fila pagos, e Site a Avisos pela fila visitas" legenda="Tente dizer, só pela figura de cima, se Entregas depende do Site. Não dá. Embaixo dá. As setas mostram o caminho do aviso."
<svg viewBox="0 0 400 346" font-family="system-ui"><rect width="400" height="346" fill="#0f1419"/><text x="16" y="24" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">o cubo: quem fala com quem?</text><rect x="12" y="38" width="84" height="40" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="54" y="63" font-size="15" text-anchor="middle" fill="#e6edf3">Loja</text><rect x="12" y="98" width="84" height="40" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="54" y="123" font-size="15" text-anchor="middle" fill="#e6edf3">Site</text><rect x="150" y="62" width="100" height="52" rx="8" fill="#232c38" stroke="#94a3b8" stroke-width="2"/><text x="200" y="93" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Mensageria</text><rect x="296" y="38" width="92" height="40" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="342" y="63" font-size="15" text-anchor="middle" fill="#e6edf3">Entregas</text><rect x="296" y="98" width="92" height="40" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="342" y="123" font-size="15" text-anchor="middle" fill="#e6edf3">Avisos</text><path d="M98 58L138.7 74.3" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M148 78L136.5 79.9L140.9 68.7z" fill="#2dd4bf"/><path d="M98 118L138.7 101.7" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M148 98L140.9 107.3L136.5 96.1z" fill="#2dd4bf"/><path d="M252 78L285.0 62.3" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M294 58L287.6 67.7L282.4 56.9z" fill="#2dd4bf"/><path d="M252 98L285.0 113.7" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M294 118L282.4 119.1L287.6 108.3z" fill="#2dd4bf"/><text x="16" y="180" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">cada fila com nome</text><rect x="12" y="196" width="84" height="44" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="54" y="223" font-size="15" text-anchor="middle" fill="#e6edf3">Loja</text><path d="M152 202v32a48.0 9 0 0 0 96 0v-32" fill="#173a30" stroke="#34d399" stroke-width="2"/><ellipse cx="200.0" cy="202" rx="48.0" ry="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="228" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">pagos</text><rect x="296" y="196" width="92" height="44" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="342" y="223" font-size="15" text-anchor="middle" fill="#e6edf3">Entregas</text><path d="M98 218L140.0 218.0" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M150 218L140.0 224.0L140.0 212.0z" fill="#2dd4bf"/><path d="M250 218L284.0 218.0" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M294 218L284.0 224.0L284.0 212.0z" fill="#2dd4bf"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M98 218H286"/></circle><rect x="12" y="262" width="84" height="44" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="54" y="289" font-size="15" text-anchor="middle" fill="#e6edf3">Site</text><path d="M152 268v32a48.0 9 0 0 0 96 0v-32" fill="#173a30" stroke="#34d399" stroke-width="2"/><ellipse cx="200.0" cy="268" rx="48.0" ry="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="294" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">visitas</text><rect x="296" y="262" width="92" height="44" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="342" y="289" font-size="15" text-anchor="middle" fill="#e6edf3">Avisos</text><path d="M98 284L140.0 284.0" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M150 284L140.0 290.0L140.0 278.0z" fill="#2dd4bf"/><path d="M250 284L284.0 284.0" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M294 284L284.0 290.0L284.0 278.0z" fill="#2dd4bf"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M98 284H286"/></circle><text x="200" y="335" font-size="15" text-anchor="middle" fill="#a9b7c6">tracejado: evento, ninguém espera</text></svg>
```

Quanto some, exatamente? Dá para contar. Suponha emissores e leitores ligados a uma caixa central, e que todo emissor tenha ao menos um leitor e todo leitor ao menos um emissor. Quantas histórias diferentes cabem no mesmo desenho?

```python rodar
from itertools import product


def historias(emissores, leitores):
    total = 0
    for casas in product((0, 1), repeat=emissores * leitores):
        linhas = [casas[i * leitores : (i + 1) * leitores] for i in range(emissores)]
        ninguem_mudo = all(any(linha) for linha in linhas)
        ninguem_surdo = all(any(col) for col in zip(*linhas))
        total += ninguem_mudo and ninguem_surdo
    return total


for n in (1, 2, 3):
    print(f"{n} de cada lado: {2 * n} setas no cubo,", "histórias possíveis:", historias(n, n))
```

Com dois emissores e dois leitores, a figura do cubo é compatível com 7 sistemas diferentes. Com três de cada lado, com 265. As seis setas são as mesmas em todos. A pergunta "se eu mudar o formato do aviso da Loja, quem quebra?" precisa ser respondida em 265 mundos diferentes, e o desenho não diz qual é o seu.

::: demonstracao Por que são 7 com dois de cada lado
Uma história é uma escolha de quais dos 4 pares emissor-leitor existem. São $2^4 = 16$ escolhas. Retire as que deixam um emissor sem leitor: fixado o emissor, sobram $2^2 = 4$ escolhas; são dois emissores, 8 no total, e a escolha vazia foi contada duas vezes, o que dá 7. O mesmo vale para leitores sem emissor: 7. Nas duas listas ao mesmo tempo estão as escolhas com ao menos um emissor mudo e ao menos um leitor surdo: a vazia e as que têm um único par, 5 ao todo. Pela inclusão e exclusão, as inválidas são $7 + 7 - 5 = 9$, e $16 - 9 = 7$. $\blacksquare$
:::

## Duas formas corretas, e quando usar cada uma
O guia aceita duas saídas e diz que nenhuma é melhor: contam a mesma história de jeitos diferentes [@c4filas]. A escolha é sobre o que você quer que alguém pergunte. Os critérios abaixo são desta aula.

| Forma | Mostra bem | Esconde | Use quando |
|---|---|---|---|
| Fila como caixa | Que há algo guardado, com dono e tamanho | Alonga o caminho entre as duas pontas | O tempo na fila, o dono ou o acúmulo estão em discussão |
| Nome da fila na seta: "PedidoPago, via fila de entregas" | Quem fala com quem | Que há uma peça a operar | A conversa é sobre dependência entre equipes |

Para o tópico, em que muitos podem assinar, o guia mostra uma variação: virar a ponta das setas dos assinantes, para que apontem **para** o tópico. O desenho passa a dizer "Entregas assina PedidoPago" em vez de "o tópico envia para Entregas" [@c4filas]. A vantagem é que a seta sai de quem escolheu depender. A escolha entre fila e tópico está em [aula:canal].

**De quem é a fila?** O guia deixa a pergunta para quem trata cada serviço como um sistema separado: a definição do formato e a operação são de quem envia, de quem recebe ou de um terceiro? A resposta muda o desenho, porque muda de que lado da borda a caixa fica [@c4filas]. Não existe resposta geral. Existe a obrigação de escrever uma. Fila sem dono é a que enche no feriado.

## O contrato descreve uma ponta; só o desenho junta as duas
Uma equipe pode perguntar por que desenhar, se já existe um contrato de mensagens. A resposta está na própria especificação do AsyncAPI, um formato aberto para descrever aplicações que trocam mensagens.

O documento descreve o que **uma** aplicação faz: que canais ela lê e em quais escreve. O texto diz que não supõe arquitetura nenhuma e desaconselha deduzir o documento de quem recebe a partir do de quem envia, ou o contrário [@asyncapi2024]. Cada arquivo é meia seta.

O papel do desenho é unir as metades. E as metades permitem conferi-lo: para cada seta de evento, procure um documento que diga "envio neste canal" e outro que diga "leio deste canal". Canal com quem envia e sem quem lê é trabalho jogado fora, ou uma peça que ninguém desenhou. Canal com quem lê e sem quem envia é uma espera sem fim. Como o formato do aviso muda sem quebrar quem lê está em [aula:schemareg].

## Quando a volta vem por outro caminho
Clarice quer ver o horário da entrega. Uma saída comum é um pedido que devolve "recebi" na hora e o resultado depois. São três desenhos possíveis, e os três são assíncronos só pela metade.

| Desenho | Setas | Quem ainda espera |
|---|---|---|
| Pergunta de tempos em tempos | Uma chamada para pedir, várias para perguntar "já ficou pronto?" | Clarice, com a tela atualizando |
| Aviso de volta | Uma chamada para pedir, um evento de Entregas para a Loja | Clarice, até o aviso chegar à tela |
| Mensagem mais tarde | Um evento de ida, um e-mail ou notificação de volta | Ninguém olha para a tela |

A norma do HTTP tem uma resposta própria para o começo dos dois primeiros: o código 202 diz que o pedido foi aceito e ainda não foi concluído. Ela avisa que o pedido pode acabar **não** sendo atendido, e que o HTTP não tem como reenviar um código de resultado depois. A resposta é, de propósito, sem compromisso [@rfc9110, seção 15.3.3].

No desenho, portanto, o 202 não transforma a seta em evento. Ele a **parte em duas**: uma chamada curta, "registra pedido de rota", e outra seta, de tipo próprio, pela qual o resultado chega. Quem desenha só a primeira promete algo que ninguém entrega. As formas de fazer o resultado chegar à tela estão em [aula:polling] e [aula:webhook].

::: exemplo O teste do "e depois?"
Leia a seta em voz alta e pergunte "e depois?". "A Loja pede a rota, e Entregas responde que recebeu." E depois? "Depois a rota fica pronta." E como a Loja fica sabendo? Se ninguém responde, falta uma seta.
:::

## Uma fila com regras publicadas: as transferências entre bancos
Quer ver uma seta com todas as respostas escritas? Existe uma, e ela está em norma. O Sistema de Transferência de Reservas, o STR, é o sistema do Banco Central do Brasil em que instituições transferem fundos entre si. O regulamento foi aprovado pela Resolução BCB nº 105, de 2021 [@bcb105].

Uma instituição envia uma ordem. O que ela recebe de volta, e quando a transferência vale? O texto separa os dois momentos com cuidado.

| Pergunta sobre a seta | O que o regulamento responde |
|---|---|
| O que o primeiro retorno garante? | Um aviso de recebimento vale como protocolo de que a ordem chegou, com hora e identificador (art. 49). Chegar no horário assegura o processamento, e não o atendimento (art. 50) |
| Quando está feito? | Quando os saldos das contas mudam nos registros do Banco Central. A partir daí é irrevogável (art. 54) |
| E se não houver saldo? | A ordem vai para uma fila de espera (art. 52 e 56) |
| Em que ordem a fila anda? | Pelo nível de preferência e, no empate, pela chegada (art. 57). Uma rotina de otimização pode mudar isso (art. 59) |
| E se o dia acabar? | O que ficou na fila é rejeitado em horários definidos (art. 61) |
| Vale para todo mundo? | Não. Certas ordens, como as de câmaras de compensação, não esperam: sem saldo, são rejeitadas na hora (art. 56) |

É a mesma distinção do código 202, com consequência em dinheiro: **recebido não é feito**. Quem desenha a seta "transfere fundos" com uma linha só apaga a diferença que o regulamento gastou artigos para proteger.

A última linha traz outra lição. A mesma porta de entrada tem duas promessas, conforme quem envia. No desenho, são duas setas. Uma seta que "às vezes espera e às vezes é recusada" precisa dizer de quem é cada caso.

Lemos o texto vigente dos artigos 48 a 61 em 29 de dezembro de 2026. A tabela resume; para operar, use a norma e quem responde por ela na sua instituição. O caminho de um Pix, que usa outra infraestrutura, está em [aula:pixreal].

## Carga disfarçada de chamada, e o contrário
O tipo não está na tecnologia. Quatro disfarces aparecem com frequência.

**A chamada que é uma carga.** De hora em hora, Relatórios chama a Loja por HTTPS e pede "tudo o que mudou". O protocolo é o mesmo das chamadas. Mas ninguém espera aquela resposta para atender um cliente, e o dado envelhece entre uma volta e outra. É uma carga com intervalo de uma hora.

**A carga que é uma chamada.** Uma pessoa clica em "gerar relatório" e olha a barra de progresso. Por trás, roda um processo em lote. Para quem clicou, é uma chamada longa.

**O evento que é uma carga.** Uma vez por noite, um programa lê as vendas e publica 40 mil avisos na fila, um para cada pedido. A fila está ali, e o ritmo é de carga. Quem lê o desenho e vê "evento" espera avisos ao longo do dia. A fila, que nunca passou de dez itens, recebe 40 mil de uma vez.

**A cópia que ninguém chamou de seta.** Um programa lê o registro de mudanças do banco da Loja e leva cada mudança para outro lugar. É contínuo, como um evento, e a Loja nem sabe que acontece. Desenhe a seta saindo do banco, e não da aplicação. O funcionamento está em [aula:cdc].

O critério para todos: **pergunte ao relógio e à pessoa.** O que dispara a seta, um fato, um pedido ou um horário? E quem fica parado até ela terminar?

## Do registro de execução ao tipo da seta
Dá para conferir os tipos contra o que o sistema faz. O padrão aberto OpenTelemetry registra trechos de trabalho e classifica cada um. Entre as classes, há dois pares: `CLIENT` e `SERVER` para pedido e resposta, `PRODUCER` e `CONSUMER` para execução adiada [@otel2026]. É a distinção desta aula, escrita por outra comunidade e gravada a cada execução.

| O que o registro mostra | A seta deveria ser |
|---|---|
| `CLIENT` em uma peça, `SERVER` na outra | Chamada |
| `PRODUCER` em uma peça, `CONSUMER` na outra | Evento |
| Começo sempre na mesma hora, sem pedido que o cause | Carga |

As duas primeiras linhas vêm da especificação. A terceira é uma pista desta aula, porque o padrão não tem uma classe para "de hora marcada".

Há armadilhas. Nas regras para mensageria, enviar uma mensagem pode ser classificado como `CLIENT` em certos casos, já que o programa de fato espera o servidor da fila aceitar [@otelmsg2026]. Quem lê sem saber disso desenha "Loja chama a fila" e conclui que a venda depende de Entregas. As regras dessa parte ainda estavam marcadas como em desenvolvimento em dezembro de 2026.

O registro também é incompleto. No estudo da Meta, muitos caminhos terminavam antes do fim, por limite de coleta, por registros perdidos ou por serviços sem instrumentação. A maioria não podia ser reconstruída, e os mais profundos sofriam mais [@huye2023, p. 426]. **A falta de uma seta no registro não prova que ela não existe.** Prova a existência da que apareceu.

## A legenda que cabe em qualquer folha
Tudo isso termina em quatro linhas no canto do desenho. Uma versão que funciona impressa, em preto e branco:

| Traço | Palavra na seta | Significa |
|---|---|---|
| Linha cheia | verbo e protocolo | Quem está na ponta de trás espera a resposta |
| Linha tracejada | "avisa", e o nome da fila | Ninguém espera; pode chegar depois e pode chegar repetido |
| Linha dupla | conjunto e horário | Vai em lote; entre um lote e outro, o dado envelhece |
| Todas | | A seta sai de quem inicia |

A palavra e o traço dizem a mesma coisa duas vezes, de propósito. Se um se perde na impressão, na projeção ou na vista cansada, o outro fica.

E limite os tipos a três. Cada tipo novo pede que a pessoa guarde mais um código na cabeça enquanto lê. Se surgir um quarto, pergunte se ele muda uma decisão. "Fluxo de vídeo" pode merecer traço próprio em uma empresa de vídeo. Na floricultura, não.

# quebre
## O aviso que não podia parar ninguém, e parou
A melhor lição sobre setas assíncronas vem de um relatório público da Amazon Web Services, sobre 25 de novembro de 2020. Conte primeiro o desenho, como qualquer pessoa o teria feito.

O serviço Cognito cuida do login de aplicativos. Ele usava outro serviço, o Kinesis, para recolher informações sobre o uso da própria API. Era um dado útil para operar, e nada mais. O envio era **no melhor esforço**: se desse, bem; se não, paciência. Os servidores guardavam os dados em uma área local, para aguentar atrasos ou paradas curtas do Kinesis [@aws2020].

No diagrama, é uma linha tracejada. Ninguém espera por ela.

Naquela manhã, o Kinesis parou de responder direito, e assim ficou por horas. A área local foi enchendo. Um defeito antigo no código, que nunca tinha aparecido, fez os servidores do Cognito **ficarem parados esperando espaço** na área cheia. Pessoas de fora deixaram de conseguir entrar em aplicativos [@aws2020].

```svg alt="Em cima, Cognito envia para uma área local com folga, que o Kinesis lê, e a seta é tracejada. Embaixo, o Kinesis está fora, a área está cheia e a seta do Cognito virou linha cheia" legenda="Compare a primeira seta nos dois quadros. Ninguém mudou o desenho; o enchimento mudou o tipo. Figura desta aula, a partir do relatório da AWS; o número de blocos é ilustrativo."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="16" y="28" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">dia comum: o login segue</text><rect x="12" y="50" width="92" height="56" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="58" y="75" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Cognito</text><text x="58" y="95" font-size="15" text-anchor="middle" fill="#e6edf3">login</text><rect x="150" y="50" width="104" height="56" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="156" y="58" width="12" height="40" rx="2" fill="#34d399"/><rect x="172" y="58" width="12" height="40" rx="2" fill="#34d399"/><text x="202" y="126" font-size="15" text-anchor="middle" fill="#a9b7c6">área local, com folga</text><rect x="300" y="50" width="88" height="56" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="344" y="75" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Kinesis</text><text x="344" y="95" font-size="15" text-anchor="middle" fill="#e6edf3">lê</text><path d="M106 78L138.0 78.0" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M148 78L138.0 84.0L138.0 72.0z" fill="#2dd4bf"/><path d="M256 78L288.0 78.0" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M298 78L288.0 84.0L288.0 72.0z" fill="#2dd4bf"/><text x="16" y="182" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">25/11/2020: o login espera</text><rect x="12" y="204" width="92" height="56" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="58" y="229" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Cognito</text><text x="58" y="249" font-size="15" text-anchor="middle" fill="#e6edf3">login</text><rect x="150" y="204" width="104" height="56" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="156" y="212" width="12" height="40" rx="2" fill="#fb8b8b"/><rect x="172" y="212" width="12" height="40" rx="2" fill="#fb8b8b"/><rect x="188" y="212" width="12" height="40" rx="2" fill="#fb8b8b"/><rect x="204" y="212" width="12" height="40" rx="2" fill="#fb8b8b"/><rect x="220" y="212" width="12" height="40" rx="2" fill="#fb8b8b"/><rect x="236" y="212" width="12" height="40" rx="2" fill="#fb8b8b"/><text x="202" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">área local, cheia</text><rect x="300" y="204" width="88" height="56" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="344" y="229" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Kinesis</text><text x="344" y="249" font-size="15" text-anchor="middle" fill="#e6edf3">fora</text><path d="M106 232L138.0 232.0" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M148 232L138.0 238.0L138.0 226.0z" fill="#fb8b8b"/><path d="M262 218l28 28m0 -28l-28 28" stroke="#fb8b8b" stroke-width="4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M106 78H290"/></circle><text x="200" y="320" font-size="15" text-anchor="middle" fill="#e6edf3">tracejada: segue. cheia: espera</text></svg>
```

A equipe primeiro aumentou a capacidade, para ter mais área onde guardar. Ajudou no começo, e por volta das 7h os erros subiram muito. A correção de verdade foi reduzir a dependência do Kinesis: a mudança começou a ser aplicada às 10h15, e o serviço voltou ao normal às 14h18, no horário do Pacífico [@aws2020].

No mesmo dia, algo parecido aconteceu em outra peça. A execução de funções no Lambda exigia publicar medidas no CloudWatch, que por sua vez dependia do Kinesis. Os agentes guardavam as medidas localmente. A partir das 6h15, o acúmulo passou a disputar memória com as próprias funções, e os erros subiram [@aws2020].

Duas equipes, dois códigos, a mesma forma. **Uma linha tracejada é tracejada até o lugar que guarda encher.** Depois disso, alguém decide o que acontece. Se ninguém decidiu, o código decide.

## Quatro finais para uma fila cheia
Quando não há mais onde guardar, só existem quatro caminhos. Todos têm preço, e um deles transforma o evento em chamada.

| O que fazer | O que acontece com quem envia | O que se perde |
|---|---|---|
| Esperar abrir espaço | Fica parado: o evento virou chamada | O tempo de quem pediu |
| Jogar fora o mais novo ou o mais velho | Segue | Avisos, em silêncio |
| Guardar em outro lugar maior | Segue, até esse encher | Dinheiro e simplicidade |
| Recusar o trabalho que geraria o aviso | Devolve erro a quem pediu | A venda |

Para medir uso da API, jogar fora era aceitável: o próprio relatório diz que o dado era de melhor esforço. Para "pedido pago", não é. Cada seta tracejada importante merece uma linha na descrição: "se a fila encher, o pedido é recusado", ou "se encher, guarda no banco da Loja".

Quanto tempo até encher? Se cabem $M$ avisos, chegam $\lambda$ por segundo e ninguém lê, a resposta é $M / \lambda$. Com 10 mil lugares e 5 avisos por segundo, são 2 mil segundos, pouco mais de meia hora. Compare esse número com a parada mais longa que o destino já teve. Se a parada foi maior, a sua seta tracejada tem prazo de validade. O que fazer para a fila não crescer sem limite está em [aula:pressao].

O caso também mostra o que o teste comum não pega. Uma parada curta passa, porque a área local dá conta. É preciso deixar o destino fora **por mais tempo que $M / \lambda$**, em ambiente de teste, e ver quem trava.

::: limite O que não sabemos sobre o caso
O relatório é da própria empresa, escrito dias depois. Ele não publica o código nem o desenho que a equipe usava. Não sabemos se havia um diagrama, nem se alguém tinha perguntado pela área cheia. Dizer que "uma legenda teria evitado" seria inventar. O que o caso sustenta é mais estreito: um envio pensado como sem espera pode passar a segurar quem envia.
:::

## O que confunde quem trabalha com eventos
Rodrigo Laigner e colegas, de universidades da Dinamarca, do Brasil e dos Estados Unidos, analisaram 628 perguntas públicas de quem desenvolve microsserviços com eventos. Entre os problemas aparecem avisos grandes demais, formatos que mudam, ordem, repetição e a dificuldade de acompanhar um aviso pelo caminho [@laigner2024, p. 1].

Dois achados tocam direto o desenho. O primeiro: nas perguntas sobre observar o sistema, quase 90% eram sobre **seguir o fluxo de avisos** entre os serviços [@laigner2024, p. 31]. Uma pessoa pergunta como ter uma visão de ponta a ponta, de quem produz a quem consome [@laigner2024, p. 30]. É o desenho que ninguém fez.

O segundo é uma história curta. Uma pessoa conta que só sabe se o pagamento foi processado quando chega um aviso de volta. Como ele às vezes não chega, ela criou uma nova tentativa depois de um tempo. A tentativa trouxe pagamentos repetidos, e ela teve de tratar isso também [@laigner2024, p. 23-24]. Leia com as definições desta aula: o sistema **precisava da resposta para continuar**. Era uma chamada, construída com dois avisos. O desenho com duas linhas tracejadas teria escondido isso; a pergunta "quem espera?" teria mostrado.

O estudo olha perguntas em um site. Quem tem problema pergunta, quem não tem não aparece. Ele mostra **quais** dificuldades existem, e não com que frequência os sistemas com eventos vão mal.

No Brasil, Pedro Felipe Santos Magalhães tratou de outro lado do mesmo problema, em trabalho defendido na PUC-Rio: com filas entre os serviços, fica difícil repetir um cenário de teste, porque a ordem dos avisos varia. Ele propõe uma biblioteca que garante a ordem dentro do teste [@magalhaes2023]. Do trabalho, lemos o resumo. A ligação com o desenho é nossa: cada seta tracejada multiplica as ordens possíveis, e quem lê a folha deveria poder contar quantas são.

## Dois defeitos que se enxergam só pela forma
Algumas falhas têm um retrato. Quem aprende a forma acha o problema antes de ler o código. As duas formas abaixo são leitura desta aula.

**A forquilha.** De uma peça saem duas setas de escrita: uma cheia para o banco, outra tracejada para a fila. Cada uma está certa. Juntas, perguntam o que acontece se a primeira der certo e a segunda não. A resposta padrão é ruim: o pedido existe, e o mundo não sabe. Sempre que vir a forquilha, procure ao lado uma nota do tipo "o aviso sai do banco". O problema tem aula própria, [aula:duplaescrita], e a saída mais comum também, [aula:outbox].

**A roda.** A avisa B, B avisa C, C avisa A. Com chamadas, uma roda dessas costuma travar logo, e alguém percebe. Com eventos, ninguém fica parado, e ela pode girar para sempre. Um aviso de "cliente atualizado" faz B atualizar o próprio cadastro, que avisa C, que avisa A, que atualiza de novo. A fila enche de avisos sobre nada.

A roda não é proibida. Entregas avisa a Loja que a rota ficou pronta, e a Loja tinha avisado Entregas que o pedido foi pago: é uma roda e está ótima, porque os fatos são diferentes e a história termina. Diante de uma, faça uma pergunta: **o que faz isto parar?** Se a resposta for "o segundo aviso só sai quando algo mudou de verdade", escreva na seta. Quando a sequência inteira precisa de volta, com cada passo desfazendo o anterior, o assunto é [aula:saga].

## A carga que falhou calada
O livro de confiabilidade do Google descreve os problemas de processos que rodam de tempos em tempos. O costume é recolher medidas durante a execução e publicá-las só no fim. Se o processo morre no meio, não sobra medida nenhuma [@dennison2016]. O texto cita também o efeito manada: muitos trabalhadores começam no mesmo instante e afogam os servidores que dividem [@dennison2016].

Na floricultura, isso tem uma cara conhecida. A carga das 2h falha na terça. Na própria terça, às 9h, Nina abre o relatório e vê números. Eles parecem bons. Pararam na carga de segunda. Nada na tela diz isso.

Três frases no desenho e na tela resolvem mais que qualquer traço:

- na seta: "toda noite às 2h, pronta até 3h";
- no relatório: "dados até 2h de segunda-feira";
- na lista do plantão: quem é avisado se às 3h não terminou.

O efeito manada também se lê no desenho, se o horário estiver escrito. Cinco setas de carga, de cinco sistemas, todas "às 2h", chegando ao mesmo banco, são um pico marcado no calendário. Com traços iguais e sem horário, ninguém vê.

## A mesma folha em duas ferramentas
Jorge desenha em Structurizr e não configura nada. Sai tudo tracejado, porque é o padrão da ferramenta [@structurizr2026]. Ele se incomoda e muda só as chamadas para linha cheia. Perfeito. No mês seguinte, outra pessoa acrescenta uma chamada nova e esquece a configuração. Ela nasce tracejada. **O padrão da ferramenta acabou de mentir por ela.**

O problema tem conserto na raiz. Escolha como padrão o tipo que **não pode** ser lido como outra coisa: uma cor de alerta, com a palavra "tipo?". Assim, uma seta sem classificação aparece como sem classificação. Só ganha traço normal quem foi classificada.

Em C4-PlantUML, outra ferramenta comum, o tracejado é um estilo que se associa a uma etiqueta: a pessoa cria a etiqueta, escolhe a linha, e o programa a aplica a toda relação marcada [@c4plantuml2026]. O caminho serve para as duas ferramentas. A equipe não pinta setas; ela **marca o tipo**, e o traço vem da marca. Trocar a convenção depois é mudar uma linha.

## Trocar o traço não troca o sistema
Existe um uso desonesto da linha tracejada, quase sempre sem intenção. A revisão pede "menos acoplamento". Alguém troca a seta cheia por uma tracejada, com uma fila no meio, e o desenho passa.

Confira se a promessa mudou mesmo, com três perguntas.

1. **A Loja ainda precisa de algo que só Entregas sabe?** Se a tela continua exigindo o horário, a dependência continua. Ela só ficou mais longa e mais difícil de ver.
2. **Quem envia conhece o formato que o outro espera?** Se cada mudança em Entregas obriga a mudar o aviso, as duas continuam presas pelo conteúdo.
3. **Alguém cuida da fila?** Se não, a Loja trocou uma dependência que tem dono por outra que não tem.

A fila separa as duas no **tempo**. Não separa no assunto, nem no formato. O que exatamente ela desacopla, e o que deixa preso, está em [aula:canal].

O caminho contrário também merece respeito. Um time que troca um evento por uma chamada não está voltando no tempo. Se a resposta é necessária, a chamada diz a verdade, e a verdade no desenho é o que permite pôr limite, plano de falha e dono. Um evento usado para fingir que ninguém espera é pior que uma chamada assumida.

## O tracejado que tira de alguém o direito de dizer não
Há uma troca de traço que muda o sistema de verdade, e muda também quem manda. A cena é composta e fictícia, com números inventados.

Em um laticínio, a Produção termina um lote de queijo e pede à Qualidade: "posso liberar?". No desenho, linha cheia. O caminhão espera. Haroldo, da Produção, está cansado disso e propõe: "a gente avisa que o lote está pronto, e a Qualidade olha quando puder". Linha tracejada. A equipe de sistemas gosta: menos espera, peças mais soltas. Caíque redesenha em dez minutos.

Filomena, responsável pela Qualidade, olha a folha e diz: "então eu fico sabendo". Ninguém repara no verbo.

São 48 lotes por dia, em 22 dias. Um em cada 60 é reprovado, uns 18 por mês. A análise leva 50 minutos, e o caminhão carrega e sai em 30.

| | Pergunta (chamada) | Aviso (evento) |
|---|---|---|
| Quem espera | O caminhão, 50 minutos | Ninguém |
| Lote ruim | Fica na doca | Está na estrada há 20 minutos |
| O "não" da Qualidade | Impede | Manda voltar |
| Quem precisa provar | Quem quer liberar | Quem quer parar |

A última linha é a que faltou dizer em voz alta. **Chamada dá ao outro lado a chance de recusar. Evento comunica um fato consumado.** Os 18 lotes ruins sairiam todos os meses, e Filomena passaria de quem decide a quem reclama. O nome dela, porém, continuaria assinando o laudo.

### Dois pedidos legítimos na mesma linha
Haroldo não quer vender queijo ruim. Ele paga multa por atraso, e os motoristas descontam nele o tempo parado. Dos 1.056 lotes do mês, mais de mil estão bons e esperam do mesmo jeito. Filomena não quer segurar caminhão. Ela tem duas pessoas por turno e sabe que, com o lote já na estrada, a conversa muda para "você tem certeza mesmo?". Caíque queria uma folha melhor, e ninguém lhe disse que aquela seta era uma assinatura.

A equipe pergunta então o que cada parte da espera protege, e parte a seta em duas:

1. **Evento:** "lote pronto" avisa a doca, que já carrega.
2. **Chamada:** "pode sair?" continua com a Qualidade, e o portão só abre com a resposta.

O caminhão carrega enquanto a análise corre. A espera cai de 50 para 20 minutos. O preço tem nome: uns 18 caminhões por mês serão descarregados, trabalho pesado, para a equipe da doca, que não estava na reunião. Haroldo aceita pagar essas horas do orçamento dele. Filomena aceita medir se os 20 minutos podem encolher. Os dois assinam embaixo do desenho.

::: exercicio Ache a assinatura escondida
Em cada troca de chamada por evento, diga se alguém perde o poder de recusar e o que você proporia: (a) o site deixa de esperar a confirmação do e-mail de boas-vindas; (b) Compras passa a **avisar** o Jurídico dos contratos assinados, em vez de perguntar antes; (c) o hospital passa a avisar a farmácia da receita e libera a dose do armário no mesmo instante. Escolha uma e escreva a frase que levaria a quem perde.
:::
::: solucao
(a) Ninguém recusava: é melhora limpa. (b) O Jurídico perde o veto. Uma saída é separar por risco: contrato no modelo padrão vira aviso, e cláusula nova continua sendo pergunta. (c) A farmácia deixa de barrar dose errada antes do uso. Se a urgência exige, liste quais remédios seguem sem conferência prévia e quem aceitou isso, com nome da área clínica. Frase para o Jurídico: "com este desenho, vocês passam a saber depois de assinado. Em quais contratos isso é aceitável, e em quais vocês precisam poder dizer não?".

**Correção, de 0 a 5.** Separa (a) dos outros dois (1). Diz o que muda de "impedir" para "reclamar" em (b) e em (c) (2). Propõe repartir a seta em vez de só aceitar ou recusar (1). A frase pergunta e não comunica (1).
:::

### Ter o direito de parar é suficiente?
Um estudo de campo põe um grão de areia nessa história bonita. Jop Havinga, Kym Bancroft e Andrew Rae passaram três meses com uma empresa de água para entender como as equipes decidem interromper um trabalho [@havinga2021, p. 5 do manuscrito]. Interrompiam muito, e sem drama: em mais da metade dos dias observados houve ao menos um caso [@havinga2021, p. 11 do manuscrito]. O que tornava a parada comum era ter para quem **passar** o serviço. Procedimentos faziam as equipes pensar em parar e raramente as faziam parar. A conclusão contraria a receita de escrever "todos têm autoridade para interromper" e dar um treinamento: ajuda mais oferecer outro jeito de terminar a tarefa [@havinga2021, p. 15 do manuscrito].

É uma organização só, e o próprio artigo avisa que não sabe até onde os achados se estendem. Aplicado ao laticínio, ele diz que a linha cheia não salva Filomena se cada "não" virar uma crise. O portão precisa de um caminho para o lote recusado: uma câmara fria reservada e alguém que o busque. Esse caminho também é uma seta, e não estava em nenhum dos dois desenhos.

**Um degrau acima.** Quem é principal lê cada linha cheia que virou tracejada e pergunta "alguém podia recusar aqui?". Se podia, a mudança é de alçada, e vai para quem decide alçada, em [aula:alcada]. A diretora do laticínio cobra Haroldo por caminhão atrasado e nunca pergunta por lote devolvido. Com uma medida só, ela já tinha escolhido o tracejado meses antes de Caíque desenhá-lo.

## Quando não vale separar
Três situações em que a distinção atrapalha. A lista é desta aula.

- **O desenho de contexto, para quem não é da área.** Ali a pergunta é quem usa e com quem falamos. Três traços e uma legenda gastam a atenção de quem tem cinco minutos. A diferença entre os públicos é assunto de [aula:c4ctx] e de [aula:doisdesenhos].
- **Todas as setas são do mesmo tipo.** Uma frase embaixo do título resolve: "todas as setas são chamadas HTTPS".
- **A pergunta é sobre ordem e tempo.** O desenho de contêineres mostra tipos, e não sequência. Para "o que aconteceu entre o pedido e a confirmação?", use o dinâmico, em [aula:c4din].

E há um abuso mais sutil. Uma equipe quer defender a arquitetura orientada a eventos e desenha tudo tracejado, com setas leves que parecem não custar nada. O desenho está certo e faz propaganda. A fila a operar, a ordem a garantir e o dado que chega atrasado não aparecem no traço. Se você apresenta a escolha a quem vai pagar por ela, escreva o preço ao lado: três peças para vigiar, atraso de até um minuto, avisos que podem se repetir.

## Quem paga quando a seta não tem tipo
A pessoa que desenhou sabe o que quis dizer. O custo cai em quem não estava lá.

Cai no plantão, que lê a folha às três da manhã e precisa decidir se acorda outra equipe. Cai em quem atende o telefone e ouve que o relatório "está quebrado", quando ele só é de ontem. Cai em Nina, que faz uma pergunta certa diante de um desenho incompleto e ainda ouve que não entendeu.

Jorge acertou no momento em que parou de discutir e disse "do jeito que desenhei, você tem razão". Quando uma pessoa inteligente lê errado, **o defeito está na folha até prova em contrário**. Essa é uma regra de trabalho desta aula, e não um resultado de pesquisa.

# agora
## Vinte minutos para dar tipo às setas de uma folha que já existe
Pegue um desenho em uso. Leve alguém que atende o plantão. Os tempos são sugestão desta aula.

1. **Cinco minutos: "quem fica parado?".** Aponte cada seta e faça só essa pergunta. Marque C de chamada onde a resposta for alguém.
2. **Cinco minutos: "o que dispara?".** Nas que sobraram: um fato ou um horário? Marque E ou G, de evento ou de carga.
3. **Cinco minutos: "e se o destino sumir por duas horas?".** Nas marcadas E, descubra onde os avisos ficam e o que acontece quando esse lugar enche. Um "não sei" vale mais que uma resposta rápida.
4. **Cinco minutos: escreva.** Traço, palavra e, nas cargas, horário. Legenda no canto.

Guarde a lista dos "não sei". Ela costuma ser o melhor resultado da reunião.

## Exercícios
::: exercicio 1. Dê o tipo
Classifique e diga o que escreveria na seta. (a) Um aplicativo de ônibus pede a posição do veículo e mostra no mapa. (b) O ônibus manda a própria posição a cada 10 segundos, e ninguém confirma. (c) Um posto de saúde envia, às 18h, a planilha de vacinas do dia. (d) Uma catraca pergunta a um servidor se o cartão tem saldo e só então abre.
:::
::: solucao
(a) Chamada: a pessoa olha a tela até a resposta. "Pede posição [HTTPS]". (b) Evento, com ritmo próprio: cada posição é um fato, e quem envia não espera. "Informa posição, a cada 10 s". O ritmo vale ser escrito porque define a idade do dado. (c) Carga: "vacinas do dia, às 18h". (d) Chamada, e a mais delicada das quatro: há uma fila de gente atrás. Escreva o limite de tempo e o que a catraca faz quando ele estoura.
:::

::: exercicio 2. Faça a conta da espera
Uma pessoa pede um exame. O Portal chama Agenda (150 ms). Agenda chama, ao mesmo tempo, Convênio (800 ms) e Salas (100 ms), e depois avisa Lembretes por evento (2 s). Quanto a pessoa espera? Vale a pena tornar Salas mais rápida? E tirar Convênio do caminho?
:::
::: solucao
150 + máximo(800, 100) = 950 ms. O evento não entra. Acelerar Salas não muda nada: ela não está no caminho crítico. Tirar Convênio levaria a espera a 250 ms, mas só se a pessoa puder sair da tela sem saber se o convênio aprovou. Essa pergunta é do negócio, e não do desenho.
:::

::: exercicio 3. A fila barata
Entregas funciona 99,5% do tempo. A equipe pode usar uma fila própria, que ela estima em 99,0%, ou uma gerenciada, contratada com 99,9%. Com Loja e Pagamentos em 99%, calcule a fração de vendas certas (a) por chamada, (b) com a fila própria e (c) com a gerenciada. O que você conclui?
:::
::: solucao
(a) 0,99 × 0,99 × 0,995 = 97,52%. (b) 0,99 × 0,99 × 0,990 = 97,03%. (c) 0,99 × 0,99 × 0,999 = 97,91%.

A fila própria **piora** a venda em relação à chamada, porque é menos firme que o destino. A gerenciada ajuda. Duas ressalvas: o número do contrato é uma promessa, e não uma medida; e a fila traz outros ganhos, como deixar Entregas trabalhar no próprio ritmo, que esta conta não vê.
:::

::: exercicio 4. Idade média
Um painel de vagas de creche recebe uma carga às 6h e outra às 18h. O processamento leva 30 minutos. (a) Qual é a idade mínima, a máxima e a média do dado? (b) As famílias consultam quase todas entre 7h e 9h. A média do item (a) serve para elas? (c) Que horário você proporia?
:::
::: solucao
(a) Mínima de 0,5 hora, máxima de 12,5 horas, média de 6 + 0,5 = 6,5 horas.

(b) Não. A fórmula supõe consultas espalhadas por igual. Entre 7h e 9h, o dado das 6h tem de 1 a 3 horas, com média de 2.

(c) Para essas famílias, o horário atual já é bom. A conta serve para defender a carga da manhã se alguém propuser trocá-la por uma só, à noite. Com uma carga às 22h, a idade entre 7h e 9h seria de 9 a 11 horas.
:::

::: exercicio 5. Quantas histórias?
Um desenho tem 2 emissores e 3 leitores ligados a uma caixa "Mensageria". Todo emissor tem leitor, e todo leitor tem emissor. Quantos sistemas diferentes cabem nele? Prove sem listar todos.
:::
::: solucao
Pense por leitor. Cada leitor escolhe um conjunto não vazio de emissores: 3 opções com dois emissores. São $3^3 = 27$ combinações em que nenhum leitor fica surdo. Retire as que deixam algum emissor mudo. O emissor 1 é mudo quando todos os leitores escolhem só o 2: 1 combinação. O mesmo para o emissor 2: 1. Os dois mudos ao mesmo tempo é impossível. Restam $27 - 2 = 25$.

Confira com o programa: `historias(2, 3)` devolve 25.
:::

::: exercicio 6. Ache o defeito
A folha diz: "Loja → Fila (tracejada, evento) → Entregas. Loja → Banco (cheia, SQL)". A descrição da Loja diz: "grava o pedido e avisa Entregas". Cada seta está certa. O que a folha deveria fazer você perguntar?
:::
::: solucao
"E se a Loja gravar no banco e cair antes de avisar?" São duas setas que saem da mesma peça, para dois lugares que guardam, sem nada que as amarre. O pedido existe, e Entregas nunca soube. Na ordem contrária, Entregas monta a rota de um pedido que não foi gravado.

O desenho não resolve isso, mas mostra o lugar: duas setas de escrita saindo juntas. O problema está em [aula:duplaescrita], e a solução mais usada, em [aula:outbox].
:::

::: exercicio 7. Critique o traço
Uma equipe usa: azul para chamada, verde para evento, vermelho para carga, tracejado para "previsto para o próximo semestre" e linha grossa para "crítico". Não há legenda, "porque está na wiki". Dê três problemas e proponha uma versão menor.
:::
::: solucao
Primeiro, o tipo está só na cor, que se perde em impressão preto e branco e para parte dos leitores. Segundo, tracejado para "previsto" vai colidir com o costume de quem vem de outra equipe e lê "assíncrono". Terceiro, a legenda mora em outro lugar, e a figura viaja sozinha em apresentações.

Versão menor: traço e palavra para o tipo; "previsto" escrito na própria seta ou em um segundo desenho; "crítico" fora do traço, porque ele depende da pergunta. Legenda dentro da imagem.
:::

## Um caso de qualificação: a rede de bibliotecas e a multa
::: exercicio 8. Caso com dados que brigam
A Rede Leitura Aberta é fictícia. Uma pessoa devolve um livro no balcão. O sistema do Balcão registra a devolução e deveria liberar a pessoa para novos empréstimos.

Os fatos. O desenho oficial mostra Balcão → Cadastro com linha tracejada, "avisa devolução". Os registros de execução de uma semana mostram o Balcão com trechos `CLIENT` para uma peça chamada Barramento, em média 40 ms, e o Cadastro com trechos `CONSUMER`. A equipe do Balcão diz: "é assíncrono". As atendentes dizem que a tela "fica pensando" em dias de feira do livro, às vezes por mais de um minuto. Pessoas que devolvem e tentam pegar outro livro em seguida são barradas "de vez em quando". A gerência pede que tudo vire chamada, "para acabar com o problema".

Entregue: (a) o tipo da seta em dia comum e em dia de feira, com a evidência; (b) o desenho corrigido, em palavras; (c) uma resposta à gerência; (d) o que você mediria antes de decidir.
:::
::: solucao
**(a)** Em dia comum, é evento: o Cadastro consome depois, e os 40 ms são o tempo de o Barramento aceitar o aviso. O `CLIENT` não prova chamada ao Cadastro; mostra a espera pelo Barramento. Em dia de feira, a tela parada por um minuto sugere que o Balcão está esperando espaço ou aceite. A seta está se comportando como chamada **ao Barramento**. Essa segunda parte é hipótese: os registros são de uma semana, e o enunciado não diz se houve feira nela.

**(b)** Balcão → "Fila de devoluções" [evento, "livro devolvido"; se a fila não aceitar em 2 s, grava localmente e segue]. Cadastro → "Fila de devoluções" [consome; atraso aceito: 10 s]. A fila aparece como caixa, com dono. O nome "Barramento" sai do centro. O limite e o atraso são propostas, a combinar com quem atende.

**(c)** Tornar chamada resolve as pessoas barradas, porque a liberação seria imediata. Em troca, o Balcão para sempre que o Cadastro parar, e a fila de gente cresce no pior dia. Uma saída intermediária: manter o evento e fazer o balcão liberar **aquele** novo empréstimo com base na devolução que ele mesmo acabou de registrar.

Também é defensável fazer a chamada, com limite curto e um plano para quando estourar, se a rede tiver poucas unidades e o Cadastro for firme.

**(d)** A idade do aviso mais velho na fila, em dia comum e em dia de feira. O tempo que o Barramento leva para aceitar, no pior caso e não na média. O intervalo entre devolver e pedir outro livro. Quantas pessoas foram barradas por isso, e não por multa.

**Critérios de correção.** Até 3 pontos por separar a espera pela fila da espera pelo destino. Até 2 por tratar o dia de feira como hipótese e pedir dado. Até 2 pelo desenho com dono, limite e atraso. Até 2 por dizer o preço da opção da gerência sem ridicularizá-la: a queixa dela é real. Até 1 por notar que a média de 40 ms esconde o pior dia.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Escrever o tipo na seta muda o que as pessoas respondem sobre espera e falha?

**Método.** Experimento com três versões da mesma folha: traço único; traços diferentes com legenda; traços diferentes com legenda e a palavra em cada seta. Sorteie 60 pessoas entre as três, metade da área técnica e metade de gestão. Todas respondem às mesmas oito perguntas, como "quanto a pessoa espera?" e "o que para se Entregas cair?".

**Medida.** Acertos, tempo e a confiança que cada pessoa declara. A combinação que mais interessa é erro com confiança alta.

**Análise.** Compare as versões separando técnica e gestão. Registre a hipótese antes: a palavra ajuda mais a gestão do que a área técnica.

**Ameaças.** Vinte pessoas por versão só enxergam diferenças grandes. Quem é da área pode adivinhar o tipo pelo nome das caixas; por isso, use nomes neutros em metade das perguntas. Uma folha sozinha não representa todas.

**O que já ajudaria.** Não encontramos, nesta busca, um experimento que compare traços de chamada e de evento em desenhos de arquitetura. Mesmo um resultado nulo diria a uma equipe se vale brigar pelo traço ou se a palavra sozinha resolve.

# lembrar
## O que está firme, o que é costume e o que é aposta
| Afirmação | Situação |
|---|---|
| O C4 não define traço para chamada, evento ou carga | Está no guia [@c4notacao] |
| Cada fila ou tópico é uma peça; a caixa central esconde quem depende de quem | Posição do autor do C4 [@c4filas], com a contagem provada aqui |
| Tracejado quer dizer assíncrono | Costume. Na UML quem distingue é a ponta [@uml251, p. 577] |
| Trocar chamada por evento nunca aumenta a espera | Provado aqui, sem ciclos e com o tempo da fila desprezado |
| O evento protege a venda | Só se a fila for mais firme que o destino. Provado aqui, com falhas independentes |
| A idade média do dado em uma carga é metade do intervalo mais o processamento | Provado aqui, para consultas espalhadas por igual |
| Quem lê espera que setas iguais tenham o mesmo sentido | Bem apoiado em desenhos escolares [@alikhani2018]; a passagem para arquitetura é nossa |
| Setas com tipo reduzem erros da equipe | Aposta razoável, ainda sem teste que tenhamos encontrado |

## O debate: o tipo é da seta ou do comportamento?
Há quem diga que o tipo é uma decisão, e por isso pertence ao desenho. "Decidimos que Entregas é avisada." A folha registra a intenção, e o sistema que se ajuste a ela.

Há quem diga que o tipo é um comportamento, e por isso só o sistema sabe. O Cognito é o argumento mais forte desse lado: a intenção era não esperar, e os servidores esperaram.

Os dois têm razão sobre coisas diferentes. A intenção sem conferência envelhece em silêncio. O comportamento sem intenção não diz o que está errado: um registro que mostra espera não sabe se ela foi planejada. A posição desta aula é manter o tipo no desenho **e** ter um teste que derrube o destino por tempo suficiente para ver se a promessa vale. Transformar essa regra em verificação automática é assunto de [aula:fitness].

O que mudaria a posição: ferramentas que, a partir dos registros, mostrassem com segurança a seta que mudou de tipo na última semana. As peças existem, já que o padrão aberto grava o estilo de comunicação. Falta cobrir os caminhos que os registros perdem.

## Problemas em aberto
::: aberto Dá para detectar que um evento virou chamada antes de a pessoa sentir?
O sinal provável é o tempo que quem envia gasta para entregar o aviso à fila. Em dia comum, milissegundos. Quando a área local enche, sobe. O método: em ambiente de teste, derrubar o destino por tempos crescentes, medir esse sinal e ver com que antecedência ele avisa. A ameaça é que bibliotecas diferentes se comportem de modos diferentes ao encher.
:::

::: aberto Como seguir um aviso de ponta a ponta?
Laigner e colegas mostram que essa é a dificuldade dominante nas perguntas sobre observação [@laigner2024, p. 30-31], e o estudo da Meta mostra que os caminhos registrados se perdem mais quanto mais fundos são [@huye2023, p. 426]. Falta saber se um desenho tirado de registros incompletos ajuda ou engana mais que nenhum desenho.
:::

::: aberto Qual é o melhor sinal para "ninguém espera"?
Sabemos que o tracejado costuma ser associado à incerteza, quando o assunto é incerteza [@sterzik2023]. Não sabemos o que ele sugere em um diagrama de sistemas, para quem é e para quem não é da área. É uma pergunta barata de investigar, e o projeto da parte anterior serve de começo.
:::

## Leve isto para a segunda-feira
- Abra a folha mais usada da equipe e pergunte, seta por seta: "quem fica parado?".
- Procure uma caixa central chamada "Barramento", "Mensageria" ou "Kafka". Troque-a pelos nomes das filas ou dos tópicos.
- Escreva o horário em toda carga, e na tela do relatório escreva até quando vão os dados.
- Escolha o aviso mais importante e descubra em quanto tempo o lugar que o guarda enche.
- Ponha a legenda **dentro** da imagem. A figura vai viajar sem você.
