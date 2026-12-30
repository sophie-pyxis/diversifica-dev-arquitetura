# ideia
## Uma notação é um acordo, e o desenho guarda metade dele
A oficina da primeira passada tinha quatro desenhos e quatro ideias. O problema estava entre uns e outras. Vale separar as peças, porque cada uma quebra de um jeito.

::: definicao Notação visual, nesta aula
Uma **notação** reúne três coisas. Um conjunto de **símbolos**: formas, cores, linhas. Um conjunto de **significados**: serviço, fila, banco, aviso. E um **acordo** que diz qual símbolo vale por qual significado. A folha mostra só os símbolos. O acordo mora na legenda, na memória de quem desenhou ou no costume do grupo.
:::

Quando o acordo mora só na memória de Samir, a folha está incompleta e parece completa. É a situação mais comum, como a parte "Preveja" vai mostrar com números.

O ideal é uma correspondência de um para um. Ela falha de quatro modos, e não de um só.

```svg alt="Quatro linhas ligando retângulos, que são símbolos, a círculos, que são significados: um para dois, dois para um, um retângulo solto e um círculo solto" legenda="Retângulo: símbolo. Círculo: significado. O acordo está inteiro quando cada retângulo tem um só círculo e cada círculo, um só retângulo."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Quatro modos de quebrar o acordo</text><text x="24" y="50" font-size="15" fill="#a9b7c6" text-anchor="start">símbolo</text><text x="150" y="50" font-size="15" fill="#a9b7c6" text-anchor="start">significado</text><path d="M60 88L170 73" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M60 88L170 103" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><rect x="34" y="78" width="26" height="20" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="180" cy="73" r="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="180" cy="103" r="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="206" y="85" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">Sobrecarga</text><text x="206" y="105" font-size="15" fill="#a9b7c6" text-anchor="start">um símbolo, dois sentidos</text><path d="M60 135L170 150" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M60 165L170 150" fill="none" stroke="#facc15" stroke-width="2.5"/><rect x="34" y="125" width="26" height="20" rx="4" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><rect x="34" y="155" width="26" height="20" rx="4" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><circle cx="180" cy="150" r="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="206" y="147" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">Redundância</text><text x="206" y="167" font-size="15" fill="#a9b7c6" text-anchor="start">dois símbolos, um sentido</text><rect x="34" y="202" width="26" height="20" rx="4" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="206" y="209" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">Excesso</text><text x="206" y="229" font-size="15" fill="#a9b7c6" text-anchor="start">símbolo sem sentido</text><circle cx="180" cy="274" r="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="206" y="271" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Falta</text><text x="206" y="291" font-size="15" fill="#a9b7c6" text-anchor="start">sentido sem símbolo</text></svg>
```

A **sobrecarga** é a falha da legenda da oficina: retângulo azul para serviço e para aviso. A **redundância** é o contrário: metade da equipe desenha fila como barra, metade como cano, e a leitora procura uma diferença que não existe. O **excesso** é o ícone de nuvem que alguém pôs "para ficar bonito", e que faz a leitora perguntar o que ele quer dizer. A **falta** é a mais traiçoeira. Existe uma ideia importante, como "este serviço é de outra empresa", e nenhum símbolo para ela. Ninguém reclama de um símbolo ausente.

A classificação vem de uma área mais antiga, que comparava linguagens de modelagem com os conceitos que elas deveriam expressar. Daniel Moody a levou para a aparência dos símbolos e a pôs como o primeiro dos seus princípios. O resumo que usamos aqui é o de Agnes Koschmider e colegas [@koschmider2018, p. 4].

## O filósofo que já tinha feito a conferência
Em 1968, sem pensar em software, Nelson Goodman perguntou o que separa uma partitura de uma pintura. As duas são marcas no papel. Por que uma orquestra consegue tocar **a mesma** obra a partir de uma partitura, e ninguém consegue repetir uma pintura a partir de outra?

A resposta dele é uma lista de exigências para que um conjunto de marcas seja, de fato, uma notação [@giovannelli2017, seção 3]. Na língua da oficina:

- **Cada marca pertence a um só símbolo.** Um rabisco não pode ser fila e serviço ao mesmo tempo.
- **Sempre dá para decidir a qual símbolo a marca pertence.** Entre um azul e um azul um pouco mais claro existem infinitos azuis. Se cada um valesse por algo, ninguém saberia onde está.
- **Cada símbolo aponta para um só tipo de coisa,** e dois símbolos não apontam para a mesma.
- **Sempre dá para decidir qual símbolo cabe a cada coisa.** Se um componente é "meio serviço, meio banco", a notação trava.

As duas primeiras falam das marcas. As outras, do sentido. Quarenta anos antes de Moody, a clareza e a distinção já estavam ali, com um acréscimo que os guias de diagrama esquecem: a quarta exigência é sobre o **mundo**, e não sobre o desenho. Quando duas pessoas não conseguem decidir se uma caixa é serviço ou banco, trocar o símbolo não ajuda. Falta definir os tipos.

A língua portuguesa falha nessa lista, e é ótima para conversar. "Banco" é onde se senta e onde se guarda dinheiro. Goodman não dizia que toda comunicação deve ser notação. Dizia o que se ganha quando é: duas pessoas, longe uma da outra, chegam à mesma obra. É o que se pede de um diagrama que vai para a parede.

## Dos mapas ao software: de onde vieram os princípios
A preocupação é antiga na cartografia. Nos anos 1960 o francês Jacques Bertin publicou uma teoria sobre os sinais gráficos em mapas e diagramas. Ele listou as **variáveis visuais**, aquilo que se pode mudar em uma marca: a posição, em duas direções, e mais forma, tamanho, cor, claridade, orientação e textura. Cada uma serve para um tipo de informação. Forma separa categorias. Tamanho mostra quantidade. Usar a errada confunde, mesmo com legenda [@genon2016, p. 4].

A computação demorou a usar isso. Engenheiros discutiam por anos o **significado** de um símbolo e escolhiam a aparência em uma tarde. Em 2009 Moody publicou uma proposta para mudar esse quadro: nove princípios para desenhar notações, tirados de teoria e de evidência de várias áreas. Deu a ela o nome de "física" das notações, porque trata do que o olho percebe, e não da lógica [@moody2009].

A ideia pegou. Um dos trabalhos que a testam conta mais de 1.250 citações [@elattar2022]. Outra linha, a das *dimensões cognitivas* de Thomas Green e Marian Petre, oferece perguntas amplas para avaliar qualquer notação, das linguagens de programação aos diagramas. Pesquisadores da Universidade de Namur observam que as duas têm o mesmo ponto fraco: não trazem um procedimento detalhado de aplicação [@genon2016, p. 2]. Guarde essa frase. Ela volta na parte "Quebre de propósito".

## Os nove princípios, na língua da oficina
A lista abaixo segue o resumo de Koschmider e colegas [@koschmider2018, p. 4-5]. A última coluna é nossa.

| Princípio | O que pede | Na parede da oficina |
|---|---|---|
| Clareza semiótica | Um símbolo, um significado | Aviso não pode ser igual a Oficina |
| Discriminação perceptiva | Símbolos bem diferentes entre si | Forma e cor mudam juntas |
| Transparência semântica | A aparência sugere o sentido | Cilindro para banco, e não para fila |
| Gestão da complexidade | Dividir o que é grande demais | Uma folha por assunto |
| Integração cognitiva | Ligar uma folha à outra | O mesmo nome nas duas |
| Expressividade visual | Usar várias variáveis visuais | Forma, linha e cor, e não só cor |
| Codificação dupla | Texto junto do símbolo | "fila" escrito na barra |
| Economia gráfica | Poucos símbolos | Quatro, e não quatorze |
| Adequação à pessoa | Notações diferentes para públicos diferentes | Uma para Edu, outra para quem programa |

Dois deles são assunto de outras aulas. Dividir a figura é tema de [aula:umponto] e de [aula:c4]. Adaptar ao público é tema de [aula:doisdesenhos]. Aqui ficam os que tratam do símbolo em si.

Leia a coluna do meio como quem procura briga, porque há. Expressividade pede mais variação. Economia pede menos símbolos. Transparência pede figuras detalhadas. Discriminação prefere formas limpas. Uma lista de princípios não diz qual cede quando dois se chocam.

## O que o C4 decide e o que ele deixa com você
Quem estudou [aula:c4] pode achar que a notação já está resolvida. Não está, e de propósito. A página oficial do modelo diz que ele não impõe notação. As caixas azuis e cinzas dos exemplos não são uma regra [@brownc4].

O que ela recomenda é quase uma lista de conferência desta aula. Todo diagrama tem título e legenda. Todo elemento traz o seu tipo escrito e uma descrição curta. Toda linha tem um só sentido e um rótulo que combina com ele. A cor deve ser usada com coerência, lembrando de impressoras em preto e branco e de pessoas que não distinguem certas cores. E a legenda vale também para quem usa UML ou ArchiMate, porque nem todo mundo conhece esses símbolos [@brownc4].

Compare com os nove princípios. O C4 aposta em **texto** e em **poucos tipos**, e abre mão de símbolos que se explicam. É uma escolha, com ganho e preço. Ganha quem desenha em qualquer ferramenta e quem lê em cinza. Perde quem olha de longe: uma parede de retângulos com palavras parece uma parede de retângulos. Acrescentar uma forma por tipo respeita o modelo e devolve a distância.

## Três perguntas, em três momentos
Boa parte da confusão sobre "símbolo bom" some quando se pergunta **em que momento** da leitura ele precisa funcionar.

1. **Distinguir.** "Estes dois são do mesmo tipo?" Acontece em uma fração de segundo, antes de qualquer legenda. Depende de diferença entre símbolos.
2. **Adivinhar.** "O que será isto?" Acontece no primeiro encontro. Depende de semelhança com o mundo ou de costume.
3. **Lembrar.** "Como era mesmo?" Acontece na segunda semana. Depende de quantos símbolos há, de uso e de alguém ter explicado o porquê.

Um símbolo pode ir bem em um momento e mal em outro. O retângulo com "fila" escrito é adivinhado por qualquer pessoa que lê português, e não se distingue de longe. A forma abstrata que ninguém adivinha pode ser a mais rápida de achar depois de aprendida. Quando duas pessoas discordam sobre um símbolo, em geral estão respondendo a perguntas diferentes.

## Semelhança, vestígio e convenção
Há uma divisão útil para o segundo momento, o de adivinhar. O filósofo Charles Peirce separou os sinais pela relação com aquilo que representam. O **ícone** se parece com a coisa: um envelope para mensagem. O **índice** tem ligação direta com ela: fumaça para fogo, uma luz de alarme acesa pelo próprio defeito. O **símbolo**, no sentido dele, vale por convenção: a palavra "fila", o losango de decisão.

Com os anos, Peirce passou a desconfiar de que casos puros são raros, e que quase todo ícone é em parte convenção [@atkin2022, seção 3]. O cilindro é o exemplo perfeito. Ele parece um disco de armazenamento antigo. Quem nasceu depois desses discos aprendeu o cilindro como convenção e nunca viu a coisa que ele imita.

A consequência é prática. "Use ícones que se parecem com a coisa" supõe que a pessoa conhece a coisa. Quando o diagrama fala de filas, contratos e eventos, a coisa não tem aparência. Sobra convenção, e convenção se ensina. É por isso que a legenda não é sinal de fracasso.

