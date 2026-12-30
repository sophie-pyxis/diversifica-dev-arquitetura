# ideia
## Coordenar é cuidar de dependências
Em 1994, Thomas Malone, do MIT, e Kevin Crowston, então na Universidade de Michigan, tentaram achar o que havia de comum entre uma linha de montagem, um sistema operacional e um time de basquete. A resposta deles cabe em uma linha: coordenar é administrar dependências entre atividades [@malone1994, p. 90]. Se nada depende de nada, não há o que coordenar. O corolário interessa a quem faz planos: um plano que não mostra dependência nenhuma ou descreve um trabalho muito raro, ou está escondendo a parte que mais precisa de cuidado.

Os dois autores notaram também por que o assunto some. A boa coordenação quase não aparece. Percebemos que ela existe quando falta: o avião parado porque não há portão livre, o quarto de hotel reservado para duas famílias [@malone1994, p. 90]. A espera é visível. A ligação que a causou, não.

::: definicao Dependência, nesta aula
Há uma dependência quando o andamento de uma ação precisa da entrega, no tempo certo, de outra ação, ou da presença de alguma coisa. É a definição de Diane Strode, em tese na Universidade Victoria de Wellington [@strode2012, p. 55]. Para trabalhar com ela, escreva quatro campos: **quem** precisa, **de quê**, **de quem** e **antes de quê**.
:::

A frase dos cartões de Sílvia, "preciso disto, de tal pessoa, antes daquilo", é essa definição posta na boca de alguém. Repare que ela separa três coisas que o plano de 12 dias juntou: o objeto, a pessoa e o momento.

## Escondida de quem?
"Escondida" parece uma propriedade da dependência. É uma relação entre ela e alguém. Nelson sabia que o ambiente tinha fila. Quem já tinha pedido acesso sabia dos 7 dias. A informação estava na prefeitura; faltava no plano. Vale separar quatro casos, porque cada um pede um remédio.

| Situação | Quem sabe | Exemplo na vacina | O que resolve |
|---|---|---|---|
| Conhecida e escrita | Todos | O acesso, depois do primeiro cartão | Acompanhar a data |
| Conhecida por uma pessoa | Alguém que não foi perguntado | A fila do ambiente, na cabeça de Nelson | Perguntar antes, em separado |
| Conhecida e sem dono | Todos, cada um achando que é do outro | O texto do aviso | Dar um nome a ela |
| Desconhecida por todos | Ninguém ainda | Uma exigência que só aparece no teste | Tentar cedo uma versão pequena |

A tabela é proposta desta aula. A segunda linha é a mais barata de resolver e a mais comum nos relatos que veremos. A quarta não se resolve com reunião: ninguém conta o que não sabe.

Strode acrescenta uma distinção que vale mais que a palavra "escondida". Uma dependência é **administrada** quando existe algum arranjo cuidando dela: uma reunião, um acordo de prazo, uma pessoa que avisa. É **não administrada** quando esse arranjo não existe, e então ela atrapalha o andamento [@strode2012, p. 125]. Uma dependência pode estar escrita na parede e continuar sem ninguém cuidando. O cartão torna visível. O dono, a data e o combinado é que administram.

## O que o plano da prefeitura esqueceu já tinha sido visto em campo
Strode acompanhou três projetos que usavam métodos ágeis e um que não usava. No primeiro, que ela chama de Land, com três pessoas no desenvolvimento, as esperas sem arranjo tinham nomes familiares. O time aguardava o setor jurídico confirmar os textos da tela. Aguardava o suporte instalar algo no servidor ou liberar o acesso a ele. Aguardava um fornecedor preparar a máquina [@strode2012, p. 151-152]. Texto, acesso e ambiente: os três cartões de Sílvia, em outro país e outra década. Sílvia e a prefeitura são fictícias; a coincidência mostra que o caso inventado não é exótico.

O detalhe mais instrutivo está em como ela classificou a espera pelo servidor. Não havia arranjo nenhum ali porque a duração era indeterminada [@strode2012, p. 150]. O problema maior de quem esperava era não saber até quando.

## Três famílias de dependência
A tese de Strode agrupa o que encontrou em três famílias: conhecimento, tarefa e recurso [@strode2012, p. 147]. O artigo de 2015, citado na primeira passada, transformou esse material em uma classificação com regras de decisão.

| Família | O que falta para andar | Na prefeitura |
|---|---|---|
| Conhecimento | Saber o que é preciso, quem sabe fazer, quem está fazendo o quê, o que já foi decidido antes | Que texto o aviso deve ter? Quem conhece o cadastro por dentro? |
| Tarefa | Outra atividade terminar, ou um processo do órgão seguir a sua ordem | Testar só depois de montar o ambiente |
| Recurso | Uma pessoa, um lugar, uma máquina ou uma peça de sistema estar disponível | O ambiente dividido com outros times |

O resultado que surpreende é a proporção. Nos quatro projetos, em média 73% dos pares entre arranjo e dependência cuidavam de **conhecimento**, com variação de 64% a 82%. Tarefa ficou com 17% e recurso com 10% [@strode2012, p. 256]. A autora avisa que os números são indicativos, porque nascem de uma leitura qualitativa de entrevistas. Mesmo com esse desconto, a direção é clara: o cronograma, que só sabe desenhar tarefa depois de tarefa, enxerga a família menor.

::: limite O que essas proporções não dizem
São quatro projetos, e a conta é de arranjos que cuidam das dependências, e não de dias perdidos. Uma única dependência de recurso pode custar mais que vinte de conhecimento. Use a proporção para saber onde procurar, e não para saber onde dói.
:::

## Uma entrega pode falhar de três maneiras
Malone e Crowston olharam por dentro a relação mais comum, em que alguém produz e outro usa. Ela traz três exigências [@malone1994, p. 93-95]:

1. **Pré-requisito**: a primeira atividade precisa terminar antes, e alguém precisa avisar que terminou.
2. **Transferência**: a coisa produzida precisa chegar a quem vai usar.
3. **Usabilidade**: o que chegou precisa servir.

Os três furos existem no caso da vacina. O acesso pode estar liberado desde terça-feira sem que ninguém tenha avisado. O arquivo pode estar pronto em uma pasta que o time não abre. O acesso pode chegar com permissão só de leitura, quando era preciso gravar. Nos três, quem entregou dirá, com razão, que entregou.

Daí sai um acréscimo ao cartão: "**vai servir se...**". Uma frase curta de aceite, escrita por quem pede: "vai servir se eu conseguir gravar um agendamento de teste e apagar depois". Ela evita descobrir no dia 7 que a espera recomeça.

```svg alt="Cartão de dependência com seis campos: preciso de, de quem, antes de, vai servir se, resposta combinada e sem resposta fazemos" legenda="Os três campos de cima fazem a dependência aparecer. Os três de baixo fazem alguém cuidar dela. Um cartão que para no meio continua sendo uma espera sem data."
<svg viewBox="0 0 400 344" font-family="system-ui"><rect width="400" height="344" fill="#0f1419"/><rect x="12" y="12" width="376" height="320" rx="12" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="150" y="49" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">preciso de</text><rect x="162" y="28" width="214" height="32" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="172" y="49" font-size="15" fill="#e6edf3" text-anchor="start">o acesso ao cadastro</text><text x="150" y="91" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">de quem</text><rect x="162" y="70" width="214" height="32" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="172" y="91" font-size="15" fill="#e6edf3" text-anchor="start">área de saúde</text><text x="150" y="133" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">antes de</text><rect x="162" y="112" width="214" height="32" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="172" y="133" font-size="15" fill="#e6edf3" text-anchor="start">começar o trabalho</text><text x="150" y="221" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">vai servir se</text><rect x="162" y="200" width="214" height="32" rx="6" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="172" y="221" font-size="15" fill="#e6edf3" text-anchor="start">eu gravar um teste</text><text x="150" y="263" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">respondem até</text><rect x="162" y="242" width="214" height="32" rx="6" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="172" y="263" font-size="15" fill="#e6edf3" text-anchor="start">sexta-feira, dia 7</text><text x="150" y="305" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">se não vier</text><rect x="162" y="284" width="214" height="32" rx="6" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="172" y="305" font-size="15" fill="#e6edf3" text-anchor="start">paramos e avisamos</text><path d="M24 162H376" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 5"/><text x="200" y="186" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">↑ faz aparecer   ·   ↓ faz alguém cuidar</text></svg>
```

## Vizinhas que se confundem com ela
| Ideia | Pergunta que responde | Diferença |
|---|---|---|
| Dependência | De que isto precisa para andar? | Existe mesmo quando nada atrasa |
| Bloqueio | O que está parado agora? | É uma dependência que já venceu |
| Risco | O que pode dar errado? | Tem chance de não acontecer; a dependência é certa, e o prazo dela é que tem risco |
| Suposição | O que tratamos como verdade sem conferir? | "O acesso já está liberado" é uma dependência disfarçada de suposição |
| Restrição | O que limita o conjunto? | Pode ser uma dependência entre muitas; veja [aula:restricao] |

A diferença entre dependência e bloqueio decide o momento da conversa. Quem só registra bloqueio conversa quando já perdeu dias. Quem registra dependência conversa enquanto ainda pode escolher.

## O que fica com as aulas vizinhas
Por que as pessoas erram o prazo mesmo conhecendo as esperas é assunto de [aula:atraso]. Achar a sequência que manda na data final e protegê-la está em [aula:critico] e [aula:buffer]. Como duas equipes devem conversar durante uma relação longa está em [aula:interacao], e como a divisão das equipes cria dependências, em [aula:conway]. Aqui a pergunta é anterior: como fazer aparecer quem espera por quem, e o que fazer no dia em que aparece.

# imagine
## O que a festa junina acerta e o que ela esconde
**Onde acerta.** O erro de quem organiza é de calendário, e não de esforço. Os três telefonemas gastam os mesmos minutos em um dia ou em três semanas. O que muda é o que acontece com as esperas: uma depois da outra, elas se somam; ao mesmo tempo, a mais longa cobre as outras.

