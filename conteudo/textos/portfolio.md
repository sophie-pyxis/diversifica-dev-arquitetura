# ideia
## O que muda quando você troca a lista pelo conjunto
Uma lista de prioridades responde "qual destes vale mais?". Um portfólio responde "que combinação, nesta ordem, com esta gente, vale mais?". As duas perguntas dão a mesma resposta em um caso só: quando os itens não se tocam.

Escreva isso com letras. Seja $v(S)$ o valor de fazer um conjunto $S$ de iniciativas. Se os itens são independentes, o valor do conjunto é a soma dos valores:

$$ v(S) = \sum_{i \in S} v(\{i\}) $$

Toda nota individual, por mais caprichada, supõe essa igualdade. Na rede Raiz ela falha logo no primeiro par. A receita digital sozinha não funciona, e por isso $v(\{\text{receita}\}) = 0$. Com o cadastro, vale 45 por semana. A diferença entre os dois lados da igualdade tem nome, **interação**, e nenhum ajuste nas notas a recupera.

::: definicao Portfólio, nesta aula
O conjunto de tudo o que disputa a mesma capacidade: iniciativas novas, trabalho que mantém o que já existe e pedidos pequenos. Junto com ele vêm três informações que não moram em item nenhum: **quem depende de quem**, **quanto da capacidade já está ocupada** e **o que os itens têm em comum quando dão errado**.
:::

A definição é mais larga que a de alguns manuais, de propósito. A metodologia brasileira para a tecnologia do governo federal, publicada em 2013 com base no padrão do PMI, já fala em projetos, programas "e outros trabalhos", em andamento ou planejados, relacionados entre si ou não [@sisp2013, p. 12]. O "outros trabalhos" é a parte que costuma sumir na hora da planilha, e é a metade desta aula.

## Portfólio, programa e fila não são a mesma coisa
Três palavras vizinhas se confundem na mesma reunião, e a confusão tem preço.

| Palavra | O que junta | Quando acaba | Quem decide |
|---|---|---|---|
| Projeto | Um trabalho com começo, fim e resultado | Na entrega | Quem responde pelo resultado |
| Programa | Projetos que só dão o benefício juntos | Quando o benefício aparece | Quem responde pelo benefício comum |
| Portfólio | Tudo o que disputa a mesma capacidade | Não acaba | Quem responde pela capacidade |
| Fila | Pedidos à espera, na ordem combinada | Quando esvazia, se esvaziar | Quem atende, com uma regra |

A revisão de Aarhus lembra que boa parte da literatura separa as duas do meio assim: em um portfólio, os projetos seriam independentes; em um programa, dividiriam o mesmo objetivo. E registra que há quem discorde, porque os níveis se misturam [@hansen2018, p. 4-5]. A Raiz mostra a mistura. Cadastro e receita formam um pequeno programa, com um benefício que só existe com os dois. A loja está fora dele. Os três dividem uma equipe, e por isso estão no mesmo portfólio.

O preço da confusão aparece no orçamento. Tratado como portfólio, o par é julgado item a item, e o cadastro perde. Tratada como programa, a loja entra em um pacote com o qual não tem relação técnica, e ninguém consegue cancelá-la sozinha. **Dê o nome certo ao laço antes de escolher quem senta à mesa.**

## A palavra veio das finanças e perdeu peças no caminho
A ideia de escolher a combinação, e não o melhor item, ficou famosa com Harry Markowitz, em 1952. O risco de uma carteira depende de como os ativos se movem **juntos**: dois papéis arriscados que caem em dias diferentes formam uma carteira mais calma que cada um. A revisão de Lars Kristian Hansen e Per Svejvig, da Universidade de Aarhus, registra que a literatura de portfólio de projetos se declara herdeira dessa teoria [@hansen2018, p. 4].

Hélio Rodrigues Costa levou a herança a sério. Na tese de doutorado que defendeu na COPPE, da Universidade Federal do Rio de Janeiro, ele adaptou o modelo a projetos de software e listou o que não se transporta [@costa2011, p. 54]. O quadro junta as diferenças que ele aponta a outras duas, que são desta aula.

| Na carteira de ações | No portfólio de projetos | De quem é a observação |
|---|---|---|
| Há histórico de retornos para estimar risco e correlação | Cada projeto é único, sem série histórica | Costa |
| Quem investe não muda o preço do ativo | A equipe age sobre o risco e muda o resultado | Costa |
| Dá para comprar 3% de um papel | Três por cento de um cadastro único não servem para nada | aula |
| Comprar um papel não impede o outro de existir | Um projeto pode ser a condição do outro | aula |

A última linha inverte o conselho. Em finanças, o problema da dependência é o risco comum, e a saída é espalhar. Em projetos, a dependência é também **ordem**, e a saída é sequência.

## Cinco relações que se escondem atrás da palavra "depende"
Quando alguém diz "isto depende daquilo", pergunte qual das cinco. Cada uma pede outra ação.

| Relação | Frase de teste | Na Raiz | O que fazer |
|---|---|---|---|
| Precede | "Sem A pronto, B não começa ou não funciona" | Cadastro e receita | Ordenar; procurar a menor parte de A que serve |
| Divide gente | "A e B precisam da mesma pessoa" | As três iniciativas | Contar horas; uma por vez na pessoa escassa |
| Vale mais junto | "Com A feito, B rende mais" | Receita e loja, se a loja vender com receita | Avaliar o par, e não cada um |
| Vale menos junto | "Com A feito, B rende menos" | Dois avisos ao cliente que dizem o mesmo | Escolher um |
| Falha junto | "O que derruba A derruba B" | Tudo o que usa o mesmo fornecedor | Limitar a exposição |

A lista é uma síntese desta aula. A pesquisa não tem uma classificação única. Isabel del Águila, José del Sagrado e Alfonso Bosch, da Universidade de Almería, revisaram o problema parecido de escolher requisitos para a próxima versão de um software. Dizem que não há um conjunto unificado de tipos, que alguns são difíceis de entender e que para outros não se acha projeto em que tenham sido usados [@aguila2025, p. 3]. Prefira cinco frases que a equipe consegue testar a vinte categorias que ninguém distingue.

```svg alt="Cinco linhas, uma para cada relação entre A e B: uma seta; uma pessoa entre as duas; caixas encostadas com um sinal de mais; caixas sobrepostas; um raio que atinge as duas" legenda="Cada linha é um sentido da palavra depende. Antes de resolver uma dependência, diga em qual das cinco linhas ela está: a ação muda."
<svg viewBox="0 0 400 370" font-family="system-ui"><rect width="400" height="370" fill="#0f1419"/><text x="178" y="38" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">precede</text><text x="178" y="60" font-size="15" fill="#a9b7c6" text-anchor="start">B espera A</text><rect x="16" y="24" width="40" height="40" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><rect x="112" y="24" width="40" height="40" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="36" y="50" font-size="15" fill="#e6edf3" text-anchor="middle">A</text><text x="132" y="50" font-size="15" fill="#e6edf3" text-anchor="middle">B</text><path d="M58 44H102" stroke="#6aaeff" stroke-width="2.5"/><path d="M111 44l-10 -6v12z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M58 44H102"/></circle><path d="M16 78H384" stroke="#2b3644" stroke-width="1.5"/><text x="178" y="108" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">divide gente</text><text x="178" y="130" font-size="15" fill="#a9b7c6" text-anchor="start">uma pessoa, dois lados</text><rect x="16" y="94" width="40" height="40" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><rect x="112" y="94" width="40" height="40" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="36" y="120" font-size="15" fill="#e6edf3" text-anchor="middle">A</text><text x="132" y="120" font-size="15" fill="#e6edf3" text-anchor="middle">B</text><circle cx="84" cy="102" r="7" fill="#facc15"/><path d="M72 130q0 -18 12 -18t12 18z" fill="#facc15"/><path d="M16 148H384" stroke="#2b3644" stroke-width="1.5"/><text x="178" y="178" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">vale mais junto</text><text x="178" y="200" font-size="15" fill="#a9b7c6" text-anchor="start">1 + 1 dá 3</text><rect x="24" y="164" width="40" height="40" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><rect x="104" y="164" width="40" height="40" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="44" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">A</text><text x="124" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">B</text><text x="84" y="192" font-size="24" fill="#34d399" text-anchor="middle" font-weight="700">+</text><path d="M16 218H384" stroke="#2b3644" stroke-width="1.5"/><text x="178" y="248" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">vale menos junto</text><text x="178" y="270" font-size="15" fill="#a9b7c6" text-anchor="start">1 + 1 dá 1</text><rect x="40" y="230" width="48" height="40" rx="7" fill="#2a2140" stroke="#c084fc" stroke-width="2.5"/><rect x="72" y="238" width="48" height="40" rx="7" fill="#2a2140" stroke="#c084fc" stroke-width="2.5" fill-opacity=".6"/><text x="54" y="254" font-size="15" fill="#e6edf3" text-anchor="middle">A</text><text x="106" y="266" font-size="15" fill="#e6edf3" text-anchor="middle">B</text><path d="M16 288H384" stroke="#2b3644" stroke-width="1.5"/><text x="178" y="318" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">falha junto</text><text x="178" y="340" font-size="15" fill="#a9b7c6" text-anchor="start">uma causa derruba as duas</text><rect x="16" y="310" width="40" height="36" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><rect x="112" y="310" width="40" height="36" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="36" y="334" font-size="15" fill="#e6edf3" text-anchor="middle">A</text><text x="132" y="334" font-size="15" fill="#e6edf3" text-anchor="middle">B</text><path d="M84 298L58 316M84 298L110 316" stroke="#fb8b8b" stroke-width="3"/><circle cx="84" cy="300" r="6" fill="#facc15"/></svg>
```

Quanto isso é comum? Pär Carlshamre e colegas estudaram cinco conjuntos de 20 requisitos prioritários, de cinco produtos de cinco empresas. Só uns poucos requisitos não tinham relação com outro. E cerca de 20% deles respondiam por 75% das interdependências [@carlshamre2001]. São requisitos dentro de um produto, e não iniciativas de uma empresa, e só cem itens ao todo. A concentração é a parte útil: não é preciso mapear tudo com o mesmo cuidado. Ache os poucos itens de que muitos dependem.

## Duas escolas, e a reunião da Raiz tem as duas
Hansen e Svejvig compararam os dez textos mais citados de todos os tempos com os dez mais citados entre 2013 e 2018. Os primeiros tratam o portfólio como instrumento de controle: critérios, fases, seleção ótima. Nos recentes, a palavra que mais cresce é **incerteza**, e aparecem a negociação, a política e as pessoas [@hansen2018, p. 27-31]. Vinte textos são poucos, e os autores avisam. A tensão que eles descrevem, qualquer pessoa que já esteve em um comitê reconhece.

- Para a **escola da seleção**, o portfólio é um problema de decisão. Falta informação e falta método. Se a conta for boa, a decisão será.
- Para a **escola da prática**, o portfólio é um lugar onde áreas negociam. A conta entra como argumento, e gente influente protege projetos de estimação.

Julian Kopmann, Alexander Kock e Catherine Killen propõem uma ponte. A estratégia anda com dois pés, dizem, citando Mintzberg e Waters: um planejado e outro que emerge do que as pessoas fazem. O portfólio precisa cascatear a intenção e também **perceber** o que apareceu sem ter sido pedido [@kopmann2017, p. 5-6]. Os seis pedidos pequenos do desafio são isso. Podem ser ruído. Podem ser quatro vendedoras avisando, cada uma do seu jeito, que o sistema de vendas parou de servir.

