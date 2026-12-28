# ideia
## Bom para quê é a parte da pergunta que costuma sumir
A primeira passada perguntou se o indicador é bom. Falta um pedaço dessa frase. Um número pode ser bom para a equipe de rua e inútil para a moradora, bom para o relatório do ano e péssimo para o plano de amanhã.

Erica Barbazza, Niek Klazinga e Dionne Kringos, da Universidade de Amsterdã, foram atrás do que quer dizer um indicador "acionável". Leram a literatura e entrevistaram 16 especialistas de oito países e 16 pessoas que usam indicadores de saúde no trabalho, em sete países. Saíram com duas perguntas em vez de uma. O indicador **serve ao propósito**, isto é, a uma decisão que alguém precisa tomar? E ele **serve ao uso**, isto é, chega à pessoa certa, no momento certo, em forma que ela entende? [@barbazza2021]

O exemplo delas ajuda. Quem receita antibiótico em um posto precisa olhar a própria prática a cada três meses. Quem paga o serviço quer saber, uma vez por ano, se as diretrizes foram seguidas. Quem faz a política pública quer o volume por 100 mil habitantes, comparado com outros países. O assunto é o mesmo, e nenhum dos três números substitui o outro [@barbazza2021].

::: definicao Bom indicador, nesta aula
Uma medida é um **bom indicador para uma pessoa e uma decisão** quando a pessoa, ao vê-la mudar, tem motivo para trocar de ação, e a troca tende a melhorar o que importa. Tire a pessoa ou a decisão, e a palavra "bom" fica sem sentido.
:::

A definição é da aula. Ela põe a decisão no centro porque, como se verá em uma conta mais adiante, é da decisão que vem todo o valor do número. O que diferencia uma métrica qualquer de um indicador-chave é assunto de [aula:kpi]; aqui o candidato já está na mesa e alguém precisa dizer sim ou não.

## As listas de critérios têm autoria, data e um motivo
Quem procura "critérios de um bom indicador" acha dezenas de listas parecidas. Elas não nasceram juntas nem respondem à mesma pergunta.

**A lista dos objetivos.** Uma das mais repetidas é a sigla SMART, em geral aberta como específico, mensurável, alcançável, relevante e com prazo. Sergei Kaganski, em tese de doutorado na Universidade de Tecnologia de Tallinn, lembra que a proposta de Doran, de 1981, era um jeito de escrever **objetivos**. Outros autores a esticaram até SMARTER e passaram a usá-la também em indicadores [@kaganski2018, p. 31]. A mudança deixou rastro. "Alcançável" faz sentido para uma meta. Para uma medida, não quer dizer nada: um termômetro não é alcançável.

**A lista da fábrica.** Andy Neely e colegas, de Cambridge, partiram de outro incômodo. Medidas mal desenhadas levam pessoas a agir mal, muitas vezes por causa da forma de calcular. A resposta deles foi uma ficha que obriga a escrever o propósito, a fonte e outros itens de cada medida, e que serve tanto para criar medidas quanto para auditar as que já existem [@neely1997].

**A lista da política social brasileira.** Paulo Jannuzzi publicou em 2005, na Revista do Serviço Público, um quadro com 12 propriedades. Entre elas estão relevância, validade, confiabilidade, cobertura, sensibilidade, especificidade, transparência, facilidade de comunicar, periodicidade e comparabilidade ao longo do tempo [@jannuzzi2005, p. 139-142]. O autor avisa que quase nenhum indicador tem todas, e que elas brigam entre si: o mais válido nem sempre é o mais confiável, nem o mais sensível, nem o que se consegue obter no lugar e no prazo de que se precisa [@jannuzzi2005, p. 142-143].

**A lista da saúde.** Peter Jones e colegas reuniram as ferramentas que já existiam para avaliar indicadores de saúde. Acharam 12, com 14 atributos na mediana e entre 8 e 17. Juntaram tudo em 23 atributos, e um painel de 16 especialistas considerou todos de moderada a extremamente importantes [@jones2014].

**A lista do software.** Cem Kaner e Walter Bond, em 2004, propuseram dez perguntas a fazer a qualquer métrica de engenharia de software. Começam por propósito e alcance e terminam por esta: que efeitos colaterais se podem prever quando alguém passar a usar este número? [@kaner2004, p. 4-6]

| Lista | Nasceu para | O que ela tem de próprio |
|---|---|---|
| SMART | Escrever objetivos | Prazo e possibilidade de alcançar |
| Ficha de Neely | Fábricas, desenho de medidas | A fórmula e o comportamento que ela provoca |
| Jannuzzi | Programas sociais no Brasil | Cobertura e recorte por grupo de pessoas |
| Jones | Qualidade em saúde | Um painel que avaliou cada atributo |
| Kaner e Bond | Engenharia de software | A pergunta "como sabemos que mede isto?" |
| Barbazza | Uso de indicadores de saúde | Quem usa, em que contexto, com que apoio |

A diferença entre as listas tem uma leitura útil. Cada área colocou no papel aquilo que já lhe tinha dado problema.

## O que os cinco critérios da aula cobrem e o que deixam de fora
Os cinco critérios da primeira passada são uma síntese do curso. Vale confrontá-los com as listas acima, para que ninguém os trate como norma.

| Critério da aula | Parente nas listas | O que fica escondido |
|---|---|---|
| Relevante | Relevância; medir o que importa | Validade: o número representa mesmo aquilo? |
| Controlável | Alinhamento de responsabilidade | O que fazer com a parte que não se controla |
| Sensível | Sensibilidade à mudança | Confiabilidade: muda também sozinho? |
| Acionável | Possibilidade de agir | Quem decide, com que autoridade e recurso |
| Com dono | Responsabilidade | O poder de quem responde |

Quatro ausências são sérias, e a aula vai tratar delas uma a uma: **validade**, **confiabilidade**, **cobertura** (quem não aparece no dado) e **custo de medir**. Uma quinta, o que as pessoas fazem quando o número passa a valer prêmio ou castigo, pertence a [aula:goodhart].

Por que não usar logo 23 atributos? Porque lista longa também custa. No estudo de Jones, especialistas em emergência avaliaram seis candidatos com a ferramenta completa e levaram 190 minutos na mediana. Pelo julgamento direto, levavam 17,5. A ordem dos candidatos mudou depois da ferramenta [@jones2014]. O estudo mostra que o trabalho extra altera o resultado. Não mostra que a ordem nova era melhor, e só quatro pessoas participaram dessa parte. Uma saída da aula: passe todos os candidatos pelos cinco critérios e leve à análise longa só o que ficou de pé.

## "Relevante" guarda duas perguntas, e a segunda é a mais difícil
Um indicador pode tratar de um assunto importante e mesmo assim medir outra coisa. A primeira parte é a **relevância**: o tema importa? A segunda é a **validade**: este número representa o tema?

Jannuzzi dá o exemplo da fome. A proporção de pessoas com renda muito baixa é usada para acompanhá-la. O peso das crianças ao nascer ou a comida que a família de fato consome estão mais perto do que se quer saber. São também mais caros e demorados de levantar, e por isso a renda ganha o lugar no acompanhamento de todo mês [@jannuzzi2005, p. 139-140]. Relevância igual, validade diferente, e um motivo honesto para escolher a segunda opção. O erro é esquecer que se escolheu a segunda opção.

Abigail Jacobs e Hanna Wallach organizaram o problema com uma ideia das ciências sociais. O que nos interessa costuma ser um **construto**, uma coisa que ninguém vê diretamente: qualidade, segurança, satisfação, saúde. O indicador é uma **operacionalização**, um caminho do construto até algo que se conta. Esse caminho sempre inclui suposições, e muitos danos atribuídos a sistemas de decisão nascem da distância entre as duas pontas [@jacobs2021, p. 1-2]. Elas acrescentam um aviso: alguns construtos são disputados. Quando duas pessoas discordam do que é "bom atendimento", a conta não resolve, porque a briga é sobre valores e precisa ser tratada como tal [@jacobs2021, p. 2].

Kaner e Bond fazem o teste com uma métrica que parece direta: o tempo médio até a falha de um programa. A média mistura quem usa todo dia com quem usa de vez em quando. O tempo pode ser de relógio ou de uso. "Falha" pode ser uma tela travada ou uma mensagem confusa. Depois de abrir cada palavra, eles concluem que quase nada em software é medido diretamente e que toda métrica precisa ser validada, inclusive a que parece dispensar [@kaner2004, p. 2-4].

Aplique a Lago Claro. "Consertos em 48 horas" cuida da rapidez. O construto que interessa a Joana, moradora, talvez seja "andar à noite sem medo". A pesquisa sobre iluminação mostra por que a distância conta. Na Filadélfia, a troca de 34.374 luminárias por outras mais claras veio acompanhada de 15% menos crimes de rua à noite nos primeiros dez meses. A instalação não foi sorteada, o que enfraquece a conclusão de causa, e o texto diz isso [@macdonald2025]. O mesmo artigo relata um estudo anterior, com cerca de 300 mil lâmpadas apagadas em outra cidade: a rua escura não concentrava o problema, que se espalhava para as ruas vizinhas [@macdonald2025]. Quem olha só o endereço do poste perde o efeito na esquina seguinte.

## O que entra, o que se faz ou o que resulta
Antes de comparar candidatos, vale saber de que família cada um é. A divisão mais usada na saúde separa **estrutura** (o que existe: equipes, veículos, estoque), **processo** (o que se faz: visitas, prazos, conferências) e **resultado** (o que muda para as pessoas). Na revisão de Schang e colegas, 68% dos estudos usavam essas três famílias [@schang2021].

| Família | Exemplo em Lago Claro | Ganha em | Perde em |
|---|---|---|---|
| Estrutura | Lâmpadas em estoque | Controle: a compra depende do setor | Relevância: estoque cheio não acende rua |
| Processo | Consertos em 48 horas | Ação: a rota muda na segunda | Validade: rapidez não é segurança |
| Resultado | Pessoas que andam à noite no bairro | Relevância: é o que se quer | Controle e tempo: muda devagar, por muitas causas |

