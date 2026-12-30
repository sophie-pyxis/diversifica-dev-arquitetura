# ideia
## Duas perguntas moram na mesma fila
A primeira passada juntou dois assuntos em uma frase: critérios antes, promessa na frente. Eles parecem um só porque disputam a mesma equipe. Por dentro, são perguntas diferentes, e cada uma pede uma conta própria.

A primeira é de **repartição**: entre pedidos novos, quem vai antes? Aqui existem interesses legítimos em conflito, e nenhuma medida resolve sozinha. A segunda é de **cumprimento**: o que já foi prometido está acontecendo? Aqui existe um fato a apurar, com número, prazo e margem de erro.

Misturar as duas produz dois defeitos opostos. Quem trata a promessa como mais um pedido deixa que ela perca para uma novidade brilhante. Quem trata o pedido como se fosse um fato apresenta uma escolha de valores com aparência de medição.

::: definicao Acordo medido, nesta aula
Um compromisso entre quem produz um dado e quem o usa, escrito em quatro partes: **o que** se promete, **como** se mede, **em que janela** de tempo e **o que acontece** com a fila quando a medida fica abaixo do combinado. Sem a quarta parte, existe um indicador, e não um acordo.
:::

A definição é da aula. Ela se apoia em uma distinção que Jeffrey Mogul e John Wilkes, do Google, fazem com clareza: o objetivo de serviço é uma condição sobre algo medido, e ele vira acordo quando ganha consequência [@mogul2019, p. 1]. Os dois acrescentam que a consequência também existe dentro da mesma empresa, sem multa nem advogado, e que pensar nela ajuda a escolher o que medir [@mogul2019, p. 2]. As siglas SLI, SLO e SLA e a entrada delas na lista de trabalho estão em [aula:podados]. Esta aula cuida do passo seguinte: o que fazer quando vários acordos e vários pedidos chegam juntos.

## Combinar antes é uma ideia que três áreas descobriram separadas
A regra de Joana, de combinar os pesos antes de ver os pedidos, tem parentes ilustres. Três disciplinas chegaram a ela por caminhos independentes, e cada uma explica um motivo que as outras não veem.

**A economia fala em custo de influência.** Paul Milgrom e John Roberts perguntaram por que uma organização não decide tudo no centro, com pessoas honestas e capazes. A resposta deles: onde alguém tem poder de decidir caso a caso, as outras pessoas passam a gastar tempo, esforço e criatividade tentando mover a decisão a seu favor [@milgrom1990, p. 80]. Esse gasto existe mesmo que ninguém minta e mesmo que o centro seja incorruptível. São três custos: o tempo gasto na disputa, as decisões piores que saem de informação enviesada e as regras rígidas criadas para conter a disputa [@milgrom1990, p. 80-83].

O argumento tem uma parte que toca direto na mesa de Joana. Prometer "vou ignorar a pressão" não funciona, porque a promessa não é sustentável: diante de um bom argumento, na hora, vale a pena abrir exceção, e todos sabem disso de antemão [@milgrom1990, p. 81]. O que ajuda é decidir a regra bem antes da aplicação, quando ainda não se sabe quem ganha com ela. Nesse momento, há pouco a disputar [@milgrom1990, p. 88].

**A saúde pública fala em justiça de processo.** Norman Daniels e James Sabin perguntaram como um sistema de saúde pode negar um tratamento e continuar legítimo, se as pessoas discordam de boa-fé sobre o que é justo. A proposta ficou conhecida como **responsabilidade pela razoabilidade**. Ela troca a busca do princípio correto por quatro condições: as razões precisam ser relevantes para gente de boa vontade; precisam ser públicas; precisa haver um caminho de recurso e revisão; e alguém precisa garantir as três primeiras [@reeleder2005; @badano2017].

**O direito fala em vinculação ao edital.** A lei brasileira de licitações põe entre os seus princípios o julgamento objetivo, a motivação e a vinculação ao edital. Quando a compra é julgada por técnica e preço, vence a maior pontuação que sai da ponderação das notas, com fatores objetivos que o edital já trazia escritos [@lei14133, art. 5º e 36]. O edital sai antes das propostas. Mudar o peso depois de abrir os envelopes contraria a regra que atraiu os concorrentes.

| Pergunta | Economia | Saúde | Direito |
|---|---|---|---|
| Por que combinar antes? | Para tirar o prêmio de quem pressiona | Para que quem perde possa aceitar o processo | Para tratar concorrentes como iguais |
| O que se teme? | Tempo gasto em disputa | Decisão sem razão declarada | Favorecimento |
| Quem fiscaliza? | O próprio desenho da regra | Uma instância que garante as condições | Tribunal, concorrente, cidadã |
| Onde a ideia falha? | A regra rígida perde informação boa | Razões vagas passam no teste | Fato novo depois do edital |

A última linha importa. Nenhuma das três tradições acha que combinar antes resolve tudo, e a parte sobre o que dá errado volta a cada falha.

## Porto Alegre escreveu a conta no regimento
O exemplo mais conhecido de pesos combinados, somados à vista e votados por quem espera nasceu no Brasil. Em 1989, a prefeitura de Porto Alegre começou a discutir o orçamento com a população. Dois anos depois, os critérios de repartição já tinham forma escrita, com notas de 1 a 4 e pesos de 1 a 3 [@azevedo2012, p. 160-162]. Neimar Azevedo reconstituiu a história em uma tese de doutorado na Universidade Federal de Minas Gerais, com os regimentos de vários anos em anexo.

No regimento de 2011, os três critérios gerais e os seus pesos eram estes [@azevedo2012, p. 314]:

| Critério | Peso | Nota 1 | Nota 4 |
|---|---|---|---|
| População total da região | 2 | até 25.000 habitantes | acima de 90.000 |
| Carência do serviço | 4 | até 14,99% | 76% em diante |
| Prioridade que a própria região deu ao tema | 5 | quarta prioridade | primeira prioridade |

Bernardo Pinheiro encontrou os mesmos pesos no regimento de 2018, em dissertação de mestrado na PUCRS [@pinheiro2021, p. 36]. A regra atravessou prefeitos de partidos diferentes.

::: exemplo Duas regiões inventadas, com a regra real
A região A tem 60.000 habitantes (nota 3), carência de 80% (nota 4) e escolheu o tema em segundo lugar (nota 3). A região B tem 100.000 habitantes (nota 4), carência de 20% (nota 2) e escolheu o tema em primeiro (nota 4).

A: $3 \times 2 + 4 \times 4 + 3 \times 5 = 37$. B: $4 \times 2 + 2 \times 4 + 4 \times 5 = 36$.

A região menor e mais carente fica um ponto à frente. Com peso 6 para a prioridade, as duas empatariam em 40. O peso é uma decisão política em forma de número.
:::

Quatro detalhes desse arranjo ensinam mais que a fórmula. **As faixas são ancoradas**: carência de 80% dá nota 4 para qualquer região, sem depender de quem faz a pergunta. **A regra era revista em época certa**: a discussão e a votação do regimento aconteciam entre novembro e janeiro, depois da repartição e antes do ciclo seguinte [@azevedo2012, p. 168]. **Critérios saíram**: o item sobre população em área de carência máxima foi excluído ainda nos anos 1990 [@azevedo2012, p. 165]. E **havia prestação de contas** do período anterior na mesma assembleia que escolhia as prioridades novas [@azevedo2012, p. 168].

Guarde o último detalhe. Ele é a versão pública da frase "a promessa atual vai na frente", e o que aconteceu quando ele falhou aparece mais adiante.

## "Peso" quer dizer duas coisas, e a confusão entre elas muda o resultado
Quando Joana diz "valor pesa 40", as pessoas na sala ouvem "valor é o mais importante". A conta faz outra coisa. Em uma soma, o peso diz quantos pontos de um critério compram um ponto de outro. Com 40 e 20, perder um ponto de valor se compensa com dois pontos de risco. O peso é uma **taxa de troca**.

Paolo Paruolo, Michaela Saisana e Andrea Saltelli mostraram, em seis índices internacionais, que a importância declarada e a influência real de cada componente quase nunca coincidem [@paruolo2012, p. 2-3]. Um critério em que todos tiram a mesma nota não muda a ordem de ninguém, tenha o peso que tiver. Um critério muito espalhado manda na lista com peso pequeno. A conclusão deles é dura: quem monta esses índices sabe que o peso não mede importância, e mesmo assim pergunta às pessoas como se medisse [@paruolo2012, p. 23].

Há um segundo motivo para cuidado. O peso só tem sentido junto com a régua. "Risco pesa 20" significa uma coisa se a nota 5 é "multa e processo" e outra se é "um e-mail desconfortável". Jamie Monat reuniu os estudos em que as pessoas deveriam ajustar o peso quando a amplitude da régua muda. Em todos os que ele encontrou, o ajuste ficou abaixo do necessário, e às vezes muito abaixo [@monat2009].

::: limite O que levar disso
Escrever a régua ao lado do peso é parte do acordo. "Valor 40" sem dizer o que são um valor 1 e um valor 5 é metade de uma regra.
:::

## "Consumidor interno" é uma metáfora útil até certo ponto
A expressão veio da gestão da qualidade e convida a tratar a colega do outro setor como cliente. Ela ajuda porque faz perguntar o que a outra pessoa precisa. Ela engana em três pontos.

O primeiro é a saída. Um cliente insatisfeito muda de loja. A recepção da Mãos Dadas não tem outra tabela de consultas para usar. O segundo é o dinheiro: ninguém paga, então o preço não avisa quando a demanda passou do limite. O terceiro é o lugar na hierarquia. Peter Mudie sustenta que o conceito é inadequado para empregados, dado o que se sabe da vida nas organizações e do lugar deles nela [@mudie2003].

A consequência prática é esta. No mercado, quem está mal atendido vai embora e o fornecedor percebe. Dentro de casa, quem está mal atendido se cala, faz uma planilha própria ou telefona, como Otto. **O silêncio de um consumidor interno não é sinal de satisfação.** Por isso o acordo medido substitui, em parte, o aviso que o preço daria.

## Seis vizinhos que se confundem com esta aula
| Assunto | Pergunta que ele responde | Onde está |
|---|---|---|
| Promessas viram itens | Que trabalho entra na lista? | [aula:podados] |
| Papel de quem ordena | Quem tem a palavra final? | [aula:donosdados3] |
| Contrato de dados | Que forma e que regras o dado tem? | [aula:contrato] |
| Orçamento de erro | Quanta falha cabe em um período? | [aula:slo] |
| Custo do atraso | Quanto se perde por semana de espera? | [aula:wsjf] |
| Fim de um produto | Vale continuar com ele? | [aula:revisaodados] |

O que sobra para cá é o encontro: uma equipe, vários pedidos com critérios diferentes e promessas antigas que podem estar falhando.

# imagine
## A van acerta no calendário e esconde quem escreveu o cartaz
**Onde acerta.** A regra foi feita em janeiro, sem saber quem pediria a van em um sábado de maio. É o que Milgrom e Roberts descrevem: longe da aplicação, há menos a disputar. E o cartaz fica na parede, onde quem perdeu pode conferir.

