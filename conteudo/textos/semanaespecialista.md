# ideia
## A agenda é o papel, escrito em horas
Um cargo pode ser descrito em uma página. A semana mostra se a página é verdade. Na primeira passada, Damião e Iara tinham o mesmo número de horas, e quase o mesmo tempo com gente. O que os separava era a **forma** das horas.

::: definicao Hora inteira e hora picada
**Hora inteira** é um pedaço de tempo em que você pode seguir um raciocínio até o fim sem que alguém dependa de você no meio. **Hora picada** é a que você entrega aos outros em fatias. As duas são trabalho. Uma não substitui a outra.
:::

A definição é da aula. Ela explica por que os dois papéis não cabem bem na mesma pessoa, na mesma semana. O tech lead vale pela rapidez com que os outros voltam a andar. A especialista vale pela pergunta que só se responde depois de três horas seguidas.

| | Tech lead | Especialista |
|---|---|---|
| Unidade de trabalho | Uma pessoa destravada | Uma pergunta respondida |
| Pedaço típico | De 15 a 60 minutos | De 2 a 4 horas |
| O que estraga a semana | Não estar quando precisam | Estar sempre para todo mundo |
| Quando o resultado aparece | Na semana dos outros | Semanas depois |
| Risco de sumir | O tempo ao lado de alguém | O tempo de estudo |

## O que se mediu sobre o dia de quem faz software
André Meyer, Earl Barr, Christian Bird e Thomas Zimmermann reuniram 5.971 respostas de pessoas que programam na Microsoft. Elas contaram como tinha sido o dia de trabalho anterior. Na média, ler e escrever código tomou 84 minutos, reuniões 85, revisão 25 e ajudar ou orientar alguém 26 [@meyer2021, p. 8 a 11].

A média esconde seis tipos de dia. Dois interessam aqui.

- O **dia de colaboração**, um em cada cinco: 121 minutos de reunião, 44 ajudando alguém, 33 revisando, 33 de interrupção e 37 de código. Nele, 59% eram pessoas seniores.
- O **dia de reunião**, um em cada doze: mais de quatro horas reunida. Nele, 71% eram seniores [@meyer2021, p. 11].

Para comparar: no conjunto das respostas, 40,5% eram de pessoas seniores [@meyer2021, p. 4].

Quanto mais experiência, mais a semana se parece com a de Damião. O estudo não separa tech leads nem especialistas. Mostra a direção em que o vento sopra.

Outro dado, de questionários com gente de código aberto e da Microsoft: a revisão toma de 10% a 15% do tempo, e a fatia cresce com a experiência [@bosu2017]. No Google, medida pelos registros da ferramenta, a média foi de 3,2 horas por semana, com metade das pessoas abaixo de 2,6 [@sadowski2018, p. 8]. Damião gastou 8. Ele está acima de qualquer uma dessas médias, e isso merece uma pergunta: é o papel, ou faltam revisoras?

```svg alt="Quatro degraus de cima para baixo: mostrar e contar, ajuda ativa, ajuda passiva, supervisão" legenda="Quatro distâncias entre quem sabe e quem aprende, usadas na avaliação de residentes de cirurgia. Leia de cima para baixo. Na terça e na quarta, Damião esteve no terceiro degrau."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><rect x="30" y="8" width="340" height="52" rx="12" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="30" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">Mostrar e contar</text><text x="200" y="50" font-size="15" text-anchor="middle" fill="#e6edf3">você faz, a pessoa olha</text><path d="M200 60v16" stroke="#a9b7c6" stroke-width="3" fill="none"/><rect x="30" y="76" width="340" height="52" rx="12" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="98" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">Ajuda ativa</text><text x="200" y="118" font-size="15" text-anchor="middle" fill="#e6edf3">você conduz a mão</text><path d="M200 128v16" stroke="#a9b7c6" stroke-width="3" fill="none"/><rect x="30" y="144" width="340" height="52" rx="12" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="166" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Ajuda passiva</text><text x="200" y="186" font-size="15" text-anchor="middle" fill="#e6edf3">só responde quando chamam</text><path d="M200 196v16" stroke="#a9b7c6" stroke-width="3" fill="none"/><rect x="30" y="212" width="340" height="52" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="234" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Supervisão</text><text x="200" y="254" font-size="15" text-anchor="middle" fill="#e6edf3">a pessoa conduz, você assiste</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M200 60V212"/></circle></svg>
```

## O que fica com as aulas vizinhas
A conta do foco e da interrupção está em [aula:tempofoco]. A carga de um time inteiro, em [aula:cargatrabalho]. O que uma gerente faz da semana, em [aula:gestor]. A revisão como relação, em [aula:projeto5]. Aqui fica o retrato: uma semana de cada um dos dois papéis, com o que apareceu e o que não apareceu.

# imagine
## A horta mostra o trabalho invisível e esconde o combinado
**Onde acerta.** Rega bem feita não deixa marca. Ninguém tira foto da muda que não morreu. É assim com a revisão que evitou um erro, e com a conversa que evitou uma saída.

**Onde engana.** A pessoa do enxerto trabalha sozinha na história. Iara não. Os três bassês só viraram descoberta porque Noemi olhou a imagem e disse "este não podia esperar". O enxerto dela tem duas mãos.