## O que fica para as vizinhas
Classificar gastos em manter, evoluir e inovar é assunto de [aula:investir]. A regra da razão entre perda e prazo, com seus limites, está em [aula:wsjf] e [aula:wsjfconta]. O efeito de abrir frentes demais é de [aula:wip] e [aula:multitarefa]. Como achar a dependência que ninguém contou está em [aula:dependencia]. E a decisão de parar tem aula própria, [aula:matar]. Aqui fica o que só aparece quando as três coisas estão na mesma mesa: ordem, reserva e soma.

# imagine
## O que a mudança ensina e o que ela não mostra
**Onde acerta.** Ninguém dá nota à estante. Ela não é urgente, não é bonita e não vai servir o jantar. Mesmo assim, ela sai primeiro. O valor dela, naquela manhã, é o caminho que ela abre. É o que acontece com o cadastro único.

**Onde engana.** No caminhão, todo mundo vê o sofá na frente da caixa. Em uma empresa, a dependência mora na cabeça de duas pessoas, e uma delas está de férias. A mudança também tem fim: às seis da tarde o apartamento está vazio. O portfólio não esvazia. Chega caixa nova enquanto você carrega as outras.

**O que esconde.** Alguém precisa continuar cozinhando, cuidando das crianças e atendendo o telefone durante o dia da mudança. A história não fala dessa pessoa. No portfólio, ela é a sustentação. Quando o plano esquece dela, quem faz esse trabalho carrega caixas depois do expediente.

# preveja
## Com a dependência na folha, a maioria ainda erra
A pergunta da primeira passada dá todas as informações em cinco linhas. Muita gente responde "loja". Existe pesquisa sobre esse tipo de erro, e ela traz uma surpresa sobre os remédios.

Catherine Killen, da Universidade de Tecnologia de Sydney, deu a estudantes de pós-graduação uma carteira fictícia de 26 projetos ligados entre si e 15 minutos para cortar 10% do orçamento. Havia uma resposta melhor que todas. Os grupos, sorteados, receberam as mesmas dependências em três formatos: uma lista em tabela, uma matriz e um desenho em rede, com nós e setas.

| Formato | Acertos no estudo de 2013 (104 pessoas) | Acertos no estudo de 2017 (480 pessoas) |
|---|---|---|
| Lista em tabela | 16,7% | 17% |
| Matriz de dependências | 27,0% | 16% |
| Desenho em rede | 35,1% | 33% |

Os números vêm dos dois artigos [@killen2013, p. 25; @killen2017, p. 27-28]. Leia três coisas.

1. **Dois terços erraram com o melhor formato.** O desenho ajuda e não resolve.
2. **A rede se confirmou.** Com uma amostra quase cinco vezes maior, a vantagem dela continuou, com diferença estatisticamente clara.
3. **A matriz não se confirmou.** No primeiro estudo ela parecia melhor que a lista. No segundo, empatou. Quem tivesse comprado a matriz em 2013 teria comprado ruído.

São estudantes, com projetos inventados, dependências todas iguais e pouco tempo. A autora diz isso com clareza [@killen2017, p. 1]. O resultado autoriza um hábito barato, desenhar a rede antes de votar, e não uma promessa.

::: experimento Teste na próxima reunião
Escolha dez itens do seu plano e peça a três pessoas que escrevam, em separado, as dependências entre eles. Compare as listas. O número de setas que só uma pessoa conhecia é a melhor medida do risco que o plano não mostra. Depois desenhe a rede única e refaça a ordem. Anote quantas posições mudaram.
:::

## "Vai caber" é a outra previsão que falha
O slide com 100% de uso não nasce de má-fé. Quem planeja vê os projetos, que têm nome, e não vê a rotina, que não tem. O dado que corrige a intuição existe há décadas.

Magne Kristoffer Davidsen e John Krogstie, da Universidade Norueguesa de Ciência e Tecnologia, repetiram em 2008 um levantamento feito no país em 1993, 1998 e 2003. Responderam 79 organizações, e 67 respostas serviram. O tempo da área de sistemas se dividia assim: 34,9% em manutenção e 21,1% em desenvolvimento. O resto ia para operação, apoio a quem usa e outras tarefas [@davidsen2010, p. 713-714]. E parte do "desenvolvimento" era troca de sistema velho por novo: dos 94 sistemas em construção, 60 substituíam algum existente [@davidsen2010, p. 712].

Olhando a série longa que os autores reuniram, a manutenção fica quase sempre entre metade e dois terços do trabalho somado de manter e desenvolver, da pesquisa americana de 1980 à norueguesa de 2008, com tecnologias muito diferentes [@davidsen2010, p. 712-713]. A resposta foi de 28%, em um país só. Ainda assim, o recado para a previsão é forte: **se o seu plano diz que a rotina ocupa 5%, a pergunta não é se ele está errado, e sim onde a rotina está escondida.**

Dois cuidados. Boa parte dessa manutenção é melhoria pedida por quem usa, e não conserto. Tratar o número como desperdício é um erro que os próprios autores combatem [@davidsen2010, p. 707-708]. E a parcela da sua equipe pode ser outra. Os 30% da Raiz são inventados, e os da Noruega são da Noruega.

## Quem fica em primeiro costuma estar superestimado
Uma previsão falha mesmo quando ninguém exagera. Suponha três iniciativas que valem, de verdade, 20 por semana cada. As estimativas erram 10 para mais ou 10 para menos, com a mesma chance, sem viés nenhum. A carteira escolhe a maior estimativa.

A chance de pelo menos uma das três ter saído com 30 é $1 - (1/2)^3 = 7/8$. Então o número da vencedora é 30 em sete de cada oito vezes, e 10 na que resta: em média, $30 \times 7/8 + 10 \times 1/8 = 27{,}5$. O valor verdadeiro continua sendo 20. A escolha transformou erro honesto em promessa inflada, porque **escolher o maior número também escolhe o maior erro para cima**.

O efeito cresce com o número de candidatas e com o tamanho da incerteza. Duas defesas custam pouco. Compare, um ano depois, o prometido com o medido das que foram aprovadas, e use a diferença média como desconto no ano seguinte. E desconfie mais do primeiro lugar que venceu por uma estimativa grosseira do que do segundo, que tem um dado medido por trás.

## O pequeno parece grátis
A terceira intuição que falha é sobre tamanho. Um pedido de uma semana não merece reunião. Seis pedidos de uma semana também não, porque cada um continua sendo de uma semana. A soma não aparece em lugar nenhum, já que ninguém é dono dela.

O economista Alfred Kahn deu nome ao fenômeno em 1966: **tirania das pequenas decisões**. O ecólogo William Odum conta o exemplo dele. A maioria dos moradores de Ithaca, no estado de Nova York, preferiria manter o trem. Cada um, em cada viagem, escolheu carro, avião ou ônibus. O trem acabou, e a pergunta "queremos o trem?" nunca foi feita a ninguém [@odum1982, p. 728]. Odum aplica a ideia a pântanos drenados pedaço a pedaço: ninguém decidiu perder metade deles.

Em um portfólio, a pergunta que não foi feita é "queremos gastar um trimestre no sistema de vendas?". Talvez a resposta seja sim. O problema é ela ter sido dada sem que alguém ouvisse a pergunta.

# rodar
## A conta de Vera é um problema conhecido há meio século
O que a rede Raiz resolve em uma reunião tem nome na teoria de sequenciamento: uma máquina só, tarefas com peso e duração, e algumas que precisam vir antes de outras. O peso $w_j$ é a perda por semana, $p_j$ é a duração, e $C_j$ é a semana em que a tarefa fica pronta. Procura-se a ordem que minimiza

$$ \sum_j w_j\, C_j $$

Para a fila cadastro, receita e loja: $30 \times 10 + 45 \times 15 + 20 \times 20 = 1.375$, o número da primeira passada.

Sem dependências, a melhor ordem é a da razão $w_j/p_j$, da maior para a menor, regra conhecida pelo nome de Smith [@correa2005, p. 1005].

::: demonstracao Por que a razão funciona sem dependências
Pegue duas tarefas vizinhas na fila, $a$ antes de $b$, e troque as duas de lugar. As outras não mudam de data. A tarefa $a$ termina $p_b$ semanas mais tarde e custa $w_a p_b$ a mais. A tarefa $b$ termina $p_a$ semanas mais cedo e custa $w_b p_a$ a menos. A troca compensa quando $w_b p_a > w_a p_b$, isto é, quando $w_b/p_b > w_a/p_a$. Se a fila não está em ordem de razão, existe um par de vizinhas em que a troca melhora. Logo, a fila ótima está em ordem de razão.
:::

A prova mostra onde a dependência atrapalha. Trocar vizinhas deixa de ser permitido quando uma precisa da outra. A razão 9 da receita continua verdadeira e deixa de ser utilizável.

## O que entra na conta é o bloco, e não o item
Vera juntou cadastro e receita e dividiu: $75/15 = 5$. Não foi um truque. Em 1975, Jeffrey Sidney provou que essa é a forma do problema [@correa2005, p. 1007].

Chame de **conjunto inicial** um grupo de tarefas que já traz dentro dele tudo de que precisa. {Cadastro} é inicial. {Cadastro, receita} é inicial. {Receita} não é. A razão de um grupo é a soma das perdas dividida pela soma dos prazos.

::: teorema Decomposição de Sidney [@correa2005, p. 1007]
Entre todos os conjuntos iniciais, pegue um de maior razão. Existe uma fila ótima que faz todo esse conjunto antes do resto. Repita com o que sobrou.
:::

Na Raiz, os conjuntos iniciais têm estas razões: {cadastro}, 3; {loja}, 4; {cadastro, receita}, 5; {cadastro, loja}, $50/15 \approx 3{,}3$; os três, $95/20 = 4{,}75$. O maior é 5. Cadastro e receita vão na frente, juntos.

A intuição vem da mesma troca de vizinhas, feita com blocos no lugar de itens. Um bloco com razão maior merece passar na frente de outro com razão menor, desde que leve os seus pré-requisitos dentro.

O teorema tem uma consequência para a conversa. **O habilitador não ganha uma nota própria. Ele muda de grupo.** Discutir se o cadastro "vale 3 ou vale 8" é perda de tempo. A pergunta é com quem ele anda.

## Seis iniciativas, 60 filas possíveis
Com três itens, dá para testar tudo no quadro. Com mais, a intuição se perde. O programa acrescenta à Raiz três iniciativas inventadas: um convênio que precisa da receita, uma entrega em casa que precisa da loja e um aviso curto que não precisa de nada. Ele lista todas as filas que respeitam as dependências e compara a melhor com a que sai da regra item a item, em que se escolhe sempre, entre as livres, a de maior razão.

```python rodar
from itertools import permutations

itens = {  # perda por semana, semanas, depende de
    "cadastro": (30, 10, []),
    "receita": (45, 5, ["cadastro"]),
    "convênio": (50, 8, ["receita"]),
    "loja": (20, 5, []),
    "entrega": (24, 4, ["loja"]),
    "aviso": (6, 1, []),
}


def espera(fila):
    tempo = total = 0
    for nome in fila:
        perda, semanas, _ = itens[nome]
        tempo += semanas
        total += perda * tempo
    return total


def permitida(fila):
    return all(fila.index(d) < fila.index(n) for n in fila for d in itens[n][2])


def item_a_item():
    fila = []
    while len(fila) < len(itens):
        livres = [n for n in itens if n not in fila and all(d in fila for d in itens[n][2])]
        fila.append(max(livres, key=lambda n: itens[n][0] / itens[n][1]))
    return fila


def todas():
    return [f for f in permutations(itens) if permitida(f)]


filas = todas()
print("filas permitidas:", len(filas), "de 720")
for nome, f in (
    ("melhor", min(filas, key=espera)),
    ("pior", max(filas, key=espera)),
    ("razão item a item", item_a_item()),
):
    print(f"{nome}: {espera(f)}")
    print("  ", " > ".join(f))
```

