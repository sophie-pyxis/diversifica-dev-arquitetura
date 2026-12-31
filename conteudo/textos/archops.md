# ideia
## Quatro coisas envelhecem, cada uma no seu passo
A parte curta mostrou uma ronda: quatro decisões, três perguntas, uma manhã. Aqui a escala muda. O assunto é o **conjunto** de decisões e regras de uma organização, ao longo de um **ano**, com poucas horas para cuidar de tudo.

Uma decisão de arquitetura em vigor deixa quatro coisas no mundo:

| O que existe | Exemplo no Alameda | Envelhece quando |
|---|---|---|
| o **texto** | "todo aviso entre sistemas sai como evento" | muda o contexto que o justificava |
| a **conferência** | o teste que roda a cada entrega | alguém a desliga, ou ela deixa de olhar o lugar certo |
| o **sistema** | as chamadas que existem hoje | alguém tem pressa e faz de outro jeito |
| as **pessoas que sabem** | Iara, que lembra por que foi assim | mudam de área, tiram férias, saem |

As quatro andam em velocidades diferentes. O sistema muda toda semana. O texto fica parado até alguém abri-lo. Um nome pode sumir em uma tarde. No dia da assinatura elas combinavam. Seis meses depois, só por sorte.

::: definicao Operar a arquitetura
Gastar atenção de modo regular para que o texto, a conferência, o sistema e as pessoas que respondem continuem falando da mesma coisa; e tirar do conjunto o que já não limita ninguém.
:::

A definição é desta aula. Repare na última metade. Quem só acrescenta e conserta também está trabalhando, e o conjunto cresce até não caber nas horas que existem. A conta está em "Veja acontecer".

## O trabalho tem quatro naturezas, e só uma aparece
A engenharia de manutenção separa os consertos pelo motivo. Uma equipe da Escola Politécnica da USP usa a divisão em um estudo sobre sistemas: **corretiva**, que repara o que falhou; **adaptativa**, que acompanha uma mudança de fora; **perfectiva**, que acrescenta ou altera o que o sistema faz; e **preventiva**, que facilita as mudanças que ainda virão [@franco2016, p. 4]. Aplicada às regras, a divisão fica assim. A segunda coluna é desta aula.

| Natureza | Na arquitetura | Quem percebe se faltar |
|---|---|---|
| Corretiva | religar o teste, achar um nome para a regra das senhas | quem sofre o incidente |
| Adaptativa | rever a decisão porque a lei mudou | o jurídico, com sorte antes |
| Perfectiva | escrever uma regra nova | quem pediu a regra |
| Preventiva | juntar duas regras parecidas, aposentar uma terceira | ninguém, por um bom tempo |

A última linha explica quase toda a política deste assunto. O trabalho que mais poupa as horas do ano que vem é o único que não tem cliente reclamando.

O mesmo grupo simulou onze anos de um sistema com 14 pessoas cuidando dele. Em um cenário, todo o esforço ia para pedidos novos. No outro, parte dele passava para a prevenção quando a produtividade começava a cair. O segundo terminou com **mais** funções entregues e fila **menor** [@franco2016, p. 12-15]. É um modelo de computador, com equipe de tamanho fixo e valores tirados da literatura, e os próprios autores pedem mais testes antes de confiar nele [@franco2016, p. 15]. Ele mostra que o resultado é possível. Não mede quanto vale na sua empresa.

A cegueira é mais geral que a arquitetura. Stephen Graham e Nigel Thrift defendem que consertar e manter são uma parte central da vida nas cidades e quase sempre ficam de fora das explicações sobre elas. Reparamos no metrô no dia em que ele para [@graham2007]. O artigo trata de energia, computadores e carros, e lemos o resumo. A frase cabe em um conjunto de regras: enquanto ele funciona, ninguém o vê, e quem o mantém some junto.

## O desgaste foi estudado, e o código explica só uma parte
Quando o sistema se afasta do que foi decidido, a pesquisa chama isso de **erosão**. Ruiyin Li e colegas reuniram 73 estudos. As razões técnicas aparecem sozinhas em 34 deles, 46,6%. As que vêm da organização e da gestão, em 18, ou 24,7%. Outros 11 trazem razões dos dois tipos [@li2022, p. 19 do manuscrito]. Entre as da organização estão o conhecimento que se perde, a comunicação ruim e o desenho dos times.

Leia a contagem com cuidado. Ela diz quantos **estudos** citam cada razão, e não quanto cada razão pesa em uma empresa. Pesquisadores de software procuram causas em software. A própria revisão pede a mesma atenção para as duas famílias [@li2022, p. 1 do manuscrito].

E quando alguém aponta o desvio na hora? Um segundo estudo do grupo leu 606 comentários de revisão de código em quatro projetos abertos, escolhidos por falarem de violação da arquitetura. Entre as mudanças que acabaram aceitas, 77,7% tinham sido refeitas depois do comentário e em 12,8% o trecho foi retirado. Em 9,5%, o aviso foi ignorado [@li2023, p. 10 do manuscrito]. Um aviso claro, dado a quem está com a mão na massa, costuma funcionar. O difícil é haver alguém para dar o aviso em março, em julho e em novembro.

## Regras se multiplicam ou se acomodam? Os estudos discordam
Uma ideia antiga diz que regra gera regra. Martin Schulz conferiu isso em uma grande universidade americana e viu outra coisa: quanto mais regras já existiam, menos regras novas nasciam. Os problemas já estavam cobertos [@schulz1998]. Lemos o resumo.

Bradi Heaberlin e Simon DeDeo olharam quinze anos de normas de uma enciclopédia aberta na internet, com quase duas mil páginas que dizem como se deve trabalhar ali. Encontraram dois movimentos ao mesmo tempo. As normas oficiais nasceram cedo: mais de 80% já existiam quando a comunidade chegou ao tamanho máximo [@heaberlin2016, p. 6]. Os comentários e ensaios em volta delas continuaram crescendo depois. E o que era central em 2001 seguia central em 2015, com correlação de 0,87 [@heaberlin2016, p. 6].

As duas histórias cabem juntas, e a leitura é nossa. O núcleo de regras se acomoda. A camada em volta, feita de exceções, explicações e casos, cresce. Quem opera a arquitetura precisa olhar as duas. Se as regras centrais são as mesmas do primeiro ano, elas são muito boas ou ninguém ousa mexer nelas. O número não diz qual.

Há um padrão mais incômodo. Com o tempo, a chance de uma regra receber um ajuste **diminui**, e a de ser suspensa inteira **aumenta**. A explicação de Schulz é a tolerância: aceita-se um pouco de defasagem, depois mais um pouco, até o texto ficar velho demais para conserto [@schulz2003]. Pequenos ajustes feitos cedo evitam esse fim.

## Quando a falta vira dívida, e quando a palavra atrapalha
Simon Hacks e colegas propuseram levar a ideia de dívida técnica para a empresa inteira: uma medida da distância entre o estado de hoje e um estado ideal, hipotético. A intenção deles é dar uma base comum para a conversa, incluindo o que não se vê no código [@hacks2019, p. 4 e 5]. É útil para a ronda. "Regra das senhas sem nome" é uma dívida que se paga em uma hora hoje, ou em uma semana depois do vazamento.

A palavra também engana. Uma dívida tem credor, valor e data. A distância até a arquitetura "ideal" não tem nenhum dos três, e o ideal muda com quem o desenha. Se tudo que não é perfeito vira dívida, a lista cresce até perder o sentido, e quem governa o sistema passa a dever para sempre. Por isso esta aula conta outra coisa: **o que está em vigor e não tem quem cuide**. Isso se conta em uma manhã e se resolve.

## O nome é novo e as vizinhas são muitas
**ArchOps** junta arquitetura e operação. É um apelido de mercado, sem norma que o defina. Se você o usar em uma conversa, diga o que quer dizer com ele. "Quatro horas por semana para manter vivas as regras" informa mais.

- **Uma decisão e o seu gatilho.** Como saber que uma premissa caiu, e quando rever, está em [aula:adrvivo].
- **Como escrever o registro.** Em [aula:adr].
- **Onde tudo fica guardado e como se acha.** Em [aula:repositorio].
- **Transformar uma regra em teste.** Em [aula:fitness].
- **A reunião que decide.** Em [aula:board].
- **Que números usar.** Em [aula:medirea].
- **Proteger as horas de quem faz isso.** Em [aula:tempofoco].

O que sobra para esta aula é o que liga todas: **quem olha o quê, em que mês, e o que sai do conjunto**.

# imagine
## O que a horta acerta, e o que um templo ensina a ela
A horta acerta no principal. Plantar tem festa e data. Regar tem escala e caderno, e ninguém tira foto. Acerta também na causa: a diferença entre os canteiros está no combinado das pessoas.

Ela engana em um ponto. Planta sem água murcha, e todo mundo vê. Uma regra abandonada continua com a mesma aparência na pasta. Ela não fica cinzenta. Por isso a ronda precisa de perguntas, e não de um passeio.

E a horta esconde outra parte do trabalho: **arrancar**. Quem só rega acaba com um canteiro cheio, onde a hortelã de três anos atrás tomou o lugar do tomate. O caderno na porta precisa de uma coluna para o que saiu.

Há um lugar que resolveu o problema da memória de um jeito radical. No santuário de Ise, no Japão, os edifícios principais são refeitos, em regra, a cada vinte anos. A primeira vez foi em 690. A renovação leva oito anos de preparo e reconstrói mais de sessenta estruturas [@kokugakuin]. A madeira simples apodrece, e isso explica parte do costume. A outra parte é o que se conserva sem estar em prédio nenhum: a técnica de quem corta, encaixa e tece. Refazer é o modo de ensinar.

Traga a pergunta para o seu conjunto de regras: **o intervalo entre duas revisões é menor que o tempo que as pessoas ficam?** Se quem decidiu sai em dois anos e a revisão vem em três, ninguém na sala terá visto a decisão nascer. A comparação é nossa. O santuário tem razões religiosas que não cabem em um gráfico de rotatividade.

# preveja
## "Está na lista, então alguém vai resolver"
A pergunta da aula pedia para contar decisões vivas. Antes de avançar, tente prever outra coisa. Uma equipe inspeciona um equipamento a cada um ou dois anos. Durante dezesseis anos, os relatórios dizem que uma peça enferruja. Desde o terceiro ano, dizem também que ela precisa de conserto. O que acontece?

A maioria das pessoas responde "consertam no segundo ou no terceiro ano". Em Pittsburgh, nos Estados Unidos, a peça era a perna de uma ponte, e o conserto não veio. A história completa está em "Quebre de propósito". Guarde por enquanto a previsão que ela derruba: **registrar um problema não o põe na fila de ninguém.** Achar e resolver são dois trabalhos, feitos em geral por pessoas diferentes, com verbas diferentes.

## Pensamos em pôr antes de pensar em tirar
Peça a um grupo ideias para melhorar as regras da casa. Virão regras novas. Gabrielle Adams e colegas estudaram essa inclinação em oito experimentos: diante de algo para melhorar, as pessoas procuram primeiro o que acrescentar e deixam passar soluções que retiram [@adams2021]. O achado foi repetido só em parte, e o tamanho do efeito variou com a tarefa, a cultura e a idade [@juvrud2024]. É uma tendência, e não uma lei.

Um lembrete ajudou nos experimentos. Em uma ronda, ele cabe em uma linha fixa da pauta: *o que saiu este mês?* Se a resposta for "nada" por três meses, a pergunta seguinte é por quê.

## "Uma boa faxina por ano resolve"
É a opção que a parte curta recusou, e vale fazer a conta dela. O teste de Bia ficou três semanas desligado, e nesse tempo entraram duas chamadas sem prazo. São duas a cada três semanas.

Uma conferência pode parar em qualquer dia. Com uma ronda por semana, ela fica parada, em média, três dias e meio até alguém notar. Entram 0,3 chamadas ruins. Com uma ronda por ano, a espera média é de 26 semanas, e entram **17**. Cada uma pede uma hora e meia de conserto, como as de março: 26 horas, meio ano de rondas de uma hora.

A faxina anual perde para as coisas que **quebram**. Para as que envelhecem devagar, como um princípio, ela ganha, porque ninguém descobre nada novo sobre um princípio em sete dias. A pergunta "semana ou ano?" tem resposta diferente para cada linha da lista. É o que "Veja acontecer" põe em ordem.

## O estoque engana até quem estudou cálculo
"Nascem duas regras por mês e aposentamos uma ou outra. Está sob controle." Parece razoável. Matthew Cronin, Cleotilde Gonzalez e John Sterman deram a 173 estudantes de pós-graduação do MIT um gráfico de gente entrando e saindo de uma loja. Quase todos acertaram o minuto de maior entrada. Menos da metade, 44%, acertou o minuto em que havia **mais gente dentro** [@cronin2009].

Regras são gente dentro da loja. O que cansa quem cuida é quantas estão lá, e não quantas entraram ontem. Enquanto entrar mais do que sai, a loja enche, mesmo que a porta pareça calma.

## "A pessoa saiu, mas o documento ficou"
O nome que sumiu da regra das senhas costuma ser tratado como um campo vazio. Quanto se perde quando alguém sai?

Rukmini Rao e Linda Argote montaram trios de participantes, 240 pessoas ao todo, e pediram que fizessem a mesma tarefa de produção cinco vezes. Em alguns grupos, gente saía e entrava. Em alguns, havia papéis e rotinas definidos; em outros, não. A troca de pessoas atrapalhou bem mais os grupos **sem** papéis e rotinas [@rao2006]. Lemos o resumo, e uma tarefa de laboratório com três pessoas é pequena perto de um banco.