**Onde engana.** Os três pedidos da festa são independentes. A prefeitura não pergunta de quem é a tenda. Em muitas cidades, porém, a licença pede a planta do local, e a planta depende do tamanho da tenda. Nesse dia o telefonema para a prefeitura volta com uma pergunta, e a espera da licença só começa a contar depois da resposta da igreja. Pedir tudo no mesmo dia continua sendo bom, porque a pergunta volta mais cedo. A conta de "só a mais longa" é que deixa de valer.

**O que esconde.** A história tem uma pessoa que organiza e pode ligar para quem quiser. Em uma organização, quem precisa e quem pode pedir costumam ser pessoas diferentes. O pedido passa por uma chefia, por um formulário, por um grupo de mensagens. O telefonema que falta, muitas vezes, é o que alguém tinha medo ou não tinha permissão de fazer.

# preveja
## Quem falou de 12 dias respondeu a outra pergunta
O plano dizia 12, e a resposta era 19. Repare que ninguém errou o tamanho do trabalho. Perguntaram "quanto tempo leva?", e o time respondeu quanto **trabalho** havia. Bira ouviu "quando fica pronto?". Uma pergunta é sobre esforço, a outra é sobre calendário, e a distância entre as duas é feita de esperas.

Uma forma de proteger a conversa é responder sempre com as duas partes: "12 dias de trabalho, contados a partir do dia em que tivermos acesso, ambiente e texto". A segunda metade é uma lista de dependências. Se ela não sai naturalmente, o prazo ainda não está pronto para ser dito no rádio.

## A reunião repete o que todos já sabem
Por que a fila de Nelson não apareceu antes, se ele estava na sala? Existe uma linha de experimentos sobre isso, chamada de **perfil oculto**. Os pesquisadores distribuem informações entre as pessoas de um grupo de modo que a melhor resposta só aparece se cada uma contar o que só ela sabe.

Li Lu, Connie Yuan e Poppy McLeod reuniram 65 estudos desse tipo, com 3.189 grupos. Os grupos citam muito mais as informações que todos têm do que as que uma pessoa só tem: a diferença é de dois desvios padrão, enorme para esse tipo de pesquisa. E os grupos com informação espalhada tiveram oito vezes menos chance de chegar à solução do que os grupos em que todos sabiam tudo [@lu2012]. Conversar por computador ou pessoalmente não mudou o resultado.

São experimentos, em geral com tarefas curtas e inventadas; não encontramos, nesta busca, um que tenha usado uma lista real de dependências. A aplicação ao plano é inferência da aula, e ela sugere uma ordem: **primeiro cada pessoa escreve sozinha, depois o grupo lê**. Foi o que Sílvia fez ao distribuir cartões em branco. Se tivesse perguntado em voz alta "alguém vê algum problema?", a sala teria concordado com os 12 dias.

## Quem pede espera notícia, e quem deve espera cobrança
Outra previsão que falha é a de que o outro lado vai avisar. Uma equipe da Microsoft e de duas universidades ouviu 26 pessoas em um produto com 300 profissionais e depois fez um levantamento com 775 respostas na empresa [@begel2009]. O retrato é este:

| Afirmação | Quanto |
|---|---|
| Preciso cobrar notícias de quem eu dependo | 49%, com frequência ou mais |
| De quem eu dependo me avisa por conta própria | 34%, com frequência ou mais |
| Itens de que dependo mudam sem que eu saiba | 67%, de vez em quando ou mais |
| Meu time tem dificuldade para decidir de quem é um item | 47% concordam |
| Quero saber mais sobre a situação de quem eu dependo | 79% concordam |

A parte mais curiosa está nas entrevistas. Quem dependia achava natural ser avisado. Quem devia achava natural ser perguntado, e algumas pessoas usavam a cobrança do outro como a própria lista de tarefas: se ninguém cobrou, não era urgente. Os dois lados se consideravam razoáveis, e entre eles crescia o silêncio.

São respostas sobre percepção, dadas por 31% das pessoas convidadas, em uma empresa, em 2009. A medida não diz quantos dias se perderam. Diz que "eles vão avisar" é uma suposição ruim em pelo menos um lugar grande e bem equipado.

## Pedir parece mais caro do que é
Se todos concordam que é melhor pedir cedo, por que se pede tarde? Uma parte da resposta vem da psicologia. Vanessa Bohns, da Universidade Cornell, revisou uma série de experimentos em que participantes pediram coisas variadas a mais de 14 mil pessoas desconhecidas. Antes de pedir, cada participante dizia quantas aceitariam. Em média, quem pede subestima a aceitação em 48% [@bohns2016].

A explicação proposta é uma diferença de ponto de vista. Quem pede pensa no trabalho que vai dar ao outro. Quem recebe o pedido sente também o constrangimento de dizer não. Em um dos experimentos, o tamanho do pedido quase não mudou a resposta, e a forma mudou muito: pedir direto à pessoa funcionou bem melhor do que entregar um papel com o pedido escrito [@flynn2012, p. 5].

Há duas lições e um aviso. O receio de incomodar é um mau conselheiro sobre o momento de pedir. E o pedido que vai por formulário, para um setor sem nome, perde justamente a força do pedido direto. O aviso: são pedidos pequenos, a estranhos, na rua ou no campus. Um setor com quarenta pedidos na fila não vai atender mais depressa porque alguém pediu olhando nos olhos. E se "sim" sai por constrangimento, ele vale menos do que parece: confirme a data por escrito e dê à pessoa uma saída honesta, como "se não der até quinta, me diga hoje".

## O sistema de tarefas também não vai contar
A próxima esperança costuma ser a ferramenta: "está tudo no quadro". Dois estudos sugerem cautela.

- Em uma empresa brasileira com cerca de 30 pessoas, Rachel Simões examinou três ciclos de trabalho, para a sua dissertação na UFRJ. O conhecimento das dependências era individual, e nem todos no time tinham o mesmo. As dependências não estavam todas no sistema de tarefas, e o gráfico de acompanhamento não as considerava [@simoes2019, p. 46-47 e 51].
- Em cinco projetos de código aberto, em que o registro é bem mais cuidadoso, usar só as ligações declaradas deu precisão média de 0,31 na previsão de atraso. Somar as ligações deduzidas, como "mesma pessoa" ou "mesma parte do sistema", levou a 0,62 [@choetkiertikul2015].

O segundo resultado é o mais forte. Mesmo onde as pessoas escrevem as dependências, boa parte da pista está em ligações que ninguém declarou. Duas tarefas na mesa da mesma pessoa dependem uma da outra, ainda que nenhum cartão diga isso.

# rodar
## Um plano é um desenho de setas, e ele tem uma conta só sua
Ponha cada cartão como um ponto. Desenhe uma seta do que precisa vir antes para o que vem depois. O resultado se chama **grafo dirigido**: pontos ligados por setas com sentido. A parede de Sílvia é um.

Chame de $d_i$ a duração do item $i$ e de $C_i$ o dia em que ele fica pronto. Quem não espera nada começa no dia zero. Quem espera só começa quando chega o último de que precisa:

$$ C_i = d_i + \max_{j \to i} C_j $$

A palavra importante é **máximo**. Somar é o que acontece ao longo de um caminho de setas. Tirar o máximo é o que acontece quando vários caminhos se encontram. A primeira passada usou as duas contas: 7 + 12, porque o trabalho vem depois do acesso, e o máximo entre 7, 5 e 2, porque os três pedidos correm juntos.

::: teorema Uma seta a mais nunca adianta a entrega
Se acrescentamos ao plano uma dependência que não estava desenhada, mantendo as durações e sem formar um círculo, nenhum $C_i$ diminui.
:::

::: demonstracao
Percorra os itens em uma ordem em que todo item vem depois daqueles de que precisa. O primeiro não espera ninguém nos dois desenhos, e o seu $C$ é igual. Suponha que, para todos os anteriores a $i$, o novo valor seja maior ou igual ao antigo. Em $C_i$, o máximo agora é tirado sobre os mesmos antecessores, com valores iguais ou maiores, e talvez sobre um a mais. Um máximo sobre um conjunto maior, com valores que não diminuíram, não diminui. Logo $C_i$ não diminui.
:::

A consequência incomoda e liberta. Toda dependência descoberta deixa a data igual ou a empurra. Por isso quem encontra uma parece portador de más notícias. O plano, porém, já era aquele antes da descoberta: o ambiente já precisava do acesso quando Bira falou no rádio. A descoberta não alonga o projeto. Ela encurta o tempo em que o time acredita em uma data impossível.

## "Costuma levar 7 dias" promete menos do que parece
Os 19 dias supõem que cada espera dure o costume. O que acontece quando às vezes ela demora mais? Vamos dar a cada pedido três destinos. As chances são inventadas para a aula; o valor do meio é o costume da folha.

| Pedido | Rápido (30%) | De costume (40%) | Demorado (30%) | Média |
|---|---|---|---|---|
| Acesso ao cadastro | 5 dias | 7 dias | 14 dias | 8,5 |
| Ambiente de teste | 3 dias | 5 dias | 10 dias | 5,9 |
| Texto do aviso | 1 dia | 2 dias | 8 dias | 3,5 |

Cada pedido, olhado sozinho, fica no costume ou abaixo dele em 70 de cada 100 vezes. Parece confortável. Mas o trabalho só começa quando chega o último. Se as três esperas não influenciam uma à outra, a chance de as três caberem no costume é $0{,}7 \times 0{,}7 \times 0{,}7 = 0{,}343$. Os 19 dias são cumpridos em um terço dos futuros.

| Dias até abrir | Chance de ser exatamente este | Chance de até este |
|---|---|---|
| 17 | 14,7% | 14,7% |
| 19 | 19,6% | 34,3% |
| 20 | 14,7% | 49,0% |
| 22 | 21,0% | 70,0% |
| 26 | 30,0% | 100% |

A média é de 21,6 dias. O número 19 continua certo para a pergunta da primeira passada, que era "se as respostas vierem no prazo de costume". A frase que Bira levou ao anúncio tinha essa condição. O que a tabela acrescenta é o preço da condição.