**Onde engana.** A associação usa uma **ordem**: primeiro consulta, depois viagem dividida, depois chegada. Quem tem consulta passa na frente de qualquer viagem dividida, por mais gente que ela leve. A cooperativa usa uma **soma**, em que muito de um critério compensa pouco de outro. São duas regras com consequências diferentes, e a escolha entre elas é uma decisão. A ordem protege quem tem consulta. A soma permite que três pedidos medianos ganhem de uma consulta.

**O que esconde.** Alguém estava na reunião de janeiro, e alguém não estava. Se a cuidadora que leva a mãe à fisioterapia trabalha no horário da reunião, "consulta" pode ter sido escrito sem lembrar de fisioterapia. Regra feita antes é imparcial em relação aos pedidos. Ela continua parcial em relação a quem a escreveu.

# preveja
## Prevemos que uma pessoa séria não mudaria o critério, e ela muda
A maioria das pessoas acredita que perceberia se estivesse ajustando a regra ao candidato preferido. Eric Uhlmann e Geoffrey Cohen testaram isso em Yale, com um assunto em que o erro custa caro: contratação.

No primeiro experimento, as pessoas avaliaram uma candidatura a chefe de polícia. Parte recebeu alguém com muita rua e pouco estudo; parte, o contrário. O nome era de homem ou de mulher. Quando o homem tinha estudo, estudo passou a ser importante para o cargo. Quando ele não tinha, estudo perdeu importância. Para a mulher, esse favor não apareceu [@uhlmann2005, p. 475-476]. As pessoas não mentiram sobre o currículo de ninguém. Elas mexeram no **peso**.

Dois resultados interessam a quem prioriza trabalho. O primeiro: quem se dizia mais objetivo foi quem mais favoreceu o homem ao construir o critério [@uhlmann2005, p. 476]. Sentir-se imparcial não protegeu. O segundo veio no terceiro experimento, com 117 visitantes de uma praia e de uma feira. Metade disse o que era importante para o cargo **antes** de ver a candidatura. Nesse grupo, a diferença entre o homem e a mulher deixou de ser detectada [@uhlmann2005, p. 478].

::: limite O que o experimento permite dizer sobre a sua fila
São amostras pequenas, de estudantes e visitantes, com candidaturas inventadas, em um só país, e alguns efeitos aparecem em um grupo e não em outro. O assunto é gente, e não pedidos de dados. O que se leva é o mecanismo: o critério se dobra sem que a pessoa perceba, e o compromisso anterior tira a oportunidade. A aplicação à lista de trabalho é inferência desta aula.
:::

## Prevemos que a maior nota de valor vai ganhar, e ela pesa menos do que parece
Na primeira passada, muita gente aposta no painel, que tem 5 em valor. O erro de intuição é olhar o peso maior e esquecer o tamanho das diferenças. Em valor, o painel ganha da agenda por um ponto: 40 na soma. Em reuso, perde por quatro pontos: 120. O critério de peso 30 decidiu a disputa porque é nele que os dois pedidos mais se afastam.

Um jeito de treinar o olho: antes de multiplicar, escreva a **diferença** entre os dois pedidos em cada critério. Depois multiplique as diferenças. A disputa aparece inteira em uma linha.

$$ \text{agenda} - \text{painel} = 40(-1) + 30(4) + 20(1) + 10(-1) = 90 $$

```svg alt="Quatro barras a partir de uma linha central: valor menos 40 e leveza menos 10 favorecem o painel; reuso mais 120 e risco mais 20 favorecem a agenda; saldo de 90" legenda="Cada barra já está multiplicada pelo peso. O reuso sozinho cobre as duas vantagens do painel e ainda sobra."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">diferença entre a agenda e o painel</text><path d="M200 38V214" stroke="#94a3b8" stroke-width="2"/><rect x="154.0" y="44" width="46.0" height="28" rx="4" fill="#fb8b8b"/><text x="146.0" y="64" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">−40</text><text x="210" y="64" font-size="15" text-anchor="start" fill="#e6edf3">valor</text><rect x="200.0" y="87" width="138.0" height="28" rx="4" fill="#34d399"/><text x="346.0" y="107" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">+120</text><text x="190" y="107" font-size="15" text-anchor="end" fill="#e6edf3">reuso</text><rect x="200.0" y="130" width="23.0" height="28" rx="4" fill="#34d399"/><text x="231.0" y="150" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">+20</text><text x="190" y="150" font-size="15" text-anchor="end" fill="#e6edf3">risco</text><rect x="188.5" y="173" width="11.5" height="28" rx="4" fill="#fb8b8b"/><text x="180.5" y="193" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">−10</text><text x="210" y="193" font-size="15" text-anchor="start" fill="#e6edf3">leveza</text><text x="100" y="238" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">a favor do painel</text><text x="300" y="238" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">a favor da agenda</text><text x="200" y="272" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">saldo: 90 pontos para a agenda</text></svg>
```

## Prevemos que entregar mais compensa ter falhado antes
Quando uma promessa falha, a tentação é compensar com algo maior: "atrasou, mas agora vai ser a cada hora". Ayelet Gneezy e Nicholas Epley compararam promessas quebradas, cumpridas e superadas. Quebrar derruba a avaliação de quem prometeu. Superar quase não acrescenta nada em relação a cumprir [@gneezy2014].

Em um dos experimentos, 60 estudantes receberam ajuda de alguém que prometeu resolver dez quebra-cabeças e resolveu cinco, dez ou quinze [@booth2014]. Quem recebeu quinze não ficou mais contente que quem recebeu dez, nem achou que houve mais esforço.

Para Joana, a leitura é direta. O esforço extra na agenda não apaga dois dias de atraso na tabela. Cumprir os 30 minutos rende mais confiança do que prometer os 60 por hora. A ressalva: são promessas entre pessoas, em laboratório, e aqui há um acordo entre equipes que dura anos.

## Prevemos que dez dias contam a história
Oito dias dentro do combinado em dez parecem prova de que a promessa quebrou. A reação oposta também é comum: "foram dois dias, isso é azar". As duas previsões podem estar certas ao mesmo tempo, porque respondem a perguntas diferentes. A parte seguinte separa as duas com números.

# rodar
## A conta inteira cabe em uma linha, e a linha revela o ponto de virada
Chame de $s_i(p)$ a nota do pedido $p$ no critério $i$ e de $w_i$ o peso. O total é uma soma ponderada:

$$ S(p) = \sum_{i=1}^{n} w_i\, s_i(p), \qquad w_i \ge 0, \qquad \sum_i w_i = 100 $$

Os totais da primeira passada saem daí: 380, 310 e 290. A mesma fórmula responde a uma pergunta mais útil que "quem ganhou": **que pesos fariam outro ganhar?**

::: teorema Quando o painel passa a agenda
Com as notas do caso e pesos que somam 100, o painel fica à frente da agenda se, e somente se, $5r + 2k < 100$, em que $r$ é o peso do reuso e $k$ o do risco.
:::
::: demonstracao
Sejam $v, r, k, l$ os pesos de valor, reuso, risco e leveza. O painel menos a agenda dá $v(5-4) + r(1-5) + k(1-2) + l(4-3) = v - 4r - k + l$. Como $v + l = 100 - r - k$, a diferença vale $100 - 5r - 2k$. Ela é positiva exatamente quando $5r + 2k < 100$.
:::

A desigualdade diz algo que ninguém na sala enxergava. Valor e leveza somem da condição: importa quanto se dá, juntos, a reuso e a risco. Com risco em 20, o painel só passa se o reuso cair abaixo de 12. O combinado era 30. No episódio da ata, com reuso 10 e risco 10, a conta dá 70, e o painel ganha.

Faça o mesmo com o CPF. Ele passa a agenda quando $5k + 3l > 200$. Com leveza em 10, o risco precisaria pesar mais de 34. Essa é uma conversa que vale ter com Naira e com o jurídico: "vocês acham que evitar esse dano deve pesar 35 em 100?". É bem mais honesta que discutir se a nota é 5.

```svg alt="Régua do peso do reuso de 0 a 50, com o risco em 20: até 12 o painel fica à frente da agenda; acima de 12, a agenda; o peso combinado é 30" legenda="A distância entre 30 e 12 diz quanta discordância sobre o peso esta decisão aguenta."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">peso do reuso, com o risco fixo em 20</text><rect x="30.0" y="80" width="81.6" height="44" fill="#6aaeff"/><rect x="111.6" y="80" width="258.4" height="44" fill="#2b6a53"/><text x="70.8" y="108" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">painel</text><text x="172.8" y="108" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">agenda vence</text><path d="M30.0 124v10" stroke="#94a3b8" stroke-width="2"/><text x="30.0" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">0</text><path d="M111.6 124v10" stroke="#94a3b8" stroke-width="2"/><text x="111.6" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">12</text><path d="M234.0 124v10" stroke="#94a3b8" stroke-width="2"/><text x="234.0" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">30</text><path d="M370.0 124v10" stroke="#94a3b8" stroke-width="2"/><text x="370.0" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">50</text><path d="M111.6 80V58" stroke="#facc15" stroke-width="3"/><text x="111.6" y="52" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">virada: 12</text><path d="M234.0 80v44" stroke="#facc15" stroke-width="4"/><path d="M234.0 160v18" stroke="#facc15" stroke-width="3"/><text x="234.0" y="196" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">combinado: 30</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M234.0 70H125.2"/></circle><text x="200" y="230" font-size="15" text-anchor="middle" fill="#e6edf3">Distância até a virada: 18 pontos.</text></svg>
```

## Os pesos aguentam um empurrão, e não aguentam uma troca de valores
Quanto a ordem depende dos pesos? Sorteamos 400 mil conjuntos de quatro pesos que somam 100, todos igualmente prováveis, e contamos quem ficou em primeiro. Depois repetimos sorteando perto do combinado, com cada peso até 10 pontos para cima ou para baixo.

| Pesos | Agenda em 1º | CPF em 1º | Painel em 1º |
|---|---|---|---|
| Qualquer conjunto possível | 40% | 45% | 15% |
| Até 10 pontos em torno do combinado | mais de 99,9% | menos de 0,1% | nenhum caso |

As duas linhas parecem se contradizer e se completam. Entre pessoas que concordam mais ou menos com os pesos da cooperativa, a agenda é uma escolha firme. Entre todas as opiniões possíveis sobre o que importa, ela nem é a mais frequente. **A firmeza da ordem vem do acordo sobre os pesos, e não da matemática.** Se um dia Naira defender que risco e valor devem se inverter, a robustez calculada hoje não serve de resposta.

E se ninguém quisesse discutir pesos? Com 25 para cada critério, agenda e CPF empatam em 350, e o painel fica com 275. Robyn Dawes mostrou, em previsões que dá para conferir depois, que pesos iguais vão surpreendentemente bem perto dos pesos ótimos; o mérito maior está em escolher bem os critérios e saber para que lado cada um aponta [@dawes1979, p. 572-574]. Vale como desconfiança saudável de quem briga por 35 contra 40. Não vale como prova para esta aula: Dawes tinha um resultado para comparar, como a avaliação dos estudantes anos depois, e a fila de Joana não tem gabarito.