A previsão que ela corrige é dupla. O documento sozinho não segura o conhecimento, e a pessoa sozinha também não. O que segurou melhor foi a **rotina**: saber quem faz o quê, em que ordem. A ronda é uma rotina desse tipo. Se Iara sair em maio, o que fica é menos a lista do que o hábito de abri-la às nove da sexta.

## "Se eu fizer bem, vão notar"
Talvez notem o contrário. Nelson Repenning e John Sterman deram ao artigo deles sobre melhoria de processos um título que resume o problema: ninguém recebe crédito por consertar o que nunca aconteceu [@repenning2001]. Quem apaga um incêndio tem plateia. Quem trocou a fiação em março tem um silêncio.

Em outra escala, Andrew Healy e Neil Malhotra cruzaram desastres naturais, gasto público e eleições nos Estados Unidos. Quem votava premiava o dinheiro gasto em socorro e não premiava o gasto em preparo, embora cada dólar de preparo evitasse, pela estimativa deles, cerca de quinze em estragos [@healy2009]. O estudo fala de eleitores e furacões. A ligação com a sua chefia é nossa, e ela ajuda a planejar: o relato da ronda precisa mostrar o que **teria** acontecido, com um fato, sem drama e sem inventar.

# rodar
## Primeiro, as horas: o que cabe em um ano
Iara ganhou quatro horas por semana. Em 52 semanas, são 208. Antes de prometer qualquer coisa a Otto, ela reparte as horas em um papel. Todos os números desta parte são inventados.

| Ritmo | O que faz | Conta | Horas no ano |
|---|---|---|---|
| Semana | ronda: o que venceu, o que parou, quem falta | 1 × 52 | 52 |
| Semana | consertar o que a ronda achou | 1,5 × 52 | 78 |
| Mês | exceções, custo e riscos | 2 × 12 | 24 |
| Trimestre | mapa e roteiro, e o que aposentar | 6 × 4 | 24 |
| Semestre | tecnologias em uso e em teste | 5 × 2 | 10 |
| Ano | princípios e o conjunto inteiro | 12 × 1 | 12 |
| | | **soma** | **200** |

Sobram 8 horas. Isso é tudo o que existe para férias, doença e susto. O papel já ensina uma coisa: a ronda gasta um quarto do tempo, e o conserto gasta mais. Quem combina "uma hora por semana para a ronda" combinou metade do trabalho. A outra metade vai aparecer como atraso.

Os ritmos da tabela são os da prática da autora: custo e riscos por mês, roteiro e mapa por trimestre, tecnologias por semestre, princípios por ano. Ela chegou a eles pela experiência. Dá para perguntar se fazem sentido.

## Por que semana, mês, trimestre, semestre e ano
Em [aula:adrvivo] há uma conta para uma decisão só. Rever custa $r$. A premissa cai com chance $\lambda$ por mês. Seguir vencida custa $h$ por mês. O intervalo mais barato é $T^{*} = \sqrt{2r/(\lambda h)}$. Com doze decisões, a conta devolve doze intervalos diferentes: sete semanas para uma, dez para outra, quatro meses e meio para a terceira. Ninguém consegue trabalhar assim.

A saída é arredondar cada uma para o ritmo mais próximo de uma lista curta. Quanto se perde com isso?

::: teorema O preço de errar o intervalo
Seja $C(T) = r/T + \lambda h T/2$ o custo mensal de rever a cada $T$ meses, com mínimo em $T^{*}$. Se a revisão acontece a cada $\rho\,T^{*}$, então
$$ \frac{C(\rho\,T^{*})}{C(T^{*})} = \frac{1}{2}\left(\rho + \frac{1}{\rho}\right) $$
:::

::: demonstracao
Em $T^{*}$ as duas parcelas são iguais. De fato, $T^{*2} = 2r/(\lambda h)$ dá $r/T^{*} = \lambda h T^{*}/2$. Chame esse valor de $c$. Então $C(T^{*}) = 2c$. Trocar $T^{*}$ por $\rho T^{*}$ divide a primeira parcela por $\rho$ e multiplica a segunda por $\rho$: $C(\rho T^{*}) = c/\rho + c\rho$. Dividindo por $2c$, sai a fórmula.
:::

Leia o que ela diz. Rever no dobro do intervalo ideal custa 25% a mais, e na metade custa os mesmos 25%. O custo perto do ideal é quase plano. **Errar um pouco a data sai barato.** Por isso dá para juntar.

::: teorema O pior caso entre dois ritmos
Suponha que só existam os ritmos $a$ e $b = k\,a$, com $k > 1$, e que o intervalo ideal de uma decisão esteja entre eles. Escolhendo o melhor dos dois, o custo a mais é no máximo
$$ \frac{1}{2}\left(\sqrt{k} + \frac{1}{\sqrt{k}}\right) - 1 $$
:::

::: demonstracao
Seja $g(\rho) = (\rho + 1/\rho)/2$. Ela vale 1 em $\rho = 1$, cresce para os dois lados e satisfaz $g(\rho) = g(1/\rho)$. Descer para $a$ usa $\rho = a/T^{*}$, e subir para $b$ usa $\rho = b/T^{*}$. Enquanto $T^{*}$ vai de $a$ até $b$, o custo de descer só cresce e o de subir só diminui. O melhor dos dois é pior onde eles empatam, e isso acontece quando $T^{*}/a = b/T^{*}$, ou seja, $T^{*} = a\sqrt{k}$. Ali os dois valem $g(\sqrt{k})$.
:::

Aplique ao calendário de verdade:

| De | Para | $k$ | Pior custo a mais |
|---|---|---|---|
| semana | mês | 4,33 | 28% |
| mês | trimestre | 3 | 15% |
| trimestre | ano | 4 | **25%** |
| trimestre | semestre | 2 | 6% |
| semestre | ano | 2 | 6% |

Olhe as três últimas linhas. Sem o semestre, uma decisão que pedia seis meses paga até um quarto a mais. Com ele, paga no máximo 6%. A parada de julho, que parece capricho de calendário, tapa o maior buraco entre o trimestre e o ano. Uma parada quinzenal faria o mesmo entre a semana e o mês, e em muitas empresas ela já existe: é o fórum. Um dos exercícios pede a prova de que seis meses é exatamente a melhor posição entre três e doze.

```svg alt="Curva do custo a mais entre 3 e 12 meses. Sem a parada de seis meses, sobe até 25% no meio. Com ela, nunca passa de 6%" legenda="Escolha embaixo o intervalo ideal de uma decisão e suba. A linha vermelha tracejada só tem trimestre e ano. A verde acrescenta o semestre."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Custo a mais do ritmo mais próximo</text><path d="M52 60V216H384" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M52 216 L56 216 L60 216 L64 215 L68 215 L72 214 L76 213 L80 212 L84 211 L88 209 L92 208 L96 206 L100 204 L104 202 L108 199 L112 197 L116 194 L120 192 L124 189 L128 185 L132 182 L136 179 L140 175 L144 171 L148 167 L152 163 L156 158 L160 154 L164 149 L168 144 L172 139 L176 133 L180 128 L184 122 L188 116 L192 110 L196 103 L200 97 L204 90 L208 83 L212 76 L216 83 L220 90 L224 97 L228 103 L232 110 L236 116 L240 122 L244 128 L248 133 L252 139 L256 144 L260 149 L264 154 L268 158 L272 163 L276 167 L280 171 L284 175 L288 179 L292 182 L296 185 L300 189 L304 192 L308 194 L312 197 L316 199 L320 202 L324 204 L328 206 L332 208 L336 209 L340 211 L344 212 L348 213 L352 214 L356 215 L360 215 L364 216 L368 216 L372 216" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="8 5"/><path d="M52 216 L56 216 L60 216 L64 215 L68 215 L72 214 L76 213 L80 212 L84 211 L88 209 L92 208 L96 206 L100 204 L104 202 L108 199 L112 197 L116 194 L120 192 L124 189 L128 185 L132 182 L136 185 L140 189 L144 192 L148 194 L152 197 L156 199 L160 202 L164 204 L168 206 L172 208 L176 209 L180 211 L184 212 L188 213 L192 214 L196 215 L200 215 L204 216 L208 216 L212 216 L216 216 L220 216 L224 215 L228 215 L232 214 L236 213 L240 212 L244 211 L248 209 L252 208 L256 206 L260 204 L264 202 L268 199 L272 197 L276 194 L280 192 L284 189 L288 185 L292 182 L296 185 L300 189 L304 192 L308 194 L312 197 L316 199 L320 202 L324 204 L328 206 L332 208 L336 209 L340 211 L344 212 L348 213 L352 214 L356 215 L360 215 L364 216 L368 216 L372 216" fill="none" stroke="#34d399" stroke-width="4"/><circle cx="52" cy="216" r="6" fill="#facc15"/><text x="52" y="240" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">3</text><circle cx="212" cy="216" r="6" fill="#facc15"/><text x="212" y="240" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">6</text><circle cx="372" cy="216" r="6" fill="#facc15"/><text x="372" y="240" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">12</text><text x="212" y="68" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">25%</text><text x="96" y="176" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">6%</text><text x="328" y="176" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">6%</text><text x="60" y="100" font-size="15" text-anchor="start" fill="#fb8b8b">sem o 6</text><text x="212" y="182" font-size="15" text-anchor="middle" fill="#34d399">com o 6</text><text x="212" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">intervalo ideal, em meses</text></svg>
```

A ideia tem história. Nos anos 1980, quem estudava estoques precisava decidir de quanto em quanto tempo pedir cada mercadoria, sabendo que juntar pedidos poupa frete. Roundy, Jackson, Maxwell e Muckstadt mostraram que, se cada intervalo for uma potência de dois vezes uma base fixa, o custo fica a no máximo 6% do ótimo. Se a base também puder ser escolhida, a 2%. Em 2023, Danny Segev ainda descrevia os 2% como a melhor garantia conhecida, e era ela que o artigo dele melhorava [@segev2023, p. 3]. O 6% da nossa tabela é a mesma conta. Trocamos mercadoria por decisão e frete por **reunir as pessoas**, e essa troca é da aula.

::: exemplo Juntar também poupa a chamada
Rever uma regra leva 2 horas: 75 minutos para reunir as pessoas certas e lembrar o assunto, e 45 minutos para pensar. Quatro regras em quatro dias diferentes gastam 8 horas. Na mesma sessão, com as mesmas pessoas, gastam $4 \times 45 + 75 = 255$ minutos, ou 4 horas e 15 minutos. A economia é de 47%.
:::

::: limite Onde o calendário não serve
A conta supõe que o intervalo ideal cai **entre** os ritmos. Se uma decisão pede revisão a cada quatro anos, revê-la todo ano custa mais que o dobro do necessário: $g(4) = 2{,}125$. Para essas, use um gatilho e nenhuma data. O modelo também supõe risco constante e custos conhecidos. Na prática você não conhece $\lambda$ nem $h$. Use a **forma** do resultado: a data exata importa pouco, e a existência de alguma data importa muito.
:::

## Doze meses com Iara
**Março.** Quatro decisões, uma viva. Em três semanas, as quatro estão vivas. Otto fica contente e pergunta se acabou.

**Abril. As regras que ninguém escreveu.** Iara visita os times com uma pergunta: "o que vocês fazem sempre igual, e eu não acho escrito?". Voltam oito respostas. Bia: "não publicamos na véspera de feriado". Tomás: "ninguém lê a tabela de clientes direto; pede para a gente". Cada uma nasceu em uma conversa. Para cada uma, ela pergunta quem decidiu, por quê e quem se surpreende quando não é seguida. Duas eram só hábito, e o time as largou aliviado. Seis viram registro curto. O conjunto passa a ter dez.

**Junho. O primeiro trimestre.** Dez regras viraram doze. Iara dá a cada uma um veredito: manter, atualizar, substituir em parte, criar o que falta, deixar de lado. Oito ficam como estão. Três pedem ajuste. Uma ela propõe aposentar, e aí a manhã muda de tom.

A regra diz: "todo relatório novo passa pela equipe de Dados". Foi escrita por Celeste, diretora, em um ano em que dois relatórios mostraram saldos diferentes ao conselho. Hoje existe uma fonte única de saldos, com teste. Nos últimos seis meses, 41 relatórios esperaram em média nove dias, e nenhum voltou com correção.

"Está dizendo que a minha equipe não faz falta?", pergunta Celeste.

## A regra tinha uma dona, e a dona tinha um motivo
Pare antes de escolher um lado. Celeste tem três interesses legítimos, e só um está escrito na regra. Ela não quer outro número errado diante do conselho. Ela responde por quatro pessoas cujo trabalho aparece nesses pedidos. E, enquanto tudo passa por ali, ela sabe o que a empresa está fazendo antes das outras áreas.

Os times têm o deles: nove dias de espera. Iara também tem o seu, e convém dizê-lo em voz alta. Ela precisa mostrar que a ronda serve para alguma coisa, e uma regra aposentada é um belo item no relatório.

Há pelo menos três respostas razoáveis:

| Resposta | O que ganha | O que custa |
|---|---|---|
| Aposentar já, com apoio de Otto | nove dias devolvidos a cada pedido | Celeste perde a cara, e a próxima conversa com Dados fica difícil |
| Substituir em parte: só passa relatório que vai ao conselho ou a quem fiscaliza | cobre o medo original, solta o resto | uma fronteira para explicar, e discussões sobre ela |
| Manter e medir por mais um trimestre | dá tempo e um número mais firme | mais uns vinte pedidos esperando nove dias |