```svg alt="Gráfico de barras com a chance de cada total de dias: 17, 19, 20, 22 e 26. A linha tracejada separa os 34 por cento que cabem em 19 dias" legenda="Cada barra é a chance de abrir exatamente naquele dia, com as chances inventadas da tabela. À esquerda da linha estão os futuros em que os 19 dias se cumprem: cerca de um em cada três."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M24 210H384" stroke="#94a3b8" stroke-width="2"/><rect x="45" y="142.38" width="26" height="67.61999999999999" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="58" y="134.38" font-size="15" fill="#e6edf3" text-anchor="middle">14,7%</text><text x="58" y="232" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">17</text><rect x="117" y="119.84" width="26" height="90.16" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="130" y="111.84" font-size="15" fill="#e6edf3" text-anchor="middle">19,6%</text><text x="130" y="232" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">19</text><rect x="203" y="142.38" width="26" height="67.61999999999999" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2"/><text x="216" y="134.38" font-size="15" fill="#e6edf3" text-anchor="middle">14,7%</text><text x="216" y="232" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">20</text><rect x="275" y="113.4" width="26" height="96.6" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2"/><text x="288" y="105.4" font-size="15" fill="#e6edf3" text-anchor="middle">21,0%</text><text x="288" y="232" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">22</text><rect x="339" y="72.0" width="26" height="138.0" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2"/><text x="352" y="64.0" font-size="15" fill="#e6edf3" text-anchor="middle">30,0%</text><text x="352" y="232" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">26</text><path d="M173 44V210" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="20" y="28" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">cabe em 19 dias: 34%</text><text x="384" y="28" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">passa: 66%</text><text x="200" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">dias até abrir</text></svg>
```

## Quanto mais gente se espera, mais o último manda
O exemplo ilustra uma regra geral.

::: teorema O último demora mais do que o mais demorado, em média
Sejam $X_1, \dots, X_n$ esperas que correm ao mesmo tempo. Então $E[\max_i X_i] \ge \max_i E[X_i]$, com ou sem influência entre elas.
:::

::: demonstracao
Para qualquer $k$, em qualquer futuro, $\max_i X_i \ge X_k$. A média preserva essa ordem, e $E[\max_i X_i] \ge E[X_k]$. Como vale para todo $k$, vale para o maior dos $E[X_k]$.
:::

No exemplo, a maior das médias é 8,5, e a média do maior é 9,6. A diferença de 1,1 dia não aparece em nenhum pedido isolado. Ela nasce do encontro. É por isso que um plano que troca cada espera pela sua média sai otimista sempre que há caminhos que se juntam. O tema volta em [aula:pert], para tarefas, e em [aula:cauda], para programas que esperam vários outros.

O número de esperas pesa mais que o tamanho delas. Se cada uma cabe no combinado em 70% das vezes, sem influência entre si:

| Esperas ao mesmo tempo | Chance de todas caberem |
|---|---|
| 1 | 70% |
| 2 | 49% |
| 3 | 34% |
| 5 | 17% |
| 10 | 3% |

E se houver influência? Suponha que as três áreas parem no mesmo feriado. Os atrasos passam a andar juntos, e a chance conjunta sobe. Ela nunca passa da menor chance individual, que aqui é 70%. Entre 34% e 70% está a faixa razoável; o exemplo independente fica perto do piso. A conta sem influência é um bom aviso, e não uma medição.

## O último dia para pedir
A regra "peça no primeiro dia" funciona para o que falta logo no começo. Um projeto maior tem dependências que só serão usadas mais tarde, e pedir tudo no dia zero pode incomodar à toa, ou trazer uma coisa que envelhece na gaveta. A conta que ajuda é outra. Se o item é preciso no dia $n$ e a resposta costuma levar $L$ dias, o último dia para pedir é $n - L$. Se a dependência só foi descoberta no dia $t$, o atraso que ela causa é:

$$ \text{atraso} = \max(0,\ t + L - n) $$

Suponha que, no trabalho da vacina, três necessidades apareçam no dia 12. Os números são inventados.

| Descoberta no dia 12 | Preciso no dia | Demora | Último dia para pedir | Atraso |
|---|---|---|---|---|
| Aprovação de quem cuida da privacidade | 15 | 10 | 5 | 7 dias |
| Data para publicar o sistema | 18 | 12 | 6 | 6 dias |
| Treino das pessoas dos postos | 17 | 5 | 12 | nenhum |

As três foram descobertas na mesma reunião e parecem iguais. Uma custa uma semana, outra não custa nada. O que decide é a posição de $t$ em relação a $n - L$. Duas consequências práticas:

- **Ordene a lista pelo último dia para pedir**, e não pela importância nem pela data em que a coisa será usada. O treino vem por último, embora seja usado antes da publicação.
- **Use uma demora cautelosa.** Com $L$ igual ao costume, uma boa parte dos pedidos chega depois. Para o que não pode falhar, use o prazo em que 8 ou 9 de cada 10 pedidos parecidos chegaram. Como tirar esse número do histórico está em [aula:previsao].

## Uma compra de verdade, fase por fase
Os números até aqui são inventados. Estes foram medidos. Alessandro de Almeida e Hironobu Sano, da Universidade Federal do Rio Grande do Norte, seguiram 14 pregões eletrônicos feitos em 2014 pela Base Aérea de Natal, para itens básicos de manutenção. Contaram os dias em cada fase [@almeida2018, p. 98]. Refizemos o resumo a partir da tabela publicada:

| Fase | Quem age | Média | Metade fica até | Menor e maior |
|---|---|---|---|---|
| Montar o processo | Quem pede, controle interno, compras | 22,1 | 19 | 7 e 73 |
| Escrever o edital | Compras | 22,0 | 25 | 4 e 44 |
| Análise jurídica | Consultoria Jurídica, outro órgão | 20,9 | 22,5 | 6 e 33 |
| Corrigir o edital | Compras | 11,7 | 9 | 6 e 23 |
| Abrir | Quem conduz o pregão | 13,2 | 13 | 10 e 18 |
| Lances e resultado | Quem conduz o pregão | 30,1 | 23 | 2 e 78 |
| Homologar | Quem ordena a despesa | 4,3 | 1 | 0 e 15 |

Some os menores tempos de cada fase: 35 dias. O artigo comenta que, em hipótese, o pregão poderia ser feito em 38. Agora olhe os 14 pregões reais. Pela soma das fases, o mais rápido levou 82 dias e o mais lento, 191. **Nenhum chegou perto do melhor caso**, porque ninguém tem sorte nas sete fases no mesmo processo. Somar os mínimos é a forma mais educada de prometer o impossível, e é o que faz quem diz "se todo mundo colaborar, sai em um mês".

::: limite Um cuidado com a tabela publicada
O resumo impresso traz 37 dias como maior tempo da primeira fase, e a própria tabela tem um pregão com 73. Dois totais também não batem com a soma das fases. Por isso recalculamos tudo a partir das linhas, e os nossos números diferem um pouco dos do artigo. São 14 processos de uma organização, regidos por normas que mudaram desde então: servem para ver o formato da espera, e não para prever a sua compra.
:::

## Escrever sozinho, juntar, contar o que falta
Quantas dependências ainda estão escondidas depois da oficina? Parece uma pergunta sem resposta, e a biologia respondeu a uma igual. Para saber quantos peixes há em um lago, pescam-se alguns, marcam-se e devolvem-se. Dias depois pesca-se de novo. Se quase todos os peixes da segunda rede têm marca, o lago tem poucos. Se quase nenhum tem, há muitos que ninguém viu.

A engenharia de software usa a ideia há décadas para estimar defeitos que a revisão deixou passar: quem revisa faz o papel da rede [@briand2000, p. 3]. Troque defeito por dependência. Duas pessoas escrevem as suas listas **sem conversar**. A primeira encontra $n_1$, a segunda $n_2$, e $m$ aparecem nas duas. A estimativa do total é:

$$ \hat N = \frac{n_1 \, n_2}{m} $$

::: exemplo Duas listas da mesma prefeitura
Sílvia escreve 8 dependências e Nelson, 6. Quatro aparecem nas duas listas. A estimativa é $8 \times 6 / 4 = 12$. Juntando as listas, eles têm $8 + 6 - 4 = 10$ diferentes. Faltariam cerca de 2.

Se só 2 aparecessem nas duas, a estimativa seria $8 \times 6 / 2 = 24$, com 12 conhecidas e umas 12 ainda por achar. O tamanho das listas é o mesmo. O que mudou foi a coincidência, e com ela a decisão: no primeiro caso, dá para começar; no segundo, vale chamar mais gente.
:::

```svg alt="Dois conjuntos que se cruzam: só Sílvia 4, nas duas listas 4, só Nelson 2, e um quadro tracejado com cerca de 2 que ninguém escreveu" legenda="O que está no cruzamento serve de régua. Quanto maior a parte comum, menor a parte que ninguém viu. A caixa tracejada é uma estimativa, e costuma ser pequena demais."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><circle cx="138" cy="126" r="92" fill="#16283d" fill-opacity=".8" stroke="#6aaeff" stroke-width="3"/><circle cx="238" cy="126" r="86" fill="#12302a" fill-opacity=".7" stroke="#34d399" stroke-width="3" stroke-dasharray="9 5"/><text x="104" y="24" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">Sílvia: 8</text><text x="276" y="30" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">Nelson: 6</text><text x="98" y="128" font-size="30" fill="#e6edf3" text-anchor="middle" font-weight="700">4</text><text x="98" y="152" font-size="15" fill="#b9c5d2" text-anchor="middle">só ela</text><text x="190" y="128" font-size="30" fill="#facc15" text-anchor="middle" font-weight="700">4</text><text x="190" y="152" font-size="15" fill="#facc15" text-anchor="middle">nas duas</text><text x="276" y="128" font-size="30" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><text x="276" y="152" font-size="15" fill="#b9c5d2" text-anchor="middle">só ele</text><rect x="196" y="218" width="188" height="54" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="290" y="240" font-size="15" fill="#fb8b8b" text-anchor="middle">ninguém escreveu:</text><text x="290" y="261" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">cerca de 2</text><text x="14" y="240" font-size="15" fill="#e6edf3" text-anchor="start">estimativa:</text><text x="14" y="262" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">8 × 6 ÷ 4 = 12</text></svg>
```