A tabela explica uma frustração comum. Quem procura um indicador ótimo nos cinco critérios procura algo que as famílias não oferecem: o que está perto da equipe costuma estar longe da moradora, e o contrário. A saída é usar o de processo para agir toda semana e o de resultado, poucas vezes por ano, para conferir se agir assim está servindo.

As autorias da revisão fazem um alerta que quase ninguém segue. As três famílias dizem **de que tipo** é a medida, e não **de que assunto** ela trata. Um painel com estrutura, processo e resultado pode falar só de rapidez, três vezes [@schang2021].

## "Controlável" é uma regra de justiça, e a economia discorda dela
A contabilidade gerencial ensina o **princípio da controlabilidade**: a pessoa deve ser avaliada pelo que controla. A ideia parece puro bom senso e tem um rival respeitável.

Em 1979, Bengt Holmström estudou um contrato em que uma parte age e a outra não consegue ver o esforço. Ele derivou a condição necessária e suficiente para que uma informação imperfeita melhore um contrato baseado só no resultado [@holmstrom1979]. A tradução que ficou na área é a de que vale usar um sinal quando ele **informa** sobre a ação de alguém, mesmo que a pessoa não controle o sinal. O exemplo da aula: a chuva não é controlada por ninguém em Lago Claro. Se chove em toda a região e a cidade vizinha manteve 80%, a queda de Lago Claro para 60% conta uma história. Se a vizinha caiu para 58%, conta outra. O número da vizinha é incontrolável e muito informativo.

A tese econômica também tem limite. Pierre Chaigneau, Alex Edmans e Daniel Gottlieb mostraram que um sinal pode informar sobre o esforço e, ainda assim, não valer nada para o contrato quando o pagamento não pode cair abaixo de zero: a má notícia chega e não há mais o que tirar [@chaigneau2014].

Cada tradição tem razão no seu terreno, e a divisão ajuda a decidir:

- **Para julgar ou pagar alguém**, a parte incontrolável precisa ser tratada, seja retirando, seja comparando com quem passou pelo mesmo.
- **Para decidir o que fazer**, o indicador pode depender de muita coisa que a equipe não controla, desde que ela tenha uma resposta. A previsão do tempo é o caso puro: ninguém a controla, e todo mundo muda de roupa por causa dela.

Por isso o zero de "controlável" para Lago Claro derruba a satisfação geral do **painel da equipe de rua**. Ele não a derruba do gabinete.

## "Sensível" quer dizer três coisas
A palavra é usada em três sentidos, e cada um pede uma prova própria.

1. **Reage à causa certa.** Se o serviço melhora, o número se mexe? É a sensibilidade de Jannuzzi, que ele põe ao lado da especificidade: mexer com a ação do programa e não com qualquer outra coisa [@jannuzzi2005, p. 141].
2. **Reage a tempo.** O sinal chega enquanto ainda há o que fazer? Um número anual pode ser válido e chegar tarde.
3. **Reage acima do próprio ruído.** Quanto ele balança quando nada mudou? Esse balanço decide se uma queda de 5 pontos pode ser vista. Como ler essas oscilações é o tema de [aula:lermetrica]; aqui interessa **escolher** um número que não esteja condenado a balançar.

A nota 2 de "consertos em 48 horas" em sensibilidade foi dada pelo segundo sentido. A parte **Agora você** da primeira passada mostrou que, pelo terceiro, o número semanal é fraco. O critério tinha um nome só para dois exames, e o candidato passou em um deles.

## Somar notas ou dar poder de veto ao zero: duas escolas
A regra do setor de Edson tem nome na teoria da decisão. Uma regra **compensatória** deixa a nota alta cobrir a baixa. Uma regra **conjuntiva** exige um mínimo em cada critério. A primeira é a soma; a segunda é o zero que barra.

A escola compensatória tem trabalho sério. Kaganski pediu a 10 especialistas de produção que comparassem, dois a dois, os critérios SMARTER e 13 indicadores de fábrica. Com esses julgamentos calculou pesos, e a nota final de cada indicador é a soma do que ele ganhou em cada critério. Relevante ficou com o maior peso, 0,227. O primeiro colocado foi o tempo real de produção [@kaganski2018, p. 33-37]. O método organiza a conversa e deixa os pesos à vista. Tem também uma rachadura que a própria tese registra: os julgamentos dos especialistas sobre os critérios passaram do limite usual de coerência, 0,133 para um máximo de 0,10, e foram aceitos por estarem perto [@kaganski2018, p. 35].

O problema de fundo é outro. Naquela soma, um indicador pode ficar entre os primeiros com nota quase nula em "relevante", desde que brilhe no resto. Para escolher entre bons candidatos, isso é aceitável. Para decidir o que entra no painel, não é. A parte **Veja acontecer** mostra, com uma conta, por que certos critérios se comportam como fatores de uma multiplicação e não como parcelas de uma soma. Quando pesos ajudam de verdade é assunto de [aula:ponderar].

# imagine
## O cartaz acerta no incômodo e esconde duas ruas
**Onde acerta.** O cartaz dos 9.000 chamados é verdadeiro e não ajuda. Essa combinação é a mais difícil de recusar em uma reunião, porque ninguém consegue acusar o número de mentir.

**Onde engana.** A imagem sugere que existe um número certo para todo mundo, e que a prefeitura escolheu mal. Edson, Raí, Joana e Inês tomam decisões diferentes. É provável que nenhum número único sirva aos quatro. A pergunta "qual é o melhor indicador?" às vezes tem como resposta "de quem?".

**O que esconde.** O cartaz conta quem telefonou. Existe a rua em que a lâmpada queimou e ninguém ligou: porque ninguém sabia o número, porque da última vez não adiantou, porque a pessoa trabalha à noite e dorme de dia. Essa rua não entra nos 9.000, nem nos 50% em 48 horas, nem em indicador algum que parta do chamado. A parte **Quebre de propósito** volta a ela com dados.

# preveja
## Quem escolhe no olho escolhe rápido e muda de ideia quando escreve
Na primeira passada, a pergunta era se uma diferença de um ponto separava alguma coisa. Muita gente responde que os dois passam. Faz sentido: 7 e 8 são notas próximas. O engano está em achar que a nota traz a informação que importa.

O estudo de Jones e colegas testou algo parecido com profissionais. Quatro especialistas em emergência ordenaram seis indicadores de duas formas, pela impressão geral e com a ferramenta de 23 atributos. As ordens saíram diferentes [@jones2014]. É pouca gente para generalizar, e o resumo não diz qual ordem funcionou melhor depois. O que se aproveita é modesto: a impressão geral e o exame por partes são instrumentos diferentes, e a equipe que usa só o primeiro não fica sabendo que discordaria de si mesma.

## Três atalhos que levam ao indicador errado
**O número já existe.** Ziad Obermeyer e colegas observaram que o custo do atendimento é bem medido e está pronto nos registros do convênio, enquanto saúde é difícil de resumir em uma variável [@obermeyer2019, p. 451]. O atalho é trocar o que se quer saber pelo que já está na tabela. O caso inteiro aparece adiante, e a troca saiu cara para pessoas doentes.

**O número é grande.** Nove mil impressiona mais que 50%. Contagens que só crescem têm uma vantagem perigosa: nunca dão notícia ruim.

**O número é o que os outros usam.** Jannuzzi pede que a escolha venha da avaliação crítica das propriedades, e não da tradição de uso [@jannuzzi2005, p. 143]. Copiar de outra cidade resolve a comparação e pode errar o objetivo. Gustavo Thiel, na dissertação que construiu um sistema de indicadores para a iluminação pública de Joinville, comparou os seus com 16 achados na literatura. Treze tinham parente próximo no modelo da cidade. Três ficaram de fora, entre eles o de desenvolvimento do comércio, por não serem considerados essenciais ali [@thiel2017, p. 90-91]. O autor avisa que o modelo pronto não deve ser copiado por outro município: cada um precisa refazer o caminho [@thiel2017, p. 94].

## A previsão que vale a pena treinar
Antes de adotar um número, escreva uma frase: "se ele subir 10% no mês que vem, eu vou ____; se cair 10%, eu vou ____". Quatro resultados aparecem.

- **As duas lacunas ficam vazias.** Não é indicador para você.
- **As duas têm a mesma ação.** O número não decide nada, porque você já decidiu.
- **Só uma tem ação.** Serve como alarme. Anote o limite que o dispara.
- **Duas ações diferentes.** Há um candidato. Falta saber se o número percebe a mudança a tempo.

A segunda situação é a mais comum em reunião e a menos comentada. A próxima parte prova que ela vale zero, por melhor que seja o dado.

# rodar
## Quase metade das somas altas esconde um zero
A equipe de Lago Claro quase aprovou chamados no ano porque ele somava 7. Será que foi azar? Dá para contar. Cinco critérios, cada um com nota 0, 1 ou 2, formam 243 perfis possíveis.

```python rodar
from itertools import product


def contar(minimo):
    altos = [p for p in product((0, 1, 2), repeat=5) if sum(p) >= minimo]
    com_zero = [p for p in altos if 0 in p]
    return len(altos), len(com_zero)


for minimo in (6, 7, 8, 9):
    total, ruins = contar(minimo)
    print(f"soma >= {minimo}: {total} perfis, {ruins} com algum zero")
```

Com nota de corte 7, passam 51 perfis, e 25 deles carregam um zero. Subir o corte para 8 deixa 5. Para que a soma sozinha garanta a ausência de zeros, é preciso exigir 9 em 10. E aí a regra passa a barrar "consertos em 48 horas", que tem 8 e nenhum zero.