**O que esconde.** Na horta, alguém decidiu quem rega e quem enxerta. Se quem rega é sempre a mesma pessoa, e se o enxerto é o que vai para a placa na entrada, a horta tem um problema que não é de botânica. Voltaremos a isso.

# preveja
## "Sei para onde o meu tempo vai"
Antes de anotar, Damião apostou: "programo umas 15 horas". Foram 6. Iara apostou que os pedidos de outros times tomavam "quase nada". Foram 5.

Uma semana não prova que ninguém sabe estimar o próprio tempo. Serve para uma regra modesta: antes de reclamar da agenda ou de defender a agenda, anote uma. O próprio estudo da Microsoft depende do que as pessoas contaram sobre o dia anterior, e dedica uma seção a discutir quanto isso vale [@meyer2021, seção 4.3].

## "Interrupção é sempre perda"
No estudo, um dia bom tinha cerca de uma interrupção a menos que um dia ruim. Isso combina com a queixa geral. Mas o resumo do trabalho faz uma ressalva que os cartazes de "não perturbe" esquecem: reuniões e interrupções atrapalham na fase de desenvolver, e são comuns e úteis na hora de planejar, especificar e liberar [@meyer2021, resumo].

Para um tech lead, a consequência é direta. A interrupção de Quitéria na quarta-feira **era** o trabalho dele. Para Iara, no meio de um experimento, a mesma ligação custaria a manhã. O mesmo telefone toca de dois jeitos.

## "Dia cheio é dia produtivo"
Dos dias de código, 74% foram considerados bons. Dos dias de reunião, 48% [@meyer2021, tabela 4]. Quem passa de sênior a tech lead troca, portanto, um tipo de dia que costuma dar satisfação por outro que costuma dar menos. Saber disso de antemão evita uma conclusão apressada, a de que você piorou no trabalho.

# rodar
## A semana de Damião, hora a hora
Os números são inventados e fecham em 8 horas por dia.

| Dia | Revisão | Ao lado | Reunião | Escrita | Código | Interrupção |
|---|---|---|---|---|---|---|
| Segunda | 3 | 0 | 3 | 0 | 1 | 1 |
| Terça | 1 | 4 | 1 | 0 | 1 | 1 |
| Quarta | 1 | 1 | 2 | 1 | 0 | 3 |
| Quinta | 1 | 2 | 1 | 1 | 3 | 0 |
| Sexta | 2 | 0 | 2 | 2 | 1 | 1 |
| **Soma** | **8** | **7** | **9** | **4** | **6** | **6** |

**Segunda.** Sete revisões na fila. Ele não faz as sete. Fica com as duas que mexem no cálculo de dose e com as duas de Otto, que está começando, e passa três adiante. Diz a Samara por que escolheu aquela para ela: "esta muda a regra que você escreveu".

**Terça.** Quatro horas ao lado de Otto. Na primeira meia hora, Damião pega o teclado duas vezes. Na terceira, percebe, e troca de cadeira para ficar longe dele. Otto leva 40 minutos para achar o que Damião viu em um. O erro seguinte ele acha sozinho.

**Quarta.** O coelho. Três horas de interrupção, a maior parte da tarde. Volta-se a ela adiante.

**Quinta.** O único pedaço longo da semana, de três horas de código com uma pausa. É uma ferramenta pequena que mostra há quanto tempo cada revisão espera. Se atrasar, ninguém para.

**Sexta.** A briga na revisão, a regra das duas janelas e a mensagem a Celeste.

## A semana de Iara, hora a hora
| Dia | Experimento e estudo | Conferir | Reunião | Escrita | Pedidos | Interrupção |
|---|---|---|---|---|---|---|
| Segunda | 6 | 0 | 1 | 0 | 0 | 1 |
| Terça | 2 | 4 | 1 | 0 | 1 | 0 |
| Quarta | 6 | 0 | 0 | 1 | 1 | 0 |
| Quinta | 1 | 1 | 2 | 2 | 1 | 1 |
| Sexta | 2 | 1 | 1 | 2 | 2 | 0 |
| **Soma** | **17** | **6** | **5** | **5** | **5** | **2** |

**Segunda.** A manhã fechada. Ela roda o modelo em radiografias do ano passado e separa as que ele mandou para o fim da fila.

**Terça.** Quatro horas na sala de imagem. Noemi lê, Iara anota. Três bassês, com o corpo comprido e as pernas curtas da raça, aparecem no fim da fila com um problema de tórax que não podia esperar. A literatura já avisava desse risco: raças e tipos de corpo podem estar pouco representados nos dados de treino, e o usuário só descobre se alguém contar ou medir [@cohen2022, seção 2].

**Quarta.** Ela procura quantos cães de corpo comprido havia no treino. Não acha a informação. Escreve ao fornecedor. A falta de resposta também é um resultado.

**Quinta.** O convite para a festa. Boa parte do dia vai embora em conversa e preparo.

**Sexta.** A página com os três casos, e a hora aberta, em que a recepção pergunta o que fazer quando o modelo e a pessoa discordam.