O método tem uma fraqueza conhecida, e ela aponta para o lado perigoso. Lionel Briand e colegas compararam as estimativas com o número verdadeiro de defeitos em inspeções reais: os modelos tendem a **subestimar**, e com menos de quatro pessoas nenhum é preciso o bastante [@briand2000, p. 1 e 3]. A razão se entende bem. As dependências fáceis de lembrar aparecem nas duas listas e fazem a coincidência parecer grande. As difíceis não aparecem em nenhuma. Leia o resultado como piso: "faltam **pelo menos** umas duas".

::: experimento Meia hora com o seu time
Escolha um trabalho que começa neste mês. Peça a quatro pessoas de áreas diferentes que escrevam, em 10 minutos e em silêncio, tudo de que ele precisa e que está fora das mãos do time. Junte. Anote três números: quantas dependências cada pessoa escreveu, quantas diferentes há no total e quantas foram escritas por uma pessoa só. Se mais da metade foi escrita por uma pessoa só, a lista está longe de completa. Guarde a folha e, no fim do trabalho, conte as que ninguém escreveu. Esse último número é o que melhora a oficina seguinte.
:::

## Reunir antes, pedir antes ou fazer os dois
A situação da primeira passada trazia três caminhos. Com as contas na mão, dá para comparar dois deles e achar um quarto. Suponha que haja uma chance $p$ de o ambiente precisar do acesso, sem que ninguém tenha dito. Se precisar, o prazo sobe de 19 para 24. Reunir as três áreas daqui a 2 dias revela o problema e, com chance $q$, ainda o resolve, porque a informática aceita preparar o ambiente sem o acesso.

| Caminho | Prazo médio | Com $p = 0{,}5$ e $q = 0{,}8$ |
|---|---|---|
| Pedir hoje e esperar | $19 + 5p$ | 21,5 |
| Reunir primeiro, pedir depois | $21 + 5p(1-q)$ | 21,5 |
| Pedir hoje **e** reunir em 2 dias | $19 + 5p(1-q)$ | 19,5 |

Reunir antes de pedir compensa quando $5pq > 2$, isto é, quando $pq > 0{,}4$. No exemplo dá empate. O terceiro caminho nunca perde para os outros dois, sejam quais forem $p$ e $q$, porque não faz fila entre a conversa e o pedido. O único preço é mandar um pedido que talvez precise de correção, e quase sempre esse preço é baixo.

Olhe também o que acontece com $q = 0$: a reunião revela o problema e ninguém muda nada. O prazo é igual ao de quem não se reuniu. **Descobrir uma dependência não encurta o caminho. O que encurta é a decisão que a descoberta permite.**

# linhas
## Quando existe uma ordem, e como achá-la em uma parede
A linha 6 da folha soma os pedidos em fila. A linha 2 diz que o trabalho vem depois das três coisas. Por trás das duas está uma pergunta: dá para pôr todos os cartões em uma sequência em que ninguém venha antes daquilo de que precisa? A resposta é um teorema antigo e curto.

::: teorema Existe ordem se, e somente se, não há círculo
Um conjunto finito de itens com dependências pode ser posto em sequência, cada item depois daqueles de que precisa, exatamente quando não existe um caminho de setas que saia de um item e volte a ele.
:::

::: demonstracao
**Se há círculo, não há ordem.** Em um círculo, cada item precisa vir antes do seguinte. Seguindo as setas, o primeiro teria de vir antes dele mesmo.

**Se não há círculo, há ordem.** Primeiro, algum item não espera ninguém. Se todos esperassem alguém, poderíamos partir de um item e andar para trás, de espera em espera, sem parar. Como os itens são finitos, algum se repetiria, e o trecho entre as duas visitas seria um círculo. Retire o item que não espera ninguém e ponha-o no começo da fila. O que sobra continua sem círculo, e o argumento se repete até acabar.
:::

A segunda metade da prova é um método. Na parede, ela vira um jogo:

1. Tire o cartão que não espera ninguém e ponha-o na mesa, em primeiro lugar.
2. Apague as setas que saíam dele.
3. Repita. Se acabarem os cartões, a mesa mostra uma ordem possível.
4. Se sobrarem cartões e nenhum estiver livre, há um círculo entre eles. Escolha um e ande para trás até repetir.

O jogo resolve em minutos o que a lista de tarefas nunca acusa. E a ordem encontrada quase nunca é a única. Quando dois cartões estão livres ao mesmo tempo, eles podem correr juntos. Contar quantos ficam livres em cada rodada mostra quanto do trabalho pode ser feito em paralelo.

## Quem segura mais gente e quem deve ser pedido primeiro
O desafio da primeira passada pede que se conte quantos itens esperam por cada um, direta ou indiretamente. Esse número tem um nome: é o tamanho do conjunto de itens **alcançáveis** a partir dele. É uma boa medida do estrago, e uma medida imperfeita da urgência. Compare dois pedidos inventados:

| Pedido | Segura | Demora | Usado no dia | Último dia para pedir |
|---|---|---|---|---|
| Modelo de crachá | 6 itens | 2 dias | 20 | 18 |
| Assinatura do convênio | 1 item | 15 dias | 18 | 3 |

O crachá segura seis vezes mais gente e pode esperar duas semanas. O convênio segura um item só, e já está quase atrasado. As duas medidas respondem a perguntas diferentes:

- **Quantos segura** diz com quem vale ter uma boa relação, onde pôr uma segunda pessoa que saiba fazer e o que causa mais confusão se mudar.
- **Último dia para pedir** diz o que fazer hoje.

Na prefeitura, as duas apontavam para o acesso, e por isso o exemplo não mostrava a diferença. O cálculo completo da sequência que manda na data está em [aula:critico].

## Um dono é quem responde pela espera, e não quem faz o trabalho
A linha 5 diz que ninguém respondia pelo texto. A palavra "dono" esconde dois papéis:

- **Quem entrega**: Taís, da comunicação, que vai escrever.
- **Quem cuida da espera**: alguém do time que precisa, encarregado de saber em que pé está e de agir se a data passar.

Quando um cartão tem só o primeiro nome, cai na situação que o levantamento da Microsoft encontrou: quem precisa aguarda aviso, e quem deve aguarda cobrança. Dois nomes, um de cada lado, resolvem. Como dar uma só pessoa responsável a cada decisão é assunto de [aula:raciprojeto].

Há um sinal simples de que o dono existe de fato: ele sabe que é. James Herbsleb, da Universidade Carnegie Mellon, resume duas décadas de estudos sobre trabalho entre locais apontando que a raiz dos problemas estava em não saber quem sabe o quê, quem responde pelo quê e quem está fazendo o quê, junto com a falta de conversa informal, a que revela o que a pessoa nem sabia que não sabia [@herbsleb2016, p. 3]. Itens divididos entre locais levavam cerca de 2,5 vezes mais tempo. Mas o caminho era indireto: o que previa a demora era o número de pessoas envolvidas, e o trabalho entre locais envolvia mais gente [@herbsleb2016, p. 3-4]. Uma explicação que os autores consideram é a do item que chega à pessoa errada e precisa ser passado adiante. Quem escreve "de tal pessoa" no cartão, depois de confirmar, corta esse percurso.

## Toda espera tem uma regra para o silêncio, escrita ou não
O que acontece se a resposta não vier? Quase nenhum plano diz. O direito brasileiro diz, e a sua resposta ajuda a pensar em qualquer organização.

A Lei nº 9.784, de 1999, trata do processo administrativo federal. Quando um órgão consultivo precisa ser ouvido, o parecer deve sair em até quinze dias, salvo norma especial ou necessidade comprovada de mais prazo. E se não sair? O artigo 42 separa dois casos [@lei9784]:

| O parecer é obrigatório e... | Se o prazo passa | Quem responde |
|---|---|---|
| vinculante: a decisão tem de segui-lo | O processo **para** até ele chegar | Quem causou o atraso |
| não vinculante: a decisão pode divergir | O processo **pode seguir** sem ele | Quem se omitiu |

O artigo 43 cuida do laudo técnico: se o órgão encarregado não cumpre o prazo, pede-se a outro com qualificação equivalente. Em três frases, a lei descreve as três respostas possíveis ao silêncio: **parar, seguir ou trocar de fonte**. E em nenhuma delas o silêncio fica sem consequência para quem silenciou.

Há uma quarta resposta, mais ousada: o silêncio vale como sim. A Lei da Liberdade Econômica, de 2019, adotou a aprovação tácita para certos pedidos de atividade econômica. Thiago Marrara, da USP, examina os seus requisitos e as suas vedações, e lembra o outro lado: há licenças concedidas de forma incorreta ou só simbólica, para locais com risco de incêndio ou áreas sujeitas a desastre [@marrara2021, p. 229]. Se o silêncio aprova, o erro de quem não olhou recai sobre quem mora ao lado.

::: definicao A regra do silêncio, no cartão
Escreva, junto com cada pedido, o que acontece se a data passar: **paramos**, **seguimos com a suposição tal**, **pedimos a outra pessoa** ou **consideramos aprovado**. A última só serve quando errar custa pouco e pode ser desfeito, e quando quem silencia foi avisado de que o silêncio valeria como sim.
:::

Para o acesso ao cadastro, que é dado de saúde, a regra só pode ser parar. Para o texto do aviso, pode ser "seguimos com a versão de rascunho". Esta é uma comparação de ideias, e não orientação jurídica: para um processo real, consulte a assessoria jurídica do órgão. A mesma técnica, aplicada a decisões por escrito, está em [aula:assincrono].

O direito dos contratos conhece até o círculo. O artigo 476 do Código Civil diz que, em um contrato em que os dois lados têm deveres, nenhum pode exigir a parte do outro antes de cumprir a sua [@cc2002]. É justo, e cria um impasse perfeito quando os dois ficam parados, cada um apontando o que falta do outro lado. Contratos cuidadosos evitam isso escrevendo quem começa. O seu plano pode fazer o mesmo.

## O plano B se combina com quem vai executá-lo
A última coluna do cartão diz "se não vier, pedimos a outra pessoa". Falta perguntar se a outra pessoa sabe disso.

O ambiente de teste da prefeitura depende de Nelson. A fila dele anda devagar, e Bira, que quer salvar o prazo, tem uma ideia: "se até quinta não sair, a Celina, da equipe de mapas, monta para a gente". Ele escreve isso no plano e segue a vida. Na quinta, telefona a Celina. Ela está fechando outra entrega. Nelson, por sua vez, descobre pelo plano que será substituído.