## As notas balançam mais que os pesos
As equipes discutem peso por horas e aceitam notas em segundos. O risco está do outro lado. Suponha que cada nota possa estar errada em um ponto, para mais ou para menos, com a mesma chance, sem sair de 1 a 5. São 531.441 combinações, e dá para contar todas.

| O que acontece | Em quantas combinações |
|---|---|
| A agenda continua em primeiro | 81% |
| O CPF continua à frente do painel | 54% |
| A ordem inteira se mantém | 40% |

O primeiro lugar resiste bem. O segundo contra o terceiro é quase cara ou coroa. Os 20 pontos entre CPF (310) e painel (290) cabem inteiros em um único ponto de reuso ou em meio ponto de valor. Quem apresenta "310 contra 290" como diferença real está lendo ruído.

::: exemplo O que Joana escreve na ata
"A agenda é a primeira com folga. Entre CPF e painel, a conta não distingue. Decidimos pelo CPF, porque o dano de um vazamento não se desfaz." A segunda frase é honesta, e a terceira é a decisão de verdade. O motivo importa mais que os 20 pontos.
:::

## A média dos pesos esconde quem discorda
Os pesos da cooperativa são um acordo. Antes do acordo, cada área tinha os seus. Imagine estes, inventados, e refaça os totais.

| Pesos (valor, reuso, risco, leveza) | Agenda | CPF | Painel | Primeiro |
|---|---|---|---|---|
| Recepção: 20, 60, 10, 10 | 430 | 310 | 210 | agenda |
| Privacidade: 20, 10, 60, 10 | 280 | 410 | 210 | CPF |
| Diretoria: 70, 10, 10, 10 | 380 | 260 | 410 | painel |
| Média das três | 363 | 327 | 277 | agenda |

Cada área tem um favorito diferente, e a média escolhe a agenda. A matemática é tranquila: como a soma é linear, o total com os pesos médios é a média dos totais. A agenda ganha porque é a segunda opção de quem não a pôs em primeiro. É um bom motivo para escolhê-la.

O que a média esconde é o tamanho do desacordo. Com os pesos 37, 27, 27 e 10 na parede, parece que todas pensam parecido. Na verdade, a diretoria dá a valor mais que o triplo do que as outras dão, e a privacidade dá a risco seis vezes mais. Publique também a tabela de cima. Quem lê "363" não sabe que duas das três áreas preferiam outra coisa. Quem lê a tabela sabe, e sabe por quê.

## Sem o reuso, o painel ganha
Agora um teste que quase ninguém faz: tirar um critério e ver o que cai. Sem reuso, os outros três pesos sobem na mesma proporção até somar 100. A agenda fica com 329, o CPF com 314 e o painel com **371**. O último vira primeiro.

Então toda a decisão está apoiada no reuso, e a pergunta passa a ser o que ele mede. Reuso é quantas áreas o trabalho serve. Valor é quanto ele vale. Mas quanto ele vale **para quem**? Se a nota de valor já considera todas as áreas atendidas, o reuso conta a mesma coisa pela segunda vez, e a agenda está levando pontos em dobro.

Isso tem nome, **dupla contagem**, e aparece onde há muito mais método que em uma cooperativa. Rob Baltussen e outras 22 autorias examinaram 35 estudos que usaram somas de pontos para escolher tratamentos de saúde. Em 25 deles, pelo menos um critério era contado duas vezes [@baltussen2019, p. 1286].

O conserto está na definição. Escreva **valor** como "quanto melhora a decisão de **uma** área que usa, na média", e **reuso** como "quantas áreas usam". Assim as duas notas respondem a perguntas separadas. Com essa definição, o 5 do painel e o 4 da agenda precisam ser refeitos, e é melhor descobrir isso antes da reunião.

## Dez dias: o mesmo 8 em 10 responde a duas perguntas
A tabela prometeu no máximo 30 minutos de atraso em 95% dos dias. Em dez dias, cumpriu em oito. Há duas perguntas possíveis.

**Pergunta 1: o combinado foi cumprido nesta janela?** É contabilidade. Dez dias com 95% admitem meio dia de falha, ou seja, nenhum. Houve duas falhas. A resposta é não, com certeza total, e ninguém precisa de estatística. Repare no efeito escondido: em uma janela de dez dias, "95%" quer dizer 100%. O número parece dar folga e não dá.

**Pergunta 2: o processo está pior do que prometemos?** É inferência. Um processo que falha em 5% dos dias, sem ninguém ter estragado nada, produz duas ou mais falhas em dez dias com esta probabilidade:

$$ \Pr[X \ge 2] = 1 - 0{,}95^{10} - 10 \times 0{,}05 \times 0{,}95^{9} \approx 0{,}086 $$

Quase uma em cada doze janelas. Suspeito, e longe de prova. Os métodos de calcular a margem nem concordam: para 8 em 10, o intervalo de Wilson vai de 49% a 94%, e o de Clopper-Pearson, de 44% a 97%. Um deixa 95% de fora por pouco; o outro inclui. Lawrence Brown, Tony Cai e Anirban DasGupta compararam esses intervalos e recomendam o de Wilson para amostras pequenas [@brown2001]. Quando dois métodos sérios divergem sobre o seu número, o problema é o tamanho da amostra.

As duas perguntas levam a ações diferentes. A primeira manda avisar quem usa e olhar o que houve nos dois dias. A segunda decidiria algo maior, como reescrever a carga da tabela, e para isso dez dias são pouco. A primeira passada está certa em pôr a promessa na frente, e certa também em pedir mais dados.

```svg alt="Dez quadrados com os atrasos de cada dia; o quarto, 40, e o oitavo, 55, passam do limite. Abaixo, duas caixas: a janela não foi cumprida; sobre o processo, ainda não dá para concluir" legenda="Os mesmos dez números alimentam duas respostas. A de cima é um fato sobre a janela. A de baixo é um palpite sobre o processo, e ainda fraco."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">atraso de cada dia, em minutos; limite 30</text><rect x="18" y="38" width="32" height="40" rx="5" fill="#2b6a53"/><text x="34" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">12</text><rect x="55" y="38" width="32" height="40" rx="5" fill="#2b6a53"/><text x="71" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">25</text><rect x="92" y="38" width="32" height="40" rx="5" fill="#2b6a53"/><text x="108" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">18</text><rect x="129" y="38" width="32" height="40" rx="5" fill="#fb8b8b"/><text x="145" y="64" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">40</text><text x="145" y="98" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">x</text><rect x="166" y="38" width="32" height="40" rx="5" fill="#2b6a53"/><text x="182" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">22</text><rect x="203" y="38" width="32" height="40" rx="5" fill="#2b6a53"/><text x="219" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">28</text><rect x="240" y="38" width="32" height="40" rx="5" fill="#2b6a53"/><text x="256" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">15</text><rect x="277" y="38" width="32" height="40" rx="5" fill="#fb8b8b"/><text x="293" y="64" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">55</text><text x="293" y="98" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">x</text><rect x="314" y="38" width="32" height="40" rx="5" fill="#2b6a53"/><text x="330" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">20</text><rect x="351" y="38" width="32" height="40" rx="5" fill="#2b6a53"/><text x="367" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">19</text><rect x="14" y="112" width="372" height="80" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="28" y="137" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">1. O combinado foi cumprido na janela?</text><text x="28" y="159" font-size="15" text-anchor="start" fill="#e6edf3">Não. A folga era zero e houve 2 falhas.</text><text x="28" y="180" font-size="15" text-anchor="start" fill="#a9b7c6">É um fato. Avise e procure a causa.</text><rect x="14" y="206" width="372" height="80" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="28" y="231" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">2. O processo piorou?</text><text x="28" y="253" font-size="15" text-anchor="start" fill="#e6edf3">Talvez. Isso acontece em 1 de cada 12</text><text x="28" y="274" font-size="15" text-anchor="start" fill="#a9b7c6">janelas de um processo que está bem.</text></svg>
```

## Quantos dias, então?
Depende do que você quer perceber. Escolha um limite de falhas que um processo bom, com 5% de falha, só ultrapasse em até 5% das janelas. Depois pergunte com que chance o alarme toca se o processo tiver piorado.

| Dias na janela | O alarme toca com | Percebe piora para 10% de falha | Percebe piora para 20% |
|---|---|---|---|
| 10 | 3 falhas | 7% | 32% |
| 22 | 4 falhas | 17% | 67% |
| 60 | 7 falhas | 39% | 97% |
| 250 | 19 falhas | 92% | quase 100% |

Um mês de dias úteis pega um desastre em dois terços das vezes e quase nunca pega uma piora moderada. Para afirmar, com 95% de confiança, que a tabela cumpre **pelo menos** 95%, seriam precisos 59 dias seguidos sem uma única falha, porque $0{,}95^{59} < 0{,}05 < 0{,}95^{58}$.

::: limite A conta supõe dias independentes
O modelo trata cada dia como uma moeda separada. Atrasos costumam vir em grupo: o fechamento do mês, a semana da campanha, o servidor cheio. Com dias que se parecem, 60 dias valem menos que 60 observações. Olhe **quando** as falhas acontecem antes de contar quantas são.
:::

Mogul e Wilkes acrescentam que a porcentagem também esconde a forma da falha: muitos atrasos curtos e um atraso longo podem dar o mesmo número, e quem usa sente coisas diferentes [@mogul2019, p. 3]. Nos dados de Joana, os oito dias bons ficaram entre 12 e 28 minutos, e os dois ruins, em 40 e 55. Vale perguntar a Otto o que muda para ele com 40 e o que muda com 55.

## Uma promessa em cima de outra não pode ser melhor que a de baixo
Falta explicar por que a tabela vem antes da agenda. A agenda a cada hora seria construída sobre a mesma tabela.

::: teorema A promessa de cima é limitada pela de baixo
Se o serviço $B$ só funciona nos dias em que $A$ funciona e também o passo próprio de $B$ funciona, então $\Pr[B] \le \Pr[A]$, quaisquer que sejam as dependências entre as falhas.
:::
::: demonstracao
O acontecimento "$B$ funciona" está contido no acontecimento "$A$ funciona": em todo dia em que $B$ deu certo, $A$ deu certo. A probabilidade de uma parte nunca passa da probabilidade do todo.
:::

Se a tabela cumpre 80%, nenhuma engenharia na agenda entrega 95%. Se as falhas forem independentes e o passo da agenda cumprir 95% sozinho, o conjunto fica em $0{,}80 \times 0{,}95 = 76\%$. Prometer a Otto algo que depende de uma base falhando é fabricar a próxima promessa quebrada.

O teorema tem uma condição, "só funciona nos dias em que $A$ funciona", e ela abre uma saída. Se a agenda puder ler direto do sistema de marcação, sem passar pela tabela, o limite desaparece. "A promessa na frente" deixa de ser regra quando o pedido novo não depende dela. Volte a isso na parte sobre o que dá errado.