Iara leva a segunda, e começa pelo motivo de Celeste: "A regra resolveu o problema de 2025. Ajude-me a escrever o que ainda precisa dela". Celeste acrescenta um caso que ninguém tinha visto: os números que vão para fora da empresa. A nova regra sai com a assinatura dela. O texto antigo fica guardado, com uma nota que diz o que continua valendo e onde está o resto.

O que se perde? A regra nova é pior de explicar que "tudo passa" ou "nada passa". E ficou um assunto fora da ata: o que as quatro pessoas de Dados vão fazer com as horas que voltaram. Se ninguém tratar disso, a regra volta com outro nome. Iara pede a Otto que ponha a pergunta na pauta dele com Celeste, porque não é dela.

**O degrau acima.** Quem é principal lê a cena como uma troca de proteção: o que Celeste perde precisa ser posto em outro lugar antes. Uma diretora leria o tamanho da equipe de Dados, e perguntaria se a regra era um controle ou um modo de provar que a equipe existe.

## Setembro: quem apoiava foi embora
**Setembro.** Otto muda para outra diretoria. Chega Renata, que tem de cortar 10% das horas de tudo que não é entrega. Na primeira semana ela pergunta: "o que eu perco se a ronda parar?".

Iara tem dois jeitos de responder. Pode mostrar "doze regras, onze vivas". Ou pode contar o que a ronda pegou, com fato e data:

- 14 de março: o teste dos prazos religado; duas chamadas sem prazo consertadas antes da campanha de abril.
- 2 de junho: relatórios internos liberados da fila; 41 pedidos em seis meses, nove dias cada um.
- 20 de agosto: a regra das senhas sem nome outra vez, porque a pessoa saiu; nome novo no mesmo dia.

Ela manda os três e acrescenta o que não sabe: "não sei dizer se as chamadas sem prazo teriam causado parada". Renata corta a ronda para três horas e pede uma coisa em troca: que alguém de um dos times faça a ronda no mês em que Iara tirar férias.

O pedido incomoda e é um presente. Até ali, a ronda tinha uma pessoa e um padrinho. A prática da autora avisa que o apoio de uma pessoa só é frágil: quem patrocina muda de cargo, e isso é comum. Em novembro, Bia faz a ronda sozinha. Acha um erro que Iara não via, porque a própria Iara tinha escrito a regra.

**Dezembro.** Com três horas, algo precisa sair. Iara não espalha o corte. Ela para de renovar uma a uma as decisões baratas e as junta na sessão do trimestre. É o teorema do calendário, usado para poupar.

**Fevereiro. O ano inteiro em uma manhã.** Doze horas, em dois dias, com um pedido por papel. Volta-se ao começo: quais princípios ajudaram alguém a dizer não? Qual risco escrito em março **não** aconteceu, e até onde essa prova vale? O que Iara não olhou?

## O estoque: a conta que Otto não fez
Volte a abril. As regras chegam a dez e continuam nascendo, cerca de duas por mês. Suponha que cada regra viva gaste meia hora por mês de atenção, contando ronda, renovação, dúvidas e consertos. Com 17 horas por mês, cabem 34 regras.

Agora a saída. Sem fazer força, algumas regras somem: um sistema é desligado, uma decisão é substituída. Suponha que saiam 5% por mês. Com $N$ regras, entram 2 e saem $0{,}05\,N$. O número para de crescer quando as duas coisas se igualam:
$$ 0{,}05\,N = 2 \;\Rightarrow\; N = 40 $$

Quarenta não cabem em 34. Partindo de 12, a curva $N(t) = 40 - 28\,e^{-0{,}05\,t}$ passa de 34 em $t = \ln(28/6)/0{,}05$, perto de 31 meses. Durante dois anos e meio tudo parece bem. Depois a ronda atrasa um pouco, e mais um pouco, e a culpa cai em quem a faz naquele mês.

Há três alavancas, e só três: nascer menos, sair mais, gastar menos por regra. Dobrar a saída, de 5% para 10% por mês, leva o equilíbrio a 20. Pôr metade das regras em teste automático baixa o gasto de cada uma. Pedir mais horas também resolve, e é a alavanca que Renata acabou de puxar para o outro lado.

::: experimento Meça o seu estoque em meia hora
Conte as regras em vigor hoje. Conte quantas têm data de criação nos últimos doze meses e quantas saíram no mesmo período. Divida as horas que alguém gasta de verdade com elas pelo número de regras. Com os três números, repita a conta acima. Se o equilíbrio passa do que cabe, você sabe **hoje** em que ano vai atrasar.
:::

## Consertar mais depressa ou ter menos para consertar
Falta a conta mais difícil de defender em uma reunião. Dez das regras do banco são **frágeis**: cada uma dá 0,4 hora de conserto por semana, porque o teste falha à toa ou o texto confunde. São 4 horas, o tempo inteiro de Iara. A cada treze semanas, nasce mais uma frágil.

- **Plano A.** As quatro horas vão para os consertos do dia.
- **Plano B.** Três horas para os consertos e uma para a causa. Tirar a causa de uma regra leva oito horas, então uma deixa de ser frágil a cada oito semanas.

O quadro mostra as horas de conserto que ficam por fazer.

| Semana | Plano A, na semana | Plano B, na semana | Plano A, somado | Plano B, somado |
|---|---|---|---|---|
| 8 | 0 | 0,6 | 0 | 7,6 |
| 20 | 0,4 | 0,6 | 3,2 | 16,0 |
| 39 | 1,2 | 0,6 | 16,8 | 23,8 |
| 52 | 1,6 | 0,2 | 32,8 | 25,6 |
| 104 | 3,2 | 0 | 148,8 | 26,2 |

O plano B é **pior** em cada semana por mais de cinco meses. A soma só empata perto da semana 46. Quem avalia em junho corta o plano que ganharia em fevereiro. Repenning e Sterman chamam essa forma de pior antes de melhorar, e o seu contrário, a melhora que cobra depois, de armadilha da capacidade [@repenning2001, p. 72-73].

```svg alt="Duas linhas em 78 semanas. O plano B começa acima e se estabiliza perto de 26 horas. O A começa em zero, cruza o B na semana 46 e passa de 80" legenda="O plano B paga primeiro. Quem julga antes da linha amarela vê só o pagamento."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Horas de conserto que ficaram, somadas</text><path d="M44 50V220H386" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M44 220 L53 220 L61 220 L70 220 L78 220 L87 220 L96 220 L104 218 L113 217 L121 215 L130 214 L139 212 L147 210 L156 208 L164 205 L173 202 L182 198 L190 195 L199 192 L207 189 L216 184 L225 179 L233 174 L242 170 L250 165 L259 160 L268 154 L276 148 L285 142 L293 135 L302 129 L311 122 L319 116 L328 108 L336 100 L345 92 L354 84 L362 76 L371 68 L379 59" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="8 5"/><path d="M44 220 L53 216 L61 212 L70 208 L78 205 L87 202 L96 200 L104 196 L113 193 L121 190 L130 188 L139 186 L147 184 L156 182 L164 180 L173 178 L182 176 L190 175 L199 174 L207 174 L216 172 L225 171 L233 170 L242 170 L250 169 L259 169 L268 169 L276 168 L285 168 L293 168 L302 168 L311 168 L319 168 L328 168 L336 168 L345 168 L354 168 L362 168 L371 168 L379 168" fill="none" stroke="#34d399" stroke-width="4"/><path d="M242 90V220" stroke="#facc15" stroke-width="2" stroke-dasharray="3 5"/><text x="242" y="82" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">semana 46</text><text x="386" y="142" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">plano A</text><text x="384" y="190" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">plano B</text><text x="120" y="150" font-size="15" text-anchor="middle" fill="#34d399">B parece</text><text x="120" y="168" font-size="15" text-anchor="middle" fill="#34d399">pior aqui</text><text x="44" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="156" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">26</text><text x="268" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">52</text><text x="379" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">78</text><text x="38" y="65" font-size="15" text-anchor="end" fill="#a9b7c6">80</text><text x="38" y="145" font-size="15" text-anchor="end" fill="#a9b7c6">40</text><text x="214" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">semanas</text></svg>
```

A consequência prática é política. Combine **antes** em que mês o plano será julgado, e escreva a piora prevista. "Nos primeiros cinco meses vão sobrar mais consertos por semana do que hoje. Se em setembro não estiver sobrando menos, eu errei e voltamos." Uma piora anunciada é um plano. A mesma piora sem aviso é um fracasso com o seu nome.

# linhas
## Toda semana: o que parou, o que venceu, quem falta
A ronda da semana é curta porque quase nada muda em sete dias. Ela procura **quebras**, e não melhorias. Uma hora, sempre no mesmo dia.

| Olhe | Pergunta | Sinal de que é para agir já |
|---|---|---|
| Conferências | qual não rodou? qual foi desligada? | qualquer uma que não rodou conta como falha |
| Datas | o que venceu, e o que vence em trinta dias? | venceu, e há obra em cima da decisão |
| Nomes | alguém mudou de área ou saiu? | regra de segurança sem nome |
| Exceções | qual acaba neste mês? | acaba e ninguém marcou a conversa |
| Achados antigos | o que apareceu na ronda passada e continua aqui? | terceira vez seguida |

A última linha é a que as listas prontas esquecem. A regra da aula é: **um achado que aparece pela terceira vez sobe um degrau**, mesmo que nada nele tenha piorado. Ele passa do time para a chefia do time, ou da chefia para a diretoria, com as três datas. A espera virou parte do problema. O caso da ponte, adiante, mostra por que essa linha existe.

Na sexta, três frases para quem apoia o trabalho: o que observei, que risco há, qual o próximo passo. E uma pergunta para si mesma: o que fiz por reação e poderia ter previsto? As duas coisas são da prática da autora.

### Perguntar sem virar fiscal
A mesma pergunta abre ou fecha uma porta. Compare duas manhãs com Bia.

*Primeira.* "O teste dos prazos está desligado desde o dia 8. Por quê?" Bia ouve uma acusação com data. Responde que ia religar. No mês seguinte, quando desligar outro, vai avisar menos.

*Segunda.* "O teste dos prazos parou. O que ele estava travando?" Bia conta: ele falhava também em chamadas de teste, que não precisam de prazo, e na véspera do feriado isso barrou uma correção urgente. O teste estava **errado**. Iara sai com um conserto para a regra, e Bia, com a prova de que avisar vale a pena.

A primeira versão era justa. A regra existia, e foi desligada sem combinar. A segunda rendeu mais, e tem um custo: quem só ouve a versão gentil pode concluir que desligar teste não tem consequência. Por isso Iara termina com o combinado, dito com clareza: "da próxima vez, desligue e me mande uma linha no mesmo dia. Desligar com aviso é decisão sua. Desligar em silêncio deixa os outros times no escuro".

**O degrau acima.** Quem é principal repara que duas pessoas pediram coisas legítimas: entregar a correção e proteger os outros. Uma diretora perguntaria quantos testes estão desligados na empresa inteira, e quantos dos responsáveis teriam contado se alguém perguntasse.

## Todo mês: exceções, custo e risco
No mês cabe o que tem **soma**. Uma exceção isolada quase sempre é razoável. Doze, vistas juntas, contam outra história.

- **Exceções abertas, agrupadas pela regra que furam.** Cinco pedidos contra a mesma regra são notícia sobre a regra. A conta das exceções que se acumulam está em [aula:faseg].
- **Custo de cumprir.** Quanto tempo os times esperaram por alguma regra neste mês? Quase ninguém mede, e é o primeiro número que uma diretora pede.
- **Riscos.** Qual mudou de tamanho? O registro mora em [aula:registrorisco].
- **O que nasceu e o que saiu.** Dois números. Com eles se faz a conta do estoque.

Para cada regra em que alguém tropeçou, use **quatro respostas** no lugar de "cumpre" e "não cumpre":

| Resposta | O que quer dizer | Exemplo em uma linha de ônibus |
|---|---|---|
| **Cumpre** | há prova, e alguém a viu | a jornada de quem dirige está dentro do limite, conferida pela escala |
| **Espera** | o desenho cumpre, falta algo de fora | o abrigo acessível foi projetado, e a prefeitura ainda não instalou |
| **Desvia** | não cumpre, com dono, motivo e fim | um ponto fica 80 metros além do máximo até a obra da praça acabar |
| **A regra precisa mudar** | cumprir pioraria o resultado | a regra manda parar em todo ponto, e dois deles fecharam |

As respostas vêm da prática da autora, e o exemplo é inventado. "Espera" é a mais honesta das quatro. Sem ela, quem depende de outra equipe marca "cumpre" por educação, e o conjunto parece melhor do que é.

## Todo trimestre: o mapa, o roteiro e a porta de saída
No trimestre se olha o que se move devagar demais para o mês. São três perguntas.

**O mapa ainda parece com o lugar?** Robert Ehrensperger e colegas ouviram 26 especialistas sobre como as empresas mantêm as informações de arquitetura. Em 73,1% dos casos, nada era coletado de modo automático. O maior problema citado, por 26,9%, foi falta de gente e de tempo: o esforço manual é tanto que se coleta o mais importante e o resto fica [@ehrensperger2020, p. 5 e 8 do arquivo]. São 26 pessoas, escolhidas por conhecerem o assunto. Serve de aviso para quem planeja: se o mapa depende de alguém lembrar de atualizar, ele já está velho. Escreva a data nele, e escolha as dez caixas que precisam estar certas.

**O roteiro mudou por decisão ou por cansaço?** Compare o do trimestre passado com o de hoje. Para cada item que escorregou, uma linha: quem decidiu? Se a resposta for "ninguém", o roteiro está sendo escrito pelo atraso.

**O que sai?** Esta merece um método.