Duas pessoas competentes ficam irritadas pelo mesmo motivo: **souberam depois**. Bira não quis ofender ninguém. Ele achou que avisar antes seria pressão sobre Nelson e incômodo para Celina, por algo que talvez nem acontecesse.

| Saída | A favor | Contra |
|---|---|---|
| Esperar Nelson | Nenhuma conversa difícil | O prazo passa a depender de uma fila que ninguém controla |
| Trocar para Celina já | A data fica mais segura | Nelson perde a chance de responder, e o trabalho sai de quem conhece o sistema |
| Manter Nelson, combinar Celina antes e marcar o dia da troca | As duas respostas possíveis já têm caminho | Celina reserva horas que talvez não use |

Sílvia escolheu a terceira e fez duas ligações, na ordem que a autora usa na prática: primeiro quem está com o pedido, depois quem pode assumir.

*A Nelson:* "Sei que a sua fila está cheia. Você consegue até quinta, ou prefere que a Celina monte e você confira? As duas respostas me servem. Só não quero descobrir na quinta."

*A Celina:* "Talvez eu precise de seis horas suas na sexta. Confirmo até quinta ao meio-dia. O que você teria de largar? Se for algo que não pode esperar, procuro outra saída agora."

Uma frase abre uma porta para quem está sobrecarregado. A outra pergunta o preço antes de cobrá-lo. O cartão ganhou quatro campos: **quem destrava, até quando, o que fazemos enquanto isso, quem assume e já disse sim**. Enquanto espera, a equipe testa as telas com fichas inventadas, em uma máquina emprestada.

Vale desconfiar da própria generosidade. Christopher Barnes e colegas estudaram, em equipes, o que acontece quando alguém cobre a parte de um colega. Ajuda quem recebe, no começo. Mas quem cobre passa a descuidar do próprio trabalho, sobretudo quando a carga estava bem dividida. E quem recebeu muita cobertura fez menos na tarefa seguinte [@barnes2008]. O artigo se chama "Ajuda que faz mal", em tradução nossa. Lemos o resumo, e não sabemos se o efeito é igual entre setores de uma prefeitura. Já é motivo para dar ao plano B um fim: seis horas, uma vez, e o sistema volta para Nelson.

**O preço da escolha.** Nelson entregou na quinta de manhã. Celina tinha recusado outro pedido para guardar aquelas seis horas. Sílvia ligou para agradecer e contou à chefia de Celina o que a reserva tinha protegido. Um seguro não usado parece desperdício a quem só olha o fim da história.

::: exercicio Duas ligações
Uma entrega sua depende de um laudo de outra área, e existe uma segunda pessoa que poderia fazê-lo. Escreva o que diria a cada uma, em até três frases, e os quatro campos do cartão. Depois diga em que caso você **não** teria um substituto.
:::
::: solucao
Os textos de Sílvia servem de medida. Cartão: "Laudo elétrico. Destrava: Otto, até dia 8. Enquanto isso: montamos o que não usa energia. Assume: Rosa, que já aceitou, se ele não puder até o dia 8 às 12h." Não há substituto quando o ato pertence a uma pessoa ou a um órgão por lei, por contrato ou por segurança, como um parecer obrigatório ou o acesso a dado de saúde. Ali, a saída é subir o pedido ou mudar a data.

**Correção, de 0 a 5.** Fala primeiro com quem está com o pedido, e oferece uma saída digna (1). Pergunta ao substituto o que ele deixaria de fazer (1). O dia da troca é o mesmo nas duas conversas (1). Há trabalho útil durante a espera (1). Reconhece quando a troca não é permitida (1).
:::

**Um degrau acima.** Quem é principal procura o substituto que aparece em cinco planos ao mesmo tempo, sem saber: cinco seguros feitos com a mesma pessoa valem por um. Uma diretora paga pela reserva à vista, com horas no orçamento. Quando a reserva é um favor, quem é gentil financia o risco dos outros.

## Sete coisas que se podem fazer com uma dependência
Descobrir abre a escolha. Administrar é uma das opções, e nem sempre a melhor. A ordem da lista vai da que some com o problema à que convive com ele. A organização é da aula; várias linhas têm raiz na tabela de Malone e Crowston [@malone1994, p. 91].

| O que fazer | Como fica na prefeitura | O que custa |
|---|---|---|
| **Eliminar** | Abrir sem consultar o cadastro, com a pessoa digitando os dados | Uma versão mais pobre; talvez mais erro de digitação |
| **Pedir antes** | Mandar os três pedidos hoje | Um pedido que talvez precise de correção |
| **Dividir** | Pedir primeiro o acesso de leitura, que sai mais rápido | Dois pedidos em vez de um |
| **Supor** | Trabalhar com fichas inventadas | Um dia de troca e o risco de a ficha ser limpa demais |
| **Padronizar** | Um formulário de acesso com tudo o que a saúde pergunta | Alguém precisa mantê-lo |
| **Combinar prazo e silêncio** | "Até quinta; se não vier, seguimos com o rascunho" | A conversa difícil acontece agora |
| **Acompanhar** | Perguntar às terças | Tempo dos dois lados, toda semana |

Três delas merecem comentário. **Supor** é a mais usada sem ser dita. Toda equipe que "adianta o que dá" está supondo alguma coisa sobre o que ainda não chegou. O cartão melhora quando a suposição é escrita, com o dia em que será conferida. **Padronizar** compensa quando o mesmo pedido se repete: o primeiro formulário custa uma tarde, e os vinte seguintes economizam uma volta cada. **Acompanhar** é a que aparece em mais reuniões e a única que não muda nada por si. Se uma dependência é acompanhada há um mês, pergunte qual das outras seis foi tentada.

## Doze perguntas que fazem falar o que está escondido
"Alguém vê alguma dependência?" recebe silêncio. Perguntas concretas recebem cartões. Estas seguem as famílias da tese de Strode; a redação é da aula, e nenhuma foi testada como instrumento de pesquisa.

| Nº | Família | Pergunta |
|---|---|---|
| 1 | Conhecimento | Que palavra deste plano duas pessoas explicariam de formas diferentes? |
| 2 | Conhecimento | Quem precisa dizer "está bom" no fim, e essa pessoa já disse o que é bom? |
| 3 | Conhecimento | O que só uma pessoa sabe fazer aqui, e quando ela tira férias? |
| 4 | Conhecimento | Alguém já tentou isto antes? Onde ficou o registro? |
| 5 | Tarefa | O que precisa estar pronto na véspera do primeiro dia? E na véspera do último? |
| 6 | Tarefa | Que aprovação existe entre "terminamos" e "as pessoas podem usar"? |
| 7 | Tarefa | Que passo do órgão tem calendário próprio, como reunião mensal ou fechamento de folha? |
| 8 | Tarefa | Quem recebe o que fazemos, e o que essa pessoa terá de fazer depois? |
| 9 | Recurso | O que usamos que também é usado por outro time? |
| 10 | Recurso | Que acesso, senha, crachá ou chave ainda não está na mão de quem vai precisar? |
| 11 | Recurso | Que contrato ou licença vence no meio do caminho? |
| 12 | Recurso | Se a rede cair no dia da abertura, quem atende o telefone? |

A pergunta 5 rende mais que as outras. Pensar na véspera obriga a imaginar uma cena, com lugar, hora e gente. A pergunta 8 vira a seta: ela acha quem depende **de nós** e ainda não sabe. A área que será surpreendida pelo nosso trabalho é uma dependência escondida do ponto de vista dela.

## A parede envelhece depressa
Uma oficina bem feita produz uma lista boa **hoje**. Marcelo Cataldo e James Herbsleb mediram, em dois projetos grandes, quem precisava coordenar com quem a cada mês, a partir das partes do sistema que cada pessoa alterava. No primeiro projeto, cada profissional tinha em média 27,2 necessidades de coordenação por mês, e 2,9 eram novas. No segundo, 25,8, com 5,3 novas [@cataldo2013, p. 353]. É perto de uma em dez em um caso e de uma em cinco no outro, todo mês.

E entre as novas que cruzavam a fronteira do time, mais da metade era com alguém com quem a pessoa não tinha tido nenhuma ligação no mês anterior: 52,6% e 56,7% [@cataldo2013, p. 354]. A lista da primeira semana não teria esses nomes. São dois projetos de software, com medida indireta, e a sua organização terá outros números. A forma do resultado é o que importa: a dependência nova costuma vir de onde ninguém estava olhando.

Daí sai um ritmo, proposto por esta aula. Uma oficina no começo, com todos. Dez minutos por semana com três perguntas: o que passamos a precisar e não está na parede? O que está na parede e já não precisamos? Que data mudou? A segunda pergunta é a mais esquecida, e é ela que impede a parede de virar decoração.

## Tarefa menor, mais setas
Um conselho comum manda cortar o trabalho em pedaços pequenos. O estudo da UFRJ mostra um efeito colateral. Nos três ciclos examinados havia 239 tarefas e 257 dependências: 96 para 100 tarefas no primeiro, 77 para 69 no segundo e 84 para 70 no terceiro [@simoes2019, p. 50-51]. A autora observa que, quanto menores as tarefas, maior a tendência de haver ligações entre elas [@simoes2019, p. 53].

O máximo possível cresce depressa. Com $n$ itens sem círculo cabem até $n(n-1)/2$ setas: 10 para 5 itens, 45 para 10, 190 para 20. Nenhum plano real chega lá, e a curva explica a sensação de que o trabalho picado "não anda". Cortar ajuda quando os pedaços ficam independentes. Quando cada pedaço precisa do anterior, o corte criou uma fila e deu a ela aparência de progresso. O teste antes de dividir é: "este pedaço poderia ser entregue se o vizinho nunca ficasse pronto?".

# quebre
## Quebrar o círculo é escolher em que confiar sem ter
Compras espera o jurídico, que espera a informática, que espera compras. O teorema da seção anterior diz que não existe ordem. Quem projeta produtos complexos, como carros e aviões, convive com círculos assim e deu um nome ao que Sílvia fez. Em uma técnica que desenha as dependências em uma matriz, chama-se **rasgo** a seta que se decide ignorar por enquanto. Os rasgos escolhidos são exatamente as suposições que precisam ser feitas para começar [@dsmweb].

