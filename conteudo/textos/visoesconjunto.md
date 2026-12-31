# ideia
## Um conjunto tem qualidades que nenhum desenho tem sozinho
A primeira passada escolheu três visões e deixou duas de fora. Repare que nenhuma das duas era ruim. Contêineres era um bom desenho, e saiu por causa dos outros. Essa é a ideia desta aula: existem qualidades que pertencem ao **conjunto**, e olhar desenho por desenho não as mostra.

São três. **Cobertura**: toda pergunta da lista encontra resposta em algum lugar. **Economia**: nenhuma visão está ali sem que alguém precise dela, porque cada uma cobra manutenção todo ano. **Coerência**: as visões descrevem um sistema que pode existir. As duas primeiras puxam para lados opostos, e a terceira fica mais cara a cada desenho que entra.

::: definicao Conjunto de visões, nesta aula
Um grupo de descrições do mesmo sistema, escolhido a partir de uma **lista de perguntas com dono**, em que cada pergunta tem resposta, cada visão tem leitora e as regras que ligam uma visão à outra estão escritas.
:::

O que é uma visão, o que é um ponto de vista e de onde vieram os dois termos está em [aula:lentes]. Como adaptar uma decisão a um público está em [aula:visoes]. Aqui os desenhos já são bons. A questão é quais ficam, quem decide e como saber que combinam.

## O autor das cinco visões já dizia que cinco pode ser demais
O modelo 4+1 costuma ser lembrado como uma lista de entrega: visão lógica, de processos, de desenvolvimento, física, mais os cenários. O artigo diz outra coisa. Philippe Kruchten tem uma seção sobre ajustar o modelo, e nela escreve que nem toda arquitetura precisa das cinco. Visões inúteis podem ser omitidas: a física, se há um processador só; a de processos, se há um programa só. Em um sistema muito pequeno, a lógica e a de desenvolvimento podem ficar tão parecidas que uma descrição resolve [@kruchten1995, p. 13].

Só os cenários escapam do corte. Kruchten afirma que eles servem em qualquer circunstância [@kruchten1995, p. 13]. E, ao mesmo tempo, admite que são **redundantes**: tudo o que aparece neles já está nas outras quatro. Daí o "+1". Eles ficam porque fazem dois trabalhos: ajudam a descobrir as peças durante o desenho e servem para conferir o resultado depois [@kruchten1995, p. 9].

Essa passagem contém uma lição que a conta da primeira passada não viu. Uma visão pode merecer lugar sem responder a nenhuma pergunta nova, se ela **testa** as outras. Na biblioteca, a Sequência tem esse papel. Ela percorre o empréstimo do começo ao fim e obriga o Contexto e a Implantação a concordarem sobre quem existe e onde.

A norma internacional pede a mesma disciplina com outras palavras. Ademir Costa Júnior transformou as exigências da edição de 2011 da ISO/IEC/IEEE 42010 em uma lista de conferência, na sua dissertação na Universidade Federal de Sergipe. Quatro itens falam do conjunto. Cada preocupação precisa ser tratada por **pelo menos um** ponto de vista. Há exatamente uma visão para cada ponto de vista usado. As incoerências conhecidas entre visões ficam registradas. E a descrição traz o motivo de cada ponto de vista ter sido incluído [@costajunior2020, p. 50-51].

Leia o primeiro item de novo: é a cobertura da primeira passada. Leia o último: é a tabela de "por que esta visão está aqui". A norma pede motivo para incluir. A aula acrescenta o motivo para deixar de fora, que ninguém pede e que todo mundo pergunta depois.

## Cinco catálogos comparados, e o mais completo não ganhou
Se a escolha é livre, por que tanta equipe parte de um modelo com lista pronta? Porque a lista poupa uma conversa. Vale saber o que ela custa.

Ane Cristina Varoto, no mestrado da Universidade de São Paulo, comparou cinco esquemas de visões em 2002. Usou dois critérios: em que fases do desenvolvimento cada um ajuda e que fatores de qualidade do software ele alcança.

| Esquema | O que alcança, segundo a comparação |
|---|---|
| OMT e Booch | Aspectos estático, dinâmico e funcional dos objetos. Menos abrangentes, mais simples de aplicar |
| 4+1 | Acrescenta detalhes de projeto e os ambientes físicos. Supõe o processo de negócio já definido |
| RM-ODP | Começa antes, pelo negócio. Forte em sistemas distribuídos, sem visão própria para facilidade de uso |
| Zachman | O mais abrangente nas fases e nos fatores de qualidade |

O último da tabela venceria se a regra fosse "cobrir mais". A autora conclui o contrário. As visões de Zachman cobrem tudo porque são genéricas, e a cobertura maior não faz dele o mais adequado. Em um domínio bem definido, o uso fica complexo e burocrático [@varoto2002, p. 88-89]. Os critérios de escolha que ela propõe incluem a complexidade do domínio, a fase em que o detalhe é necessário e a relação entre custo e benefício para aquela equipe [@varoto2002, p. 89].

O trabalho deixa também uma distinção que ajuda a separar brigas. Há visões de **complemento**, que mostram a mesma informação por ângulos diferentes para pessoas com o mesmo papel. E há visões de **compreensão**, que servem a especialistas diferentes e carregam informações quase independentes [@varoto2002, p. 43]. O diagrama de sequência e o de colaboração do mesmo empréstimo são complemento: escolha um. O Contexto e a Implantação são compreensão: cortar um apaga uma resposta.

A comparação tem mais de vinte anos, é uma análise de textos e não mediu equipes. O achado de fundo envelheceu bem.

## O que uma auditoria de 27 órgãos contou, e o que ela avisou que não contou
Contar entregas é o jeito mais natural de fiscalizar arquitetura. Existe um caso público, de grande escala, em que isso foi feito com honestidade sobre o limite.

Em 2006, o órgão de auditoria do Congresso dos Estados Unidos avaliou os programas de arquitetura corporativa de 27 departamentos e agências federais. O instrumento tinha cinco estágios e 31 elementos. Entre eles estava ter produtos que descrevessem o órgão por ângulos fixos: negócio, desempenho, dados, serviços e tecnologia. Sete órgãos tinham passado do estágio inicial, e nenhum tinha chegado aos dois últimos por completo [@gao2006, p. 2 e 13].

O relatório faz uma ressalva logo na abertura. O escopo **não incluiu avaliar a qualidade** dos produtos de arquitetura. Uma nota alta indica que o órgão talvez tenha uma arquitetura bem definida, e não garante [@gao2006, p. 2]. A equipe de auditoria sabia que presença e serventia são coisas diferentes, e escreveu isso onde todo leitor passa.

A regra "pelo menos três visões", da primeira passada, é a mesma medida sem a ressalva. Contar tem lugar. Serve para achar quem ainda não começou. Deixa de servir no dia em que "tem o desenho" vira resposta para "alguém sabe onde roda?".

## A contabilidade tem um conjunto de visões escolhido por lei
Existe uma área em que descrever a mesma coisa por vários ângulos é obrigação antiga, com regra para cada decisão desta aula. A Lei 6.404, de 1976, manda a companhia descrever o seu exercício em um **conjunto** de demonstrações: o balanço patrimonial, a de lucros ou prejuízos acumulados, a do resultado e a dos fluxos de caixa. A companhia aberta acrescenta a do valor adicionado [@lei6404, art. 176].

Quatro escolhas da lei merecem cópia.

**Cada demonstração responde a uma pergunta.** O balanço diz o que a companhia tem e deve em uma data. A do resultado diz se ela ganhou ou perdeu no período. A do caixa diz de onde veio e para onde foi o dinheiro. Uma companhia pode ter lucro e ficar sem dinheiro para a folha. Quem lê uma só não vê isso.

**O conjunto muda com o leitor.** A quinta demonstração só é exigida de quem tem ações negociadas com o público. E a companhia fechada com patrimônio líquido abaixo de R\$ 2 milhões fica dispensada da demonstração de caixa [@lei6404, art. 176, § 6º]. A lei fez a conta entre custo e pergunta e a escreveu.

**As demonstrações se amarram.** O lucro líquido, última linha da demonstração do resultado, reaparece na de lucros acumulados [@lei6404, art. 186 e 187]. Se os dois números diferem, alguém errou, e não é preciso entender do negócio para notar. É uma regra de correspondência que qualquer pessoa confere.

**O que não cabe tem lugar.** As demonstrações são complementadas por notas explicativas [@lei6404, art. 176, § 4º]. É a saída do parágrafo com data, da decisão sobre a auditoria na primeira passada.

A comparação tem um limite importante. Toda a contabilidade bebe do mesmo registro de lançamentos, e a amarração vem quase de graça. Visões de arquitetura raramente têm esse registro. Construí-lo, mesmo pequeno, é o que a parte sobre o centro comum defende. Este trecho usa a lei como exemplo de projeto e não serve de orientação contábil.

## O C4 já traz a recomendação, e quase ninguém a lê
O modelo C4 é tratado muitas vezes como quatro desenhos para fazer. Cada página do guia oficial tem um campo que diz para quem o desenho serve e se ele é recomendado a todas as equipes.

| Diagrama | Público declarado | Recomendado a todas as equipes? |
|---|---|---|
| Contexto | Todo mundo, técnico ou não | Sim |
| Contêineres | Pessoas técnicas, dentro e fora da equipe, inclusive operação | Sim |
| Componentes | Quem projeta e desenvolve | Não. Só se acrescentar valor, e com geração automática se for durar |
| Dinâmico | Técnico e não técnico | Não. Usar com parcimônia, para interações complicadas |
| Implantação | Pessoas técnicas, inclusive infraestrutura e operação | Sim |

A leitura foi feita em 29 de dezembro de 2026 [@c4publicos]. Compare com a escolha da biblioteca. Ela seguiu a recomendação em dois casos, discordou em Contêineres e deu lugar ao dinâmico. A recomendação do guia é um ponto de partida para uma equipe qualquer. A lista de perguntas é o que transforma "uma equipe qualquer" na sua. Discordar é legítimo quando dá para dizer por quê, e a folha do conjunto existe para guardar esse porquê.

## O que fica com as aulas vizinhas
Escolher o nível de zoom de um desenho é assunto de [aula:c4]. Quando descer aos componentes, de [aula:c4comp]. Fazer cada figura defender uma ideia só, de [aula:umponto]. Escolher entre lista, tabela e desenho, de [aula:catalogos]. Contar o mesmo modelo para a diretoria e para a equipe é a próxima da fila, [aula:doisdesenhos].

# imagine
## A pasta da casa acerta na pergunta e esconde a contradição
**Onde acerta.** A planta, a conta de luz e o endereço não competem. Cada papel ganha lugar pela pergunta que responde, e ninguém pede "pelo menos três papéis" para comprar uma casa.

**Onde engana.** A casa está de pé. Se a planta mostra uma parede que não existe, a compradora percebe na visita. O design de um sistema que ainda não foi construído só existe nos papéis. Quando dois deles discordam, não há parede para bater com os dedos.

**O que esconde.** Quem monta a pasta é quem vende. A foto da infiltração não vai entrar, e a falta dela não aparece como falta. O conjunto de visões de um design também é montado por quem quer aprová-lo. Por isso a lista de perguntas precisa vir de fora da equipe, e a lista do que ficou de fora precisa ser escrita.

# preveja
## Prevemos que veríamos a contradição
Quem mantém cinco desenhos costuma dizer que perceberia se dois discordassem. A pesquisa testou essa confiança, e ela não resistiu.

Christian Lange e Michel Chaudron puseram defeitos de coerência em modelos UML e os entregaram a dois grupos: 111 estudantes e 48 profissionais. Muitos defeitos passaram sem que ninguém os notasse, e pessoas diferentes entenderam coisas diferentes do mesmo modelo. O estudo também viu gente usando o que sabia do assunto para compensar o defeito em silêncio [@lange2006]. Esse detalhe é o mais perigoso. A pessoa experiente preenche a lacuna sozinha, segue em frente e não avisa ninguém de que havia uma lacuna.

Uma medida mais recente vai na mesma direção com outro tipo de problema. Pesquisadores de St. Gallen e Karlsruhe deram a 44 pessoas, quase todas com alguma experiência em modelos de processo, desenhos com uma ambiguidade plantada em cada um. Em 528 leituras, a ambiguidade foi identificada em 342 [@abbad2025]. Dá 65%. Em uma de cada três leituras, a pessoa respondeu à tarefa sem dizer que o desenho admitia dois sentidos. O número aparece no artigo como critério para separar os dados, e não como resultado principal; a leitura dele é desta aula.

A conclusão prática é direta: "alguém teria visto" não é um controle. Coerência precisa de uma hora marcada, uma pessoa e uma lista de regras.

## Prevemos que falta desenho, e as pessoas reclamam de sobra
A equipe que ouve "a documentação é ruim" tende a acrescentar. Dominik Rost e colegas, em uma pesquisa com 147 profissionais de vários continentes, encontraram outra queixa. A documentação de arquitetura estava desatualizada e **incoerente**, e quem desenvolve tinha dificuldade com um documento de tamanho único, que não traz a informação para a tarefa daquele momento [@rost2013]. O pedido era por encontrar mais rápido. Um sexto desenho piora as duas coisas se ninguém retirar nada.

Há um estudo brasileiro que fez a pergunta certa anos antes. Sergio Cozzetti de Souza, Nicolas Anquetil e Káthia de Oliveira partiram de "quanta documentação é suficiente?" e perguntaram a quem mantém software quais documentos lhe são mais úteis [@souza2005]. Lemos só o resumo, que não traz a lista. O que se aproveita é a direção do método: a resposta vem de quem lê, item por item, e não de quem escreve.

## Prevemos que o modelo pronto atrapalha, e ele também protege
Depois de ler que lista obrigatória é ruim, dá vontade de jogar fora o modelo da empresa. Há evidência do outro lado. Leandro Silva, na Universidade Federal de Campina Grande, propôs um modelo de documento de arquitetura e o aplicou a dois sistemas reais. O resumo relata que as seções a preencher agilizaram o trabalho, guiaram quem começava e **evitaram o esquecimento** de tópicos importantes [@silva2013].

São dois casos, avaliados por quem propôs o modelo. O mecanismo é plausível e merece respeito: uma lista lembra a pergunta que ninguém na sala faria. A saída é usar a lista pronta como **lembrete de perguntas**, e não como encomenda de desenhos. Diante da seção "Implantação", a equipe da biblioteca não pergunta "quem desenha?". Pergunta "alguém aqui precisa saber onde roda?". Se a resposta for não, escreve o não.

## Prevemos que o conjunto bom de hoje serve até o fim
O conjunto muda com a fase. Leonardo Barreto, na Universidade Federal do Amazonas, avaliou seis abordagens de documentação para equipes ágeis e levou duas a experimentos: o 4+1 e o C4. Na correção do que as pessoas produziram, não houve diferença significativa entre elas. A diferença apareceu no **quando**. A visão de contexto, no C4, e a física, no 4+1, foram mais importantes e mais fáceis de usar no começo. As de componentes e lógica só seriam úteis depois [@barreto2024].

O resultado enfraquece uma discussão que consome semanas. Entre dois esquemas conhecidos, a escolha pesou menos do que a ordem de chegada das visões. Para o conjunto da biblioteca, isso vira uma linha na folha: cada visão com a data em que passa a ser necessária e a data em que alguém vai perguntar se ela ainda é.