```svg alt="Barras por nota de corte. Soma 6 ou mais: 31 perfis sem zero e 65 com zero. Soma 7: 26 e 25. Soma 8: 16 e 5. Soma 9: 6 e nenhum" legenda="A parte tracejada são os perfis que a soma aprova apesar de um zero. Só com 9 em 10 ela some, e a essa altura quase nada passa."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Perfis que passam em cada nota de corte</text><text x="84" y="67" font-size="15" fill="#a9b7c6" text-anchor="end">soma ≥ 6</text><rect x="94.0" y="46.0" width="83.7" height="30.0" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="135.85" y="67" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">31</text><rect x="179.7" y="46.0" width="175.5" height="30.0" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="267.45" y="67" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">65</text><text x="84" y="109" font-size="15" fill="#a9b7c6" text-anchor="end">soma ≥ 7</text><rect x="94.0" y="88.0" width="70.2" height="30.0" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="129.1" y="109" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">26</text><rect x="166.2" y="88.0" width="67.5" height="30.0" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="199.95" y="109" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">25</text><text x="84" y="151" font-size="15" fill="#a9b7c6" text-anchor="end">soma ≥ 8</text><rect x="94.0" y="130.0" width="43.2" height="30.0" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="115.6" y="151" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">16</text><rect x="139.2" y="130.0" width="13.5" height="30.0" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="164.7" y="151" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">5</text><text x="84" y="193" font-size="15" fill="#a9b7c6" text-anchor="end">soma ≥ 9</text><rect x="94.0" y="172.0" width="16.2" height="30.0" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="122.2" y="193" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">6</text><rect x="60.0" y="226.0" width="22.0" height="16.0" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="90" y="240" font-size="15" fill="#e6edf3" text-anchor="start">nenhum zero</text><rect x="220.0" y="226.0" width="22.0" height="16.0" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="250" y="240" font-size="15" fill="#e6edf3" text-anchor="start">algum zero</text></svg>
```

Isso não quer dizer que metade dos indicadores reais tenha um zero escondido. Os 243 perfis não são igualmente prováveis na vida. A conta mostra uma propriedade da regra: a soma e o veto respondem a perguntas diferentes, e nenhuma nota de corte faz uma virar a outra.

## O valor de um número é o que ele muda na decisão
Por que o zero merece poder de veto? Há uma teoria para isso, a do **valor da informação**. Ela compara duas situações: decidir sem o dado e decidir com ele. A diferença entre os resultados esperados é o que o dado vale. Na saúde, a sociedade internacional de economia da saúde publicou um guia de boas práticas para esse cálculo, que confronta o valor da informação nova com o custo de obtê-la [@rothery2020].

Um exemplo inventado para Lago Claro. Em uma semana qualquer, há 20% de chance de a rota da equipe estar emperrada. Se estiver e ninguém mexer nela, a cidade perde 100 noites de rua escura. Refazer a rota custa o equivalente a 20 noites, porque tira gente do conserto, e evita 60 das 100.

- **Nunca refazer.** Perda esperada: $0{,}20 \times 100 = 20$ noites.
- **Sempre refazer.** Perda esperada: $20 + 0{,}20 \times 40 = 28$ noites.

Sem nenhum indicador, o melhor é não mexer, com perda de 20. Agora entra um indicador que acusa a rota emperrada em 80% das vezes em que ela está e dá alarme falso em 10% das outras. A chance de estar emperrada depois de um alarme é $0{,}16 / 0{,}24 \approx 67\%$, e vale a pena refazer. Sem alarme, ela cai para cerca de 5%, e vale a pena ficar quieto. A perda esperada desce para 15,2. O indicador vale 4,8 noites por semana.

O programa abaixo faz a mesma conta e zera uma coisa por vez.

```python rodar
def valor(p, perda, evita, custo, acerta, falso):
    def menor(q):
        parado = q * perda
        agir = custo + q * (1 - evita) * perda
        return min(parado, agir)

    alarme = p * acerta + (1 - p) * falso
    depois = p * acerta / alarme
    calma = p * (1 - acerta) / (1 - alarme)
    com = alarme * menor(depois) + (1 - alarme) * menor(calma)
    return round(menor(p) - com, 1)


casos = {
    "indicador do exemplo": (0.2, 100, 0.6, 20, 0.8, 0.1),
    "ninguém liga para o tema": (0.2, 0, 0.6, 20, 0.8, 0.1),
    "a ação não evita nada": (0.2, 100, 0, 20, 0.8, 0.1),
    "não distingue as semanas": (0.2, 100, 0.6, 20, 0.5, 0.5),
    "distingue muito pouco": (0.2, 100, 0.6, 20, 0.3, 0.25),
    "indicador perfeito": (0.2, 100, 0.6, 20, 1, 0),
}
for nome, c in casos.items():
    print(f"{nome}: vale {valor(*c)}")
```

Leia as linhas do meio. Tirar a relevância (perda zero), tirar a ação (nada evitado) ou tirar a sensibilidade (alarme igual nas duas situações) leva o valor a zero, ainda que o resto continue ótimo. Não há compensação. A quinta linha é a mais instrutiva: o número distingue um pouco as semanas, e mesmo assim vale zero, porque a diferença não chega a mudar a decisão.

```svg alt="Barras: indicador perfeito vale 8, o do exemplo vale 4,8 e quatro variações valem zero" legenda="Cada linha muda uma coisa só em relação à segunda. Relevância, ação e capacidade de distinguir se multiplicam: zerar uma zera o resultado."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Tire um fator e o valor inteiro some</text><text x="200" y="66" font-size="15" fill="#e6edf3" text-anchor="end">indicador perfeito</text><rect x="210.0" y="48.0" width="144.0" height="26.0" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="362" y="67" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">8</text><text x="200" y="108" font-size="15" fill="#e6edf3" text-anchor="end">do exemplo</text><rect x="210.0" y="90.0" width="86.4" height="26.0" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="304.4" y="109" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">4,8</text><text x="200" y="150" font-size="15" fill="#e6edf3" text-anchor="end">tema sem perda</text><path d="M212 132V158" stroke="#fb8b8b" stroke-width="3"/><text x="222" y="151" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">0</text><text x="200" y="192" font-size="15" fill="#e6edf3" text-anchor="end">ação que não evita</text><path d="M212 174V200" stroke="#fb8b8b" stroke-width="3"/><text x="222" y="193" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">0</text><text x="200" y="234" font-size="15" fill="#e6edf3" text-anchor="end">não distingue</text><path d="M212 216V242" stroke="#fb8b8b" stroke-width="3"/><text x="222" y="235" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">0</text><text x="200" y="276" font-size="15" fill="#e6edf3" text-anchor="end">distingue pouco</text><path d="M212 258V284" stroke="#fb8b8b" stroke-width="3"/><text x="222" y="277" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">0</text><text x="200" y="316" font-size="15" fill="#a9b7c6" text-anchor="middle">noites evitadas por semana (exemplo inventado)</text></svg>
```

::: teorema Se a melhor ação é a mesma para todo resultado, o indicador vale zero
Seja $a$ uma ação, $\theta$ a situação real e $C(a,\theta)$ o custo. Seja $s$ o resultado do indicador. Se uma mesma ação $a^*$ minimiza $E[C(a,\theta) \mid s]$ para todo resultado possível $s$, então decidir com o indicador tem o mesmo custo esperado que decidir sem ele.
:::

::: demonstracao
O custo esperado de decidir com o indicador é a média, sobre $s$, do menor custo condicional. Por hipótese, esse menor custo é sempre o de $a^*$. A média sobre $s$ de $E[C(a^*,\theta) \mid s]$ é $E[C(a^*,\theta)]$, pela lei da esperança total. Resta ver que $a^*$ também é a melhor ação sem o dado. Para qualquer outra ação $a$, vale $E[C(a,\theta) \mid s] \ge E[C(a^*,\theta) \mid s]$ em todo $s$; tirando a média, $E[C(a,\theta)] \ge E[C(a^*,\theta)]$. Os dois custos são iguais, e a diferença é zero.
:::

A demonstração usa só a média, então vale para qualquer distribuição e qualquer número de ações. Ela traduz a segunda situação da parte anterior, a das duas lacunas com a mesma ação. E dá a justificativa que faltava à regra do setor: relevância, ação e capacidade de distinguir são condições que se multiplicam. Zerou uma, zerou o produto.

"Com dono" e "controlável" entram por um caminho diferente. Eles não aparecem na fórmula; aparecem na premissa de que alguém executa a ação escolhida. Sem dono, a coluna "agir" existe no papel e nunca acontece.

::: limite O que esta teoria não enxerga
O valor aqui é o de **decidir**. Números também servem para prestar contas, dar satisfação, aprender devagar e reconhecer trabalho. Os 9.000 chamados valem zero na decisão de segunda-feira e podem valer muito em uma audiência pública. O erro é cobrar um uso com o argumento do outro.
:::

## Quando o sinal é pequeno dentro do número
Existe um modo de a relevância enganar até especialistas: o que interessa está dentro do número, e ocupa pouco espaço nele.

A mortalidade hospitalar parece o indicador mais relevante que um hospital poderia ter. Alan Girling e colegas, na Inglaterra e nos Estados Unidos, fizeram a pergunta seguinte: quanto da variação entre hospitais vem das mortes **evitáveis**? Partiram de estimativas publicadas. Seis por cento das mortes seriam evitáveis. A taxa evitável varia 40% em torno da média entre hospitais, e a total, 20%. O ajuste pela gravidade dos pacientes explica 80% da variação total [@girling2012].

O limite que eles derivam se refaz com uma linha. A parte da variância que interessa é $(\xi c_V)^2$; a que sobra depois do ajuste é $c_M^2(1-R^2)$:

$$ Q^2 \le \frac{\xi^2 c_V^2}{c_M^2 (1-R^2)} = \frac{0{,}06^2 \times 0{,}4^2}{0{,}2^2 \times 0{,}2} = 0{,}072 $$

No máximo 8% da variação do indicador, na conta deles, fala do que se quer saber. Suponha que se investigue o hospital que está entre os 2,5% piores no indicador. A chance de ele estar também entre os 2,5% piores em mortes evitáveis não passa de 9%: de cada 11 alarmes, pelo menos 10 seriam falsos [@girling2012]. A aula refez esse passo com uma distribuição normal de duas variáveis e chegou aos mesmos 9%. Se as mortes evitáveis fossem 15% do total, a chance subiria para cerca de 30%.