A regra item a item pega a loja logo no começo, porque 4 é mais que 3. Custa 3.741, contra 3.628 da melhor fila. O cadastro só aparece depois de dez semanas, e atrás dele esperam 95 por semana de receita e convênio.

Confira com Sidney. Os blocos são {aviso}, com razão 6; {cadastro, receita, convênio}, com $125/23 \approx 5{,}4$; e {loja, entrega}, com $44/9 \approx 4{,}9$. Nessa ordem, sai a fila que o programa achou testando as 60.

```svg alt="Duas filas de 33 semanas. Na melhor, o cadastro, a receita e o convênio vêm antes da loja e da entrega. Na outra, loja e entrega vêm antes, e a receita termina na semana 25" legenda="Cada fila tem as mesmas 33 semanas de trabalho. O azul anda junto porque um pedaço precisa do outro. A bandeira mostra quando a receita fica pronta."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">O bloco inteiro passa na frente</text><text x="15" y="56" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">melhor fila: 3.628</text><rect x="15.0" y="94" width="11.2" height="38" fill="#5a5320" stroke="#facc15" stroke-width="2"/><rect x="26.2" y="94" width="112.0" height="38" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="82.2" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">cadastro</text><rect x="138.2" y="94" width="56.0" height="38" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="166.2" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">receita</text><path d="M194.2 94V68" stroke="#facc15" stroke-width="2"/><text x="188.2" y="82" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">receita na 16</text><rect x="194.2" y="94" width="89.6" height="38" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="239" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">convênio</text><rect x="283.8" y="94" width="56.0" height="38" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="311.8" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">loja</text><rect x="339.8" y="94" width="44.8" height="38" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M15 140H385"/></circle><path d="M15 140H385" stroke="#64748b" stroke-width="2"/><text x="15" y="158" font-size="15" fill="#a9b7c6" text-anchor="start">0</text><text x="384.6" y="158" font-size="15" fill="#a9b7c6" text-anchor="end">33 semanas</text><text x="15" y="180" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">item a item: 3.741</text><rect x="15.0" y="218" width="11.2" height="38" fill="#5a5320" stroke="#facc15" stroke-width="2"/><rect x="26.2" y="218" width="56.0" height="38" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="54.2" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">loja</text><rect x="82.2" y="218" width="44.8" height="38" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><rect x="127.0" y="218" width="112.0" height="38" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="183" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">cadastro</text><rect x="239.0" y="218" width="56.0" height="38" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="267" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">receita</text><path d="M295.0 218V192" stroke="#facc15" stroke-width="2"/><text x="289" y="206" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">receita na 25</text><rect x="295.0" y="218" width="89.6" height="38" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="339.8" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">convênio</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M15 264H385"/></circle><path d="M15 264H385" stroke="#64748b" stroke-width="2"/><text x="15" y="282" font-size="15" fill="#a9b7c6" text-anchor="start">0</text><text x="384.6" y="282" font-size="15" fill="#a9b7c6" text-anchor="end">33 semanas</text><text x="200" y="304" font-size="15" fill="#facc15" text-anchor="middle">amarelo: aviso; rosa sem nome: entrega</text></svg>
```

A diferença entre a melhor e a pior fila é de 9%. Com estes números, errar a ordem custa pouco perto de errar a **lista**. É um bom lembrete para quem passa semanas polindo prioridades: teste primeiro se a ordem muda alguma coisa que valha a reunião.

## Quando o que falta é espaço, dois décimos decidem
A fila responde em que ordem. Falta a pergunta anterior, a do slide de 100%: **o que cabe?** Ela é um parente próximo, o problema da mochila. Escolhe-se o conjunto de maior valor cujo tamanho não passa da capacidade, com uma regra a mais: ninguém entra sem os seus pré-requisitos.

$$ \max_{S} \; v(S) \quad \text{com} \quad \sum_{i \in S} t_i \le K \quad \text{e} \quad \text{todo pré-requisito de } i \in S \text{ também em } S $$

Na Raiz, os tamanhos são 12, 7 e 5 pessoas-mês, e a capacidade depois da rotina é $K = 24 - 7{,}2 = 16{,}8$. Veja todos os conjuntos permitidos.

| Conjunto | Pessoas-mês | Cabe em 16,8? | Resolve por semana |
|---|---|---|---|
| Loja | 5 | sim | 20 |
| Cadastro | 12 | sim | 30 |
| Cadastro e loja | 17 | não, por 0,2 | 50 |
| Cadastro e receita | 19 | não | 75 |
| Os três | 24 | não | 95 |

A primeira passada escolheu o cadastro sozinho. A tabela mostra o que essa resposta tem de frágil: por **dois décimos** de pessoa-mês, uns quatro dias de uma pessoa, a loja fica de fora. Nenhuma estimativa de rotina tem essa precisão.

Não aperte o número para caber. Procure a decisão que não depende dele. Uma saída é começar o cadastro, deixar a loja como a próxima da fila e combinar a data em que a equipe olha a rotina de verdade: "se até a semana 8 ela tiver gasto menos de 4, a loja entra". É uma escolha que espera pela informação em vez de fingir que a tem, o raciocínio de [aula:opcoes].

A mochila também castiga quem escolhe pela razão. Ordenar por valor e ir enchendo até não caber mais deixa buracos, e um conjunto pior de razão pode encher melhor. Com poucas iniciativas, escreva a tabela inteira. São três linhas a mais e nenhuma surpresa.

## Até onde a conta vai
José Correa, da Universidad Adolfo Ibáñez, no Chile, e Andreas Schulz, do MIT, resumem o estado da questão. Com dependências quaisquer, o problema é difícil no sentido forte: não se conhece método rápido que garanta a melhor fila, e é provável que não exista. Há garantia de outro tipo. Algoritmos coerentes com a decomposição de Sidney nunca passam do **dobro** do ótimo [@correa2005, p. 1005-1007].

Traduza isso para a sala. A decomposição reduz o quebra-cabeça a blocos. Dentro de um bloco grande e emaranhado, a ordem ainda pode ser difícil. Com menos de dez itens por bloco, o computador testa tudo. Com mais, a conversa sobre quais dependências são de verdade vale mais que um algoritmo melhor.

::: limite O que este modelo supõe
Uma equipe só, sem trabalho em paralelo. Prazos conhecidos. Perda constante por semana, do primeiro dia ao último, sem data em que tudo acaba. Nenhum aprendizado no caminho. Quando a perda tem data, como uma lei que entra em vigor, a razão deixa de valer: cumpra o prazo e ordene o resto. Quando o prazo é um chute, refaça a conta com a faixa e veja se a ordem muda, como em [aula:wsjfconta].
:::

::: experimento Mude um número por vez
No programa, aumente o prazo do cadastro de 10 para 16 semanas. O bloco dele cai para $125/29 \approx 4{,}3$, abaixo dos 4,9 da loja com a entrega, e a melhor fila troca. Ache o prazo exato em que a troca acontece: é a solução de $125/(13 + x) = 44/9$, que dá $x \approx 12{,}6$. Se a equipe do cadastro diz "entre 10 e 14 semanas", a ordem ainda não está decidida, e a pesquisa que falta é sobre esse prazo.
:::

# linhas
## Quanto vale um habilitador? Três respostas honestas
O cadastro será pago por alguém, e alguém vai perguntar quanto ele rende. Três contas circulam, e cada uma serve para uma pergunta.

**Sozinho.** O cadastro vale os 30 por semana que resolve por conta própria. É a conta certa para a pergunta "e se a receita for cancelada?".

**Com tudo o que libera.** Vale $30 + 45 = 75$. É a conta certa para "o que perdemos se ele não for feito?". A primeira passada diz que o habilitador herda o valor do que libera. Isso vale para decidir a **ordem**, com o prazo dos dois embaixo da divisão.

**Repartido.** Se as duas áreas apresentarem os seus ganhos, 75 do cadastro e 45 da receita, a soma dá 120, e a rede só ganha 75. Os 45 foram contados duas vezes. É aqui que apresentações de benefícios incham sem que ninguém minta.

Para repartir sem contar dobrado, há um método dos anos 1950, o **valor de Shapley** [@shapley1953]. A ideia: imagine que as iniciativas entram uma a uma, em todas as ordens possíveis, e que cada uma recebe o ganho que acrescenta ao entrar. Depois tire a média.

| Ordem de entrada | Cadastro acrescenta | Receita acrescenta |
|---|---|---|
| Cadastro, depois receita | 30 | 45 |
| Receita, depois cadastro | 75 | 0 |
| Média | 52,5 | 22,5 |

A soma é 75, sem sobra. Cada um fica com metade do que só existe porque os dois existem.

::: demonstracao Por que a sobra se divide ao meio neste caso
Sejam $a$ o valor do habilitador sozinho e $b$ o valor que a outra iniciativa só produz com ele. Então $v(H) = a$, $v(O) = 0$ e $v(H,O) = a + b$. Na ordem H, O: H recebe $a$, e O recebe $b$. Na ordem O, H: O recebe 0, e H recebe $a + b$. As médias são $a + b/2$ para H e $b/2$ para O. A soma é $a + b$.
:::

```svg alt="Duas colunas. Na primeira, 75 do cadastro e 45 da receita somam 120 e passam da linha do que existe, 75. Na segunda, 52,5 e 22,5 somam 75" legenda="Em milhares de reais por semana. A linha amarela é o ganho que a rede tem de verdade. O contorno tracejado em vermelho é o que foi contado duas vezes."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Os mesmos 45 aparecem duas vezes</text><rect x="60" y="127" width="100" height="109" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><rect x="60" y="62" width="100" height="65" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 4"/><text x="110" y="180.9" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">75</text><text x="110" y="207" font-size="15" fill="#6aaeff" text-anchor="middle">cadastro</text><text x="110" y="91" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">45</text><text x="110" y="114.2" font-size="15" fill="#fb8b8b" text-anchor="middle">receita</text><rect x="240" y="160" width="100" height="76" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><rect x="240" y="127" width="100" height="33" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="290" y="192.5" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">52,5</text><text x="290" y="215.7" font-size="15" fill="#6aaeff" text-anchor="middle">cadastro</text><text x="290" y="149" font-size="15" fill="#34d399" text-anchor="middle">receita 22,5</text><path d="M30 236H372" stroke="#94a3b8" stroke-width="2"/><path d="M164 127H236" stroke="#facc15" stroke-width="3"/><text x="200" y="118.25" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">existe: 75</text><text x="110" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">contado por cada área</text><text x="290" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">repartido</text><text x="110" y="280" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">total: 120</text><text x="290" y="280" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">total: 75</text></svg>
```

**Com mais dependentes, o habilitador cresce.** Se dez iniciativas independentes entre si só funcionam com ele, cada uma valendo $b$, ele fica com $a + 10b/2$. É um argumento quantitativo a favor de plataformas, e ele exige que as dez iniciativas sejam reais. Uma plataforma justificada por dez ideias que ninguém pediu tem $b = 0$ em todas.

Use Shapley para **contar benefício** e para dividir custo entre áreas. Não o use para ordenar: 52,5 dividido por 10 semanas dá 5,25, e essa razão não prevê nada, porque separa o que o teorema mandou juntar.

## Por que ninguém defende o cadastro
Na reunião da Raiz, Mirela defende a receita e Otto, a loja. Paulo lembra que o cadastro existe. O silêncio em volta do habilitador não é distração. É o resultado previsível de quem paga e quem recebe.

Suponha que três áreas usariam um mesmo habilitador, que custa 12. Cada uma ganharia 7 com ele pronto. Juntas, ganham 21, e fazer é um bom negócio. Agora olhe de dentro de uma área. Pagar sozinha custa 12 e rende 7: não vale. Esperar que outra pague custa zero e rende 7. As três pensam igual, e as três esperam. A economia chama isso de **problema do carona**, e ele aparece sempre que o benefício se espalha e a conta chega em um endereço só.