## Quanto tempo uma revisão espera
Damião propôs duas janelas por dia para revisar, às 10h e às 15h. Heitor perguntou por que não uma só, ou quatro. A pergunta tem resposta exata, com uma suposição.

::: teorema Janelas iguais esperam menos
Suponha que os pedidos cheguem espalhados por igual ao longo de $H$ horas de trabalho, e que quem perde a última janela do dia espere a primeira do seguinte, contando só horas de trabalho. Se $k$ janelas dividem o dia em intervalos $g_1, \ldots, g_k$, a espera média é
$$ \frac{g_1^2 + \cdots + g_k^2}{2H} $$
Ela é a menor possível quando os intervalos são iguais, e vale $H/(2k)$.
:::

::: demonstracao
Um pedido cai no intervalo $g_i$ com chance $g_i/H$. Dentro dele, a espera até a janela varia por igual entre zero e $g_i$, e a média é $g_i/2$. Somando os casos, a espera média é $\sum (g_i/H)(g_i/2) = \sum g_i^2/(2H)$. Como os intervalos somam $H$, a desigualdade de Cauchy-Schwarz dá $H^2 = (\sum g_i)^2 \le k \sum g_i^2$, com igualdade só quando todos são iguais. Logo a soma dos quadrados é pelo menos $H^2/k$, e a espera, pelo menos $H/(2k)$.
:::

Com 8 horas, das 9h às 17h, as janelas de Damião deixam um intervalo de 5 horas entre as 10h e as 15h e outro de 3 horas que passa de um dia para o outro. A espera média é $(25 + 9)/16 = 2{,}125$ horas, ou 2 horas e 8 minutos. Se fossem às 11h e às 15h, com intervalos de 4 e 4, seriam 2 horas exatas. Oito minutos. Damião preferiu as 10h, porque às 11h a internação costuma ligar.

```svg alt="Barras da espera média: uma janela por dia, 4 horas; duas às 10h e 15h, 2 horas e 8 minutos; duas bem espaçadas, 2 horas; quatro janelas, 1 hora" legenda="A segunda janela corta a espera pela metade. A terceira e a quarta ainda ajudam, e cada uma quebra mais um pedaço do dia."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#e6edf3">1 janela por dia</text><rect x="14" y="31" width="290" height="15" rx="7" fill="#1b2430"/><rect x="14" y="31" width="290" height="15" rx="7" fill="#fb8b8b"/><text x="386" y="44" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">4 h</text><text x="14" y="72" font-size="15" text-anchor="start" fill="#e6edf3">2 janelas (10h e 15h)</text><rect x="14" y="79" width="290" height="15" rx="7" fill="#1b2430"/><rect x="14" y="79" width="154" height="15" rx="7" fill="#facc15"/><text x="386" y="92" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">2 h 08</text><text x="14" y="120" font-size="15" text-anchor="start" fill="#e6edf3">2 janelas bem espaçadas</text><rect x="14" y="127" width="290" height="15" rx="7" fill="#1b2430"/><rect x="14" y="127" width="145" height="15" rx="7" fill="#34d399"/><text x="386" y="140" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">2 h</text><text x="14" y="168" font-size="15" text-anchor="start" fill="#e6edf3">4 janelas</text><rect x="14" y="175" width="290" height="15" rx="7" fill="#1b2430"/><rect x="14" y="175" width="72" height="15" rx="7" fill="#6aaeff"/><text x="386" y="188" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">1 h</text><text x="200" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">espera média de uma revisão</text></svg>
```

Cada janela a mais custa uma quebra. As pessoas do estudo disseram levar menos de dez minutos para retomar depois de uma interrupção, em média, e outros trabalhos falam em cerca de quinze [@meyer2021, p. 12]. O preço maior não está nesses minutos. Está em nunca ter um pedaço que comporte a ferramenta de quinta-feira.

::: limite O que a conta supõe
Ela supõe que toda revisão fica pronta na janela em que é aberta e que ninguém pede mais do que cabe. Se chegam oito por dia e cabem seis, a fila cresce para sempre, com qualquer horário. O dia de folga de Damião também não está na conta: por isso Quitéria e Samara revisam.
:::

## Três jeitos de uma especialista atender o hospital
As 5 horas de pedidos de Iara têm um formato, escolhido entre três. Cada um muda a semana.

| Formato | Como é | Serve quando | O que cobra |
|---|---|---|---|
| Hora aberta | Um horário fixo por semana, sem marcar | As dúvidas são muitas e pequenas | Quem tem pressa espera |
| Emprestada a um time | Três ou quatro semanas dentro de um time só | O assunto precisa entrar no trabalho dele | Os outros times ficam sem ela |
| Consulta por escrito | A pessoa manda o caso, ela responde em dois dias | A pergunta tem dados e consequência | Escrever dá trabalho a quem pergunta |

Iara usa o primeiro para a recepção e a clínica, e o terceiro para qualquer coisa que mude um limite do modelo. Pensa em usar o segundo com a emergência em agosto, quando chegam os residentes novos.

O formato que não está na tabela é o mais comum: responder a quem escrever, na ordem em que chegar, o dia inteiro. Ninguém o escolheu. Ele se instala.