É um modelo, e não uma medição: os parâmetros vêm de poucos estudos, e as autorias pedem mais pesquisa sobre a proporção evitável. O raciocínio, porém, viaja bem. Pergunte de qualquer indicador grandioso: **que parte da variação dele vem do que a minha equipe faz?** Satisfação geral com a cidade, lucro da empresa e nota do aplicativo na loja costumam ter o mesmo defeito da mortalidade geral. O remédio sugerido no artigo é descer para onde a parte evitável é grande, como condições específicas e unidades menores [@girling2012].

## A reunião de escolha, em noventa minutos
A reunião de Lago Claro foi boa porque alguém fez a pergunta incômoda. Um roteiro não depende de Raí estar na sala. Os tempos são sugestão da aula.

1. **Escreva a decisão (10 min).** "Toda segunda, Raí decide a rota da semana." Sem uma frase assim, encerre a reunião e volte quando houver.
2. **Diga quem lê e o que essa pessoa pode fazer (10 min).** Se quem lê não tem autoridade para agir, o assunto é outro.
3. **Junte de três a cinco candidatos (10 min).** Inclua um que a equipe já usa e um proposto por quem recebe o serviço.
4. **Preencha as duas lacunas para cada um (15 min).** O que muda se subir, o que muda se cair.
5. **Notas em separado, depois juntas (15 min).** Cada pessoa anota sozinha. As divergências são o melhor assunto da reunião.
6. **Procure os zeros (5 min).** Quem tem zero sai ou é reescrito.
7. **Teste com dados velhos (15 min).** Calcule o número para as últimas oito semanas. Em qual delas vocês teriam agido? Teria sido bom?
8. **Escreva a ficha e a data da próxima revisão (10 min).** O modelo está na parte seguinte.

Se só houver tempo para um passo, faça o sétimo. É o único em que a realidade tem direito a voto.

# linhas
## A ficha preenchida, campo por campo
A primeira passada pediu uma ficha. Aqui está a de Lago Claro, escrita até o fim. Os campos seguem a ideia de Neely e colegas de registrar propósito, fonte e forma de cálculo [@neely1997]; o formato e os campos extras são da aula, e os dados são fictícios.

| Campo | O que Edson e Raí escreveram |
|---|---|
| Nome | Consertos em 48 horas |
| Decisão que alimenta | Escolher, toda segunda, a rota e as peças da semana |
| Quem lê e age | Raí, com autoridade para mudar a rota sem pedir licença |
| O que representa | A rapidez do conserto; não representa a segurança da rua |
| Quem entra | Todo chamado de lâmpada apagada aberto na semana anterior à passada |
| Quem fica fora | Chamado repetido do mesmo poste, contado uma vez; poste de rodovia estadual |
| Fórmula | Consertados em até 48 horas ÷ todos os que entraram |
| Início e fim | Da ligação da moradora até a luz acesa, conferida por foto |
| Fonte | Sistema de chamados; a foto vem do celular da equipe |
| Frequência | Semanal, às segundas, 8h |
| Quanto balança sozinho | De 72% a 84% nas oito semanas de teste |
| O que se faz | Abaixo de 72%: rever a rota no mesmo dia. Duas semanas seguidas: rever o estoque |
| O que olhar junto | Chamados repetidos em 30 dias; ruas sem nenhum chamado no ano |
| Dono | Raí. Substituta: Celina |
| Efeito ruim que tememos | Fechar o chamado antes de a luz acender |
| Rever em | Três meses, ou antes se o contrato de peças mudar |

Quatro campos fazem quase todo o trabalho e costumam ficar em branco: **o que não representa**, **quem fica fora**, **quanto balança** e **o efeito ruim que tememos**. O último é a décima pergunta de Kaner e Bond, a dos efeitos colaterais previsíveis [@kaner2004, p. 6]. Escrevê-lo antes sai mais barato do que descobri-lo depois.

O campo "início e fim" parece burocrático. Compare: da **ligação** até a luz, ou do **recebimento pela equipe** até a luz? Se a triagem demora um dia, os dois números descrevem cidades diferentes. O primeiro é o tempo de Joana. O segundo é o tempo de Raí.

## Da impressão à nota: uma régua que duas pessoas leem igual
A linha 1 do caso diz que 0 é "não", 1 é "em parte" e 2 é "sim". Isso ainda deixa cada pessoa com o próprio "em parte". A régua abaixo é da aula e descreve o que precisa estar na mesa para cada nota. Ela não foi validada em campo.

| Critério | 0 | 1 | 2 |
|---|---|---|---|
| Relevante | Ninguém consegue dizer que resultado ele acompanha | Trata do tema, e há dúvida se representa o resultado | Trata do tema, e alguém explicou o caminho até o resultado |
| Controlável | Nenhuma ação da equipe o moveu em dados antigos | Move, junto com causas de fora | Move, e as causas de fora são pequenas ou conhecidas |
| Sensível | Só muda depois que a decisão passou | Muda a tempo e balança quase tanto quanto a mudança procurada | Muda a tempo e acima do próprio balanço |
| Acionável | As duas lacunas ficam vazias | Uma lacuna tem ação | As duas têm ações diferentes, com nome |
| Com dono | Ninguém, ou um comitê | Uma pessoa sem autoridade, ou duas dividindo | Uma pessoa com autoridade e tempo |

Com a régua, "consertos em 48 horas" cai de 2 para 1 em sensível: o balanço normal de 72% a 84% é maior que os 5 pontos que a equipe queria perceber. A soma vai de 8 para 7 e empata com chamados no ano. O veto continua separando os dois, e a tarefa seguinte fica visível: juntar mais chamados por medição.

Peça que duas pessoas pontuem em separado. Onde divergirem, corrija a régua antes de corrigir a pessoa.

## O denominador decide mais que o numerador
A parte **Quebre de propósito** da primeira passada mostrou o mesmo caso com 80% e com 50%. A ficha acima resolve com uma escolha: só entra quem já teve chance de cumprir ou de estourar as 48 horas. Falta entender o que acontece quando alguém quer o número de **hoje**, com chamados recentes dentro.

Chame de $n$ o total de chamados abertos, $k$ os consertados no prazo, $f$ os consertados com atraso, $u$ os que já passaram de 48 horas e seguem abertos, e $a$ os que ainda estão no prazo e abertos. Então $n = k + f + u + a$.

::: teorema O que se pode afirmar hoje é uma faixa
A proporção final de consertos no prazo ficará entre $k/n$ e $(k+a)/n$. A proporção calculada só entre os prontos, $k/(k+f)$, nunca fica abaixo da calculada entre os vencidos, $k/(k+f+u)$, e é maior sempre que $k>0$ e $u>0$.
:::

::: demonstracao
Os $f$ e os $u$ já falharam, e nada muda isso. Os $a$ ainda podem dar certo ou não. No pior caso, nenhum dá: $k/n$. No melhor, todos dão: $(k+a)/n$. Para a segunda parte, os numeradores são iguais e o denominador $k+f$ é menor ou igual a $k+f+u$. Dividir o mesmo $k$ por menos dá um valor maior ou igual, e estritamente maior quando $k$ e $u$ são positivos.
:::

Nos oito chamados do exemplo, $k=4$, $f=1$, $u=3$ e $a=0$. A faixa tem um ponto só, 50%. Se chegassem mais dois chamados hoje, ela iria de 40% a 60%. Publicar "entre 40% e 60%, falta fechar dois" é honesto e cabe em uma linha.

A segunda parte do teorema tem uma consequência desagradável. Na fórmula errada, **abandonar** um chamado vencido melhora o resultado em relação a consertá-lo. Consertar com atraso soma 1 ao denominador; deixar aberto não soma nada. Ninguém em Lago Claro precisa ter má intenção para isso funcionar. O painel recompensa, em silêncio, quem deixa a rua mais antiga para depois.

## Confira a fonte antes de confiar na conta
Uma fórmula perfeita sobre um registro ruim dá um número errado com boa aparência. Três perguntas cabem em qualquer ficha.

1. **Quem digita ganha com o resultado?** Se sim, alguém de fora confere uma parte.
2. **O registro nasce do trabalho ou é preenchido depois?** O que se lembra na sexta-feira costuma ser mais arrumado do que o que aconteceu.
3. **O que acontece com o caso sem registro?** Ele some, ou aparece como "sem informação"?

Conferir não pede uma auditoria. Pede um sorteio. Se uma fração $q$ dos registros estiver errada e você sortear $m$ deles, a chance de encontrar ao menos um erro é

$$ 1 - (1-q)^m $$

Com 10% de registros errados, 22 chamados sorteados dão 90% de chance de achar pelo menos um. Com 5% de erros, são precisos 45. Raí liga para 22 moradoras e pergunta uma coisa: "a luz acendeu, e em que dia?". Duas tardes de telefone dizem se o painel merece confiança. Se nenhum erro aparecer, isso não prova que não há erros; diz que eles provavelmente são menos de 10%.

## O corte de 48 horas joga metade do dado fora
"Em até 48 horas" transforma um tempo em sim ou não. A frase fica clara, e isso vale muito em um cartaz. O preço raramente é dito: 49 horas e 9 dias viram a mesma coisa.

Dá para medir a perda. Suponha que os tempos de conserto, em alguma escala conveniente, sigam uma curva normal com desvio $\sigma$, e que o trabalho todo fique um pouco mais lento, deslocando a média $\mu$. Quem acompanha a média estima $\mu$ com variância $\sigma^2/n$. Quem acompanha a proporção $p$ abaixo do corte precisa traduzir a mudança: a proporção muda $\varphi(z)/\sigma$ para cada unidade de $\mu$, em que $z$ é a posição do corte e $\varphi$ a altura da curva nesse ponto. A variância da proporção é $p(1-p)/n$. Convertida para a escala de $\mu$, ela vira $\sigma^2 p(1-p)/(n\,\varphi(z)^2)$. A razão entre as duas variâncias diz quanto da informação sobrou:

$$ \text{informação mantida} = \frac{\varphi(z)^2}{p(1-p)} $$

| Proporção habitual dentro do prazo | Informação mantida |
|---|---|
| 50% | 64% |
| 80% | 49% |
| 90% | 34% |
| 95% | 22% |