## O que esta aula não cobre
O contraste entre texto e fundo, com as contas do WCAG, está em [aula:contraste]. Qual forma o olho **mede** com mais precisão está em [aula:precisaovisual] e em [aula:eixo]. Aqui ninguém mede: a pergunta é de **identidade**. "Que coisa é esta?" é diferente de "quanto é isto?", e as duas pedem variáveis diferentes. O arranjo das caixas e das setas está em [aula:cruzamentos].

# imagine
## Onde os potes de sal e açúcar acertam
A comparação da cozinha tem uma virtude que vale explicitar. Sal e açúcar **parecem** o mesmo depois de abertos os potes. O símbolo é necessário justamente porque a coisa não se apresenta sozinha. Com software é pior: ninguém nunca viu uma fila de mensagens. Tudo que a leitora tem é o desenho.

Ela acerta também na luz queimada. Um canal falha sem avisar. O pote de formato diferente continua funcionando porque a mão entrou no lugar do olho. A parte "Veja acontecer" transforma isso em uma regra que se confere contando.

## Onde eles enganam
Na cozinha, o erro aparece na primeira colherada. No diagrama, Samir e Rute discutem meia hora sobre caixas diferentes, e podem sair da sala **concordando**. Um símbolo com dois significados não produz um susto. Produz um acordo falso, que só aparece quando alguém constrói a coisa errada.

A cozinha também tem dois potes. Uma notação tem dez, vinte, e eles convivem na mesma folha. Com dois, qualquer diferença resolve. Com vinte, cada símbolo novo precisa ser diferente de **todos** os outros, e o espaço de diferenças acaba. Quantos cabem é uma conta, e vamos fazê-la.

Por fim, o cozinheiro conhece os próprios potes. Quem chegou hoje, não. A pessoa que escolheu os símbolos é a pior juíza deles, porque já não consegue não saber. Os pesquisadores chamam isso de maldição do conhecimento, e há um experimento inteiro sobre o tamanho dela.

# preveja
## Prevemos que a legenda está lá, e quase nunca está
Pense nos diagramas com cores que você viu no último mês. Quantos explicavam o que cada cor queria dizer? A maioria das pessoas responde "uns metade".

Yosser El Ahmar contou. Na tese de doutorado, na Universidade de Lille, examinou mais de 3.500 diagramas UML de projetos abertos. Em cerca de um quinto deles havia variação visual proposital, quase sempre de cor. Entre os que variavam a cor, **4%** traziam legenda ou qualquer explicação. E 14% dessas legendas já não batiam com o desenho [@elahmar2018, p. 20-21].

```svg alt="Vinte e cinco folhas com caixas coloridas; só uma tem o contorno verde de quem traz legenda" legenda="Proporção achada por Yosser El Ahmar em projetos de código aberto. Procure a folha com legenda e repare no tempo que leva."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">De 25 diagramas com cor, um explica a cor</text><rect x="22" y="44" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="27" y="50" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="40" y="50" width="9" height="8" rx="1" fill="#f472b6"/><rect x="27" y="64" width="9" height="8" rx="1" fill="#facc15"/><rect x="63" y="44" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="68" y="50" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="81" y="50" width="9" height="8" rx="1" fill="#f472b6"/><rect x="68" y="64" width="9" height="8" rx="1" fill="#facc15"/><rect x="104" y="44" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="109" y="50" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="122" y="50" width="9" height="8" rx="1" fill="#f472b6"/><rect x="109" y="64" width="9" height="8" rx="1" fill="#facc15"/><rect x="145" y="44" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="150" y="50" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="163" y="50" width="9" height="8" rx="1" fill="#f472b6"/><rect x="150" y="64" width="9" height="8" rx="1" fill="#facc15"/><rect x="186" y="44" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="191" y="50" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="204" y="50" width="9" height="8" rx="1" fill="#f472b6"/><rect x="191" y="64" width="9" height="8" rx="1" fill="#facc15"/><rect x="227" y="44" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="232" y="50" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="245" y="50" width="9" height="8" rx="1" fill="#f472b6"/><rect x="232" y="64" width="9" height="8" rx="1" fill="#facc15"/><rect x="268" y="44" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="273" y="50" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="286" y="50" width="9" height="8" rx="1" fill="#f472b6"/><rect x="273" y="64" width="9" height="8" rx="1" fill="#facc15"/><rect x="309" y="44" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="314" y="50" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="327" y="50" width="9" height="8" rx="1" fill="#f472b6"/><rect x="314" y="64" width="9" height="8" rx="1" fill="#facc15"/><rect x="350" y="44" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="355" y="50" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="368" y="50" width="9" height="8" rx="1" fill="#f472b6"/><rect x="355" y="64" width="9" height="8" rx="1" fill="#facc15"/><rect x="22" y="92" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="27" y="98" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="40" y="98" width="9" height="8" rx="1" fill="#f472b6"/><rect x="27" y="112" width="9" height="8" rx="1" fill="#facc15"/><rect x="63" y="92" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="68" y="98" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="81" y="98" width="9" height="8" rx="1" fill="#f472b6"/><rect x="68" y="112" width="9" height="8" rx="1" fill="#facc15"/><rect x="104" y="92" width="32" height="36" rx="4" fill="#17202c" stroke="#34d399" stroke-width="3"/><rect x="109" y="98" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="122" y="98" width="9" height="8" rx="1" fill="#f472b6"/><rect x="109" y="112" width="9" height="8" rx="1" fill="#facc15"/><rect x="121" y="112" width="11" height="11" rx="1" fill="#34d399"/><rect x="145" y="92" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="150" y="98" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="163" y="98" width="9" height="8" rx="1" fill="#f472b6"/><rect x="150" y="112" width="9" height="8" rx="1" fill="#facc15"/><rect x="186" y="92" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="191" y="98" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="204" y="98" width="9" height="8" rx="1" fill="#f472b6"/><rect x="191" y="112" width="9" height="8" rx="1" fill="#facc15"/><rect x="227" y="92" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="232" y="98" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="245" y="98" width="9" height="8" rx="1" fill="#f472b6"/><rect x="232" y="112" width="9" height="8" rx="1" fill="#facc15"/><rect x="268" y="92" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="273" y="98" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="286" y="98" width="9" height="8" rx="1" fill="#f472b6"/><rect x="273" y="112" width="9" height="8" rx="1" fill="#facc15"/><rect x="309" y="92" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="314" y="98" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="327" y="98" width="9" height="8" rx="1" fill="#f472b6"/><rect x="314" y="112" width="9" height="8" rx="1" fill="#facc15"/><rect x="350" y="92" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="355" y="98" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="368" y="98" width="9" height="8" rx="1" fill="#f472b6"/><rect x="355" y="112" width="9" height="8" rx="1" fill="#facc15"/><rect x="22" y="140" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="27" y="146" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="40" y="146" width="9" height="8" rx="1" fill="#f472b6"/><rect x="27" y="160" width="9" height="8" rx="1" fill="#facc15"/><rect x="63" y="140" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="68" y="146" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="81" y="146" width="9" height="8" rx="1" fill="#f472b6"/><rect x="68" y="160" width="9" height="8" rx="1" fill="#facc15"/><rect x="104" y="140" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="109" y="146" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="122" y="146" width="9" height="8" rx="1" fill="#f472b6"/><rect x="109" y="160" width="9" height="8" rx="1" fill="#facc15"/><rect x="145" y="140" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="150" y="146" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="163" y="146" width="9" height="8" rx="1" fill="#f472b6"/><rect x="150" y="160" width="9" height="8" rx="1" fill="#facc15"/><rect x="186" y="140" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="191" y="146" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="204" y="146" width="9" height="8" rx="1" fill="#f472b6"/><rect x="191" y="160" width="9" height="8" rx="1" fill="#facc15"/><rect x="227" y="140" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="232" y="146" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="245" y="146" width="9" height="8" rx="1" fill="#f472b6"/><rect x="232" y="160" width="9" height="8" rx="1" fill="#facc15"/><rect x="268" y="140" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="273" y="146" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="286" y="146" width="9" height="8" rx="1" fill="#f472b6"/><rect x="273" y="160" width="9" height="8" rx="1" fill="#facc15"/><text x="16" y="206" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">verde: tem legenda (4%)</text></svg>
```

A autora também entrevistou oito profissionais. A maioria disse que põe legenda, ou que gostaria de pôr [@elahmar2018, p. 19]. A distância entre o que se diz e o que se publica é a parte útil do achado. Ninguém é contra legenda. Ela só é o último item, e o prazo acaba antes.

Há um cuidado na leitura. A amostra é de repositórios públicos, e nove em cada dez diagramas eram de classes. Não sabemos se documentos internos de empresas se saem melhor.

## Prevemos que especialista desenha símbolo melhor
Quem deve escolher os símbolos de uma notação: um comitê que a domina ou cem estudantes de economia que nunca a viram? A resposta profissional é o comitê.

Patrice Caire, Nicolas Genon, Patrick Heymans e Moody testaram. Pediram a 104 estudantes sem preparo que desenhassem nove conceitos de uma linguagem de requisitos chamada i*. Depois mostraram símbolos, sem legenda, a outras 65 pessoas, e pediram que adivinhassem o sentido.

```svg alt="Barras de acerto: 17,4% para o original, 38,9% para o refeito por princípios, 41,7% para o mais votado e 67,4% para o mais desenhado, com uma linha em 67%" legenda="Acerto médio de 65 pessoas que nunca tinham visto a notação i*. Os princípios dobraram o acerto. Os leigos, no desenho mais comum, quase o quadruplicaram."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Quem adivinha o símbolo sem legenda</text><text x="16" y="56" font-size="15" fill="#a9b7c6" text-anchor="start">original, por especialistas</text><rect x="16" y="63" width="53.94" height="22" rx="3" fill="#fb8b8b"/><text x="77.94" y="79" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">17,4%</text><text x="16" y="110" font-size="15" fill="#a9b7c6" text-anchor="start">refeito por princípios</text><rect x="16" y="117" width="120.59" height="22" rx="3" fill="#facc15"/><text x="144.59" y="133" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">38,9%</text><text x="16" y="164" font-size="15" fill="#a9b7c6" text-anchor="start">o mais votado por leigos</text><rect x="16" y="171" width="129.27" height="22" rx="3" fill="#6aaeff"/><text x="153.27" y="187" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">41,7%</text><text x="16" y="218" font-size="15" fill="#a9b7c6" text-anchor="start">o mais desenhado por leigos</text><rect x="16" y="225" width="208.94" height="22" rx="3" fill="#34d399"/><text x="236.94" y="241" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">67,4%</text><path d="M223.7 44L223.7 262" fill="none" stroke="#e6edf3" stroke-width="2" stroke-dasharray="5 5"/><text x="219.7" y="280" font-size="15" fill="#e6edf3" text-anchor="middle">67%: limite usado</text></svg>
```

Os símbolos originais, criados por especialistas, foram adivinhados em 17% das vezes. Com nove opções, o acaso dá 11%. Os mesmos conceitos redesenhados segundo os princípios de Moody subiram para 39%. Os desenhos mais comuns entre os leigos chegaram a 67% [@caire2013, p. 5].