# rodar
## A escolha da biblioteca é um problema com nome
A folha com cinco visões e cinco perguntas parece um quebra-cabeça de sala de aula. Ela é um caso de um problema estudado há décadas, chamado **cobertura de conjuntos**. Vale escrever a versão formal uma vez, porque ela diz onde a intuição acerta e onde falha.

Chame de $Q$ o conjunto de perguntas e de $V$ o conjunto de visões possíveis. Cada visão $v$ responde a um grupo $A_v$ de perguntas e custa $c_v$ horas por ano. Queremos o subconjunto $S$ mais barato que responda a tudo:

$$ \min_{S \subseteq V} \sum_{v \in S} c_v \quad \text{com} \quad \bigcup_{v \in S} A_v \supseteq Q $$

Duas regras resolvem a maior parte dos casos sem conta nenhuma.

**A visão essencial.** Se uma pergunta tem uma resposta só, a visão que a responde entra. Foi o primeiro passo da equipe: Contexto e Implantação entraram assim.

**A visão dominada.** Se tudo o que $a$ responde também é respondido por $b$, e $b$ custa menos ou o mesmo, $a$ pode sair. Componentes responde só a "em que ordem", com 30 horas. Sequência responde a isso e a mais uma, com 10. Componentes sai sem discussão.

Depois das duas regras, sobraram as perguntas "o que para junto" e "em que ordem", e só a Sequência responde às duas. O caso inteiro se resolve à mão. Quase todos os casos reais também: uma equipe tem dez perguntas, e não dez mil.

## Mude as perguntas e veja o conjunto mudar
O programa abaixo testa todos os grupos de visões possíveis e fica com o mais barato que responde à lista. As horas e as respostas são as do caso fictício. Acrescentamos uma sexta pergunta, a da auditoria sobre tecnologia, que só os Contêineres respondem.

```python rodar
from itertools import combinations

responde = {
    "Contexto": {"quem", "dado"},
    "Contêineres": {"dado", "para", "tecnologia"},
    "Componentes": {"ordem"},
    "Sequência": {"ordem", "para"},
    "Implantação": {"onde"},
}
horas = {
    "Contexto": 4,
    "Contêineres": 12,
    "Componentes": 30,
    "Sequência": 10,
    "Implantação": 8,
}


def escolher(perguntas):
    conjuntos = [
        c
        for n in range(1, len(responde) + 1)
        for c in combinations(responde, n)
        if perguntas <= set().union(*(responde[v] for v in c))
    ]
    return min(conjuntos, key=lambda c: sum(horas[v] for v in c))


listas = {
    "as cinco do caso": {"quem", "dado", "para", "ordem", "onde"},
    "mais a da auditoria": {"quem", "dado", "para", "ordem", "onde", "tecnologia"},
    "sem 'onde roda'": {"quem", "dado", "para", "ordem"},
    "só 'dado' e 'para'": {"dado", "para"},
}
for nome, perguntas in listas.items():
    c = escolher(perguntas)
    total = sum(horas[v] for v in c)
    print(f"{nome}: {total} h por ano")
    print("   " + ", ".join(c))
```

Leia as quatro respostas em ordem. Com as cinco perguntas, sai o trio da primeira passada, com 22 horas. A pergunta da auditoria acrescenta uma visão e 12 horas. Quando a segurança deixa de perguntar onde roda, a Implantação perde o lugar. A última linha é a mais instrutiva: para "por onde o dado passa" e "o que para junto", o melhor é fazer **só os Contêineres**, a visão que a primeira passada deixou de fora.

Então Contêineres é um bom desenho ou não? A pergunta não tem resposta enquanto a lista não existe. Fizemos a conta para as 31 listas que se podem formar com as cinco perguntas do caso. Contexto e Sequência entram em 22 delas. Implantação, em 16. Contêineres, em 2. Componentes, em nenhuma. Com a sexta pergunta na mesa, são 63 listas, e Contêineres passa a entrar em 34. Uma pergunta nova mudou a posição de um desenho de quase inútil para mais da metade dos casos.

::: limite O que a folha de "sim" e "não" apaga
A conta trata resposta como coisa inteira. Na vida, o Contexto responde "por onde o dado passa" por alto, e os Contêineres respondem com detalhe. Se a segurança precisa do detalhe, o "sim" do Contexto é falso. Antes de rodar qualquer conta, leia cada "sim" para a pessoa que perguntou e deixe que ela confirme.
:::

## Quanto os números podem errar antes de a escolha mudar
As horas são estimativas, e alguém vai dizer que estão erradas. Antes de discutir cada número, veja qual deles muda a decisão.

Com as cinco perguntas, Contexto e Implantação são essenciais: entram por qualquer preço. A disputa está nas duas perguntas restantes. Ou a Sequência responde às duas, por 10 horas, ou Contêineres e Componentes as dividem, por 12 mais 30. O trio continua melhor enquanto a Sequência custar menos de 42 horas. A estimativa dela pode estar errada por um fator de quatro, e a escolha é a mesma.

A conclusão sobre Componentes é ainda mais firme. Mesmo de graça, ele só entraria acompanhado dos Contêineres, e os dois juntos custariam 12, contra 10 da Sequência. Discutir se são 30 ou 20 horas não leva a lugar nenhum.

O que muda a escolha é a **lista de perguntas**, e não o preço. Foi assim nas quatro linhas do programa, e essa é uma boa regra para gastar o tempo da reunião: dez minutos nas horas, uma manhã nas perguntas.

## O próximo desenho vale menos que o anterior
"Mais um diagrama não faz mal" é a frase que enche a pasta. Dá para mostrar que o valor de cada visão nova só pode cair, ou ficar igual, à medida que o conjunto cresce.

Dê a cada pergunta $q$ um peso $w_q \ge 0$, que mede quanto dói ficar sem a resposta. O valor de um conjunto é a soma dos pesos das perguntas respondidas: $f(S) = \sum_{q \in R(S)} w_q$, em que $R(S)$ reúne as perguntas respondidas por alguma visão de $S$. O ganho de acrescentar $v$ é $f(S \cup \{v\}) - f(S)$.

::: teorema O ganho de uma visão nunca cresce quando há mais visões
Se $S \subseteq T$ e $v$ está fora de $T$, então

$$ f(T \cup \{v\}) - f(T) \;\le\; f(S \cup \{v\}) - f(S) $$
:::

::: demonstracao
O ganho de $v$ sobre $S$ é a soma dos pesos das perguntas que $v$ responde e que ninguém em $S$ responde, ou seja, das perguntas em $A_v$ fora de $R(S)$. O ganho sobre $T$ é a mesma soma para as perguntas em $A_v$ fora de $R(T)$. Como $S \subseteq T$, tudo o que $S$ responde $T$ também responde: $R(S) \subseteq R(T)$. Logo, as perguntas de $A_v$ fora de $R(T)$ são uma parte das que estão fora de $R(S)$. Os pesos não são negativos, então a segunda soma é menor ou igual à primeira.
:::

O custo de manter não cai junto. A hora gasta para atualizar o quinto desenho é igual à do primeiro, e a conferência entre desenhos fica mais cara, como a próxima parte mostra. Uma curva desce e a outra sobe: em algum ponto elas se cruzam, e ali o conjunto está completo.

```svg alt="Gráfico de barras: a primeira visão acrescenta 2 respostas, a segunda 2, a terceira 1, a quarta 0 e a quinta 0" legenda="Perguntas novas respondidas a cada visão, na ordem Contexto, Sequência, Implantação, Contêineres, Componentes. As duas últimas barras são zero: esses desenhos repetem respostas. O tracejado lembra que o trabalho de manter continua o mesmo."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Respostas novas por visão</text><text x="116" y="69" font-size="15" text-anchor="end" fill="#34d399">Contexto</text><rect x="128" y="50" width="180" height="26" rx="4" fill="#17352b" stroke="#34d399" stroke-width="2"/><text x="324" y="69" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">2</text><text x="116" y="109" font-size="15" text-anchor="end" fill="#34d399">Sequência</text><rect x="128" y="90" width="180" height="26" rx="4" fill="#17352b" stroke="#34d399" stroke-width="2"/><text x="324" y="109" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">2</text><text x="116" y="149" font-size="15" text-anchor="end" fill="#34d399">Implantação</text><rect x="128" y="130" width="90" height="26" rx="4" fill="#17352b" stroke="#34d399" stroke-width="2"/><text x="234" y="149" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">1</text><text x="116" y="189" font-size="15" text-anchor="end" fill="#94a3b8">Contêineres</text><rect x="128" y="170" width="8" height="26" rx="2" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 3"/><text x="152" y="189" font-size="15" text-anchor="middle" fill="#94a3b8" font-weight="700">0</text><text x="116" y="229" font-size="15" text-anchor="end" fill="#94a3b8">Componentes</text><rect x="128" y="210" width="8" height="26" rx="2" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 3"/><text x="152" y="229" font-size="15" text-anchor="middle" fill="#94a3b8" font-weight="700">0</text><path d="M128 254H388" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="258" y="276" font-size="15" text-anchor="middle" fill="#facc15">manutenção: toda visão, todo ano</text></svg>
```

O teorema tem uma premissa escondida, e ela é a parte interessante. Ele supõe que visões não se ajudam. A seção sobre Kruchten mostrou uma exceção: os cenários não respondem a nada novo e aumentam a confiança nas outras. Quando uma visão entra para **conferir**, o peso dela não está nas perguntas. Está nos erros que ela acha, e essa conta se faz à parte.

## Quando um parágrafo ganha de um desenho
Na véspera, a auditoria perguntou que tecnologia guarda os dados. A primeira passada pôs três saídas na mesa. Uma conta de uma linha ajuda a escolher.

Um desenho novo custa $c$ horas por ano, perguntem ou não. Uma resposta escrita na hora custa $r$ horas a cada pergunta. Se a pergunta aparece $n$ vezes por ano, o desenho compensa quando

$$ n > \frac{c}{r} $$

Os Contêineres custam 12 horas por ano. Suponha que responder por escrito leve uma hora e meia, contando a busca e a conferência. O desenho compensa acima de oito perguntas por ano. A auditoria pergunta uma ou duas vezes. O parágrafo ganha com folga. Se dez equipes parceiras vão integrar com o sistema no ano que vem, e cada uma vai perguntar, o desenho ganha.

Os números são inventados, e a conta esquece dois efeitos que puxam para lados opostos. O desenho responde a perguntas que ninguém fez em voz alta, o que o favorece. E um desenho errado responde errado a todo mundo, com cara de oficial, o que pesa contra. O parágrafo traz a data, e quem lê sabe quando desconfiar.

## Escolher pela melhor relação costuma dar certo, e tem um limite conhecido
Sem programa, a maioria das pessoas usa uma receita gulosa: a cada passo, pega a visão com o menor custo por pergunta nova. Na biblioteca, o Contexto custa 2 horas por pergunta e entra primeiro. A Sequência custa 5 e entra depois. Sobra "onde roda", e a Implantação entra. A receita chegou ao melhor conjunto.

Nem sempre chega. Václav Chvátal comparou a receita com a solução ótima e mostrou que a perda cresce no máximo como o logaritmo do número de perguntas que a visão mais completa responde [@chvatal1979]. Duas décadas depois, Uriel Feige provou que, sob uma hipótese aceita na teoria da computação, nenhum método rápido garante coisa essencialmente melhor para todos os casos [@feige1998].

::: exemplo Uma lista em que a pressa custa mais
Quatro perguntas: 1, 2, 3 e 4. A visão $P$ responde a 1, 2 e 3, por 14 horas. A visão $E$ responde a 1 e 2, por 10. A visão $D$ responde a 3 e 4, por 10.

A receita compara: $P$ sai a 4,7 horas por pergunta, $E$ e $D$ a 5. Ela pega $P$. Falta a pergunta 4, e só $D$ responde. Total: 24 horas. O melhor era $E$ com $D$: 20 horas. A visão "completa" pareceu barata e virou gordura.
:::

Para dez visões, esse limite é curiosidade: são 1.023 combinações, e o programa testa todas em um instante. O que se leva dele é um hábito. Depois de montar o conjunto passo a passo, volte e pergunte, para cada visão que entrou cedo: **com as outras já aqui, você ainda faz falta?** É a pergunta que pega o $P$ do exemplo.

# linhas
## De onde sai a lista de perguntas
Cada linha da folha dizia o que uma visão responde. Falta dizer de onde vieram as perguntas, porque um erro ali passa por toda a conta sem ser notado. Uma lista feita por quem desenha contém as perguntas que quem desenha sabe responder.

O roteiro abaixo é proposta da aula. Cabe em vinte minutos por pessoa e gera perguntas com dono.

1. **"Conte a última vez em que você precisou do desenho de um sistema."** Uma história real traz a pergunta com o contexto. "O que você gostaria de ver?" traz desejo.
2. **"O que você fez depois de olhar?"** Se a resposta é "nada", a pergunta é de curiosidade. Anote, e não desenhe para ela.
3. **"E se o desenho não existisse?"** Aqui sai o peso da pergunta. "Eu ligaria para o Caetano" pesa pouco enquanto o Caetano atender.
4. **"Com que frequência isso volta?"** É o $n$ da conta do parágrafo.
5. **"Quem mais faz essa pergunta e não está nesta lista?"** Encontrar quem falta tem aula própria, [aula:stake].

Escreva cada pergunta com as palavras da pessoa. "O que para junto?" é melhor que "análise de dependências", porque dá para voltar à Jurema com o desenho e perguntar: "respondeu?".

## Quatro tipos de pergunta e o que cada um pede
As perguntas parecem infinitas e caem em poucos tipos. O tipo já sugere a visão, e uma lista com um tipo só é sinal de que alguém ficou de fora.

| Tipo | Na biblioteca | Pede |
|---|---|---|
| Quem e com quem | Quem usa? Com que sistemas fala? | Contexto |
| De que é feito | Que peças existem, com que tecnologia? | Contêineres ou componentes |
| Em que ordem, e o que espera o quê | O que acontece no empréstimo? | Sequência ou dinâmico |
| Onde está, e o que cai junto | Em que máquina, em que sala? | Implantação |

Duas perguntas frequentes não cabem em nenhuma linha. "Por que é assim?" pede um registro de decisão, e não um desenho. "Quanto custa?" pede uma tabela. Empurrar as duas para dentro de um diagrama produz caixas com parágrafos.

## A ficha do conjunto, preenchida
O resultado da conversa e da conta cabe em uma folha. Esta é a da biblioteca, com dados fictícios. Ela é o único documento sobre o conjunto. O resto são as próprias visões.

| Visão | Responde a | Dona | Vale até | Confere com |
|---|---|---|---|---|
| Contexto | Quem usa; por onde o dado passa | Dalva pergunta, Mirela mantém | Entrar ou sair um sistema vizinho | Implantação |
| Sequência | Em que ordem; o que para junto | Jurema pergunta, Caetano mantém | Mudar o caminho do empréstimo | As duas |
| Implantação | Onde roda | Otto pergunta, Caetano mantém | Mudar de máquina ou de fornecedor | Contexto |

| Fora do conjunto | Por quê | O que faria voltar |
|---|---|---|
| Contêineres | Ninguém fez pergunta que só ele responda | Uma segunda pergunta sobre tecnologia |
| Componentes | Repete a ordem e custa 30 horas por ano | A operação passar a mexer dentro de uma peça |