```svg alt="Quatro colunas. Com 50% no prazo sobra 64% da informação; com 80%, 49%; com 90%, 34%; com 95%, 22%" legenda="A coluna tracejada é o que o tempo completo diria. Quanto melhor o serviço, menos o sim ou não consegue avisar que ele piorou."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Quanto do dado sobra depois do corte</text><rect x="44.0" y="46.0" width="56.0" height="150.0" rx="4" fill="#17202c" stroke="#475569" stroke-width="2" stroke-dasharray="5 4"/><rect x="44.0" y="100.0" width="56.0" height="96.0" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><text x="72" y="92.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">64%</text><text x="72" y="216" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">50%</text><rect x="130.0" y="46.0" width="56.0" height="150.0" rx="4" fill="#17202c" stroke="#475569" stroke-width="2" stroke-dasharray="5 4"/><rect x="130.0" y="122.5" width="56.0" height="73.5" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><text x="158" y="114.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">49%</text><text x="158" y="216" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">80%</text><rect x="216.0" y="46.0" width="56.0" height="150.0" rx="4" fill="#17202c" stroke="#475569" stroke-width="2" stroke-dasharray="5 4"/><rect x="216.0" y="145.0" width="56.0" height="51.0" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><text x="244" y="137.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">34%</text><text x="244" y="216" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">90%</text><rect x="302.0" y="46.0" width="56.0" height="150.0" rx="4" fill="#17202c" stroke="#475569" stroke-width="2" stroke-dasharray="5 4"/><rect x="302.0" y="163.0" width="56.0" height="33.0" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><text x="330" y="155.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">22%</text><text x="330" y="216" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">95%</text><text x="200" y="240" font-size="15" fill="#facc15" text-anchor="middle">parcela que já cumpre o prazo</text><text x="200" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">azul: informação mantida sobre a piora</text></svg>
```

Em Lago Claro, com cerca de 80% no prazo, metade da informação vai embora. Para enxergar a mesma piora, a equipe precisa de duas vezes mais chamados do que precisaria acompanhando o tempo típico. Com 95%, precisaria de mais de quatro vezes.

::: limite O que a conta supõe
Ela trata de um deslocamento da curva inteira. Se a piora acontece só na cauda, com alguns consertos indo de 3 para 15 dias, a média e o corte de 48 horas podem perder o problema, e o melhor é acompanhar os casos mais lentos. Tempos de conserto costumam ser assimétricos; nesse caso a conta vale na escala do logaritmo, com a mediana no lugar da média.
:::

A saída prática usa os dois. O corte vai para o cartaz, porque quem está no escuro quer uma promessa. O tempo da metade mais rápida e o tempo dos 10% mais lentos vão para a mesa de Raí, porque ele precisa enxergar.

## Um número por equipe pode não separar equipes
Edson quer o indicador por equipe de rua, para saber qual vai melhor. A pergunta anterior a essa é se o número consegue distinguir uma da outra.

John Adams e colegas fizeram o exame com médicas e médicos de Massachusetts, usando registros de quatro seguradoras. A **confiabilidade**, ali, é a fração da variação entre pessoas que vem de diferença real:

$$ r = \frac{\sigma^2_{\text{entre}}}{\sigma^2_{\text{entre}} + \sigma^2_{\text{erro}}} $$

Os resultados foram duros. A confiabilidade mediana do perfil de custo foi de 0,05 na cirurgia vascular a 0,79 na gastroenterologia. Entre as pessoas avaliadas, 59% tinham perfil abaixo de 0,70, um limite de uso comum. Se o perfil servisse para separar "custo baixo" de "custo alto", 22% iriam para o grupo errado [@adams2010]. O estudo é de um estado só, com pacientes de planos comerciais.

Traga para Lago Claro. Suponha que as equipes sejam diferentes de verdade, com desvio de 5 pontos percentuais em torno de 80%. O erro de uma proporção com $m$ chamados tem variância $1600/m$, em pontos ao quadrado.

| Chamados por equipe no período | Confiabilidade |
|---|---|
| 25 | 0,28 |
| 50 | 0,44 |
| 100 | 0,61 |
| 150 | 0,70 |
| 400 | 0,86 |

Com 25 chamados por equipe na semana, 72% da variação da tabela de classificação é acaso. O ranking muda toda segunda, e as pessoas aprendem a não acreditar nele. Com 400 em um trimestre, a comparação começa a valer. O número certo para a rota da semana é o da cidade toda; para comparar equipes, só o acumulado.

Kate Walker e colegas acharam o mesmo problema quando o sistema de saúde inglês publicou resultados por cirurgiã e cirurgião. Em algumas especialidades, cada pessoa opera pouco por ano, e a chance de identificar um resultado ruim é baixa. O perigo que apontam é a falsa tranquilidade: ler "nada de anormal" como "está tudo bem". Recomendam usar resultados mais frequentes e, quando o volume é baixo, avaliar o hospital em vez da pessoa [@walker2013].

## Parte da escolha já foi feita pela lei
Em serviço público brasileiro, a sala de reunião não decide tudo. A Lei 13.460, de 2017, vale para União, estados, Distrito Federal e municípios. Ela manda publicar uma Carta de Serviços que diga, para cada serviço, a **previsão do prazo máximo** [@lei13460, art. 7º]. E manda avaliar cinco aspectos: satisfação de quem usa, qualidade do atendimento, cumprimento de compromissos e prazos, quantidade de manifestações e medidas de melhoria. A pesquisa de satisfação é ao menos anual, ou se usa outro meio que garanta significância estatística, e o resultado precisa ser publicado por inteiro [@lei13460, art. 23].

Releia o caso com isso na mão. Se Lago Claro existisse, "consertos em 48 horas" seria a medida do prazo prometido na Carta. A satisfação que Inês defendia também seria obrigatória, com uma diferença: a lei fala da satisfação **com o serviço prestado**, e não com a cidade inteira. O indicador dela estava a uma palavra de servir. Até a quantidade de chamados aparece na lista.

O veto da equipe continua valendo no lugar dele, que é o painel de segunda-feira. A lei diz o que precisa ser avaliado e publicado; ela não diz que número Raí deve olhar para escolher a rota. Conferimos o texto atualizado no site da Câmara em 28 de dezembro de 2026. Para aplicar a lei a um caso concreto, consulte a procuradoria do município.

## O mesmo exame em um time de plataforma
O caso das lâmpadas viaja para a tecnologia sem perder a forma. Um time cuida da plataforma que outros times usam para pôr programas no ar. A empresa e os candidatos são fictícios.

- **Número de publicações por mês.** Se subir, pode ser entrega frequente ou correção de defeito em cima de defeito. As duas lacunas ficam vazias: zero em acionável.
- **Notas da pesquisa de satisfação, uma vez por ano.** O tema importa, e a decisão de junho não espera dezembro: zero em sensível.
- **Defeitos encontrados por pessoa.** É a métrica que Kaner e Bond examinam em detalhe. Ela castiga quem ajuda colegas e premia o achado superficial [@kaner2004, p. 9]. O zero está na validade, que os cinco critérios não nomeiam.
- **Pedidos de ambiente atendidos sem intervenção humana, em até uma hora.** Tem ação dos dois lados: se cair, abrir os registros dos pedidos que pararam; se subir, passar ao segundo tipo de pedido mais comum. O denominador precisa incluir quem desistiu e pediu por mensagem a um conhecido. É a rua que não telefona, dentro do prédio.

O último candidato é o ponto de partida mais defensável, e o dado mais difícil dele é o de quem saiu pela porta lateral. Medir uma plataforma com mais cuidado é o tema de [aula:metricaplataforma].

## Um bom conjunto não é uma coleção de bons indicadores
A primeira passada escolhe um. Na vida, entram três ou quatro, e surge uma pergunta que os cinco critérios não fazem: juntos, eles cobrem o assunto?

Laura Schang, Iris Blotenberg e Dennis Boywitt revisaram 62 estudos sobre conjuntos de indicadores de saúde. A premissa delas resume a seção: ter indicadores válidos não garante um conjunto válido. Um conjunto falha por **omissão**, quando falta uma parte do assunto; por **excesso**, quando uma parte domina; e por **contaminação**, quando entra o que não pertence. Só 9 dos 62 estudos cuidaram das três coisas [@schang2021]. As autorias trabalham no instituto federal alemão de qualidade e transparência em saúde, o que lhes dá experiência e também um ponto de vista.

Um teste de dez minutos: escreva em um papel as partes do serviço que importam a quem o recebe. Em iluminação, talvez rapidez, durabilidade do conserto, cobertura e respeito no atendimento. Ponha cada indicador do painel em uma parte. Partes vazias são omissão. Uma parte com cinco números é excesso. Indicador sem parte é contaminação. Ligar essas partes a um resultado maior, com setas e contas, é o trabalho de [aula:arvore].

# quebre
## Caso 1: a exceção justa que cresceu até ficar maior que a regra
Todo indicador de serviço essencial enfrenta a mesma pergunta: o que fazer com a tempestade? O setor elétrico brasileiro respondeu com cuidado, e o que aconteceu depois ensina mais que qualquer lista de critérios.

A **DEC** é o tempo médio, em horas, que cada unidade consumidora ficou sem energia em um período. Multiplica-se a duração de cada interrupção pelo número de unidades atingidas, soma-se tudo e divide-se pelo total de unidades [@tcu2026, p. 4]. Como nem toda interrupção é culpa da distribuidora, a regra permite retirar da conta algumas situações, os chamados **expurgos**. Um deles é a interrupção em situação de emergência, a ISE: um evento externo, em geral do clima, que supera a capacidade de atender na hora [@tcu2026, p. 5-6]. É o princípio da controlabilidade escrito em norma.

Em 2026, a área técnica do Tribunal de Contas da União examinou uma distribuidora do Rio de Janeiro cuja concessão estava para ser renovada. Uma das condições da renovação é justamente cumprir o limite da DEC. A tabela do parecer mostra, em horas [@tcu2026, p. 10]:

| Ano | Limite | DEC oficial | Retirado por emergência |
|---|---|---|---|
| 2020 | 10,16 | 11,24 | 3,96 |
| 2021 | 9,94 | 9,88 | 3,97 |
| 2022 | 9,63 | 9,60 | 7,27 |
| 2023 | 9,19 | 9,00 | 21,07 |
| 2024 | 9,14 | 9,13 | 15,77 |