Amal Sakr e colegas, de escolas de engenharia da França, descrevem o mesmo impasse em redes de telecomunicação. Quem instala a infraestrutura reluta em pagar tudo sozinho, porque a receita vai para quem presta serviços em cima dela. A saída que estudam é o investimento conjunto, com custos e receitas repartidos entre todos [@sakr2025, p. 2-3]. É um modelo matemático, e não a observação de empresas. O desenho do problema é o nosso.

| Saída | Como fica na Raiz | Onde falha |
|---|---|---|
| Orçamento comum | O cadastro é pago por quem responde pela carteira | Se quem responde só reparte dinheiro das áreas |
| Rateio pelo benefício | Shapley, ou uma regra mais simples combinada antes | Se cada área puder jurar que não vai usar |
| Um dono com meta sobre o conjunto | Vera responde por 75, e não por 30 | Se ela não puder dizer não a ninguém |
| Embutir no primeiro que usa | A receita carrega o cadastro inteiro | O segundo a chegar não paga, e aprende a esperar |

A quarta linha é a mais comum, e a mais injusta com quem chega primeiro. O projeto que precisa da plataforma antes dos outros parece caro, atrasa e às vezes é cancelado. Os seguintes parecem baratos. Se você vir uma iniciativa com custo muito acima das parecidas, pergunte o que ela está construindo para as outras.

## O menor pedaço que destrava
Na situação que você julgou, Paulo propôs fazer em 4 semanas a parte do cadastro que a receita usa. O ganho foi de 70 mil. A forma geral mostra quando essa ideia é boa.

Chame de $c$ o prazo do habilitador inteiro, $s$ o da fatia, $r$ o prazo do item destravado e $\delta$ as semanas a mais por refazer. Os pesos são $w_H$ do habilitador, $w_O$ do destravado e $w_L$ de tudo o que vem depois. Comparando as duas filas:

$$ \text{ganho} = \underbrace{w_O\,(c - s)}_{\text{o outro chega antes}} - \underbrace{w_H\,(r + \delta)}_{\text{o habilitador atrasa}} - \underbrace{w_L\,\delta}_{\text{o resto espera o retrabalho}} $$

Com os números da Raiz: $45 \times 6 - 30 \times 6 - 20 \times 1 = 270 - 180 - 20 = 70$. Confere.

A fórmula diz onde olhar. A fatia vale quando o destravado perde muito por semana, quando a fatia é bem menor que o todo e quando o que vem atrás é pequeno. Ela deixa de valer quando o retrabalho cresce: com $\delta = 2$, o ganho cai para 20; com $\delta = 3$, vira perda de 30. **A estimativa que merece desconfiança é a do retrabalho**, e é a única que ninguém costuma escrever.

Há um termo que a fórmula não tem, e que a leitura da aula avisou: o "resto" que nunca volta. Se o habilitador fica pela metade para sempre, a equipe herda dois cadastros. Trate o resto como iniciativa, com dona e data, ou diga em voz alta que ele foi cancelado.

## Um contrato muda a dependência de lugar
A fatia corta a dependência no tempo. A outra saída corta no espaço: combinar cedo como as duas partes vão conversar e deixá-las andar em paralelo. A receita não precisa do cadastro. Precisa de uma resposta à pergunta "de quem é este CPF?". Se o formato da pergunta e da resposta estiver combinado, a equipe da receita trabalha com uma resposta de mentira até a verdadeira chegar.

O ganho só existe se houver **gente** para o paralelo. Na Raiz há uma equipe, e o contrato não cria a segunda. É a diferença entre as duas primeiras linhas da tabela de relações: a precedência some, e a disputa por gente fica.

O custo também existe. Quem combina cedo combina com menos informação. Se o contrato mudar no meio, os dois lados refazem. E alguém precisa ser responsável por juntar as partes. O caso britânico da próxima parte mostra o preço de não nomear essa pessoa.

## Quanto reservar para a rotina
A primeira passada separa 30% e pede que você meça a sua equipe. Suponha que ela mediu. Nos últimos doze trimestres, a rotina ocupou estas quantidades de pessoas-mês, de um total de 24 (números inventados): 5,1; 6,4; 5,8; 7,9; 6,2; 9,6; 5,5; 7,1; 6,9; 12,3; 6,0; 7,4. A média é 7,2, os mesmos 30%.

Reservar a média parece sensato. Quem reserva a média estoura em muitos trimestres; aqui, em 4 de 12. A pergunta melhor compara dois erros. Se a reserva **falta**, um projeto prometido para, e isso custa caro. Se a reserva **sobra**, algumas semanas ficam sem projeto grande, e isso custa menos, porque sempre há dívida técnica e estudo esperando.

É o problema do jornaleiro, que decide de manhã quantos jornais comprar sem saber quantos vai vender. As notas de aula do MIT deduzem a regra perguntando se vale a pena mais uma unidade [@mit2014, p. 2]. Aplicada à reserva, com $f$ o custo de faltar uma pessoa-mês e $s$ o de sobrar:

$$ \text{reserve até que } \Pr[\text{rotina} \le R] \ge \frac{f}{f + s} $$

::: demonstracao
Suponha a reserva em $R$ e pense em mais uma unidade. Se a rotina passar de $R$, essa unidade evita uma falta e poupa $f$. Se não passar, ela sobra e custa $s$. Vale acrescentar enquanto $f \cdot \Pr[\text{rotina} > R] > s \cdot \Pr[\text{rotina} \le R]$. Troque $\Pr[\text{rotina} > R]$ por $1 - \Pr[\text{rotina} \le R]$ e isole: vale acrescentar enquanto $\Pr[\text{rotina} \le R] < f/(f+s)$. Pare no primeiro $R$ em que isso deixa de ser verdade.
:::

Se faltar custa três vezes mais que sobrar, a fração é $3/4$: reserve o que teria bastado em nove de doze trimestres.

```python rodar
historico = [5.1, 6.4, 5.8, 7.9, 6.2, 9.6, 5.5, 7.1, 6.9, 12.3, 6.0, 7.4]
FALTA, SOBRA = 3, 1


def custo(reserva):
    falta = sum(max(0, r - reserva) for r in historico)
    sobra = sum(max(0, reserva - r) for r in historico)
    return round((FALTA * falta + SOBRA * sobra) / 12, 3)


media = round(sum(historico) / 12, 1)
print(f"rotina média: {media} de 24 pessoas-mês")
for reserva in (0, 6.0, media, 7.4, 7.9, 9.6, 12.3):
    cabe = sum(r <= reserva for r in historico)
    print(
        f"reserva {reserva:4} ({reserva / 24:4.0%}): cabe em {cabe:2} de 12, custo {custo(reserva)}"
    )
menor = min(map(custo, historico))
print("menor custo:", [r for r in sorted(historico) if custo(r) == menor])
```

A reserva de menor custo vai de 7,4 a 7,9, um pouco acima da média. Reservar para o pior trimestre, 12,3, custa quase o dobro da melhor. Reservar zero, que é o que o slide de 100% faz, custa quase oito vezes mais.

```svg alt="Curva em forma de tigela inclinada. O custo cai depressa até uma reserva de 7,4, fica igual até 7,9 e sobe devagar até 12,3" legenda="Números inventados da aula. À esquerda do vale, promessas quebram; à direita, sobra gente. A descida é mais íngreme que a subida porque faltar custa três vezes mais."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><path d="M50 40V232H384" fill="none" stroke="#64748b" stroke-width="2"/><rect x="195" y="60" width="16" height="172" fill="#173a30"/><polyline points="50,63 53,67 57,71 60,75 63,79 66,83 70,87 73,91 76,95 80,99 83,103 86,107 90,111 93,115 96,119 100,123 103,127 106,131 109,135 113,140 116,144 119,148 123,151 126,155 129,158 132,162 136,165 139,168 142,171 146,174 149,177 152,179 156,181 159,183 162,185 166,186 169,188 172,189 175,190 179,192 182,193 185,194 189,194 192,194 195,195 198,195 202,195 205,195 208,195 212,195 215,194 218,194 222,194 225,193 228,193 232,192 235,192 238,191 241,191 245,190 248,190 251,189 255,189 258,189 261,188 264,188 268,187 271,186 274,185 278,185 281,184 284,183 288,182 291,181 294,180 298,179 301,178 304,177 307,176 311,176 314,175 317,174 321,173 324,172 327,171 330,170 334,169 337,168 340,167 344,167 347,166 350,165 354,164 357,163 360,162 364,160 367,159 370,158 373,156 377,155" fill="none" stroke="#6aaeff" stroke-width="4"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M50 63L63 79L76 95L90 111L103 127L116 144L129 158L142 171L156 181L169 188L182 193L195 195L208 195L222 194L235 192L248 190L261 188L274 185L288 182L301 178L314 175L327 171L340 167L354 164L367 159"/></circle><text x="46" y="30" font-size="15" fill="#a9b7c6" text-anchor="start">custo</text><text x="217" y="304" font-size="15" fill="#a9b7c6" text-anchor="middle">reserva, em pessoas-mês</text><text x="203.45" y="52" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">melhor: 7,4 a 7,9</text><text x="50" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="149" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="248" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">9</text><text x="356.9" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">12,3</text><text x="384.9" y="276" font-size="15" fill="#facc15" text-anchor="end">pior trimestre</text><text x="58" y="222" font-size="15" fill="#fb8b8b" text-anchor="start">faltar dói mais</text><text x="386" y="130" font-size="15" fill="#c084fc" text-anchor="end">sobrar também custa</text></svg>
```

Três avisos de uso.

- **A fração é uma decisão de negócio.** Quanto custa quebrar uma promessa aqui? Se a resposta for "nada, sempre atrasa", a conta manda reservar pouco. O número é honesto; a cultura que ele descreve talvez não seja boa.
- **O trimestre de 12,3 merece uma conversa, e não uma média.** Se foi uma pane que pode voltar, a defesa é um plano de emergência que diz qual projeto para. Guardar gente parada o ano inteiro para isso seria pagar duas vezes.
- **Doze pontos são pouco.** A regra mostra a direção: acima da média quando faltar dói mais. Ela não dá a segunda casa decimal.

## A rotina também é portfólio
Separar 30% resolve o plano e pode criar um esconderijo. Dentro da reserva cabem o conserto que evita uma pane, o relatório que ninguém lê e a melhoria grande que não quis enfrentar a fila. Uma vez por trimestre, abra a reserva em três linhas:

| Dentro da reserva | Pergunta | Se crescer |
|---|---|---|
| Manter de pé | O que para se não fizermos? | Procure a causa; talvez um projeto a reduza |
| Obrigação externa | Que lei, contrato ou fornecedor mandou? | Antecipe; quase sempre havia data |
| Melhoria pequena | Quem pediu, e quantas da mesma área? | Some por área e leve à mesa |

A primeira linha guarda um círculo que pode ser bom ou ruim. Rotina que cresce come projetos, inclusive os que reduziriam a rotina. Se um projeto de 6 pessoas-mês corta a rotina de 7,2 para 5,4 por trimestre, ele se paga em $6/1{,}8 \approx 3{,}3$ trimestres só em capacidade. Escreva essa conta. O projeto que devolve capacidade raramente tem uma diretoria que o defenda.

## O pedido novo no meio do trimestre
A pergunta de entrevista da primeira passada, a diretoria que quer passar na frente, tem uma conta de uma linha. Suponha um item novo com perda $w_n$ por semana e prazo $p_n$. Colocado na frente da fila, ele atrasa tudo o que vem depois em $p_n$ semanas. Colocado no fim, ele espera o tempo $T$ de toda a fila. Se $W$ é a soma das perdas por semana do que está esperando:

$$ \text{passar na frente compensa quando} \quad w_n\, T > W\, p_n $$