Três detalhes sustentam a ficha. **"Vale até" é um acontecimento**, e não uma data de calendário. "Revisar em seis meses" é ignorado. "Quando mudar de fornecedor" chega junto com a mudança. A ideia de gatilho está desenvolvida em [aula:adrvivo]. **Quem pergunta e quem mantém são pessoas diferentes**, e as duas estão escritas. Se a primeira sai da empresa, a visão perde o motivo. E **a segunda tabela tem um campo de retorno**. Sem ele, "ficou de fora" vira "esqueceram".

## A ordem das vistas é a de uma conversa
Escolhido o conjunto, falta a ordem. A maioria das páginas segue a ordem em que os desenhos ficaram prontos, e quem lê encontra o detalhe antes do todo.

Na prática da autora, as vistas seguem a ordem das perguntas que uma sala faz em voz alta. São nove, e nenhuma página precisa das nove: (1) o todo; (2) a situação em uma data; (3) quem está em volta; (4) as peças, um assunto por figura; (5) um exemplo do começo ao fim; (6) as opções; (7) quem lê e quem decide; (8) os riscos; (9) os números que provam.

A Rede Barro Bom, de [aula:docdesenho], usou seis. São doze laboratórios de solo, um registro comum da amostra e um laudo que chega à agricultora. O caso é fictício. Você não precisa ter lido a outra aula para seguir esta.

```svg alt="Seis vistas numeradas, cada uma com um ícone e a pergunta que responde" legenda="A ordem é a de uma conversa: do todo ao caso, do caso à escolha, da escolha ao risco. Cada linha tem uma pergunta dita em voz alta por alguém."
<svg viewBox="0 0 400 372" font-family="system-ui"><rect width="400" height="372" fill="#0f1419"/><path d="M34 34V334" stroke="#94a3b8" stroke-width="3"/><circle cx="34" cy="34" r="17" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="34" y="40" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">1</text><rect x="66" y="8" width="322" height="52" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(78 21) scale(1.1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 17a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2l0 -2" /><path d="M15 17a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2l0 -2" /><path d="M9 5a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2l0 -2" /><path d="M6 15v-1a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v1" /><path d="M12 9l0 3" /></g><text x="116" y="31" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">O todo</text><text x="116" y="50" font-size="15" text-anchor="start" fill="#d3dde8">o que é tudo isto?</text><circle cx="34" cy="94" r="17" fill="#2a3139" stroke="#94a3b8" stroke-width="2"/><text x="34" y="100" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">2</text><rect x="66" y="68" width="322" height="52" rx="10" fill="#2a3139" stroke="#94a3b8" stroke-width="2"/><g transform="translate(78 81) scale(1.1)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2v-12" /><path d="M16 3v4" /><path d="M8 3v4" /><path d="M4 11h16" /></g><text x="116" y="91" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">A situação em 2 de abril</text><text x="116" y="110" font-size="15" text-anchor="start" fill="#d3dde8">o que espera outra pessoa?</text><circle cx="34" cy="154" r="17" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="34" y="160" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">3</text><rect x="66" y="128" width="322" height="52" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(78 141) scale(1.1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 19a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M19 7a2 2 0 1 0 0 -4a2 2 0 0 0 0 4" /><path d="M11 19h5.5a3.5 3.5 0 0 0 0 -7h-8a3.5 3.5 0 0 1 0 -7h4.5" /></g><text x="116" y="151" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">A amostra 4.217</text><text x="116" y="170" font-size="15" text-anchor="start" fill="#d3dde8">o que acontece com esta aqui?</text><circle cx="34" cy="214" r="17" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="34" y="220" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">4</text><rect x="66" y="188" width="322" height="52" rx="10" fill="#3a3214" stroke="#facc15" stroke-width="2"/><g transform="translate(78 201) scale(1.1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 20l10 0" /><path d="M6 6l6 -1l6 1" /><path d="M12 3l0 17" /><path d="M9 12l-3 -6l-3 6a3 3 0 0 0 6 0" /><path d="M21 12l-3 -6l-3 6a3 3 0 0 0 6 0" /></g><text x="116" y="211" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">As opções</text><text x="116" y="230" font-size="15" text-anchor="start" fill="#d3dde8">quanto custaria a outra?</text><circle cx="34" cy="274" r="17" fill="#3d2036" stroke="#f472b6" stroke-width="2"/><text x="34" y="280" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">5</text><rect x="66" y="248" width="322" height="52" rx="10" fill="#3d2036" stroke="#f472b6" stroke-width="2"/><g transform="translate(78 261) scale(1.1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="116" y="271" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Quem vê o quê</text><text x="116" y="290" font-size="15" text-anchor="start" fill="#d3dde8">o vizinho lê o meu laudo?</text><circle cx="34" cy="334" r="17" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="34" y="340" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">6</text><rect x="66" y="308" width="322" height="52" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(78 321) scale(1.1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="116" y="331" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Onde o risco morde</text><text x="116" y="350" font-size="15" text-anchor="start" fill="#d3dde8">em que ponto isto quebra?</text><circle class="pulso" r="22" fill="none" stroke="#facc15" stroke-width="3"><animateMotion dur="12s" repeatCount="indefinite" calcMode="discrete" path="M34 34V334" keyPoints="0;0.2;0.4;0.6;0.8;1" keyTimes="0;0.167;0.333;0.5;0.667;0.833"/></circle></svg>
```

Compare com a biblioteca. Lá, a pergunta era quais visões entram. Aqui, é em que ordem a pessoa as encontra. A rede deixou fora três: quem está em volta, porque só há um vizinho; as peças, porque há uma peça nova; e os números que provam, porque nada foi construído ainda.

**Por que funciona.** Quem lê sempre sabe onde está. Cada figura diz de que parte do todo ela é. A mesma peça mantém **nome, ícone e cor** em todas: verde é o registro, do começo ao fim.

**O preço.** Mudar a cor de uma peça obriga a mexer em seis figuras. Guarde uma lista curta de peça, ícone e cor.

**Quando não usar.** Quem consulta não lê em ordem. A operação, às duas da manhã, quer a folha do que quebra, e um índice por pergunta serve melhor.

**Em uma frase:** a ordem do desenho é a ordem da dúvida, e não a ordem em que ele ficou pronto.

## Que forma responde a que pergunta
Os quatro tipos de pergunta da seção anterior levam a quatro diagramas conhecidos. A sala faz outras, e caixas com setas não respondem a todas. Esta é parte da tabela que a autora usa.

| a pergunta | a forma | o limite |
|---|---|---|
| O que perco, o que ganho, o que fica igual? | antes e depois, linha a linha | 5 linhas, uma delas "igual" |
| O que acontece com **esta** ficha? | um exemplo com nome e valor, em passos | 7 passos |
| O que cada papel vê? | matriz com o que aparece na célula | 6 linhas por 5 colunas |
| Quem responde, quem faz, quem é ouvido? | matriz em palavras, um "responde" por linha | 10 atividades |
| Por que esta opção? | opções lado a lado, cada uma com o que piora | 3 opções |
| Em que ponto isto quebra? | riscos agrupados por trecho do caminho | 4 trechos, 5 em cada |
| Onde estamos hoje? | o caminho com estado e data | 8 passos |
| De 60, por que só 47 entram? | barras que tiram uma parte de cada vez | 6 barras |

Os limites são regra de bolso da autora, sem estudo por trás. O uso deles é prático: passou do limite, a pergunta provavelmente tem um "e" no meio, e são duas figuras. Como escolher entre lista, tabela e desenho está em [aula:catalogos].

**O preço.** Variar a forma pede mais de quem desenha. Dez figuras de caixas e setas saem mais depressa do que uma matriz bem preenchida.

**Quando não usar.** Quando faltam os fatos. Uma matriz de acesso com metade das células supostas engana mais do que a frase "ainda não sabemos quem vê o quê".

## A situação em uma data: a vista que mais falta
Das seis vistas da rede, a segunda é a que a autora menos encontra em páginas dos outros. A sala pergunta "e onde estamos?" antes de perguntar como funciona, e o desenho de caixas não responde.

A vista mostra o mesmo caminho do todo, com o **estado** escrito em cada parte e a **data no título**. Esta é a da rede, em 2 de abril, com fatos inventados.

| parte | estado | quem segura |
|---|---|---|
| registro da amostra | desenhado; aprovado para onze casas | ninguém |
| código no balcão | proposto na versão 2 | o parecer, até 9 de abril |
| ligação com a bancada | funciona em ensaio na casa 2 | ninguém |
| aparelho da serra | parado | Aparício e Odilon |
| laudo a partir do registro | não começou | espera o código |

Duas regras fazem a vista valer. **O estado é uma palavra combinada**, e não uma porcentagem: desenhado, em ensaio, conferido por quem é dono, em uso. "80% pronto" não diz o que falta. **A coluna da direita traz um papel ou "ninguém"**, e nunca um julgamento. "Espera o parecer" é um fato. "Adalgisa está atrasando" é outra coisa.

**O preço.** A vista envelhece em dias. Se ninguém foi escolhido para refazê-la quando um fato muda, tire-a da página: um mapa de situação velho engana mais do que a falta dele.

**Quando não usar.** Depois que tudo está em uso. Aí a pergunta mudou para "funciona?", e a resposta é um painel.

O que ela mostrou à rede cabe em uma linha. Duas das cinco partes esperavam a mesma resposta, a do código, e Odilon tinha gente parada esperando a errada.

## O que se move, e quem pode parar
As figuras deste curso se mexem, e isso é uma escolha da autora: movimento mostra direção e ordem. A pesquisa pede cuidado.

Barbara Tversky, Julie Morrison e Mireille Betrancourt reviram estudos em que a animação parecia ganhar da figura parada. Nos casos que examinaram, as duas não eram equivalentes: a animada trazia mais informação ou a trazia de outro modo [@tversky2002, p. 257]. Elas pedem movimento lento, esquemático e, sobretudo, que a pessoa controle [@tversky2002, p. 258]. Do outro lado, Jeffrey Heer e George Robertson relatam, em dois experimentos com gráficos de dados, que transições animadas podem melhorar a percepção da mudança [@heer2007]. Um grupo fala de ensinar sistemas complexos. O outro, de acompanhar um gráfico que vira outro.

A autora fica no meio, com quatro regras:

- **O movimento diz uma coisa só:** direção, ordem, mudança ou foco.
- **O que é dado não se mexe.** A largura de uma faixa e a altura de uma barra são números.
- **Parado, o desenho está completo.** Quem imprime não perde nada.
- **Há um jeito de parar.** Tabela de consulta não se move.

## Como uma visão sai do conjunto
Entrar tem ritual: alguém pede, alguém desenha. Sair não tem, e por isso as pastas só crescem. Três sinais dizem que uma visão perdeu o lugar.

- **A pergunta acabou.** A segurança aprovou o fornecedor, e ninguém mais quer saber onde roda.
- **A dona da pergunta saiu**, e quem entrou no lugar dela não reconhece a visão.
- **A visão errou e ninguém reclamou.** Se a máquina mudou há dois meses e nenhuma leitora notou, ela já não tinha leitoras. É o sinal mais forte dos três.

Retirar é mudar a visão de tabela na ficha, com o motivo, e guardar o arquivo com um aviso no alto: "retirada em tal data, não use para decidir". Apagar sem aviso cria uma lacuna que alguém vai preencher com a cópia velha que salvou no próprio computador.

## A conferência cresce mais depressa que o conjunto
A coluna "confere com" parece burocracia até alguém contar os pares. Com $n$ visões, há $n(n-1)/2$ pares que podem discordar: 3 pares para três visões, 10 para cinco, 28 para oito. Dobrar os desenhos multiplica a conferência por quatro, aproximadamente.

Nem todo par precisa de conferência. Só importam os que falam da mesma coisa. No conjunto da biblioteca, "Empréstimo", "Cadastro" e "Acervo" aparecem nas três visões. A regra mais produtiva é também a mais simples de checar: **o mesmo nome para a mesma peça em todo lugar**. Uma visão que chama a peça de "Acervo" e outra que a chama de "Catálogo" não podem ser comparadas por ninguém, nem por programa.

## Três visões podem concordar duas a duas e descrever um sistema impossível
Suponha que a equipe confira todos os pares e nenhum apresente problema. O conjunto está coerente? A resposta é não, e o contraexemplo cabe na biblioteca.

O sistema tem três peças: Empréstimo, Cadastro e Acervo. Cada uma pode ficar na sede ou na nuvem. Cada visão traz uma exigência.

- A **Sequência** pede Empréstimo e Cadastro no mesmo lugar, para a resposta no balcão ser rápida.
- A **Implantação** pede Cadastro e Acervo no mesmo lugar, porque há uma máquina para os dois.
- A visão de **segurança** pede Empréstimo e Acervo em lugares diferentes.

```svg alt="Triângulo com Empréstimo, Cadastro e Acervo. Duas ligações cheias pedem o mesmo lugar e uma tracejada pede lugares diferentes" legenda="Cubra uma das ligações com o dedo e procure uma arrumação para as outras duas: sempre existe. Com as três à vista, nenhuma serve."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Cada par cabe. Os três juntos, não</text><path d="M128 82H272" stroke="#34d399" stroke-width="3"/><path d="M302 104L226 196" stroke="#6aaeff" stroke-width="3"/><path d="M98 104L174 196" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><rect x="14" y="62" width="116" height="40" rx="8" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><text x="72" y="87" font-size="15" text-anchor="middle" fill="#e6edf3">Empréstimo</text><rect x="270" y="62" width="116" height="40" rx="8" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><text x="328" y="87" font-size="15" text-anchor="middle" fill="#e6edf3">Cadastro</text><rect x="142" y="196" width="116" height="40" rx="8" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><text x="200" y="221" font-size="15" text-anchor="middle" fill="#e6edf3">Acervo</text><text x="200" y="70" font-size="15" text-anchor="middle" fill="#34d399">mesmo lugar</text><text x="344" y="150" font-size="15" text-anchor="middle" fill="#6aaeff">mesmo</text><text x="344" y="170" font-size="15" text-anchor="middle" fill="#6aaeff">lugar</text><text x="56" y="150" font-size="15" text-anchor="middle" fill="#fb8b8b">lugares</text><text x="56" y="170" font-size="15" text-anchor="middle" fill="#fb8b8b">diferentes</text><path d="M24 263H52" stroke="#34d399" stroke-width="3"/><text x="62" y="268" font-size="15" text-anchor="start" fill="#34d399">Sequência: a resposta tem de ser rápida</text><path d="M24 287H52" stroke="#6aaeff" stroke-width="3"/><text x="62" y="292" font-size="15" text-anchor="start" fill="#6aaeff">Implantação: uma máquina para as duas</text><path d="M24 311H52" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><text x="62" y="316" font-size="15" text-anchor="start" fill="#fb8b8b">Segurança: manter separados</text></svg>
```

Pegue as duas primeiras: ponha tudo na sede, e ambas ficam satisfeitas. A primeira e a terceira: Empréstimo e Cadastro na sede, Acervo na nuvem. A segunda e a terceira: Cadastro e Acervo na nuvem, Empréstimo na sede. Todo par tem solução. As três juntas, não: a primeira e a segunda obrigam Empréstimo e Acervo a ficarem no mesmo lugar, e a terceira proíbe.

Quem confere aos pares aprova esse design. O defeito só aparece quando alguém tenta construir.