A segunda surpresa está na barra do meio. Outros leigos **votaram** no melhor desenho para cada conceito. O conjunto vencedor ficou em 42%, bem abaixo dos desenhos mais frequentes. O que as pessoas acham melhor não foi o que funcionou melhor [@caire2013, p. 6]. A aula [aula:cruzamentos] traz o mesmo desencontro com mapas de metrô.

## Prevemos que figura é linguagem universal, e não é
Uma equipe da Universidade Federal de Sergipe mostrou a 116 pessoas de 60 a 90 anos, em Aracaju, quinze figuras de orientação sobre remédios. Elas vêm de um conjunto oficial dos Estados Unidos, feito para dispensar palavras. O critério era o de uma norma internacional de sinais: pelo menos 67% de acerto.

**Uma** figura passou, com 68%. As outras catorze, não. Houve figura que ninguém acertou. Idade, renda e escolaridade mudavam a chance de acerto em algumas delas [@barros2014].

Outro estudo levou símbolos de testes de malária a 293 profissionais de saúde na Bélgica, na República Democrática do Congo, no Camboja e em Cuba. Eram símbolos de norma, usados por quem trabalha com eles. De dezoito, só três passaram dos 67% no conjunto. O de risco biológico foi reconhecido por 94% em Cuba e por 8% no Congo [@hermans2011].

A previsão certa é: **uma figura sem palavra funciona para quem já conhece a figura.** O "óbvio" de um símbolo é o treinamento de alguém. Isso vale para o cilindro. Ele parece um banco de dados porque você já viu cem deles, e não porque bancos sejam redondos.

## Prevemos que o texto é suficiente, e a cor ganha dois segundos
Depois de tanta suspeita sobre a cor, muita gente conclui que ela é enfeite. El Ahmar testou também isso. Noventa e cinco pessoas procuraram classes de um certo tipo em diagramas. O tipo aparecia de três modos: cor de fundo, cor na borda ou uma palavra escrita.

O tempo médio de quem acertou foi de 9,0 segundos com cor de fundo, 9,6 com cor na borda e 11,0 com texto [@elahmar2018, p. 119]. Os acertos foram parecidos: 431, 416 e 411, em 475 respostas possíveis para cada modo. A cor poupou cerca de 18% do tempo, e a precisão quase não mudou.

As duas metades da aula cabem juntas. A cor é um bom **acelerador** e um péssimo **portador único**. Quem a tira perde velocidade. Quem depende só dela perde a informação quando a impressora falha.

::: experimento A legenda tampada
Pegue um diagrama da sua equipe. Cubra a legenda, se houver. Peça a alguém de outra área que diga o que é cada tipo de símbolo e cada tipo de seta. Anote as respostas sem corrigir. Depois descubra a legenda. Conte quantos sentidos a pessoa acertou, quantos errou e, sobretudo, quantos errou **com certeza**. Estes são os símbolos a trocar primeiro.
:::

# rodar
## A regra das duas diferenças é um código que resiste a falhas
A frase da aula pede "pelo menos duas diferenças entre símbolos". Por que duas, e não três? Existe uma resposta exata, emprestada da teoria que protege mensagens contra ruído.

Descreva cada símbolo por uma lista: forma, cor, linha. A Oficina é (retângulo, azul, cheia). A **distância** entre dois símbolos é o número de posições em que as listas diferem. Oficina e Fila, na primeira versão, têm distância 1. Oficina e Aviso, distância 0. Moody chama essa contagem de distância visual [@koschmider2018, p. 4].

Uma impressora sem cor apaga uma posição de todas as listas de uma vez. Chamemos de **canal** cada posição.

::: teorema Quantas falhas a notação aguenta
Os símbolos continuam todos distintos depois da perda de **quaisquer** $k$ canais se, e somente se, a menor distância entre dois deles é pelo menos $k+1$.
:::

::: demonstracao
Suponha que a menor distância é $k+1$ ou mais. Tome dois símbolos. Eles diferem em pelo menos $k+1$ canais. A perda de $k$ canais apaga no máximo $k$ dessas diferenças. Sobra uma, e os dois continuam distintos.

Agora suponha que dois símbolos têm distância $d \le k$. Escolha para perder exatamente os $d$ canais em que diferem, mais outros quaisquer até completar $k$. Os dois ficam iguais. Logo a notação não aguenta quaisquer $k$ perdas.
:::

Com $k = 1$, a regra é distância 2. **Duas diferenças protegem contra a perda de um canal, seja ele qual for.** É a regra da aula, agora com o motivo. Uma diferença só, por mais viva que seja, não protege contra a perda dela mesma. Três protegeriam contra duas falhas ao mesmo tempo: uma cópia cinza lida por alguém longe demais para ver a linha tracejada.

O programa confere a oficina antes e depois do conserto.

```python rodar
from itertools import combinations

antes = {
    "Oficina": ("retangulo", "azul", "cheia"),
    "Fila": ("retangulo", "verde", "cheia"),
    "Banco": ("cilindro", "verde", "cheia"),
    "Aviso": ("retangulo", "azul", "cheia"),
}
depois = {
    "Oficina": ("retangulo", "azul", "cheia"),
    "Fila": ("barra", "roxo", "cheia"),
    "Banco": ("cilindro", "verde", "cheia"),
    "Aviso": ("retangulo", "amarelo", "tracejada"),
}
canais = ["forma", "cor", "linha"]


def distancia(a, b, sem=None):
    return sum(x != y for i, (x, y) in enumerate(zip(a, b)) if i != sem)


def relatorio(nome, simbolos):
    pares = list(combinations(simbolos, 2))
    menor = min(distancia(simbolos[a], simbolos[b]) for a, b in pares)
    print(f"{nome}: menor distancia {menor}")
    for i, canal in enumerate(canais):
        iguais = [f"{a}-{b}" for a, b in pares if distancia(simbolos[a], simbolos[b], i) == 0]
        print(f"  sem {canal}: {', '.join(iguais) or 'nenhum'}")


relatorio("antes", antes)
relatorio("depois", depois)
```

Repare na primeira linha de "sem forma". Fila e Banco também se confundiriam se a forma sumisse, por exemplo em uma miniatura. A primeira passada não viu esse par, porque a restrição ali era a cor. A distância mínima vê todos os pares e todas as falhas de uma vez.

## Quantos símbolos cabem
Exigir duas diferenças custa espaço. Com quatro formas e quatro cores há 16 combinações. Quantas dá para usar?

```svg alt="Grade de quatro formas por quatro cores, com os quatro quadros da diagonal acesos" legenda="Dois símbolos na mesma linha têm a mesma forma; na mesma coluna, a mesma cor. Só quem não divide linha nem coluna continua distinto se uma das duas sumir."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">16 combinações, 4 seguras</text><text x="134" y="54" font-size="15" fill="#a9b7c6" text-anchor="middle">azul</text><text x="208" y="54" font-size="15" fill="#a9b7c6" text-anchor="middle">verde</text><text x="282" y="54" font-size="15" fill="#a9b7c6" text-anchor="middle">roxo</text><text x="356" y="54" font-size="15" fill="#a9b7c6" text-anchor="middle">amarelo</text><text x="16" y="91" font-size="15" fill="#e6edf3" text-anchor="start">caixa</text><rect x="100" y="63" width="68" height="44" rx="8" fill="#1c2a3a"/><rect x="112" y="73" width="44" height="24" rx="2" fill="#17202c" stroke="#6aaeff" stroke-width="2.8"/><rect x="186" y="73" width="44" height="24" rx="2" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><rect x="260" y="73" width="44" height="24" rx="2" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><rect x="334" y="73" width="44" height="24" rx="2" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><text x="16" y="139" font-size="15" fill="#e6edf3" text-anchor="start">barra</text><rect x="112" y="121" width="44" height="24" rx="0" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><path d="M122 121v24M146 121v24" fill="none" stroke="#46566a" stroke-width="1.3"/><rect x="174" y="111" width="68" height="44" rx="8" fill="#1c2a3a"/><rect x="186" y="121" width="44" height="24" rx="0" fill="#17202c" stroke="#34d399" stroke-width="2.8"/><path d="M196 121v24M220 121v24" fill="none" stroke="#34d399" stroke-width="2.8"/><rect x="260" y="121" width="44" height="24" rx="0" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><path d="M270 121v24M294 121v24" fill="none" stroke="#46566a" stroke-width="1.3"/><rect x="334" y="121" width="44" height="24" rx="0" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><path d="M344 121v24M368 121v24" fill="none" stroke="#46566a" stroke-width="1.3"/><text x="16" y="187" font-size="15" fill="#e6edf3" text-anchor="start">cilindro</text><path d="M116 171v20a18 4 0 0 0 36 0v-20" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><ellipse cx="134" cy="171" rx="18" ry="4" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><path d="M190 171v20a18 4 0 0 0 36 0v-20" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><ellipse cx="208" cy="171" rx="18" ry="4" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><rect x="248" y="159" width="68" height="44" rx="8" fill="#1c2a3a"/><path d="M264 171v20a18 4 0 0 0 36 0v-20" fill="#17202c" stroke="#c084fc" stroke-width="2.8"/><ellipse cx="282" cy="171" rx="18" ry="4" fill="#17202c" stroke="#c084fc" stroke-width="2.8"/><path d="M338 171v20a18 4 0 0 0 36 0v-20" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><ellipse cx="356" cy="171" rx="18" ry="4" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><text x="16" y="235" font-size="15" fill="#e6edf3" text-anchor="start">oval</text><ellipse cx="134" cy="229" rx="23" ry="12" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><ellipse cx="208" cy="229" rx="23" ry="12" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><ellipse cx="282" cy="229" rx="23" ry="12" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><rect x="322" y="207" width="68" height="44" rx="8" fill="#1c2a3a"/><ellipse cx="356" cy="229" rx="23" ry="12" fill="#17202c" stroke="#facc15" stroke-width="2.8"/></svg>
```

Quatro. Se dois símbolos ficassem na mesma linha, teriam a mesma forma e só uma diferença. O mesmo vale para a coluna. O caso geral tem um teto simples de calcular, conhecido em teoria de códigos como limite de Singleton.

::: teorema O teto da notação
Suponha canais com $q_1 \le q_2 \le \dots \le q_n$ opções. Se todos os símbolos têm distância pelo menos $d$ entre si, então o número deles é no máximo $q_1 q_2 \cdots q_{n-d+1}$, o produto das $n-d+1$ **menores** quantidades.
:::

::: demonstracao
Apague das listas os $d-1$ canais com mais opções. Cada par de símbolos perde no máximo $d-1$ diferenças e tinha pelo menos $d$. Continuam distintos. Restam $n-d+1$ canais, com $q_1 \cdots q_{n-d+1}$ combinações possíveis. Símbolos distintos não podem ser mais numerosos que as combinações.
:::

Com quatro formas, três cores e dois tipos de linha, e distância 2, o teto é $2 \times 3 = 6$. Há 24 combinações possíveis e só 6 cabem com segurança. Um símbolo a mais obriga alguém a ter uma única diferença.

Duas lições saem da conta. A primeira: **o canal com mais opções não ajuda sozinho.** Trocar quatro cores por quarenta não aumenta o teto, porque é ele que se apaga na prova. O que ajuda é ampliar os canais pobres ou acrescentar um canal novo. A segunda: existe um canal quase ilimitado, a **palavra escrita**. Com o tipo escrito em cada caixa, todo par de símbolos ganha uma diferença. É por isso que o conselho mais barato da aula é também o mais forte.