```svg alt="Colunas empilhadas de 2020 a 2024. O valor oficial fica perto de 9 a 11 horas; o retirado por emergência sobe de 4 horas em 2020 e 2021 para 7, 21 e 16" legenda="O azul é o indicador oficial, colado na linha vermelha do limite desde 2021. O amarelo tracejado também foi vivido por quem ficou no escuro. Dados do parecer do TCU, arredondados."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Horas sem luz: o que conta e o que sai</text><path d="M30 262H390" stroke="#94a3b8" stroke-width="2"/><rect x="42.0" y="187.8" width="46.0" height="74.2" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><rect x="42.0" y="159.7" width="46.0" height="26.1" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="65" y="230.90800000000002" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">11</text><text x="65" y="178.748" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">4</text><text x="65" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">2020</text><path d="M35 194.9H95" stroke="#fb8b8b" stroke-width="3"/><rect x="112.0" y="196.8" width="46.0" height="65.2" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><rect x="112.0" y="168.6" width="46.0" height="26.2" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="135" y="235.39600000000002" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">10</text><text x="135" y="187.691" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">4</text><text x="135" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">2021</text><path d="M105 196.4H165" stroke="#fb8b8b" stroke-width="3"/><rect x="182.0" y="198.6" width="46.0" height="63.4" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><rect x="182.0" y="148.7" width="46.0" height="48.0" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="205" y="236.32" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">10</text><text x="205" y="178.649" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">7</text><text x="205" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">2022</text><path d="M175 198.4H235" stroke="#fb8b8b" stroke-width="3"/><rect x="252.0" y="202.6" width="46.0" height="59.4" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><rect x="252.0" y="61.5" width="46.0" height="139.1" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="275" y="238.3" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">9</text><text x="275" y="137.06900000000002" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">21</text><text x="275" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">2023</text><path d="M245 201.3H305" stroke="#fb8b8b" stroke-width="3"/><rect x="322.0" y="201.7" width="46.0" height="60.3" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><rect x="322.0" y="95.7" width="46.0" height="104.1" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="345" y="237.871" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">9</text><text x="345" y="153.70100000000002" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">16</text><text x="345" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">2024</text><path d="M315 201.7H375" stroke="#fb8b8b" stroke-width="3"/><rect x="14.0" y="296.0" width="18.0" height="14.0" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><text x="38" y="309" font-size="15" fill="#e6edf3" text-anchor="start">oficial</text><rect x="116.0" y="296.0" width="18.0" height="14.0" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="140" y="309" font-size="15" fill="#e6edf3" text-anchor="start">retirado: emergência</text><path d="M310 303H332" stroke="#fb8b8b" stroke-width="3"/><text x="338" y="309" font-size="15" fill="#e6edf3" text-anchor="start">limite</text></svg>
```

De 2021 em diante, o número oficial ficou sempre abaixo do limite, por diferenças de 0,01 a 0,19 hora. No mesmo período, o que saía da conta cresceu até passar do dobro do que ficava, em 2023. Segundo o parecer, as pessoas atendidas ficaram em média quase 25 horas sem luz em 2024, contra cerca de 9 no indicador [@tcu2026, p. 11]. Somando também os dias críticos, as colunas da tabela dão 25,8.

Três detalhes pesam na leitura. Quem calcula e declara o indicador, com as retiradas, é a própria distribuidora [@tcu2026, p. 4, 11]. A fiscalização da agência sobre janeiro de 2022 a março de 2023 concluiu que parte das retiradas não atendia à norma, e uma análise posterior acolheu em parte os argumentos da empresa [@tcu2026, p. 8-9]. A empresa contestou o método, dizendo que ele era mais rigoroso que a regra escrita. E o parecer declara que não é possível atestar se os indicadores de 2022 a 2024 são confiáveis [@tcu2026, p. 14].

::: limite O que não se sabe deste caso
O documento é o parecer da área técnica, e não a decisão final do Tribunal. O processo administrativo ainda corria quando ele foi escrito. O aumento das retiradas também coincide com eventos climáticos mais severos, e o próprio parecer reconhece isso [@tcu2026, p. 11]. Nada aqui permite dizer que houve fraude.
:::

A lição para quem desenha indicadores não depende de culpa. "Só conta o que controlamos" transfere a disputa do serviço para a fronteira do que é controlável, e quem declara a fronteira é a parte interessada. O conserto é da aula e tem três peças: publique sempre os **dois** números, com e sem as exceções; ponha um limite no tamanho das exceções, acima do qual o indicador fica suspenso; e entregue a classificação a quem não ganha com ela.

Em Lago Claro, isso vira uma linha na ficha: "consertos em 48 horas: 78%; sem descontar temporais: 61%". A primeira parte avalia a equipe. A segunda é a vida de Joana.

## Caso 2: o indicador preciso que media outra coisa
Nos Estados Unidos, planos e hospitais usam programas de computador para escolher quem entra em um acompanhamento especial, com enfermagem dedicada e mais consultas. Ziad Obermeyer e colegas tiveram acesso a um deles, de uso amplo, com dados de 43.539 pacientes brancos e 6.079 pacientes negros de um grande hospital universitário [@obermeyer2019, p. 447-448].

O programa previa bem o que prometia prever: o **custo** do atendimento no ano seguinte. Nesse exame, não havia distorção entre os grupos [@obermeyer2019, p. 449-450]. O problema aparecia ao olhar a **saúde**. Com a mesma nota de risco, pacientes negros estavam mais doentes. No ponto de corte da entrada automática, tinham 4,8 doenças crônicas em média, contra 3,8 dos brancos [@obermeyer2019, p. 448]. A explicação está no meio do caminho: com a mesma carga de doença, gastava-se menos com pacientes negros, cerca de 1.800 dólares por ano, por barreiras de acesso e pelo modo como são tratados [@obermeyer2019, p. 450]. Corrigida a diferença, a parcela de pacientes negros selecionados subiria de 17,7% para 46,5% [@obermeyer2019, p. 449].

Passe os cinco critérios por ele. Relevante? O tema é. Sensível, acionável, com dono? Tudo sim. O defeito não aparece em nenhum dos cinco, porque é de **validade**: custo no lugar de necessidade. Os autores chamam isso de viés de escolha do rótulo e testaram a troca. No grupo de maior risco, 14,1% eram negros quando o programa previa custo e 26,7% quando previa doenças crônicas, embora as previsões fossem muito parecidas entre si [@obermeyer2019, p. 451-452].

Havia pessoas no caminho. Médicas e médicos viam os casos acima de certo ponto e podiam decidir de outra forma. Eles corrigiram uma parte pequena da distorção, muito menos do que faria a troca do que se previa [@obermeyer2019, p. 452]. Quem conta com o bom senso de quem lê para consertar um indicador ruim conta com pouco.

A pergunta que fica para a ficha: **existe um grupo para quem este número é sistematicamente mais baixo pela mesma necessidade?** Se existe, o indicador distribui dinheiro contra ele, com boa aparência estatística.

## Caso 3: a rua que não telefona
Volte à rua sem chamado da parte **Imagine**. Constantine Kontokosta e Boyeong Hong compararam, em Kansas City, as reclamações recebidas pelo telefone da prefeitura com uma inspeção do estado real das ruas. Usaram mais de 21 mil respostas de pesquisa de satisfação e a avaliação de quase 30 mil trechos de rua [@kontokosta2021, p. 2].

Dividiram a cidade em quadrados de 500 metros e calcularam quantas reclamações seriam esperadas pelo estado do asfalto. Em 407 quadrados vieram menos do que o esperado; em 583, mais. As que reclamavam menos tinham ruas piores: nota média 48, contra 68, em uma escala de 0 a 100 [@kontokosta2021, p. 6]. Tinham renda mediana de 35.626 dólares, contra 76.768, e muito mais moradores negros [@kontokosta2021, p. 7].

Agora a parte que toca o nosso indicador. Entre a reclamação e o conserto do buraco, o tempo mediano foi **igual** nos dois grupos: 4 dias [@kontokosta2021, p. 7-8]. Um painel de "consertos em até 4 dias" mostraria uma cidade justa. A desigualdade estava antes do primeiro registro, em quem não ligou.

"Consertos em 48 horas" tem o mesmo ponto cego. Por isso a ficha de Lago Claro ganhou, na linha "o que olhar junto", as ruas sem nenhum chamado no ano. Silêncio pode ser rua boa ou gente que desistiu. Só uma ronda descobre, e uma ronda por amostra, em vinte ruas sorteadas, cabe em uma tarde.

::: limite Outra cidade, outro serviço
O estudo é de uma cidade dos Estados Unidos e trata de asfalto. A conta das reclamações esperadas depende de suposições das autorias sobre como o estado da rua vira telefonema. Não encontramos nesta busca um estudo igual sobre iluminação em município brasileiro.
:::

## Caso 4: a soma alta que pagava pelo que pouco importava
Talita do Nascimento examinou, em dissertação na Fundação Getulio Vargas, 20 contratos de parceria público-privada de iluminação pública fiscalizados pelo Tribunal de Contas do Estado de São Paulo. Eram 335 indicadores. Cada um recebeu nota em quatro dimensões: mensurabilidade, verificabilidade, relevância para a qualidade do serviço e ligação com o pagamento [@nascimento2026].

A média agregada foi de 10,32 pontos em 12, e 16 dos 20 contratos ficaram na faixa mais alta. Pela soma, um sucesso. Olhando por dimensão, a fraqueza se concentrou na **relevância**. Sessenta e quatro indicadores de baixa relevância mexiam no pagamento da empresa. Trinta e dois de alta relevância tinham ligação incompleta ou nenhuma com o pagamento [@nascimento2026].

É o caso de Edson em tamanho real, e com dinheiro. Medir bem e conferir bem compensaram, na soma, a falta de importância. A autora avisa que analisou os documentos, e não o serviço entregue, e que o instrumento dela ainda precisa de validação. Lemos o resumo, e não a dissertação inteira; os detalhes de cada contrato ficam para quem abrir o original.