Na Raiz, com a fila inteira pela frente, $T = 20$ e $W = 95$. Um pedido de 2 semanas compensa se perder mais de $95 \times 2 / 20 = 9{,}5$ por semana. A diretoria pode discutir se o pedido perde isso. Ela não precisa mais discutir se é importante.

::: demonstracao
Custo com o item no fim: a fila custa $C$, e o item espera $T + p_n$. Total: $C + w_n (T + p_n)$. Custo com o item na frente: ele espera $p_n$, e cada iniciativa termina $p_n$ mais tarde. Total: $C + W p_n + w_n p_n$. A segunda opção é menor quando $W p_n < w_n T$.
:::

A conta tem três avisos. Ela supõe que nada foi começado. Se a equipe está no meio do cadastro, some o custo de parar e retomar, assunto de [aula:multitarefa]. Ela compara só as duas pontas; o melhor lugar pode ser no meio, e a regra da razão diz onde. E um pedido que passa na frente toda semana não é exceção: é uma segunda fila, sem nome.

**Troque, não some.** A metodologia federal brasileira põe isso por escrito: se um trabalho novo entra, pode ser preciso tirar outro que já estava autorizado [@sisp2013, p. 34]. A frase obriga a diretoria a olhar para a vítima da troca, que tem dona, promessa e gente esperando.

## A soma dos pequenos, com regra e sem polícia
O corte em 5 da primeira passada é um exemplo. Uma política que funciona responde a três perguntas.

**Quanto a fila rápida pode gastar no total?** Fixe um teto, e não um tamanho por pedido. Com 24 pessoas-mês no trimestre, por exemplo, 2 para pedidos pequenos. Enquanto houver saldo, quem recebe decide na hora. Acabou o saldo, o próximo espera o trimestre seguinte ou vai à mesa. O teto controla a soma sem que ninguém precise vigiar cada item.

**Quando a triagem custa mais que o pedido?** Suponha que levar um pedido à mesa gaste 3 dias de trabalho, somando preparo e espera das pessoas, e que o pedido leve 2 dias. A mesa é cara demais. Abaixo desse ponto, deixe passar e conte depois. Contar é barato; julgar, não.

**O que a soma está dizendo?** Quatro pedidos de vendas que passam do tamanho da loja podem ter uma causa só. Antes de avaliar o pacote, pergunte se existe um conserto de 2 pessoas-mês que dispensa os quatro. Às vezes, o pacote é o projeto errado e o melhor diagnóstico do trimestre.

::: exemplo Dividir para caber
Depois que a regra do teto por pedido é anunciada, os pedidos encolhem. Uma melhoria de 6 chega como "fase 1", "fase 2" e "ajustes finais". Não é necessariamente má-fé: a pessoa aprendeu que pedaço pequeno passa. O teto sobre a **soma por área** tira o prêmio de fatiar, porque três pedaços somam o mesmo que o inteiro.
:::

## De quanto em quanto tempo abrir a carteira
Uma carteira que nunca reabre executa um plano velho. Uma que reabre toda semana não executa plano nenhum. O intervalo certo depende de duas velocidades: a da mudança lá fora e a da entrega aqui dentro.

Uma regra prática, desta aula: **o intervalo entre duas revisões não deve ser menor que o prazo típico de uma entrega útil.** Se a menor fatia que muda algo leva quatro semanas, revisar a cada duas é julgar trabalho pela metade. Quem defende item pela metade promete, e quem ataca chuta. Se as fatias levam quatro semanas e a revisão é anual, a carteira passa onze meses obedecendo a uma opinião de janeiro.

Entre as revisões, deixe gatilhos escritos. Três cobrem a maior parte dos casos:

1. **Prazo.** "Se a fatia do cadastro passar de 6 semanas, abrimos."
2. **Rotina.** "Se a rotina passar da reserva por duas semanas seguidas, abrimos."
3. **Mundo.** "Se sair uma regra nova com data, abrimos no mesmo dia."

O gatilho protege as duas partes. A equipe sabe que ninguém vai trocar a ordem por causa de uma conversa no corredor. A diretoria sabe que não precisa esperar três meses para agir quando algo muda de verdade.

## O que os itens têm em comum quando dão errado
A soma dos valores esperados esconde o risco do conjunto. Suponha três iniciativas com 20% de chance de fracassar cada uma. O número esperado de fracassos é 0,6, em qualquer caso. A chance de perder **as três** muda muito:

- Se os motivos são independentes, $0{,}2^3 = 0{,}008$, menos de 1%.
- Se as três dependem do mesmo fornecedor, e é ele quem falha, chega a 20%.

As duas carteiras têm a mesma nota em qualquer planilha que soma. Uma delas pode acabar com o ano. Foi o argumento de um governo para escolher o quinto lugar de uma lista em vez do segundo, caso contado em [aula:ponderar].

Na prática, uma tabela de duas colunas resolve a maior parte: **causa comum** e **quantas iniciativas caem com ela**. As causas de sempre são o mesmo fornecedor, a mesma pessoa que conhece o sistema antigo, a mesma aprovação externa, a mesma data. Se uma linha derruba mais da metade do plano, ela é o maior risco do portfólio, e não aparece no registro de risco de nenhum projeto.

## A folha única que a mesa olha
| Bloco | Iniciativas | Perda por semana | Prazo | Depende de | Causa comum | Dona |
|---|---|---|---|---|---|---|
| Rotina | 7,4 pessoas-mês reservadas por trimestre | não se mede assim | contínua | | | Paulo |
| A | Cadastro (fatia), receita | 75 juntos | 9 semanas | formato da identificação combinado | uma pessoa conhece o sistema antigo | Mirela |
| A, resto | Cadastro completo | 30 | 7 semanas | data marcada: semana 16 | a mesma pessoa | Paulo |
| B | Loja | 20 | 5 semanas | | fornecedor de pagamento | Otto |
| Fila rápida | teto de 2 pessoas-mês por trimestre | contada por área | dias | | | quem recebe |

Embaixo da tabela, quatro frases. **O que não coube**, com nomes. **O que muda a ordem**: "se o cadastro passar de 12 semanas, refazer". **O que sai se entrar algo novo**. **Quem decide** quando o plano e a realidade discordarem entre uma reunião e outra. O caso continua fictício.

## Antes da fila vem a estratégia, e ela se reconhece pelo que recusa
Vera agora responde pela área inteira de tecnologia e dados da Raiz, e a presidência pede "a estratégia". Ela recebe o rascunho da equipe: "ser referência em inovação, com foco no cliente, eficiência e dados". Ninguém discorda. É esse o defeito.

::: definicao Estratégia de área, nesta aula
Um texto curto que diz **que problema** a área vai atacar, **por que esse** e não o vizinho, **com que apostas** e **o que não será feito** por causa delas. O teste é o do contrário: se a frase oposta seria absurda na boca de alguém sério, a sua não escolheu nada.
:::

"Queremos qualidade" não tem oposto defensável. "Este ano a loja física vem antes do aplicativo" tem, e alguém na mesa vai defendê-lo. Essa pessoa é a prova de que houve escolha.

A folha de Vera ganhou uma metade que o rascunho não tinha.

| Não faremos neste ano | Quem perde, e o quê | Por que ainda assim | O que nos faria rever |
|---|---|---|---|
| Assistente de conversa para clientes | Marketing, que o anunciou para dentro | O cadastro errado faria o assistente errar com mais gente | Cadastro completo e 95% das receitas sem dúvida de identidade |
| Troca do sistema de recursos humanos | Pessoas, que faz a folha à mão no dia 30 | Funciona, e a troca consumiria um trimestre inteiro | Mudança de lei que ele não atenda |
| Relatórios sob medida por loja | Doze gerentes que pediram | Doze versões do mesmo número já deram briga | Duas lojas mostrarem a mesma decisão parada |

Os números e as áreas são fictícios. Repare na segunda coluna. **Uma recusa sem o nome de quem perde é um adiamento escondido.** A pessoa descobre em outubro, pelo silêncio.

**A conversa que custa.** Lúcia, diretora de marketing, prometeu o assistente ao conselho. Vera tem duas respostas razoáveis. A primeira é "entra no segundo semestre, se der". Compra paz por cinco meses, e Lúcia planeja uma campanha sobre algo que não virá. A segunda é "não neste ano, e quero ir com você contar ao conselho o porquê e a condição". Custa uma reunião ruim, e Lúcia pode levar o caso à presidência e ganhar. Vera escolhe a segunda. Se perder, ao menos a decisão de trocar o cadastro pelo assistente terá sido tomada por alguém, com o preço à vista. Como discordar e depois cumprir está em [aula:discordar].

::: debate Vale a pena escrever um plano?
**Vale.** Bert George, Richard Walker e Joost Monster reuniram 87 correlações de 31 estudos. Planejar formalmente andou junto com desempenho melhor, em tamanho modesto: 0,23. A ligação foi mais forte com atingir objetivos e mais fraca com eficiência, em empresas e no setor público [@george2019, p. 814-816].

**Vale menos do que parece.** Os estudos que mediram plano e resultado com fontes separadas acharam ligações menores. Um dos testes acusou viés de publicação, e o outro não [@george2019, p. 815]. E quem vai bem tem mais tempo para planejar.

**A surpresa.** Planos feitos com muita participação tiveram ligação *mais fraca* com desempenho do que os formais [@george2019, p. 815]. Isso contraria o conselho de chamar todo mundo. As autorias não concluem que ouvir atrapalha; sugerem que importa o modo como se ouve.
:::

A leitura desta aula: ouça muita gente sobre o **problema** e poucas sobre a **escolha**, e diga isso no convite. Quem foi chamado a opinar e descobre que era para decidir, ou o contrário, sai enganado nos dois casos.

## O orçamento da área é um portfólio que presta contas
A estratégia de Vera tem 10 milhões por ano. Antes de defendê-los, ela os separa pelo que acontece se faltarem.

| Bloco | Valor | Se cortar |
|---|---|---|
| Obrigação: lei, contrato, segurança | 1,2 | Alguém responde por isso, com nome |
| Manter o que já funciona | 5,3 | A perda aparece meses depois, em outra área |
| Mudar: as apostas do ano | 2,9 | O ano que vem será igual a este |
| Reserva declarada | 0,6 | Todo susto vira pedido de verba |

A presidência pede 10% a menos. "Todos cortam 10%" soa justo e esconde a escolha. Como os dois primeiros blocos quase não cedem em doze meses, o milhão sai das apostas: $1{,}0 / 2{,}9 = 34\%$ delas. Cortar um décimo da área é cortar um terço da mudança. **Leve essa frase, e não um lamento.** Junto, três versões: o corte só nas apostas, com o nome da que cai; um corte em manutenção, com o risco escrito e quem o aceita; e um meio-termo. Quem decide a versão é a presidência. Quem garante que ela saiba o que está decidindo é Vera. Os jogos que o orçamento provoca estão em [aula:preverc], e o corte que sai caro, em [aula:cortar].

**Prestar contas é outra conversa.** Explicar o gasto responde "para onde foi?". Prestar contas responde "por que era certo gastar assim, e o que aprendemos?". O governo britânico tem uma forma dura disso. Em cada órgão, uma pessoa responde ao Parlamento pelo dinheiro e deve testar as propostas importantes contra quatro padrões [@hmt2023, p. 8]: **regularidade** (há base legal e verba?), **propriedade** (resiste à luz do dia?), **valor** (é melhor que as alternativas e que não fazer nada?) e **viabilidade** (dá para fazer bem, no prazo?). Se a proposta não passa e quem manda insiste, a pessoa pede uma **ordem por escrito** [@hmt2023, p. 5]. A decisão continua possível. Ela muda de dono, à vista de todos.