# linhas
## A soma só funciona sob cinco condições, e elas podem ser conferidas
Uma soma ponderada parece neutra. Ela supõe muita coisa sobre o que as pessoas valorizam. Kevin Marsh e colegas examinaram o uso dessas somas na escolha de tratamentos e apontaram três falhas recorrentes: critérios que se sobrepõem, pesos sem ligação com a régua e custo misturado com benefício [@marsh2018]. Juntando as exigências deles com as da parte anterior, chega-se a uma lista de conferência.

| Condição | Pergunta de teste | Na Mãos Dadas |
|---|---|---|
| Sem sobreposição | Dá para subir em um critério sem subir no outro? | Valor e reuso se tocam; precisa de definição |
| Independência de preferência | A troca entre dois critérios muda conforme o nível de um terceiro? | Leveza interessa se o valor for 1? Falha |
| Régua ancorada | Duas pessoas dão a mesma nota lendo a régua? | A régua não estava escrita |
| Peso ligado à amplitude | O peso foi dado olhando o pior e o melhor caso? | Não consta |
| Esforço separado do ganho | O custo está sendo somado ao benefício? | Leveza entra como mais um ponto |

A segunda condição é a mais técnica e a que mais surpreende. **Independência de preferência** quer dizer que o quanto você aceita trocar entre dois critérios não muda com o nível dos outros. Na fila de Joana, ela falha: pouco trabalho é uma vantagem quando o pedido vale alguma coisa. Quando o pedido não vale nada, pouco trabalho é irrelevante.

## Uma régua que duas pessoas leem do mesmo jeito
A terceira condição é a mais barata de consertar. Esta régua foi escrita para a cooperativa e pode ser copiada como ponto de partida. As âncoras falam de fatos que dá para verificar, e não de adjetivos.

| Nota | Valor, para uma área | Reuso | Risco evitado | Leveza |
|---|---|---|---|---|
| 1 | Nenhuma decisão identificada | Uma área | Nenhum dano descrito | Mais de um trimestre |
| 2 | Muda uma decisão por ano | Uma área e uma interessada | Retrabalho interno | De seis a doze semanas |
| 3 | Muda uma decisão por mês | Duas áreas | Erro no atendimento, reversível | De três a cinco semanas |
| 4 | Muda uma decisão por semana | Três áreas | Prejuízo a pessoas, reparável | Uma ou duas semanas |
| 5 | Muda decisões todos os dias | Quatro áreas ou mais | Dano que não se desfaz | Menos de uma semana |

Agora aplique a régua ao caso. A agenda serve a quatro áreas: reuso 5, confirmado. O painel de Sérgio serve para remanejar gente entre clínicas. Suponha que ele, perguntado, diga que toma essa decisão uma vez por mês. Pela régua, o valor é 3, e não 5. O total cai de 290 para 210. Ninguém rebaixou Sérgio. A nota 5 tinha sido dada sem régua, e "todo mundo concordou" porque ninguém perguntou o que 5 queria dizer.

A régua também mostra os seus limites. Entre "por mês" e "por semana" há um fator de quatro; entre "por semana" e "todos os dias", um fator de cinco. Os degraus não têm o mesmo tamanho, e a soma os trata como se tivessem. Isso é tolerável para separar grupos de pedidos, e perigoso para decidir por 10 pontos.

## O teste do melado: um pedido inútil pode ganhar?
Marsh e colegas citam um teste proposto por Alec Morton. Melado não cura varíola. Se a sua fórmula puder dar nota alta a um tratamento sem efeito nenhum, a fórmula está errada, por mais participativa que tenha sido a escolha dos pesos [@marsh2018]. No caso que eles examinam, um tratamento sem ganho de saúde poderia chegar a 0,914 de um máximo de 1.

Aplique na Mãos Dadas. Invente um pedido que não melhora decisão nenhuma: valor 1. Ele aparece em todas as áreas (reuso 5), evita um risco apontado por alguém (5) e é leve (5). Um cabeçalho padronizado em todos os relatórios, digamos.

$$ 40 \times 1 + 30 \times 5 + 20 \times 5 + 10 \times 5 = 340 $$

O cabeçalho fica em segundo, na frente do CPF e do painel. A soma reprovou no teste do melado. Há três consertos, do mais leve ao mais fundo.

1. **Um piso.** Pedido com valor 1 não entra na conta. Volta para quem pediu, com a pergunta de Joana: "que decisão isso muda?".
2. **Uma multiplicação.** Se valor e reuso são "quanto melhora cada decisão" e "quantas decisões", o ganho total é o produto dos dois, e não a soma. Vinte áreas vezes zero dá zero. Isso exige que as notas sejam quantidades de verdade: multiplicar notas de 1 a 5, que só indicam ordem, troca um defeito por outro.
3. **Separar esforço de ganho.** Some só o que é ganho e olhe o esforço ao lado, como preço. Dividir ganho por esforço é assunto de [aula:wsjf], com os limites em [aula:wsjfconta].

## Quem dá a própria nota nunca perde por exagerar
A fórmula tem outra propriedade, e ela explica por que as notas de valor sobem com os anos.

::: teorema Exagerar é uma estratégia segura
Se o total é uma soma com pesos positivos e cada área declara a nota do próprio pedido, aumentar essa nota nunca piora a posição do pedido, seja qual for a nota das outras.
:::
::: demonstracao
Seja $w > 0$ o peso do critério. Subir a nota declarada em $d > 0$ soma $w d$ ao total do próprio pedido e não altera nenhum outro total. Todo pedido que estava atrás continua atrás. Todo pedido que estava à frente continua à frente ou é ultrapassado. A posição não piora.
:::

Agora imagine que todas as áreas percebam isso e declarem valor 5. Agenda: 420. CPF: 430. Painel: 290. A ordem mudou, e o critério de maior peso deixou de separar qualquer pedido de outro. É o caso da nota igual para todos descrito por Paruolo e colegas: peso 40 no papel, influência zero na lista.

Ninguém precisa agir de má-fé. Cada área conhece o próprio pedido melhor e acredita nele. Rupert Freeman e colegas estudam o problema em orçamentos participativos e notam que a média é manipulável: quem quer 60% para uma causa declara 100% para puxar o resultado [@freeman2021]. Eles constroem regras em que declarar a verdade é a melhor resposta, todas parentes da mediana, e mostram que essas regras cobram um preço em outra qualidade desejável. Não existe regra sem custo.

O remédio de uma cooperativa é organizacional:

- **Quem pede descreve; quem não pediu dá a nota**, lendo a régua ancorada.
- **Âncoras com exemplo real.** "Valor 5: mudou uma decisão de atendimento toda semana no último trimestre."
- **Mediana de três avaliadoras** no lugar da média. Uma nota extrema deixa de puxar o resultado.
- **Conferência depois.** Seis meses após a entrega, comparar o valor previsto com o uso. Quem sabe que haverá conferência exagera menos. Esta última frase é hipótese da aula, e o projeto de pesquisa do fim propõe testá-la.

## O pedido mediano em tudo pode nunca vencer
A primeira passada avisou que uma nota única esconde trocas. Dá para mostrar um caso extremo. Imagine só dois critérios e três pedidos: A tira 5 e 1, B tira 1 e 5, e C tira 2 e 2.

C não é pior que A em tudo, porque ganha no segundo critério. Também não é pior que B em tudo. Nenhum domina C. Mesmo assim:

::: teorema Existe pedido não dominado que nenhum peso leva ao topo
Para pesos $w$ e $1-w$, com $0 \le w \le 1$, o total de C é sempre 2, e o maior entre os totais de A e B é pelo menos 3.
:::
::: demonstracao
C soma $2w + 2(1-w) = 2$. A soma $5w + (1-w) = 1 + 4w$. B soma $w + 5(1-w) = 5 - 4w$. A média de A e B é $(1 + 4w + 5 - 4w)/2 = 3$. O maior de dois números nunca é menor que a média deles. Logo o maior é pelo menos 3, e C fica atrás para qualquer $w$.
:::

Com notas de 1 a 5, C parece fraco mesmo. Mas suponha que 1 signifique "inaceitável". Então A e B têm cada um um defeito inaceitável, e C é o único que serve a todas as áreas. A soma o elimina sem que ninguém veja, seja qual for o peso escolhido. A revisão de Sali Alsafadi, Sanaa Alwidian e Khalid Elgazzar, já citada na primeira passada, encontrou somas ou parentes delas em 33 dos 56 estudos de priorização que leram. Nenhum dos 56 mediu o que essa escolha faz com a estabilidade da ordem ou com a clareza da decisão [@alsafadi2026, p. 15 e 20].

Pedidos equilibrados merecem um olhar à parte. Antes de aceitar a ordem, pergunte: "existe algum pedido sem nenhuma nota 1 que ficou para trás?".

## Três camadas em vez de uma lista
Juntando as peças, o desenho que resiste melhor tem camadas. A equipe de Baltussen chama isso de análise com **regras de decisão**: a comissão usa algumas regras curtas para o que não se troca e conversa sobre o resto. Holanda e Reino Unido decidem assim sobre tratamentos, embora usem outro nome [@baltussen2019, p. 1286].

1. **Portão.** Obrigação legal, segurança de pessoas, incidente em curso. Não recebe nota. Recebe responsável e data.
2. **Promessa.** Acordos abaixo da meta na janela. Não competem com pedidos por pontos. Ocupam uma parte reservada do trabalho até voltarem à meta, com uma exceção escrita quando for o caso.
3. **Pedido.** Aqui entra a soma, com régua, piso e os critérios à vista.

```svg alt="Três faixas empilhadas ligadas por setas: portão, com data; promessa, com capacidade reservada; pedido, com nota" legenda="Leia de cima para baixo. Um item só disputa pontos se não pertencer às duas camadas de cima."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="14" y="14" width="372" height="70" rx="10" fill="#3a1d22" stroke="#fb8b8b" stroke-width="2.5"/><text x="28" y="42" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">1. Portão</text><text x="28" y="67" font-size="15" text-anchor="start" fill="#e6edf3">obrigação legal, segurança, incidente: data</text><path d="M200 84v14" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 106l-6 -10h12z" fill="#94a3b8"/><rect x="14" y="106" width="372" height="70" rx="10" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="28" y="134" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">2. Promessa</text><text x="28" y="159" font-size="15" text-anchor="start" fill="#e6edf3">acordo abaixo da meta: parte reservada</text><path d="M200 176v14" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 198l-6 -10h12z" fill="#94a3b8"/><rect x="14" y="198" width="372" height="70" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="28" y="226" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">3. Pedido</text><text x="28" y="251" font-size="15" text-anchor="start" fill="#e6edf3">trabalho novo: nota, régua e conversa</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M370 24V258"/></circle><text x="200" y="308" font-size="15" text-anchor="middle" fill="#e6edf3">Só a terceira camada usa pontos.</text></svg>
```