## A controlabilidade resolve menos do que promete
Se avaliar só pelo controlável fosse tão justo quanto parece, isso deveria aparecer em quem é avaliado. Duas pesquisas brasileiras procuraram.

Ilse Beuren e colegas ouviram 63 pessoas em cargos de gestão, de empresas de uma lista das melhores para trabalhar. O uso do princípio não elevou de forma direta o desempenho nem a percepção geral de justiça. A única relação confirmada foi com a **justiça do processo**, isto é, com a forma como a avaliação é conduzida [@beuren2015]. Thais Roth e colegas aplicaram o questionário de um estudo alemão em uma cooperativa de produção e analisaram 50 respostas. O princípio não teve impacto relevante no desempenho. O que andava junto com desempenho pior era não saber direito qual é o próprio papel [@roth2014, p. 2, 9].

São amostras pequenas, com respostas de opinião da própria pessoa, e o segundo modelo explicava pouco do que observou [@roth2014, p. 12]. Elas não derrubam o princípio. Sugerem onde pôr o esforço: explicar como a conta é feita e deixar claro quem responde pelo quê pode render mais do que discutir cada temporal.

## Medir custa, e alguém paga com o próprio tempo
Christopher Ittner e David Larcker, da Wharton, contam o caso de um banco que passou a avaliar gerentes de agência com várias medidas. O tempo gasto pelas diretorias de área subiu de menos de um dia para seis dias por trimestre. Contam também que uma companhia de energia premiada pela qualidade acabou cortando indicadores, porque as pessoas sentiam que preparar e apresentar números tomava o lugar de atender [@ittner2000]. São exemplos escolhidos pelos autores, sem grupo de comparação. Eles dão nome a um risco: a **desintegração da medida**, quando há tantos números que nenhum orienta.

Ponha o custo na conta do valor da informação. Se levantar o indicador de Lago Claro tomar da equipe o equivalente a 5 noites de rua por semana, ele vale 4,8 e custa 5. É melhor não medir, ou medir de um jeito mais barato.

## Um número com dois patrões
Indicadores têm usos que se atrapalham. No levantamento de Barbazza e colegas, o mesmo tipo de medida serve para a pessoa melhorar a própria prática, para a direção comparar unidades, para o convênio pagar por desempenho e para o público escolher onde se tratar [@barbazza2021]. Quem usa para aprender quer ver o erro cedo. Quem é julgado por ele quer que o erro não apareça.

Kaner e Bond trazem a mesma tensão para o software: uma medida imprecisa, trocada entre colegas para aprender, pode ser valiosa; usada para avaliar pessoas, exige validação muito maior [@kaner2004, p. 4-5].

A sugestão da aula é escrever na ficha **um** uso, e tratar qualquer uso novo como adoção de um indicador novo, com outra reunião. Lago Claro ouviu a proposta de pagar um bônus pelo número de 48 horas seis meses depois. Pela ficha, isso reabre tudo: quem confere a foto, o que fazer com o temporal, quantos chamados por equipe. O número é o mesmo; a decisão, não.

## Quem perde quando a escolha é boa
Mesmo um indicador aprovado nos cinco critérios distribui poder. Quatro perguntas ajudam a ver para onde.

- **Quem não estava na sala?** Na revisão de Schang, 48% dos estudos envolveram quem presta o serviço e 39%, pacientes [@schang2021]. Em Lago Claro, Joana não foi convidada.
- **Que trabalho deixa de contar?** A equipe que ensina a vizinhança a avisar sobre fios soltos não conserta nada em 48 horas. Kaner e Bond viram o equivalente em software: contar defeitos por pessoa castiga quem ajuda colegas e quem procura problemas difíceis [@kaner2004, p. 9].
- **O número acompanha o serviço ou vigia a pessoa?** O horário da foto do conserto diz também onde Raí estava. Um dado colhido para a rota pode virar ficha de ponto. Se isso não for desejado, escreva na ficha que o uso é proibido.
- **Quem pode mudar o indicador?** Se só quem é avaliado percebe que ele ficou ruim, e só quem avalia pode trocá-lo, ele vai durar demais.

## Onde os cinco critérios desta aula quebram
Seria estranho cobrar validação dos outros e poupar a própria ferramenta.

- As notas de 0 a 2 são uma ordem, e não uma quantidade. Somá-las já é uma liberdade.
- O veto ao zero depende de duas pessoas darem zero pela mesma razão. Sem definição escrita, o veto vira arma: quem não gosta do indicador acha um zero.
- Os critérios olham o indicador sozinho e não veem repetição entre eles.
- Não conhecemos um estudo que mostre que equipes que usam estes cinco decidem melhor. A justificativa deles é o argumento do valor da informação, e não uma prova de campo.
- Alguns zeros são bons sinais. Um indicador que ninguém controla hoje pode mostrar que falta poder à equipe. O certo pode ser mudar o poder, e manter o número.

# agora
## Exercícios, do primeiro contato à qualificação

::: exercicio 1. As duas lacunas
Um posto de saúde acompanha "número de consultas no mês". Preencha: "se subir 10%, eu vou ____; se cair 10%, eu vou ____". Depois reescreva o indicador para que as lacunas tenham ações diferentes.
:::

::: solucao
Com o número original, a gerente hesita: subir pode ser mais acesso ou uma epidemia; cair pode ser férias, falta de médica ou bairro mais saudável. Uma reescrita possível é "de cada 100 pessoas que pediram consulta não urgente, quantas foram atendidas em até sete dias, contando quem desistiu". Se cair, abrir horário extra na semana seguinte. Se subir, oferecer parte dos horários a visitas em casa. A reescrita trocou volume por promessa cumprida e pôs quem desistiu no denominador. Outras respostas servem, desde que as duas ações sejam diferentes e caibam a quem lê.
:::

::: exercicio 2. A faixa de hoje
São 40 chamados abertos. Vinte e dois foram consertados no prazo e 6 com atraso. Cinco passaram de 48 horas e seguem abertos. Sete ainda estão no prazo. Calcule: a proporção entre os prontos, a proporção entre os vencidos e a faixa da proporção final.
:::

::: solucao
Entre os prontos: $22/(22+6) = 78{,}6\%$. Entre os vencidos: $22/(22+6+5) = 66{,}7\%$. A final fica entre $22/40 = 55\%$ e $(22+7)/40 = 72{,}5\%$. Repare que o primeiro número está **fora** da faixa possível: nem o melhor desfecho chega a 78,6%. Esse é o modo mais rápido de mostrar a alguém que a fórmula dos prontos está errada.
:::

::: exercicio 3. O indicador que fica mais valioso quando agir fica barato
No exemplo da rota, o custo de refazer cai de 20 para 10 noites. O resto fica igual. Qual é a melhor decisão sem indicador? Quanto o indicador passa a valer?
:::

::: solucao
Nunca refazer continua custando 20. Sempre refazer custa $10 + 0{,}20 \times 40 = 18$. Sem indicador, o melhor agora é sempre refazer. Com ele: depois do alarme (24% das semanas), a chance de rota emperrada é 66,7%, e refazer custa $10 + 0{,}667 \times 40 \approx 36{,}7$; sem alarme (76%), a chance é 5,26%, e ficar parado custa 5,26. A média é $0{,}24 \times 36{,}67 + 0{,}76 \times 5{,}26 = 12{,}8$. O indicador vale $18 - 12{,}8 = 5{,}2$ noites, um pouco mais que as 4,8 de antes. Se agir custasse quase nada, o valor cairia, porque se agiria sempre. O indicador rende mais quando a decisão está em dúvida.
:::

::: exercicio 4. O veto não depende da escala; a soma depende
Troque as notas 0, 1, 2 por 0, 1, 3, mantendo a ordem. Mostre que o veto ao zero aprova exatamente os mesmos indicadores e que a soma pode inverter a ordem de dois deles.
:::

::: solucao
O veto pergunta se existe algum zero. A troca leva 0 em 0 e leva 1 e 2 em valores positivos. Logo um perfil tem zero depois da troca se, e só se, tinha antes, e o conjunto aprovado é o mesmo. Isso vale para qualquer troca que preserve o zero e mantenha o resto positivo.

Para a soma, compare $A = (1,1,1,1,1)$ e $B = (2,2,0,0,0)$. Com 0, 1, 2: $A$ soma 5 e $B$ soma 4. Com 0, 1, 3: $A$ soma 5 e $B$ soma 6. A ordem inverteu. Como as notas são uma ordem, e ninguém consegue provar que "sim" vale o dobro de "em parte", a soma traz uma decisão que ninguém tomou.
:::

::: exercicio 5. Quantos chamados para comparar equipes
Na conta da confiabilidade, a variância do erro é $1600/m$. Ache o menor $m$ para chegar a 0,70 quando as equipes diferem com desvio de 5 pontos, e quando diferem com desvio de 3 pontos. Interprete.
:::

::: solucao
De $r = s^2/(s^2 + 1600/m)$ sai $m = 1600\,r / (s^2 (1-r))$. Com $s=5$: $1120/7{,}5 = 149{,}3$, ou 150 chamados. Com $s=3$: $1120/2{,}7 = 414{,}8$, ou 415. Quanto mais parecidas as equipes, mais dado é preciso para separá-las. Há uma ironia nisso: se o treinamento funciona e todas melhoram juntas, o indicador perde a capacidade de compará-las. Adams e colegas fazem a mesma observação para os perfis de custo [@adams2010].
:::

::: exercicio 6. Quanto de sinal um indicador grandioso precisa ter
Com os parâmetros de Girling, que fração das mortes teria de ser evitável para que metade da variação do indicador viesse do que se quer medir?
:::

::: solucao
Faça $Q^2 = 0{,}5$ na fórmula: $\xi = \sqrt{0{,}5 \times 0{,}04 \times 0{,}2}/0{,}4 = \sqrt{0{,}004}/0{,}4 \approx 0{,}158$. Quase 16% das mortes, contra a estimativa de 6%. A fórmula dá um limite **superior** para $Q^2$; por isso 16% é o mínimo necessário, e não uma garantia.
:::