Parece perfeito no papel. O escritório de auditoria foi conferir. Dos programas grandes que podem ter precisado dessa avaliação, 139, achou o resumo publicado de 52, ou 37%. Muitos publicados traziam pouca evidência [@nao2022, p. 5-6]. Entre 13 órgãos que responderam, 12 diziam que a avaliação era valiosa. Gostar da regra e cumpri-la são coisas separadas.

Uma empresa não tem Parlamento, e pode copiar o gesto. Vera adota uma página por trimestre: o que prometemos, o que aconteceu, o que paramos, o que decidimos contra a nossa própria recomendação e por ordem de quem. A quarta linha é a que dá trabalho. Escrita como queixa, destrói a relação. Escrita como fato ("a presidência decidiu manter os dois cadastros até março; o custo é de 40 mil por mês"), protege as duas partes, inclusive a que decidiu.

**Um degrau acima:** quem dirige lê o orçamento de uma área como uma confissão. O texto diz o que é prioridade. O dinheiro diz se é verdade.

# quebre
## Tudo pronto, menos a peça de que tudo dependia
O escritório de auditoria do Reino Unido reuniu, em 2020, o que viu dar errado em grandes programas. Uma das quatro raízes é a falta de gestão das interdependências [@nao2020, p. 5]. O exemplo escolhido é um grupo de porta-aviões.

O Ministério da Defesa construiu dois navios, recebeu os aviões no prazo e terminou o cais e a maior parte das instalações. A equipe acompanhava o progresso, monitorava riscos e identificava interdependências. O radar novo atrasou 18 meses. A fornecedora principal e o ministério só souberam do atraso da subcontratada quando já era tarde [@nao2020, p. 17]. Para operar longe da costa, o conjunto também precisa de navios de apoio, e havia um só adequado. O ministério sabia disso há muito tempo [@nao2020, p. 20].

Repare no detalhe que derruba a explicação fácil. **Eles tinham mapeado as dependências.** O mapa existia, e o aviso não chegou, porque a informação morava dois contratos adiante. Um mapa de dependências sem alguém que ligue toda semana para o outro lado é um desenho.

O mesmo relatório mostra outra falha frequente. Espera-se que a integração nasça da boa vontade entre as partes, e ninguém tem autoridade para mandar juntar [@nao2020, p. 18]. No quadro da Raiz, a pergunta equivalente é: quem recebe a ligação quando a receita digital chama o cadastro e ele responde errado?

São exemplos escolhidos por auditores para ilustrar lições, e o próprio texto avisa que não representam o desempenho geral dos órgãos.

## O velho continua custando enquanto o novo não chega
O segundo caso junta dependência e sustentação. Os serviços de emergência da Grã-Bretanha usam uma rede de rádio chamada Airwave. Em 2015, o governo contratou uma rede nova, mais barata e com dados móveis, para desligar a antiga. Para trocar, várias peças precisam funcionar **juntas**: a cobertura do celular, o programa com o botão de falar na hora, os aparelhos, as centrais de controle, as áreas remotas [@nao2023, p. 5].

| Data prevista para desligar a rede antiga | Quando foi prevista |
|---|---|
| 2020 | antes de 2018 |
| 2022 | 2018 |
| 2026 | 2021 |
| depois de 2026, sem data | 2023 |

Entre abril de 2015 e março de 2023, a previsão de gasto era de 2,0 bilhões de libras com a rede nova e de **2,9 bilhões mantendo a antiga** [@nao2023, p. 6]. A sustentação custou mais que o projeto que iria acabar com ela.

```svg alt="Duas barras: 2,0 bilhões de libras na rede nova e 2,9 bilhões na antiga. Embaixo, a data de desligar passa de 2020 para 2022, 2026 e sem data" legenda="Barras: previsão de gasto até março de 2023, segundo a auditoria britânica. Embaixo: a data de desligar a rede antiga, cada vez mais longe."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Manter custou mais que substituir</text><text x="16" y="60" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">Rede nova</text><rect x="16" y="68" width="176" height="24" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="202" y="86" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">2,0 bilhões</text><text x="16" y="118" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Rede antiga</text><rect x="16" y="126" width="255" height="24" rx="4" fill="#3d3517" stroke="#facc15" stroke-width="2.5"/><text x="281.2" y="144" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">2,9 bilhões</text><text x="16" y="180" font-size="15" fill="#a9b7c6" text-anchor="start">de libras, de 2015 a 2023</text><path d="M16 194H384" stroke="#2b3644" stroke-width="1.5"/><text x="16" y="216" font-size="15" fill="#a9b7c6" text-anchor="start">desligar em</text><circle cx="50" cy="244" r="9" fill="#34d399"/><text x="50" y="276" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2020</text><path d="M64 244H130" stroke="#94a3b8" stroke-width="2.5"/><path d="M138 244l-10 -6v12z" fill="#94a3b8"/><circle cx="148" cy="244" r="9" fill="#facc15"/><text x="148" y="276" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2022</text><path d="M162 244H228" stroke="#94a3b8" stroke-width="2.5"/><path d="M236 244l-10 -6v12z" fill="#94a3b8"/><circle cx="246" cy="244" r="9" fill="#f59e0b"/><text x="246" y="276" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2026</text><path d="M260 244H326" stroke="#94a3b8" stroke-width="2.5"/><path d="M334 244l-10 -6v12z" fill="#94a3b8"/><circle cx="344" cy="244" r="9" fill="#fb8b8b"/><text x="344" y="276" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">sem data</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="5s" repeatCount="indefinite" path="M50 244H344"/></circle></svg>
```

O fornecedor do programa central saiu em dezembro de 2022. O governo não espera usar nada do que ele entregou quando a rede nova estiver no ar, embora diga que tirou algum valor do trabalho. Com a saída, outras partes pararam, porque dependiam da peça que faltava [@nao2023, p. 6-7]. E havia um conflito raro de ver escrito: a mesma empresa era dona da rede antiga e lucrava enquanto ela continuasse ligada. O relatório diz que o governo via nisso um incentivo para não terminar [@nao2023, p. 5]. Os auditores não atribuem culpa, e a história não acabou na data do texto.

A lição para a planilha: **um projeto de substituição tem duas linhas de custo, e a segunda cresce com o atraso da primeira.** Se o plano mostra só a linha do projeto, o atraso parece grátis. A conta de manter dois mundos tem aula própria, [aula:dualrun].

## Sem folga, um susto vira um estilo de vida
O slide com 100% de uso não falha aos poucos. Ele tem um ponto sem volta. Larsson resume a ideia de Nelson Repenning: apagar incêndios pode alimentar a si mesmo, porque o conserto feito às pressas em um projeto gera problemas que tiram gente do seguinte [@larsson2006, p. 1536]. Um modelo pequeno, desta aula, mostra a forma do problema.

A equipe tem 24 pessoas-mês. A rotina normal ocupa 6. Sejam $F$ a folga que o plano deixou e $E_t$ o excesso do trimestre $t$, o trabalho que não coube e foi feito correndo. Cada unidade feita correndo gera $k$ unidades de rotina a mais no trimestre seguinte, em remendos e chamados:

$$ E_{t+1} = \max(0,\; k\,E_t - F) $$

Venha um susto de 4 pessoas-mês. Os números são inventados.

| Trimestre | Sem folga, $k = 0{,}5$ | Sem folga, $k = 1{,}2$ | Folga de 2, $k = 1{,}2$ |
|---|---|---|---|
| 1 | 4,0 | 4,0 | 2,0 |
| 2 | 2,0 | 4,8 | 0,4 |
| 3 | 1,0 | 5,8 | 0 |
| 4 | 0,5 | 6,9 | 0 |

Na coluna do meio, a equipe nunca se recupera de um susto que durou um trimestre. Na última, a mesma equipe, com o mesmo susto e os mesmos remendos, está bem em seis meses. A diferença é uma folga de 8% da capacidade.

::: teorema O tamanho de susto que derruba a equipe
Com $k > 1$ e folga $F$, o excesso cresce a cada trimestre se ultrapassar $F/(k-1)$, e diminui até zerar se ficar abaixo disso.
:::

::: demonstracao
O excesso cresce quando $kE_t - F > E_t$, isto é, quando $E_t(k-1) > F$, ou $E_t > F/(k-1)$. Nesse caso, $E_{t+1}$ também está acima do limite, e o argumento se repete. Abaixo do limite, $E_{t+1} < E_t$. A queda aumenta a cada passo, porque a distância até o limite é multiplicada por $k$, e chega a zero em um número finito de trimestres.
:::

Com $F = 2$ e $k = 1{,}2$, o limite é 10. Sem folga, o limite é zero: **qualquer** susto cresce. O modelo ignora muita coisa, como gente que vai embora e projeto que é cancelado. Ele serve para uma pergunta que ninguém faz na aprovação do plano: qual é o maior susto de que esta equipe se recupera sozinha?

O $k$ também é uma escolha. Se cada conserto às pressas gera mais de um conserto, há duas alavancas além da folga: consertar a causa, que baixa o $k$, e cortar um projeto cedo, que devolve folga no mesmo dia.

## Oitenta por cento não é uma meta
Em 2025, o escritório de auditoria do governo dos Estados Unidos registrou que os órgãos federais gastam mais de 100 bilhões de dólares por ano em tecnologia e que, pelo que eles próprios costumam relatar, cerca de 80% vão para operar e manter o que já existe. Dos dez sistemas antigos apontados em 2019 como os que mais precisavam de modernização, três estavam prontos em fevereiro de 2025 [@gao2025].

O número circula em apresentações com dois usos ruins.

- **Como vergonha.** "Gastamos 80% mantendo o passado." Parte do gasto paga imposto recolhido e benefício entregue. Manter não é o contrário de entregar valor. É a entrega que já foi prometida.
- **Como referência.** "Todo mundo gasta 80%, estamos bem." O dado é de dinheiro, de um governo, relatado por ele mesmo. O estudo norueguês mede **tempo de pessoas** e acha bem menos. Dinheiro e gente não são a mesma fração.

A pesquisa brasileira traz o lado do aperto. Rogério de Lima, em dissertação na Universidade de Brasília, ouviu 112 pessoas de tecnologia no Ministério da Economia sobre como priorizar gastos com orçamento contido. Entre as conclusões está concentrar o dinheiro em operação, manutenção e serviços e renegociar contratos [@lima2023]. Em crise, a sustentação deixa de ser o que sobra. Ela vem primeiro. São opiniões de um órgão, colhidas por questionário.

## Os projetos que a diretoria não sabe que tem
Frederik Larsson entrevistou gerentes de seis empresas da Dinamarca e dos Estados Unidos que fabricavam produtos com mecânica e eletrônica. Duas falas ficam na memória. Em uma empresa, o levantamento de quem fazia o quê achou projetos com equipe antes da aprovação, um deles com 210 pessoas. Em outra, a mesa discutia se desenvolveria um produto quando o gerente de pesquisa contou que o protótipo já estava em teste [@larsson2006, p. 1534].

O autor apoia a explicação em outros dois pesquisadores, Blichfeldt e Eskerod: projetos menores, que a direção não reconhece, drenam a gente que estava prometida aos reconhecidos [@larsson2006, p. 1537]. Seis empresas não representam um setor, e ele diz isso. O caso ensina a **mecânica**. O plano oficial atrasa, a direção conclui que a equipe rende pouco, pede mais controle do plano oficial, e o trabalho invisível fica ainda mais invisível.

A resposta de proibir costuma falhar. O mesmo texto registra a posição de Patterson: um pouco de liberdade para experimentar é desejável, desde que faça parte da carteira às claras [@larsson2006, p. 1537]. O teto da fila rápida é um jeito de fazer isso.