::: limite O que a conta supõe
Ela trata toda diferença como igual. Azul e verde contam tanto quanto azul e branco, e não deveriam. Supõe também que a pessoa vê todos os canais que não falharam. A regra é uma conferência de projeto. O teste com gente continua necessário.
:::

## A mesma conta com tinta cinza
No desafio da primeira passada, o contraste entre o azul e o verde da oficina deu 1,2. Para cada par de cores da sua paleta dá para fazer o mesmo. O programa converte cada cor na medida de luz do WCAG e compara os pares. A referência de 3 é a que o WCAG pede para partes gráficas necessárias ao entendimento, contra a cor vizinha [@wcag1411].

```python rodar
from itertools import combinations

cores = {
    "azul": "6aaeff",
    "verde": "34d399",
    "roxo": "c084fc",
    "azul-escuro": "1d3557",
    "amarelo": "facc15",
}


def luz(hexa):
    partes = [int(hexa[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in partes]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(a, b):
    clara, escura = sorted((luz(a), luz(b)), reverse=True)
    return (clara + 0.05) / (escura + 0.05)


for nome, h in cores.items():
    print(f"{nome:12} luz {luz(h):.2f}")
print()
for a, b in combinations(cores, 2):
    c = contraste(cores[a], cores[b])
    print(f"{a:12}{b:12}{c:5.1f}  {'passa' if c >= 3 else 'nao'}")
```

Só passam os pares com o azul-escuro. As outras quatro cores são todas de claridade média: agradáveis juntas na tela e quase gêmeas em cinza. É uma armadilha comum. Quem monta uma paleta "harmoniosa" costuma igualar a claridade sem perceber, e apaga justamente o que sobreviveria à cópia.

A impressora não é o único caso. Uma revisão de estudos com grandes populações estima deficiência para distinguir vermelho e verde em cerca de 8% dos homens e 0,4% das mulheres de origem europeia, e entre 4% e 6,5% dos homens de origem chinesa e japonesa [@birch2012]. Com 8%, a chance de haver ao menos uma pessoa assim entre oito homens é $1 - 0{,}92^8$, cerca de 49%. Samir trabalhou anos com Edu sem saber. Era o caso esperado, e não o raro.

O limite da conta também importa. O contraste do WCAG mede claridade. Ele não simula a visão de Edu. Um par pode passar aqui e ainda ser incômodo para alguém, ou falhar e ser distinto para quem vê todas as cores. Use a conta para eliminar pares ruins, e pergunte às pessoas.

## As setas também são símbolos
Quase toda conversa sobre notação fala de caixas. As setas costumam ser piores. Em um mesmo diagrama, uma seta de A para B pode querer dizer:

- A **chama** B;
- o **dado** vai de A para B;
- A **depende** de B;
- A vem **antes** de B no tempo;
- quem cuida de A **pede** algo a quem cuida de B.

Muitas vezes duas dessas leituras apontam para lados **opostos**. A tela consulta o serviço de pedidos: a chamada vai da tela para o serviço, e o dado vai do serviço para a tela. Uma pessoa desenha a chamada, outra lê o dado, e as duas acham que a figura está clara. É sobrecarga com sinal trocado.

A conta da distância vale para linhas do mesmo jeito. Os canais de uma linha são poucos: traço, espessura, ponta, cor e texto. Traço e ponta são os que melhor resistem à cópia. O texto é o único que diz o **sentido**. "Consulta pedidos" não deixa dúvida sobre quem começa. Se a figura precisa separar chamada, evento e carga, a aula [aula:assincc4] trabalha os símbolos de cada uma.

Uma regra curta evita a maior parte dos danos: **uma figura, um significado de seta.** Escreva-o na legenda: "a seta sai de quem inicia a chamada". Quem precisa mostrar o fluxo do dado faz outra figura.

## Faça a sua notação em uma hora
O roteiro junta o que foi visto. A ordem é da aula.

1. **Liste os significados, sem desenhar.** Que tipos de coisa e de ligação a figura precisa separar? Corte os que não mudam nenhuma decisão.
2. **Conte.** Passou de seis ou sete? Volte ao passo 1 ou divida a figura.
3. **Pergunte onde a figura vai viver.** Parede, projetor, celular, leitor de tela, documento copiado. Anote quais canais podem falhar.
4. **Dê a forma ao que mais importa.** O tipo da caixa vai na forma. O estado, no contorno. A cor repete um dos dois.
5. **Escreva o tipo em toda caixa** e o verbo em toda seta.
6. **Confira a distância** em todos os pares. Menor que 2? Troque.
7. **Faça a legenda agora**, antes das caixas, e ponha na mesma folha. Só com o que aparece na figura.
8. **Teste com três pessoas de fora**, como na próxima seção.

## A legenda que responde
A maioria das legendas é uma lista de símbolos em ordem de aparição. O método de Nicolas Genon e colegas, tirado da cartografia, pede mais [@genon2016, p. 3-5]. Adaptado à oficina:

1. **Título que diz o assunto e o limite.** "Pedidos da loja da rua Augusta, março de 2026". Sem isso a leitora não sabe o que ficou de fora.
2. **Símbolos agrupados pela pergunta que respondem.** Um grupo "que tipo de coisa é?", com forma. Outro "de quem é?", com contorno. Outro "como conversam?", com linha. Cada grupo tem nome.
3. **Um canal por grupo.** Se a forma diz o tipo, ela não diz mais nada.
4. **Só o que aparece na folha.** Uma legenda padrão com vinte itens, dos quais cinco são usados, manda a leitora procurar o que não existe.
5. **O que é livre, dito como livre.** "O tamanho das caixas não tem significado."

O segundo passo faz um serviço escondido. Ao dar nome ao grupo, você descobre se os símbolos dele respondem mesmo à mesma pergunta. "Serviço, banco, crítico" não é um grupo: os dois primeiros são tipos, e o terceiro é um estado. É o momento de notar que "crítico" precisa de outro canal, porque um banco também pode ser crítico.

## Antes da legenda, a pergunta
A folha da oficina já tem forma, texto e legenda. Mesmo assim, em uma manhã de abril, Edu para diante dela e pergunta: "tá, e o que eu faço com isto?".

Na prática da autora, toda figura leva três linhas junto: a **pergunta** que ela responde, **como ler** e o que se **conclui**. Para a parede da oficina:

- **Pergunta:** o pedido parou. De quem é a vez?
- **Como ler:** siga a seta. A barra com divisões é fila: cada divisão espera alguém.
- **Conclusão:** quase sempre é a vez da Oficina. A Fila não anda sozinha.

A legenda diz o que o símbolo significa. A pergunta diz **para que a folha existe**, e por isso ajuda a escolher os símbolos. Se a pergunta é "de quem é a vez?", o símbolo que falta é o da pessoa responsável, e o do banco poderia sair. Se a pergunta não cabe em uma frase, a figura faz trabalho demais. "De quem é a vez, e quanto custa cada peça?" são duas folhas.

O C4 pede título em todo diagrama, com o tipo e o assunto dele, e uma legenda [@brownc4]. Isso identifica a folha. A pergunta é um pedido a mais, da autora, e as duas coisas convivem: o título no alto, a pergunta logo abaixo.

### O desenho é de Samir, e a pergunta é de Edu
Rute propõe trocar três símbolos para responder à pergunta de Edu. Samir diz: "já mexemos nisso, está bom". Passou duas noites na versão nova.

É tentador ler apego. Existe mesmo um efeito assim. Em quatro estudos, Michael Norton, Daniel Mochon e Dan Ariely viram pessoas dar mais valor ao que elas próprias montaram, caixas, origamis e blocos, e **esperar que os outros concordassem**. O efeito sumia quando a peça ficava incompleta ou era desmontada [@norton2011]. Lemos o resumo. São objetos, e não diagramas.

Só que o efeito explica uma pessoa em média, e não prova nada sobre Samir. Ele também tem razões: a equipe levou um mês para aprender os símbolos de hoje, e cada troca custa isso de novo. E o estudo vale para Rute, que gosta da proposta **dela**. Quem usa a palavra "apego" para o outro costuma esquecer essa parte.

| caminho | ganha | perde |
|---|---|---|
| Rute refaz e cola por cima | a folha melhora hoje | Samir deixa de cuidar dela, e a próxima mudança não terá quem faça |
| fica como está | paz e símbolos conhecidos | Edu continua perguntando |
| testar as duas com a mesma pergunta | uma resposta que não é gosto de ninguém | uma tarde, e alguém vai perder |

Fazem o teste. Colocam as duas folhas diante de quatro pessoas da loja, com a pergunta "o pedido 31 parou, de quem é a vez?", e contam acertos e tempo. A regra vem **antes**: se empatar, fica a conhecida, porque trocar custa. A de Rute ganha em um símbolo, o da vez, e perde nos outros dois. A folha nova junta as duas, e o rodapé diz "Samir, Rute e Edu". Edu entra porque a pergunta é dele. Quatro pessoas mostram um problema grande e não medem nada com precisão.

O custo que sobra é de Samir. Ele viu parte do trabalho perder na frente dos colegas. Rute fala com ele depois, sem consolo falso: "dois dos três símbolos que eu queria trocar eram piores do que os seus".

::: exercicio Escreva as três linhas
Pegue um diagrama que esteja em uma parede ou em um documento seu. Escreva a pergunta, como ler e a conclusão. Depois mostre só a figura a alguém, sem as três linhas, e peça que diga que pergunta ela responde.
:::
::: solucao
Não há uma resposta única. Três resultados são comuns. A pessoa diz a sua pergunta: a figura funciona. A pessoa diz outra: talvez a dela seja melhor, e vale conversar. A pessoa diz "mostra o sistema": a figura não responde a nada em particular.

**Correção, de 0 a 5.** A pergunta cabe em uma frase e tem quem a faça (2). "Como ler" cita um símbolo só, o que mais confunde (1). A conclusão poderia ser falsa (1). O resultado do teste foi escrito, mesmo contra você (1).
:::

**Um degrau acima.** Uma principal cuida para que discussão de gosto vire teste com regra escrita antes. Uma diretora olha outra coisa: quem, naquela sala, pode dizer que o desenho do colega mais antigo não ajuda, e o que acontece com essa pessoa depois.

## O teste de adivinhar, com nota
Mostre um símbolo por vez, sem legenda, e a lista dos significados possíveis. A pessoa escolhe um. É assim que se testam sinais públicos. O acerto simples esconde uma coisa: errar espalhado é diferente de errar **junto**. Caire e colegas propuseram uma nota que vai de $-1$ a $1$ [@caire2013, p. 5-6]:

$$ T = \pm \frac{f_{\max} - n/s}{n - n/s} $$

Aqui $n$ é o número de respostas, $s$ o de opções e $f_{\max}$ a contagem da resposta mais escolhida. O sinal é positivo se a mais escolhida é a certa, e negativo se é outra. Zero é acaso. Negativo é o caso perigoso: o símbolo ensina o sentido **errado**.

O exemplo usa respostas inventadas de 12 pessoas para os símbolos da oficina.