Essa leitura muda a pergunta da reunião. Em vez de "de quem é a culpa?", pergunte "**qual destas três respostas dá para supor com menos prejuízo?**". A página de referência da técnica admite que não há método ótimo para escolher e sugere dois critérios: rasgar o mínimo possível e prender o rasgo ao menor grupo de tarefas [@dsmweb]. Em um círculo simples, um rasgo resolve. Falta saber qual.

| Quem dá o passo sem esperar | O que supõe | Se estiver errado |
|---|---|---|
| Informática descreve | A função de que precisa, sem saber a marca | Ajusta uma página; custa horas |
| Jurídico opina | Que a descrição virá dentro de certo padrão | Refaz o parecer; pode dar opinião que não se sustenta |
| Compras compra | Que o parecer será favorável | Anula a compra; pode ser irregular |

A informática foi a escolha certa porque a sua suposição é a mais barata de corrigir. A ordem alfabética, a boa vontade e o cargo de quem está na sala não entram na conta. Três cuidados fazem o rasgo funcionar: escrever a suposição, marcar o dia em que ela será conferida e dizer quem paga pela correção.

```svg alt="Triângulo entre informática, jurídico e compras; a seta de compras para informática está cortada e virou uma suposição escrita com data" legenda="As setas cheias mostram a ordem nova: quem entrega para quem. A seta tracejada é a que foi cortada. Ela não sumiu: virou uma suposição com data para ser conferida."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="134" y="16" width="132" height="42" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="200" y="42" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">informática</text><rect x="256" y="150" width="132" height="42" rx="8" fill="#33202c" stroke="#f472b6" stroke-width="2"/><text x="322" y="176" font-size="16" fill="#f472b6" text-anchor="middle" font-weight="700">jurídico</text><rect x="12" y="150" width="132" height="42" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="78" y="176" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">compras</text><path d="M236 62L310 142" stroke="#e6edf3" stroke-width="3" fill="none"/><path d="M312.7 144.9L298.7 140.1L309.0 130.6z" fill="#e6edf3"/><text x="284" y="96" font-size="15" fill="#e6edf3" text-anchor="start">descrição</text><path d="M252 171L154 171" stroke="#e6edf3" stroke-width="3" fill="none"/><path d="M150.0 171.0L163.0 164.0L163.0 178.0z" fill="#e6edf3"/><text x="203" y="160" font-size="15" fill="#e6edf3" text-anchor="middle">parecer</text><path d="M90 146L162 66" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 6" fill="none"/><path d="M164.7 63.0L161.2 77.4L150.8 68.0z" fill="#fb8b8b"/><path d="M104 88L146 124M146 88L104 124" stroke="#facc15" stroke-width="4" stroke-linecap="round"/><rect x="40" y="216" width="320" height="70" rx="8" fill="#2b2610" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="236" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">suposição:</text><text x="200" y="256" font-size="15" fill="#e6edf3" text-anchor="middle">“ainda não sei a marca”</text><text x="200" y="276" font-size="15" fill="#b9c5d2" text-anchor="middle">conferir no dia da compra</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M236 62L310 142L252 171L154 171"/></circle></svg>
```

Nem todo círculo é defeito. Arquitetura e orçamento dependem um do outro em qualquer casa: o desenho precisa do dinheiro, e o dinheiro precisa do desenho. Ali o caminho são voltas curtas, em que cada uma melhora a outra. A diferença entre conversa e impasse está no movimento. Se cada volta traz informação nova, é conversa. Se as três frases são iguais às da semana passada, é impasse.

## "Em andamento" escondeu o círculo por semanas
O relatório dizia "três setores em andamento, nenhum atraso". Ele não mentia segundo a própria regra: ninguém tinha prometido data, então ninguém estava atrasado. O defeito está no vocabulário. Um quadro com "a fazer, em andamento, pronto" não tem lugar para "esperando", e tudo o que espera é pintado de trabalho.

Acrescente um estado, com três informações obrigatórias: **esperando o quê, de quem, desde quando**. A terceira faz o trabalho mais duro. "Aguardando o jurídico" pode ser dito por meses sem constrangimento. "Aguardando o jurídico há 34 dias" pede uma conversa. Como montar o quadro é assunto de [aula:kanban].

## Um site nacional em que o dono tinha quatro respostas
Em outubro de 2013, o governo dos Estados Unidos abriu o HealthCare.gov, site em que as pessoas comprariam seguro de saúde. No dia da estreia e por algum tempo depois, quem entrava encontrava o site fora do ar ou com defeito. A inspetoria do próprio departamento de saúde examinou cerca de 2,5 milhões de documentos e ouviu direção, equipe e empresas contratadas [@oig2016, p. 3]. O relatório de 2016 pode ser lido como uma coleção de cartões que ninguém escreveu.

- **Sem dono.** Quando os entrevistadores perguntaram quem liderava o projeto, várias pessoas citaram cargos que estavam vagos. Quando perguntaram que divisão liderava, apareceram quatro divisões diferentes [@oig2016, p. 10].
- **Conhecimento que não chegava.** As empresas começaram a construir enquanto a agência ainda tomava decisões sobre as regras. No fim de 2011, um funcionário escreveu que o time não tinha conseguido mostrar como era importante fechar as regras a tempo, para que o resto pudesse ser feito [@oig2016, p. 15]. É um cartão perfeito: preciso das regras, de quem decide, antes de construir. Ele chegou por mensagem e não mudou a data de ninguém.
- **Aviso pelo caminho errado.** A principal contratada avisou em relatórios semanais, a partir de fevereiro de 2012, que a demora nos requisitos afetava o prazo. Depois, os seus gestores disseram que deveriam ter procurado a direção. Não o fizeram para respeitar a linha hierárquica [@oig2016, p. 19].
- **O teste que dependia de tudo.** O ensaio completo, com as partes juntas, nunca foi concluído antes da estreia, porque as peças chegaram tarde demais. Faltaram também ambientes de teste [@oig2016, p. 27].

A recuperação mexeu nas mesmas setas. O relatório registra que funções que dependiam umas das outras não tinham nenhuma ligação formal antes da estreia, e que integrá-las, com liderança clara, foi central para o conserto [@oig2016, p. 45]. O site melhorou muito em dois meses.

::: limite O que este caso permite concluir
É um estudo de caso feito depois do desfecho, por um órgão de controle, com pessoas escolhidas e documentos buscados por palavras. A própria inspetoria registra esses limites [@oig2016, p. 3]. Havia outras causas ao mesmo tempo: disputa judicial sobre a lei, mudança de escopo, defeitos no código, data fixa. O caso mostra **como** dependências sem dono aparecem em um projeto grande. Não mostra quanto do fracasso veio delas.
:::

## Um restaurante universitário que perdeu a data de fevereiro
O segundo caso é menor e mais próximo. Entre agosto de 2021 e janeiro de 2022, Jardison Araújo acompanhou de perto, para o mestrado na Universidade de Brasília, uma contratação da Universidade Federal do Acre: a mão de obra do restaurante universitário. As aulas começariam em fevereiro. Ele mediu os dias corridos de cada etapa [@araujo2022, p. 79].

Três etapas consumiram quase tudo: 49 dias para montar os estudos iniciais, 28 para coletar preços e 55 na minuta do contrato. As outras tomaram poucos dias. Em janeiro a universidade desistiu daquela tentativa, porque não dava mais tempo de cumprir as fases que faltavam, e renovou o contrato anterior [@araujo2022, p. 84].

Por que 55 dias em uma minuta, que consiste em reunir o que já estava escrito? Segundo quem fazia o trabalho, porque os documentos recebidos quase sempre tinham erro, e o processo voltava à equipe de planejamento para correção. Raras vezes chegava sem defeito [@araujo2022, p. 84]. E quem escrevia os estudos nunca tinha feito aquilo: uma pessoa vinha da docência, outra da nutrição.

Olhe com as três exigências de Malone e Crowston. O pré-requisito estava cumprido: o documento foi entregue. A transferência também: ele chegou. Falhou a **usabilidade**. Um cronograma que só pergunta "entregou?" marcaria verde, e a espera de 55 dias apareceria como lentidão do setor de contratos. O gargalo visível ficava em um setor, e a causa, no anterior.

A dependência escondida era de conhecimento, a família que Strode achou mais numerosa: a equipe precisava de alguém que já tivesse escrito aqueles documentos, antes de começar a escrevê-los. Ninguém a escreveu em um cartão. É um caso só, e a intervenção que a pesquisa desenhou com as equipes não chegou a ser avaliada, por falta de tempo.

## Pronta para ir para casa, à espera de um laudo
A medicina mede esse tipo de espera há mais tempo que a gestão de projetos. Um estudo em dois hospitais de ensino de Belo Horizonte examinou 395 internações e comparou o dia em que a pessoa já tinha condições de sair com o dia em que saiu. Em cerca de 6 de cada 10, a saída atrasou, com média de 4,5 dias em um hospital e 4,1 no outro [@silva2014].

O motivo mais comum tem a forma exata de uma dependência: esperar um exame ou esperar o laudo de um exame já feito. A discussão do caso, a decisão da equipe e a consulta de outra especialidade vinham em seguida. A conclusão dos autores é que os atrasos vinham sobretudo do processo, e que as equipes e a gestão poderiam melhorá-los.

Duas ideias servem fora do hospital. A primeira é o jeito de medir: registrar o dia em que o trabalho **poderia** ter andado e o dia em que andou. A diferença é a espera, separada do esforço, e nenhum relatório de "horas trabalhadas" a mostra. A segunda é que esperar o exame e esperar o laudo são duas filas, com donos diferentes. Quem anota "aguardando exame" para as duas não sabe com quem falar. E atrás de cada dia desses há uma pessoa longe de casa e outra sem leito: a espera costuma ser contada por quem organiza o serviço, e paga por quem está dentro dele.

## Quando a espera tem culpado, a parede mente
Rodovias federais precisam de licença prévia. Elivaldo de Santana, também na Universidade de Brasília, reconstruiu as datas de oito processos concluídos entre 2009 e 2018. Da abertura do processo à licença, a média foi de 1.227 dias, com variação enorme [@santana2022, p. 52].