Uma regra de bolso, da aula: **a terceira vez que a mesma pergunta chega, ela vira texto**. A primeira resposta ensina uma pessoa. A segunda mostra que não era só ela. A terceira diz que falta uma página.

Os formatos também precisam de um fim. A hora aberta de Iara tinha 9 pessoas no primeiro mês e 2 no terceiro. Ela quase cancelou. Perguntou antes às 7 que sumiram, e 6 disseram que a página já respondia. A sétima tinha desistido, porque o horário caía na troca de plantão. Uma sala vazia pode ser sucesso ou abandono, e só perguntando se sabe qual dos dois.

## O filtro das interrupções de Damião
Ele não quer menos interrupção. Quer a certa. Na terceira semana, combinou com o time três perguntas, coladas no canal:

1. **Há um animal ou uma pessoa em risco?** Ligue, a qualquer hora.
2. **Você está parada há mais de 30 minutos?** Chame. Traga o que já tentou.
3. **Nenhuma das duas?** Escreva, e eu vejo às 10h ou às 15h.

O número 30 é arbitrário, e isso não é defeito. Sem número, cada pessoa inventa o seu. Quem chegou há pouco costuma escolher um dia inteiro, por vergonha.

A segunda pergunta tem dois lados. Protege Damião de quem chama cedo demais. E autoriza Otto a chamar, com hora marcada para deixar de ter vergonha.

**Com quem está a bola?** É uma prática da autora, e não resultado de estudo: todo item aberto fica com **uma** pessoa. Na segunda-feira, dos 7 pedidos de revisão, 3 pareciam esperar por Damião e na verdade esperavam uma resposta de quem tinha mandado. Separar "espera por mim" de "eu espero" encolheu a fila sem ninguém revisar nada.

## Que reuniões ficam
Damião tinha 9 horas de reunião na semana boa e 27 na ruim. Para cortar, usou uma pergunta por convite: **o que eu saberia ou decidiria ali que não chega de outro jeito?**

- Conversa semanal com Celeste, 15 minutos: fica. É onde a fronteira entre os dois papéis é ajustada.
- Encontro do time, três vezes por semana: fica, com 15 minutos e três frases por pessoa.
- Comitê de sistemas da universidade, 2 horas por mês: vai Samara, que quer conhecer aquele mundo. Damião perguntou antes.
- Apresentação de fornecedor: sai. Ele pede o material.
- Reunião "para ficar por dentro": sai, e pede a ata.

A especialista faz a pergunta de outro jeito: **alguém vai decidir sobre o modelo ali?** Se sim, Iara vai, mesmo que o assunto pareça de compras. As decisões sobre o assunto dela raramente têm o nome dela no convite.

## Onde as duas semanas se cruzam
Na quinta à tarde, Damião e Iara sentam juntos por uma hora. O modelo precisa aparecer na tela do prontuário, e a pergunta é o que a tela mostra.

Iara quer mostrar a nota do modelo, de 0 a 100, e um aviso para as raças pouco testadas. Damião quer mostrar só a ordem da fila. A tela da internação já tem 14 campos, e o time dele vai manter cada um. Os dois têm razão no seu pedaço.

| Pergunta | Quem sabe mais | Quem decide |
|---|---|---|
| O número engana quem lê? | Iara | Iara |
| Quantos campos cabem e quem mantém? | Damião | Damião e o time |
| O que o plantão precisa ver às 3h da manhã? | Noemi e a internação | Quem atende |
| Entra neste mês? | Os dois dão o custo | Celeste |

Lendo a tabela em voz alta, eles percebem que a discussão era sobre a terceira linha, e que ninguém do plantão estava na sala. A reunião termina em 20 minutos, com uma pergunta para a internação. A resposta vem no dia seguinte e não era nenhuma das duas: o plantão quer uma palavra, "conferir", ao lado dos exames em que o modelo não é confiável.

É o melhor uso do par. A especialista impede que o time prometa o que o modelo não faz. O tech lead impede que o cuidado dela vire uma tela que ninguém lê. Quando um dos dois ganha sempre, o outro parou de falar.

## A mesma pessoa, em outra semana
Nenhuma semana é típica. Três que mudariam tudo em Pedra Alta:

- **A semana de um incidente.** Damião larga código e janelas, coordena e escuta. Iara pode passar cinco dias em uma pergunta só. Depois, os dois precisam de uma semana mais leve, e ela não se marca sozinha.
- **A semana de chegada de residentes.** Dúvidas triplicam. Iara abre a hora aberta duas vezes, e o experimento espera, com aviso.
- **A semana de férias.** É a mais informativa. O que parou enquanto Damião esteve fora mostra o que ainda é dele por engano. A aula [aula:dossieespecialista] usa essa semana como prova.

Olhe um mês antes de tirar conclusão. E desconfie de comparação com outras profissões. A revisão sobre gerentes de enfermagem achou de tudo: um estudo com metade do tempo no cuidado e metade na liderança, outro com 12% no cuidado direto [@siwan2026, seção 4.2]. Papéis com o mesmo nome têm semanas muito diferentes.