```python rodar
opcoes = ["servico", "fila", "banco", "aviso"]
respostas = {
    "servico": [5, 3, 1, 3],
    "fila": [1, 9, 1, 1],
    "banco": [0, 1, 11, 0],
    "aviso": [7, 1, 0, 4],
}


def transparencia(certa, contagem):
    n, s = sum(contagem), len(contagem)
    maior = max(contagem)
    nota = (maior - n / s) / (n - n / s)
    acertou = contagem[opcoes.index(certa)] == maior
    return nota if acertou else -nota


print("simbolo  acertos  transparencia")
for simbolo, c in respostas.items():
    certo = c[opcoes.index(simbolo)] / sum(c)
    nota = transparencia(simbolo, c)
    print(f"{simbolo:8}{certo:8.0%}{nota:12.2f}")
```

O serviço e o aviso têm acertos parecidos, 42% e 33%, e notas opostas. O serviço está fraco. O aviso está **mentindo**: sete pessoas em doze viram nele um serviço. O primeiro se resolve com legenda. O segundo precisa de outro desenho, porque a legenda teria de lutar contra a primeira impressão.

## Quantas pessoas são precisas para testar um símbolo?
Depende do que você quer decidir. Um símbolo que oito de doze pessoas acertam tem 67% no teste. A proporção real, para gente parecida, fica entre 39% e 86%, com a confiança usual de 95%. Doze pessoas não provam que ele passou.

Agora o outro lado. Se uma em doze acerta, a proporção real fica entre 1% e 35%. Doze pessoas são mais que suficientes para **reprovar**. Com três, já se vê o desastre: um símbolo bom, que 85% entenderiam, faz duas ou mais errarem em cerca de 6% das vezes. Se duas em três erraram, desconfie do símbolo e não do azar.

| Quero saber | Pessoas | O que o resultado permite |
|---|---|---|
| Há algum símbolo desastroso? | 3 a 5 | Trocar os piores |
| Qual de dois desenhos é melhor? | 20 a 30 por desenho | Ver só diferenças grandes |
| O símbolo passa de 67%? | 100 ou mais | Afirmar com alguma margem |

Com 67 acertos em 100, o intervalo ainda vai de 57% a 75%. Os números da tabela são da aula, por essa conta. Uma equipe quase sempre está na primeira linha, e isso é uma boa notícia: o teste mais útil é também o mais barato.

# linhas
## O que foi testado, princípio por princípio
Moody tirou os princípios de teorias da percepção e de estudos de outras áreas. Isso dá a eles um bom ponto de partida. Não os torna testados **em diagramas de software**. A tabela separa o que encontramos com medida em pessoas do que só encontramos como argumento.

| Princípio | Teste em pessoas que lemos | O que apareceu |
|---|---|---|
| Clareza semiótica | Sim, 136 pessoas | Falhas afetam compreensão, esforço e tempo [@figl2013b] |
| Discriminação perceptiva | Sim, 136 e 154 pessoas | Ajuda no acerto [@figl2013; @figl2013b] |
| Transparência semântica | Sim, resultados opostos | Ajuda a reconhecer símbolos [@caire2013]; não mudou o acerto em processos [@figl2013] |
| Expressividade visual | Sim, com cor | Cor acelera a busca [@elahmar2018] |
| Codificação dupla | Em parte | Explicar o porquê do símbolo ajuda a lembrar [@caire2013] |
| Economia gráfica | Não neste assunto | Argumento de memória |
| Gestão da complexidade, integração, adequação à pessoa | Não nesta busca | São assunto de outras aulas |

A tabela é da aula e cobre só o que lemos. Koschmider e colegas fizeram o levantamento mais amplo para linguagens de processos: 14 trabalhos relacionados, e a conclusão de que eles confirmam os princípios e pedem definições mais precisas [@koschmider2018, p. 14-15].

Os dois estudos que parecem se contradizer merecem ser abertos.

## Um experimento de cada lado
**A favor de símbolos que se explicam.** No último dos cinco estudos de Caire e colegas, 83 pessoas primeiro aprenderam um conjunto de símbolos e depois os identificaram, sem consulta. Quem aprendeu os originais errou 16% das vezes. Quem aprendeu os desenhos mais comuns entre leigos errou 3%. A transparência de cada símbolo, medida no estudo anterior, previa 43% da variação no reconhecimento [@caire2013, p. 7].

**Contra, ou quase.** Kathrin Figl, Jan Recker e Jan Mendling deram a 154 estudantes modelos de processo com quatro conjuntos de símbolos para os pontos de decisão. As perguntas eram sobre o **comportamento** do processo: isto pode acontecer antes daquilo?

```svg alt="Barras de peso: saber modelar 0,14; símbolos distintos 0,09; símbolo que salta 0,09; símbolo bonito 0,04; símbolo que se explica menos 0,02" legenda="Coeficientes padronizados de Figl, Recker e Mendling. Os dois cinzas não se distinguem de zero. Todos juntos explicam 15% da variação do acerto."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">O que pesou no acerto, em 154 pessoas</text><text x="16" y="61" font-size="15" fill="#e6edf3" text-anchor="start">saber modelar</text><rect x="212" y="46" width="126" height="22" rx="3" fill="#6aaeff"/><text x="346" y="62" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">0,14</text><text x="16" y="99" font-size="15" fill="#e6edf3" text-anchor="start">símbolos distintos</text><rect x="212" y="84" width="81" height="22" rx="3" fill="#34d399"/><text x="301" y="100" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">0,09</text><text x="16" y="137" font-size="15" fill="#e6edf3" text-anchor="start">símbolo que salta</text><rect x="212" y="122" width="81" height="22" rx="3" fill="#34d399"/><text x="301" y="138" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">0,09</text><text x="16" y="175" font-size="15" fill="#e6edf3" text-anchor="start">símbolo bonito</text><rect x="212" y="160" width="36" height="22" rx="3" fill="#a9b7c6"/><text x="256" y="176" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">0,04</text><text x="16" y="213" font-size="15" fill="#e6edf3" text-anchor="start">símbolo que se explica</text><rect x="194" y="198" width="18" height="22" rx="3" fill="#a9b7c6"/><text x="220" y="214" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">-0,02</text><path d="M212 42L212 232" fill="none" stroke="#e6edf3" stroke-width="2"/></svg>
```

Símbolos distintos entre si e símbolos que saltam da página ajudaram no acerto. Símbolos que se explicam, não. Eles só diminuíram o esforço que as pessoas **diziam** sentir. Nada mudou o tempo [@figl2013, p. 21-23].

::: debate Transparência ajuda ou não ajuda?
**Caire e colegas** dizem que sim, com efeito grande. **Figl e colegas** não acharam efeito no acerto.
As tarefas são diferentes. No primeiro, a pergunta é "o que este símbolo quer dizer?". No segundo, os símbolos já tinham sido explicados, e a pergunta era sobre a lógica do conjunto. Símbolo transparente resolve o vocabulário. Não resolve o raciocínio.
A leitura que concilia os dois é desta aula: **transparência ajuda quem ainda não sabe a notação, e discriminação ajuda todo mundo.** Se a oficina contrata gente nova todo mês, as duas importam. Se o diagrama circula só entre quem o usa há anos, a primeira pesa pouco.
:::

Olhe também o tamanho. No estudo de Figl, tudo junto, inclusive a experiência com modelagem, explica 15% da variação do acerto. O que mais pesou foi **saber modelar**. Bons símbolos ajudam. Eles não substituem ensinar as pessoas a ler.

## O porquê do símbolo vale tanto quanto o símbolo
O achado mais barato de aplicar está quase escondido no artigo de Caire. Um dos grupos aprendeu os símbolos redesenhados por especialistas **com uma frase explicando a escolha** de cada um. O acerto subiu de modo significativo em relação ao grupo que viu os mesmos símbolos sem explicação, e chegou a 96%. Pela conta dos autores, a frase valeu mais que dobrar a transparência do símbolo [@caire2013, p. 7-8].

Na prática, a legenda da oficina pode ter três colunas, e não duas:

| Símbolo | Significa | Por quê |
|---|---|---|
| Barra com divisões | Fila | Cada divisão é um pedido esperando a vez |
| Cilindro | Banco | É o desenho que quase todo mundo já usa |
| Contorno tracejado | Evento | Não está parado ali: passa e some |

A terceira coluna custa uma linha. Ela serve também de teste. Se você não consegue escrever o porquê, a escolha foi arbitrária, e a leitora terá de decorar.

## Quando a melhor notação é um parágrafo
Nem toda informação precisa virar desenho. Rodi Jolak e colegas compararam as duas coisas com 240 estudantes de quatro universidades. Em duplas, uma pessoa explicava à outra um projeto de software, a partir de um diagrama ou de um texto. O diagrama gerou mais discussão e fez as pessoas lembrarem mais detalhes [@jolak2020].

O experimento tem uma quarta rodada que muda a história. Os autores melhoraram o **texto**: organizaram as partes e acrescentaram as razões das escolhas. O texto melhorado aumentou a lembrança e a discussão em relação ao original, e as pessoas avaliaram pior a explicação que recebiam [@jolak2020].

O ingrediente se repete. No estudo de Caire, a frase com o porquê do símbolo. Neste, o porquê da decisão. Em dois experimentos de grupos diferentes, **dizer a razão ajudou a lembrar**. Antes de gastar uma semana na escolha de ícones, escreva duas frases sobre por que o sistema é assim, e ponha embaixo da figura.

## Forma primeiro, dizem as notações. Cor primeiro, diz o olho
Moody recomenda dar o peso principal à **forma** [@koschmider2018, p. 4]. A ciência da busca visual põe uma dificuldade no caminho. Jeremy Wolfe e Todd Horowitz mantêm uma lista do que guia a atenção sem esforço. Cor, movimento, orientação e tamanho estão entre os atributos **indiscutíveis**. A forma está entre os prováveis, porque algo nela guia o olho e ainda não se sabe bem o quê [@wolfe2017].

Então a cor é melhor? Depende do momento da leitura. Para **achar** todas as filas de longe, a cor é mais rápida, e os 2 segundos do estudo de El Ahmar apontam na mesma direção. Para **identificar** uma caixa em cinza, na parede, a forma continua lá e a cor não. As duas recomendações respondem a perguntas diferentes, e a regra das duas diferenças acomoda ambas: a forma carrega o significado, e a cor o repete para acelerar.

Os mesmos autores dão a regra que decide se um símbolo salta. O alvo se destaca quanto mais **difere** dos vizinhos e quanto mais os vizinhos são **iguais entre si** [@wolfe2017]. A segunda metade é a esquecida. Em uma folha com doze cores, nada salta. Uma caixa vermelha salta se as outras forem todas neutras. Se quer destacar um serviço em risco, o trabalho é apagar o resto.

Pourang Irani e Colin Ware levaram a ideia da forma ao limite: desenharam diagramas com sólidos sombreados em três dimensões, no lugar dos contornos de UML. As pessoas acharam partes da estrutura com cerca de metade dos erros e as lembraram melhor [@irani2003]. Quase ninguém adotou. O ganho era real, e o preço também: ninguém desenha um cone sombreado no quadro branco durante uma reunião. **Uma notação precisa ser boa de ler e possível de fazer.**

## A lente rival: o que a notação faz com quem trabalha nela
As dimensões cognitivas de Green e Petre fazem perguntas que os nove princípios não fazem. Elas não olham só o símbolo parado. Olham a pessoa **trabalhando** com a notação. O resumo de El Ahmar permite trazer algumas para a oficina [@elahmar2018, p. 27-28]:

- **Compromisso precoce.** A notação obriga a decidir cedo demais? Se para pôr uma caixa é preciso escolher a tecnologia, quem ainda está pensando vai chutar.
- **Dependência escondida.** Existe ligação que o desenho não mostra? Dois serviços que leem a mesma tabela sem seta entre eles.
- **Propensão ao erro.** A notação convida a enganos? Símbolos vizinhos no menu e quase iguais na tela.
- **Consistência.** Quem aprendeu metade adivinha a outra metade? Se tracejado é "assíncrono" na seta, não pode ser "planejado" na caixa.
- **Difusão.** Quanto espaço custa dizer uma coisa? Dez símbolos para "o pedido foi pago" cansam.

O último item briga com a economia gráfica de Moody, e o quarto a completa. As duas lentes não competem de verdade: uma pergunta se o símbolo é bem percebido, a outra se a linguagem é boa de usar. O resultado de El-Attar, que a próxima parte discute, sugere por que as duas são necessárias. Uma notação pode melhorar para o olho e continuar igual para a mão.

## Sete símbolos ou quatro?
"No máximo sete, mais ou menos dois" é a regra mais citada nesse assunto, e costuma ser citada errado. Nelson Cowan reviu décadas de experimentos e lembra que o famoso número de George Miller era uma estimativa grosseira. O limite do que se guarda de uma vez, quando não dá para agrupar nem repetir, parece ser de três a cinco itens [@cowan2001].

Isso manda usar quatro símbolos? Não diretamente. Quem lê um diagrama tem a folha na frente e pode consultar a legenda. E, com uso, os símbolos passam para a memória de longo prazo, que não tem esse limite: você distingue 26 letras sem esforço. O número vale para a **primeira leitura**, quando os símbolos ainda são novidade.

A condição da primeira passada, "seis ou sete tipos", é um sinal de alerta, e não uma lei da mente. Ela fica melhor com o motivo certo: cada tipo a mais manda a leitora de volta à legenda enquanto ela tenta seguir uma ideia. Para quem lê uma vez por ano, quatro já é muito. Para quem usa todo dia, doze podem ser poucos.

## O que não está na legenda também fala
Uma caixa maior parece mais importante. Duas caixas próximas parecem da mesma equipe. Uma no alto parece mandar. Nada disso está na legenda, e a leitora entende assim mesmo. Pesquisadores chamam esse conjunto de **notação secundária**: tudo que varia no desenho sem fazer parte do acordo [@genon2016, p. 5].

O perigo é a variação acidental. Samir fez a caixa da Oficina maior porque o nome era comprido. Rute entende que a Oficina é o centro de tudo. El Ahmar encontrou muito disso: em cerca de dois terços dos diagramas, a variação de cor vinha da configuração do programa, e não de uma escolha [@elahmar2018, p. 20-21].

A regra que resolve é curta: **o que varia deve significar, e o que não significa não deve variar.** Mesmo tamanho para o mesmo nível. Mesma espessura para a mesma seta. A variação que sobrar é mensagem.

# quebre
## A pulseira amarela
Em alguns hospitais, a equipe põe pulseiras coloridas nos pacientes para avisar de um risco. Uma enfermeira trabalhava em dois deles. No caso relatado em 2005 no estado americano da Pensilvânia, ela pôs em um paciente uma pulseira amarela, com o sentido do outro hospital: não tirar sangue daquele braço. Ali, amarelo queria dizer **não reanimar**. O paciente teve uma parada cardíaca, e a equipe quase não o socorreu [@ict2005]. Ele não sofreu dano [@aha2008, p. 1].

```svg alt="Duas pulseiras amarelas iguais com sentidos diferentes em dois hospitais; embaixo, uma pulseira amarela com a palavra queda impressa" legenda="Em cima, um símbolo com dois significados. Embaixo, um significado só e dois sinais: se a cor falhar, a palavra fica."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">A mesma cor, dois hospitais</text><rect x="16" y="44" width="150" height="34" rx="17" fill="#facc15"/><text x="182" y="58" font-size="15" fill="#a9b7c6" text-anchor="start">no hospital A</text><text x="182" y="77" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">não reanimar</text><rect x="16" y="96" width="150" height="34" rx="17" fill="#facc15"/><text x="182" y="110" font-size="15" fill="#a9b7c6" text-anchor="start">no hospital B</text><text x="182" y="129" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">não colher sangue aqui</text><path d="M16 146L384 146" fill="none" stroke="#46566a" stroke-width="1"/><text x="16" y="170" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">O conserto: cor combinada e palavra impressa</text><rect x="16" y="184" width="150" height="34" rx="17" fill="#facc15"/><text x="91" y="206" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">QUEDA</text><text x="182" y="198" font-size="15" fill="#a9b7c6" text-anchor="start">em todos</text><text x="182" y="217" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">risco de queda</text></svg>
```

É a sobrecarga de símbolo da oficina, com outra consequência. Cada hospital, sozinho, tinha uma notação sem defeito. A falha nasceu na **fronteira**, com uma pessoa que cruzava de um lado para o outro. O órgão de segurança do estado perguntou às instituições, e 139 responderam, um terço do total. Cerca de quatro em cada cinco usavam pulseiras para informar algo além da identidade, sem um padrão comum para as cores [@ict2005].

O conserto foi uma aula de notação. Três anos depois, a associação americana de hospitais recomendou [@aha2008, p. 2-4]:

- **Um acordo comum e pequeno:** vermelho para alergia, amarelo para risco de queda, roxo para não reanimar.
- **Duas diferenças:** a palavra impressa na pulseira, além da cor. E nada escrito à mão.
- **Um intervalo na troca:** quem já usava essas cores com outro sentido deveria parar de usá-las por cerca de seis meses antes de adotar o novo acordo.
- **O símbolo não é a verdade:** a pulseira é um aviso, e o prontuário deve ser conferido.

O terceiro ponto é o que as empresas esquecem. Trocar o significado de um símbolo é mais perigoso do que criar um novo, porque a memória das pessoas não se atualiza junto com o documento. Se roxo queria dizer "legado" e passa a querer dizer "nuvem", haverá uma época em que as duas leituras convivem na mesma sala. Aposente o símbolo por um tempo.

Uma ressalva sobre a fonte. Os detalhes do caso vêm de instituições que promoviam a padronização, e lemos o comunicado do órgão estadual em uma revista do setor, e não o relatório completo. Não encontramos um estudo que medisse quantos incidentes a padronização evitou.

## Os fios britânicos: trocar o sentido com as luzes acesas
A pulseira mostra uma troca feita com intervalo. Existe o caso oposto, em que parar não é possível. As cores dos fios elétricos dizem ao eletricista em qual deles está a tensão. Até 2004, nas instalações fixas do Reino Unido, o preto era o neutro. Em circuitos de três fases, o azul era uma das fases. A norma passou a adotar as cores da Europa, e o azul virou **o neutro**.

Leia de novo do ponto de vista de quem abre uma caixa na parede. O mesmo fio azul pode ser o neutro ou uma fase, conforme o ano da obra. É a sobrecarga mais perigosa possível, e foi criada por uma padronização. A comissão sabia disso. Um texto técnico da época registra a preocupação e o julgamento de que o risco era administrável, porque outros países europeus tinham feito mudanças parecidas [@chapman2004].

O plano de transição merece ser copiado [@cook2004, p. 2-3]:

- **Prazo de convivência:** dois anos em que uma obra nova podia seguir um sistema ou o outro, **nunca os dois juntos**.
- **Nada retroativo:** instalações antigas não precisavam ser refeitas.
- **Marca na fronteira:** onde fio antigo encontra fio novo, identificação sem ambiguidade, com letras e números além da cor.
- **Aviso na porta:** no quadro de distribuição de uma instalação misturada, uma placa dizendo que há duas convenções ali.

Traduza para diagramas. Uma empresa com 400 figuras não as refaz em um mês. Ela pode proibir a mistura **dentro** de uma figura, datar a convenção na legenda e pôr um aviso nas páginas em que as duas aparecem. "Figuras anteriores a março usam losango para decisão." A frase custa um minuto.

Não encontramos, nesta busca, um estudo que contasse os acidentes ligados à troca. O caso ensina o desenho da transição, e não o resultado dela.

## Quanto custa uma ambiguidade, em segundos
Um experimento de 2025 mediu o preço. Quarenta e quatro pessoas leram trechos de modelos de processo com rastreador ocular. Alguns tinham uma ambiguidade plantada; outros, não. Quando o trecho podia ser entendido de dois jeitos em relação ao trabalho real, o tempo médio subiu de 25,8 para 39,5 segundos, e a dificuldade percebida mais que dobrou. Quando a ambiguidade era de arranjo, o tempo quase dobrou: de 27,2 para 51,7 segundos [@abbad2025].

Os autores não mediram o acerto, e o motivo é instrutivo. Em um modelo ambíguo, **duas respostas diferentes podem estar certas**. Não há gabarito. É a situação de Samir e Rute: nenhum dos dois leu errado.

O tempo é a parte boa da ambiguidade, porque quem hesita ao menos percebeu. A parte cara é a leitora que não hesita. Ela não aparece em nenhum cronômetro.

## A teoria mais usada é pouco verificada
Dirk van der Linden e Irit Hadar reuniram setenta trabalhos que aplicaram os princípios de Moody a alguma notação. Nos que criavam notações novas, a maioria adotou a teoria com pouca reflexão crítica, raramente perguntou se ela servia ao contexto e deu poucos detalhes que alguém pudesse conferir [@vanderlinden2019].

Em um relato anterior, com 37 desses trabalhos, os autores tinham notado que quase nenhum consultava quem usaria a notação. A maior parte nem justificava a escolha da teoria [@vanderlinden2016, p. 225-226].

O problema tem duas metades. Uma é de quem aplica. A outra é da teoria. "Símbolos devem ser claramente distinguíveis" é um bom conselho e não diz **quanto**. Koschmider e colegas dão um exemplo: o princípio pede cor expressiva, mas vermelho sugere perigo em um país e sorte em outro. A mesma notação recebe notas diferentes conforme quem avalia [@koschmider2018, p. 2-3].

Maria das Graças Teixeira, em tese na Universidade Federal do Espírito Santo, enfrentou essas lacunas. Apontou duas: a teoria não traz um método de aplicação, e não ajuda a criar símbolos coerentes com as coisas do domínio. Propôs um processo em passos para a primeira e o uso de uma ontologia, isto é, uma descrição rigorosa dos tipos de coisa que existem no domínio, para a segunda. Avaliou com um experimento e dois estudos de caso [@teixeira2017].

## Para quem desenha, o ganho não apareceu
Quase todos os testes medem quem **lê**. Mohamed El-Attar perguntou por quem **faz** o diagrama. Em três experimentos com profissionais de software, comparou notações melhoradas segundo os princípios com as versões originais, na tarefa de construir modelos. Os resultados não indicam vantagem clara para as versões melhoradas [@elattar2022].

É um resultado que pede cuidado dos dois lados. Não diz que os princípios são ruins: eles prometem leitura. Diz que o argumento "vamos trocar a notação para trabalhar mais rápido" não tem esse apoio. O ganho, se vier, é de quem lê depois. E quem paga o preço da troca é quem desenha agora. Quando o custo e o benefício caem em pessoas diferentes, a troca não acontece sozinha.