Quem atrasa? A resposta fácil aponta o órgão ambiental, e a dissertação mostra que ele passou dos prazos em várias etapas: 116 dias, em média, para um documento que deveria sair em 60 [@santana2022, p. 52]. Mas a etapa mais longa da medição é de quem quer construir, que levou em média 536 dias para preparar o estudo de impacto, dentro do limite de dois anos [@santana2022, p. 80]. E há terceiros. O instituto do patrimônio histórico respondeu em 91 dias, em média, quando a norma dava 15. Parece um culpado, até se ler o motivo de um dos casos: a ficha enviada não trazia o mínimo necessário para a análise [@santana2022, p. 58-59].

Cada área tem razão ao apontar a seguinte, e a volta fecha. A lição para a parede é prática. Se um cartão serve para mostrar quem está devendo, as pessoas param de escrever cartões, ou escrevem cartões que as protegem. O levantamento da Microsoft lembra que os comportamentos que atrapalham raramente são má vontade: costumam ser falta de capacidade para atender [@begel2009]. Quem demora a responder quase sempre tem outras seis pessoas esperando. O cartão honesto registra a fila dos dois lados.

## Quem é esperado ganha poder
Existe uma razão menos inocente para uma dependência ficar escondida: ela serve a alguém. Nos anos 1960, o sociólogo francês Michel Crozier sugeriu que ganha poder quem controla uma incerteza que afeta os outros. Um grupo da Universidade de Alberta transformou a ideia em teoria e a testou em pequenas cervejarias e fábricas de embalagem. O poder de um setor, para eles, vem da combinação de três coisas: lidar bem com a incerteza, ser difícil de substituir e estar no centro do que os outros precisam [@hickson1989].

Leia a parede com essa lente. O cartão que segura mais gente aponta também para quem tem mais poder de fato, esteja ou não no alto do organograma. A única pessoa que sabe liberar o acesso ao cadastro não pediu esse poder. Ainda assim, um formulário padrão, uma segunda pessoa treinada ou um acesso automático reduzem a sua importância, e ela percebe. Uma resistência que parece técnica pode ser isso.

Duas atitudes ajudam. A primeira é dizer em voz alta o que a pessoa ganha: menos interrupção, férias sem telefone, tempo para o trabalho que só ela sabe fazer. A segunda é não fingir que nada muda. Há também o abuso no sentido contrário, em que se desenha a parede para provar que alguém é dispensável. Se esse for o uso, as pessoas têm bons motivos para se calar, e o plano volta a ter 12 dias.

## A evidência liga dependência a atraso, e para antes da causa
O estudo mais completo que encontramos é o de Elvan Kula e colegas, no banco ING. Primeiro perguntaram: na segunda rodada, 337 pessoas de 241 times avaliaram 25 fatores. As dependências entre tarefas ficaram em segundo lugar no impacto percebido, atrás do refinamento dos requisitos [@kula2022, p. 3581]. Depois mediram: em dados de 185 times, um modelo com 13 medidas explicou 67% da variação do desvio de prazo. O número de dependências de saída de cada entrega esteve entre as seis mais importantes, e mais dependências acompanhavam mais atraso [@kula2022, p. 3584].

Percepção e registro apontam para o mesmo lado, o que é raro e valioso. Quatro cuidados:

1. **Sem causa provada.** Os próprios autores escrevem que não podem afirmar ligações causais [@kula2022, p. 3585]. Entregas grandes têm mais dependências e mais atraso, e o tamanho pode estar por trás de parte da relação, embora o modelo o inclua.
2. **Só as registradas.** A medida conta dependências escritas. As escondidas, que são o assunto desta aula, ficam fora por construção.
3. **Uma empresa.** Um banco grande, com times ágeis em tribos.
4. **Ajuste aos dados.** Os 67% descrevem o que já aconteceu. Prever entregas futuras costuma ser mais difícil.

Um detalhe da mesma pesquisa sustenta a prática de Sílvia. Quem respondeu disse que um bom refinamento deveria revelar as dependências antes de começar [@kula2022, p. 3582]. É opinião de quem faz, e combina com a dissertação da UFRJ e com o caso do Acre.

## Separar os times acaba com as dependências?
::: debate Eliminar ou coordenar
**De um lado**, a tradição da modularidade: corte o sistema e a organização em partes que quase não se tocam, e a coordenação some. Se um time pode entregar sozinho, não há cartão a escrever.

**Do outro**, Cataldo e Herbsleb respondem com dados. Dividir em módulos parte de uma visão parada do trabalho, e as dependências mudam. Nos dois projetos deles, o encaixe entre a divisão dos times e as necessidades reais **caiu** com o tempo [@cataldo2013, p. 355]. Quando esse encaixe existia, as tarefas andavam mais rápido, mas o efeito de cada medida, isolado, era pequeno; a experiência das pessoas pesava mais [@cataldo2013, p. 352].

**Quem tem razão?** Os dois, em prazos diferentes. Para as dependências que se repetem todo mês, vale mexer na divisão. Para as que surgem uma vez, mexer na divisão custa mais que uma conversa. A separação é cara de fazer e cara de desfazer, e [aula:conway] trata dela.
:::

## Quando a oficina de cartões não vale a pena
- **Trabalho de uma pessoa, em poucos dias, com tudo na mão.** Uma lista mental dá conta.
- **Exploração.** Se ninguém sabe ainda o que será feito, as dependências escritas serão de um projeto imaginário. Faça primeiro uma versão pequena e veja o que ela pede.
- **Dependência que se repete toda semana.** Escrever o mesmo cartão quarenta vezes é sintoma. Conserte a relação ou o formulário.
- **Sem ninguém com poder de decidir.** Uma parede cheia de cartões sem quem possa mudar uma prioridade ensina as pessoas que falar não adianta. Consiga antes a presença de quem decide, nem que seja por meia hora.

# agora
## Exercícios, do caderno à banca
::: exercicio 1. O último dia para pedir
Uma biblioteca abre uma sala nova no dia 30. Ela precisa: do alvará no dia 28, que demora 20 dias; das estantes no dia 25, que demoram 12; do cartaz no dia 29, que demora 4; e da lista de livros no dia 20, que demora 6. Hoje é dia 10, e nada foi pedido. Ponha os pedidos em ordem e diga quais já estão atrasados.
:::
::: solucao
O último dia para pedir é o dia em que a coisa será usada menos a demora.

| Pedido | Conta | Último dia |
|---|---|---|
| Alvará | $28 - 20$ | 8 |
| Estantes | $25 - 12$ | 13 |
| Lista de livros | $20 - 6$ | 14 |
| Cartaz | $29 - 4$ | 25 |

O alvará devia ter saído no dia 8. Pedindo hoje, chega no dia 30, com $10 + 20 - 28 = 2$ dias de atraso sobre o dia em que faria falta. As estantes têm 3 dias de folga. A lista de livros é a primeira a ser usada e a terceira a ser pedida: a ordem de uso engana. O próximo passo não é correr com o cartaz. É perguntar hoje, na repartição do alvará, se há análise parcial ou se a sala pode abrir em parte.
:::

::: exercicio 2. Quantas faltam?
Duas pessoas listam, em separado, as dependências de um evento. Ana escreve 10 e Davi, 9. Cinco aparecem nas duas. (a) Quantas diferentes há? (b) Qual a estimativa do total? (c) Davi conta depois que tinha lido a lista de Ana antes de escrever a sua. O que acontece com a estimativa?
:::
::: solucao
(a) $10 + 9 - 5 = 14$. (b) $10 \times 9 / 5 = 18$; faltariam cerca de 4. (c) A conta supõe que as duas redes foram lançadas sem combinação. Se Davi leu a lista de Ana, ele repetiu itens por cópia, e $m$ ficou maior do que ficaria. Com $m$ maior, a estimativa cai. O número verdadeiro provavelmente passa de 18, e a leitura correta é "faltam mais de 4, e não sabemos quantas". Refaça com uma terceira pessoa que não viu nenhuma lista.
:::

::: exercicio 3. Ache a ordem ou ache o círculo
Um curso noturno precisa de: divulgação, que espera o horário; horário, que espera a sala; sala, que espera o número de inscritos; inscritos, que esperam a divulgação; e certificado, que espera o horário. Aplique o jogo dos cartões. Existe ordem? Se não, proponha o rasgo e defenda a escolha.
:::
::: solucao
Nenhum cartão está livre, então há um círculo. Andando para trás: divulgação espera horário, que espera sala, que espera inscritos, que esperam divulgação. O certificado não faz parte dele; está pendurado no horário.

Candidatos ao rasgo: supor o número de inscritos e reservar uma sala para 30; supor o horário e divulgar "à noite, horário a confirmar"; divulgar sem horário e colher interesse. O primeiro costuma ser o mais barato. Se vierem 45, troca-se de sala ou abre-se segunda turma, e só o curso percebe. No segundo, um horário errado faz pessoas desistirem depois de terem se organizado. A resposta vale pela justificativa: o que se supõe, quando se confere e quem paga pela correção.

A ordem depois do rasgo: sala, horário, divulgação e certificado, inscritos. O número real de inscritos confere a suposição.
:::

::: exercicio 4. Quatro esperas
Um lançamento depende de quatro respostas simultâneas, sem influência entre si. As chances de cada uma chegar no prazo são 90%, 90%, 80% e 60%. (a) Qual a chance de todas chegarem? (b) Você pode levar uma delas a 95%. Qual escolher? (c) Uma das de 90% pode ser eliminada, com uma versão mais simples. Compare. (d) Mostre que a resposta de (b) vale em geral.
:::
::: solucao
(a) $0{,}9 \times 0{,}9 \times 0{,}8 \times 0{,}6 = 0{,}3888$, cerca de 39%.

(b) Levar a de 60% a 95% dá $0{,}9 \times 0{,}9 \times 0{,}8 \times 0{,}95 = 0{,}6156$. Levar a de 80% dá $0{,}4617$. Levar uma das de 90% dá $0{,}4104$. Escolha a de 60%.

(c) Eliminar uma de 90% equivale a levá-la a 100%: $0{,}9 \times 0{,}8 \times 0{,}6 = 0{,}432$. É menos do que melhorar a pior. Eliminar a de 60% seria a melhor opção de todas: $0{,}648$.