A ordem das camadas é, ela própria, uma escolha de valores. Dizer que uma obrigação legal não recebe nota significa que nenhum ganho de reuso a compensa. Quase todo mundo concorda com isso. Dizer que qualquer promessa falhando passa na frente de qualquer pedido é mais discutível, e a parte seguinte discute.

No Brasil, o CPF nos registros tem um candidato claro para a camada do portão. A LGPD manda adotar medidas de segurança aptas a proteger dados pessoais de acesso não autorizado, desde a concepção do produto até a execução [@lgpd, art. 46]. Se o texto obriga **aquela** mudança, naquele prazo, é pergunta jurídica, com resposta que depende de quem acessa, de para que serve e das medidas já existentes. Por isso Naira pede o jurídico, e não uma nota melhor. Quem responde é uma advogada ou um advogado, e não esta aula.

## O acordo medido, preenchido
Uma folha é suficiente. Esta é a da tabela de consultas, com os dados do caso fictício.

| Campo | Texto |
|---|---|
| Serviço | Tabela de consultas, usada por recepção, faturamento, farmácia e transporte |
| Promessa | Atraso de até 30 minutos em relação ao sistema de marcação |
| Medida | Hora da última linha carregada menos hora da marcação, às 7h, por dia útil |
| Quem mede | Um registro automático que a recepção também consegue abrir |
| Janela | 60 dias úteis, móvel; folga de 3 dias |
| Fora da conta | Queda geral da rede das clínicas, registrada como incidente |
| Consequência | Folga gasta: o próximo item da equipe é a causa das falhas, antes de pedido novo |
| Exceção | Obrigação legal e risco a pessoas; motivo na ata, assinado por Joana |
| Aviso | Mensagem às quatro áreas até as 7h30 do dia em que falhar |
| O que a tabela não promete | Valer depois das 18h; servir para cobrança |
| Revisão | A cada trimestre, depois da rodada de pedidos e antes da seguinte |

Quatro linhas costumam faltar nos modelos prontos. **Quem mede** evita que a equipe seja a única a julgar a si mesma: Mogul e Wilkes recomendam medidas que o cliente consiga verificar sozinho [@mogul2019, p. 3]. **Consequência** transforma número em decisão. **O que não promete** poupa brigas futuras. **Aviso** cuida de quem está na ponta: Otto suporta melhor um atraso anunciado do que uma surpresa.

Repare na folga. Com 95% de 60 dias, cabem 3 falhas. Uma janela de 10 dias não teria folga nenhuma, e a promessa viraria outra sem ninguém notar.

## Como uma política pública de folga trata a fila
O livro de práticas de confiabilidade do Google traz um exemplo completo de política. Quando a folga de quatro semanas acaba, param as mudanças, menos as urgentes e as de segurança, até o serviço voltar à meta [@thurgood2018]. O mesmo texto diz três coisas que as versões resumidas perdem.

**Ela não é castigo.** O objetivo declarado é dar permissão para a equipe cuidar da confiabilidade quando o dado mostra que isso importa mais. **Ela distingue a causa.** Se a folga foi gasta por uma falha de rede da empresa inteira ou por outro time que já parou para consertar, a equipe pode seguir com os itens novos. **Ela diz quem desempata.** Havendo discordância sobre a conta ou a ação, uma pessoa com autoridade decide, e ela está nomeada.

A cooperativa pode copiar a estrutura e trocar os números. O que não deve copiar é a rigidez de parar tudo. O exemplo foi escrito para um jogo com lançamentos diários, em que a mudança é a maior fonte de falhas. Uma tabela que atrasa por causa de um arquivo recebido tarde não melhora só porque a equipe parou de fazer o painel.

## De ordem de chegada a critério: a fila que o Brasil já trocou
A primeira passada recusou a ordem de chegada em uma linha. Vale ver um caso em que um país fez essa troca, com vidas em jogo, e o resultado foi medido.

Até julho de 2006, no estado de São Paulo, o tempo de espera era o critério principal para receber um fígado de doador falecido. Dali em diante, passou a valer a gravidade, calculada por três exames de sangue, em um escore chamado MELD [@chaib2014]. A portaria federal é de maio do mesmo ano. A ordem de chegada, vigente desde 1997, já tinha sido um avanço: antes da lista única, cada equipe decidia sozinha quem transplantar. Em revisão publicada nos Cadernos de Saúde Pública, Edison Rodrigues-Filho, Cristiano Franke e José Roque Junges reúnem os estudos brasileiros. O maior deles, com quase seis mil pessoas, encontrou queda no tempo de espera e na mortalidade de quem estava na lista. Em um centro de Pernambuco, o tempo de espera caiu de 487 para 184 dias, e a sobrevida depois do transplante também caiu, de 93% para 83% [@rodriguesfilho2018].

Esta aula não compara uma tabela com um transplante. Compara o desenho das duas filas, e quatro lições atravessam.

1. **A ordem de chegada também é manipulável.** Quando os Estados Unidos usaram só o tempo de espera, em 1997, surgiu a inscrição precoce: pessoas entravam na lista antes de precisar, para acumular tempo [@rodriguesfilho2018]. Na fila de dados, o equivalente é abrir pedido "para guardar lugar".
2. **O critério bom em um ponto cobra em outro.** Atender primeiro o caso mais grave salva quem está na lista e pode piorar o resultado depois. Toda regra troca alguma coisa, e é preciso medir os dois lados.
3. **Uma régua objetiva pode ser torta.** A creatinina, um dos exames, superestima a função dos rins em mulheres, e o escore subestimava o risco delas. W. Ray Kim e colegas propuseram uma versão que corrige isso, com dados de todas as pessoas inscritas nos Estados Unidos entre 2016 e 2018 [@kim2021]. Ninguém tinha escrito "mulheres valem menos". A régua fazia isso sozinha.
4. **Quem não consegue atualizar os dados sai da disputa.** No Brasil, a pessoa precisa de exames recentes para seguir ativa na lista, e as equipes se concentram no Sul e no Sudeste [@rodriguesfilho2018]. Uma regra justa sobre uma base desigual reproduz a desigualdade.

A terceira lição tem tradução imediata para Joana. Se "valor" for medido por número de acessos, a farmácia, que abre a tabela duas vezes por dia para conferir medicamento controlado, sempre perderá do faturamento, que a abre duzentas vezes. A contagem é objetiva. E está torta.

## A rodada do trimestre, em noventa minutos
A primeira passada diz que o preço da nota é uma reunião por trimestre. Este roteiro cabe nela. Os tempos são sugestão da aula.

**Uma semana antes.** A régua e os pesos vigentes vão para todas as áreas. Quem quiser mudar um peso manda a proposta agora, com o motivo. Cada pedido chega em meia página: quem usa, que decisão muda, o que acontece se não for feito.

| Minutos | O que acontece | O que fica escrito |
|---|---|---|
| 0 a 15 | Prestação de contas: cada promessa, o medido e a folga | Promessas abaixo da meta, com causa conhecida ou a descobrir |
| 15 a 25 | Portão: o que é obrigação, com quem decide e data | Lista curta, sem nota |
| 25 a 40 | Propostas de peso, votadas para a **próxima** rodada | Pesos novos, data de início |
| 40 a 65 | Leitura das notas dadas por quem não pediu; correção de fatos | Nota, mediana e frase de justificativa |
| 65 a 80 | Totais, distâncias pequenas marcadas, conversa sobre os empates | Ordem proposta e motivo de cada exceção |
| 80 a 90 | Quem perdeu fala por último: o que muda para a sua área? | Resposta escrita em até três dias |

A ordem dos blocos carrega o argumento. A prestação de contas vem primeiro, como nas assembleias de Porto Alegre. Os pesos novos são discutidos **antes** da leitura das notas e valem só depois. Quem perdeu tem a última palavra da reunião.

::: exemplo A resposta a Sérgio, do jeito que Joana escreveu
"Sérgio, o painel ficou em terceiro, com 290. A conta não distingue o segundo do terceiro lugar, e escolhemos o CPF porque o dano de um vazamento não se desfaz. A folha com os horários vagos sai junto com a agenda. Se a decisão sobre remanejar gente tiver data, me diga: isso muda a nota de valor na próxima rodada, em março. Você pode pedir revisão a Lúcia, da coordenação, até sexta."

São cinco frases com as quatro condições de um processo aceitável: razão relevante, razão pública, caminho de recurso e alguém que garante.
:::

## Quanto vale esperar uma semana pela resposta do jurídico
No desafio de decisão da primeira passada, o jurídico responde em uma semana, e a equipe está livre hoje. A escolha parece ser entre agenda e CPF. Ela tem uma terceira dimensão: o que se perde se a resposta contrariar a escolha.

Monte a tabela com o que pode acontecer. Os números são inventados, em dias de trabalho perdidos, e supõem que parar um item no meio custa um dia de retomada.

| Começar por | Se for obrigação já | Se não for |
|---|---|---|
| Agenda | para no meio: 1 dia perdido, e 5 dias a mais de CPF exposto | 0 perdido |
| CPF | 0 perdido | 0 perdido; a agenda espera 5 dias a mais |

As duas colunas usam moedas diferentes: dias de trabalho, dias de exposição, dias de espera. A tentação é converter tudo em pontos e somar. Resista. O que decide aqui é uma assimetria: o CPF será feito nos dois cenários, porque está em segundo na fila de qualquer jeito. Começar por ele nunca é trabalho jogado fora. Começar pela agenda também não é. A diferença inteira está em quem espera a semana: quatro áreas que hoje telefonam, ou pessoas cujo documento está à vista.

Escrita assim, a pergunta deixa de ser de método e passa a ser de responsabilidade. Joana pode escolher qualquer uma das duas e defender. O que ela não pode é apresentar a escolha como resultado da conta.

# quebre
## Quem mais estudou a soma de pontos recuou dela
A saúde pública testou, em escala, o que a Mãos Dadas faz em uma tarde. O resultado é um aviso. Baltussen e colegas encontraram 36 estudos entre 1990 e 2018 que usaram critérios explícitos para escolher tecnologias de saúde. Quase todos, 35, calculavam uma nota final. Só 10 relataram alguma conversa depois da conta. E dos 10, a conversa mudou a ordem inicial em 3 [@baltussen2019, p. 1284-1286].

O último número tem duas leituras, e as autorias dão as duas. Ou as pessoas concordaram com o resultado, ou se apoiaram nele sem pensar. Não dá para saber qual, e a diferença é tudo. **Uma conversa que nunca muda a ordem pode ser concordância ou pode ser enfeite.**

A agência inglesa reuniu especialistas em 2012 e ouviu, da maioria, que não valia atribuir pesos aos critérios adicionais: a decisão deveria continuar deliberada e flexível. A holandesa chegou a posição parecida em 2015 [@baltussen2019, p. 1285-1286]. Repare: são instituições ricas em método, com estatísticos de sobra. Elas não desistiram de critérios explícitos. Desistiram de deixar a soma decidir.