### Quatro maneiras de ganhar horas sem pedir horas
O trimestre também é a hora de baixar o gasto por regra, a terceira alavanca do estoque.

- **Juntar.** Três regras sobre nomes de arquivo viram uma. Quem procura acha, e a ronda passa uma vez.
- **Ligar a pergunta ao lugar.** Uma data de revisão que avisa a responsável por mensagem dispensa a visita. Quem não responde em uma semana entra na ronda.
- **Tirar a conferência que ninguém lê.** Se um relatório mensal parar de sair por dois meses e ninguém perguntar, ele já tinha acabado. Antes, confira se alguma lei ou contrato o exige, e guarde os dois meses para quem aparecer pedindo.
- **Tirar números de dentro do texto.** "Atende 1.240 agências" envelhece toda semana. "O número de agências está no cadastro" não envelhece.

As duas últimas são as mais simples de aprovar, porque ninguém perde poder com elas. Comece por aí quando a relação com os times ainda for nova.

## Escrito, no ar e valendo são três fatos
A ronda cuida das regras. Falta o outro lado: o **sistema** que nasceu delas e agora está ligado. Em abril de 2027, a primeira decisão de Iara, "eventos no lugar da carga noturna", chegou à tela da cliente. O extrato passou a mudar minutos depois do pagamento. Otto contou à diretoria: "o extrato novo está entregue".

Iara perguntou qual dos três fatos ele queria dizer. A separação é prática da autora.

| Fato | O que quer dizer | Como se confere |
|---|---|---|
| **Escrito** | A mudança entrou no código ou no registro | O histórico mostra a versão |
| **No ar** | A versão está publicada no ambiente de verdade | O ambiente responde com aquela versão |
| **Valendo** | Alguém já é atendido pelo jeito novo | Uma conta de verdade passou por ele, hoje |

```svg alt="Três luzes em sequência: escrito e no ar acesas, valendo quase apagada, com uma chave antes dela" legenda="O ponto anda pelas duas primeiras e para na chave. A terceira luz acende aos poucos, uma agência de cada vez."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Três luzes, e uma chave antes da última</text><path d="M66 100H334" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M66 100H254"/></circle><circle cx="66" cy="100" r="34" fill="#6aaeff" stroke="#6aaeff" stroke-width="3"/><g transform="translate(50 84) scale(1.33)" fill="none" stroke="#0f1419" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 8l-4 4l4 4" /><path d="M17 8l4 4l-4 4" /><path d="M14 4l-4 16" /></g><text x="66" y="160" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">escrito</text><text x="66" y="182" font-size="15" fill="#e6edf3" text-anchor="middle">no histórico</text><circle cx="200" cy="100" r="34" fill="#34d399" stroke="#34d399" stroke-width="3"/><g transform="translate(184 84) scale(1.33)" fill="none" stroke="#0f1419" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6.657 18c-2.572 0 -4.657 -2.007 -4.657 -4.483c0 -2.475 2.085 -4.482 4.657 -4.482c.393 -1.762 1.794 -3.2 3.675 -3.773c1.88 -.572 3.956 -.193 5.444 1c1.488 1.19 2.162 3.007 1.77 4.769h.99c1.913 0 3.464 1.56 3.464 3.486c0 1.927 -1.551 3.487 -3.465 3.487h-11.878" /></g><text x="200" y="160" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">no ar</text><text x="200" y="182" font-size="15" fill="#e6edf3" text-anchor="middle">na versão certa</text><circle cx="334" cy="100" r="34" fill="#0f1419" stroke="#facc15" stroke-width="3"/><g transform="translate(318 84) scale(1.33)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="334" y="160" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">valendo</text><text x="334" y="182" font-size="15" fill="#e6edf3" text-anchor="middle">3 de 40 agências</text><path d="M334 134A34 34 0 0 1 318 130L334 100z" fill="#facc15"/><rect x="254" y="88" width="26" height="24" rx="5" fill="#0f1419" stroke="#fb8b8b" stroke-width="2"/><path d="M259 106L275 94" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="267" y="60" font-size="15" fill="#fb8b8b" text-anchor="middle">a chave</text><path d="M267 66V86" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">“está entregue”: qual das três?</text></svg>
```

Naquela segunda, os dois primeiros eram verdade. O terceiro valia para 3 das 40 agências, porque a chave que liga o extrato novo é virada aos poucos. A frase corrigida ficou mais comprida e mais útil: "no ar desde 5 de abril; valendo em três agências; as outras entram até 30 de abril".

O registro da decisão precisa dos três fatos, e de mais uma linha: **enquanto não vale para todos, o que continua valendo?** Nas outras 37 agências, a carga noturna ainda mandava. Um manual reescrito cedo demais ensinaria a equipe a procurar um evento que não existia ali.

**O preço.** Três conferências no lugar de uma. **Quando não usar:** em um sistema com um ambiente só e nenhuma chave, os três fatos acontecem juntos.

## Os primeiros noventa dias no ar ainda são projeto
O desenho do extrato foi aprovado com seis suposições. Suposição é o que o time achava e ninguém tinha provado. No dia em que o sistema entra no ar, elas podem, enfim, ser conferidas. Em quase todo projeto, é também o dia em que a equipe é mandada para outro trabalho.

A prática da autora é voltar à lista e dar a cada linha uma de três respostas: **confirmada**, **derrubada** ou **não verificada**. A terceira é a que mais ensina. Uma suposição esquecida vira fato por cansaço.

::: exemplo A folha dos noventa dias, preenchida no dia 30
| O que o desenho supunha | O que se viu até 5 de maio | Resposta | Quem, e até quando |
|---|---|---|---|
| O aviso chega em até 2 minutos | 95 em cada 100 chegam em 40 segundos | confirmada | |
| Uma agência sem rede guarda os avisos e envia depois | Duas ficaram sem rede; os avisos chegaram | confirmada | |
| O custo por mês fica abaixo de 9 mil | 7,4 mil em abril, com uso parcial | não verificada | Iara, em 5 de junho |
| O atendimento lê a situação na tela nova | Usa a tela antiga, porque a nova não mostra o dia anterior | **derrubada** | Tomás, em 20 de maio |
| Um aviso repetido não muda o saldo | Repetido aconteceu; o saldo ficou certo | confirmada | |
| Um aviso com defeito sai da fila sozinho | Nunca aconteceu um | **não verificada** | Bia, em 14 de maio |
:::

::: exemplo A folha em branco, para copiar
**Decisão e data em que entrou no ar:** ____ **Vale para quem hoje:** ____ **Papel que responde por ela:** ____

| O que o desenho supunha | O que se viu até (data) | Confirmada, derrubada ou não verificada | Quem, e até quando |
|---|---|---|---|
| ____ | ____ | ____ | ____ |

**O que ninguém tinha previsto:** ____ **O que muda no registro:** ____ **Próxima leitura:** dia 7, 30 ou 90
:::

```svg alt="Seis cartões. Três confirmadas, em verde; uma derrubada, em vermelho; duas não verificadas, com contorno tracejado" legenda="O tracejado amarelo é o que ninguém sabe. O último cartão era um deles, e parou a fila duas semanas depois."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Seis suposições no dia 30</text><rect x="10" y="44" width="187" height="46" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(18 55)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="48" y="72" font-size="15" fill="#e6edf3" text-anchor="start">prazo do aviso</text><rect x="203" y="44" width="187" height="46" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(211 55)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M9 8l1 0" /><path d="M9 12l1 0" /><path d="M9 16l1 0" /><path d="M14 8l1 0" /><path d="M14 12l1 0" /><path d="M14 16l1 0" /><path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16" /></g><text x="241" y="72" font-size="15" fill="#e6edf3" text-anchor="start">agência sem rede</text><rect x="10" y="100" width="187" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(18 111)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -8" /><path d="M3 10l18 0" /><path d="M7 15l.01 0" /><path d="M11 15l2 0" /></g><text x="48" y="128" font-size="15" fill="#e6edf3" text-anchor="start">custo do mês</text><rect x="203" y="100" width="187" height="46" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(211 111)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-6a1 1 0 0 1 1 -1" /><path d="M5 16h4a1 1 0 0 1 1 1v2a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-2a1 1 0 0 1 1 -1" /><path d="M15 12h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-6a1 1 0 0 1 1 -1" /><path d="M15 4h4a1 1 0 0 1 1 1v2a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-2a1 1 0 0 1 1 -1" /></g><text x="241" y="128" font-size="15" fill="#e6edf3" text-anchor="start">tela do atendimento</text><rect x="10" y="156" width="187" height="46" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(18 167)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><text x="48" y="184" font-size="15" fill="#e6edf3" text-anchor="start">aviso repetido</text><rect x="203" y="156" width="187" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(211 167)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v10a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-10" /><path d="M3 7l9 6l9 -6" /></g><text x="241" y="184" font-size="15" fill="#e6edf3" text-anchor="start">aviso com defeito</text><g transform="translate(10 216)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="42" y="234" font-size="15" fill="#34d399" text-anchor="start">3 confirmadas</text><g transform="translate(203 216)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="235" y="234" font-size="15" fill="#fb8b8b" text-anchor="start">1 derrubada</text><g transform="translate(10 246)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /></g><text x="42" y="264" font-size="15" fill="#facc15" text-anchor="start">2 não verificadas</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M10 210H390"/></circle></svg>
```

Repare na terceira linha. O custo parecia bom, e Iara não marcou "confirmada": abril com o sistema ligado em parte não prova um mês inteiro. A última linha, a do aviso com defeito, é a que vai doer na próxima seção.

**Outros lugares fazem parecido.** No Google, a equipe que cuida de serviços no ar faz uma revisão antes de aceitar a responsabilidade por um deles. Ela tem uma lista de perguntas própria para aquele serviço, olha os incidentes recentes e combina consertos com quem construiu. O capítulo conta um limite: quando a revisão só acontece com o serviço já em uso, há menos chance de consertar o desenho [@cruz2016]. É o relato da empresa sobre ela mesma.

Na regulação brasileira, o Decreto 10.411, de 2020, trata a norma como a autora trata o sistema. A norma feita com urgência, sem análise de impacto antes, precisa ter o **resultado** avaliado em até três anos depois de entrar em vigor [@decreto10411, art. 12]. E os órgãos mantêm uma agenda pública dessas avaliações, com a justificativa de cada escolha [@decreto10411, art. 13]. A pergunta é a mesma: o que se pretendia aconteceu?

**Por que quase ninguém faz.** Mojtaba Shahin e Ali Babar estudaram dois times de uma empresa que tinham mudado o desenho para publicar com frequência. Todas as pessoas entrevistadas citaram medidas e registros do sistema como parte do desenho. Mesmo assim, os dois times usavam esses dados sobretudo para achar a causa de uma falha, e quase não os analisavam fora disso [@shahin2020, p. 5 e 6 do manuscrito]. São seis entrevistas em uma empresa. A pista serve: **os dados para conferir a suposição costumam existir, e falta alguém com uma hora marcada para olhar.**

**O preço.** Cerca de quatro horas em noventa dias, de quem já foi chamado para outra coisa. **Quando não usar:** mudança pequena, com volta em minutos. Três linhas no registro resolvem.

## A quarta-feira refeita, minuto a minuto
O caso é fictício, com horas e números inventados. Em 19 de maio, dia de pagamento, o extrato parou de mudar por quatro horas.

| Hora | O que aconteceu |
|---|---|
| 8h50 | Um aviso com defeito entra e trava a fila. Ninguém vê |
| 9h10 | A primeira cliente liga: "meu salário não aparece". O atendimento pede para esperar |
| 10h05 | Terceira ligação. Tomás olha a base de dados e responde: "está tudo certo aqui" |
| 11h40 | Bia abre a fila por outro motivo e a encontra parada |
| 12h10 | O aviso com defeito sai à mão |
| 12h55 | Os extratos estão em dia |

Era a sexta suposição, a que ninguém tinha verificado. Bia tinha até 14 de maio para testar. O teste escorregou cinco dias, e o defeito chegou primeiro.

Na sexta-feira, ela propôs uma tela com um número só: **a idade do aviso mais antigo na fila**. Otto queria algo maior, uma ferramenta de monitoração para o banco inteiro, em seis semanas. E fez a pergunta certa: "essa tela teria evitado a quarta?".

**As opções.** Descrever as vantagens da tela convence quem já concorda. Construir e ver ensina de verdade, e gasta semanas. Iara propôs a terceira, prática da autora: **refazer o mesmo dia com a proposta ligada**, e depois repetir com outro dia ruim.

```svg alt="Linha do tempo de 8h50 a 11h40. À esquerda, o que aconteceu; à direita, a idade do aviso mais antigo, vermelha às 9h00" legenda="Compare o alarme da direita, às 9h00, com a descoberta da esquerda, às 11h40. O defeito é o mesmo; a espera é que muda."
<svg viewBox="0 0 400 316" font-family="system-ui"><rect width="400" height="316" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">A quarta, sem a tela e com a tela</text><g transform="translate(14 42)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="44" y="60" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">o que houve</text><g transform="translate(228 42)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0" /><path d="M11 12a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M13.41 10.59l2.59 -2.59" /><path d="M7 12a5 5 0 0 1 5 -5" /></g><text x="258" y="60" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">o que a tela diria</text><path d="M200 78V276" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="7s" repeatCount="indefinite" path="M200 78V276"/></circle><rect x="172" y="79" width="56" height="26" rx="6" fill="#0f1419" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="97" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">8h50</text><text x="162" y="97" font-size="15" fill="#e6edf3" text-anchor="end">a fila para</text><rect x="172" y="113" width="56" height="26" rx="6" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="200" y="131" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">9h00</text><text x="240" y="131" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">vermelho: 10 min</text><rect x="172" y="147" width="56" height="26" rx="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="165" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">9h10</text><text x="162" y="165" font-size="15" fill="#e6edf3" text-anchor="end">1ª ligação</text><text x="240" y="165" font-size="15" fill="#e6edf3" text-anchor="start">20 min</text><rect x="172" y="191" width="56" height="26" rx="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="209" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">10h05</text><text x="162" y="209" font-size="15" fill="#e6edf3" text-anchor="end">3ª ligação</text><text x="240" y="209" font-size="15" fill="#e6edf3" text-anchor="start">1 h 15</text><rect x="172" y="249" width="56" height="26" rx="6" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="200" y="267" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">11h40</text><text x="162" y="267" font-size="15" fill="#e6edf3" text-anchor="end">Bia vê a fila</text><text x="240" y="267" font-size="15" fill="#e6edf3" text-anchor="start">2 h 50</text><path d="M370 126V262" fill="none" stroke="#34d399" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="300" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">2 h 40 de diferença</text></svg>
```