Bancos de dados estudaram a mesma situação com tabelas. A pergunta era: se várias tabelas concordam duas a duas nas colunas que têm em comum, existe uma tabela grande da qual todas são recortes? Albert Atserias e Phokion Kolaitis contam o resultado, que é de Beeri, Fagin, Maier e Yannakakis, de 1983. A concordância aos pares garante a do conjunto **se, e somente se**, a forma como as tabelas compartilham colunas não tem ciclo, em um sentido técnico preciso [@atserias2020, p. 2]. O triângulo da biblioteca é um ciclo: cada par de visões compartilha uma peça, e a volta se fecha.

Aplicar o resultado a visões de arquitetura é analogia desta aula. Visões trazem frases e desenhos, e não tabelas. O que atravessa bem é o alerta: **conferência aos pares não substitui conferência do todo**, e o risco mora nas voltas fechadas.

## Um centro comum desfaz o ciclo
O mesmo teorema aponta a saída. Se todas as visões compartilham informação só por meio de um centro, a conferência de cada uma com ele é suficiente.

::: teorema Com um centro só, conferir com o centro resolve
Seja $C$ um conjunto de fatos comuns que todas as visões mostram. Suponha que duas visões quaisquer só tenham em comum os fatos de $C$. Se todas admitem as mesmas possibilidades para $C$, existe um sistema que combina com todas ao mesmo tempo.
:::

::: demonstracao
Escolha uma possibilidade para os fatos de $C$ que a primeira visão admita. Por hipótese, cada uma das outras também a admite, logo cada visão tem pelo menos uma descrição completa que combina com essa escolha. Tome uma de cada. Fora de $C$, duas visões nunca falam do mesmo fato, então nenhuma escolha contradiz outra. Juntando todas, sai uma descrição única do sistema, e cada visão é um recorte dela.
:::

Traduzindo para segunda-feira: mantenha uma lista curta de peças, com nome, lugar e dono, e faça cada visão beber dela. No exemplo, a coluna "lugar" já resolveria. As três exigências passariam a falar do mesmo campo, e alguém tentaria preenchê-lo. No momento de escrever "Acervo: ?", a impossibilidade aparece. A lista central tem o próprio preço e a própria discussão, que estão em [aula:lentes].

Os cenários de Kruchten fazem o mesmo papel por outro caminho. Percorrer o empréstimo do começo ao fim, passando pelas peças de verdade, obriga a decidir onde cada uma está.

## Cinco regras para a biblioteca
Uma regra de correspondência é uma frase que liga duas visões e pode ser conferida por outra pessoa. O termo vem da norma. A lista de conferência de Costa Júnior inclui registrar, para cada regra, se ela vale ou quais são as violações conhecidas [@costajunior2020, p. 51]. Estas cinco foram escritas para o caso.

| Regra | Liga | Quem confere |
|---|---|---|
| Toda peça tem o mesmo nome em todas as visões | Todas | Programa ou busca no texto |
| Toda pessoa ou sistema da Sequência aparece no Contexto | Sequência e Contexto | Uma pessoa, em dez minutos |
| Toda peça da Sequência tem um lugar na Implantação | Sequência e Implantação | Programa |
| Todo dado pessoal que sai de uma máquina aparece no Contexto com destino | Implantação e Contexto | Otto, da segurança |
| O empréstimo inteiro pode ser narrado com o dedo na Implantação | As três | A equipe junta, em voz alta |

A última é a que pega o triângulo. As quatro primeiras comparam pares. Ela percorre o conjunto.

Transformar as regras que um programa confere em teste automático é assunto de [aula:fitness].

## A primeira conferência, em quarenta minutos
As regras não se aplicam sozinhas. Este roteiro serve para a primeira vez, com três pessoas: quem mantém os desenhos, quem fez uma das perguntas e alguém que não participou do design.

1. **Nomes (10 min).** A pessoa de fora lê em voz alta os nomes das peças em cada visão. As outras duas dizem "igual", "mesma coisa com outro nome" ou "não conheço". Anote os dois últimos.
2. **Pares (10 min).** Aplique as regras que comparam duas visões. Pare na primeira dúvida que ninguém resolve em um minuto, anote e siga.
3. **Um caso que dá certo (5 min).** Narre um empréstimo comum, com o dedo no desenho.
4. **Um caso que dá errado (10 min).** Narre o mesmo empréstimo com a rede fora do ar. É aqui que as visões mais discordam, porque cada autora imaginou uma falha diferente, ou nenhuma.
5. **Triagem (5 min).** Três gavetas, com dono em cada item.

A pessoa de fora é a peça mais importante. Quem fez os desenhos lê o que quis escrever. O estudo de Lange e Chaudron mostrou gente completando lacunas com o que já sabia, e só quem não sabe consegue tropeçar nelas.

## Nem toda contradição merece conserto
A primeira conferência séria encontra muita coisa, e a equipe desanima. Um estudo brasileiro ajuda a calibrar a reação.

João Arthur Brunet Monteiro, no doutorado da Universidade Federal de Campina Grande, examinou diferenças entre a arquitetura declarada e o código em três sistemas. Em dois deles, levou cada diferença às pessoas que desenvolviam.

| Sistema | Diferenças achadas | Aceitas como exceção à regra | Críticas |
|---|---|---|---|
| BeeFS | 142 | 101 (71%) | 13 |
| e-Pol | 246 | 167 (68%) | 46 |

Cerca de dois terços não eram defeito: a regra é que tinha sido escrita de forma geral demais [@monteiro2014, p. 64]. Entre as críticas do segundo sistema, a correção levou 183 horas de trabalho [@monteiro2014, p. 66]. O estudo compara arquitetura e código, e não duas visões. A lição passa bem mesmo assim: conferir produz uma lista, e a lista precisa de **triagem**.

Uma triagem em três gavetas funciona para visões:

1. **Muda uma decisão ou uma ação.** Conserte antes de publicar.
2. **É exceção de verdade.** Reescreva a regra para admiti-la, com o motivo.
3. **É real e pode esperar.** Registre com dono e acontecimento.

A própria norma prevê a terceira, ao pedir o registro das **incoerências conhecidas** entre visões. Nas três organizações avaliadas por Costa Júnior, uma concordou que fazia esse registro, e duas discordaram [@costajunior2020, p. 51]. Publicar um design com uma contradição escrita é seguir o padrão. Publicá-lo com uma contradição que ninguém procurou é outra coisa. Por que tolerar algumas pode ser saudável está em [aula:lentes].

# quebre
## A cápsula em que comparar desenhos tomou o lugar do teste
Em 8 de setembro de 2004, a cápsula da missão Genesis voltou à Terra com amostras do vento solar. O paraquedas não abriu, e ela bateu no deserto de Utah [@genesis2005, p. 1]. A investigação da NASA encontrou a causa direta: os sensores que deveriam sentir a freada na atmosfera estavam **de cabeça para baixo** no projeto. A montagem estava correta. Os técnicos instalaram os sensores exatamente como o desenho mandava [@genesis2005, p. 24].

O erro de desenho interessa menos que o caminho dele até o lançamento. Havia um teste previsto em centrífuga, capaz de mostrar se os sensores sentiam o empurrão do lado certo. Ele foi retirado e trocado por uma **inspeção de desenhos** [@genesis2005, p. 32]. A conferência consistiu em comparar os desenhos da Genesis com os de uma cápsula anterior, a Stardust, e ver se eram semelhantes. Foi feita por alguém da engenharia elétrica, sem a formação mecânica necessária para ler aqueles desenhos, e saiu errada [@genesis2005, p. 34].

```svg alt="À esquerda, a cápsula anterior com setas para cima; à direita, a nova com setas para baixo; embaixo, o empurrão aponta para cima" legenda="Esquema da aula, muito simplificado. As duas caixas têm o mesmo contorno e os mesmos sensores. Só a direção muda, e ela não estava escrita no requisito."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Dois desenhos que se parecem</text><text x="104" y="54" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">cápsula anterior</text><rect x="26" y="66" width="156" height="104" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="55" y="84" width="30" height="68" rx="6" fill="#0f1419" stroke="#34d399" stroke-width="2.5"/><path d="M70 140V104M63 111L70 100L77 111" stroke="#34d399" stroke-width="3" fill="none"/><rect x="123" y="84" width="30" height="68" rx="6" fill="#0f1419" stroke="#34d399" stroke-width="2.5"/><path d="M138 140V104M131 111L138 100L145 111" stroke="#34d399" stroke-width="3" fill="none"/><text x="296" y="54" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">cápsula nova</text><rect x="218" y="66" width="156" height="104" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="247" y="84" width="30" height="68" rx="6" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5"/><path d="M262 96V132M255 125L262 136L269 125" stroke="#fb8b8b" stroke-width="3" fill="none"/><rect x="315" y="84" width="30" height="68" rx="6" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5"/><path d="M330 96V132M323 125L330 136L337 125" stroke="#fb8b8b" stroke-width="3" fill="none"/><path d="M200 252V196M191 206L200 192L209 206" stroke="#facc15" stroke-width="4" fill="none"/><text x="200" y="274" font-size="15" text-anchor="middle" fill="#facc15">empurrão que o sensor deveria sentir</text><text x="104" y="194" font-size="15" text-anchor="middle" fill="#34d399">sente</text><text x="296" y="194" font-size="15" text-anchor="middle" fill="#fb8b8b">não sente</text></svg>
```

Quatro fatos do relatório falam diretamente de conjuntos de visões.

**Faltava a referência comum.** O requisito citava uma desaceleração ao longo de um eixo e não trazia figura nem sistema de coordenadas que dissesse para que lado. A comissão conclui que a inversão talvez não tivesse acontecido se a direção estivesse escrita [@genesis2005, p. 32-33]. É a coluna "lugar" do nosso triângulo: o fato que ligaria os dois desenhos não morava em nenhum.

**Semelhança não é correspondência.** "Parece com o que funcionou" compara aparências. Uma regra de correspondência diria: "a seta do sensor aponta contra a seta do movimento". Dá para conferir sem nunca ter visto a cápsula anterior.

**Ninguém olhava o conjunto.** Nenhuma pessoa com visão do sistema inteiro participou da revisão da caixa eletrônica, e a engenharia de sistemas não era chamada a assinar os desenhos [@genesis2005, p. 36]. Cada parte foi vista por quem entendia da parte.

**A revisão era alta demais.** O exame crítico da caixa foi uma apresentação de quatro horas e 148 páginas, com pouco conteúdo técnico. Os sensores não geraram nenhuma discussão digna de nota [@genesis2005, p. 37].

::: limite O que este caso prova
O relatório aponta várias causas, inclusive confiança excessiva em um projeto herdado, pressa e pouca gente. Coerência entre desenhos é uma delas. E parte das amostras foi aproveitada depois, o que não aparece nas páginas lidas para esta aula. O caso mostra como a falha acontece, e não com que frequência.
:::

Há outro acidente em que um segundo desenho mudou o sistema sem que ninguém o anunciasse, o das passarelas de Kansas City. Ele está contado em [aula:versaodesign].

## Especialistas olharam plantas sobrepostas e acharam menos da metade dos choques
A construção civil tem o nosso problema em forma física. A visão da estrutura, a da água e a da luz descrevem o mesmo prédio. Quando discordam, um cano atravessa uma viga. O ofício tem até um nome para a conferência: **compatibilização**.

Lucas Martins, na Universidade Federal de Uberlândia, mediu quanto essa conferência acha. Trinta pessoas da área, quase todas formadas, procuraram choques plantados em projetos simples, com três tipos de tela: plantas em 2D, modelo em 3D no computador e modelo em um tablet. A cor dos canos também variou, entre a da norma técnica e outra escolhida para contrastar.

```svg alt="Barras: plantas 42 e 40 por cento; modelo 3D 49 e 71; tablet 38 e 69" legenda="Porcentagem de choques encontrados. Compare as barras do mesmo grupo: a cor contrastante quase não muda nada nas plantas e muda muito nos modelos em 3D."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Choques encontrados, em %</text><text x="100" y="76" font-size="15" text-anchor="end" fill="#e6edf3">plantas</text><rect x="112" y="46" width="126" height="20" rx="3" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="258" y="61" font-size="15" text-anchor="middle" fill="#a9b7c6">42</text><rect x="112" y="70" width="120" height="20" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="252" y="85" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">40</text><text x="100" y="140" font-size="15" text-anchor="end" fill="#e6edf3">modelo 3D</text><rect x="112" y="110" width="147" height="20" rx="3" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="279" y="125" font-size="15" text-anchor="middle" fill="#a9b7c6">49</text><rect x="112" y="134" width="213" height="20" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="345" y="149" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">71</text><text x="100" y="204" font-size="15" text-anchor="end" fill="#e6edf3">tablet</text><rect x="112" y="174" width="114" height="20" rx="3" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="246" y="189" font-size="15" text-anchor="middle" fill="#a9b7c6">38</text><rect x="112" y="198" width="207" height="20" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="339" y="213" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">69</text><rect x="24" y="244" width="22" height="14" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="54" y="257" font-size="15" text-anchor="start" fill="#a9b7c6">cores da norma</text><rect x="206" y="244" width="22" height="14" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="236" y="257" font-size="15" text-anchor="start" fill="#6aaeff">contrastantes</text></svg>
```

Com as plantas, as pessoas acharam cerca de 40% dos choques. No modelo em 3D com cores contrastantes, 71% [@martins2018, p. 93]. A diferença entre as telas foi significativa, com o modelo em 3D na frente [@martins2018, p. 91-93]. Todas as pessoas usavam desenho em 2D no trabalho, a maioria havia mais de cinco anos [@martins2018, p. 89]. Experiência com plantas não salvou ninguém.

::: limite Três cuidados com estes números
Os projetos eram simples, com poucos choques por teste e até quinze minutos para cada tela. Uma pessoa que acha um choque a mais muda bastante a porcentagem. As médias citadas no texto da dissertação não batem exatamente com as da tabela por cor, e uma das tabelas parece ter trocado dois rótulos. Por isso usamos só as porcentagens e a direção do resultado. E escavar um prédio em 3D não é a mesma tarefa que comparar um diagrama de sequência com um de implantação.
:::

O que se leva para a arquitetura de sistemas são duas ideias. Pôr as visões **sobre a mesma base** ajuda mais do que olhar uma ao lado da outra. E a cor só ajudou quando havia um espaço comum em que comparar. Repetir a cor de cada peça em três diagramas soltos provavelmente rende pouco.

A lei brasileira já empurra o setor nessa direção. A Lei 14.133, de 2021, diz que, nas licitações de obras e serviços de engenharia e arquitetura, a modelagem da informação da construção será adotada **de preferência**, sempre que adequada ao objeto [@lei14133, art. 19, § 3º]. É a técnica do modelo em 3D do experimento: uma base comum de onde saem as plantas de cada especialidade. A lei fala de prédios, e não de sistemas. A lógica, porém, é a desta aula: quando muitos desenhos precisam concordar, vale investir no que eles compartilham.

## Um desenho só para tudo, consertado em cinco passos
O pedido veio de cima. Cremilda, diretora de operações da rede de laboratórios, disse a Odilon, gerente do programa: "quero um desenho só, com tudo, para mostrar às doze casas". Odilon passou duas noites nele.