(d) Seja $P$ o produto de todas as chances. Trocar $p_i$ por $c$, com $c$ maior que todas, dá $P \cdot c / p_i$. Como $P$ e $c$ não dependem de $i$, o maior resultado vem do menor $p_i$. A conta supõe que melhorar qualquer uma custa o mesmo. Se levar a de 60% a 95% custar um mês, e a de 80%, um telefonema, a comparação tem de incluir o preço.
:::

## Uma questão de qualificação, com mais de uma resposta defensável
::: exercicio 5. O portal de matrículas
Uma secretaria de educação fictícia vai abrir um portal de matrículas em 60 dias. A data foi anunciada. A oficina produziu 14 cartões. Você recebe estes fatos, todos inventados:

- A lista de vagas depende de 40 escolas. Até hoje, 25 responderam. No ano passado, as últimas 5 levaram 35 dias.
- A área jurídica pede para ver o texto final antes de aprovar. A comunicação só escreve o texto final depois da aprovação do jurídico.
- O sistema de identificação das famílias é de outro órgão. O contato diz: "costuma levar duas semanas". O registro dos últimos seis pedidos mostra 12, 15, 21, 30, 44 e 58 dias.
- Uma coordenadora avisa, em particular, que o relatório para o secretário diz "tudo no prazo" porque ninguém quis ser o primeiro a dizer o contrário.
- Três pessoas listaram dependências em separado: 9, 7 e 6 itens; só 2 aparecem nas três listas.

Escreva uma página para o secretário com: o que está em risco, o que decidir nesta semana, o que supor e o que não se sabe. Diga também o que você faria com o aviso da coordenadora.
:::
::: solucao
**O que os fatos sustentam.** A identificação é a dependência mais perigosa. O contato fala em 14 dias, e só um dos seis pedidos ficou abaixo disso. A metade fica até 25,5 dias, no meio entre 21 e 30, e um dos seis quase usou os 60. Quem cita "duas semanas" está repetindo o melhor caso. As escolas vêm em seguida: se as últimas repetirem os 35 dias, a lista fecha com 25 de folga, desde que a cobrança comece hoje. O texto é um círculo, e não um atraso. As três listas coincidem pouco, e há muito por descobrir.

**Decisões defensáveis.**
1. *Pedir a identificação hoje e preparar um caminho sem ela.* As famílias enviam o documento, e a conferência é feita depois. Custa trabalho manual e protege a data. É a opção mais robusta.
2. *Abrir em ondas.* No dia 60, abrem as escolas que já responderam. É honesto e cria desigualdade entre bairros: diga quais ficam para depois e por quê.
3. *Mudar a data agora.* Defensável se a conferência manual for inviável pelo volume. Mudar com 60 dias de antecedência custa muito menos que com 5.

**O rasgo.** A comunicação escreve um texto completo, marcado como rascunho. O jurídico opina sobre ele. A suposição é que as mudanças serão de palavras, e não de regras; confere-se em uma semana.

**O aviso.** Não cite a coordenadora nem diga que "alguém comentou". Leve os fatos que se sustentam sem ela, como os seis prazos e as 15 escolas, e proponha que o relatório passe a ter o estado "esperando, de quem, desde quando". Trate o silêncio como dado sobre o ambiente, e não como falta das pessoas. O assunto segue em [aula:segpsico].

**Critérios de correção.** (i) Usa os seis números em vez da frase do contato: 20%. (ii) Reconhece o círculo e propõe um rasgo com suposição, data e responsável: 20%. (iii) Apresenta ao menos duas opções com o que cada uma custa e a quem: 25%. (iv) Diz o que não sabe, inclusive que as listas indicam dependências por achar: 15%. (v) Protege a fonte do aviso e trata a causa: 20%. **Perde pontos** quem escolhe uma data sem dizer a condição, quem culpa as escolas e quem promete acompanhar tudo semanalmente sem mudar nenhuma decisão.
:::

## O registro que cabe em uma folha
Este é o modelo preenchido para o caso da vacina, no primeiro dia. Copie as colunas e troque o resto.

| Preciso de | De quem / quem cuida | Vai servir se | Último dia para pedir | Se não vier |
|---|---|---|---|---|
| Acesso ao cadastro | Área de saúde / Sílvia | Eu gravar e apagar um agendamento de teste | hoje | Paramos: é dado de saúde |
| Ambiente de teste | Nelson / Sílvia | Três pessoas entrarem ao mesmo tempo | hoje | Começamos com uma máquina emprestada |
| Texto do aviso | Taís / Sílvia | Uma pessoa do posto ler e entender | dia 10 | Usamos o rascunho |
| Data de publicação | Informática / Sílvia | Estiver no calendário deles | dia 6 | Abrimos na semana seguinte |

A linha do texto mostra por que o último dia importa. Na folha da primeira passada, os três itens travavam o começo. Conversando, a equipe percebeu que o aviso só será lido no fim do trabalho, e ele deixou de travar. Pedir tudo no primeiro dia continua sendo uma boa regra de partida, porque custa pouco e revela perguntas cedo. A coluna do último dia diz o que fazer quando não der para pedir tudo.

A folha funciona com quatro hábitos: uma linha por espera, um nome em cada lado, a data escrita antes da cobrança e dez minutos por semana. Se ela passar de vinte linhas, o problema talvez não seja de registro. Olhe para a divisão do trabalho.

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** Escrever em silêncio antes de conversar revela mais dependências do que começar conversando?

**Método.** Escolha ao menos 12 trabalhos parecidos que vão começar, em times diferentes. Sorteie metade para cada formato, com o mesmo tempo total: 10 minutos de escrita e 20 de conversa, ou 30 de conversa com alguém anotando. Registre as dependências encontradas. No fim de cada trabalho, uma pessoa que não sabe qual foi o formato lista as que causaram espera.

**Medida principal.** A fração das dependências que causaram espera e que já estavam na lista do primeiro dia. Contar só o tamanho da lista premiaria quem escreve bobagem.

**Ameaças à validade.** Times que se conhecem bem descobrem mais em qualquer formato: anote há quanto tempo trabalham juntos. Quem conduz torce por um dos lados: use um roteiro escrito. Com 12 trabalhos, só um efeito grande aparece; apresente a diferença com a sua incerteza e não declare vencedor por um caso. Um resultado sem diferença também é útil: diria que a conversa bem conduzida dá conta.

**Ética.** Conte esperas, e não pessoas lentas. Combine com os times, antes, quem verá o quê, e apague os nomes ao terminar.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Situação |
|---|---|
| Existe ordem possível só quando não há círculo | Provado nesta aula |
| Esperas simultâneas e independentes custam a maior delas, e não a soma | Provado, se cada uma durar o previsto |
| A média da maior espera passa da maior das médias | Provado, com ou sem influência entre elas |
| Mais dependências registradas acompanham mais atraso | Medido em um banco grande; sem prova de causa |
| A maior parte das dependências é de conhecimento | Indicado por quatro projetos, em leitura qualitativa |
| As pessoas falam mais do que todos já sabem | Metanálise de experimentos; aplicada aqui por inferência |
| Escrever sozinho antes de reunir revela mais dependências | Plausível; não encontramos teste direto nesta busca |
| A oficina de cartões encurta projetos | Aposta razoável; não encontramos estudo que compare com e sem |

A última linha merece honestidade. A primeira passada mostra uma oficina que troca 26 dias por 19, em um caso inventado para ensinar a conta. O ganho de pedir em paralelo é aritmética. O ganho de fazer a oficina depende de haver algo escondido e de alguém mudar uma decisão por causa dela.

## O que ainda está em aberto
::: aberto Quais dependências merecem atenção
Kula e colegas pedem pesquisa sobre os tipos de dependência e sobre maneiras de tornar visíveis as que mais afetam o prazo [@kula2022, p. 3587]. Contar setas trata todas como iguais.
**Como investigar:** classificar as dependências de um conjunto de entregas pela família de Strode e comparar o atraso de cada família. **Ameaça:** quem classifica depois do desfecho tende a ver mais dependência no que atrasou. Classifique antes, sem saber o resultado.
:::

::: aberto Como achar as que ninguém declara
Choetkiertikul e colegas deduziram ligações por pessoa, por parte do sistema e por texto parecido, e reconhecem que a lista não esgota as dependências reais [@choetkiertikul2015, p. 10]. **Como investigar:** comparar as ligações deduzidas com as que o time confirma em entrevista. **Ameaça:** o time confirma o que parece plausível. Misture ligações falsas à lista, sem avisar em qual posição, e conte quantas são aceitas. **Ética:** deduzir quem depende de quem a partir de mensagens é vigiar pessoas. Peça consentimento e publique só o total.
:::

::: aberto Quanto da lista falta
A estimativa por duas listas independentes foi estudada para defeitos em documentos, e não para dependências. Os autores daquela avaliação mostram que ela subestima, e mais ainda com poucas pessoas [@briand2000, p. 1]. **Como investigar:** aplicar em vinte projetos no primeiro dia e contar, no último, quantas dependências apareceram depois. **Ameaça:** dependências nascem durante o projeto, e a conta supõe um lago fechado. Separe as que já existiam no dia da oficina.
:::

## O que mudaria a conclusão desta aula
Se um estudo com sorteio de times mostrasse que quem faz a oficina entrega no mesmo prazo de quem não faz, a recomendação cairia para "peça cedo o que você já sabe". Se mostrasse que a maior parte dos atrasos vem de dependências que ninguém poderia ter previsto, o esforço deveria ir para reagir depressa, e não para listar. E se a parede fosse usada para punir, o efeito poderia ser pior que o de não ter parede.

## Leve isto para segunda-feira
Uma frase para cada momento:

- **Quando pedirem um prazo:** "são 12 dias de trabalho, contados do dia em que tivermos isto, isto e isto".
- **Quando alguém disser que está aguardando:** "o quê, de quem, desde quando, e o que fazemos se não vier?".
- **Quando três áreas esperarem uma pela outra:** "quem consegue dar um passo supondo alguma coisa que seja barata de corrigir?".
- **Quando uma dependência for descoberta:** "obrigada por contar. O que podemos decidir agora que não podíamos ontem?".

A quarta é a mais importante. A data já era aquela. O que a pessoa trouxe foi tempo para escolher.