::: exercicio 7. O sorteio que não achou nada
Uma equipe sorteou 30 registros e não achou erro. O chefe conclui: "nosso dado é perfeito". Qual é a maior proporção de erros que ainda seria compatível com esse resultado em pelo menos 5% das vezes?
:::

::: solucao
A chance de não achar erro em 30 sorteios é $(1-q)^{30}$. Procure o $q$ em que ela vale 0,05: $1-q = 0{,}05^{1/30} \approx 0{,}905$, então $q \approx 9{,}5\%$. Pode haver até quase 10% de registros errados, e um sorteio desses ainda sairia limpo uma vez em vinte. Há um atalho de cabeça: com zero erros em $m$ sorteios, o teto fica perto de $3/m$, aqui 10%. Vem de $\ln 0{,}05 \approx -3$. A frase honesta para o chefe é "se há erros, são provavelmente menos de um em dez".
:::

## Caso de qualificação: a plataforma que todos aprovam e três times largaram
**O caso é fictício.** O Banco Alameda tem um time de plataforma que atende 12 times. A diretoria quer um indicador para decidir, a cada trimestre, onde esse time deve trabalhar. Chegam estes dados.

| Dado | Último trimestre | Trimestre anterior |
|---|---|---|
| A. Ambientes criados sem intervenção humana | 91% | 84% |
| B. Tempo do pedido ao ambiente pronto, mediana | 6 horas | 7 horas |
| B2. O mesmo tempo, nos 10% mais lentos | 9 dias | 4 dias |
| C. Satisfação de 0 a 5 | 4,3 (22% responderam) | 4,1 (35% responderam) |
| D. Pedidos de ajuda abertos | 120 | 200 |
| E. Times que pediram ao menos um ambiente | 9 | 12 |

A líder do time de plataforma defende A. A diretora financeira prefere D, porque caiu 40%. A líder de um dos três times que sumiram diz, em particular, que montou a própria solução.

Escreva uma recomendação de até duas páginas: qual indicador adotar, com que fórmula, o que olhar junto, o que recusar e o que você precisa descobrir antes de se comprometer.

::: solucao
**O que os dados dizem e o que calam.** Três times saíram da conta. A, B, C e D são calculados sobre quem ficou. Se saíram os que tinham os pedidos difíceis, A sobe, D cai e C melhora sem que nada tenha melhorado. É o mesmo mecanismo do chamado antigo que fica aberto. B2 conta outra história: os casos lentos pioraram, de 4 para 9 dias. A satisfação subiu enquanto a taxa de resposta caiu de 35% para 22%; não se sabe quem parou de responder.

**Uma recomendação defensável.** Adotar "dos ambientes de que os 12 times precisaram, quantos ficaram prontos pela plataforma em até um dia". O denominador inclui os que foram feitos por fora, o que exige perguntar aos 12 times todo mês, em cinco minutos. As ações: se cair, abrir os casos que ficaram de fora e atacar o tipo mais comum; se subir, ampliar para o próximo tipo de pedido. Olhar junto: B2 e o número de times ativos. Recusar D sozinho, porque menos pedidos de ajuda pode ser desistência.

**Outra recomendação defensável.** Não adotar indicador neste trimestre. Primeiro, conversar com os três times que saíram. Com três casos, uma semana de conversa informa mais que qualquer série. Marcar a escolha para dali a 30 dias, com os motivos na mão. Esta resposta é forte se disser o que fará com cada resultado das conversas.

**Uma resposta fraca.** Escolher A porque subiu, ou montar uma média ponderada de A a E. A média esconderia que E caiu.

**Critérios de correção (10 pontos).**
- Percebe que quatro dos números dependem de quem ficou (3).
- Escreve a decisão, quem decide e a fórmula com o denominador (2).
- Trata a contradição entre B e B2 (1) e a queda da taxa de resposta em C (1).
- Diz o que falta saber e como descobrir, sem expor a líder que falou em particular (2).
- Prevê um efeito ruim do próprio indicador (1).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Equipes que escolhem indicadores com veto ao zero escolhem diferente das que usam soma, e os indicadores escolhidos são mais usados três meses depois?

**Método.** Reúna de 20 a 30 equipes de serviços parecidos, por exemplo secretarias de municípios do mesmo porte. Sorteie a regra. Todas recebem o mesmo material e os mesmos cinco critérios; muda só a forma de juntar as notas. Registre a escolha. Depois de três meses, leia as atas e conte as decisões que citam o indicador.

**Dado.** A lista de candidatos, as notas individuais, a escolha e as atas. Duas pessoas classificam as atas sem saber a regra de cada equipe.

**Ameaças à validade.** Com 30 equipes, só uma diferença grande aparece; trate como estudo-piloto e publique o intervalo. As equipes podem conversar entre si. Citar em ata não é o mesmo que decidir melhor. Quem aceita participar talvez já goste de indicadores. Combine com cada secretaria que os resultados não serão usados para avaliar pessoas.

# lembrar
## Onde gente séria ainda discorda
**Rigor estatístico ou uso?** Barbazza e colegas pedem um equilíbrio melhor entre o mérito estatístico e o ajuste ao propósito, porque um indicador perfeito no papel pode não ajudar ninguém a decidir [@barbazza2021]. Girling e colegas mostram o risco oposto: um indicador que todos entendem e usam, e que acusa o hospital errado em dez de cada onze alarmes [@girling2012]. As duas posições cabem juntas quando se olha a consequência do erro. Para mudar uma rota, um sinal ruim custa uma manhã. Para punir um hospital, custa uma reputação. Kaner e Bond já diziam que, quanto mais está em jogo, mais importa validar [@kaner2004, p. 4-5].

**Poucos ou suficientes?** Um painel com um só número obriga a escolher. Schang e colegas lembram que cortar indicadores em nome da brevidade pode tirar partes do assunto e enfraquecer a conclusão [@schang2021]. Um caminho é separar as funções: um número por decisão, e um conjunto maior, revisto com calma, por assunto.

**Padrão ou sob medida?** Indicador igual para todos permite comparar. Indicador feito com quem decide, como o de Joinville, é entendido e aceito, e o autor avisa que não se transporta [@thiel2017, p. 94]. A escolha depende de haver ou não uma decisão que precise da comparação.

## Perguntas em aberto e como atacá-las
::: aberto O que torna um indicador usado, e não só aprovado?
Barbazza e colegas pedem que a lista de considerações delas seja testada em situações concretas, porque ela veio de literatura e entrevistas [@barbazza2021]. **Método possível:** seguir indicadores desde a adoção e registrar quando uma decisão os cita. **Dado:** atas e registros de decisão. **Ameaça:** decisões tomadas por outro motivo e justificadas com o número depois.
:::

::: aberto Como o propósito muda o que o conjunto deve cobrir?
Schang e colegas deixam a pergunta: medir para prestar contas e medir para melhorar deveriam levar a conjuntos diferentes? [@schang2021] **Método:** pedir a grupos comparáveis que montem um conjunto para cada fim, a partir da mesma lista. **Ameaça:** as pessoas podem repetir o que já conhecem.
:::

::: aberto Que parte do resultado é evitável?
Girling e colegas dependem de um número que quase ninguém mediu, a proporção de mortes que o cuidado certo teria evitado [@girling2012]. O equivalente existe em qualquer serviço: quantos dos chamados demorados a equipe poderia ter encurtado? **Método:** revisão de uma amostra de casos por duas pessoas, em separado. **Ameaça:** julgar depois de conhecer o desfecho.
:::

::: aberto Exceção justa ou porta dos fundos?
O caso da energia deixa uma pergunta de projeto de regras: que desenho de exceção reconhece a tempestade sem premiar quem a declara? **Método:** comparar distribuidoras antes e depois de uma mudança na regra. **Dado:** as séries públicas da agência, com e sem as retiradas. **Ameaça:** anos de clima diferente e empresas que se preparam para a mudança.
:::

## O que me faria mudar de ideia
A regra do veto cairia, para esta aula, diante de um estudo com equipes sorteadas em que a soma levasse a decisões melhores. Ela já é fraca em um caso conhecido: quando todos os candidatos têm um zero e a decisão não pode esperar. Aí se adota o menos ruim, com o zero escrito ao lado e uma data para resolvê-lo.

A desconfiança com a comparação entre equipes diminuiria se os serviços tivessem volume alto e diferenças grandes. A conta da confiabilidade diz quando.

## Como contar a escolha a quem defendia o outro número
Edson mudou de ideia porque a conversa preservou o que ele queria mostrar: o trabalho da equipe. Uma escolha de indicador que humilha alguém volta à mesa em dois meses. Este é um modelo de recado, com o caso fictício:

"Decidimos usar consertos em 48 horas no painel de segunda-feira, porque ele muda a rota da semana. Chamados no ano mostra o tamanho do trabalho e vai abrir o relatório anual. Ele ficou fora do painel por um motivo: não achamos o que fazer quando ele sobe. Se alguém achar, ele volta. O número novo tem um defeito que conhecemos: não vê a rua que não telefona. Raí responde por ele, e vamos rever a escolha em três meses."

Repare nas partes: a decisão que o número alimenta, o lugar digno do número recusado, o motivo, a condição para voltar, o defeito do escolhido, o nome e a data. Dizer o defeito em voz alta mostra a quem perdeu que o vencedor também foi examinado. Isso é opinião da aula, sem estudo por trás.

## Para a segunda-feira
Pegue **um** indicador que a sua equipe já olha toda semana e gaste meia hora com ele.

1. Escreva a decisão que ele alimenta. Se não houver, pergunte quem sentiria falta se ele sumisse.
2. Preencha as duas lacunas, do subir e do cair.
3. Procure os cinco zeros.
4. Leia o denominador em voz alta. Quem não está ali?
5. Se houver exceções, peça o número com elas e sem elas, lado a lado.
6. Escreva o efeito ruim que ele pode provocar.
7. Marque a data de revisão e diga quem pode propor a retirada.

Não use este roteiro quando a questão for legal ou contratual e o indicador for obrigatório: cumpra a regra, registre o defeito e procure quem pode mudá-la. Não o use para avaliar uma pessoa. E, se a equipe tem três clientes, converse com os três. Encerrar o que deixou de servir, com regra combinada antes, é o tema de [aula:matar].