## O símbolo conhecido e ruim contra o bom e desconhecido
Suponha que a sua notação nova seja melhor em todos os critérios. Vale trocar? Trinta pessoas, em um experimento longo de identificação de ícones, mostram a tensão. No começo, o que mais pesa é a proximidade entre a figura e a função. Com a prática, a **familiaridade** passa a pesar mais, e o efeito dela dura [@isherwood2007].

A consequência é incômoda para quem gosta de redesenhar. Um símbolo arbitrário, usado por cinco anos, está gravado. O substituto transparente começa do zero para todo mundo que já lia. A vantagem dele é de quem ainda vai chegar.

::: exemplo Uma conta de troca, com números inventados
A oficina tem 12 pessoas que leem o painel 10 vezes por semana. A notação atual custa 4 segundos por leitura a mais que a nova, depois de aprendida. Aprender a nova custa 40 minutos por pessoa, somando erros e perguntas. O ganho semanal é de $12 \times 10 \times 4 = 480$ segundos, ou 8 minutos. O custo é de $12 \times 40 = 480$ minutos. A troca se paga em 60 semanas. Se entram duas pessoas novas por mês, cada uma aprendendo mais rápido na notação nova, o prazo cai. **Rotatividade alta favorece símbolos transparentes. Equipe estável favorece os conhecidos.**
:::

## "É padrão" é um argumento com número dentro
A frase encerra muitas reuniões. Ela tem razão em um ponto: uma notação vale mais quanto mais gente a conhece. Dá para dizer **quanto** mais.

Compare uma notação padrão com uma feita na casa. Aprender o suficiente do padrão custa $c_P$ minutos para quem não o conhece. A da casa, com legenda na folha, custa $c_L$ minutos para todo mundo, porque ninguém a conhecia. Seja $x$ a fração das leitoras que já sabe o padrão. O custo médio por leitora é $(1-x)\,c_P$ de um lado e $c_L$ do outro. O padrão ganha quando

$$ x > 1 - \frac{c_L}{c_P}. $$

Com números inventados, 40 minutos para o padrão e 10 para a da casa, o padrão só compensa se mais de **75%** das leitoras já o conhecem. Se a da casa for mal feita e custar 30, o padrão já vence quando a fração passa de 25%.

A desigualdade ensina três coisas. A pergunta certa não é "é padrão?", e sim "quantas das **nossas leitoras** já sabem?". Contar quem desenha dá a resposta errada, porque quase todos sabem. E a conta muda de lado com o público: o mesmo padrão pode vencer no documento da engenharia e perder no cartaz da operação.

O modelo deixa de fora dois custos a favor do padrão. Ferramentas já o desenham. E a pessoa que sai da empresa leva o aprendizado. Também deixa de fora um custo contra: o padrão grande traz dezenas de símbolos, e alguém sempre usa um que ninguém mais na sala conhece.

## Ícone de produto: três problemas, um deles invisível
A primeira passada recusou os ícones do fornecedor porque dizem a marca, e não a função. Há mais dois problemas.

**O ícone ajuda menos quem lê em outra língua.** Em um experimento com diagramas de dados, figuras icônicas melhoraram o entendimento do domínio. O ganho foi menor entre participantes que tinham o inglês como segunda língua [@masri2008]. É o contrário do que se espera de uma figura "sem idioma". Se a sua equipe é de vários países, teste com ela.

**O ícone envelhece por decisão alheia.** O fornecedor muda o logotipo, o nome do produto ou o desenho do pacote. A figura da parede passa a ter símbolos de duas épocas, e a leitora procura a diferença entre eles. É redundância criada de fora.

Quando usar, então? Como segundo canal, ao lado do tipo escrito, em figuras cujo assunto **é** o produto: uma implantação, uma fatura, um plano de migração entre fornecedores.

## A teoria inteira supõe que a pessoa enxerga
Todos os nove princípios falam de aparência. Para quem usa leitor de tela, um diagrama com distância 3 entre todos os símbolos vale o mesmo que uma folha em branco. O critério de cor do WCAG pede outro sinal **visual** junto, e o próprio texto avisa que outras formas de percepção são tratadas em outro lugar [@wcag141].

Nuno Guerreiro, Vasco Amaral e Miguel Goulão, da Universidade Nova de Lisboa, traduziram os princípios para o **som**. Propuseram um som curto para cada elemento de um diagrama de classes, com as mesmas exigências: um som, um significado, sons bem diferentes entre si. Com 31 participantes, quase todos os sons propostos foram preferidos aos da comparação [@guerreiro2023, p. 9]. É preferência, e não desempenho, e o público do teste não era de pessoas cegas. O trabalho vale por mostrar que o acordo de um para um não é uma ideia visual.

O conserto barato não exige som nenhum. A mesma informação em lista resolve: "Oficina, serviço. Pedidos, fila. A Oficina envia pedidos para a fila." Se você não consegue escrever a lista a partir da figura, a figura está incompleta para todo mundo.

## A notação que você não escolheu também decide por você
Quem define os símbolos define o que pode ser dito sem esforço. BPMN, uma notação de processos muito usada em empresas, foi criada para conversar com pessoas de negócio. Caire e colegas afirmam que nenhuma delas participou do desenho dos símbolos, nem de testes antes do lançamento [@caire2013, p. 2].

Repare no que falta nas notações comuns de arquitetura. Há símbolo para serviço, banco e fila. Raramente há para "isto depende de uma pessoa só", "isto custa caro" ou "ninguém sabe quem cuida disto". A falta de símbolo não é neutra: ela empurra o assunto para fora da conversa. Quando uma equipe cria um contorno pontilhado para "sem dono", os serviços sem dono começam a aparecer nas reuniões. Uma legenda é uma lista do que o grupo aceita ver.

# agora
## Exercícios, da conferência à demonstração
::: exercicio 1. Ache as quatro falhas
Uma legenda traz: retângulo azul, serviço; retângulo azul-claro, serviço antigo; nuvem, sem explicação; seta cheia, chamada; seta grossa, chamada. No desenho há também uma seta tracejada que não está na legenda e três serviços de outra empresa desenhados como os demais. Classifique cada problema.
:::

::: solucao
Seta cheia e seta grossa para chamada: **redundância**. Nuvem sem explicação: **excesso**. Serviço de outra empresa sem marca própria: **falta**. Seta tracejada: tem um significado que a legenda não registra, e por enquanto é **excesso** para quem lê. Azul e azul-claro têm significados diferentes, e o acordo está certo. O problema deles é outro: distância 1, e em um canal que some em cinza. Não há sobrecarga escrita. Ela aparece no uso, porque o retângulo azul vale por "serviço nosso" e "serviço dos outros": é o mesmo defeito da falta, visto pelo lado do símbolo.
:::

::: exercicio 2. Calcule a distância
Quatro símbolos: A (caixa, azul, cheia, "API"), B (caixa, azul, tracejada, "API externa"), C (oval, azul, cheia, "tarefa"), D (caixa, cinza, cheia, "API"). Os canais são forma, cor, linha e texto. Qual é a menor distância? Que perda de um canal confunde quais símbolos?
:::

::: solucao
A-B: linha e texto, 2. A-C: forma e texto, 2. A-D: só cor, **1**. B-C: forma, linha e texto, 3. B-D: cor, linha e texto, 3. C-D: forma, cor e texto, 3. A menor é 1. Só a perda da **cor** confunde alguém: A e D. O conserto mais barato é no texto: se D é uma API desativada, escreva "API desativada".
:::

::: exercicio 3. Quantos cabem?
Você tem cinco formas, quatro cores e três tipos de linha. Quantos símbolos cabem, no máximo, com distância 2? E com distância 3? E se acrescentar uma sexta forma?
:::

::: solucao
Ordene as opções: 3, 4, 5. Com $d = 2$, o teto é o produto dos dois menores: $3 \times 4 = 12$. Com $d = 3$, só o menor: 3. A sexta forma não muda nada, porque a forma já é o canal mais rico, e é ele que sai da conta. Um quarto tipo de linha sobe o teto de 12 para 16. Invista no canal pobre.
:::

::: exercicio 4. A nota de transparência
Vinte pessoas veem um símbolo de "risco" e escolhem entre cinco significados. As contagens são: risco 6, atenção 9, erro 3, parada 2, novidade 0. Calcule o acerto e a nota $T$. O que você faz?
:::

::: solucao
O acerto é 30%, acima do acaso de 20%. O esperado ao acaso é $20/5 = 4$. A mais escolhida é "atenção", com 9, e não é a certa: $T = -(9-4)/(20-4) = -0{,}31$. O acerto acima do acaso engana. A maioria relativa aprendeu outra coisa. Antes de trocar o desenho, pergunte se "risco" e "atenção" precisam mesmo ser dois significados. Muitas vezes a falha está na lista de significados, e não no símbolo.
:::

::: exercicio 5. Leia o resultado com calma
Um relatório interno diz: "com a nova notação, o acerto subiu de 70% para 82%; portanto a notação é melhor". Foram 20 pessoas na antiga e 22 na nova, em semanas diferentes, e a segunda turma já tinha visto a primeira versão. Aponte três problemas e proponha um teste melhor.
:::

::: solucao
**Ordem:** a segunda turma já conhecia o sistema, e o ganho pode ser prática. **Tamanho:** 14 acertos em 20 contra 18 em 22. Se a chance real fosse igual, uma diferença desse tamanho seria comum. O erro padrão da diferença é $\sqrt{0{,}7 \times 0{,}3/20 + 0{,}82 \times 0{,}18/22} \approx 0{,}13$, maior que os 0,12 observados. **Medida:** não se sabe o que era "acerto", nem se as perguntas favoreciam a notação nova. Teste melhor: cada pessoa vê as duas notações, com sistemas diferentes e ordem sorteada, e as perguntas são escritas por quem não desenhou nenhuma.
:::

::: exercicio 6. Demonstre: a palavra escrita protege tudo
Uma notação tem $N$ símbolos, todos diferentes em pelo menos um canal visual. Mostre que, se cada símbolo levar escrito o nome do seu tipo, e os nomes forem todos diferentes, a nova notação resiste à perda de qualquer canal. Quando essa garantia falha na vida real?
:::

::: solucao
Acrescente o canal "texto". Dois símbolos quaisquer já diferiam em pelo menos um canal visual, e agora diferem também no texto. A distância passa a ser pelo menos 2, e o teorema garante a resistência à perda de um canal.

Na vida real a prova depende de uma palavra: **perda de um canal**. A miniatura no celular perde o texto e as linhas finas juntos. São dois canais, e a garantia não cobre. Falha também se o nome estiver em uma sigla que a pessoa não conhece: o texto está lá, e para ela não é um canal.
:::

::: exercicio 7. Demonstre: o teto pode ser atingido
Mostre que, com três canais de $q$ opções cada um, existem $q^2$ símbolos com distância 2. Conclua que o teto do teorema é exato nesse caso.
:::