Com o limite de 10 minutos, a tela ficaria vermelha às 9h00. A equipe saberia dez minutos antes da primeira ligação, e 2 horas e 40 minutos antes de Bia encontrar a fila. O defeito teria acontecido do mesmo jeito. O estrago seria bem menor.

Aí veio o segundo dia, 30 de abril. Um pagamento apareceu duas vezes no extrato de 60 clientes. A fila andava normalmente. **A tela teria ficado verde o dia inteiro.** Ela não resolve esse problema, e agora todos sabem disso antes de construir.

**A decisão, por escrito.** A tela entra em uma semana. O segundo dia ganhou outra conferência, pequena: a soma dos extratos contra a soma dos pagamentos, no fim do dia. A ferramenta grande fica em espera, com o fato que a acorda: um terceiro dia ruim que nenhuma das duas mostre. Nenhuma trava automática por quatro semanas. A tela vai ensinar qual limite é o certo.

**O que ninguém previu.** A tela ficava vermelha em toda parada programada, às terças de madrugada. Em duas semanas, Davi, de operações, já não olhava. Ela ganhou um estado a mais, "parada combinada", com hora para acabar.

**Quem ganhou e quem perdeu.** Ganhou o atendimento: agora existe alguém para quem ligar às 9h10. Otto perdeu o projeto grande que já tinha comentado com a diretoria. Tomás perdeu uma frase. "Está tudo certo aqui" era verdade sobre a base e não respondia à cliente. O atendimento só aceitou participar da reconstrução com uma condição: contar o dia pelos papéis, sem nomes.

**Sinal de que é hora de mudar.** A tela ficar vermelha e ninguém agir em dez minutos, duas vezes no mesmo mês. Aí o problema é o plantão, e não a tela.

::: limite Refazer o dia também engana
Depois que se sabe o fim, o começo parece óbvio. Neal Roese e Kathleen Vohs reúnem os estudos sobre esse viés, o de achar que já se sabia, e apontam uma ajuda: considerar de propósito outras explicações para o que houve [@roese2012]. Lemos o resumo. Três cuidados saem daí, e são da aula. Escreva o limite da tela **antes** de olhar as horas: Iara escolheu 10 minutos pelo prazo prometido, e não pelo dia 19. Use um segundo dia que não inspirou a proposta. E registre o que ela **não** teria mostrado.
:::

**Em uma frase:** se a proposta não muda nada no dia ruim que já aconteceu, ela resolve outro problema.

## O que se viu no ar volta para a decisão
A quarta-feira ensinou algo que o registro da decisão não dizia. Se a lição fica na ata do incidente, a próxima equipe vai ler o registro, copiar o desenho e herdar a fila que trava. Na prática da autora, o fato novo entra como **nota datada, que cita a frase que corrige** e diz se a decisão mudou.

::: exemplo A nota de Iara, preenchida
**Decisão:** eventos no lugar da carga noturna. **Nota de** 24 de maio de 2027. **Quem escreve:** Iara. **Quem confirma:** Bia.

**A frase que corrige:** "um aviso com defeito sai da fila sozinho".

**O que se viu:** em 19 de maio, um aviso com defeito parou a fila por 3 horas e 20 minutos.

**O que passa a valer:** aviso que falha três vezes vai para uma lista à parte, e alguém de integrações a olha no mesmo dia. Pronto até 4 de junho; **até lá**, vale a tela com limite de 10 minutos.

**A decisão muda?** Não. Eventos continuam. O que mudou foi o que supusemos sobre a falha.

**Quem copiou o desenho e precisa saber:** a equipe do extrato de investimentos, avisada em 24 de maio.
:::

::: exemplo A nota em branco, para copiar
**Decisão:** ____ **Nota de (data):** ____ **Quem escreve e quem confirma:** ____

**A frase que corrige:** ____

**O que se viu** (fato, data, tamanho): ____

**O que passa a valer, e até lá vale o quê:** ____

**A decisão muda?** Se sim, é outro registro. ____

**Quem copiou o desenho e precisa saber:** ____
:::

A última linha é a que mais se esquece. Um desenho bom é copiado, e a correção não viaja sozinha. A equipe de investimentos descobriu, ao receber a nota, que tinha a mesma fila e nenhuma tela.

**No dia 90, a folha acaba e a ronda recebe o que sobrou.** Cada linha vai para um de três lugares. A confirmada sai da lista. A que pode mudar vira gatilho ou conferência na ronda da semana. A que ninguém conseguiu verificar fica escrita na decisão, com essas palavras: "não verificada até 4 de julho". O preço é admitir, em um documento de arquitetura, que algo segue sem prova. **Quando não usar:** se vinte notas se empilharem na mesma decisão, escreva um registro novo.

## O desenho que está no ar se confere por amostra, e diz o que não foi olhado
Uma vez por trimestre, o mapa e o sistema precisam se encontrar. Na prática da autora, quem confere sorteia, lê e **declara a parte que ficou de fora**: "Li 5 das 12 integrações do extrato. Três estão como no desenho. Uma fala com uma tabela que o desenho não mostra. Uma não tem mais uso. Não abri as outras sete e não testei nenhuma".

A frase final é a que protege. Sem ela, em junho alguém dirá que "a arquitetura conferiu o extrato". O modelo inteiro de parecer, com a parte do que não foi lido, está em [aula:board].

Duas perguntas rápidas pegam o que o desenho não conta:

- **Esta peça pertence a um papel ou a uma pessoa?** O que foi criado na conta de alguém para no dia em que a conta some.
- **Quem lê isto sem ter avisado?** Os leitores que ninguém listou aparecem quando a peça já foi desligada.

## Aposentar tem cinco vereditos, e nenhum é apagar
Na prática da autora, cada registro recebe um veredito quando o conjunto é revisto:

1. **Manter.** Com a data de hoje e o nome de quem confirmou.
2. **Atualizar.** Muda um dado que envelheceu, como um nome ou uma contagem. O que foi decidido continua igual, e a mudança entra como nota com data.
3. **Substituir em parte.** O registro antigo fica, diz o que continua valendo e aponta para o novo. Foi o caso da regra de Celeste.
4. **Criar.** Falta escrever algo que todos já obedecem.
5. **Deixar de lado.** Sai do conjunto em vigor, com o motivo e o que a traria de volta.

Quem trabalha com arquivos públicos no Brasil tem uma escada parecida há mais de trinta anos. A Lei 8.159, de 1991, divide os documentos em **correntes**, que estão em curso ou são consultados com frequência; **intermediários**, que já saíram do uso diário e aguardam destino; e **permanentes**, guardados para sempre pelo valor histórico, de prova ou de informação [@lei8159, art. 8º]. Mariana do Nascimento examinou a legislação dos arquivos estaduais brasileiros em tese da UFMG. Nos 24 que tinham lei sobre gestão de documentos, a divisão em três idades aparecia em todos [@nascimento2022, p. 55].

Transposta para regras de arquitetura, por nossa conta:

| Idade | Pergunta que a define | Onde fica | Quem cuida |
|---|---|---|---|
| corrente | ela **limita** alguém hoje? | na lista curta que a ronda percorre | a pessoa da ronda |
| intermediária | algum sistema ainda foi **construído** com ela? | fora da ronda, com ligação a partir do sistema | o time do sistema |
| permanente | ela **explica** algo que alguém vai perguntar? | no arquivo, só leitura | ninguém gasta horas |

```svg alt="Três prateleiras em descida: corrente, que limita alguém hoje; intermediária, com que um sistema foi construído; permanente, que explica o passado" legenda="A regra desce quando deixa de limitar as pessoas. O cuidado que ela recebe diminui junto."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Três idades, três cuidados</text><rect x="14" y="46" width="340" height="58" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="28" y="70" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Corrente</text><text x="28" y="91" font-size="15" text-anchor="start" fill="#e6edf3">limita alguém hoje</text><text x="340" y="70" font-size="15" text-anchor="end" fill="#a9b7c6">ronda da semana</text><path d="M184 104v11" stroke="#a9b7c6" stroke-width="2.5"/><path d="M178 113h12l-6 8z" fill="#a9b7c6"/><rect x="34" y="122" width="340" height="58" rx="10" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="48" y="146" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Intermediária</text><text x="48" y="167" font-size="15" text-anchor="start" fill="#e6edf3">um sistema nasceu dela</text><text x="360" y="146" font-size="15" text-anchor="end" fill="#a9b7c6">só o time do sistema</text><path d="M204 180v11" stroke="#a9b7c6" stroke-width="2.5"/><path d="M198 189h12l-6 8z" fill="#a9b7c6"/><rect x="54" y="198" width="340" height="58" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="68" y="222" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Permanente</text><text x="68" y="243" font-size="15" text-anchor="start" fill="#e6edf3">explica o passado</text><text x="380" y="222" font-size="15" text-anchor="end" fill="#a9b7c6">só leitura, sem horas</text><text x="200" y="290" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">Descer pede uma segunda assinatura</text></svg>
```

A lei tem ainda um cuidado que a pressa esquece: a eliminação de um documento público depende de **autorização** da instituição arquivística [@lei8159, art. 9º]. Quem produziu o papel não o destrói sozinho. A tradução é direta. Quem se incomoda com a regra pode propor a aposentadoria e não pode assiná-la sozinho. Quem escreveu a regra também não a mantém sozinho.

::: exemplo A ficha de oito linhas
A prática da autora pede oito linhas para cada mudança proposta. Aqui, preenchidas para a regra dos relatórios:

- **Por que mexer:** espera média de nove dias, nenhuma correção em seis meses.
- **O que muda:** só passam relatórios que vão ao conselho, a quem fiscaliza ou para fora do banco.
- **O que se ganha:** cerca de sete pedidos por mês andam sem espera.
- **O que se perde:** Dados deixa de saber cedo o que as áreas estão medindo.
- **De onde veio:** ronda de junho, com a conta de Iara e o acréscimo de Celeste.
- **O que outras empresas fazem:** Iara perguntou a dois bancos parceiros. Um confere tudo, o outro confere o que sai.
- **A favor:** a fonte única de saldos tem teste há oito meses.
- **Contra:** nenhum erro em 41 pedidos pode querer dizer que a regra **intimida** quem erraria. Tirada a regra, o erro pode voltar.
:::

A última linha é a mais importante, e a que mais falta. Uma regra que nunca pega ninguém está obedecida ou está inútil, e os números são iguais nos dois casos. Por isso a ficha termina com um combinado: por três meses, Dados sorteia dois relatórios por semana dos que não passam mais por ali. Se aparecer saldo errado, a conversa reabre.

## Todo semestre e todo ano: o que ninguém pôs em dúvida
O **semestre** serve para as tecnologias. Quais estão em uso sem que ninguém as tenha escolhido? Quais testes viraram produção em silêncio? Cinco horas, uma vez em janeiro e outra em julho.