```svg alt="Desenho confuso com 27 caixas em nove cores e muitas curvas que passam por trás delas" legenda="Esquema do desenho antes do conserto, visto de longe, como na projeção. Tente dizer em cinco segundos o que ele afirma."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><path d="M36 30C84 66 184 38 236 82" fill="none" stroke="#a9b7c6" stroke-width="1.6" opacity="0.8"/><path d="M100 30C148 66 112 90 164 134" fill="none" stroke="#a9b7c6" stroke-width="1.6" opacity="0.8"/><path d="M164 30C212 66 -8 38 44 82" fill="none" stroke="#a9b7c6" stroke-width="1.6" opacity="0.8"/><path d="M228 30C276 66 56 142 108 186" fill="none" stroke="#a9b7c6" stroke-width="1.6" opacity="0.8"/><path d="M292 30C340 66 -16 90 36 134" fill="none" stroke="#a9b7c6" stroke-width="1.6" opacity="0.8"/><path d="M356 30C404 66 248 142 300 186" fill="none" stroke="#a9b7c6" stroke-width="1.6" opacity="0.8"/><path d="M108 82C156 118 48 194 100 238" fill="none" stroke="#a9b7c6" stroke-width="1.6" opacity="0.8"/><path d="M172 82C220 118 312 38 364 82" fill="none" stroke="#a9b7c6" stroke-width="1.6" opacity="0.8"/><path d="M300 82C348 118 184 142 236 186" fill="none" stroke="#a9b7c6" stroke-width="1.6" opacity="0.8"/><path d="M100 134C148 170 -16 194 36 238" fill="none" stroke="#a9b7c6" stroke-width="1.6" opacity="0.8"/><path d="M228 134C276 170 112 -14 164 30" fill="none" stroke="#a9b7c6" stroke-width="1.6" opacity="0.8"/><path d="M292 134C340 170 304 -14 356 30" fill="none" stroke="#a9b7c6" stroke-width="1.6" opacity="0.8"/><path d="M356 134C404 170 112 194 164 238" fill="none" stroke="#a9b7c6" stroke-width="1.6" opacity="0.8"/><path d="M44 186C92 222 120 38 172 82" fill="none" stroke="#a9b7c6" stroke-width="1.6" opacity="0.8"/><path d="M172 186C220 222 176 -14 228 30" fill="none" stroke="#a9b7c6" stroke-width="1.6" opacity="0.8"/><path d="M364 186C412 222 248 38 300 82" fill="none" stroke="#a9b7c6" stroke-width="1.6" opacity="0.8"/><rect x="14" y="16" width="46" height="28" rx="14" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path d="M21 27h32M21 34h18" stroke="#6aaeff" stroke-width="2"/><rect x="78" y="16" width="46" height="28" rx="4" fill="#3a3214" stroke="#facc15" stroke-width="2"/><path d="M85 27h32M85 34h22" stroke="#facc15" stroke-width="2"/><rect x="142" y="16" width="46" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M149 27h32M149 34h26" stroke="#34d399" stroke-width="2"/><rect x="206" y="16" width="46" height="28" rx="14" fill="#3d2036" stroke="#f472b6" stroke-width="2"/><path d="M213 27h32M213 34h30" stroke="#f472b6" stroke-width="2"/><rect x="270" y="16" width="46" height="28" rx="4" fill="#322a46" stroke="#c084fc" stroke-width="2"/><path d="M277 27h32M277 34h18" stroke="#c084fc" stroke-width="2"/><rect x="334" y="16" width="46" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M341 27h32M341 34h22" stroke="#fb8b8b" stroke-width="2"/><rect x="22" y="68" width="46" height="28" rx="14" fill="#2a3139" stroke="#94a3b8" stroke-width="2"/><path d="M29 79h32M29 86h26" stroke="#94a3b8" stroke-width="2"/><rect x="86" y="68" width="46" height="28" rx="4" fill="#2b2f3a" stroke="#fb923c" stroke-width="2"/><path d="M93 79h32M93 86h30" stroke="#fb923c" stroke-width="2"/><rect x="150" y="68" width="46" height="28" rx="4" fill="#2b2f3a" stroke="#22d3ee" stroke-width="2"/><path d="M157 79h32M157 86h18" stroke="#22d3ee" stroke-width="2"/><rect x="214" y="68" width="46" height="28" rx="14" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path d="M221 79h32M221 86h22" stroke="#6aaeff" stroke-width="2"/><rect x="278" y="68" width="46" height="28" rx="4" fill="#3a3214" stroke="#facc15" stroke-width="2"/><path d="M285 79h32M285 86h26" stroke="#facc15" stroke-width="2"/><rect x="342" y="68" width="46" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M349 79h32M349 86h30" stroke="#34d399" stroke-width="2"/><rect x="14" y="120" width="46" height="28" rx="14" fill="#3d2036" stroke="#f472b6" stroke-width="2"/><path d="M21 131h32M21 138h18" stroke="#f472b6" stroke-width="2"/><rect x="78" y="120" width="46" height="28" rx="4" fill="#322a46" stroke="#c084fc" stroke-width="2"/><path d="M85 131h32M85 138h22" stroke="#c084fc" stroke-width="2"/><rect x="142" y="120" width="46" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M149 131h32M149 138h26" stroke="#fb8b8b" stroke-width="2"/><rect x="206" y="120" width="46" height="28" rx="14" fill="#2a3139" stroke="#94a3b8" stroke-width="2"/><path d="M213 131h32M213 138h30" stroke="#94a3b8" stroke-width="2"/><rect x="270" y="120" width="46" height="28" rx="4" fill="#2b2f3a" stroke="#fb923c" stroke-width="2"/><path d="M277 131h32M277 138h18" stroke="#fb923c" stroke-width="2"/><rect x="334" y="120" width="46" height="28" rx="4" fill="#2b2f3a" stroke="#22d3ee" stroke-width="2"/><path d="M341 131h32M341 138h22" stroke="#22d3ee" stroke-width="2"/><rect x="22" y="172" width="46" height="28" rx="14" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path d="M29 183h32M29 190h26" stroke="#6aaeff" stroke-width="2"/><rect x="86" y="172" width="46" height="28" rx="4" fill="#3a3214" stroke="#facc15" stroke-width="2"/><path d="M93 183h32M93 190h30" stroke="#facc15" stroke-width="2"/><rect x="150" y="172" width="46" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M157 183h32M157 190h18" stroke="#34d399" stroke-width="2"/><rect x="214" y="172" width="46" height="28" rx="14" fill="#3d2036" stroke="#f472b6" stroke-width="2"/><path d="M221 183h32M221 190h22" stroke="#f472b6" stroke-width="2"/><rect x="278" y="172" width="46" height="28" rx="4" fill="#322a46" stroke="#c084fc" stroke-width="2"/><path d="M285 183h32M285 190h26" stroke="#c084fc" stroke-width="2"/><rect x="342" y="172" width="46" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M349 183h32M349 190h30" stroke="#fb8b8b" stroke-width="2"/><rect x="14" y="224" width="46" height="28" rx="14" fill="#2a3139" stroke="#94a3b8" stroke-width="2"/><path d="M21 235h32M21 242h18" stroke="#94a3b8" stroke-width="2"/><rect x="78" y="224" width="46" height="28" rx="4" fill="#2b2f3a" stroke="#fb923c" stroke-width="2"/><path d="M85 235h32M85 242h22" stroke="#fb923c" stroke-width="2"/><rect x="142" y="224" width="46" height="28" rx="4" fill="#2b2f3a" stroke="#22d3ee" stroke-width="2"/><path d="M149 235h32M149 242h26" stroke="#22d3ee" stroke-width="2"/><text x="200" y="292" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">27 caixas, 9 cores, nenhuma pergunta</text></svg>
```

Na primeira apresentação, Custódia, que cuida de dados pessoais, perguntou: "quem vê o nome da agricultora?". Odilon procurou com o apontador. A resposta estava lá, na nona cor, atrás de uma curva. Ele não achou. Cremilda disse: "depois você me manda".

A aula [aula:diagramaruim] ensina a consertar setas, verbos e níveis **dentro** de um desenho. O defeito aqui é outro. O desenho queria ser o conjunto inteiro.

### Antes do lápis, a conversa com quem desenhou
Otacília, principal, foi chamada para "dar um jeito". O desenho era de Odilon. Ela tinha três caminhos.

- **Refazer sozinha.** Fica pronto na terça. Odilon perde o desenho e aprende que não adianta tentar.
- **Mandar uma lista de defeitos.** Está tudo certo no papel, e ele a recebe na véspera de outra entrega.
- **Consertar com ele, em uma hora e meia.** Custa a tarde dos dois. Ele continua dono.

Ela escolheu o terceiro e começou por uma pergunta: "o que a sala perguntou que você não conseguiu mostrar?". Ele lembrava de três coisas. Eram as três folhas.

### Os cinco passos
```svg alt="Três séries de barras por passo: caixas de 27 a 5, cruzamentos de 31 a 0 e cores sem sentido escrito de 9 a 0" legenda="Leia por coluna. O passo 1 não muda número nenhum, porque é uma frase. O passo 3, dividir, é o que mais tira caixas da folha."
<svg viewBox="0 0 400 370" font-family="system-ui"><rect width="400" height="370" fill="#0f1419"/><text x="388" y="30" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">caixas na folha mais cheia</text><path d="M12 104H388" stroke="#94a3b8" stroke-width="1.5"/><rect x="20" y="56.0" width="40" height="48.0" rx="3" fill="#6aaeff"/><text x="40" y="50.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">27</text><rect x="82" y="56.0" width="40" height="48.0" rx="3" fill="#6aaeff"/><text x="102" y="50.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">27</text><rect x="144" y="72.0" width="40" height="32.0" rx="3" fill="#6aaeff"/><text x="164" y="66.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">18</text><rect x="206" y="93.33333333333333" width="40" height="10.666666666666666" rx="3" fill="#6aaeff"/><text x="226" y="87.33333333333333" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6</text><rect x="268" y="93.33333333333333" width="40" height="10.666666666666666" rx="3" fill="#6aaeff"/><text x="288" y="87.33333333333333" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6</text><rect x="330" y="95.11111111111111" width="40" height="8.88888888888889" rx="3" fill="#6aaeff"/><text x="350" y="89.11111111111111" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">5</text><text x="388" y="134" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">cruzamentos de linha</text><path d="M12 208H388" stroke="#94a3b8" stroke-width="1.5"/><rect x="20" y="160.0" width="40" height="48.0" rx="3" fill="#fb8b8b"/><text x="40" y="154.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">31</text><rect x="82" y="160.0" width="40" height="48.0" rx="3" fill="#fb8b8b"/><text x="102" y="154.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">31</text><rect x="144" y="186.32258064516128" width="40" height="21.677419354838708" rx="3" fill="#fb8b8b"/><text x="164" y="180.32258064516128" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">14</text><rect x="206" y="203.3548387096774" width="40" height="4.645161290322581" rx="3" fill="#fb8b8b"/><text x="226" y="197.3548387096774" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">3</text><rect x="268" y="206" width="40" height="2" rx="3" fill="#fb8b8b"/><text x="288" y="200" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0</text><rect x="330" y="206" width="40" height="2" rx="3" fill="#fb8b8b"/><text x="350" y="200" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0</text><text x="388" y="238" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">cores sem sentido escrito</text><path d="M12 312H388" stroke="#94a3b8" stroke-width="1.5"/><rect x="20" y="264.0" width="40" height="48.0" rx="3" fill="#facc15"/><text x="40" y="258.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">9</text><rect x="82" y="264.0" width="40" height="48.0" rx="3" fill="#facc15"/><text x="102" y="258.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">9</text><rect x="144" y="264.0" width="40" height="48.0" rx="3" fill="#facc15"/><text x="164" y="258.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">9</text><rect x="206" y="285.3333333333333" width="40" height="26.666666666666668" rx="3" fill="#facc15"/><text x="226" y="279.3333333333333" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">5</text><rect x="268" y="285.3333333333333" width="40" height="26.666666666666668" rx="3" fill="#facc15"/><text x="288" y="279.3333333333333" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">5</text><rect x="330" y="310" width="40" height="2" rx="3" fill="#facc15"/><text x="350" y="304" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0</text><text x="40" y="336" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">0</text><text x="102" y="336" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">1</text><text x="164" y="336" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">2</text><text x="226" y="336" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">3</text><text x="288" y="336" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">4</text><text x="350" y="336" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">5</text><text x="200" y="358" font-size="15" text-anchor="middle" fill="#a9b7c6">passo do conserto (0 = como chegou)</text><rect class="move" x="14" y="16" width="52" height="326" rx="8" fill="none" stroke="#facc15" stroke-width="2"><animateTransform attributeName="transform" type="translate" values="0 0;62 0;124 0;186 0;248 0;310 0" dur="9s" calcMode="discrete" repeatCount="indefinite"/></rect></svg>
```

**Passo 1. Escreva a pergunta em uma frase.** Saiu esta: "por onde a amostra passa, **e** quem vê o nome, **e** onde quebra?". Dois "e", três desenhos. Nenhuma caixa saiu do lugar, e foi o passo que decidiu os outros.

**Passo 2. Tire o que ninguém vai citar.** Para cada caixa, Odilon dizia uma frase em que ela aparecesse. Nove ficaram sem frase: três logotipos, dois servidores de reserva, o e-mail, o antivírus e dois sistemas de folha de pagamento. Sobraram 18, e as setas das nove foram junto.

**Passo 3. Divida por assunto, com "1 de 3".** Seis caixas por folha. O número no título avisa que há mais, e quem recebe só uma sabe o que falta.

**Passo 4. Dê a cada pergunta a sua forma, e endireite.** A primeira folha virou um caminho de cima para baixo. A segunda deixou de ter caixas: "quem vê o quê" é tabela. A terceira agrupou os riscos por trecho. Linhas retas, rótulo ao lado, verbo em cada seta. Os cruzamentos sumiram porque quase nenhuma linha sobrou.

**Passo 5. A cor diz qual é a peça, e a palavra repete.** Azul é balcão, roxo é bancada, verde é registro, amarelo é laudo, rosa é a agricultora. Vermelho fica só para risco. Imprima em cinza: se alguma folha deixar de fazer sentido, falta uma palavra.