::: debate Somar ou só mostrar a tabela?
**A favor de somar:** a conta alivia a cabeça quando há muitos pedidos, dá consistência entre uma rodada e outra e reduz o domínio de quem fala mais alto na sala [@baltussen2019, p. 1285].

**A favor de só mostrar:** a tabela de notas por critério, sem total, mantém as trocas à vista e evita que 310 contra 290 pareça um fato.

**Onde cada lado tem razão.** Com três pedidos, a tabela sem total é suficiente, e a soma acrescenta uma precisão que não existe. Com quarenta pedidos, ninguém compara quarenta linhas de cabeça, e a soma serve para separar os dez que merecem conversa. A escolha desta aula é usar a soma como peneira e a tabela como mesa de conversa.
:::

## Em 32.139 decisões, os critérios do papel trabalharam em momentos diferentes
Quase todo estudo sobre priorização pergunta às pessoas quais critérios elas usam. Richard Berntsson Svensson e Richard Torkar olharam o que elas fizeram. Extraíram 32.139 decisões sobre 11.110 requisitos de um projeto encerrado, em uma empresa, com oito critérios registrados [@berntsson2024, p. 1-2].

Três achados merecem um lugar na parede.

- **Um critério não fazia diferença nenhuma.** O número de clientes-chave que consideravam o item importante não teve efeito detectável nas decisões [@berntsson2024, p. 2]. Alguém coletava aquele dado.
- **O valor para o negócio contava no começo e sumia depois.** Antes do planejamento da iteração, um valor alto ajudava o item a avançar. Depois, não [@berntsson2024, p. 1].
- **No início, só o valor interno contava.** Até a fase de planejamento, pesavam o valor para o negócio e os apoios internos. O valor para o cliente só apareceu mais tarde [@berntsson2024, p. 16].

O estudo cobre um projeto de uma empresa e não diz se as decisões foram boas. Ele diz algo mais incômodo: o critério escrito e o critério que age podem ser dois. Na Mãos Dadas, a checagem é barata. Depois de quatro rodadas, compare a ordem da conta com a ordem em que as coisas foram feitas. Se um critério nunca explica nada, ou ele é enfeite ou alguém o está ignorando.

## O poder não some quando o critério aparece
Em 1974, Jeffrey Pfeffer e Gerald Salancik estudaram como uma universidade americana repartia o orçamento entre departamentos. Havia critérios defensáveis à mão: carga de trabalho, posição no ranking nacional, número de docentes. Mesmo descontando tudo isso, os departamentos com mais poder, medido por entrevistas e por presença nas comissões importantes, ficavam com uma parte maior [@pfeffer1974].

O achado é antigo, de uma universidade só, e foi lido por esta aula no resumo. Ele serve como alerta de método. Uma ordem que "sai dos critérios" pode ter o poder escondido em três lugares: em quem escolheu os critérios, em quem deu as notas e em que pedidos chegaram à mesa. A conta à vista cuida do último passo. Os outros três pedem perguntas próprias.

| Onde o poder se esconde | Pergunta que o revela |
|---|---|
| Na escolha dos critérios | Que área propôs cada um? Algum foi recusado? |
| Nas notas | Quem deu, e a área afetada pôde corrigir um fato? |
| Na entrada | Quem deixou de pedir, e por quê? |
| Na saída | A ordem executada foi a ordem combinada? |

A terceira linha é a mais esquecida. Uma área que perdeu duas vezes para de pedir. A lista fica mais curta, a reunião mais calma, e o silêncio parece consenso.

## A mensagem das 22h
Uma federação fictícia de basquete combinou os seus critérios em janeiro. A rodada de abril terminou com esta ordem: calendário de viagens das categorias de base, com 370 pontos; súmula eletrônica, com 340; painel de audiência, com 255. Leocádia, que cuida da fila, publicou a conta na quinta. Às 22h de sexta, chega a mensagem de Tadeu, do comercial:

*"Preciso do painel na frente. Reunião com o patrocinador dia 18. Já falei com o presidente. Não precisa abrir isso para o grupo, ok?"*

São três informações, e só a segunda soa como ordem. A primeira é um fato novo, que a conta não conhecia: esse patrocinador paga 40% do orçamento. A terceira pede que Leocádia carregue sozinha a diferença entre a lista publicada e o que vai ser feito.

O presidente disse mesmo sim? Disse, no elevador: "claro, vê com a Leocádia". Ele achou que estava dizendo "pergunte se dá". Tadeu entendeu "está aprovado". Os dois são sinceros.

**Quem está na outra ponta.** Zuleica cuida da base. O calendário é o primeiro pedido dela a ganhar em dois anos, e os times de meninas de 13 anos viajam de ônibus comprado na última hora. Ela não tem o telefone do presidente. Se o painel passar na frente em silêncio, Zuleica vai perceber em duas semanas, quando nada chegar. E concluirá o que qualquer pessoa concluiria: a conta era para quem não conhece ninguém.

Diante disso, "não" e "sim" têm defesa. **Recusar** protege a regra na primeira vez em que ela custa caro, que é quando uma regra se prova. Arrisca 40% da verba, inclusive a dos ônibus, por fidelidade a uma planilha que não sabia do dia 18. **Obedecer calada** salva a reunião e poupa todo mundo de uma briga. Ensina que a rodada de verdade acontece às 22h de sexta.

Leocádia escolheu tratar a exceção como o que ela era, um pedido como outro, com regra escrita. No sábado de manhã, respondeu: "Dá para fazer, Tadeu, se entrar pela porta. Preciso que você ou o presidente escreva no grupo. Mando um rascunho". O registro ficou assim:

| Campo | O que foi escrito |
|---|---|
| O que passa na frente | Uma versão do painel com três números, para o dia 18 |
| Fato novo | A reunião do patrocinador, marcada depois da rodada |
| O que espera, e quem paga | O calendário da base atrasa 9 dias; duas viagens serão compradas mais caras, com a verba do comercial |
| Quem decidiu | O presidente |
| Regra que nasce | Uma exceção por trimestre, para **qualquer** área, pedida às claras. Usada, acabou |

O quinto campo é o que muda o significado dos outros. Lai, Rousseau e Chang estudaram 65 pessoas em 20 grupos de pesquisa e desenvolvimento em que alguém tinha um acordo de trabalho só seu. A aceitação dos colegas crescia quando eles acreditavam que poderiam conseguir algo comparável no futuro. E era maior entre amigos próximos de quem tinha o acordo [@lai2009]. Lemos o resumo; é um estudo pequeno, de associação, sobre acordos individuais, e não sobre filas de pedidos. A leitura que fazemos dele tem dois lados. Uma exceção com porta aberta a todos ofende menos. E quem gosta de Tadeu a achará razoável de qualquer jeito, portanto não é a essas pessoas que se deve perguntar se foi justo.

Tadeu escreveu no grupo, de má vontade, e aceitou pagar as passagens. Zuleica respondeu com um "ok" sem ponto. Em agosto, usou a exceção do trimestre para uma questão de alojamento, e Tadeu reclamou que o critério estava sendo atropelado. Uma regra que nunca incomoda quem a pediu ainda não foi testada.

::: exercicio Escreva a sua resposta de sábado
Alguém com mais poder pede, em particular, para passar na frente de uma ordem publicada, e tem um motivo que você acha bom. Escreva a resposta, em até cinco frases, e o registro com os cinco campos. Depois escreva o que diria **antes** da publicação à pessoa que vai esperar.
:::
::: solucao
Resposta: "O motivo é bom, e a conta não o conhecia. Para passar na frente, preciso que isso apareça no grupo com o seu nome ou o do presidente. O que sai do lugar é o calendário da base, por 9 dias, e há um custo de passagens. A sua área cobre? Mando o rascunho em dez minutos." À pessoa que espera: "Zuleica, o seu pedido continua em primeiro e atrasa 9 dias. A decisão é do presidente, por causa da reunião do dia 18. Pedi que o comercial pague a diferença das passagens. Se os 9 dias quebrarem algo que eu não sei, me diga hoje, antes de eu publicar".

**Correção, de 0 a 5.** Reconhece o fato novo sem ceder ao segredo (1). Faz quem decidiu aparecer (1). Diz o que sai, por quanto tempo e quem paga (1). Avisa quem perde antes, com chance real de mudar algo (1). A regra vale para qualquer área, e não para o cargo de quem pediu (1).
:::

**Um degrau acima.** Quem é principal conta as exceções por trimestre e olha de onde vêm: se são todas da mesma sala, falta um critério, ou sobra uma porta. O presidente da federação tem outra conta a fazer. O "claro, vê com ela" custou 9 dias a meninas que ele não vai conhecer, e custaria a rodada inteira se Leocádia tivesse obedecido calada. Quem dirige revoga regras sem perceber, em conversas de elevador. A defesa é uma frase curta: "o motivo é bom; peça pela porta, e eu assino". Escrever o pedido para que se entenda sem a mensagem das 22h é assunto de [aula:ticket].

## Porto Alegre: a regra continuou, e a promessa parou
Este é o caso que mais pesa a favor de pôr a promessa na frente. A tese de Azevedo mostra a regra dos pesos funcionando por mais de vinte anos. Mostra também o outro lado.

De 1990 até o fim da década, entre 95% e 100% das prioridades escolhidas eram executadas. Entre 2001 e 2004, a execução caiu para algo entre 60% e 80%, e em 2005 a situação piorou [@azevedo2012, p. 169]. As assembleias continuaram. As notas continuaram. Os pesos eram os mesmos. O que acabou foi a ligação entre a lista e o que era feito.

O efeito sobre as pessoas está descrito com detalhe. As lideranças passaram a gastar energia chamando o prefeito para visitar o seu bairro, em busca de um compromisso diante dos moradores. Houve um levantamento das obras atrasadas e uma nova priorização do que já tinha sido priorizado. A disputa entre conselheiros cresceu, e o poder de troca do governo também [@azevedo2012, p. 175-176].

Leia de novo com os óculos de Milgrom e Roberts. Uma lista que ninguém cumpre devolve o prêmio a quem pressiona. A regra existia para tirar a disputa do corredor, e a promessa quebrada a levou de volta. **Critério combinado sem entrega é um convite para furar a fila.**

Belo Horizonte, na mesma tese, serve de contraste. Ali o recurso era definido antes, a lista era curta, com até 14 obras por região, e havia vistoria técnica prévia. O autor a considera mais eficiente em inverter prioridades [@azevedo2012, p. 215]. Ela também atrasou, a partir de 2008 [@azevedo2012, p. 197]. Prometer menos e conferir antes ajuda, e não imuniza.

::: limite O que o caso não prova
A queda coincidiu com aperto nas contas da prefeitura e, em 2005, com a troca do grupo político. Não dá para separar as causas. O autor escreve de dentro de um debate sobre democracia participativa, e as taxas vêm de levantamentos do Banco Mundial e de uma organização local que acompanha o orçamento. O paralelo com uma fila de dados é desta aula.
:::