O **ano** serve para o que é caro demais para rever a cada trimestre. O modelo original em cinco níveis de **Sophie Pyxis**, autora do curso, publicado no projeto [adr_hub](https://github.com/sophie-pyxis/adr_hub), pede revisão anual para o nível 5, o dos princípios [@adrhub]. Os níveis vão de 1, operacional, a 5, princípio, conforme o alcance da decisão, e estão explicados em [aula:adr]. Use-os para repartir a ronda inteira:

| Nível | Quem olha | Ritmo que costuma bastar |
|---|---|---|
| 1 operacional | o próprio time | nenhum; alguém reclama |
| 2 componente | a liderança técnica do sistema | na sessão do trimestre |
| 3 plataforma | arquitetura, com um time que usa | mês |
| 4 estratégico | arquitetura e gerência do negócio | trimestre, com o custo real ao lado do previsto |
| 5 princípio | arquitetura, negócio e jurídico | ano |

A coluna do ritmo é proposta desta aula, com exceção da última linha. Repare no que ela faz com as horas de Iara: o nível 1 sai da conta. Se ele entrar na ronda, a ronda vira fila.

Na manhã do ano, quatro perguntas valem mais que uma leitura página por página:

1. **Que princípio ajudou alguém a dizer não?** Se nenhum, ele é um enfeite, ou todo mundo já concorda com ele.
2. **Que regra o sistema obedece e ninguém escreveu?** As decisões tomadas em um desenho ou em uma conversa. A cada ano elas voltam a existir.
3. **Que risco previsto não veio?** Registre, e diga até onde a prova vale. "Não houve fraude" em um ano de poucas vendas prova pouco.
4. **Que resposta ficou faltando?** Um registro que pediu o parecer de alguém e não o traz está aberto.

O governo federal brasileiro escreveu esse dever em norma. O Decreto 12.002, de 2024, torna **obrigatória** a manutenção das normas já consolidadas, de dois modos: mexer na norma consolidada cada vez que nasce outra sobre o mesmo tema, e fazer revisões periódicas segundo um plano de trabalho do órgão [@decreto12002, art. 67]. É a mesma dupla: um gatilho e um calendário.

## A página do ano, preenchida
Na manhã de fevereiro, Iara leva uma página. Ela tem duas partes, porque um documento técnico precisa do seu par na língua de quem paga.

::: exemplo Banco Alameda, regras de arquitetura, março de 2027 a fevereiro de 2028
**O que mudou para o banco.** Relatórios internos deixaram de esperar nove dias por uma conferência que não achava nada. Duas integrações sem prazo foram consertadas antes da campanha de abril. A regra das senhas ficou sem responsável duas vezes e, na segunda, por menos de um dia.

**Pedidos, um por papel.**
- *Renata:* manter três horas por semana e o rodízio de Bia. Sem resposta até 1º de março, paramos a sessão do semestre.
- *Celeste:* dizer se o sorteio de dois relatórios por semana acaba ou continua.
- *Jurídico:* responder ao parecer sobre guarda de documentos, pedido em outubro.

**O conjunto.** Começou com 4 regras. Entraram 14, saíram 5. São 13. Seis foram relidas por alguém que não as escreveu.

**O que não funcionou.** O semestre de julho não aconteceu. Dois consertos levaram mais de um trimestre.

**O que não sabemos.** Se as integrações sem prazo teriam parado alguma coisa. Se as sete regras não relidas por outra pessoa ainda fazem sentido.
:::

Repare na ordem. O pedido vem com nome e data, e o que falhou está escrito por quem falhou. Os cinco que saíram valem mais que os quatorze que entraram, e a página diz isso sem adjetivo.

## Passar a ronda adiante
Bia fez a ronda de novembro porque Iara deixou um bilhete. Ele responde quatro perguntas, e nenhuma é "como funciona a ferramenta".

1. **Quem decide na minha ausência?** Renata aprova exceção. Tomás responde pela tabela de clientes.
2. **O que está esperando resposta?** O parecer do jurídico; cobrar no dia 10.
3. **Onde eu costumo errar?** "Eu escrevi a regra dos eventos. Leia essa com desconfiança."
4. **O que não precisa ser feito em novembro?** O mapa. Pode esperar dezembro.

A terceira linha é a rara. Foi ela que levou Bia ao erro que Iara não via.

## Quem faz a ronda, quem decide, quem conserta
Três papéis, e convém que não caiam todos na mesma pessoa.

- **Quem faz a ronda** acha e pergunta. Precisa de curiosidade, tempo reservado e nenhuma autoridade especial.
- **Quem responde pela decisão** diz se ela continua, muda ou sai.
- **Quem conserta** é o time do sistema.

Quando os três se juntam, a ronda se corrompe devagar. Quem acha e também decide passa a achar menos, para decidir menos. Quem acha e também conserta aprende que cada achado é trabalho seu.

Há uma exceção honesta: em uma empresa de quinze pessoas, os três papéis são uma tarde de sexta. Então separe no **tempo**. Primeiro anote tudo, sem consertar nada. Depois decida.

# quebre
## Dezesseis anos de rondas, e a ponte caiu
A planilha da parte curta mentia porque ordenava mal as datas. O caso a seguir é pior: o problema certo estava na lista.

Em 28 de janeiro de 2022, às 6h37, a ponte Fern Hollow, em Pittsburgh, desabou com um ônibus e quatro carros em cima. Um quinto carro caiu logo depois. Ela tinha 136 metros e ficou uns 30 metros abaixo, no fundo de um parque. Ninguém morreu; duas pessoas tiveram ferimentos graves [@ntsb2024, p. xvii]. A agência federal que investiga acidentes de transporte publicou o relatório dois anos depois.

A ponte era inspecionada. De 2005 a 2021 foram nove inspeções de rotina, uma a cada dois anos, e, a partir de 2014, também uma no ano do meio [@ntsb2024, p. 76]. Todos os relatórios registraram ferrugem e perda de material nas pernas [@ntsb2024, p. 77]. Desde 2007, recomendavam consertar as pernas. O conserto nunca foi feito [@ntsb2024, p. 78]. Em 2013, havia ali um buraco de 28 centímetros de lado. Em 2021, 30 centímetros [@ntsb2024, p. 77].

Por que ninguém consertou, se estava escrito? Cada recomendação recebia um código, de 0 a 5. O 0 pedia ação em sete dias, e o 1, em seis meses. O 2 dava prazo até a inspeção seguinte, dois anos [@ntsb2024, p. 36]. Os itens 0 e 1 foram resolvidos: placas de peso, um poste enferrujado, uma peça que já caía. A perna da ponte era 2. E o sistema estadual que acompanhava as recomendações só gerava relatório dos códigos 0 e 1. Os outros, nas palavras de um engenheiro do estado, caíam fora de qualquer relatório [@ntsb2024, p. 78].

```svg alt="Seis códigos de prioridade. 0 e 1 aparecem no relatório e foram consertados. Abaixo de uma linha tracejada, 2 a 5 não aparecem em nenhum. A perna da ponte era 2" legenda="A linha tracejada é o limite do que o relatório do estado mostrava. A perna era o primeiro item abaixo dela."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Onde a perna da ponte estava</text><rect x="14" y="44" width="216" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="30" y="65" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">0</text><text x="52" y="65" font-size="15" text-anchor="start" fill="#e6edf3">7 dias</text><rect x="14" y="80" width="216" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="30" y="101" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">1</text><text x="52" y="101" font-size="15" text-anchor="start" fill="#e6edf3">6 meses</text><rect x="14" y="130" width="216" height="30" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="30" y="151" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">2</text><text x="52" y="151" font-size="15" text-anchor="start" fill="#e6edf3">próxima inspeção</text><rect x="14" y="166" width="216" height="30" rx="7" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><text x="30" y="187" font-size="17" text-anchor="middle" fill="#a9b7c6" font-weight="700">3</text><text x="52" y="187" font-size="15" text-anchor="start" fill="#e6edf3">entra na agenda</text><rect x="14" y="202" width="216" height="30" rx="7" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><text x="30" y="223" font-size="17" text-anchor="middle" fill="#a9b7c6" font-weight="700">4</text><text x="52" y="223" font-size="15" text-anchor="start" fill="#e6edf3">quando houver verba</text><rect x="14" y="238" width="216" height="30" rx="7" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><text x="30" y="259" font-size="17" text-anchor="middle" fill="#a9b7c6" font-weight="700">5</text><text x="52" y="259" font-size="15" text-anchor="start" fill="#e6edf3">próximo ciclo</text><path d="M10 121H390" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="244" y="72" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">no relatório</text><text x="244" y="94" font-size="15" text-anchor="start" fill="#34d399">consertados</text><text x="244" y="150" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">a perna da ponte</text><text x="244" y="172" font-size="15" text-anchor="start" fill="#fb8b8b">desde 2007</text><text x="244" y="216" font-size="15" text-anchor="start" fill="#a9b7c6">em nenhum</text><text x="244" y="236" font-size="15" text-anchor="start" fill="#a9b7c6">relatório</text></svg>
```

A causa provável apontada pela agência foi a falha da cidade em agir diante de recomendações repetidas. Contribuíram inspeções malfeitas, cálculos errados de carga e supervisão fraca [@ntsb2024, p. 103].

Três coisas passam desse caso para uma lista de regras, por nossa leitura:

- **O item do meio é o mais perigoso.** O urgente é feito, porque grita. O trivial não importa. O "importante, sem pressa" perde toda semana para algo que grita, e cada adiamento é razoável.
- **A repetição precisa contar.** A mesma frase, repetida de relatório em relatório, valia no sistema o mesmo que na primeira vez. Daí a regra da terceira vez. Depois do desabamento, o estado mandou perguntar, em cada revisão anual, se algum item 2 deveria ser 0 ou 1 [@ntsb2024, p. 80].
- **Alguém precisa ser dono do espaço entre achar e consertar.** A empresa que inspecionava escrevia. A cidade recebia. O estado contava os itens 0 e 1.

::: limite Uma ponte não é um banco
Regra de arquitetura vencida raramente derruba alguma coisa sozinha, e o prejuízo costuma ser lento e pequeno. O caso foi escolhido por ter sido investigado a fundo, com documentos de dezesseis anos. Ele mostra **como** uma boa lista falha. Não mostra com que frequência isso acontece.
:::

## Um contraste brasileiro, menor e animador
Neil Barbosa, em dissertação da Universidade de Brasília, acompanhou cinco pontes e viadutos de uma rodovia federal no Maranhão, a BR-135, com inspeções de 2013, 2018 e 2020. Ele propõe uma nota que ordena quem precisa de obra primeiro. Em 2013, a pior das cinco era a do quilômetro 45,67. Entre 2014 e 2015 ela recebeu reforço, e em 2018 tinha passado de "ruim" para "boa" [@barbosa2025, p. 120]. Outra, também tratada como crítica, foi reforçada e subiu [@barbosa2025, p. 122].

A diferença em relação a Pittsburgh está no que se comparou. Ali alguém pôs as cinco **lado a lado**, e uma delas tinha de ser a pior. Em Pittsburgh, cada item era comparado com uma escala. Ninguém é o pior de uma escala.

São cinco estruturas, a nota foi calculada depois das obras, e o trabalho não mostra que a nota causou o reforço. O próprio texto lembra que ter um sistema de gestão não impediu outros desabamentos no país, como o da ponte entre o Maranhão e o Tocantins, em dezembro de 2024, com 14 mortes confirmadas [@barbosa2025, p. 16 e 17]. Leve a pergunta: *das regras que temos, qual é a pior hoje?* Ela obriga a resposta que "alguma está urgente?" deixa escapar.

## Oito anos sabendo, duas semanas consertando
O caso de Pittsburgh parece pedir mais dinheiro. Às vezes pede. Repenning e Sterman contam o de uma refinaria em Lima, no estado de Ohio, que diz outra coisa.

A refinaria cortou custos nos anos 1980, e a manutenção preventiva foi junto. Vieram mais quebras, mais conserto às pressas e menos tempo para prevenir. Em 1994, três pessoas da casa começaram um programa em que equipes simulavam a fábrica em um jogo e viam a piora antes da melhora. Nenhuma era da direção: um especialista em equipamento, um supervisor de treinamento e uma pessoa da engenharia. Nos primeiros seis meses, o custo da manutenção **subiu** 30%. Como todos tinham visto aquilo no jogo, ninguém cancelou o programa [@repenning2001, p. 85].

O detalhe mais útil é pequeno. Uma equipe acabou com uma queima de gás que desperdiçava 1,5 milhão de dólares por ano. Levou duas semanas e gastou 5 mil dólares. As pessoas conheciam o problema, e sabiam a solução, **havia oito anos** [@repenning2001, p. 86]. Faltava a ideia de que alguém podia parar para fazer aquilo.

Em 1996 a empresa anunciou que venderia ou fecharia a refinaria. Ela foi vendida em 1998 e continuou aberta [@repenning2001, p. 85 e 86]. Os números de ganho vêm de quem conduziu o programa, em apresentações do setor, e não há uma refinaria igual que tenha ficado sem ele. Use o caso como mecanismo: **pergunte na ronda o que as pessoas já sabem consertar e nunca puderam.**

## A ronda que virou esteira de cansaço
As equipes que mantêm os serviços do Google no ar deram nome a um tipo de trabalho: **labuta**, o que é manual, repetitivo, automatizável, sem valor que dure, e cresce junto com o sistema. Vivek Rau, que escreveu o capítulo, conta que a meta interna é ficar abaixo de metade do tempo, porque a labuta tende a ocupar tudo se ninguém a segura. A média relatada era de 33%, com gente em 0% e gente em 80% [@rau2016]. São números da própria empresa, sobre ela mesma.

O teste para a sua ronda sai dali. **Se, depois de um ano, a ronda faz os mesmos consertos com as mesmas mãos, ela virou labuta.** A pergunta do trimestre inclui: qual achado deste trimestre poderia nunca mais acontecer?

A ponte ferroviária do Forth, na Escócia, dá a imagem oposta. Durante décadas, "pintar a ponte do Forth" foi expressão inglesa para tarefa sem fim. Em 2011, a dona da ferrovia anunciou o fim da pintura: depois de dez anos e mais de 130 milhões de libras, a proteção nova deveria durar mais de vinte anos [@networkrail2011]. Dois detalhes estragam a moral pronta. O tamanho do serviço foi difícil de prever porque se investiu pouco nos anos 1970 e 1980. E a empresa avisou que voltaria de tempos em tempos às partes mais expostas [@networkrail2011]. Trocar a tinta diminuiu a ronda. Não acabou com ela. E a fonte é a dona da obra, no dia da festa.

## O número que faz a ronda parar de procurar
Otto gostava de "onze de doze vivas". Uma área começa a ser elogiada pelo número, e três coisas acontecem sem que ninguém minta.

1. **Renova-se em lote.** Doze datas novas em dez minutos. Todas vivas, nenhuma relida.
2. **Deixa-se de registrar.** Regra que não entra na lista não pode vencer.
3. **Tira-se o que está difícil.** A regra sem nome é "deixada de lado", e o risco continua lá.

O IBGE dá um exemplo que incomoda pelo lado contrário. Em uma etapa da limpeza de normas federais, examinou 58 atos antigos e revogou os 58 [@ibgeatos]. É um resultado excelente, e ele conta também que, até alguém olhar, os 58 constavam como normas. Por quanto tempo uma pilha inteira pode estar morta sem que um número denuncie?

Uma defesa: ao lado de "quantas vivas", escreva **quando cada uma foi relida por alguém que não a escreveu**. Escolher medidas que resistem é assunto de [aula:medirea].

## Pôr um programa para ler tudo toda noite
Se o trabalho é conferir se o código segue o texto, por que não entregar a um modelo de linguagem? Ruoyu Su e colegas testaram quatro modelos com 980 registros de decisão de 109 projetos abertos. Na parte conferida por especialistas, os dois melhores acertaram mais de 90% dos casos [@su2026, p. 7].

Onde erraram é o que importa. As decisões sobre infraestrutura e implantação somaram 42% dos rótulos difíceis, e as guiadas por princípio ou intenção, 26% [@su2026, p. 8]. O modelo também tinha dificuldade em separar "não encontrei prova" de "não cumpre" [@su2026, p. 10]. São as regras de nível 3 a 5: as que mais precisam de ronda.

O uso razoável hoje, em nossa leitura, é como quem ajuda na ronda da semana. Ele aponta, uma pessoa confirma, e "não encontrei prova" vira pergunta para o time. Dar a ele o poder de barrar entregas traz de volta o teste que falha à toa, aquele que Bia desligou na véspera do feriado.

## Quem perde com a arquitetura bem cuidada
- **Quem faz a ronda.** É um trabalho que todo mundo quer ver feito e que rende pouco na carreira. Linda Babcock e colegas mostraram, em laboratório, que em grupos mistos as mulheres se oferecem cerca de 50% mais que os homens para tarefas desse tipo. Em grupos de um gênero só, a diferença some [@babcock2017, p. 717]. O que pesa é a expectativa sobre quem vai ceder. Rodízio com nome e data resolve melhor que pedir voluntárias. E o que a ronda evitou entra na avaliação de quem a fez.
- **Quem recebe a visita.** Uma pergunta por semana é cuidado. Cinco, da mesma pessoa, sobre o mesmo time, parecem perseguição. Mostre o motivo da escolha.
- **Quem vive da regra aposentada.** Celeste e a equipe dela.
- **Quem nunca aparece na lista.** A atendente que contorna uma regra ruim quarenta vezes por dia. Ela não abre exceção, porque não sabe que existe uma. Susan Leigh Star e Anselm Strauss lembram que nenhum trabalho é visível ou invisível por natureza: depende de quem olha e com que instrumento [@star1999]. A lista de regras é um instrumento. Uma vez por trimestre, saia dela e pergunte no balcão.

## Quando não fazer nada disso
**Três pessoas e um sistema.** Conversem na segunda-feira. Uma folha resolve.

**Meses de emergência.** Mantenha duas linhas: conferência desligada e regra de segurança sem nome. O resto espera, com data para voltar.

**Quando ninguém pode decidir.** Se a ronda acha e nenhuma pessoa tem poder para mudar, ela produz um arquivo de avisos ignorados, que é pior que nada no dia do problema. Resolva primeiro quem responde. É a conversa de [aula:patrocinio].

**Quando o conjunto está errado.** Doze regras muito bem cuidadas para um negócio que mudou de ramo. A ronda não percebe isso, porque pergunta por cada árvore. A saída está em [aula:faseh].

# agora
## Na segunda-feira: a primeira ronda do conjunto
Reserve noventa minutos. Você vai sair com uma folha, e não com um programa de governança.

1. **Liste o que limita alguém hoje.** Até quinze linhas. Se passar disso, escolha as que mais doem quando são furadas.
2. **Ao lado de cada uma, três marcas:** nome, data, conferência. Vazio é resposta.
3. **Pergunte a dois times:** "o que vocês fazem sempre igual, e eu não acho escrito?". Acrescente até três linhas.
4. **Escolha a pior.** Uma só. Com o motivo.
5. **Marque o ritmo de cada linha:** semana, mês, trimestre, semestre, ano, ou "só se acontecer algo".
6. **Escolha uma candidata a sair.** Não a tire hoje. Descubra quem a escreveu e que medo ela responde.
7. **Mande três frases a quem apoia o trabalho:** o que observei, que risco há, qual o próximo passo.

::: exemplo A folha do ano, para copiar
| Quando | Olho | Decido | Quem está na sala |
|---|---|---|---|
| sexta, 9h | conferências paradas, datas, nomes, terceira vez | o que sobe um degrau | eu |
| primeira terça do mês | exceções por regra, espera, custo, risco | pedir a revisão de uma regra | eu e um time que usa |
| março, junho, setembro, dezembro | mapa, roteiro, candidatas a sair | os cinco vereditos | quem responde por cada regra |
| janeiro e julho | tecnologias em uso e em teste | o que para de ser teste | liderança técnica dos times |
| fevereiro | princípios, riscos que não vieram, regras não escritas | o que sai do conjunto | arquitetura, negócio, jurídico |
:::

## Frases para as conversas que travam
- **Para quem escreveu a regra:** "Que problema ela resolveu? Quero escrever o que ainda precisa dela."
- **Para o time que desligou a conferência:** "O que ela travava? Se ela erra, a gente conserta. Se ela acerta, a gente conserta outra coisa."
- **Para quem quer cortar as horas:** "Com duas horas, eu largo os princípios e as datas baratas. Fico com conferências paradas e regras sem nome. Você concorda com essa troca?"
- **Para quem diz que é tudo burocracia:** "Qual delas atrasou você no último mês? Vamos começar por essa."
- **Quando a regra é sua:** "Fui eu que escrevi. Por isso, prefiro que outra pessoa diga se ela ainda serve."

## O sistema entrou no ar: quem faz o quê nos três cargos
O lançamento junta os três cargos na mesma foto. Trinta dias depois, cada um tem uma tarefa, e ninguém a combinou.

| | O que faz | O que pergunta | O que não faz pela outra |
|---|---|---|---|
| **Principal** (Iara) | Mantém a folha de suposições, refaz o dia ruim com a equipe, atualiza a decisão com o que se viu | "O que supusemos e ainda não sabemos?" | Não vira plantão do sistema, nem conserta a fila no lugar de Bia |
| **Gerente** (Janaína, que lidera integrações) | Guarda quatro horas da equipe até o dia 90, cobra o prazo que escorregou, protege quem conta o erro | "Quem saiu do projeto cedo demais?" | Não marca "confirmada" para fechar a lista, nem escolhe o desenho |
| **Diretora** (Renata, que chega em setembro) | Paga os noventa dias como parte do projeto, e pergunta pelo resultado prometido | "Está valendo para quantas pessoas, e o que elas ganharam?" | Não anuncia "entregue" com a primeira das três luzes acesas |

```svg alt="Três linhas do dia 0 ao dia 90. A principal lê a folha nos dias 7, 30 e 90; a gerente guarda horas o tempo todo; a diretora paga antes e pergunta no fim" legenda="Os dias 7, 30 e 90 são os da folha. A linha vermelha marca onde o projeto costuma perder as pessoas."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Noventa dias, três trabalhos diferentes</text><g transform="translate(12 46)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 20l10 0" /><path d="M6 6l6 -1l6 1" /><path d="M12 3l0 17" /><path d="M9 12l-3 -6l-3 6a3 3 0 0 0 6 0" /><path d="M21 12l-3 -6l-3 6a3 3 0 0 0 6 0" /></g><text x="44" y="64" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">Principal</text><text x="388" y="64" font-size="15" fill="#e6edf3" text-anchor="end">lê a folha: 7, 30, 90</text><path d="M52.0 88H371.5" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><g transform="translate(12 112)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2v-12" /><path d="M16 3v4" /><path d="M8 3v4" /><path d="M4 11h16" /></g><text x="44" y="130" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Gerente</text><text x="388" y="130" font-size="15" fill="#e6edf3" text-anchor="end">guarda quatro horas</text><path d="M52.0 154H371.5" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><g transform="translate(12 178)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="44" y="196" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">Diretora</text><text x="388" y="196" font-size="15" fill="#e6edf3" text-anchor="end">paga antes e pergunta no fim</text><path d="M52.0 220H371.5" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><circle cx="77" cy="88" r="9" fill="#6aaeff"/><circle cx="158" cy="88" r="9" fill="#6aaeff"/><circle cx="372" cy="88" r="9" fill="#6aaeff"/><rect x="52.0" y="145" width="319.5" height="18" rx="5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="24" cy="220" r="9" fill="#c084fc"/><circle cx="372" cy="220" r="9" fill="#c084fc"/><path d="M127 72V240" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="134.55" y="252" font-size="15" fill="#fb8b8b" text-anchor="start">a equipe costuma sair aqui</text><text x="52.0" y="286" font-size="15" fill="#a9b7c6" text-anchor="middle">no ar</text><text x="158.5" y="286" font-size="15" fill="#a9b7c6" text-anchor="middle">30</text><text x="371.5" y="286" font-size="15" fill="#a9b7c6" text-anchor="end">dia 90</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="7s" repeatCount="indefinite" path="M52.0 88H371.5"/></circle></svg>
```

O teste de 14 de maio escorregou porque Janaína já tinha passado Bia para o projeto seguinte. Ela disse isso na reunião: "o prazo era da Bia, e a agenda era minha". Uma diretora leria a mesma cena um andar acima. O orçamento do projeto acabava no lançamento. Quem pagaria pelas quatro horas?

## O assistente de IA que ajuda a lembrar
| O assistente | A pessoa | Como se confere |
|---|---|---|
| Lê o desenho aprovado e lista as suposições, com a frase de onde tirou cada uma | Corta as que não são suposição e acrescenta as que só foram ditas em voz alta | Cada linha tem a frase original ao lado |
| Junta os horários de um dia ruim a partir dos registros | Pergunta a quem atendeu o que os registros não mostram | A ligação das 9h10 aparece? Ela não estava em registro nenhum |
| Compara o desenho com o que está no ar e aponta diferenças | Diz quais são erro, quais são decisão e quais são sobra | Três diferenças ao acaso, abertas no sistema |
| Rascunha a nota que atualiza a decisão | Escreve quem decidiu e assina | Outra pessoa entende a nota sem ajuda |

Proíba uma coisa por escrito: **o assistente não marca "confirmada"**. Ele tende a trocar "não achei problema" por "está certo". A diferença entre as duas frases é a sexta linha da folha de Iara. E, ao montar o dia ruim, leve horários e contagens. O nome e a conta das clientes não entram.

## A semana que vem, em 140 minutos
```svg alt="Escada de cinco degraus: segunda 20 minutos, terça 40, quarta 15, quinta 50 e sexta 15" legenda="Cada degrau usa o anterior: sem a lista de terça, não há a escolha de quarta. O número é o tempo em minutos."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">140 minutos que sobem um degrau por dia</text><rect x="12" y="224" width="376" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(20 230)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="54" y="248" font-size="15" fill="#e6edf3" text-anchor="start">seg · qual das três luzes?</text><text x="378" y="248" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">20 min</text><rect x="34" y="180" width="354" height="36" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><g transform="translate(42 186)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="76" y="204" font-size="15" fill="#e6edf3" text-anchor="start">ter · seis suposições</text><text x="378" y="204" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">40 min</text><rect x="56" y="136" width="332" height="36" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(64 142)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="98" y="160" font-size="15" fill="#e6edf3" text-anchor="start">qua · a mais cara</text><text x="378" y="160" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">15 min</text><rect x="78" y="92" width="310" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(86 98)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><text x="120" y="116" font-size="15" fill="#e6edf3" text-anchor="start">qui · refazer o dia ruim</text><text x="378" y="116" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">50 min</text><rect x="100" y="48" width="288" height="36" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(108 54)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="142" y="72" font-size="15" fill="#e6edf3" text-anchor="start">sex · pedir o tempo</text><text x="378" y="72" font-size="15" fill="#c084fc" text-anchor="end" font-weight="700">15 min</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M6 242L94 66"/></circle></svg>
```

1. **Segunda, 20 minutos.** Escolha um sistema que entrou no ar há menos de seis meses. Pergunte: está escrito, no ar ou valendo? Para quem?
2. **Terça, 40 minutos.** Abra o desenho e liste até seis suposições. Dê a cada uma uma das três respostas.
3. **Quarta, 15 minutos.** Escolha a "não verificada" mais cara. Ponha um papel e um dia ao lado dela.
4. **Quinta, 50 minutos.** Refaça um dia ruim com quem estava lá, pelos papéis. Escreva o que teria mostrado o problema mais cedo.
5. **Sexta, 15 minutos.** Conte a uma pessoa que decide o orçamento quanto tempo isso levou, e peça o mesmo tempo no próximo projeto.

::: exercicio A proposta aguenta o dia ruim?
Uma rede de bicicletas compartilhadas, fictícia, teve um sábado ruim. Às 7h, o aplicativo mostrou bicicletas em uma estação vazia. Às 8h30, onze pessoas reclamaram. Às 10h, alguém viu que o sensor da estação estava sem bateria desde sexta à noite. A proposta é uma tela com a carga de cada bateria, vermelha abaixo de 15%. (a) Refaça o sábado com a tela ligada. O que você precisa saber para responder? (b) No domingo seguinte, uma estação mostrou zero bicicletas e tinha nove; o sensor estava carregado e sujo de lama. A tela ajudaria? (c) Escreva a decisão em três frases. (d) O que a gerente e a diretora fazem?
:::
::: solucao
(a) Falta saber como a carga caiu na sexta. Se passou de 15% às 18h, a tela ficaria vermelha com a equipe ainda trabalhando, e o sábado mudaria. Se a bateria caiu de 40% a zero em uma hora, a tela avisaria tarde. E falta saber quem olha a tela na sexta à noite. (b) Não. A bateria estava bem. O que ajudaria é comparar o número mostrado com as retiradas e devoluções. (c) "A tela de bateria entra em duas semanas. A comparação entre o sensor e as retiradas entra junto, porque o domingo mostrou que a tela não vê esse caso. Voltamos a olhar em 30 dias, com os sábados." (d) A gerente define quem olha a tela na sexta às 20h e o que essa pessoa pode mandar fazer. A diretora pergunta quantas estações já enganaram alguém e paga a conferência até o dia 90.

**Correção, de 0 a 5.** Percebe que falta um dado antes de dizer que a tela ajudaria (1). Diz que ela não ajuda no domingo (1). A decisão cobre os dois dias sem inventar um projeto grande (1). Põe uma pessoa e uma hora ao lado da tela (1). Separa a tarefa da gerente da tarefa da diretora (1).
:::

## Exercícios
::: exercicio 1. Escolha o ritmo
Uma decisão tem intervalo ideal de 5 meses. Os ritmos disponíveis são mês, trimestre e ano. (a) Qual escolher, e quanto custa a mais? (b) E se houver o semestre?
:::
::: solucao
(a) Trimestre: $\rho = 3/5 = 0{,}6$ e $g = (0{,}6 + 1{,}667)/2 = 1{,}133$, ou 13% a mais. Ano: $\rho = 12/5 = 2{,}4$ e $g = (2{,}4 + 0{,}417)/2 = 1{,}408$, ou 41%. Fica o trimestre. (b) Semestre: $\rho = 1{,}2$ e $g = (1{,}2 + 0{,}833)/2 = 1{,}017$. O custo a mais cai para menos de 2%.
:::
::: exercicio 2. Prove que seis meses é a melhor parada
Entre os ritmos $a$ e $b$, você pode acrescentar **um** ritmo $m$. Prove que o pior custo a mais é menor quando $m = \sqrt{ab}$. Aplique a trimestre e ano, e a semana e mês.
:::
::: solucao
Pelo segundo teorema, o pior caso entre $a$ e $m$ depende só de $m/a$, e entre $m$ e $b$, só de $b/m$. A função $k \mapsto (\sqrt{k} + 1/\sqrt{k})/2$ cresce para $k > 1$. Logo, o pior caso total é o da **maior** das duas razões. O produto delas é $b/a$, fixo. Se uma é maior que $\sqrt{b/a}$, a outra é menor. A maior das duas é mínima quando são iguais: $m/a = b/m$, ou $m = \sqrt{ab}$.

Trimestre e ano: $\sqrt{3 \times 12} = 6$ meses, exatamente o semestre. Semana e mês: $\sqrt{1 \times 4{,}33} = 2{,}08$ semanas, quase a quinzena.
:::
::: exercicio 3. A conta do estoque
Uma cooperativa de táxi tem 20 regras. Nascem 3 por mês e saem 4% ao mês. Cada regra gasta 20 minutos por mês. Há 18 horas por mês. (a) O conjunto cabe hoje? (b) Onde ele para de crescer? (c) Quando deixa de caber? (d) Que saída mensal o faria caber para sempre?
:::
::: solucao
(a) Cabem $18 \times 60/20 = 54$ regras; há 20. Cabe. (b) $3/0{,}04 = 75$. (c) $N(t) = 75 - 55\,e^{-0{,}04 t} = 54$ dá $t = \ln(55/21)/0{,}04 \approx 24$ meses. (d) $3/s \le 54$ pede $s \ge 5{,}6\%$ ao mês. Com 20 regras, isso é pouco mais de **uma** por mês. Com 54, são três. Uma meta fixa de "uma por mês" funcionaria no primeiro ano e falharia no terceiro.
:::
::: exercicio 4. Quatro respostas
Uma biblioteca municipal tem a regra "todo livro devolvido volta à estante em 24 horas". Classifique: (a) às segundas demora 48, porque o domingo não tem equipe, e ninguém combinou isso; (b) os livros da filial dependem de um carro da prefeitura que ainda não veio; (c) livros molhados ficam cinco dias secando; (d) a estante infantil é reposta em 6 horas, com registro.
:::
::: solucao
(a) Não cumpre, e ainda não é "desvia": falta alguém decidir. O primeiro passo é perguntar se 48 horas às segundas incomoda alguém. (b) **Espera**, com nome de quem cobra o carro e data para cobrar. (c) **A regra precisa mudar**: cumpri-la estragaria o acervo. (d) **Cumpre**, e há prova. A armadilha é marcar (a) como "desvia". Desvio tem dono, motivo e fim. Aqui não há nenhum dos três.
:::
::: exercicio 5. Responda à Celeste
Ela escreveu a regra, dirige quatro pessoas e perguntou na frente de todos: "está dizendo que a minha equipe não faz falta?". Escreva o que você diz ali, em até quatro frases, e o que faz nas 24 horas seguintes. Depois, diga em uma frase como uma diretora leria a mesma cena.
:::
::: solucao
Uma resposta possível: "Não. A regra resolveu o problema dos dois saldos, e quero manter o que ainda depende dela. O que vi foi que 41 relatórios internos esperaram nove dias. Posso ir à sua mesa amanhã para a gente separar quais precisam mesmo passar?" Nas 24 horas: ir até lá sem Otto, levar os 41 casos, perguntar que erro ela teme e escrever a resposta com as palavras dela.

**Critérios.** A resposta (1) separa a regra da equipe; (2) traz um fato, e não uma opinião; (3) tira a decisão da frente da plateia sem fugir dela; (4) não promete que nada vai mudar, porque vai; (5) não usa Otto como ameaça. Perde pontos quem elogia a equipe de um jeito que soa falso e quem pede desculpa por ter olhado. Também é defensável manter a regra por um trimestre, se a pessoa disser o que medirá.

**Uma diretora leria:** quatro cargos dependem de uma regra; preciso saber o que essas pessoas farão antes de mexer nela.
:::

## Uma questão de qualificação: a travessia
::: exercicio 6. Seis horas por semana, três semanas de prazo
A Travessia Camará, fictícia, leva passageiros de barco entre as margens de um rio. Você cuida das regras de operação há um ano, com seis horas por semana. A nova diretora chega em três semanas e pediu uma página. Você tem estes dados:

1. O painel diz 29 de 31 regras vivas.
2. Doze das 31 não são relidas há mais de dois anos por ninguém além de quem as escreveu.
3. Houve três quase batidas no atracadouro da noite em um ano. Em duas, a tripulação seguiu à risca a **regra 14**, que manda reduzir a velocidade ao passar por uma boia. A boia mudou de lugar em obras do porto.
4. A regra 9, de contagem manual de passageiros, recebeu nove pedidos de exceção em seis meses. Todos aprovados no mesmo dia.
5. A **regra 22** põe duas pessoas na rampa de embarque. Finanças calcula 400 mil por ano e lembra que não houve acidente na rampa em quatro anos. O sindicato defende a regra.
6. O chefe de operações diz: "corte a ronda para duas horas, ninguém percebe".

Escreva a página: o que vai fazer no próximo trimestre, o que propõe aposentar ou mudar, o que diz sobre a regra 22 e o que não sabe.
:::
::: solucao
**O que um bom texto percebe.** O dado 3 é o que tem perigo e tempo contado. A regra 14 está viva no painel, é cumprida, e **obedecê-la** leva ao risco. Isso derruba o dado 1 como prova de saúde e responde ao dado 6: alguém perceberia, e tarde.

**Uma página defensável.** *Esta semana:* suspender a regra 14 por escrito, com uma instrução provisória do comando de cada barco e a conferência da boia; avisar quem fiscaliza a navegação, se a norma pedir. *No trimestre:* reler as doze com alguém de fora, começando pelas que citam um lugar ou objeto que pode mudar. Tratar a regra 9 como regra a mudar: nove aprovações em um dia dizem que a exceção é a rotina; descobrir como se conta hoje e reescrever. *Horas:* manter seis por um trimestre, com data para reavaliar, porque as doze releituras têm fim.

**A regra 22.** Quatro anos sem acidente cabem em duas histórias: a rampa é segura, ou é segura **porque** há duas pessoas. O dado não separa as duas. Dá para pedir registros de quase quedas, horários de maré e lotação, e observar algumas viagens. Uma resposta parcial é possível: uma pessoa em viagens vazias de dia, duas nas outras, por três meses, combinado com o sindicato e com quem responde pela segurança. Também é defensável não testar, se um acidente for grave e o ganho pequeno. Aprovar o corte pelos 400 mil ou recusá-lo por princípio, sem dizer o que faltaria saber, é resposta fraca.

**O que o texto admite.** Três quase batidas são poucas; pode haver outras não contadas. Ninguém sabe se as doze regras velhas têm problema.

**Critérios, de 0 a 10.** Dá prioridade à regra 14 e explica por quê (3). Critica o painel com um dado (2). Trata a 9 como notícia sobre a regra (1). Diz por que a ausência de acidente não decide a 22 (2). Fala dos interesses de finanças, tripulação e operações sem culpar ninguém (1). Diz o que não sabe e quando volta (1). Quem abre a página com "29 de 31" perde dois pontos.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Nos conjuntos reais de decisões, as saídas acompanham as entradas, ou o estoque só cresce?

**Dado.** Quinze projetos abertos com pasta de decisões e histórico de mudanças de pelo menos três anos. Para cada mês: quantos registros nasceram, quantos mudaram de situação e quantos foram relidos, medido por alguma alteração feita por outra pessoa.

**Método.** Estimar a taxa de saída como fração do estoque e compará-la com uma taxa constante em número. Desenhar o equilíbrio previsto e ver se o estoque se aproxima dele. Duas pessoas classificam cinquenta mudanças, sem ver a resposta uma da outra, para saber se "relido" quer dizer releitura.

**Ameaças.** Projetos que mantêm a pasta por três anos são os mais disciplinados: o resultado vale para eles. Uma decisão que saiu de uso sem mudança no arquivo não aparece. E projeto aberto não tem diretoria, orçamento nem Celeste.

# lembrar
## O que está firme, o que é razoável e o que é aposta
**Firme.** A conta do calendário é provada: errar o intervalo por um fator dois custa 25%, e meia dúzia de ritmos cobre quase todos os casos. A conta do estoque também, dadas as hipóteses. Que uma recomendação repetida pode ficar anos sem dono está documentado em detalhe [@ntsb2024].

**Razoável.** A erosão tem causas de organização tanto quanto de técnica [@li2022]. Retirar vem menos à cabeça que acrescentar, com variação [@adams2021; @juvrud2024]. O trabalho preventivo é pouco reconhecido [@repenning2001; @healy2009].

**Aposta.** Que uma ronda semanal de quatro horas melhora os sistemas de uma empresa. Não encontramos, nesta busca, um estudo que compare organizações parecidas com e sem essa rotina. Os níveis, os vereditos e os ritmos vêm da prática da autora e se apoiam em um mecanismo plausível, e não em medida.

## Calendário ou sinal?
Há quem defenda que a data marcada é desperdício: reveja quando algo acontecer. E há quem responda que o sinal só toca para o que alguém imaginou. O modelo desta aula ajuda a dividir o terreno. Onde há medida e o risco muda devagar, o sinal vence. Onde não há medida, a data é a única defesa. O decreto federal manda fazer as duas coisas [@decreto12002, art. 67].

Connie Gersick acompanhou por anos uma empresa nova e viu os dois relógios funcionando no mesmo lugar: mudanças disparadas por **datas** combinadas e mudanças disparadas por **acontecimentos**. Cada relógio produzia um padrão próprio de constância e de virada [@gersick1994]. É um caso só, lido no resumo. Ele sugere que a pergunta "qual dos dois?" está mal feita.

A discordância real é sobre o custo de **interromper** as pessoas. Quem defende só o sinal costuma já ter vivido uma revisão anual que ninguém leu. A objeção é boa, e o remédio é a porta de saída: quem revê menos regras lê cada uma.

## Uma pessoa ou todo mundo?
Se é de todos, não é de ninguém. Se é de uma pessoa, ela sai e leva a memória. A pesquisa que lemos não decide entre as duas. Nossa preferência é **uma pessoa por mês, com nome, em rodízio de três**. O preço é real: cada troca perde contexto, e quem faz a ronda uma vez por trimestre nunca fica muito bom nela. Em troca, três pessoas sabem onde estão as rachaduras, e nenhuma delas fica conhecida como a fiscal.

## O que ainda não se sabe
- **Quantas regras uma equipe consegue ter na cabeça?** Dá para testar perguntando, sem consulta, quais regras valem para a mudança que a pessoa está fazendo hoje. Ameaça: quem responde estuda antes.
- **A regra que nunca é furada previne ou enfeita?** Seria preciso suspender algumas por sorteio e observar. Em muitas áreas isso não é aceitável. Nas baratas de desfazer, é.
- **Modelos de linguagem vão baixar o custo da ronda ou aumentar o número de regras?** Se conferir fica barato, escrever regra fica tentador. A conta do estoque diz o que olhar: o gasto por regra cai, e o nascimento pode subir mais.

## O que faria esta aula mudar de conselho
Um estudo em que equipes sorteadas para largar a ronda não tivessem mais surpresas que as outras depois de dois anos. Ou um que mostrasse que as horas de ronda rendem mais quando gastas em simplificar o sistema. A segunda hipótese nos parece possível, e é por isso que o conserto da causa entra na conta.

## Para levar
Uma lista de regras é um jardim com porta de entrada e sem porta de saída, até alguém abrir a segunda. Ponha as horas no papel antes da promessa. Junte as datas em poucos ritmos. Faça a terceira repetição subir um degrau. Pergunte todo mês o que saiu. E, quando a regra tiver dona, comece pelo medo que a fez escrever.