### As três folhas
```svg alt="A mesma amostra em quatro paradas: balcão, bancada, registro e laudo, cada uma com o dia e o que mudou" legenda="Uma amostra só, com número, dia e valor. O pacote à direita anda pelas paradas; as cores são as mesmas da figura do todo."
<svg viewBox="0 0 400 392" font-family="system-ui"><rect width="400" height="392" fill="#0f1419"/><text x="12" y="26" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">1 de 3. A amostra 4.217 chega em 5 dias</text><rect x="12" y="42" width="300" height="60" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(24 58.0) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="62" y="68.0" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Balcão: segunda, 8h10</text><text x="62" y="88.0" font-size="15" text-anchor="start" fill="#d3dde8">nasce o código 4.217</text><path d="M160 102V124" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M160 134l-6 -11h12z" fill="#94a3b8"/><text x="174" y="123" font-size="15" text-anchor="start" fill="#a9b7c6">segue para</text><rect x="12" y="134" width="300" height="60" rx="10" fill="#322a46" stroke="#c084fc" stroke-width="2"/><g transform="translate(24 150.0) scale(1.17)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="62" y="160.0" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Bancada: quarta</text><text x="62" y="180.0" font-size="15" text-anchor="start" fill="#d3dde8">acidez medida: 5,4</text><path d="M160 194V216" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M160 226l-6 -11h12z" fill="#94a3b8"/><text x="174" y="215" font-size="15" text-anchor="start" fill="#a9b7c6">grava em</text><rect x="12" y="226" width="300" height="60" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(24 242.0) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6a8 3 0 1 0 16 0a8 3 0 1 0 -16 0" /><path d="M4 6v6a8 3 0 0 0 16 0v-6" /><path d="M4 12v6a8 3 0 0 0 16 0v-6" /></g><text x="62" y="252.0" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Registro: quarta</text><text x="62" y="272.0" font-size="15" text-anchor="start" fill="#d3dde8">4.217 agora tem medida</text><path d="M160 286V308" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M160 318l-6 -11h12z" fill="#94a3b8"/><text x="174" y="307" font-size="15" text-anchor="start" fill="#a9b7c6">gera</text><rect x="12" y="318" width="300" height="60" rx="10" fill="#3a3214" stroke="#facc15" stroke-width="2"/><g transform="translate(24 334.0) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M5 8v-3a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2h-5" /><path d="M3 14a3 3 0 1 0 6 0a3 3 0 1 0 -6 0" /><path d="M4.5 17l-1.5 5l3 -1.5l3 1.5l-1.5 -5" /></g><text x="62" y="344.0" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Laudo: sexta</text><text x="62" y="364.0" font-size="15" text-anchor="start" fill="#d3dde8">4.217, assinado</text><circle cx="352" cy="72" r="13" fill="#0f1419" stroke="#94a3b8" stroke-width="2"/><circle cx="352" cy="164" r="13" fill="#0f1419" stroke="#94a3b8" stroke-width="2"/><circle cx="352" cy="256" r="13" fill="#0f1419" stroke="#94a3b8" stroke-width="2"/><circle cx="352" cy="348" r="13" fill="#0f1419" stroke="#94a3b8" stroke-width="2"/><path d="M352 85V335" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 5"/><g class="pulso"><g transform="translate(-12 -12) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><animateMotion dur="8s" repeatCount="indefinite" path="M352 72V348" keyPoints="0;0;0.33;0.33;0.67;0.67;1;1" keyTimes="0;0.1;0.25;0.4;0.55;0.7;0.85;1" calcMode="linear"/></g></svg>
```

A folha 1 segue **uma** amostra, com número, dia e valor. "O dado flui para o registro" não tem erro nem acerto. "Na quarta, 4.217 ganha a medida 5,4" pode ser contestada por quem trabalha na bancada, e foi: a medida sai na quinta quando chove. A nota entrou no rodapé, junto com outra: "exemplo do sistema novo; hoje são 19 dias".

```svg alt="Matriz de quatro papéis por três campos, com o que aparece em cada célula: o seu, lê, vazio ou região" legenda="Escolha a sua linha e ande para a direita. A célula diz o que aparece na tela, e não apenas sim ou não. Nada se move: é tabela de consulta."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="12" y="26" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">2 de 3. Ninguém vê o laudo do vizinho</text><text x="186" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">nome</text><text x="268" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">sítio</text><text x="350" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">medida</text><g transform="translate(12 82) scale(1.0)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="44" y="100" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">produtora</text><rect x="149" y="72" width="74" height="46" rx="7" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(178 75) scale(0.7)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="186" y="110" font-size="15" text-anchor="middle" fill="#e6edf3">o seu</text><rect x="231" y="72" width="74" height="46" rx="7" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(260 75) scale(0.7)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="268" y="110" font-size="15" text-anchor="middle" fill="#e6edf3">o seu</text><rect x="313" y="72" width="74" height="46" rx="7" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(342 75) scale(0.7)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="350" y="110" font-size="15" text-anchor="middle" fill="#e6edf3">o seu</text><g transform="translate(12 136) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="44" y="154" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">balcão</text><rect x="149" y="126" width="74" height="46" rx="7" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(178 129) scale(0.7)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="186" y="164" font-size="15" text-anchor="middle" fill="#e6edf3">lê</text><rect x="231" y="126" width="74" height="46" rx="7" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(260 129) scale(0.7)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="268" y="164" font-size="15" text-anchor="middle" fill="#e6edf3">lê</text><rect x="313" y="126" width="74" height="46" rx="7" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(342 129) scale(0.7)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="350" y="164" font-size="15" text-anchor="middle" fill="#e6edf3">vazio</text><g transform="translate(12 190) scale(1.0)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="44" y="208" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">bancada</text><rect x="149" y="180" width="74" height="46" rx="7" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(178 183) scale(0.7)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="186" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">vazio</text><rect x="231" y="180" width="74" height="46" rx="7" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(260 183) scale(0.7)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="268" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">vazio</text><rect x="313" y="180" width="74" height="46" rx="7" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(342 183) scale(0.7)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="350" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">lê</text><g transform="translate(12 244) scale(1.0)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 13a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -6" /><path d="M15 9a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v10a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -10" /><path d="M9 5a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v14a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -14" /><path d="M4 20h14" /></g><text x="44" y="262" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">pesquisa</text><rect x="149" y="234" width="74" height="46" rx="7" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(178 237) scale(0.7)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="186" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">vazio</text><rect x="231" y="234" width="74" height="46" rx="7" fill="#3a3214" stroke="#facc15" stroke-width="2"/><g transform="translate(260 237) scale(0.7)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="268" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">região</text><rect x="313" y="234" width="74" height="46" rx="7" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(342 237) scale(0.7)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="350" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">lê</text></svg>
```

A folha 2 respondeu a Custódia em dez segundos. Respondeu também ao que ninguém tinha perguntado. Ao preencher a linha da pesquisa, Odilon escreveu "lê" na coluna do sítio e parou. O grupo de pesquisa via o endereço da fazenda ao lado da medida da terra. A célula virou "região". O desenho de 27 caixas escondia isso havia um mês.

```svg alt="Cinco riscos em três trechos do caminho: um no balcão, três na bancada e um no laudo" legenda="As colunas são trechos do caminho, na mesma ordem das outras figuras. A coluna mais alta diz onde pôr a primeira conferência."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="12" y="26" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">3 de 3. Três dos cinco riscos estão na bancada</text><g transform="translate(60 42) scale(1.1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="72" y="88" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">balcão</text><rect x="12" y="100" width="120" height="54" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="72" y="123" font-size="15" text-anchor="middle" fill="#e6edf3">pacote sem</text><text x="72" y="142" font-size="15" text-anchor="middle" fill="#e6edf3">etiqueta</text><g transform="translate(188 42) scale(1.1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="200" y="88" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">bancada</text><rect x="140" y="100" width="120" height="54" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="123" font-size="15" text-anchor="middle" fill="#e6edf3">medida</text><text x="200" y="142" font-size="15" text-anchor="middle" fill="#e6edf3">trocada</text><rect x="140" y="162" width="120" height="54" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="185" font-size="15" text-anchor="middle" fill="#e6edf3">aparelho</text><text x="200" y="204" font-size="15" text-anchor="middle" fill="#e6edf3">sem rede</text><rect x="140" y="224" width="120" height="54" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="247" font-size="15" text-anchor="middle" fill="#e6edf3">código</text><text x="200" y="266" font-size="15" text-anchor="middle" fill="#e6edf3">antigo</text><g transform="translate(316 42) scale(1.1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M5 8v-3a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2h-5" /><path d="M3 14a3 3 0 1 0 6 0a3 3 0 1 0 -6 0" /><path d="M4.5 17l-1.5 5l3 -1.5l3 1.5l-1.5 -5" /></g><text x="328" y="88" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">laudo</text><rect x="268" y="100" width="120" height="54" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="328" y="123" font-size="15" text-anchor="middle" fill="#e6edf3">assina sem</text><text x="328" y="142" font-size="15" text-anchor="middle" fill="#e6edf3">conferir</text><path d="M12 296H380" stroke="#94a3b8" stroke-width="2"/><path d="M388 296l-11 -6v12z" fill="#94a3b8"/><text x="200" y="318" font-size="15" text-anchor="middle" fill="#a9b7c6">o caminho da amostra</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" begin="0s" repeatCount="indefinite" path="M12 296H384"/></circle></svg>
```

A folha 3 mostrou onde pôr a primeira conferência. A lista antiga tinha os mesmos cinco riscos, em ordem alfabética.

### O que ganhou, o que perdeu e o que ficou escrito
**Quem ganhou.** Custódia, com a resposta. As agricultoras, com o endereço protegido. Cremilda, que passou a levar só a folha 1. **Quem perdeu.** Quem mantém: antes havia um arquivo, agora três, de duas para cinco horas por ano. E Odilon viu duas noites virarem uma tarde, na frente de outra pessoa.

**O que ninguém previu.** Um dos logotipos retirados era a única menção, em qualquer papel da rede, a um contrato de manutenção que vencia em junho. A pessoa de compras deu falta dele. O contrato ganhou uma linha na tabela de fornecedores, que é onde devia estar. Antes de cortar, pergunte o que só existe ali.

**O que ficou por escrito,** no rodapé da folha 1:

*Folha 1 de 3, versão de 2 de abril. Desenho de Odilon. Substitui o desenho único de 5 de março, guardado como estava. Saíram nove caixas; a lista está na página 11. Mantém: programa. Vale até entrar a segunda leva de casas.*

**O teste.** Mostre a figura por cinco segundos a alguém de fora. Tire. Pergunte: "o que ela afirma?". Com o desenho antigo, cinco pessoas deram cinco respostas. Com a folha 1, quatro das cinco disseram "a amostra chega em cinco dias". São números do caso inventado; faça o seu.

O título ajudou. Michelle Borkin e colegas estudaram 393 visualizações, com o movimento dos olhos de 33 pessoas e descrições de milhares. Uma das conclusões do resumo é que título e texto de apoio devem trazer a mensagem da figura [@borkin2016]. "Fluxo da amostra" é assunto. "A amostra 4.217 chega em 5 dias" é mensagem.

**Quando não consertar assim.** Se o desenho é um mapa para procurar coisas, como o de uma cidade, 27 caixas podem ser poucas. Dividir um mapa obriga a pessoa a trocar de folha no meio da busca.

**Em uma frase:** o desenho ruim quase sempre é um conjunto que ninguém separou.

## Quanto custa trabalhar com um desenho que mente
Falta a pergunta que a gestão faz: e daí se o desenho não bate? Jens Knodel, em tese na Universidade Técnica de Kaiserslautern, mediu uma parte da resposta. Ele preparou duas versões de um mesmo sistema, com a mesma função. Uma seguia a arquitetura documentada. A outra tinha muitas violações. Todos receberam a mesma documentação e a mesma tarefa de mudança.

Quem trabalhou com a versão que não seguia o desenho levou, em média, 112 minutos, contra 55. O dobro. E acertou 70% da solução, contra 99% [@knodel2010, p. 19-21].

Leia a tabela por grupo, porque a média esconde o mais interessante. Entre estudantes da universidade, foram 116 minutos contra 38: o triplo. Entre oito **profissionais** com mais de dez anos de experiência, 103 contra 88 [@knodel2010, p. 18-19]. A diferença de tempo encolhe para 17%. A de acerto continua grande, 66% contra 100%.

::: limite Vinte e oito pessoas e uma tarefa
O experimento somou 28 participantes em três rodadas, oito deles profissionais. A tarefa era separar o sistema em componentes, a que mais sofre com violações desse tipo. O estudo compara documentação e código, e não duas visões. A leitura por subgrupo é nossa, e com quatro pessoas de cada lado ela só sugere.
:::

A hipótese que fica é útil: quem tem experiência **percebe** que o desenho não bate e compensa, gastando pouco tempo a mais e errando mais do que imagina. É o mesmo comportamento que Lange e Chaudron viram com os modelos defeituosos. O custo da incoerência aparece no erro, e não no relógio, e por isso ninguém o vê na planilha de horas.

## Por que a equipe sabe e não conserta
Nour Ali e colegas entrevistaram 19 profissionais experientes de 17 empresas, a maioria na Irlanda, sobre manter arquitetura e código coerentes. Só uma pessoa usava uma ferramenta para isso na época [@ali2017, p. 232-234]. As barreiras que contaram são de gestão, e não de técnica: é difícil dizer quanto custa a incoerência; clientes não a enxergam; há medo de mexer no que funciona; e ligar o sistema ao desenho dá muito trabalho [@ali2017, p. 238-240].

A primeira barreira se resolve em parte com a folha do conjunto. "Nossos diagramas estão incoerentes" não consegue orçamento. "O Otto pergunta onde roda o cadastro, e dois desenhos respondem coisas diferentes" consegue uma tarde. A pergunta com dono transforma um defeito de documento em um problema de alguém.

## A visão errada estava certa no papel
Às vezes a equipe sabe, e quem sabe tem um bom motivo para não dizer. A cena é composta e fictícia, em um estaleiro que conserta barcos de pesca.

O conjunto tem três visões, aprovadas em julho. Rosaura mantém a Sequência. Nela, o tablet do dique manda cada serviço feito direto ao sistema central. Abel mantém a Implantação. Nela, dentro do galpão, não há nada além dos tablets e da antena.

Na conferência de dezembro, alguém pergunta por que o registro de um casco chegou ao sistema com três horas de atraso. Rosaura diz: "impossível, o tablet grava na hora". Abel olha para a mesa. Depois diz: "tem um servidor pequeno no galpão. Fui eu que pus. Em agosto".

### Cinco meses em uma frase
A rede do galpão tinha caído 11 vezes em um semestre, com 2 horas e 20 minutos em média. São 25 horas e 40 minutos de soldadores parados, porque sem o registro o serviço seguinte não é liberado. Abel pôs uma máquina que guarda os registros e os envia quando a rede volta. Funcionou. Ele avisou o chefe do dique, em voz alta, e pensou em corrigir o desenho "depois".

O depois ficou caro. Mudar a Implantação obrigava a mudar a Sequência, que é de Rosaura, e a contar que uma peça tinha entrado sem aprovação. A cada mês, a frase que faltava dizer ficava maior.

Rosaura também tem o que perder. A Sequência leva o nome dela, e a seguradora a usa: o prazo entre a solda e o registro é a prova de que a inspeção foi feita na ordem certa. A visão dela é a aprovada. É a realidade que está em desacordo.

Repare como a palavra "erro" muda de lugar conforme quem fala. Para Rosaura, Abel quebrou o desenho. Para Abel, o desenho quebrou primeiro, na primeira queda de rede, e ninguém reparou porque ele consertou.

### Quem pode riscar o desenho
Beth Bechky observou engenheiras, técnicos e montadoras de uma fábrica em torno de desenhos e máquinas. Os objetos ajudavam a resolver problemas entre os grupos. E a **autoridade** sobre eles reforçava ou redistribuía o território de cada um, além de sustentar a ideia de quem fazia um trabalho legítimo [@bechky2003obj]. Lemos o resumo. É uma empresa só, observada de perto, e nenhum número diz com que frequência isso ocorre.

O estudo sugere uma pergunta para a ficha do conjunto, e a aplicação é nossa: além de quem mantém cada visão, **quem pode corrigi-la sem pedir licença?** No estaleiro, a resposta era "ninguém sabe". Abel achou que não podia, e calou. Há uma leitura menos simpática, e ela também cabe: ele preferiu não perguntar, porque a resposta talvez fosse não.

### Três consertos, três mensagens
**Corrigir o desenho** e pôr o servidor nele. É rápido e verdadeiro. Também ensina que uma peça entra primeiro e é aprovada por ter ficado.