## O que ficou pronto, e quem viu
| Ficou pronto | Quem viu |
|---|---|
| Regra das duas janelas | O time |
| Página com três erros do modelo | Noemi, a recepção, Celeste |
| Otto achou o segundo erro sozinho | Otto e Damião |
| Quitéria conduziu a quarta-feira | A internação achou que foi "o sistema que voltou" |
| Três bassês atendidos na ordem certa | Ninguém, até a mensagem de sexta |
| Samara e Heitor voltaram a conversar | Os três da sala |

Só as duas primeiras linhas parecem entrega. As outras quatro são a maior parte do valor da semana.

No estudo de Mayara Souza com um time brasileiro, quem coordenava dizia apoiar todos os que programavam, e a maioria deles não mencionou depender dessa pessoa [@souza2026, p. 87]. Contar o invisível tem um motivo prático além do orgulho: quem decide o tamanho do time e as promoções não estava na sala. A forma importa. "Quitéria conduziu a quarta-feira" conta o que aconteceu e dá o crédito a quem fez. "Eu destravei a quarta-feira" conta a mesma história pela metade.

# linhas
## Quarta, 15h: as mãos no colo
O caso, com mais detalhe. O peso de um coelho aparece como 2.100. Um coelho pode pesar 2.100 gramas, ou 2,1 quilos. Se alguém ler 2.100 quilos, percebe o absurdo. O perigo é o animal em que os dois números parecem possíveis. O campo não tem unidade, e a dose sai dali. A regra do peso já estava escrita desde a primeira semana; aquela tela antiga ainda não a seguia.

Quitéria está de plantão. Damião conhece o módulo de cor. O que ele faz tem três partes, e a ordem importa.

1. **Pergunta pelo risco.** "Alguém vai aplicar algo com esse peso agora?" Ninguém. A internação passa a usar o papel e a balança. O animal está protegido, e o relógio desacelera.
2. **Devolve a condução.** "O que você faria primeiro?" Quitéria quer mudar a tela. Ele não diz que não. Pergunta o que aconteceria com os pesos já gravados.
3. **Combina a hora de entrar.** "Se em 40 minutos você não souber de onde vem o número, eu sento ao teclado." Ela acha em 25.

Se a resposta à primeira pergunta fosse "sim, agora", ele teria assumido na hora. Ensinar enquanto há perigo é vaidade com nome bonito.

A cirurgia estuda esse gesto há tempo. Uma escala usada para avaliar residentes tem quatro distâncias: mostrar e contar, ajuda ativa, ajuda passiva, só supervisão. Karen Hesseldal e colegas entrevistaram 19 cirurgiões e cirurgiãs da Dinamarca sobre como decidem confiar o bisturi. A habilidade das mãos, disseram, é a parte mais fácil de julgar. Pesou muito mais saber que a pessoa **chama** quando chega ao limite [@hesseldal2025]. O estudo descreve o que essas pessoas dizem fazer, em um país.

Daí sai o elogio certo para sexta-feira. "Você achou rápido" premia a mão. "Você me disse aos 20 minutos o que ainda não sabia" premia o que torna possível deixá-la sozinha da próxima vez.

Há um lado sombrio no mesmo estudo. Parte da confiança vinha de simpatia, de fazer turno extra, de não sair às 15h08 [@hesseldal2025]. Quem cuida de criança ou de pai doente sai às 15h08. Se Damião dá as tarefas boas a quem fica até tarde, ele monta uma escada em que só alguns pés cabem. Reparta por escrito, e olhe a lista uma vez por mês.

## Quinta: como dizer "ainda não" a quem está animado
O professor Anselmo não é um vilão. Ele passou um ano pedindo dinheiro para o hospital. O modelo é a primeira coisa que a universidade achou bonita. Quer mostrá-lo na festa.

Iara prepara a conversa em meia página:

- **O que é verdade e bom.** De 30 exames urgentes entre os 200 conferidos, o modelo pôs 27 no começo da fila.
- **O que falta.** Deixou 3 para trás, todos de cães de corpo comprido. Não sabemos quantos desses cães havia no treino.
- **O que dá para fazer no dia da festa.** Noemi mostra exames antigos, com os acertos e os erros. Nenhum animal da semana depende da tela.
- **O que viraria um sim.** Mais 200 exames, com 60 dessas raças, e uma regra para quando a pessoa e o modelo discordarem. Data provável: dois meses.
- **Quem mais acha isso.** Noemi assina junto.

"E se eu disser que quero assim mesmo?", ele pergunta. Ela tinha pensado nisso. "Então eu peço que a decisão fique registrada, com o seu nome e com os três casos anexos. E continuo ajudando a festa a dar certo."

Repare no que essa frase faz. Não ameaça. Diz de quem é a decisão e põe o risco à vista. Um especialista não tem o poder de proibir, e fingir que tem costuma acabar mal. Tem o poder de impedir que alguém decida sem saber.

O motivo dela é bom também fora de Pedra Alta. Cohen e Gordon lembram duas diferenças entre a medicina de gente e a de animais: nos Estados Unidos, esses sistemas podem chegar ao mercado veterinário sem aprovação prévia, e um resultado errado pode levar a uma eutanásia [@cohen2022, seção 4]. A regra brasileira é outra pergunta, que esta aula não responde: consulte o conselho profissional e quem cuida do jurídico.