## O otimizador escolheu sem saber que um item precisa do outro
Luis Augusto Ribeiro, também na Universidade de Brasília, construiu um método para o Ministério Público Federal. Especialistas compararam critérios, um segundo método ordenou 12 demandas de tecnologia e uma otimização escolheu o conjunto que cabia no orçamento, na equipe e no risco. O resultado foi um portfólio de 7 ou 8 demandas [@ribeiro2023].

O achado mais útil está em uma frase do resumo. O autor variou o orçamento de R\$ 650 mil a R\$ 900 mil, e **seis demandas entraram em todos os cenários**. Esse é o núcleo firme da carteira. A discussão pode se concentrar nas outras. Fazer a mesma pergunta no seu plano custa pouco: o que entra com 20% a menos de gente, e o que entra com 20% a mais? O que aparece nos dois pode começar amanhã.

Também dá para ver um limite. Procuramos no texto uma restrição de dependência entre demandas e não encontramos. A otimização cuidou de orçamento, equipe e risco. Se uma demanda fosse a condição de outra, o modelo descrito poderia escolher a segunda sem a primeira.

A tese de Costa tem o limite vizinho, e o autor o declara: o método dele escolhe **quais** projetos entram e não a ordem nem o prazo, e a alocação de pessoas fica fora da conta [@costa2011, p. 98]. Nos estudos, comparou as escolhas da ferramenta com as de cinco participantes, e as da ferramenta saíram melhores no índice que ela mesma otimiza [@costa2011, p. 88-92]. A distância entre "ótimo no modelo" e "possível na segunda-feira" é o tamanho do que o modelo deixou de fora.

## O método oficial põe a conta na ordem inversa
A metodologia federal brasileira de 2013 é clara e bem organizada. Ela reconhece que surgem trabalhos inesperados e não programados [@sisp2013, p. 11] e lista entre os males a evitar o excesso de projetos ao mesmo tempo [@sisp2013, p. 14]. Repare, porém, na sequência. Primeiro vêm os critérios, a seleção e a priorização. Depois, no passo de balancear, a equipe levanta a capacidade e avalia as interdependências [@sisp2013, p. 26].

O cadastro da Raiz não sobreviveria à primeira metade. Ele chegaria ao passo de balancear no fim da lista, ou já fora dela. Quem usa esse método, ou qualquer outro parecido, ganha com um ajuste pequeno: **levante dependências e capacidade antes da nota**, e dê a nota ao bloco. O padrão internacional de portfólio, na sua apresentação pública, diz que a orientação deve ser adaptada ao ambiente de cada organização [@iso21504]. A adaptação não é desobediência. O texto completo da norma é pago, e não o lemos.

## Quase ninguém faz isso bem, e a causa não é falta de planilha
Costa também perguntou a 64 organizações de software no Brasil em que nível estavam na gestão de portfólio, de 1 a 5. Metade ficou, na média, no nível 2, e outras 12 no nível 1. Nenhuma chegou ao 5 [@costa2011, p. 41-43]. Os respondentes deram a nota da própria empresa, com 30 deles na gerência de projetos. O retrato é de antes de 2011.

É tentador concluir que falta maturidade e comprar um processo. A evidência recomenda calma. Jadena Bechtel, Carsten Kaufmann e Alexander Kock analisaram 378 projetos em 100 carteiras. Práticas ágeis andavam junto com melhor trabalho em equipe e mais sucesso. E três práticas clássicas de portfólio, caso de negócio formal, clareza estratégica e controle operacional, **enfraqueciam** essa relação [@bechtel2021, p. 2]. Os dados são de um momento só e não provam causa, como os autores avisam [@bechtel2021, p. 29]. O aviso prático é que controle de carteira tem custo, e que ele recai sobre quem entrega.

## Quem perde quando o conjunto manda
Olhar o todo parece neutro. Três grupos costumam pagar.

**Quem mantém.** A reserva torna o trabalho de rotina visível como um bloco cinza de 30%, sem nomes. Quem passa a noite restaurando o sistema de vendas aparece no quadro como capacidade que "sobrou" ou "faltou". Ponha o que foi feito ali na mesma apresentação em que os projetos aparecem.

**Quem pede pouco.** Somar pedidos por área dá poder a áreas grandes, que têm muitos, e silencia a área pequena, que tem um. Um setor de três pessoas com um pedido de duas semanas nunca passa do corte e nunca chega à mesa. Leia a lista dos que esperam há mais tempo, e não só a dos que somam mais.

**Quem espera em silêncio.** A perda por semana da Raiz mede dinheiro. A fila de papel ilegível também machuca a pessoa que recebe a dose errada, e isso não estava nos 45. Quando um item trata de segurança, de lei ou de direito, ele não concorre pela razão. Entra antes, como mínimo, pelo raciocínio de [aula:ponderar].

::: debate Portfólio como conta ou como conversa
**A favor da conta:** sem ela, vence quem fala mais alto. A dependência e a soma dos pequenos só aparecem quando alguém calcula.

**A favor da conversa:** os números da conta vêm de quem tem interesse neles. O que está fora do modelo, como confiança, cansaço e medo, decide boa parte do resultado.

**Onde cada lado tem razão:** a conta é forte para **eliminar** planos impossíveis, os que passam da capacidade ou pulam uma dependência. Ela é fraca para escolher entre dois planos possíveis e parecidos. Ali, com 9% de diferença entre a melhor e a pior fila, a conversa vale mais. Faça as duas, nessa ordem.
:::

# agora
## Exercícios, da relação certa ao plano que se defende

::: exercicio 1. Que relação é esta?
Uma cooperativa de catadores planeja: (a) comprar uma balança digital e lançar o pagamento por aplicativo, que usa o peso registrado; (b) reformar o galpão e treinar a equipe, os dois com a mesma coordenadora; (c) vender papelão para uma fábrica e vender plástico para outra do mesmo grupo; (d) abrir um segundo ponto de coleta e aumentar a frota. Classifique cada par em uma das cinco relações e diga o que fazer.
:::

::: solucao
(a) Precede. O aplicativo sem peso registrado não paga ninguém. Procure a fatia: talvez uma planilha preenchida na balança antiga já sirva para o primeiro mês. (b) Divide gente. As duas iniciativas não têm relação técnica. O conserto é tirar uma parte da mão da coordenadora ou pôr em sequência. (c) Falha junto. Se o grupo atrasar pagamentos, as duas receitas caem no mesmo mês. Busque um terceiro comprador, mesmo menor. (d) Vale mais junto: cada um rende pouco sozinho. Avalie o par.

O item (d) também pode ser lido como "precede", se a frota atual já não der conta. A classificação certa é a que a equipe consegue defender com um fato.
:::

::: exercicio 2. A ordem com um bloco
Uma escola tem quatro melhorias, uma equipe e estas perdas por semana e prazos: rede sem fio (10; 4), chamada digital (40; 3), que precisa da rede, portal das famílias (18; 3) e troca de lâmpadas (5; 1). Ache a melhor fila e o custo.
:::

::: solucao
Razões dos conjuntos iniciais: {rede}, 2,5; {portal}, 6; {lâmpadas}, 5; {rede, chamada}, $50/7 \approx 7{,}1$; {rede, chamada, portal}, $68/10 = 6{,}8$. O maior é {rede, chamada}. Depois, portal com 6 e lâmpadas com 5.

Fila: rede (semana 4), chamada (7), portal (10), lâmpadas (11). Custo: $40 + 280 + 180 + 55 = 555$. A regra item a item começaria pelo portal: portal (3), lâmpadas (4), rede (8), chamada (11), com $54 + 20 + 80 + 440 = 594$.

A chamada, com razão 13,3, puxa a rede para a frente. Sozinha, a rede tem a menor razão da folha.
:::

::: exercicio 3. Reparta o benefício da plataforma
Uma plataforma de dados não rende nada sozinha. Com ela, dois painéis rendem 60 e 40 por mês. (a) Quanto cada um recebe por Shapley? (b) A diretoria de marketing quer apresentar o seu painel como um ganho de 60. O que você diz? (c) Um terceiro painel, de 20, é cancelado. O que muda para os outros dois?
:::

::: solucao
(a) Cada painel é independente do outro, e a conta se separa. A plataforma recebe metade de cada: $30 + 20 = 50$. Os painéis recebem 30 e 20. Total: 100.

(b) O número 60 está certo como resposta a "quanto a empresa perde sem este painel?". Ele não pode ser somado ao da plataforma. Proponha escrever: "60 por mês, em conjunto com a plataforma". Se cada área somar o seu, a apresentação promete 200, e o caixa verá 100.

(c) Para os dois, nada. A plataforma perde 10. Se ela foi aprovada contando com os três, a justificativa precisa ser refeita, e alguém tem de ser avisado. É o tipo de efeito que ninguém acompanha quando um projeto pequeno é cancelado.
:::

::: exercicio 4. A reserva de quem não pode falhar
Um posto de saúde tem 10 pessoas-dia por semana de equipe técnica. Em dez semanas, a rotina consumiu 2, 3, 2, 4, 3, 3, 5, 2, 4 e 7. Faltar custa 9 vezes mais que sobrar. (a) Quanto reservar? (b) A gestora diz que a semana de 7 foi uma queda de energia. Você a tira da conta?
:::

::: solucao
(a) A fração é $9/10$. Em ordem: 2, 2, 2, 3, 3, 3, 4, 4, 5, 7. O valor que bastou em nove de dez semanas é 5. Reserve metade da equipe.

(b) Não pela raridade. Pergunte se pode voltar. Se pode, há duas defesas, e a reserva é a mais cara: um gerador ou um acordo escrito sobre qual projeto para naquela semana. Retirar o ponto sem nenhuma das duas é esquecer que ele aconteceu. Com o acordo escrito, a reserva de 5 continua, e a semana de 7 vira exceção com plano.

Metade da equipe reservada parece excesso para quem vê o quadro de projetos. É o preço de ter dito que faltar custa nove vezes mais. Se a gestora não aceita o preço, ela não acredita no nove.
:::

::: exercicio 5. Quando a fatia não compensa
Use a fórmula do ganho. Um habilitador leva 12 semanas e perde 20 por semana. A fatia leva 8, com 3 semanas de retrabalho. O destravado perde 30 e leva 6. Atrás deles, outras iniciativas perdem 40 por semana. (a) Vale fatiar? (b) Que retrabalho máximo tornaria a fatia vantajosa? (c) O que mudaria se o resto do habilitador nunca fosse feito?
:::

::: solucao
(a) $30 \times 4 - 20 \times 9 - 40 \times 3 = 120 - 180 - 120 = -180$. Não vale.

(b) $120 - 20(6 + \delta) - 40\delta = -60\delta$. Só empata com $\delta = 0$, e nunca ganha. A fatia é grande demais, e o destravado não perde o bastante.

(c) A conta melhora no papel: some o atraso do resto, e as iniciativas de trás andam antes. Em troca, os 20 por semana que o habilitador resolveria sozinho continuam sendo perdidos **para sempre**, e a equipe mantém uma solução pela metade. Cancelar o resto pode ser a decisão certa. Precisa ser uma decisão, com nome e data, e não um esquecimento.
:::

## Caso de qualificação: a mesa da Cooperativa Aurora
A Cooperativa Aurora é fictícia, e os números são inventados. Vende produtos de 400 famílias agricultoras. A equipe de tecnologia tem 6 pessoas: 18 pessoas-mês no trimestre. Quatro iniciativas querem entrar.

| Iniciativa | Perda por semana (R\$ mil) | Pessoas-mês | Depende de |
|---|---|---|---|
| Cadastro de produtores | 8 | 6 | nada |
| Pagamento em 2 dias | 40 | 5 | cadastro |
| Site para restaurantes | 25 | 5 | nada |
| Nota fiscal no novo formato | obrigação, com data | 3 | nada |

Os fatos conflitam:

1. A regra fiscal passa a valer em 11 semanas. A contadora diz que há chance de adiamento, "como da outra vez".
2. A rotina ocupou 5, 6, 4, 9, 5 e 7 pessoas-mês nos últimos seis trimestres. A coordenadora diz que o 9 foi "a migração" e não conta. O registro mostra que três das nove foram de pedidos do setor de vendas.
3. O setor de vendas tem cinco pedidos abertos, somando 4 pessoas-mês. Nenhum passou pela mesa.
4. O pagamento perde 40 por semana na planilha. O número veio de quem o defende. A pesquisa com produtoras diz que o atraso no pagamento é a principal razão de saída, com 31 respostas de 400.
5. Uma só pessoa conhece o sistema de cadastro atual. Ela tira férias na semana 6.
6. A diretoria já anunciou o site em uma feira.

::: exercicio 6. Monte o trimestre e defenda na mesa
Proponha o plano. Mostre o que entra, em que ordem, o que fica de fora e o que faria você mudar. Escreva também a frase que diria à diretoria sobre o site.
:::

::: solucao Solução comentada
**Primeiro, a capacidade.** Em ordem, a rotina foi 4, 5, 5, 6, 7 e 9. A média é 6. Tirando os pedidos de vendas escondidos no 9, aquele trimestre vira 6, e a série fica 4, 5, 5, 6, 6 e 7. Uma reserva de 6 bastaria em cinco dos seis trimestres. Os pedidos de vendas saem da rotina e ganham teto próprio. Sobram 12.

**Segundo, o que não concorre.** A nota fiscal é obrigação com data. Entra com 3, e antes da semana 11. A chance de adiamento não paga o risco. Se o adiamento for publicado, as 3 voltam para a mesa. Confira o prazo e o alcance da regra com a contabilidade. Sobram 9.

**Terceiro, o bloco.** Cadastro e pagamento juntos perdem 48 e gastam 11. O site perde 25 e gasta 5. Pela razão, o site ganha: 5 contra 4,4. Pela capacidade, o bloco inteiro nem cabe em 9.

**A pergunta que destrava.** Que parte do cadastro o pagamento usa? Provavelmente a identificação e a conta bancária de quem recebe. Se a fatia custar 3, o bloco cai para $3 + 5 = 8$ e cabe. A razão dele sobe para $40/8 = 5$, empatada com a do site, sem contar os 8 do cadastro completo, que ficam para o trimestre seguinte.

**O plano.** Fatia do cadastro nas primeiras semanas, por causa das férias da semana 6, com uma segunda pessoa ao lado aprendendo. Nota fiscal em paralelo, com outra dupla. Depois, pagamento. Total: $3 + 3 + 5 = 11$, de 12. A pessoa-mês que resta é o teto da fila rápida, e os cinco pedidos de vendas, com 4, vão à mesa como pacote. Fora: o site e o resto do cadastro.

**A frase para a diretoria.** "O site anunciado não cabe neste trimestre com o pagamento em dois dias. Podemos trocar um pelo outro. O que não podemos é prometer os dois. Se a feira gerou contatos, uma página com lista de espera sai em dois dias e segura o interesse."

**O número frágil.** Com razões empatadas, tudo depende dos 40, que vieram da parte interessada. Com 31 respostas, a pesquisa indica direção e não mede dinheiro. Antes de fechar, compare quanto as produtoras que saíram vendiam. Se a perda real for 25, a razão do bloco cai para 3,1, e o site passa à frente.

**Outra resposta defensável.** Site e nota fiscal agora, somando 8, com a fatia do cadastro ocupando 3 e o pagamento abrindo o trimestre seguinte. Cumpre o que foi anunciado, usa as mesmas 11 e ganha tempo para medir os 40. O preço é mais um trimestre de pagamento lento para 400 famílias, e alguém precisa contar isso a elas.

**Resposta fraca.** Os quatro em paralelo, "com esforço da equipe". Ou a ordem pela perda, com o pagamento primeiro, sem notar que ele não funciona sem o cadastro.

**Critérios de correção (10 pontos).** Reserva calculada com os dados e com o tratamento do 9 explicado (2). Obrigação legal fora da razão (1,5). Dependência respeitada e fatia proposta com o que ela contém (2). Soma dos pedidos de vendas (1). Risco da pessoa única tratado no calendário (1). O que ficou de fora dito com nome, com frase para a diretoria (1). Número frágil identificado, com o valor que inverte a decisão (1,5).
:::

::: exercicio 7. A folha que diz não
A Aurora pede a você, agora na direção da área, uma estratégia de uma página e um orçamento de 4 milhões: 0,5 de obrigação, 2,3 de manutenção, 0,9 de apostas e 0,3 de reserva. A presidência quer o site, já anunciado, e um corte de 8%. O diretor financeiro sugere, em particular, lançar parte da manutenção como projeto novo, "que passa mais fácil". Escreva: duas recusas com quem perde e o que faria rever; o efeito do corte, em conta; a resposta ao diretor financeiro; e as linhas da prestação de contas do primeiro trimestre.
:::

::: solucao Uma resposta defensável, comentada
**Recusas.** "Não faremos aplicativo próprio para produtoras. Perde a equipe de campo, que o pediu. Revemos se metade delas deixar de atender pelo telefone." "Não teremos relatório sob medida para cada restaurante. Perde a área comercial. Revemos quando dois deles pagarem por isso." Uma recusa aceitável tem alguém que discordaria dela.

**O corte.** Oito por cento são 320 mil. Se a obrigação e a manutenção não cedem no ano, sai das apostas: $0{,}32/0{,}9 = 36\%$. Zerar a reserva cobre quase tudo, e na primeira surpresa o corte volta, sem escolha. Mostre as duas versões e recomende uma.

**Ao diretor financeiro.** "Se é manutenção, vai como manutenção. Se o valor não passa com o nome certo, prefiro que a presidência diga não a ele." Há um limite que não se negocia: classificar gasto de um jeito que engana quem lê pode ferir a regra contábil, assunto de [aula:ativo]. Ele talvez só quisesse ajudar. Responda sem acusar e mantenha o nome.

**Prestação de contas.** Prometemos a fatia do cadastro e o pagamento em dois dias; a fatia saiu, e o pagamento atrasou três semanas. Paramos o relatório por restaurante. A presidência decidiu manter o site contra a nossa recomendação, e a consequência foi empurrar o cadastro completo para o trimestre seguinte.

**Critérios (10 pontos).** Recusas com perda e condição (3). Corte traduzido em parte das apostas (2). Recusa a etiqueta falsa sem transformar o colega em inimigo (2). Escreve o que atrasou antes do que deu certo ou ao lado (2). Registra a decisão contrária como fato (1).
:::

## Um projeto de pesquisa que cabe em seis meses
**Pergunta.** Quanto da capacidade prometida a projetos vai para trabalho que não estava no plano, e de que tamanho são esses trabalhos?

**Método.** Estudo de três a cinco equipes, com duas fontes que se conferem. A primeira é o histórico dos sistemas de tarefas e de versões de dois trimestres. A segunda é um registro curto, de um minuto por dia, durante seis semanas. Compare com o plano escrito no início do trimestre.

**Medidas.** Fração do tempo em projeto planejado, rotina reconhecida e trabalho não previsto. Distribuição do tamanho dos não previstos. Número de iniciativas ativas que a gerência não conhecia, em uma entrevista com a lista na mão.

**Ameaças à validade.** Registrar o tempo muda o que as pessoas fazem e o que dizem. Quem faz trabalho invisível pode ter bons motivos para não mostrá-lo. Equipes que aceitam participar costumam ser mais organizadas. E "não planejado" depende da qualidade do plano: um plano vago planeja tudo.

**Cuidados.** O dado é de equipe, nunca de pessoa. Combine por escrito, antes, que ele não entra em avaliação de desempenho. Nenhum resultado sai com menos de cinco pessoas em um grupo.

# lembrar
## O que está em disputa
**A dependência é um dado ou uma escolha?** Os modelos desta aula recebem as setas prontas. Quem desenha sistemas sabe que muitas setas são consequência de uma decisão antiga e podem ser desfeitas. Então a ordem ótima, com as setas de hoje, pode ser pior que uma ordem comum depois de cortar uma seta. Não encontramos, nesta busca, um estudo que compare os dois esforços na mesma organização: melhorar a ordenação ou reduzir dependências. É uma pergunta de arquitetura tanto quanto de gestão.

**Mais processo de carteira ajuda?** Kopmann, Kock e Killen citam estudos em que processos formais andam junto com o sucesso da carteira [@kopmann2017, p. 7]. Bechtel, Kaufmann e Kock mostram práticas formais que enfraquecem o ganho das equipes ágeis [@bechtel2021, p. 2]. Um dos autores está nos dois textos, o que é um bom sinal: a conclusão mudou com o dado. As duas podem valer, porque medem resultados diferentes. A primeira olha a carteira. A segunda, o projeto e a equipe.

**A manutenção cresce sem parar?** A frase aparece em toda apresentação sobre sistemas antigos. Davidsen e Krogstie olharam quinze anos de levantamentos e acharam estabilidade desde 1998, depois de um salto ligado à virada do ano 2000. Escrevem que isso contraria quem afirma crescimento contínuo [@davidsen2010, p. 707]. O levantamento é de 2008. De lá para cá vieram nuvem, dependências de código aberto e atualizações de segurança constantes. O número atual está em aberto.

## Problemas em aberto e como atacar cada um
| Pergunta | Como investigar | Ameaça principal |
|---|---|---|
| Desenhar a rede de dependências melhora decisões reais, e não só as de sala de aula? | Comitês sorteados para receber a rede ou a lista, com avaliação cega das decisões | Poucos comitês; cada carteira é diferente |
| Reservar capacidade reduz atrasos ou só muda o que chamamos de atraso? | Séries de promessas e entregas antes e depois da reserva, em várias equipes | Equipes adotam a reserva quando já estão melhorando |
| Que parte da carteira é invisível para a direção? | Registro curto de tempo mais entrevista com a lista na mão | Quem esconde tem motivo para continuar escondendo |
| Como registrar interações entre itens de modo que uma equipe comum consiga usar? | Comparar a concordância de pares de pessoas com listas de tipos curtas e longas | Concordância alta em casos óbvios |

A última pergunta nasce de um limite que del Águila e colegas apontam: há muitos tipos de interação e definições pouco claras [@aguila2025, p. 3]. As autorias tratam a escolha de requisitos como área de pesquisa aberta. As outras três são propostas desta aula, a partir dos limites que os estudos citados declaram.

## O que mudaria esta aula
- Se um estudo de campo mostrasse que comitês decidem igual com ou sem a rede, o hábito de desenhá-la cairia de recomendação para gosto.
- Se a perda por semana puder ser medida, e não opinada, a conta ganha força diante da conversa. Hoje ela costuma sair de quem defende a iniciativa.
- Se a sua organização tem equipes separadas para cada iniciativa, metade da aula muda. A disputa por gente some, e o que resta é precedência e risco comum.

## Perguntas para a segunda-feira
1. Que iniciativa ninguém defende e três precisam dela?
2. Qual é a menor parte dela que já serve para a próxima?
3. Quanto da equipe foi para a rotina em cada um dos últimos seis trimestres? Alguém sabe?
4. Que área soma, em pedidos pequenos, mais que o nosso menor projeto?
5. Que causa única derruba mais da metade do plano?
6. O que entra no plano com 20% a menos de gente? E com 20% a mais?
7. Qual projeto antigo continua custando porque o novo não chegou? Os dois números estão na mesma folha?
8. Quem faz a rotina teve voz nesta reunião?

**Quando não usar.** Com três pessoas e cinco tarefas, converse em pé, olhando para o quadro. Com uma emergência em curso, resolva a emergência. E, quando a decisão já veio pronta de cima, não monte uma carteira para justificá-la: registre a ordem, o que saiu e quem decidiu.