## Quando o portão entra na conta
Uma dissertação da Universidade de Brasília acompanhou a montagem de um método de priorização para a área de tecnologia do Ministério Público Federal. Três pessoas definiram critérios e pesos: um assessor técnico, um chefe de gabinete e um secretário adjunto [@ribeiro2023, p. 28]. O método é cuidadoso, com teste de coerência das respostas. Dois pontos do resultado conversam com esta aula. As páginas são as do arquivo.

Os pesos ficaram em 65% para "suporte", 28% para "estratégicos" e 7% para "partes interessadas", valor que o próprio autor chama de discrepante [@ribeiro2023, p. 61]. Quem deu os pesos não eram as partes interessadas. Isso não torna o número errado. Torna obrigatório contar às outras áreas quem o escolheu.

E as doze demandas ordenadas pela nota incluem a adequação à lei de proteção de dados e a adequação do sistema de pessoal a exigências do governo federal, lado a lado com relatórios gerenciais e melhorias de sistemas [@ribeiro2023, p. 62]. No desenho em camadas, as duas primeiras seriam candidatas ao portão: receberiam data, e não posição. Uma obrigação que ganha nota pode, em outra rodada, perder.

## Um contrato assinado não coloca gente para trabalhar
Iisa Paananen entrevistou dez pessoas que lidam com dados em três unidades de uma empresa finlandesa de papel e energia. Havia contratos de dados, com especificação e acordo formal. Várias contaram que, mesmo assim, os times de desenvolvimento às vezes não davam prioridade a deixar o dado disponível [@paananen2025, p. 64]. Uma delas resumiu a causa: é difícil conseguir gente e dinheiro para um trabalho invisível e trabalhoso, e sem isso não se pode esperar que ele aconteça [@paananen2025, p. 66].

O estudo de Jan Bode e colegas, citado na primeira passada, ouviu o mesmo por outro ângulo. Oito das quinze pessoas entrevistadas falaram da dificuldade de passar a responsabilidade para as áreas. Preparar dados para os outros é visto como trabalho extra, sem compensação direta, e fica para depois [@bode2024]. Onze falaram de falta de recursos.

Portanto, o acordo medido precisa de uma quinta linha que ninguém gosta de escrever: **que parte da capacidade fica reservada para ele**. Sem isso, a consequência "o próximo item é a causa das falhas" depende de boa vontade. Quanto reservar é conta de [aula:capreal].

## "Promessa na frente" também erra
A regra da primeira passada é boa como padrão e ruim como dogma. Quatro situações em que ela falha:

1. **A promessa envelheceu.** Ninguém usa mais a tabela às 7h, porque a reunião mudou para as 10h. Consertar o atraso seria caprichar em algo sem uso. Renegocie o acordo antes de gastar trabalho nele.
2. **O pedido novo não depende da base.** Se a agenda puder ler direto do sistema de marcação, o teorema da parte anterior não se aplica, e as duas coisas podem andar em paralelo.
3. **A última fração custa demais.** Passar de 90% para 95% pode levar dois dias. De 95% para 99%, dois meses. Em algum ponto, vale mais baixar a promessa com franqueza.
4. **A falha está fora do alcance.** O atraso vem de um arquivo que outra empresa manda tarde. A equipe pode avisar melhor, e não pode adiantar o arquivo.

Nos quatro casos, a saída tem a mesma forma: mudar o acordo **com** quem usa, por escrito, antes de descumprir. O que a regra proíbe é o quinto caso, o mais comum, em que a promessa perde em silêncio.

## Uma medida que vira meta muda de comportamento
Quando a folga passa a decidir o que a equipe faz, ela ganha interessados. Três jeitos honestos de cumprir o número sem servir a Otto: publicar a tabela às 6h59 com metade das clínicas; chamar uma falha de "manutenção programada"; mudar o ponto em que o relógio começa a contar. Nenhum exige mentir.

A defesa vem do desenho. Meça no ponto em que o consumidor sente. Deixe a recepção ver o registro. Acompanhe junto uma medida que se move ao contrário, como a proporção de clínicas presentes na carga. E pergunte a cada trimestre: "o número melhorou; a sua manhã melhorou?".

## Quem perde quando a fila fica organizada
Um processo de critérios tem vencedores e perdedores próprios, diferentes dos da gritaria.

**Quem não sabe escrever o pedido.** A diretoria tem uma analista que descreve o valor em linguagem de projeto. A equipe de transporte manda um áudio. A nota acaba medindo a redação. O remédio é alguém da equipe de dados ajudar cada área a escrever.

**Quem não está na sala.** Pacientes não pedem nada a Joana. O interesse deles aparece no pedido de Naira e em nenhum outro. Se o único critério que os representa é "risco", com peso 20, isso é uma decisão sobre pacientes, tomada sem eles.

**Quem faz a manutenção.** O trabalho que mantém a tabela de pé não tem pedido, nem patrocinador, nem nota. A camada da promessa existe, em parte, para que esse trabalho apareça.

**Quem perde sempre.** Uma área pequena, com reuso baixo por natureza, pode ficar em último em todas as rodadas, e cada rodada parecer justa. Olhe o histórico: se alguém perdeu quatro vezes seguidas, reserve uma vaga ou diga com franqueza que aquela área precisa de outro caminho.

O jeito de decidir importa, e importa mais para quem perde. Joel Brockner e Batia Wiesenfeld revisaram 45 amostras independentes. O processo justo pesa mais na reação das pessoas justamente quando o resultado é ruim para elas [@brockner1996]. Entre os elementos que a literatura associa a processo justo estão a consistência, a informação correta, a chance de corrigir a decisão e a explicação clara do motivo [@brockner1996, p. 189]. É um bom roteiro para a conversa com Sérgio.

::: limite O reverso dessa evidência
Se um processo bem conduzido faz as pessoas aceitarem resultados ruins, ele também serve para vender resultados ruins. A mesma pesquisa que orienta Joana orienta quem quer legitimar um corte já decidido. A pergunta de controle é: "alguma vez a conversa mudou a ordem?". Se em um ano a resposta for nunca, o processo virou anestesia.
:::

E os critérios públicos podem não resolver o fundo da discordância. Gabriele Badano critica a responsabilidade pela razoabilidade porque a condição de relevância aceita quase qualquer razão. Como falta um princípio para pesar as razões entre si, o desempate volta para a intuição de quem decide, onde interesses se escondem com conforto [@badano2017]. Publicar os pesos ajuda. Publicar por que são esses e quem os escolheu ajuda mais.

# agora
## Exercícios, da conta ao julgamento
::: exercicio 1. Um quarto pedido
O transporte pede um aviso automático quando uma consulta é remarcada: valor 3, reuso 4, risco 3, leveza 2. Com os pesos combinados, em que lugar ele entra? O que você diria sobre a distância para o vizinho mais próximo?
:::
::: solucao
$40 \times 3 + 30 \times 4 + 20 \times 3 + 10 \times 2 = 120 + 120 + 60 + 20 = 320$. Fica em segundo, entre a agenda (380) e o CPF (310). A distância para o CPF é de 10 pontos, menor que o efeito de um único ponto em valor, reuso ou risco, e igual ao de um ponto em leveza. A conta não distingue os dois. A ordem entre eles precisa de um motivo escrito.
:::

::: exercicio 2. O peso que muda o vencedor
Naira propõe subir o peso do risco. Com leveza fixa em 10, a partir de que peso o CPF passa a agenda? Mostre que o resultado não depende de como se dividem valor e reuso.
:::
::: solucao
Agenda menos CPF: $v(4-2) + r(5-3) + k(2-5) + l(3-4) = 2(v + r) - 3k - l$. Como $v + r = 100 - k - l$, a diferença vale $200 - 5k - 3l$. Com $l = 10$, ela é $170 - 5k$, que zera em $k = 34$. Acima de 34, o CPF passa. Valor e reuso aparecem só pela soma, porque a agenda tem dois pontos de vantagem nos dois. Se Naira convencer as áreas de que o risco vale 35, a ordem muda de forma legítima, **na próxima rodada**.
:::

::: exercicio 3. A biblioteca que conta duas vezes
Uma rede de bibliotecas prioriza melhorias no catálogo com três critérios de peso igual: "quantas pessoas usam", "quantas unidades usam" e "impacto no atendimento". Aponte o defeito, mostre com um exemplo que ele muda uma decisão e proponha critérios melhores.
:::
::: solucao
Uma melhoria usada em muitas unidades tende a ser usada por muitas pessoas: os dois primeiros critérios se sobrepõem, e o tamanho leva dois terços do peso.

**Exemplo.** Melhoria X, busca mais rápida: notas 5, 5 e 2, soma 12. Melhoria Y, leitura em voz alta para pessoas cegas em duas unidades: notas 1, 2 e 5, soma 8. Juntando os dois primeiros em um só critério de alcance, com peso igual ao do impacto, X fica com 5 e 2 (soma 7) e Y com 1,5 e 5 (soma 6,5). A diferença, que era de um terço, vira quase nada.

**Critérios.** "Quantas pessoas" (alcance), "quanto melhora para cada uma" (profundidade) e "quem hoje não consegue usar" (exclusão). O terceiro existe porque os dois primeiros sempre favorecem quem já é maioria. Uma obrigação legal de acessibilidade, se houver, sai da conta e vai para o portão.
:::

::: exercicio 4. Sessenta dias, cinco falhas
A tabela mudou de janela: 60 dias úteis, meta de 95%. Houve 5 falhas. Responda às duas perguntas da aula e escreva a frase para as áreas. Dado: em um processo com 5% de falha, a chance de 5 ou mais falhas em 60 dias é de 18%.
:::
::: solucao
**A janela foi cumprida?** Não. A folga era de 3 falhas e houve 5; a proporção ficou em 91,7%.

**O processo piorou?** Não dá para afirmar. Um processo exatamente na meta produziria isso em quase uma de cada cinco janelas.

**Frase:** "Nos últimos 60 dias, a tabela atrasou em 5; o combinado permitia 3. Por isso, o próximo item da equipe é entender essas cinco datas. Ainda não sabemos se é uma piora ou uma sequência ruim, e contamos o que acharmos até o dia 20."

A tentação é usar os 18% como desculpa para não agir. O acordo foi escrito sobre a janela. A estatística serve para escolher o **tamanho** da reação, e não para cancelar a consequência.
:::

::: exercicio 5. Domínio e pesos
Um pedido A domina B quando é pelo menos tão bom em todos os critérios e melhor em algum. (a) Prove que, com pesos todos positivos, A fica sempre à frente de B. (b) Mostre com um exemplo que a volta não vale: A pode ficar à frente de B em todos os pesos positivos de uma região inteira, sem dominar B. (c) O que isso sugere fazer antes de discutir pesos?
:::
::: solucao
(a) $S(A) - S(B) = \sum_i w_i (a_i - b_i)$. Cada parcela é maior ou igual a zero, e a do critério em que A é melhor é positiva, porque $w_i > 0$. A soma é positiva.

(b) Agenda e painel. A agenda fica à frente para todos os pesos com $5r + 2k > 100$, uma região grande que inclui o combinado, e não domina o painel, que é melhor em valor e em leveza.