**Corrigir a realidade** e desligar o servidor. O desenho aprovado volta a valer. Na próxima queda, os soldadores param de novo, e quem defendeu o papel não estará no dique.

**Escrever a contradição** e marcar o dia de resolvê-la. É a terceira gaveta da triagem desta aula.

Escolheram a terceira, por três semanas, e o texto ficou nas duas visões:

*Divergência conhecida em 9 de dezembro: há um servidor no galpão desde agosto, sem aprovação. Com a rede fora, o registro chega com atraso, e o horário guardado é o do tablet. Decisão até 30 de dezembro. Donos: Rosaura e Abel.*

O preço apareceu no dia 14. O inspetor da seguradora leu a frase e pediu os registros de cinco meses. Foram dois dias de trabalho, e a direção perguntou por que o documento "se entregava". Rosaura respondeu que ele encontraria o atraso nos dados de qualquer modo, e que preferia ter escrito antes. Se a apólice permite esse intervalo é outra questão, e quem responde a ela é o jurídico.

O servidor acabou aprovado, com cópia de segurança e um alarme. Abel redesenhou a parte dele. E pediu que a ficha ganhasse uma coluna: *conserto de emergência: avise em um dia, desenhe em dez*.

::: exercicio Escreva a divergência
Em uma escola, o desenho aprovado diz que as notas só entram pelo sistema. A secretaria aceita, há dois bimestres, uma planilha de quatro professores sem acesso à rede. Escreva a nota de divergência conhecida, em até cinco linhas, e a primeira frase que você diria à secretária.
:::
::: solucao
Nota: "Divergência conhecida em 3 de agosto: quatro professores enviam notas por planilha desde fevereiro, por falta de acesso à rede no prédio B. Risco: nota digitada duas vezes, sem registro de quem alterou. Até resolver, a secretaria guarda a planilha recebida. Decisão até 20 de agosto. Donas: secretaria e tecnologia." À secretária: "A planilha evitou que quatro turmas ficassem sem nota. Quero pôr isso no desenho para que o problema da rede vire nosso, e não só seu."

**Correção, de 0 a 5.** Diz o fato e desde quando, sem culpar (1). Dá a causa (1). Nomeia o risco (1). Tem data e donas dos dois lados (1). A frase reconhece o que o desvio resolveu, sem prometer que ele será aprovado (1).
:::

**Um degrau acima.** Uma principal mede quanto tempo uma correção leva para entrar no conjunto. Se passa de semanas, as visões vão mentir por educação. Uma diretora repara na própria pergunta: chamou de "se entregar" um documento que disse a verdade. Quem ouviu isso já sabe o que fazer com o próximo servidor.

## A ferramenta acha a ausência e não acha o sentido
Se conferir cansa, um programa pode conferir. Parte disso já funciona.

Jan Keim e colegas, do Instituto de Tecnologia de Karlsruhe, compararam o texto e o modelo da arquitetura de cinco projetos abertos. O programa procura dois tipos de falha. Para peças que estão no modelo e **não são citadas** no texto, foi muito bem, com acurácia de 0,93 [@keim2023, p. 10]. Para peças citadas no texto e ausentes do modelo, foi bem pior. A medida que equilibra acertos e alarmes falsos ficou em 34% na média ponderada, e em um dos projetos menos de um quinto dos alarmes era verdadeiro [@keim2023, p. 8-9]. A segunda tarefa é mais difícil porque o programa precisa decidir que palavras do texto são nomes de peças. O artigo avisa ainda que o método supõe nomes parecidos e únicos nos dois lados: quando a mesma peça tem nomes diferentes, ele falha [@keim2023, p. 9]. A regra do nome igual, da parte anterior, é também o que permite automatizar.

Os dois tipos são presença e ausência. Nenhum é contradição de sentido. "O cadastro fica na sede" e uma caixa de Cadastro desenhada na nuvem passam pelas duas verificações: a peça existe nos dois lugares. O próprio artigo aponta que relações entre peças também podem ser incoerentes e ficam para trabalho futuro [@keim2023, p. 10].

Outro caminho é gerar o desenho a partir do que roda. Jalves Nicacio e Fabio Petrillo, da Universidade do Quebec em Chicoutimi, examinaram vinte diagramas publicados por empresas de tecnologia conhecidas. Todos tinham pelo menos um problema de leitura, como bordas sem legenda ou setas sem significado declarado. Em seguida, refizeram um deles a partir de um arquivo de configuração. O resultado saiu uniforme, e alguns elementos do original não apareceram [@nicacio2021, p. 2-3]. Os autores leem isso como ganho de clareza. Há uma segunda leitura: o arquivo sabe o que executa e não sabe o que a autora quis explicar.

E os modelos de linguagem? Um relato de 2026, com documentos de um mercado digital para cidades, comparou avaliações feitas por modelos com as de arquitetas e arquitetos. Quanto **melhor** o documento, mais as duas avaliações concordavam [@elberzhager2026, p. 2]. O programa ajuda mais quem já está bem. Nos documentos confusos, em que a ajuda faria falta, a concordância caiu.

Uma divisão de trabalho razoável sai daí: máquina para nomes, presença e formato; pessoa para sentido, intenção e para a pergunta "este sistema pode existir?".

## Quem o conjunto deixa de fora
Todo conjunto de visões é também uma lista de quem foi ouvido. A biblioteca ouviu direção, segurança e operação. A atendente do balcão usa o sistema oito horas por dia e não entrou. A leitora que não enxerga a tela também não. As perguntas delas, "o que eu faço quando cai?" e "meu leitor de tela funciona?", não têm visão, e a ausência não aparece em nenhuma conta desta aula. A conta otimiza a lista que recebe.

Rebekka Wohlrab e colegas trabalharam com 53 profissionais de seis empresas do setor automotivo sobre que documentos manter. A primeira recomendação é envolver pessoas de **áreas diferentes** para identificar o que é compartilhado entre grupos e o que é de uso local de um time, e definir quem responde por cada um [@wohlrab2019, p. 14]. O critério organiza bem a conversa. Uma visão usada só dentro da equipe pode ser informal e morrer cedo. Uma visão que atravessa áreas precisa de representantes de cada lado.

O mesmo estudo traz um aviso para quem desenha para os outros. Cerca de 90% das 31 pessoas que responderam ao questionário concordaram que se cuida mais dos artefatos de que algo depende diretamente, como um modelo que gera código [@wohlrab2019, p. 10-11]. Os que servem para **outra pessoa entender** ficam para depois. São justamente os do Otto e da Jurema.

::: debate O mesmo conjunto para todas as equipes, ou um por design?
**A favor do conjunto fixo.** Quem circula entre equipes sabe onde procurar. Quem revisa compara. Quem começa não parte da folha vazia, e a lista lembra perguntas que ninguém faria, como a da recuperação após desastre. Em ambiente regulado, a auditoria espera a mesma forma.

**A favor do conjunto escolhido.** Cada desenho tem leitora. O trabalho de manter vai para onde há pergunta. E a escolha obriga a uma conversa que a lista pronta dispensa.

**Em que condição cada lado acerta.** O fixo ganha quando muita gente lê designs de muitas equipes e os sistemas se parecem. O escolhido ganha quando os sistemas são diferentes e o time é pequeno. Uma saída usada na prática é o **mínimo comum com exceção escrita**: um ou dois desenhos sempre presentes, em geral o Contexto, e o resto justificado pela lista de perguntas. O que essa saída não pode fazer é contar desenhos, como a regra de "pelo menos três" da primeira passada.
:::

# agora
## A ficha de uma vista, preenchida
A ficha do conjunto, da biblioteca, tem uma linha por visão. Antes de desenhar, a autora preenche outra, **uma por figura**. Leva cinco minutos e evita a segunda noite.

| campo | folha 2 da rede |
|---|---|
| pergunta, sem "e" | quem vê cada campo do laudo? |
| quem perguntou | dados pessoais, na apresentação de 5 de março |
| o que a pessoa fará depois | autorizar, ou não, a primeira leva |
| forma | matriz, com o que aparece na célula |
| título com o achado | ninguém vê o laudo do vizinho |
| de onde vêm os fatos | regra de acesso do registro, lida em 31 de março |
| o que se supõe | que a pesquisa trabalha por região; falta o sim dela |
| peças, com ícone e cor | agricultora rosa; balcão azul; bancada roxa |
| o que se move | nada |
| vale até | entrar um quinto papel |
| de que parte do todo | a caixa verde, o registro |

## A mesma ficha, em branco
```text
VISTA __ de __
Pergunta (se tiver "e", são duas): ____________________
Quem perguntou, e quando: _____________________________
O que essa pessoa fará depois de olhar: _______________
Forma: [ ] caminho  [ ] exemplo  [ ] matriz  [ ] opções
       [ ] antes e depois  [ ] riscos  [ ] outra: ______
Título, que alguém poderia negar: _____________________
De onde vêm os fatos, lidos em que dia: _______________
O que se supõe, e quem confirma: ______________________
Peças | ícone | cor (iguais às das outras vistas): ____
O que se move, e o que o movimento diz: _______________
Vale até acontecer: ___________________________________
De que parte do todo é este zoom: _____________________
Saiu desta figura, e foi para onde: ___________________

TESTE: 5 segundos, uma pessoa de fora. Ela disse: _____
```

A linha mais útil é a terceira. Se ninguém fará nada depois de olhar, não desenhe.

## Três cadeiras, um desenho pedido
"Quero um desenho só, com tudo" é uma frase comum e honesta. Quem a diz está cansada de abrir seis arquivos. As três cadeiras respondem de modos diferentes.

| cadeira | o que faz | o que não faz pela outra |
|---|---|---|
| **principal** | descobre a pergunta por trás do pedido; cuida para que as figuras não se contradigam; ensina a forma | não redesenha o trabalho dos outros em silêncio, nem vira o balcão de figuras da casa |
| **gerente** | reserva horas para desenhar **e** para manter; diz quem é dono de cada folha | não pede "só mais um desenho" sem dizer qual sai |
| **diretora** | diz que decisão vai tomar com a figura; aceita levar uma folha, com caminho para as outras | não escolhe cor e caixa; não usa a figura para anunciar o que ela não mostra |

A diretora desta aula errou em uma coisa pequena, "depois você me manda". Custódia ficou sem resposta diante de doze casas. Uma frase melhor: "essa pergunta segura a primeira leva; até quando você responde a ela?".

## O que a IA desenha, e o que ela não vê
Um assistente faz a primeira versão de uma figura em minutos. Por isso as páginas agora chegam com quinze. A economia da primeira parte desta aula ficou mais importante, e não menos.

| serviço | o pedido | como se confere |
|---|---|---|
| achar | "liste as peças que têm dois nomes ou duas cores nestas seis figuras" | confira duas peças à mão, da primeira à última figura |
| comparar | "para cada caixa, a frase do documento em que ela aparece; sem frase, diga *sem apoio*" | abra três frases no original |
| rascunhar | "esta é a pergunta e estes são os fatos; proponha três formas e diga o que cada uma esconde" | os fatos foram dados por você? algum apareceu do nada? |
| criticar | "o que esta figura afirma, em uma frase?" | compare com o seu título; faça o teste também com uma pessoa |

Três riscos são próprios de figura. A máquina **inventa a seta que falta**, porque desenho pede ligação. Ela **enfeita**, e cada enfeite parece um dado. E ela entrega **bem alinhada** uma vista de que ninguém precisa. O alinhamento passa a sensação de que alguém pensou.

**O que a pessoa decide:** a pergunta, o que fica de fora, a cor de cada peça e a frase do título. A pessoa também assina o que se supõe. Nenhum assistente sabia que a medida sai na quinta quando chove.

## Um roteiro de quatro horas para a próxima semana
1. **Segunda, 30 minutos.** Escolha o desenho que mais gente abre. Mostre por cinco segundos a três pessoas e anote as respostas.
2. **Segunda, 20 minutos.** Escreva a pergunta dele em uma frase. Conte os "e".
3. **Terça, 90 minutos.** Com quem o fez, siga os passos 2 a 4. Guarde a lista do que saiu.
4. **Quarta, 30 minutos.** Escreva a lista de peça, ícone e cor. Use-a em tudo.
5. **Quinta, 40 minutos.** Troque uma figura de caixas e setas por uma matriz ou um exemplo com valor.
6. **Sexta, 30 minutos.** Repita os cinco segundos com outras três pessoas. Compare.

São quatro horas. Se as respostas da sexta não ficarem mais parecidas entre si, o conserto foi de aparência.

## Exercícios, do reconhecimento à demonstração
::: exercicio 1. Essencial, dominada ou nenhuma das duas?
Uma clínica fictícia tem quatro perguntas: quem acessa (Q), onde fica o prontuário (O), o que acontece se a rede cair (R) e que sistema fala com o laboratório (L). As visões possíveis são: Contexto (Q, L), 4 horas; Contêineres (L, R), 12; Implantação (O, R), 8; Sequência (R), 10. Classifique cada visão e dê o melhor conjunto.
:::
::: solucao
Só o Contexto responde Q, e só a Implantação responde O. As duas são essenciais. Juntas, respondem Q, L, O e R: a lista inteira, com 12 horas.

A Sequência é dominada pela Implantação: responde só a R, que a outra também responde, e custa mais. Os Contêineres não são dominados por nenhuma visão isolada, porque nenhuma outra responde L e R ao mesmo tempo. Mesmo assim ficam de fora, porque o **par** de essenciais já cobre as duas. Uma visão pode ser dispensável sem ser pior que nenhuma outra.
:::

::: exercicio 2. O parágrafo ou o desenho?
Manter um diagrama de componentes custa 30 horas por ano. Responder por escrito a uma pergunta sobre o interior de uma peça leva 2 horas. (a) A partir de quantas perguntas por ano o diagrama compensa? (b) A equipe recebe 20. Dê uma razão para desenhar mesmo que a conta empate ou perca por pouco, e uma para não desenhar mesmo que ganhe.
:::
::: solucao
(a) $n > 30/2 = 15$ perguntas por ano. (b) Com 20, o diagrama ganha: 30 horas contra 40.

Razão para desenhar mesmo perdendo: parte de quem precisaria não pergunta. Gente nova na equipe costuma adivinhar para não incomodar, e a pergunta que não foi feita não entra em $n$. Razão para não desenhar mesmo ganhando: se o interior da peça muda toda semana, o diagrama passa boa parte do ano errado, e uma resposta errada com cara de oficial custa mais que as duas horas. Uma saída intermediária é gerar o diagrama a partir do código, como recomenda o próprio guia do C4 para esse nível.
:::

::: exercicio 3. Que tipo de incoerência é esta?
Classifique cada achado como ausência, nome diferente, contradição de sentido ou exceção: (a) a Sequência chama de "Fila de reservas" o que a Implantação chama de "mq-res"; (b) o Contexto mostra a prefeitura recebendo relatórios, e nenhuma outra visão cita a prefeitura; (c) a Implantação põe o Cadastro na nuvem, e um texto do design diz "dados de leitores não saem da sede"; (d) a regra diz que toda peça tem um lugar na Implantação, e o aplicativo do celular da leitora não aparece lá.
:::
::: solucao
(a) Nome diferente. É barato e vem primeiro, porque sem ele as outras conferências não funcionam. (b) Ausência. Pode ser um erro da Sequência, que esqueceu o envio, ou um resto de uma ideia abandonada no Contexto. (c) Contradição de sentido, e a mais grave: uma pessoa vai decidir com base em um dos dois. Um programa que só procura nomes não a encontra. (d) Exceção. O celular é da leitora, e a equipe não decide onde ele fica. Reescreva a regra: "toda peça **que operamos** tem um lugar".
:::