::: solucao
Numere as opções de cada canal de 0 a $q-1$. Para cada par $(a, b)$, crie o símbolo $(a, b, c)$ com $c = (a + b) \bmod q$. São $q^2$ símbolos. Tome dois deles, vindos de pares diferentes. Se diferem em $a$ e em $b$, a distância já é 2. Se têm o mesmo $a$ e $b \ne b'$, então $c \ne c'$, porque $c - c' = b - b'$ não é múltiplo de $q$. A distância é 2. O caso do mesmo $b$ é igual.

O teto do teorema, com $n = 3$ e $d = 2$, é $q \times q = q^2$. Foi atingido. O terceiro canal funciona como dígito verificador, a mesma ideia do último número de um CPF ou de um código de barras.
:::

::: exercicio 8. Uma seta, duas verdades
Um diagrama mostra "Portal → Cadastro" sem rótulo. A equipe do Portal diz que a seta está certa, porque o Portal chama o Cadastro. A de dados diz que está invertida, porque a informação vem do Cadastro. Uma auditora pergunta: "se o Cadastro parar, o Portal para?". Escreva a legenda e o rótulo que resolvem, e diga o que ainda fica sem resposta.
:::

::: solucao
Legenda: "a seta sai de quem inicia a chamada". Rótulo: "consulta dados da pessoa associada". Agora as duas equipes leem o mesmo: o Portal começa, e o dado volta na resposta.

A pergunta da auditora continua aberta. Dependência **não** decorre da chamada. O Portal pode guardar uma cópia e seguir por horas sem o Cadastro. Acrescente ao rótulo o que acontece na falha, "usa cópia de até 24 horas", ou faça outra figura só de dependências. A solução perde pontos se afirmar que a seta já responde à auditora.
:::

## Um caso de qualificação: a notação da rede de cooperativas
A Cooperativa Raiz Forte, fictícia, junta cinco cooperativas agrícolas. Cada uma tem os seus diagramas de sistemas. A diretoria quer **uma** notação para todas até o fim do semestre. Os dados são inventados.

| Fato | Valor |
|---|---|
| Pessoas que desenham diagramas | 14 |
| Pessoas que só leem | 160, das quais 40 trocam a cada ano |
| Notações em uso | três com UML adaptado, uma própria, uma sem legenda |
| Losango | "decisão" em três cooperativas, "sistema externo" em uma |
| Onde se leem | celular no campo, papel em cinza no escritório |
| Teste do pacote de ícones do fornecedor, 12 leitoras | 78% de acerto em quem já usa o produto, 31% em quem não usa |
| Opinião das 14 que desenham | 11 preferem manter UML |

Três propostas estão na mesa. **A:** UML para todas, porque é padrão. **B:** o pacote de ícones do fornecedor. **C:** uma notação pequena, feita com leitoras, com quatro formas e o tipo escrito. **Escreva uma recomendação de até uma página, com plano de troca.**

::: solucao
**Resposta defensável 1: a proposta C.** Há 160 pessoas que leem e 14 que desenham, e um quarto das leitoras é novo a cada ano. É a situação em que símbolos fáceis de adivinhar rendem mais. Forma e texto sobrevivem ao papel cinza. O custo recai sobre as 14, e a recomendação precisa dizer isso e oferecer um modelo pronto.

**Resposta defensável 2: um UML reduzido com texto.** Usar três ou quatro símbolos de UML, sempre com o tipo escrito e com legenda na folha. Aproveita o que 11 das 14 já sabem e a documentação existente. A fraqueza é que nada mostra que as leitoras entendem esses símbolos. Quem escolher este caminho deve propor o teste de adivinhar antes de fechar.

**A proposta B não se sustenta.** O teste mostra 31% entre quem não usa o produto. Em celular pequeno, ícones detalhados perdem a forma.

**O losango é o ponto crítico**, e decide a nota. Ele já tem dois sentidos. Dar a ele um sentido único **mantendo o símbolo** repete a pulseira amarela: durante meses, alguém de uma cooperativa lerá "decisão" onde a outra escreveu "sistema externo". Aposente o losango por um período e crie outro símbolo para os dois sentidos.

**Critérios de correção (10 pontos).** Decide a partir de quem lê, e não de quem desenha (2). Trata o losango e propõe aposentadoria com prazo (2). Usa a restrição de cinza e celular para escolher canais (1). Diz quem paga o custo e como será ajudado (1). Propõe teste com leitoras antes da adoção (2). Tem plano para os diagramas antigos: converter os mais lidos, marcar os demais com a data e a notação (1). Diz o que faria mudar de ideia (1). Perde 3 pontos quem justifica UML **só** por ser padrão, sem perguntar quem lê.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Acrescentar o tipo escrito e uma frase de motivo na legenda reduz os erros de quem lê um diagrama de contêineres pela primeira vez?

**Por que interessa.** O efeito da frase de motivo vem de um estudo, com uma linguagem de requisitos e estudantes [@caire2013]. Não encontramos, nesta busca, uma repetição com diagramas de arquitetura.

**Método.** Quatro versões do mesmo diagrama fictício: com e sem tipo escrito, com e sem motivo na legenda. Cada pessoa vê uma só, por sorteio. Perguntas de identificação e perguntas de raciocínio, separadas, porque Figl e colegas mostram que símbolos podem ajudar em umas e não em outras.

**Dado.** Acerto e tempo por tipo de pergunta. Experiência com diagramas. Uma segunda medida depois de duas semanas, sem a legenda, para separar entender de lembrar.

**Quantas pessoas.** O efeito da frase de motivo no estudo original foi grande. Efeitos de primeira medida costumam encolher na repetição. Planeje para um efeito médio, de 0,5 desvio: cerca de 64 pessoas em cada lado de uma comparação simples, com 80% de chance de detectar.

**Ameaças à validade.** Estudantes podem não representar quem trabalha. Uma notação inventada favorece as condições com ajuda. A segunda medida perde gente pelo caminho, e quem some pode ser quem mais errou.

# lembrar
## O que está provado, o que foi medido e o que é conselho
| Afirmação | Tipo | Apoio |
|---|---|---|
| Duas diferenças resistem à perda de qualquer canal | Provado, no modelo | Teorema das falhas |
| O número de símbolos seguros tem teto | Provado, no modelo | Teorema do teto |
| Símbolos distintos ajudam a compreender | Medido, efeito pequeno | [@figl2013; @figl2013b] |
| Símbolos feitos por leigos são mais adivinhados | Medido, efeito grande, estudantes | [@caire2013] |
| Explicar o motivo do símbolo ajuda a lembrar | Medido, um estudo | [@caire2013] |
| Cor acelera a busca | Medido, 95 pessoas | [@elahmar2018] |
| Figura sem palavra depende de cultura e treino | Medido, na saúde | [@barros2014; @hermans2011] |
| Notação melhor acelera quem desenha | Não apareceu | [@elattar2022] |
| Seis ou sete tipos no máximo | Conselho | Sinal de alerta, e não limite da mente |

"Um símbolo, um significado" é o único item que todos os autores lidos aqui defendem. Os outros têm condições.

## Perguntas em aberto e como investigar cada uma
::: aberto Quanta diferença é suficiente?
**Pergunta.** Que tamanho de diferença, em cada canal, faz dois símbolos serem distinguidos na primeira olhada? **Situação.** A teoria pede símbolos claramente distintos e não dá medida. Os levantamentos apontam essa falta de definição como o principal obstáculo [@vanderlinden2019; @koschmider2018]. **Como investigar.** Pares de símbolos com diferenças graduadas, exibição breve, muitas repetições por pessoa. **Ameaça.** Resultado de laboratório, com tela perfeita, pode não valer na parede.
:::

::: aberto Os princípios somam ou brigam?
**Pergunta.** Quando dois princípios se chocam, qual deve ceder? **Situação.** Os estudos lidos testam um ou dois por vez. **Como investigar.** Experimento em que cada princípio é ligado e desligado em combinação com os outros. **O que mudaria.** Se um deles dominasse, a lista de nove viraria uma lista curta com prioridade. **Ameaça.** Cada notação realiza os princípios de um jeito, e o resultado pode ser da notação.
:::

::: aberto As máquinas leem os nossos símbolos?
**Pergunta.** Um diagrama bom para pessoas é bom para modelos de linguagem que leem imagens? **Situação.** Um estudo de 2026 inverteu setas em diagramas UML mantendo os nomes das classes. O acerto sobre a direção caiu cerca de 33%, em média, em oito modelos abertos: eles respondiam pelo que os nomes sugeriam, e não pelo que a seta mostrava. Uma ligação a mais na figura piorou o resultado em cerca de 12% [@cheng2026, p. 2]. **Como investigar.** Mesmos pares, com e sem o verbo escrito na seta. **O que mudaria.** Se o verbo resolver, o texto redundante passa a servir a três leitoras: a que vê, a que ouve e a máquina.
:::

## Uma legenda pronta para adaptar
Copie, apague o que não usar e ponha na mesma folha do desenho. Os exemplos são da oficina fictícia.

| Pergunta | Canal | Opções | Por quê |
|---|---|---|---|
| Que tipo de coisa é? | Forma, com o tipo escrito | Caixa: serviço. Barra: fila. Cilindro: banco | Uma forma por tipo, reconhecível em cinza |
| De quem é? | Contorno | Cheio: nosso. Duplo: de outra empresa | O contorno resiste à cópia |
| Quem começa a conversa? | Ponta da seta | Sai de quem chama | Uma leitura só para a seta |
| Espera a resposta? | Traço da seta | Cheio: espera. Tracejado: não espera | O corte lembra a espera que não há |
| O que é livre? | Tamanho e posição | Não significam nada nesta figura | Evita leitura de poder onde não há |

Depois confira em voz alta: nenhum canal responde a duas perguntas, nenhuma pergunta usa dois canais sem dizer, e nada na folha ficou de fora da tabela.

## O que faria esta aula mudar de conselho
Um experimento com diagramas de arquitetura em que o tipo escrito **atrapalhasse** a leitura, por ocupar espaço e poluir. É possível em figuras densas, e não encontramos o teste. Mudaríamos o conselho de "sempre" para "até tantas caixas".

Uma repetição do estudo de Caire com profissionais, em que os símbolos dos especialistas ganhassem. O desenho feito com leigos passaria a valer só para públicos leigos.

E um acompanhamento de um ano em uma empresa que trocou de notação, medindo erros reais de entendimento. Nenhum dos estudos lidos aqui observa o trabalho por tanto tempo. Se nada mudasse, a conclusão honesta seria que a conversa em volta do desenho importa mais que o desenho.

## Para a segunda-feira
- **Leia só a coluna dos símbolos da legenda.** Procure repetição. Leva um minuto.
- **Tire a cor.** Imprima em cinza ou use o filtro da tela. Quais pares viraram um só?
- **Escreva o tipo em cada caixa.** É a segunda diferença mais barata que existe.
- **Acrescente a coluna "por quê"** à legenda.
- **Mostre a uma pessoa de fora, sem legenda.** Troque primeiro o símbolo que ela errou com certeza.
- **Vai mudar o sentido de um símbolo?** Aposente-o por um tempo antes de reusar.
- **Crie um símbolo para o que ninguém quer ver:** serviço sem dono, dependência de uma pessoa, custo alto.

E quando não se preocupar? Em um rabisco entre duas pessoas que estão na mesma conversa. O acordo ali é falado, dura dez minutos e se corrige na hora. A notação passa a importar quando o desenho vai ser lido por alguém que não estava na sala.