## Sexta: catorze mensagens sobre um nome
Samara chamou o campo de `peso_ref`. Heitor pediu `peso_gramas`. Ela respondeu que o módulo sempre usou aquele padrão. Ele escreveu "sempre foi confuso". Na décima quarta mensagem, os dois já não falavam do campo.

Damião tem uma resposta técnica pronta: `peso_gramas`, porque a unidade no nome teria evitado a quarta-feira. Se ele a escreve ali, na frente de todos, acerta o nome e perde Samara.

Ele chama os dois. Cinco minutos para o nome. Depois pergunta a Samara o que incomodou. "Que ele disse *sempre*", ela responde. "Eu escrevi aquilo em um fim de semana, sozinha, porque o hospital ia parar." Heitor não sabia. Ninguém tinha contado.

**O que cada lado defendia.** Heitor, o próximo plantão. Samara, a história de um trabalho feito em condição ruim. Os dois tinham razão no que diziam, e erravam no que supunham do outro.

**As saídas possíveis e o preço.**

| Saída | O que resolve | O que cobra |
|---|---|---|
| Decidir por escrito e seguir | O nome, em um minuto | Samara lê uma sentença pública contra o trabalho dela |
| Esperar que se entendam | A autonomia dos dois | Mais mensagens, e o time inteiro assistindo |
| Chamar os dois, e registrar depois só a decisão técnica | O nome e a conversa | 15 minutos, e o risco de virar juiz de tudo |

A aula escolhe a terceira, com uma trava: na próxima vez, Damião pede que os dois conversem **antes** de chamá-lo. Um tech lead que arbitra toda diferença ensina o time a brigar para a plateia.

Há uma lição de clínica veterinária aqui. Haidee Gray e colegas entrevistaram 24 pessoas de clínicas australianas sobre falar e ser ouvido no trabalho. Quem lidera queria ouvir, e a carga e a pressão constantes limitavam a capacidade de responder bem. O silêncio alimentava o desânimo [@gray2026]. Uma semana sem folga não rouba só código. Rouba os 15 minutos de sexta.

# quebre
## A semana heroica é um alarme com cara de medalha
Na parte curta, a semana de 27 horas de reunião terminou com 11 revisões na fila. Damião se sentia mais útil do que nunca. Três mecanismos explicam por que isso engana quem vive e quem elogia.

**O aplauso chega pela pressa.** Quem recebe resposta às 22h agradece às 22h. Quem espera desde segunda reclama baixo, ou não reclama.

**O que não tem convite cai primeiro.** Otto não pediu nada. Ficou sem companhia e sem dizer. Só na outra sexta Damião descobriu que ele passara dois dias em um erro de dez minutos.

**A noite esconde a conta.** Seis horas de código entre 21h e 23h não aparecem em nenhuma planilha. Celeste olha a entrega e conclui que o papel cabe em 40 horas. A lei brasileira trata de limite e descanso, e as regras estão mudando: [aula:sustentavel] conta o estado delas. Antes da lei vem a matemática. Um plano que só fecha com a noite não fecha.

## A semana de Iara também tem a sua versão ruim
A dela não faz barulho. Imagine a semana seguinte à festa. Todo mundo achou o modelo interessante. Chegam 31 mensagens. Ela responde a todas, com cuidado, e na sexta percebe três coisas.

O experimento não andou. As respostas foram dadas com o que ela já sabia em março. E, em uma delas, ela disse à emergência que o modelo "costuma acertar em gatos", sem ter olhado gatos. Ninguém reclamou, porque ninguém tinha como saber.

É o risco próprio do papel. O tech lead que vai mal deixa gente esperando, e gente esperando reclama. A especialista que vai mal responde rápido, com segurança, e está um pouco desatualizada. O erro dela é silencioso.

Por isso a página de limites tem **data**, e por isso a frase "não olhei isso ainda" precisa caber na semana sem virar vexame. A aula [aula:naosei] mostra como dizê-la.

## A máquina encheu a fila de revisão
Há um motivo novo para a fila crescer. No estudo de Kaia Newman e colegas, com 24 entrevistas e 2.590 respostas, a escrita acelerou com a inteligência artificial e a revisão virou o ponto apertado. Entre 322 pessoas que compararam o antes e o depois, 56% disseram sair **mais** cansadas da revisão, e 24% discordaram. E 62% sentiram que ela ficou menos parecida com uma chance de orientar alguém [@newman2026, p. 12].

Para Damião, isso muda a conta das 8 horas. Se o time passa a mandar o dobro de mudanças, ele tem quatro saídas, e nenhuma se chama "revisar mais rápido":

1. pedir mudanças menores, com a intenção escrita em duas frases;
2. repartir a revisão, inclusive com quem está começando, como leitura;
3. deixar com a máquina a conferência de forma, e guardar as pessoas para a intenção;
4. combinar que quem manda consegue explicar qualquer linha que mandou.

O estudo avisa que as estratégias foram **relatadas** como úteis, e não testadas [@newman2026, p. 20].

## O plantão da noite não cabe na sua janela
As duas janelas de Damião, 10h e 15h, foram combinadas com quem trabalha de dia. A equipe de enfermagem da noite soube por um cartaz.