(c) Retire da mesa os pedidos dominados, com o motivo escrito, antes de qualquer conversa sobre pesos. Nenhum peso os salvaria. No caso da aula, ninguém é dominado, e por isso a discussão de pesos é inevitável.
:::

## Um caso de qualificação: a rodada que mudou no meio
::: exercicio 6. A distribuidora Vale Fundo
A Vale Fundo é uma cooperativa fictícia de distribuição de energia. Pesos combinados em janeiro: valor 35, reuso 25, risco 25, leveza 15. Em março, uma pessoa da equipe de dados deu as notas:

| Pedido | Valor | Reuso | Risco | Leveza |
|---|---|---|---|---|
| Mapa de interrupções (Manutenção) | 4 | 4 | 3 | 2 |
| Pontuação de atraso (Cobrança) | 5 | 1 | 2 | 4 |
| Classificar reclamações (Ouvidoria) | 3 | 3 | 4 | 3 |

**Fatos.** (1) O diretor de Cobrança propõe os pesos 50, 20, 15 e 15 e mostra o plano estratégico, que de fato mudou, aprovado duas semanas **depois** das notas. (2) A Ouvidoria não foi à reunião; as notas dela foram dadas sem que ninguém lhe perguntasse nada. (3) A tabela de interrupções prometeu estar pronta em uma hora em 98% dos dias. Em 60 dias, falhou em 3, e os três foram dias de tempestade. (4) A pontuação de atraso usaria dados de consumo de famílias de baixa renda. (5) A equipe tem três pessoas e um trimestre.

Escreva a recomendação em até uma página. Trate de: a ordem com cada conjunto de pesos; se a mudança de pesos é legítima; o que os 3 dias querem dizer; o que falta saber; a sua decisão, com preço e condição de revisão.
:::

::: solucao Uma resposta defensável, comentada
**Ordens.** Com os pesos de janeiro: mapa 345, reclamações 325, pontuação 310. Com os propostos: pontuação 360, mapa 355, reclamações 315. O primeiro lugar muda, por 5 pontos de diferença, que não significam nada.

**Os pesos.** A mudança tem as duas faces. O plano mudou de verdade, por gente com autoridade para isso, e fingir que não mudou também é arbitrário. Mas os pesos novos foram propostos por quem ganha com eles, depois das notas. Uma saída: aplicar os pesos novos a partir da próxima rodada e registrar que, nesta, os dois conjuntos dão empate técnico no topo. Quem defender a aplicação imediata precisa refazer também as notas, com outra pessoa avaliando, porque quem deu as notas não conhecia o plano.

**Os três dias.** A folga era de 1,2 falha, ou seja, 1. Houve 3: a janela não foi cumprida. Sobre o processo, 3 ou mais falhas em 60 apareceriam em 12% das janelas de um processo dentro da meta. O número, porém, esconde o que importa. As falhas caíram nos dias de tempestade, que são os dias em que a tabela serve para alguma coisa. A porcentagem trata uma terça-feira de sol e uma noite de temporal como iguais. O acordo precisa ser reescrito: "pronta em uma hora em todos os dias com mais de tantas interrupções".

**O que falta.** A nota da Ouvidoria dita pela Ouvidoria. A base legal, a finalidade e o efeito da pontuação sobre famílias de baixa renda, com a pessoa encarregada de dados e com o jurídico. Se a classificação de reclamações responde a prazo do regulador: se sim, ela vai para o portão.

**Decisão.** Primeiro, as falhas em dia de tempestade, com metade da equipe por três semanas. Isso serve também ao mapa, que depende da mesma tabela. Depois, o mapa. A pontuação de atraso espera a resposta sobre os dados. **Preço:** a Cobrança espera um trimestre, e o diretor vai discordar. **Revisão:** se a Ouvidoria tiver prazo legal, a ordem muda no mesmo dia; os pesos novos valem na rodada seguinte.

**Outra resposta que se sustenta:** aceitar os pesos novos agora, porque o plano aprovado é a melhor expressão do que a cooperativa quer, e pôr a pontuação em primeiro, condicionada à análise dos dados pessoais. Ela é coerente se a mesma regra valer quando o plano desfavorecer quem tem poder.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Conta | Um só conjunto de pesos | Os dois, com a troca | Diz que 5 pontos não decidem |
| Pesos | "Não pode mudar" ou "pode mudar" | Separa a mudança do momento | Mostra o que seria aplicar a regra com simetria |
| Promessa | "95% está ótimo" | Conta a folga | Vê que as falhas caem quando o dado importa |
| Pessoas | Não aparecem | Nota a ausência da Ouvidoria | Trata das famílias avaliadas e de quem responde por isso |
| Decisão | Repete a ordem da conta | Escolhe e justifica | Dá preço, revisão e a melhor objeção |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Combinar critérios antes de ver os pedidos muda a ordem, e a ordem fica mais aceitável para quem perde?

**Método.** Experimento com equipes de quatro pessoas, cada uma no papel de uma área, com o caso da cooperativa. Metade combina os pesos antes de receber os pedidos; metade recebe tudo junto. O sorteio define o grupo, e o plano de análise é registrado antes.

**Dado.** Os pesos escolhidos; a posição do pedido de quem conduziu a conversa; a nota, de 1 a 7, que cada pessoa dá à justiça do processo e ao resultado, separadas. A hipótese principal compara a aceitação de quem ficou em último.

**Tamanho.** Trabalhe com a equipe como unidade, e não com a pessoa. Faça o cálculo de amostra com um piloto de dez equipes. Se o orçamento só der para trinta equipes, diga de antemão que efeitos pequenos não serão vistos.

**Ameaças à validade.** Estudantes não perdem emprego nem cliente no fim da sessão. Quem combina antes pode gastar mais tempo conversando, e a conversa, e não a ordem, explicaria o efeito: dê aos dois grupos o mesmo tempo total. A linguagem do caso pode sugerir a resposta esperada.

**Complemento observado.** Em uma organização que aceite, compare quatro rodadas: ordem calculada, ordem executada e valor conferido seis meses depois. É o estudo de Berntsson Svensson e Torkar em miniatura, com a parte que faltou nele: saber se a decisão foi boa.

# lembrar
## O que está firme e o que é escolha
| Afirmação | Tipo |
|---|---|
| Com as notas do caso, a agenda vence enquanto $5r + 2k > 100$ | Provado aqui |
| Exagerar a própria nota nunca piora a posição em uma soma | Provado aqui |
| Uma promessa apoiada em outra não a supera, se depender dela todos os dias | Provado aqui |
| Fixar o critério antes reduz o viés | Medido em experimento de contratação; a passagem para filas é inferência |
| Processo justo pesa mais para quem perde | Medido em 45 amostras de vários contextos |
| Promessa abaixo da meta vai na frente | Escolha de gestão, com quatro exceções declaradas |
| Valor 40, reuso 30, risco 20, leveza 10 | Escolha da cooperativa |

## O debate que continua
::: debate Regra ou julgamento?
**A favor da regra.** Ela tira o prêmio da pressão, trata as áreas do mesmo jeito em rodadas diferentes e permite que alguém de fora confira. Quem tem pouco poder ganha mais com ela.

**A favor do julgamento.** Uma regra escrita em janeiro não sabia da enchente de maio. A fórmula não vê o que ninguém transformou em critério. Quem conhece o caso decide melhor do que quem aplica a tabela.

**O que cada lado concede.** Milgrom e Roberts, que defendem limitar a discrição, contam entre os custos dela as boas decisões perdidas [@milgrom1990, p. 83]. A equipe de Baltussen, que defende a conversa, exige que ela seja relatada com os motivos [@baltussen2019, p. 1287]. O ponto de encontro é este: regra como padrão, exceção permitida, motivo público e contagem das exceções. Se mais de uma em cada quatro decisões for exceção, a regra está errada ou não está em uso. O limite de um quarto é proposta da aula.
:::

## Perguntas em aberto
::: aberto Que forma de juntar critérios produz decisões melhores?
**Por que está aberta.** Nos 56 estudos da revisão de 2026, nenhum mediu o efeito da forma de juntar sobre a estabilidade da ordem ou a clareza da decisão [@alsafadi2026, p. 20-21].
**Como investigar.** Mesmos pedidos, três formas: soma, tabela sem total e regras de decisão. Medir a ordem, o tempo gasto e se as pessoas conseguem explicar a escolha um mês depois.
**Ameaça.** Sem um resultado conferível, "melhor" pode virar "mais parecido com o que eu faria".
**O que mudaria a conclusão desta aula.** Se a tabela sem total levar às mesmas decisões com menos disputa, a soma perde o lugar de peneira.
:::

::: aberto Um processo com as quatro condições é percebido como mais justo por quem é afetado?
**Por que está aberta.** Katharina Kieslich e Peter Littlejohns registram que se pesquisou se as instituições cumprem as condições, e quase nada sobre se isso faz as pessoas afetadas aceitarem melhor as decisões [@kieslich2015]. No estudo de hospitais de Ontário, quem respondeu foi a direção, e só 86 dos 160 hospitais participaram [@reeleder2005].
**Como investigar.** Perguntar a quem perdeu, e não a quem decidiu, em rodadas reais.
**Ameaça.** Quem perdeu muitas vezes pode ter parado de responder.
**O que mudaria a conclusão.** Se a aceitação subir só com o resultado, o esforço de processo serve a outros fins, como a conferência.
:::

::: aberto Quando a promessa interna deve ceder ao pedido novo?
**Por que está aberta.** Não encontramos, nesta busca, estudo que tenha acompanhado equipes de dados e comparado a política de promessa na frente com outra. O exemplo público mais completo é a descrição de uma prática, feita por quem a usa [@thurgood2018].
**Como investigar.** Série histórica de uma equipe antes e depois de adotar a política, com uma equipe parecida que não adotou: planilhas paralelas criadas pelas áreas, chamados, itens entregues.
**Ameaça.** Equipes adotam políticas quando já estão em crise, e melhorariam de qualquer jeito.
**O que mudaria a conclusão.** Se as áreas abandonarem a tabela mais por falta do pedido novo do que pelo atraso, a ordem das camadas precisa mudar.
:::

## Para a segunda-feira
Leve estas seis perguntas antes da próxima rodada:

1. As notas têm régua com exemplo, ou cada pessoa usa a sua?
2. Dois critérios nossos contam a mesma coisa?
3. Um pedido inútil conseguiria uma nota alta?
4. Que peso faria o segundo colocado ganhar? Ele é absurdo ou razoável?
5. Que promessa está abaixo da meta, e quanta folga a janela permite de verdade?
6. Quem perdeu nas últimas três rodadas, e o que ouviu de nós?

**Quando não usar nada disto.** Com dois pedidos e duas pessoas que se falam, uma conversa resolve, e a planilha só dá trabalho. Em incidente, ninguém vota peso: age-se, e a conta vem depois. E, quando a decisão já foi tomada acima de você, não monte uma nota para vesti-la. Escreva "decisão da diretoria, por este motivo" e siga. É mais curto, mais honesto e deixa a régua limpa para a próxima vez.