::: exercicio 4. Duas a duas
Quatro peças, A, B, C e D, podem ficar na sede ou na nuvem. Há quatro exigências: A e B no mesmo lugar; B e C no mesmo lugar; C e D no mesmo lugar; D e A em lugares diferentes. (a) Mostre que quaisquer **três** exigências podem ser atendidas. (b) Mostre que as quatro não podem. (c) O que isso diz sobre conferir visões em trios?
:::
::: solucao
(a) Retire a exigência D-A: todas na sede atendem às outras. Retire A-B: ponha B, C e D na nuvem e A na sede; B-C e C-D valem, e D e A estão em lugares diferentes. Retire B-C: A e B na sede, C e D na nuvem. Retire C-D: A, B e C na sede, D na nuvem.

(b) As três primeiras obrigam A, B, C e D a ficarem todas no mesmo lugar. A quarta proíbe que D e A fiquem. Contradição.

(c) Conferir trios também não garante o conjunto. O exemplo se estende a qualquer tamanho: com $k$ peças em roda, $k-1$ exigências "no mesmo lugar" e uma "em lugares diferentes", todo grupo de $k-1$ exigências pode ser atendido e o conjunto não. Só percorrer a roda inteira, ou preencher a coluna "lugar" de uma lista central, resolve.
:::

::: exercicio 5. A receita gulosa e o tamanho das respostas
Prove que, se cada visão responde a **uma pergunta só**, ou seja, se todos os $A_v$ têm um elemento, a receita gulosa (menor custo por pergunta nova) encontra o conjunto mais barato.
:::
::: solucao
Se cada $A_v$ tem um elemento, cada visão responde a uma pergunta só. Então um conjunto que responde a tudo contém, para cada pergunta $q$, pelo menos uma visão com $A_v = \{q\}$. O custo mínimo é a soma, sobre as perguntas, do menor custo entre as visões que respondem a cada uma, porque nenhuma visão ajuda em duas.

A receita compara custos divididos por um, ou seja, os próprios custos. A primeira visão que ela escolhe para $q$ é a mais barata entre as que respondem a $q$: se houvesse outra mais barata, ela teria razão menor e viria antes. Depois disso, $q$ está respondida, e as demais visões de $q$ têm ganho zero e não entram. A receita gasta exatamente a soma dos mínimos.

A prova combina com o resultado de Chvátal: a perda possível cresce com o tamanho da maior resposta, e com tamanho um não há perda.
:::

::: exercicio 6. Quando uma visão ajuda a outra
O teorema do ganho decrescente supõe que o valor de um conjunto é a soma dos pesos das perguntas respondidas. Construa um exemplo pequeno em que o ganho de uma visão **cresce** com a presença de outra, e diga que premissa ele quebra.
:::
::: solucao
Dê valor à **confiança**. Uma pergunta respondida por uma visão vale 1. Se duas visões independentes respondem à mesma pergunta e concordam, vale 3, porque alguém passa a poder agir sem confirmar.

Sozinha, a Sequência acrescenta 1 a um conjunto vazio na pergunta "o que para junto". Com os Contêineres já presentes, ela leva o valor de 1 para 3 e acrescenta 2. O ganho cresceu de 1 para 2.

A premissa quebrada é a de que uma segunda resposta à mesma pergunta não vale nada. Ela é razoável para informar e falsa para conferir. Em decisões caras de reverter, a redundância escolhida de propósito é uma visão a mais bem gasta, desde que as duas tenham sido feitas a partir de fontes diferentes. Duas cópias da mesma anotação concordam sempre.
:::

## Um caso de qualificação: o posto que parou no sábado
::: exercicio 7. O parecer sobre o conjunto
Uma rede fictícia de 40 postos de saúde vai trocar o sistema de vacinação. O design foi aprovado com quatro visões: Contexto, Contêineres, Componentes e Sequência. A regra interna pede "no mínimo quatro". No primeiro sábado de campanha, a internet de 11 postos caiu. O sistema não registrou doses por cinco horas, e as equipes anotaram em papel.

A comissão que investiga recebeu estes fatos:

1. A Sequência mostra "Posto grava dose no Servidor central", com uma nota pequena: "assume rede disponível".
2. Os Contêineres mostram um "Banco local do posto". A equipe diz que ele foi cortado do escopo em março.
3. A ata da aprovação registra uma pergunta de uma enfermeira: "e no posto da serra, onde a rede vive caindo?". A resposta anotada foi "ver diagrama de contêineres".
4. O diagrama de Componentes consumiu 60 das 100 horas gastas em desenho. Não há registro de quem o tenha lido.
5. Um fornecedor oferece uma ferramenta que gera todas as visões a partir do código e "garante coerência".
6. A direção quer mudar a regra para "no mínimo seis visões, incluindo implantação".

Escreva um parecer de uma página: o que falhou no conjunto, o que responder à direção e ao fornecedor, e o que mudar na regra. Diga o que você ainda precisa saber.
:::
::: solucao Uma resposta defensável, comentada
**O que falhou.** Havia uma pergunta com dona: o que acontece quando a rede cai? Ela apareceu na ata, e não na lista que guiou a escolha das visões. A resposta existia em dois desenhos que se contradiziam. A Sequência supunha rede. Os Contêineres prometiam um banco local que já não existia. Cada um, sozinho, parecia correto. A enfermeira recebeu como resposta o desenho **errado**, de boa-fé.

O corte de março deveria ter disparado o "vale até" dos Contêineres. A ausência desse gatilho é o defeito de processo. A nota "assume rede disponível" mostra que alguém sabia; faltou o caminho até quem perguntava.

**À direção.** Seis visões não teriam evitado o sábado. A de implantação ajudaria, se alguém comparasse as duas que já existiam. Com seis, são 15 pares para conferir, contra 6. A regra proposta aumenta o trabalho e não obriga ninguém a responder à enfermeira.

**Ao fornecedor.** A ferramenta garante que os desenhos concordam com o código. O código fazia o que a Sequência mostrava. Ela teria tirado o banco local do desenho, o que já seria uma ajuda real. Não teria perguntado se o posto da serra pode ficar sem registrar. Vale um teste pequeno, para nomes e presença de peças.

**A regra nova.** Três linhas: toda pergunta feita na aprovação entra na lista, com dona e resposta apontada; cada mudança de escopo diz que visões deixa vencidas; antes de aprovar, a equipe narra **um caso com falha** com o dedo no desenho, na frente de quem trabalha no posto.

**O que ainda falta saber.** Quantas doses ficaram sem registro e se foram recuperadas. Quem decidiu o corte de março e quem foi avisado. Se outros postos têm rede instável. Se a pessoa que respondeu "ver diagrama" sabia do corte, sem transformar isso em caça a culpado.

**Outra resposta boa discordaria** quanto a manter uma lista mínima. Em 40 postos com equipes diferentes, um mínimo comum que inclua "o que acontece quando falha" protege quem não tem voz na reunião. A defesa é forte, desde que a lista seja de perguntas.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Diagnóstico | "Faltou o diagrama de implantação" | Aponta a contradição entre Sequência e Contêineres | Liga a contradição ao corte de março e à pergunta sem dona |
| Resposta à direção | Aceita ou recusa sem conta | Mostra que quantidade não responde perguntas | Traz os pares a conferir e oferece uma regra verificável |
| Fornecedor | "Ferramenta resolve" ou "não serve" | Separa o que ela confere do que não confere | Propõe um teste com critério de sucesso |
| Pessoas | A enfermeira não aparece | É citada como quem perguntou | Passa a fazer parte da conferência |
| Honestidade | Conclui tudo | Lista o que falta | Diz que informação faria mudar o parecer |

::: exercicio 8. Conte os "e"
Uma cooperativa de reciclagem mostra um desenho com 22 caixas. O título é "Visão geral do sistema de triagem". Quem o fez diz que ele mostra "por onde o material anda, que sensor custa mais e quem é chamado quando a esteira para". (a) Quantas vistas há aí, e que forma cada uma pede? (b) Escreva um título com achado para uma delas, com número inventado e dito como tal. (c) Uma caixa mostra o logotipo do fabricante da esteira. O que você pergunta antes de tirá-la?
:::
::: solucao
(a) Três. O caminho do material pede um fluxo ou, melhor, um lote seguido do começo ao fim. O custo dos sensores pede uma tabela ou barras: não há seta nenhuma nessa pergunta. Quem é chamado pede uma matriz de ocorrência, resposta e pessoa.

(b) Por exemplo: "Dois dos nove sensores levam metade do custo" (números inventados). Serve se alguém puder dizer "não é verdade". "Custo dos sensores" não serve.

(c) "Que informação só existe nesta caixa?" Pode haver um contrato, um telefone ou uma garantia que ninguém escreveu em outro lugar. Se houver, ela vai para a tabela certa antes de sair do desenho.

**Correção, de 0 a 5.** Separa três perguntas (1). Não usa caixas e setas nas três (1). O título pode ser negado (1). Diz que o número é inventado (1). Pergunta antes de cortar (1).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Conferir as visões narrando um cenário inteiro encontra contradições que a conferência par a par não encontra?

**Método.** Prepare um design com três visões e seis contradições plantadas: três entre pares e três em ciclo, como a do triângulo. Sorteie duplas em dois grupos. Um recebe uma lista de regras por par. O outro recebe três cenários para narrar com o dedo no desenho. O tempo é igual para todos.

**Dado.** Contradições encontradas de cada tipo, alarmes falsos e tempo até a primeira. Registre o protocolo antes de começar.

**Análise.** Compare os dois tipos separadamente. A hipótese é de cruzamento: a lista vence nos pares, e a narração, nos ciclos. Se a narração vencer nos dois, a lista de regras perde boa parte da razão de existir.

**Ameaças à validade.** Contradição plantada é mais nítida que a natural. Estudantes não conhecem o domínio e não compensam em silêncio, como faz gente experiente; repita com profissionais. E dupla conversa, o que ajuda a narração mais do que a lista.

**Tamanho.** Com seis contradições por dupla, cerca de 20 duplas por grupo permitem enxergar diferenças grandes, e só elas. Um piloto com quatro duplas diz se o texto está claro.

# lembrar
## O que está firme, o que foi medido e o que é conselho
**Firme, porque é prova.** O ganho de respostas de uma visão nova nunca aumenta quando o conjunto cresce. Visões podem concordar duas a duas e descrever um sistema impossível. Quando todas compartilham só um centro comum, conferir com o centro resolve.

**Medido, com limites.** Defeitos de coerência passam despercebidos, por estudantes e por profissionais. Especialistas com plantas sobrepostas acharam cerca de 40% dos choques plantados. Trabalhar com código que contradiz o desenho dobrou o tempo médio e baixou o acerto, com efeito de tempo bem menor entre profissionais. A maioria das diferenças entre desenho e código em dois sistemas era exceção aceita.

**Conselho de quem faz.** A ficha do conjunto, os quatro tipos de pergunta, as três gavetas da triagem e a regra de narrar um cenário são propostas da aula, montadas a partir dessas fontes.

**Sem medida que tenhamos encontrado.** Se equipes que escolhem visões por perguntas constroem sistemas melhores do que equipes com lista fixa. Procuramos e não achamos um estudo que compare as duas políticas pelo resultado.

## A discussão de fundo: o conjunto descreve ou combina?
Para uma tradição, as visões descrevem um sistema que já está decidido. A coerência, então, é um teste de qualidade da descrição, e uma ferramenta pode cuidar dela.

Para outra, as visões são o lugar em que pessoas diferentes **negociam** o sistema. A Sequência defende a rapidez, a segurança defende a separação, e a contradição entre as duas é a conversa que precisava acontecer. Nesse olhar, o triângulo impossível é o melhor resultado possível de uma conferência: ele mostrou, antes de gastar dinheiro, que três exigências sensatas não cabem juntas.

As duas têm razão em momentos diferentes. No começo do design, uma contradição é informação, e alguém precisa decidir qual exigência cede. Depois da aprovação, a mesma contradição é um risco para quem vai agir com base em um dos desenhos. A data da aprovação na capa do documento diz em qual dos dois momentos você está.

## Três perguntas abertas
::: aberto Um programa consegue achar a contradição de sentido?
**Por que está aberta:** o trabalho de Keim e colegas detecta bem o que não foi citado e mal o que falta no modelo, e deixa as relações para depois [@keim2023, p. 9-10]. O estudo com modelos de linguagem viu mais acordo com especialistas justamente nos documentos melhores, e as autorias pedem mais análise antes de generalizar [@elberzhager2026, p. 2].
**Método:** reunir designs reais com contradições confirmadas pelas equipes e medir quantas um programa encontra, com que taxa de alarme falso.
**Ameaça:** equipes mostram os designs de que se orgulham. **O que mudaria a conclusão:** acerto alto em documentos ruins, onde a ajuda faz falta.
:::

::: aberto Quanto a contradição entre visões custa, separada da que existe entre desenho e código?
**Por que está aberta:** os estudos com medida de esforço que encontramos comparam documentação e código. Os profissionais ouvidos por Ali e colegas não sabem quantificar o efeito [@ali2017, p. 238-239].
**Método:** repetir o desenho de Knodel com o mesmo código e duas documentações, uma coerente e outra com contradição entre visões.
**Ameaça:** quem lê código rápido ignora os desenhos. **O que mudaria a conclusão:** se só quem não lê código for afetado, a conferência é um serviço para a operação e a gestão, e o orçamento dela deveria vir de lá.
:::

::: aberto Quem deveria assinar a lista de perguntas?
**Por que está aberta:** o conjunto é ótimo para a lista que recebe. Não encontramos estudo que compare listas montadas por quem projeta com listas montadas com quem usa e opera.
**Método:** no mesmo projeto, duas listas independentes; seis meses depois, contar quais incidentes cada uma teria coberto.
**Ameaça:** incidentes são raros. Junte vários projetos. **O que mudaria a conclusão:** listas iguais nos dois grupos.
:::

## O que faria esta aula mudar de conselho
Se manter um desenho passasse a custar quase nada, com geração automática confiável, a parte de **economia** perderia força, e valeria a pena ter visões sob demanda, feitas na hora da pergunta. A cobertura continuaria de pé: alguém precisa saber o que perguntar. E a coerência ficaria mais importante, porque desenhos baratos se multiplicam.

## Leve isto para a segunda-feira
1. Abra o design mais recente da equipe. Escreva ao lado de cada desenho o nome de quem o usou no último mês. Os que ficarem sem nome vão para a tabela "fora do conjunto".
2. Escreva as perguntas que apareceram nas atas de aprovação. Marque as que não têm resposta apontada.
3. Procure a mesma peça com dois nomes. Conserte hoje: é o que permite todo o resto.
4. Escolha um caso **com falha** e narre, com o dedo passando por todas as visões. Convide alguém que opera ou atende.
5. Escreva uma contradição conhecida que vocês decidiram manter, com dono e com o acontecimento que a reabre.

**Quando não usar.** Um sistema com uma peça e três pessoas não precisa de ficha: um desenho e uma conversa resolvem. Um protótipo de uma semana também não. E, se um contrato ou um regulador exige uma lista fixa de visões, entregue a lista. Use a escolha por perguntas para decidir em quais delas investir o cuidado.