Uma pesquisa britânica com 835 profissionais e estudantes de enfermagem veterinária perguntou com que frequência 24 gestos de colaboração aconteciam com as veterinárias e os veterinários. Quase todos foram bem. O campeão foi cumprimentar todo dia. O último da lista foi levar em conta a **agenda** uns dos outros ao planejar um tratamento, com mediana "às vezes" [@fontaine2026, tabela 1]. O estudo ouviu só um dos lados, e trata de cuidado, não de software. O retrato é familiar mesmo assim: gente cordial, que combina o horário sem quem vai sofrer com ele.

O custo de corrigir foi pequeno em Pedra Alta. Damião passou uma noite por mês no plantão, das 19h às 21h, no lugar de duas horas da tarde. Na primeira, descobriu que a enfermagem anotava os erros da tela em um caderno de capa verde, havia quatro meses. Ninguém tinha perguntado. Eram 23 linhas, e seis já tinham sido consertadas por acaso.

Iara fez outra coisa: gravou a hora aberta em perguntas e respostas escritas. Quem trabalha de noite lê às 3h, que é quando a dúvida aparece.

## Quem sempre rega
Volte à horta. Na semana de Pedra Alta, quem anota a reunião? Quem recebe Otto? Quem lembra o aniversário? Se a resposta é sempre Quitéria, a agenda dela está ficando com o trabalho que sustenta o time e que quase nunca é citado em promoção.

Em experimentos e em dados de uma universidade, Linda Babcock e colegas acharam que mulheres se oferecem mais, são mais procuradas e aceitam mais esse tipo de pedido do que homens [@babcock2017]. Não conclua que é preferência. No resumo, as autoras apontam a **expectativa** de que elas dirão sim como um motor importante.

O tech lead é quem reparte. Um rodízio escrito, com o nome de todo mundo, inclusive o dele, resolve mais do que um agradecimento. O assunto está em [aula:arquetipos].

## O que estes números não autorizam
- **"A minha semana está errada porque não parece com a média."** As médias vêm de uma empresa, de pessoas que programam, e do que elas lembraram.
- **"Especialista não faz reunião."** Iara fez 5 horas, mais 6 com Noemi. Sem elas, não haveria bassês.
- **"Vou copiar as duas janelas."** Copie a pergunta: quanto alguém espera por mim, e quanto do meu dia sobra inteiro?

## Um degrau acima
Quem é **staff** olharia a quarta-feira e veria que o campo sem unidade existe também na farmácia e no laboratório. A semana desse degrau tem menos do time e mais do espaço entre times. Está em [aula:semanastaff].

Quem **dirige** olharia a própria quinta-feira. O professor Anselmo fez um convite de cinco minutos e gastou nove horas de outras pessoas, entre preparo, conversa e plano. Não está errado convidar. O que ajuda é perguntar junto: "o que você larga para fazer isto?". E há um efeito que quem dirige raramente vê. Se a primeira pessoa que disse "ainda não" for deixada fora da próxima reunião, a segunda não dirá.

# agora
## Um roteiro para segunda-feira
1. **Anote uma semana**, de meia em meia hora, em no máximo oito tipos. Não mude nada ainda.
2. **Some três números:** horas com gente, maior pedaço inteiro, o que caiu.
3. **Marque duas coisas** que não têm convite: um tempo ao lado de alguém e um tempo de estudo.
4. **Escolha a sua janela** de resposta, e diga ao time qual é, com o canal de urgência.
5. **Na sexta, escreva três linhas:** pronto, evitado, preocupa. Dê nome a quem fez.

## A folha em branco
| | Horas | Com quem | Ficou pronto? |
|---|---|---|---|
| Revisão ou conferência | | | |
| Ao lado de alguém | | | |
| Reunião | | | |
| Escrita | | | |
| Código, experimento, estudo | | | |
| Pedidos de fora | | | |
| Interrupção | | | |
| **O que caiu nesta semana** | | | |

## Exercícios
::: exercicio 1. Leia a agenda de outra pessoa
Uma especialista em segurança de um hospital anotou: estudo 4 h; atendimento a times 19 h; reuniões 11 h; escrita 2 h; interrupções 4 h. Maior pedaço inteiro: 50 minutos. Ela diz que "faz parte". Que papel esta agenda descreve? O que você perguntaria antes de sugerir qualquer mudança?
:::
::: solucao
A soma é 40. A agenda descreve um balcão de atendimento, e não uma especialista: quatro horas de estudo, em pedaços de menos de uma hora.

Perguntas antes de sugerir: que três perguntas voltam toda semana? Alguém espera uma decisão dela, ou só uma confirmação? Ela gosta do atendimento? Há uma auditoria neste mês? Na última hipótese, a agenda pode estar certa por algumas semanas.

**Correção de 0 a 5.** Um ponto: conferiu a soma. Um: apontou o estudo picado. Um: não chamou o atendimento de inútil. Dois: fez perguntas que mudariam a recomendação.
:::

::: exercicio 2. Escolha as janelas
Um tech lead trabalha das 8h às 16h, sem contar o almoço, e quer três janelas de revisão. O time propõe 9h, 10h e 15h. Calcule a espera média, em horas de trabalho, e ache três horários melhores.
:::
::: solucao
Os intervalos são: das 9h às 10h, 1 hora; das 10h às 15h, 5 horas; das 15h às 9h do dia seguinte, 1 hora até as 16h mais 1 hora desde as 8h, 2 horas. Somam 8. A espera média é $(1 + 25 + 4)/16 = 1{,}875$ hora, ou 1 hora e 52 minutos.

O mínimo com três janelas é $8/6 \approx 1{,}33$ hora. Algo próximo e fácil de lembrar: 9h, 12h e 14h30 dão intervalos de 3, 2,5 e 2,5, e a espera é $(9 + 6{,}25 + 6{,}25)/16 \approx 1{,}34$ hora.

Quem respondeu só com a conta ganha metade. A outra metade é perguntar o que acontece no hospital às 14h30.
:::

::: exercicio 3. Diga "ainda não" em voz alta
Grave, em um minuto, a resposta de Iara ao professor Anselmo. Ouça e corrija. Depois peça a alguém que faça o papel do diretor e insista duas vezes.
:::
::: solucao
**Correção de 0 a 5.** Um ponto para cada: começou pelo que é bom e verdadeiro; disse o limite com número; ofereceu algo para a data dele; disse o que transformaria a resposta em sim; manteve o tom quando a pessoa insistiu.

Sinais de resposta fraca: pedir desculpas três vezes; falar de método por meio minuto; dizer "não é seguro" sem dizer para quem. Sinal de resposta ótima: o diretor consegue repetir, com as próprias palavras, o que falta.
:::

## Exercício de qualificação
::: exercicio Duas semanas e um corte
Um laboratório municipal de análises tem um tech lead com 10 horas por semana de revisão e uma especialista em estatística com 20 horas de atendimento. A secretaria avisa que perderá uma pessoa do time. Dados: a fila de revisão espera 9 horas de trabalho, em média; os laudos com erro caíram de 12 para 5 por mês desde que a especialista chegou, e no mesmo período foi trocado um equipamento; três pessoas do time dizem, em entrevista, que "a especialista nunca tem tempo".

Escreva uma página para a secretaria: o que pode sair da semana de cada um, o que não pode, e o que você não sabe.
:::
::: solucao
Uma boa resposta não atribui a queda de erros só à especialista: o equipamento mudou junto. Diz que não dá para separar os dois efeitos e propõe olhar os erros por tipo, porque o equipamento novo só afetaria alguns.

Para o tech lead, repartir a revisão e abrir uma segunda janela reduz a espera sem mais horas. Para a especialista, as 20 horas de atendimento convivem com a frase "nunca tem tempo": as pessoas chegam ao mesmo tempo, ou voltam com a mesma pergunta. Uma página e uma hora marcada vêm antes de contratar ou cortar.

**Critérios, de 0 a 5.** (1) Separa coincidência de causa nos laudos. (2) Explica por que muito atendimento e queixa convivem. (3) Propõe cortes com nome e com o que se perde. (4) Diz o que não pode sair: a conferência de laudos. (5) Usa uma página, em palavras que a secretaria entende.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quando um time adota janelas fixas de revisão, a espera cai, e o que acontece com o tempo ao lado de quem está aprendendo?

**Método.** Quatro times, com a data de início sorteada. Seis semanas antes e seis depois. A espera sai dos registros da ferramenta; o tempo ao lado, de um diário curto.

**Ameaças.** Quatro times são poucos. As pessoas mudam por se saberem observadas. Um prazo grande no meio confunde tudo. Nada de comparar pessoas pelo nome no relatório.

# lembrar
## O que está firme, o que se discute e o que é escolha desta aula
**Mais firme.** Pessoas mais experientes passam uma parte maior dos dias em colaboração, em um estudo grande de uma empresa [@meyer2021]. A revisão cresce com a experiência, em questionários de dois ambientes [@bosu2017].

**Provado aqui, sob suposições.** A fórmula da espera com janelas, e que intervalos iguais são os melhores.

**Em discussão.** O que a inteligência artificial faz com a revisão no longo prazo. Os números são de percepção, do meio de 2026.

**Escolha da aula.** As duas semanas, a regra das duas janelas e a ordem das perguntas de Damião na quarta-feira.

**Até onde lemos.** Das 11 obras desta aula, duas foram lidas só no resumo, e as outras em partes.

## Três perguntas em aberto
1. Como é, medida por registro e não por memória, a semana de um tech lead? Não encontramos esse estudo nesta busca. Temos estudos de quem programa em geral e de gerentes.
2. Quantas horas inteiras por semana uma especialista precisa para não viver do que já sabia?
3. Contar o trabalho invisível muda a avaliação, ou só muda como a pessoa se sente?

## O que faria esta aula mudar de conselho
Medidas mostrando que tech leads que respondem na hora têm times mais rápidos **e** que aprendem mais. Ou que as horas longas da especialista não mudam a qualidade do que ela descobre.

## Para guardar
- O tech lead entrega horas picadas; a especialista defende horas inteiras.
- Antes do teclado, o risco. Se ele está contido, as mãos ficam no colo.
- "Ainda não" vem com o que já é verdade e com o que viraria sim.
- Sexta-feira: pronto, evitado, preocupa. Com o nome de quem fez.
